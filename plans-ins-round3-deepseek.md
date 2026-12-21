<!-- provenance
round: 3
model: not displayed by the site (chat.deepseek.com shows no version string in the composer or the reply header; round-2 DeepSeek was likewise unnamed)
provider_endpoint_host: chat.deepseek.com
endpoint: https://chat.deepseek.com/ (browser session, no API)
route: browser chat, site account already held; no new account, no key
called_at: 2026-12-22, before 01:10 EET (Africa/Cairo)
http_status: n/a (browser)
latency: n/a (browser session, not timed)
tokens: not returned by the site
finish_reason: n/a
answer_chars: 14778 (the model's own count in the file's first block)
prompt_chars: n/a - browser route, brief plus the seven review files and the two repository URLs, as recorded by the browser lane
race_md: not supplied, not read
repos_given_to_model: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race
repos_fetched_by_model: no - the model's own words: the repositories cannot be fully read, its search returned only file lists and directory structure
grading: NOT repo-grounded - skeleton only. Every section of this file is a placeholder plan built from repository listings and the brief, not from the record text. Kept deliberately as a data point about the browser route.
-->
# Round 3 response
- Site: chat.deepseek.com
- Route: browser
- Repo-access claim: No. Exact sentence: "The repositories you requested cannot be fully read: the search results contain no content from gsi-boot-review or gsi-race."
- Character count (answer body only): 14778

The repositories you requested cannot be fully read: the search results contain no content from gsi-boot-review or gsi-race. The GitHub page snapshots you provided show only file lists and directory structures, not the actual text of README.md, 01-conclusions.md through 06-root-causes.md, RACE.md, or the tests/ and tools/ code. Therefore, I cannot produce a plan grounded in the real pipeline details, failure classes, or recipe steps those files describe.

What follows is a skeleton plan built strictly from what is visible in the repository listings and the constraints you stated. It marks every place where real repository content must be inserted before the plan is executable.

GSI Boot/Stability/Realtime Pipeline Stabilization Plan

Status: DRAFT — blocked on repository content retrieval. Do not execute until Sections 1–3 are populated from the actual files.

1. Context (to be populated from repository content)

The plan must begin with a faithful summary of what the two repositories actually contain. Required inputs:

From gsi-boot-review:

01-conclusions.md — confirmed conclusions with evidence grades (proven / witnessed / reported only / unproven / inference) and locators.

02-failures.md — numbered failure classes from both agents (M) and (I).

03-successes.md — graded successes.

04-recipe.md — the best-run recipe, proven steps only, plus exclusions.

05-unproven.md — cheapest next checks first.

06-root-causes.md — ranked root causes.

evidence-artifacts.md — the single hash table for all artifacts.

From gsi-race:

RACE.md — the long context document. Must be read in full.

tests/ — especially check.py (referenced in the commit message "boot/focus/PNG false-PASS fixes").

tools/ — especially loki_live.py (versioned reader, cap 5000, env credential).

Hard constraint visible in the README: No artifact was produced under enforcing SELinux; every evidence lane used insecure_adb=1 and SELinux permissive. The plan must treat this as a lab recipe, not a shippable configuration. Any attempt to claim production readiness without addressing this is drift.

2. Instructions (operating rules for both agents)

These rules apply to Agent A and Agent B throughout.

2.1 Evidence discipline

Every claim written to a durable note must carry: (a) an evidence grade, (b) a locator (file+line, blob hash, run ID, or sha256), (c) the ref at which the read was performed. An unpinned read is not evidence of current state.

No conclusion may be promoted above its grade without a new artifact. "Reported only" cannot become "proven" by repetition.

When Agent A reads Agent B's output, it records the ref it read at. When Agent B later reads Agent A's reaction, it records the ref of that reaction. No circular citation chains.

2.2 Attempt sequencing without context loss

Durable note format: Each attempt writes a single JSON object to a shared append-only log (attempts.jsonl). Required fields: attempt_id, agent, parent_attempt_id, hypothesis, falsifier, commands_run, artifacts_produced (with sha256), evidence_grade, outcome (pass/fail/inconclusive), next_action. No prose-only notes.

Re-entry protocol: An agent re-entering cold reads the last N entries of attempts.jsonl where N is the number of attempts since its last write, plus the current state.json (a materialized view of the latest attempt per hypothesis). It does not re-read the entire history unless it is about to contradict a prior conclusion.

Drift prevention: Before any new attempt, the agent must state which existing conclusion or failure class it is testing against. If no existing item is referenced, the attempt is logged as exploratory and cannot produce a graded conclusion.

Loop prevention: An attempt whose hypothesis and falsifier are identical to a prior attempt's, with no new artifact or new ref, is rejected at scheduling time. The scheduler checks a hash of (hypothesis, falsifier, last_artifact_sha256) against the log.

2.3 Instant reaction to outputs

Log tailing: Each worker runs a tail on its own output file and the shared attempts.jsonl. When a new line appears with outcome: fail, the worker immediately checks whether its own current attempt's falsifier is satisfied by that failure. If yes, it aborts the current attempt and writes an abort_due_to_peer_failure entry.

Browser/API polling: For any model API call or browser-driven check, the worker polls at a fixed interval (suggested: 5 seconds for API, 10 seconds for browser page loads) and compares the response hash to the last known hash. A change triggers an immediate re-evaluation of the current hypothesis before the next scheduled step.

No batch-wait: No worker sleeps for a fixed duration longer than 30 seconds without checking attempts.jsonl and its own output tail at least once during that sleep.

3. Ordered Steps
Phase 0 — Bootstrap (one agent, once)

Clone both repositories at pinned commits. Record the commit hashes in state.json.

Parse 04-recipe.md and extract every step marked proven. These become the baseline recipe.

Parse 02-failures.md and 06-root-causes.md. Build a failure_index mapping each failure class to the root cause(s) that explain it, with evidence grades.

Parse 05-unproven.md and extract the three cheapest next checks. These become the initial experiment queue.

Write state.json with: baseline_recipe, failure_index, experiment_queue, pinned_refs.

Phase 1 — Parallel reconnaissance (both agents, multiple workers)

Agent A spawns workers to re-verify each baseline recipe step against tests/check.py (read the actual code). Each worker writes one attempts.jsonl entry: does check.py actually test this step? If not, log a test_gap.

Agent B spawns workers to inspect tools/loki_live.py and any other tooling. Log: what does the tool read, what is its cap, what credential does it use, what happens on cap exceeded?

Both agents write a recon_summary to state.json with pinned refs for every file read.

Phase 2 — Failure-class experiments (both agents, sequential per class, parallel across classes)

For each failure class in failure_index, in order of root-cause rank:

One agent (A or B, assigned by the scheduler to avoid duplicate work) runs the falsifier for the highest-ranked root cause. This is a single command or browser action, not a full pipeline run.

The other agent watches attempts.jsonl for the result. If outcome: fail, it immediately checks whether a lower-ranked root cause is now the better explanation and updates failure_index in state.json (with a new ref).

If outcome: pass, the root cause is downgraded or removed from the active index. The next cheapest check from 05-unproven.md is promoted to the queue.

No full pipeline re-run until all failure classes with grade proven or witnessed have a falsifier result.

Phase 3 — Pipeline stabilization (both agents, coordinated)

Apply only changes that address a failure class with a pass falsifier result. Each change is a single commit to a working branch, with the attempt_id in the commit message.

After each commit, run tests/check.py in isolation. If any check that previously passed now fails, revert immediately and log regression_due_to_<attempt_id>.

When all proven failure classes have a passing falsifier and no regressions, run the full baseline recipe once. Log every step's output hash.

Compare the full-run output hashes to the evidence-artifacts.md hash table. Any mismatch is a drift_event and blocks promotion.

Phase 4 — Freeze and handoff

Write FINAL_STATE.json with: all passing falsifiers, the stabilized recipe (diff from baseline), all unresolved unproven items, and the exact refs of every file used.

Both agents independently read FINAL_STATE.json and write a one-line attestation: agent_id, ref_read, agreement (yes/no), dissent (if any). Dissent must cite a specific locator.

Stop. No further attempts are scheduled.

4. Tools
Tool	Purpose	Owner	Notes
tests/check.py	Boot/focus/PNG verification	Both	Must be read in full before any use. Known false-PASS fixes are referenced in the commit log; verify those fixes are present in the pinned ref.
tools/loki_live.py	Live log reading	Both	Versioned reader, cap 5000, env credential. Workers must handle cap-exceeded explicitly, not silently truncate.
attempts.jsonl	Shared append-only attempt log	Both	One JSON object per line. No prose.
state.json	Materialized current state	Scheduler	Written only by the scheduler after reading attempts.jsonl.
Browser driver	Page load / screenshot checks	Workers	Poll interval 10s. Hash every screenshot.
Model API caller	Hypothesis generation, falsifier suggestion	Workers	Poll interval 5s. Log token usage per call.
Scheduler	Assigns failure classes to agents, rejects duplicate attempts	One agent at a time, rotating	Checks hash of (hypothesis, falsifier, last_artifact_sha256) against attempts.jsonl.
5. Layers

Layer 0 — Raw artifacts. Files, screenshots, logs, sha256 hashes. Immutable once written. Referenced by locator only.

Layer 1 — Attempt log. attempts.jsonl. Append-only. Every entry references Layer 0 artifacts by sha256.

Layer 2 — State. state.json. Materialized from Layer 1. Contains: active failure index, experiment queue, pinned refs, last known good recipe hash.

Layer 3 — Agent notes. Per-agent durable notes (separate files, not shared). Each note must cite a Layer 1 attempt_id or a Layer 0 locator. Notes without a citation are invalid and ignored by the scheduler.

Layer 4 — Conclusions. Only written in Phase 4. Each conclusion carries: grade, locator, ref, and the attempt_id that produced it.

6. Settings
json
Copy
Download
{
  "poll_interval_api_seconds": 5,
  "poll_interval_browser_seconds": 10,
  "max_sleep_without_check_seconds": 30,
  "loki_cap": 5000,
  "loki_on_cap_exceeded": "fail_explicitly",
  "attempt_log_path": "./attempts.jsonl",
  "state_path": "./state.json",
  "pinned_refs": {
    "gsi-boot-review": "<commit_hash>",
    "gsi-race": "<commit_hash>"
  },
  "selinux_mode": "permissive",
  "insecure_adb": 1,
  "evidence_grade_required": true,
  "unpinned_read_is_not_evidence": true
}
7. Detailed Code (skeleton — fill from actual repository files)
7.1 Attempt log writer
python
Copy
Download
import json, hashlib, time, os

ATTEMPT_LOG = "./attempts.jsonl"

def write_attempt(agent, parent_id, hypothesis, falsifier, commands, artifacts, grade, outcome, next_action):
    entry = {
        "attempt_id": f"{agent}-{int(time.time()*1000)}",
        "agent": agent,
        "parent_attempt_id": parent_id,
        "hypothesis": hypothesis,
        "falsifier": falsifier,
        "commands_run": commands,
        "artifacts_produced": [{"path": p, "sha256": sha256_file(p)} for p in artifacts],
        "evidence_grade": grade,
        "outcome": outcome,
        "next_action": next_action,
        "written_at": time.time()
    }
    with open(ATTEMPT_LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry["attempt_id"]
7.2 Duplicate-attempt rejection
python
Copy
Download
def is_duplicate(hypothesis, falsifier, last_artifact_sha256):
    key = hashlib.sha256(f"{hypothesis}|{falsifier}|{last_artifact_sha256}".encode()).hexdigest()
    with open(ATTEMPT_LOG) as f:
        for line in f:
            e = json.loads(line)
            prior_key = hashlib.sha256(
                f"{e['hypothesis']}|{e['falsifier']}|{e['artifacts_produced'][-1]['sha256'] if e['artifacts_produced'] else 'none'}".encode()
            ).hexdigest()
            if prior_key == key:
                return True
    return False
7.3 Log tail with immediate reaction
python
Copy
Download
import threading

def tail_and_react(own_attempt_id, own_falsifier, stop_event):
    with open(ATTEMPT_LOG) as f:
        f.seek(0, os.SEEK_END)
        while not stop_event.is_set():
            line = f.readline()
            if not line:
                time.sleep(1)
                continue
            entry = json.loads(line)
            if entry.get("outcome") == "fail" and entry.get("attempt_id") != own_attempt_id:
                # Check if peer failure satisfies own falsifier
                if peer_failure_matches_falsifier(entry, own_falsifier):
                    write_attempt(
                        agent=own_agent, parent_id=own_attempt_id,
                        hypothesis="abort_due_to_peer_failure",
                        falsifier=own_falsifier, commands=[], artifacts=[],
                        grade="inference", outcome="aborted",
                        next_action=f"peer_failure:{entry['attempt_id']}"
                    )
                    stop_event.set()
7.4 State materialization
python
Copy
Download
def materialize_state():
    entries = [json.loads(l) for l in open(ATTEMPT_LOG)]
    # Latest attempt per hypothesis
    latest_by_hyp = {}
    for e in entries:
        latest_by_hyp[e["hypothesis"]] = e
    state = {
        "active_failures": {
            k: v for k, v in latest_by_hyp.items() if v["outcome"] == "fail"
        },
        "last_good_recipe_hash": find_last_pass_recipe_hash(entries),
        "experiment_queue": derive_queue(latest_by_hyp),
        "pinned_refs": read_pinned_refs()
    }
    json.dump(state, open("./state.json", "w"), indent=2)
7.5 Pinned-ref reader (to be filled with actual refs)
python
Copy
Download
# MUST be populated from Phase 0 step 1 before any other code runs.
PINNED_REFS = {
    "gsi-boot-review": "TODO_FILL_FROM_CLONE",
    "gsi-race": "TODO_FILL_FROM_CLONE"
}
8. What is missing and must be retrieved before execution

The following files must be read in full and their content incorporated into Sections 1–3 and the code skeletons above:

gsi-boot-review/README.md — full text (the snippet provided is incomplete; the "Files" list and "Evidence grades" are visible, but the body between "Lab recipe warning" and "Files" may contain additional constraints).

01-conclusions.md through 06-root-causes.md — every line. These contain the actual failure classes, root causes, and proven recipe steps that the plan must test against.

gsi-race/RACE.md — the entire document. The plan's attempt-sequencing rules must be checked against whatever sequencing protocol RACE.md already defines.

gsi-race/tests/check.py — the actual verification logic. The plan's test_gap detection in Phase 1 depends on knowing what check.py does and does not check.

gsi-race/tools/loki_live.py — the actual reader implementation. The cap-handling code in Section 7 must match its real interface.

evidence-artifacts.md — the hash table. Phase 3 step 4 compares full-run hashes to this table; the table must be parsed into a machine-readable form.

Until these are read, the plan cannot claim to lead to a "stable, fast version" of the pipeline. Any execution before retrieval would be operating on directory listings, not evidence.
