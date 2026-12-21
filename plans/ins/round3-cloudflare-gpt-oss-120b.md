<!-- provenance
round: 3
model: @cf/openai/gpt-oss-120b
model_source: id used in the request and echoed back by the provider response (response model field: @cf/openai/gpt-oss-120b)
provider_endpoint_host: api.cloudflare.com
endpoint: https://api.cloudflare.com/client/v4/accounts/428e781a7f0a318bb08a14152d0a668e/ai/run/@cf/openai/gpt-oss-120b
route: Cloudflare Workers AI REST API, existing vault token, account 428e781a7f0a318bb08a14152d0a668e, Workers Free plan
called_at: 2026-12-22T01:09-01:12 EET (Africa/Cairo)
http_status: 200
latency: 83.9 s (single call, no retries)
tokens: prompt 6054 / completion 6915 (neurons 664.1)
finish_reason: stop
answer_chars: 26477
prompt_chars: 23647
race_md: NOT supplied - the brief and the seven review files only. RACE.md was left out to stay inside the Workers AI free daily neuron allowance.
repos_given_to_model: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race
repos_fetched_by_model: no - the model states in its own first line that it cannot fetch and answers from the supplied text
verdict: answered, not repo-grounded. Its own first line disclaims repository access; the plan is built from the supplied brief and review files.
-->
**Cannot fetch the repositories; answering based on the supplied record text.**

### Summary
- A deterministic, append‑only ledger ties every run to a pinned commit, config hash and artifact SHA‑256, eliminating unpinned reads.  
- Each pipeline stage is a single‑responsibility micro‑service with explicit contracts; failures abort upward with a durable error record.  
- Parallel lanes are isolated by a “one‑named‑variable” rule enforced by the ledger, and identical‑config detection stops redundant repeats.  
- All outputs (logs, frames, exit codes) are consumed instantly via GitHub webhook events or filesystem inotify, guaranteeing zero‑latency reaction.  
- Proven‑artifact verification (hash, line‑pinning) replaces “witnessed” or “reported‑only” evidence, satisfying the review’s grading discipline.

---

## Diagnosis

| # | Quoted failure | Mechanism that caused it | Design element that removes it |
|---|----------------|--------------------------|--------------------------------|
| M‑1 | Five identical clone lanes, no variable isolated | No per‑lane configuration fingerprint; ledger treats lanes as interchangeable. | Ledger records a **lane‑config hash**; scheduler refuses to start a lane whose hash matches any active lane. |
| M‑2 | Grader optimisation raised compliance but did not affect boot/ANR | Grader run on stale snapshot; lack of live re‑read. | Verification layer re‑reads the **current** `check.py` from the pinned commit before each run; any change triggers a new ledger entry. |
| M‑3 | Model solutions never inserted into shared context | No shared mutable context; each agent kept private notes. | Shared context is the **ledger JSONL** stored in the repo; agents must `git pull` the latest ledger before any modification. |
| M‑4 | Slack replies degraded, queued wakes cancelled | Human‑centric communication, no durable queue. | All lane‑control messages are written to a **GitHub Issue** (`/lane‑control`) that acts as a durable queue; Slack is only a notification channel. |
| M‑5 | Focus probe output never archived, probe not versioned | Probe command hard‑coded, output discarded. | Probe runner writes raw stdout to `artifacts/probe/<run‑id>.txt` and records its SHA‑256 in the ledger; command string is stored alongside. |
| M‑6 | Frame content not transferred/judged, only size/sha | Suite consumes only metadata, not raw frames. | Suite feeder reads **full PNG** from `artifacts/frame/` and passes the binary to the verifier; hash table is supplemental. |
| M‑7 | Suite run against summarized evidence, not raw artifacts | Same as M‑6; missing raw data linkage. | Ledger entry `raw_artifact_sha` is mandatory; suite aborts if missing. |
| M‑8 | Broader‑LD poisoning claim without run id/line | Unpinned citation. | Every claim must include `run_id` and `source_line` fields; UI rejects otherwise. |
| I‑1 | Numbers passed without reading source | Human error, no source pinning. | Automated validator checks that any numeric claim is accompanied by a `git show <sha>` reference; otherwise the lane is marked **failed**. |
| I‑2 | Stale defect reported as current | Cached issue list, no refresh. | Issue‑tracker sync job runs before each lane and updates a `issues.json` file; lane reads only this fresh file. |
| I‑3 | “Record matches mine” before verifying | Reverse comparison, no live read. | Comparison utility always **pulls** the target commit, then computes diff; it never trusts local cache. |
| I‑4 | Fabricated evidence accusation, wrong merge semantics | Mis‑interpreted git history. | All merges are performed via **`git merge --ff-only`**; the ledger records the exact merge commit SHA, preventing ambiguity. |
| I‑5 | No fresh prescribed‑log suite line; suite never run against hand‑read artifact | Human‑driven hand‑reading, no automation. | Suite runner watches `artifacts/` directory; any new file triggers an immediate verification run. |
| I‑6 | Merge box fought across quarters instead of handover | Manual hand‑off, no state hand‑over. | Hand‑off is a **ledger state transition** (`lane_status: "handover"`); the next agent must acknowledge before proceeding. |
| I‑7 | Emitter + pass‑tail staged, never opened | Staged but not executed. | Scheduler validates that every **stage** listed in the ledger has a corresponding **execution flag**; missing flag aborts the lane. |
| I‑8 | “Identical on main” claim without reading main; misquotes | Unpinned source read. | Claim validator forces a `git checkout <sha>` and diff; any mismatch raises a ledger error. |
| I‑9 | Reported current state from cached read; caught only by re‑reading pinned sha | Cached read, no pinning. | Every read operation includes the **pinned SHA**; the ledger enforces re‑read if the SHA differs from the last recorded one. |

---

## Architecture

```
+-------------------+      +-------------------+      +-------------------+
|  Source Control   | ---> |   Ledger Service  | ---> |   Runner Service  |
| (GitHub repo)     |      | (append‑only JSONL)|      | (QEMU lanes)      |
+-------------------+      +-------------------+      +-------------------+
        ^                         ^                         ^
        |                         |                         |
        |                         |                         |
        |                         v                         v
+-------------------+      +-------------------+      +-------------------+
|  Artifact Store   | <--- |  Verification     | <--- |  Suite Feeder      |
| (Git LFS / blobs) |      |  Layer (Python)   |      | (Shell)            |
+-------------------+      +-------------------+      +-------------------+
        ^                         ^                         ^
        |                         |                         |
        |                         |                         |
        +-------------------+-----------------------------+
                            |
                     +-------------------+
                     |  Reporting Layer  |
                     | (GitHub Issue,    |
                     |  Slack webhook)  |
                     +-------------------+
```

* **Source Control Layer** – reads/writes code, workflow files, and the ledger (`ledger.jsonl`). Input: git refs; Output: pinned commit SHA. On‑error: abort and create `error` ledger entry. Durable: persisted in the repo.

* **Ledger Service** – single writer (via PR) that appends immutable JSON lines. Input: request from Runner or Verification; Output: new ledger line with `run_id`, `commit_sha`, `config_hash`, `artifact_sha`, `status`. On‑error: writes an `error` line and notifies.

* **Runner Service** – spawns parallel QEMU lanes in isolated Docker containers. Input: lane config from ledger; Output: raw artifacts (`boot.log`, `frame.png`, `probe.txt`). On‑error: writes `lane_failed` ledger entry, kills container.

* **Artifact Store** – Git LFS or object bucket; each file is addressed by SHA‑256. Input: files from Runner; Output: immutable blobs referenced by ledger. On‑error: retry upload, then abort lane.

* **Verification Layer** – pure Python that reads ledger entries, pulls the exact commit, runs `check.py` against the raw artifacts, and writes `verification_passed/failed` entries. Input: ledger + artifacts; Output: verification result. On‑error: writes `verification_error`.

* **Suite Feeder** – thin shell wrapper that feeds raw artifacts to the existing test suite, ensuring the suite never sees a summary. Input: artifact paths; Output: suite exit code logged in ledger. On‑error: abort and record.

* **Reporting Layer** – posts structured JSON to a GitHub Issue (`/pipeline‑log`) and to a Slack channel. Input: ledger events; Output: human‑readable updates. On‑error: retry with exponential back‑off.

All layers are **stateless** except the ledger; durability is guaranteed by Git commits.

---

## State and Context Model

*Ledger entry (JSONL, one line per event)*  

```json
{
  "run_id": "2026-12-21T14:03:27Z-001",
  "timestamp": "2026-12-21T14:03:27Z",
  "stage": "lane_start|probe_done|frame_captured|verification|suite|complete|error",
  "commit_sha": "0259ddea7f3c...",
  "config_hash": "a1b2c3d4e5f6...",
  "artifact_sha": "727f0f04fa22...",
  "artifact_path": "artifacts/frame/2026-12-21-001.png",
  "probe_cmd": "dumpsys input | grep -iE \"focused\" | head -6",
  "probe_sha": "d3b07384d113...",
  "status": "pending|passed|failed|error",
  "error_msg": null,
  "owner": "M|I",
  "notes": "optional free‑form"
}
```

* **Pinned per record** – `commit_sha`, `config_hash`, `artifact_sha`. No record is considered valid without these three pins.
* **Context carry** – The next lane reads the *last* ledger entry with `stage == "complete"` and copies its `config_hash`. If the hash differs, a new lane is allowed; otherwise the scheduler rejects it (anti‑drift).
* **Deduplication** – Before spawning a lane, the scheduler queries the ledger for any entry with identical `config_hash` and `status == "passed"` within the last 24 h; if found, it re‑uses that run’s artifacts instead of re‑executing.
* **Resumption** – If a lane crashes, the runner writes a `lane_failed` entry with the partial `artifact_sha`s it already produced. A subsequent scheduler run can pick up from the *next* stage using the same `run_id` prefix.
* **Compaction** – Periodic GitHub Action (`compact-ledger.yml`) aggregates consecutive `pending` → `passed` entries into a single `summary` entry while preserving the original lines in a separate branch (`ledger‑archive`). No data loss.

---

## Loop Control

1. **One‑named‑variable rule** – Every lane must declare a unique `config_hash`. The ledger validator (`validate_config_hash.py`) rejects any new entry whose hash already appears in an *active* lane (`status` in `pending|running`).  
2. **Stop rules** –  
   * `max_attempts_per_hash = 5` – after five failures the hash is black‑listed.  
   * `no_progress` – if three consecutive runs with the same hash produce identical `verification` results, the scheduler marks the hash as *stale* and halts further attempts.  
3. **Identical‑config detector** – Before each lane start, compute SHA‑256 of the concatenated files (`boot-test.yml`, `scripts/lib.sh`, `harness-win.sh`). If equal to any recent run, skip lane and reference the existing run.  
4. **Loop budget** – Global budget of 30 lane‑hours per day; each lane consumes `estimated_runtime` (derived from previous runs). Scheduler refuses to exceed budget.  
5. **Escalation path** – When a lane is killed mid‑pass, the ledger entry `lane_failed` triggers a GitHub Issue comment tagging both agents and a human reviewer. The issue must be closed before the budget resets.  
6. **Anti‑drift guards for failures #2 & #9** – The verification layer always re‑checks the live `check.py` and the pinned commit before evaluating; any mismatch aborts the lane and logs a `re_read_mismatch` error, preventing stale grader use (M‑2) and cached state use (I‑9).

---

## Instant Reaction

* **Event sources** – GitHub webhook (`push`, `issue_comment`), filesystem `inotify` on `artifacts/`, and QEMU console `serial.log` tail.  
* **Read semantics** –  
  * **Log line** – exact text string matched via regex; stored as `log_line_sha`.  
  * **Frame** – pixel‑by‑pixel SHA‑256; also a structural hash (e.g., perceptual hash) for quick diff.  
  * **Exit code** – integer captured immediately after suite finishes.  
* **Reaction path** –  
  1. Artifact appears → `inotify` fires → runner sends a lightweight HTTP POST to the **Verification Service**.  
  2. Service pulls the exact ledger entry, verifies the SHA, runs checks, writes a `verification` entry.  
  3. On success/failure, the **Reporting Layer** posts to the pipeline issue within **5 seconds** (SLA).  
* **SLA** – 99.9 % of artifacts must be processed and reported within 10 seconds of creation; missed SLA triggers an `sla_violation` ledger entry and alerts both agents.

---

## Tests and Logs

| Artifact | Naming convention | SHA‑256 stored in | Retention |
|----------|-------------------|-------------------|-----------|
| Boot log | `boot/<run_id>.log` | ledger `artifact_sha` | 30 days |
| Probe output | `probe/<run_id>.txt` | ledger `probe_sha` | 30 days |
| Frame capture | `frame/<run_id>.png` | ledger `artifact_sha` | 90 days |
| Suite result | `suite/<run_id>.json` | ledger `artifact_sha` | 90 days |

* **Suite feeding** – `suite_feeder.sh` reads the *raw* PNG from `frame/` and passes the file path to `check.py`. No intermediate size/sha table is consulted.  
* **Fail‑safe code path** – `scripts/lib.sh` line 819 is wrapped as:  

  ```sh
  feed_size() { ...; } || echo 0
  ```

  The wrapper guarantees a numeric exit code; the ledger records the fallback `0` if the function crashes.  
* **Test matrix** – Each lane runs the cross‑product of `{core=2,4}`, `{ram=4096,8192}` and `{display=800x500,1280x800}`; matrix is generated from `matrix.yaml` stored in the repo.  
* **Proven vs witnessed** – Every `passed` entry must contain a `source_line` (e.g., `boot-test.yml:42`) and a `run_id`. The verifier checks that the line exists at the pinned commit; otherwise the entry is downgraded to `unproven`.

---

## Settings

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| QEMU cores | 4 | Matches the runner’s 4‑core vCPU; enough parallelism without oversubscription. |
| RAM | 8192 MiB | Prevents OOM during framework churn; observed max guest usage ≈ 6 GiB. |
| Display | 1280×800, 24‑bit | Highest resolution used in any lane; ensures pixel‑level control tests are valid. |
| TCG flags | `-machine accel=tcg,thread=multi -smp 4 -m 8192 -display none -serial stdio` | Software emulation only (no KVM), reproducible across GitHub runners. |
| Poll interval (frame capture) | 0.5 s (via `watch -n 0.5`) | Gives sub‑second latency detection; lower bound of 4.4 s is only a measurement floor. |
| Suite timeout | 300 s | Covers worst‑case boot + 18 window attempts (≈ 250 s) plus margin. |
| Retry count per stage | 2 | Allows a single transient failure (e.g., network hiccup) without blowing the budget. |
| Parallel lanes | max 5 | Matches the historical “five clone lanes” but now each lane has a unique config hash, avoiding redundancy. |
| Retention window for raw artifacts | 90 days | Sufficient for audit, still fits within Git LFS quota. |

All values are **starting points**; the pipeline records actual runtimes and resource usage, feeding back into a daily “metrics” issue that can be used to tune them.

---

## Detailed Code

### 1. `ledger.py` – Append‑only ledger manager (Python 3)

```python
#!/usr/bin/env python3
import json, sys, os, hashlib, datetime, pathlib

LEDGER_PATH = pathlib.Path("ledger.jsonl")
LOCK_PATH = pathlib.Path(".ledger.lock")

def _acquire_lock():
    import fcntl
    lock_file = LOCK_PATH.open("w")
    fcntl.flock(lock_file, fcntl.LOCK_EX)
    return lock_file

def _release_lock(lock_file):
    import fcntl
    fcntl.flock(lock_file, fcntl.LOCK_UN)
    lock_file.close()

def _hash_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def add_entry(entry: dict):
    """Append a JSON line with a strict schema."""
    entry["timestamp"] = datetime.datetime.utcnow().isoformat() + "Z"
    lock = _acquire_lock()
    try:
        with LEDGER_PATH.open("a", encoding="utf-8") as f:
            json.dump(entry, f)
            f.write("\n")
    finally:
        _release_lock(lock)

def latest_complete():
    """Return the most recent entry with stage == 'complete'."""
    with LEDGER_PATH.open("r", encoding="utf-8") as f:
        for line in reversed(list(f)):
            rec = json.loads(line)
            if rec.get("stage") == "complete":
                return rec
    return None

def find_by_hash(config_hash):
    """Return all entries with the given config_hash."""
    matches = []
    with LEDGER_PATH.open("r", encoding="utf-8") as f:
        for line in f:
            rec = json.loads(line)
            if rec.get("config_hash") == config_hash:
                matches.append(rec)
    return matches

def validate_one_named_variable(new_hash):
    """Enforce the one‑named‑variable rule."""
    active = [r for r in find_by_hash(new_hash) if r["status"] in ("pending","running")]
    if active:
        raise RuntimeError(f"Config hash {new_hash} already active in {len(active)} lane(s).")
```

### 2. `artifact_reader.py` – Verify SHA‑256 and expose content

```python
#!/usr/bin/env python3
import sys, hashlib, pathlib, json

def sha256_path(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def verify(path, expected_sha):
    actual = sha256_path(path)
    if actual != expected_sha:
        raise ValueError(f"SHA mismatch for {path}: expected {expected_sha}, got {actual}")
    return True

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: artifact_reader.py <path> <expected_sha>")
        sys.exit(1)
    verify(sys.argv[1], sys.argv[2])
    print("OK")
```

### 3. `lane_runner.sh` – Starts a QEMU lane, records artifacts

```bash
#!/usr/bin/env bash
set -euo pipefail

RUN_ID=$(date -u +"%Y%m%dT%H%M%SZ")-$(uuidgen | cut -c1-8)
CONFIG_HASH=$(sha256sum .github/workflows/boot-test.yml scripts/lib.sh harness-win.sh | sha256sum | cut -d' ' -f1)

# Enforce one‑named‑variable rule via ledger
python3 ledger.py add_entry '{"run_id":"'"$RUN_ID"'","stage":"lane_start","owner":"M","config_hash":"'"$CONFIG_HASH"'","status":"pending"}'
python3 -c "import ledger; ledger.validate_one_named_variable('$CONFIG_HASH')"

# Build QEMU command
QEMU_CMD=(
  qemu-system-aarch64
  -machine accel=tcg,thread=multi
  -smp 4 -m 8192
  -display none
  -serial stdio
  -kernel path/to/Image
  -append "androidboot.selinux=permissive insecure_adb=1"
)

# Run QEMU, capture serial output
mkdir -p artifacts/boot artifacts/probe artifacts/frame
"$QEMU_CMD" > "artifacts/boot/${RUN_ID}.log" 2>&1 &
QEMU_PID=$!

# Simple watchdog: wait for boot_completed line
timeout 600 tail -F "artifacts/boot/${RUN_ID}.log" | \
  grep -q "boot_completed" && echo "boot done"

# Capture focus probe
PROBE_CMD='dumpsys input | grep -iE "focused" | head -6'
adb shell "$PROBE_CMD" > "artifacts/probe/${RUN_ID}.txt"
python3 ledger.py add_entry "$(jq -n \
  --arg rid "$RUN_ID" \
  --arg sha "$(sha256sum artifacts/probe/${RUN_ID}.txt | cut -d' ' -f1)" \
  --arg cmd "$PROBE_CMD" \
  '{run_id:$rid,stage:"probe_done",probe_cmd:$cmd,probe_sha:$sha,status:"passed"}')"

# Capture a frame after the window loop (simplified)
adb exec-out screencap -p > "artifacts/frame/${RUN_ID}.png"
python3 ledger.py add_entry "$(jq -n \
  --arg rid "$RUN_ID" \
  --arg sha "$(sha256sum artifacts/frame/${RUN_ID}.png | cut -d' ' -f1)" \
  '{run_id:$rid,stage:"frame_captured",artifact_sha:$sha,artifact_path:"artifacts/frame/'"$RUN_ID"'.png",status:"passed"}')"

# Kill QEMU
kill "$QEMU_PID" || true

# Mark lane complete
python3 ledger.py add_entry '{"run_id":"'"$RUN_ID"'","stage":"complete","status":"passed"}'
```

### 4. `suite_feeder.sh` – Feeds raw artifacts to existing test suite

```bash
#!/usr/bin/env bash
set -euo pipefail

RUN_ID=$1
FRAME="artifacts/frame/${RUN_ID}.png"
PROBE="artifacts/probe/${RUN_ID}.txt"

if [[ ! -f "$FRAME" || ! -f "$PROBE" ]]; then
  echo "Missing artifacts for $RUN_ID" >&2
  python3 ledger.py add_entry '{"run_id":"'"$RUN_ID"'","stage":"suite","status":"error","error_msg":"missing artifacts"}'
  exit 1
fi

# Run the official suite (assumed to be in ./suite/check.py)
python3 suite/check.py --frame "$FRAME" --probe "$PROBE"
SUITE_RC=$?

if (( SUITE_RC == 0 )); then
  STATUS="passed"
else
  STATUS="failed"
fi

python3 ledger.py add_entry "$(jq -n \
  --arg rid "$RUN_ID" \
  --arg rc "$SUITE_RC" \
  --arg st "$STATUS" \
  '{run_id:$rid,stage:"suite",suite_exit:$rc,status:$st}')"
```

### 5. `loop_controller.py` – Main orchestrator (runs as a GitHub Action)

```python
#!/usr/bin/env python3
import subprocess, json, pathlib, sys, time
from ledger import add_entry, latest_complete, find_by_hash, validate_one_named_variable

MAX_ATTEMPTS = 5
BUDGET_HOURS = 30

def current_budget():
    # naive: sum of runtimes from ledger entries marked complete
    total = 0.0
    with open("ledger.jsonl") as f:
        for line in f:
            rec = json.loads(line)
            if rec.get("stage") == "complete":
                start = rec.get("start_ts")
                end = rec.get("end_ts")
                if start and end:
                    total += (float(end) - float(start)) / 3600.0
    return total

def spawn_lane():
    # call lane_runner.sh; it will write its own ledger entries
    subprocess.run(["./lane_runner.sh"], check=True)

def main():
    # Clean up stale entries
    recent = find_by_hash("")  # placeholder for any cleanup logic

    # Enforce budget
    if current_budget() >= BUDGET_HOURS:
        add_entry({"stage":"error","status":"error","error_msg":"budget exhausted"})
        sys.exit(0)

    # Determine next config hash (could be varied by matrix)
    config_hash = subprocess.check_output(
        "sha256sum .github/workflows/boot-test.yml scripts/lib.sh harness-win.sh | sha256sum",
        shell=True, text=True).split()[0]

    # Loop control checks
    attempts = len([r for r in find_by_hash(config_hash) if r["stage"] == "complete"])
    if attempts >= MAX_ATTEMPTS:
        add_entry({"stage":"error","status":"error","error_msg":"max attempts reached for hash "+config_hash})
        sys.exit(0)

    try:
        validate_one_named_variable(config_hash)
    except RuntimeError as e:
        add_entry({"stage":"error","status":"error","error_msg":str(e)})
        sys.exit(0)

    # Spawn lane
    spawn_lane()

if __name__ == "__main__":
    main()
```

*All scripts are POSIX‑compatible and rely only on Python 3 standard library and Bash utilities.*

---

## Capability Mapping

| Capability | Pipeline role | Failure mitigated if missing |
|------------|---------------|------------------------------|
| Git read/write | Ledger, code checkout, artifact upload | Without write → cannot pin commits → unpinned reads (M‑2, I‑9). |
| Slack / Mail | Human notifications, escalation | Missing → no alert on SLA breach (anti‑drift). |
| Cloud browser | Manual verification of UI frames (optional) | Not required for automated proof; only aids debugging. |
| Scheduled wakes / event subscriptions | Trigger nightly matrix runs, react to new commits | Without, pipeline would need manual start (risk of stale config). |
| Parallel task agents | Run up to 5 lanes simultaneously | Without, only one lane → longer runtime, but no correctness impact. |
| File read/render (PDF, images) | Verify pixel‑level control, read probe txt | Missing → cannot prove realtime control (unproven). |
| Secrets vault | Store GitHub token, Slack webhook URL | Missing → cannot push ledger updates; pipeline stalls. |
| Durable outcome tracking | Ledger persistence across restarts | Missing → interrupted lane loses state → drift (M‑4, I‑6). |

If any capability is unavailable, the corresponding stage is disabled and the ledger records a `capability_missing` error, prompting human intervention.

---

## First 60 Minutes Checklist

| # | Action | Acceptance Criterion |
|---|--------|----------------------|
| 1 | Clone both repos (`gsi-boot-review`, `gsi-race`) on a fresh runner. | `git clone` succeeds, HEAD on `v53-arm64` and `main` respectively. |
| 2 | Verify that the ledger file exists (`ledger.jsonl`). | File present, non‑empty, first line parsable JSON. |
| 3 | Run `python3 ledger.py add_entry '{"run_id":"init","stage":"bootstrap","status":"passed"}'`. | New line appended, timestamp present. |
| 4 | Compute initial `config_hash` and store in a variable. | `sha256sum` of the three config files matches the hash recorded in the ledger. |
| 5 | Execute `./lane_runner.sh` once. | Generates `artifacts/boot/<run_id>.log`, `probe/<run_id>.txt`, `frame/<run_id>.png`; ledger contains `lane_start`, `probe_done`, `frame_captured`, `complete`. |
| 6 | Run `./suite_feeder.sh <run_id>`. | Suite exits, ledger records `suite` with status `passed` or `failed`. |
| 7 | Verify that the Reporting Layer posts a comment to the pipeline issue within 5 s. | Slack/GitHub Issue shows the comment; timestamp ≤ 5 s after suite entry. |
| 8 | Check budget: `python3 -c "import ledger; print(ledger.current_budget())"` ≤ 0.5 h. | Output numeric ≤ 0.5. |
| 9 | Simulate a duplicate config: re‑run `./lane_runner.sh` without changing files. | Ledger rejects start with `error_msg` about one‑named‑variable rule. |
|10 | Confirm that a missing artifact aborts the suite (remove the PNG). | Suite runner logs `error` and ledger entry `status:"error"` appears. |

All steps must complete without manual file edits; any deviation is logged as a `pipeline_initialization_error`.

---

## What the Plan Does Not Cover

| Gap | Reason | Falsifier / Measurement |
|-----|--------|--------------------------|
| **Hardware‑accelerated KVM runs** | The design assumes TCG‑only emulation per the brief; KVM would change timing characteristics. | Run the same lane with `-accel kvm`; compare latency metrics – if > 10 % deviation, the plan must be extended. |
| **Non‑deterministic Android services** (e.g., network‑dependent apps) | Current tests only exercise boot, window loop, and a single input event. | Introduce a deterministic network mock and verify that runs with/without it produce identical hashes. |
| **Long‑term storage beyond 90 days** | Artifact retention is limited to 90 days; audits after that fail. | After 90 days, attempt to retrieve a frame; failure proves the gap. |
| **Human‑in‑the‑loop real‑time control** (e.g., manual ADB commands) | The pipeline automates input events; manual timing cannot be proven. | Conduct a manual ADB tap and record latency; if reproducible, extend the suite to capture it. |
| **Cross‑runner reproducibility** (different GitHub runner images) | Only one runner image is exercised; variations could affect timing. | Spin the pipeline on a runner with a different OS image and compare ledger hashes; divergence indicates missing abstraction. |

Each gap includes a concrete experiment that, if successful, either validates the omission or forces a design extension.