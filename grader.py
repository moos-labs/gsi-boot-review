#!/usr/bin/env python3
"""Moos scheduled grader (Option 2: no cross-repo credential).

Reads the lane owner's public refs in ins-labs/nokia-3-2-lineageos-23-vanilla-stripped
(ins/halt-ready, logs/<run>/<src> or logs/run-<run>) over unauthenticated git,
and writes moos/ack + moos/verdict branches in THIS repo (moos-labs/gsi-boot-review)
using the workflow GITHUB_TOKEN. The lane never grades itself; this grader never
writes to the lane repo.

Verdict rules (never fabricated; every field is observed):
  INCONCLUSIVE - no ins/halt-ready branch: nothing handed over yet.
  FAIL         - halt-ready present but run id unparseable, or a branch
                 declared in halt-ready.json is missing, or its `missing`
                 array is non-empty (partial handover; FAIL names the
                 missing sources), or fewer than eight log branches are
                 declared, or no log branch exists for the run.
  PASS         - halt-ready present, run id parsed, every declared branch
                 present AND `missing` empty (all eight sources ready),
                 tips recorded; advancing evidence = branch has a parent
                 commit (history moved) and/or tip changed since last grading.

halt-ready.json contract: `branches` lists only ready branches,
`missing` is [{source, reason}], `guest_captures` is carried verbatim
into the verdict record.

Writes are append-only fast-forward commits on moos/ack and moos/verdict,
and only when the observed state changed since the last verdict record
(or on first run), so the branches are a ledger, not a heartbeat spam.
"""
import json, os, re, subprocess, sys, tempfile
from datetime import datetime, timezone

INS_REPO = os.environ.get("INS_REPO", "https://github.com/ins-labs/nokia-3-2-lineageos-23-vanilla-stripped.git")
DRY = os.environ.get("GRADER_DRY_RUN") == "1"

def run(cmd, cwd=None, check=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"{cmd} failed: {r.stderr.strip()[:400]}")
    return r

def ls_remote(url):
    out = run(["git", "ls-remote", "--heads", url]).stdout
    refs = {}
    for line in out.splitlines():
        sha, ref = line.split()
        refs[ref.removeprefix("refs/heads/")] = sha
    return refs

def clone_branch(url, branch, depth=2):
    d = tempfile.mkdtemp(prefix="grader-")
    r = run(["git", "clone", "--quiet", "--depth", str(depth), "--branch", branch, url, d], check=False)
    return d if r.returncode == 0 else None

def _branch_name(entry):
    if isinstance(entry, str):
        return entry
    if isinstance(entry, dict):
        for k in ("name", "branch", "ref"):
            if isinstance(entry.get(k), str):
                return entry[k]
    return None

def normalize_missing(doc):
    """missing: [{source, reason}]. Absent (pre-contract records): derive
    from guest_captures {source: "missing"} so a partial still fails."""
    raw = doc.get("missing")
    if raw is None:
        gc = doc.get("guest_captures")
        if isinstance(gc, dict):
            return [{"source": k, "reason": "guest_captures=missing"}
                    for k in sorted(gc) if gc[k] == "missing"]
        return []
    if not isinstance(raw, list):
        return [{"source": "<malformed missing>", "reason": f"not a list: {raw!r}"}]
    out = []
    for e in raw:
        if isinstance(e, dict) and e.get("source"):
            out.append({"source": str(e["source"]),
                        "reason": str(e.get("reason", ""))})
        elif isinstance(e, str):
            out.append({"source": e, "reason": ""})
        else:
            out.append({"source": "<malformed missing>", "reason": repr(e)})
    return out

def parse_halt_ready(texts):
    """texts: {path: content} from the halt-ready branch."""
    doc = {}
    for path, text in texts.items():
        if os.path.basename(path) == "halt-ready.json":
            try:
                parsed = json.loads(text)
                if isinstance(parsed, dict):
                    doc = parsed
            except json.JSONDecodeError:
                doc = {"_unparseable_halt_ready_json": True}
            break
    blob = "\n".join(texts.values())
    rid = doc.get("run_id") or doc.get("run")
    if rid is not None and not str(rid).isdigit():
        rid = None
    if rid is None:
        m = re.search(r"run[-_= ]?(\d{6,})", blob)
        rid = m.group(1) if m else None
    declared = [b for b in (_branch_name(e) for e in doc.get("branches") or []) if b]
    if not declared:
        declared = sorted(set(re.findall(r"logs/[A-Za-z0-9._/-]+", blob)))
    return {"files": sorted(texts), "run_id": str(rid) if rid else None,
            "declared_log_branches": sorted(set(declared)),
            "missing": normalize_missing(doc),
            "guest_captures": doc.get("guest_captures")}

def pick_halt_ready_ref(refs):
    """ins/halt-ready/<run> (newest run) preferred; bare ins/halt-ready ok."""
    numbered = [(int(k.rsplit("/", 1)[1]), k) for k in refs
                if re.fullmatch(r"ins/halt-ready/\d+", k)]
    if numbered:
        return max(numbered)[1]
    return "ins/halt-ready" if "ins/halt-ready" in refs else None

def read_halt_ready(branch):
    d = clone_branch(INS_REPO, branch, depth=1)
    if not d:
        return None
    texts = {}
    for root, dirs, files in os.walk(d):
        if ".git" in root:
            continue
        for f in files:
            p = os.path.join(root, f)
            try:
                texts[os.path.relpath(p, d)] = open(p, errors="replace").read()[:20000]
            except OSError:
                pass
    return parse_halt_ready(texts)

def decide(declared, refs, missing, run_logs, rid):
    """(verdict, reason). PASS = declared present AND missing empty."""
    missing_declared = [b for b in declared if b not in refs]
    if missing_declared:
        return "FAIL", f"declared branches missing: {missing_declared}"
    if missing:
        named = ", ".join(
            m["source"] + (f" ({m['reason']})" if m.get("reason") else "")
            for m in missing)
        return "FAIL", f"partial handover, missing sources: {named}"
    log_declared = [b for b in declared if b.startswith("logs/")]
    if len(log_declared) < 8:
        return "FAIL", (f"only {len(log_declared)}/8 log branches declared "
                        f"ready and missing is empty: {log_declared}")
    if not run_logs:
        return "FAIL", f"halt-ready for run {rid} but no log branch for that run"
    return "PASS", (f"halt-ready for run {rid}; all {len(log_declared)} log "
                    f"branches present, missing empty, tips recorded")

def branch_has_parent(branch):
    d = clone_branch(INS_REPO, branch, depth=2)
    if not d:
        return None
    n = run(["git", "rev-list", "--count", "HEAD"], cwd=d).stdout.strip()
    return int(n) >= 2

def last_verdict():
    """Previous verdict record from own repo's moos/verdict branch, if any."""
    r = run(["git", "fetch", "--quiet", "origin", "moos/verdict"], check=False)
    if r.returncode != 0:
        return None
    r = run(["git", "show", "FETCH_HEAD:verdict.json"], check=False)
    if r.returncode != 0:
        return None
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        return None

def grade():
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    refs = ls_remote(INS_REPO)
    log_branches = {k: v for k, v in refs.items() if k.startswith("logs/")}
    halt_ref = pick_halt_ready_ref(refs)
    halt_sha = refs.get(halt_ref) if halt_ref else None
    prev = None if DRY else last_verdict()
    prev_tips = (prev or {}).get("log_branch_tips", {})

    rec = {"graded_at": now, "grader": "moos-scheduled-grader",
           "ins_repo": INS_REPO, "halt_ready_sha": halt_sha,
           "log_branch_tips": log_branches, "run_id": None,
           "declared_log_branches": [], "missing_declared": [],
           "halt_ready_ref": halt_ref, "missing": [], "missing_sources": [],
           "guest_captures": None,
           "run_log_branches": {}, "advancing": {}}

    if not halt_sha:
        rec.update(verdict="INCONCLUSIVE",
                   reason="no ins/halt-ready branch: nothing handed over")
        return rec, prev

    halt = read_halt_ready(halt_ref)
    if halt is None:
        rec.update(verdict="FAIL", reason=f"{halt_ref} in ls-remote but clone failed")
        return rec, prev
    rec["run_id"] = halt["run_id"]
    rec["declared_log_branches"] = halt["declared_log_branches"]
    rec["halt_ready_files"] = halt["files"]
    rec["missing"] = halt["missing"]
    rec["missing_sources"] = [m["source"] for m in halt["missing"]]
    rec["guest_captures"] = halt["guest_captures"]
    if not halt["run_id"]:
        rec.update(verdict="FAIL", reason="halt-ready present but no run id parseable")
        return rec, prev

    rid = halt["run_id"]
    run_logs = {k: v for k, v in log_branches.items()
                if k.startswith(f"logs/{rid}/") or k == f"logs/run-{rid}"}
    rec["run_log_branches"] = run_logs
    rec["missing_declared"] = [b for b in halt["declared_log_branches"] if b not in refs]
    for b, sha in run_logs.items():
        rec["advancing"][b] = {
            "tip_changed_since_last_grading": prev_tips.get(b) not in (None, sha),
            "has_parent_commit": branch_has_parent(b)}

    rec["verdict"], rec["reason"] = decide(
        halt["declared_log_branches"], refs, halt["missing"], run_logs, rid)
    return rec, prev

def state_key(rec):
    return json.dumps({"h": rec["halt_ready_sha"], "t": rec["log_branch_tips"],
                       "v": rec["verdict"], "r": rec["run_id"],
                       "m": rec.get("missing_sources", [])}, sort_keys=True)

def publish(branch, filename, rec):
    """Append-only fast-forward commit of filename=rec on branch in this repo."""
    run(["git", "config", "user.name", "moos-grader"])
    run(["git", "config", "user.email", "moos-grader@users.noreply.github.com"])
    fetched = run(["git", "fetch", "--quiet", "origin", branch], check=False).returncode == 0
    if fetched:
        run(["git", "checkout", "--quiet", "-B", branch, "FETCH_HEAD"])
    else:
        run(["git", "checkout", "--quiet", "--orphan", branch])
        run(["git", "rm", "-rf", "--quiet", "."], check=False)
    with open(filename, "w") as f:
        json.dump(rec, f, indent=2, sort_keys=True)
        f.write("\n")
    run(["git", "add", filename])
    run(["git", "commit", "--quiet", "-m",
         f"grader {rec.get('verdict', 'ack')} run={rec.get('run_id')} "
         f"at {rec.get('graded_at') or rec.get('acked_at')}"])
    # fast-forward only: a non-ff rejection fails the job loudly, never force
    run(["git", "push", "--quiet", "origin", f"HEAD:refs/heads/{branch}"])
    return run(["git", "rev-parse", "HEAD"]).stdout.strip()

def main():
    rec, prev = grade()
    print(json.dumps(rec, indent=2, sort_keys=True))
    if DRY:
        print("DRY RUN: nothing written")
        return 0
    if prev and state_key(prev) == state_key(rec):
        print("state unchanged since last verdict; no new ack/verdict commit")
        return 0
    ack = {"acked_at": rec["graded_at"], "run_id": rec["run_id"],
           "halt_ready_sha": rec["halt_ready_sha"],
           "log_branches_seen": sorted(rec["log_branch_tips"])}
    print("moos/ack ->", publish("moos/ack", "ack.json", ack))
    print("moos/verdict ->", publish("moos/verdict", "verdict.json", rec))
    return 0

if __name__ == "__main__":
    sys.exit(main())
