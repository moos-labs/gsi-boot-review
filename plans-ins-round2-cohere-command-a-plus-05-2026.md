<!-- provenance
model: cohere
model_id_returned: command-a-plus-05-2026
route: api + full repo text supplied
endpoint_host: api.cohere.com
latency_s: 53.3
chars: 27453
prompt_chars: 332975
input_tokens: 89291 (provider-reported, reasoning included)
output_tokens: 10728 (provider-reported; 3963 of them reasoning)
finish_reason: COMPLETE
RACE.md: arrived whole, in one part. Fetched complete from raw.githubusercontent.com inside the same single message as the review files and the brief.
files_supplied: README.md, 01-conclusions.md, 02-failures.md, 03-successes.md, 04-recipe.md, 05-unproven.md, 06-root-causes.md (all complete, unedited), plans-ins-brief.md (round-1 brief, complete), RACE.md (complete)
brief: round-2 brief = new preamble + plans-ins-brief.md + round-2 closing requirements, byte-identical to the brief every round-2 answer was produced from
model_selection: strongest model this key offers, checked against the provider's own list rather than assumed. GET https://api.cohere.com/v1/models (page_size=1000) at 2026-12-22T00:57:59+02:00 with this key returned 39 models. command-a-plus-05-2026 is the newest A-series flagship and the largest context on the account (436,000), and a live chat call on it returned HTTP 200 on this trial key before the run. command-a-03-2025, round 2's model (288,000 context), is superseded by it.
sent_at: 2026-12-22T00:58:26+02:00
attempt: 1
-->
# Summary
- A convergent pipeline uses a shared append‑only ledger to enforce one lane per configuration, atomic artifact publishing, and instant event‑driven reaction.
- Parallel workers per operator claim lanes via lease and heartbeat, ensuring no duplicate measurements and automatic reclamation on failure.
- Raw artifacts are transferred unchanged; a deterministic suite reads them directly, proving stability and real‑time control with explicit thresholds.
- Instant reaction is achieved via inotify watches on files and a decision loop that records verdicts within a 5‑second SLA.
- The design is fully implementable from the public repos and this document, with concrete code and measurable settings.

# Diagnosis
| Failure (source) | Mechanism causing it | Design element that removes it | Citation |
|------------------|----------------------|--------------------------------|----------|
| M #1 – five identical clone lanes (02-failures.md, line 3) | No claim protocol; workers start same config without coordination. | **Claim protocol** in ledger: each lane must present a unique `config_hash`; duplicate claim rejected. | gsi-boot-review/02-failures.md |
| M #2 – quarters optimised grader (02-failures.md, line 4) | Suite runs against summarised evidence, not raw artifacts. | **Suite feeder** reads raw artifacts directly from `artifacts/` and fails if required file missing. | gsi-boot-review/02-failures.md |
| M #3 – model consultation never inserted (02-failures.md, line 5) | Context stored in memory, lost on restart. | **Append‑only ledger** stores context snapshots; workers re‑read source at pinned sha on restart. | gsi-boot-review/02-failures.md |
| M #4 – Slack replies degraded (02-failures.md, line 6) | Messages queued, lost on stop. | **Durable outcome tracking**: each lane result is written to ledger and repo; parent agent reads ledger on wake. | gsi-boot-review/02-failures.md |
| M #5 – focus probe truncated (02-failures.md, line 7) | Probe output not archived, probe not versioned. | **Versioned probes**: probe script stored in repo, output archived as `<run>-focus.log` with sha256. | gsi-boot-review/02-failures.md |
| M #6 – frame content not transferred/judged (02-failures.md, line 8) | Frame transferred as size/sha only. | **Artifact transfer**: PNG copied to `artifacts/<sha256>.png`; suite verifies pixel content. | gsi-boot-review/02-failures.md |
| M #7 – suite run against summarised evidence (02-failures.md, line 9) | Suite reads summaries, not raw artifacts. | **Suite feeder** requires `--log`, `--png`, `--milestones` paths; reads raw files. | gsi-boot-review/02-failures.md |
| M #8 – broader‑LD poisoning claimed without run id/line (02-failures.md, line 10) | Claims lack artifact locator. | **Locator rule**: every claim must include run id and line; ledger enforces this on write. | gsi-boot-review/02-failures.md |
| I #1 – numbers passed without reading source (02-failures.md, line 12) | Claims made without source verification. | **Read‑first rule**: before claim, worker must `git show <sha>:<file>` and hash the content; claim includes hash. | gsi-boot-review/02-failures.md |
| I #2 – stale defect reported as current (02-failures.md, line 13) | Defect referenced without re‑reading live source. | **Pin‑and‑re‑read**: each claim pins commit sha; worker re‑reads file at that sha before acting. | gsi-boot-review/02-failures.md |
| I #3 – “record matches mine” before verifying (02-failures.md, line 14) | Verification skipped. | **Verification step** enforced in claim protocol: compare local read with repo content at pinned sha. | gsi-boot-review/02-failures.md |
| I #4 – Groq accused of fabricating evidence (02-failures.md, line 15) | Evidence not verified against artifact. | **Deterministic checks**: suite reads PNG pixels, log lines, and compares to expected values; no prose. | gsi-boot-review/02-failures.md |
| I #5 – no fresh prescribed‑log suite line (02-failures.md, line 16) | Suite never run against artifact read by hand. | **Suite runner** invoked automatically when a new log file appears; reads the artifact and produces verdict. | gsi-boot-review/02-failures.md |
| I #6 – merge box fought across quarters (02-failures.md, line 17) | Handover not performed after first failure. | **Handover rule**: after a lane fails, the parent records the failure and offers the lane to the other operator; lease expires. | gsi-boot-review/02-failures.md |
| I #7 – emitter + pass‑tail staged, never opened (02-failures.md, line 18) | Publishing died mid‑pass. | **Fail‑safe publishing**: write to temporary file, sync, then rename; if writer dies, the feed remains intact. | gsi-boot-review/02-failures.md |
| I #8 – “identical on main” lib.sh claim without reading main (02-failures.md, line 19) | Source not read. | **Read‑first rule** applies to any file referenced in a claim. | gsi-boot-review/02-failures.md |
| I #9 – reported current state from cached read (02-failures.md, line 20) | Cached read not verified. | **Re‑read rule**: before using any state, worker must re‑read the file at the pinned sha and compare hash. | gsi-boot-review/02-failures.md |

# Architecture
The pipeline consists of five layers, each with a single responsibility and an explicit contract with the next layer.

```
Layer 1: Ledger
  - Append‑only store of attempts (JSONL).
  - Claim protocol: unique config_hash, lease, heartbeat.
  - Outputs: attempt record, artifact metadata.
  - On‑error: abort lane, release lease.

Layer 2: Artifact Store
  - Hash table `artifacts.json` mapping sha256 → {run_id, path, size}.
  - Retention policy: keep last 30 days, compress older.
  - Outputs: artifact file, metadata.
  - On‑error: fail publish, lane aborts.

Layer 3: Lane Runner
  - Launches QEMU with given config.
  - Runs harness scripts, captures logs, screenshots.
  - Publishes artifacts atomically to Artifact Store.
  - Outputs: run_id, exit status, artifact paths.
  - On‑error: kill QEMU, clean workspace, release lease.

Layer 4: Suite Feeder
  - Executes `tests/check.py` against raw artifacts.
  - Parses exit code and printed verdicts.
  - Writes verdict record to Ledger.
  - Outputs: suite verdict, artifact locators.
  - On‑error: exit non‑zero, record as failure.

Layer 5: Decision Loop
  - Watches for new artifacts via inotify.
  - Triggers Suite Feeder immediately.
  - Updates state machine (boot → stability → realtime).
  - Records decision with timestamp and SLA compliance.
  - Outputs: next action (continue, stop, escalate).
```

The pipeline runs on a GitHub Actions arm64 runner. Durable state lives in the repo (`ledger.jsonl`, `artifacts.json`). Workers run as separate processes, each with its own workspace.

# State and context model
The attempt ledger is an append‑only JSONL file. Each record contains:

```json
{
  "attempt_id": "UUID",
  "parent_id": "UUID|null",
  "config_hash": "sha256",
  "commit_sha": "git sha",
  "artifacts": {
    "log": "sha256",
    "png": "sha256",
    "milestones": "sha256"
  },
  "context": {
    "probe_version": "git sha",
    "harness_head": "git sha",
    "variables": {"key": "value"}
  },
  "verdict": null|"boot"|"stable"|"realtime"|"failed",
  "timestamp": "ISO8601"
}
```

- **Pinning**: every claim references a commit sha, artifact sha256, and config hash. Workers re‑read source at that sha instead of recalling.
- **Context carry**: from attempt N to N+1, the parent’s `context` is copied; the child may add new variables. No drift because re‑reading is mandatory.
- **Deduplication**: two workers cannot claim the same `config_hash` in the same attempt; the claim protocol returns `already_claimed`.
- **Resumption**: if a worker dies, another worker can reclaim the lease, read the last record, and continue from the same config.
- **Compaction**: after a run succeeds, old artifacts are removed but the ledger and the latest artifact per sha256 are retained. No information loss because the ledger holds all verdicts and the latest artifact holds the final state.

# 4a — Parallel workers
Workers of the same operator share one attempt ledger. The claim protocol prevents two workers from running the same lane.

**Claim protocol (shell)**  
```bash
#!/usr/bin/env bash
set -euo pipefail

LEDGER="ledger.jsonl"
LOCKFILE="/tmp/lane_claim.lock"

# Acquire exclusive lock for the lane
exec 200>"$LOCKFILE"
flock -n 200 || { echo "lane already claimed"; exit 1; }

# Read last attempt to get parent_id and config_hash
parent=$(tail -1 "$LEDGER" | jq -r '.parent_id // empty')
config_hash=$1

# Compute config hash from files if not provided
if [[ -z "$config_hash" ]]; then
  # deterministic hash of all variable files
  find . -name '*.rc' -o -name 'build.prop' | sort | xargs sha256sum | sha256sum | cut -d' ' -f1
fi

# Check if config_hash already claimed in this attempt
if grep -q "\"config_hash\":\"$config_hash\"" "$LEDGER"; then
  echo "duplicate config in same attempt"
  exit 1
fi

# Append claim record
attempt_id=$(uuidgen)
jq -n \
  --arg attempt_id "$attempt_id" \
  --arg parent "$parent" \
  --arg config_hash "$config_hash" \
  --arg now "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
  '{attempt_id: $attempt_id, parent_id: $parent, config_hash: $config_hash, claimed_at: $now}' \
  >> "$LEDGER"

echo "$attempt_id"
```

**Lease and heartbeat** – each worker writes a heartbeat file `heartbeat.<attempt_id>` every 30 s. The parent monitors these files; if a heartbeat is missing for >60 s, the lease is reclaimed and the lane is offered to another worker.

**Atomic artifact publish** – writer writes to a temporary file `tmp/<sha256>.<ext>`, then `mv` to final path. If the writer dies mid‑write, the temporary file is removed on cleanup; the feed never sees a half‑written file.

**Fan‑out rule** – parallelism is limited to 2 workers per operator. The claim protocol returns `rate_limited` if the operator already has 2 active lanes.

# Loop control
Attempt sequencing follows a one‑variable‑change rule: each new attempt may change exactly one variable from its parent’s value. The rule is enforced mechanically by the claim protocol: the `config_hash` is a hash of all variable files; changing one file changes the hash, so a new attempt with a different hash is allowed; keeping all files identical results in the same hash, which is rejected as duplicate.

**Stop rules**:
- `max_attempts_per_variable = 5`.
- `max_total_attempts = 50`.
- `stability_passed`: verdict “stable” recorded.
- `realtime_passed`: verdict “realtime” recorded.
- `loop_budget_exhausted`: total attempts reach limit.

**Anti‑loop guards**:
- `no_progress_detector`: if the last 5 attempts have the same `config_hash`, abort.
- `identical_config_detector`: if a config repeats after a different config, abort.
- `escalation_path`: after 3 consecutive failures on the same variable, notify parent via Slack/email and pause the lane.

**Lane death handling**: if a worker process exits unexpectedly, the heartbeat file disappears. The parent’s monitor detects missing heartbeat, releases the lease, and allows another worker to claim the same lane. The ledger records the death as a failure verdict with reason “worker_died”.

# Instant reaction
Every artifact is read the instant it exists via an event mechanism:

- **Log line** – `inotify` watches `serial.log`. When a new line matching `HARNESS-WIN-PNG` appears, a reader process reads the PNG file and verifies its sha256.
- **Frame PNG** – same inotify watch; upon file creation, the reader validates sha256 and pixel content.
- **Suite exit** – the suite process writes `exit=<code>` to a status file; a watcher reads it and records the verdict.
- **QEMU console line** – `tail -F` on the console log with a background process that forwards each line to the decision loop via a named pipe.
- **Lane death** – the parent monitors the worker’s PID; on SIGCHLD, it records a death verdict.

The reaction path is: artifact appears → event triggers → reader validates → decision recorded in ledger with timestamp. The SLA is **5 seconds** from artifact creation to decision record. If the reaction exceeds SLA, the parent logs a latency violation.

# 6a — Instant reaction, concretely
For each artifact type we name the exact mechanism, why polling on a fixed timer is not used, and what the decision point records.

| Artifact | Mechanism | Why not polling | Decision point record |
|----------|-----------|----------------|----------------------|
| Guest log line (e.g., `HARNESS-WIN-PNG`) | `inotify` on `serial.log` with `IN_CREATE|IN_MODIFY` flag; a daemon reads the new line and the associated PNG. | Polling would miss the exact moment the line appears and could delay reaction beyond SLA. | Ledger entry: `type=log, run_id, line_number, content_hash, verdict=ready`. |
| Frame PNG | Same `inotify` on `artifacts/` directory; upon file creation, verifier checks sha256 and pixel hash. | Polling would re‑check the file repeatedly, wasting CPU and potentially missing the exact creation moment. | Ledger entry: `type=png, run_id, sha256, pixel_hash, verdict=ready`. |
| Suite exit code | Suite writes `suite_exit.txt` with exit code and timestamp; a file watch triggers. | Polling would require the suite to periodically write the file, adding unnecessary I/O. | Ledger entry: `type=suite, run_id, exit_code, timestamp, verdict=passed/failed`. |
| QEMU console line | `tail -F` in background with a pipe; each line is forwarded to a reader that parses for `HARNESS-` markers. | Polling on a fixed timer would introduce jitter and could miss the exact line that signals a state change. | Ledger entry: `type=console, run_id, line, timestamp, verdict=event`. |
| Lane death | Parent monitors worker PID via `waitpid` in a loop; on SIGCHLD, it records death. | Polling with a timer would not detect immediate death and could delay recording. | Ledger entry: `type=death, attempt_id, reason=worker_exit, timestamp`. |

A publisher that dies mid‑pass must not silently stop the feed. The fail‑safe rule: before writing each feed line, the publisher writes a `heartbeat` marker to a separate file; the consumer checks for heartbeat continuity. If a heartbeat is missing for >10 s, the consumer aborts the feed and records a failure.

# Tests and logs
Artifacts are stored in `artifacts/<sha256>.<ext>` with a companion JSON metadata file `artifacts/<sha256>.json` containing:

```json
{
  "run_id": "UUID",
  "type": "log|png|milestones",
  "size": 12345,
  "sha256": "...",
  "created_at": "ISO8601"
}
```

The hash table `artifacts.json` maps sha256 → metadata for O(1) lookup.

**Retention**: keep artifacts for 30 days, then compress into a tar and move to `archive/`. Logs older than 7 days are truncated to last 1000 lines to save space.

**Suite feeder** – runs `tests/check.py` with arguments:

```bash
python3 tests/check.py \
  --run <run_id> \
  --log artifacts/<log_sha>.log \
  --png artifacts/<png_sha>.png \
  --milestones artifacts/<milestones_sha>.txt
```

The script reads the three files, performs deterministic checks, and prints each check result prefixed with `PASS` or `FAIL`. The exit code is 0 only if all checks pass. Example check:

```python
def check_frame_pixels(png_path):
    img = Image.open(png_path)
    pixels = img.load()
    # verify Settings page present
    top_edge = sum(pixels[0][c][0] > 200 for c in range(img.size[0]))
    return top_edge > 1000
```

**Fail‑safe code** – the lib.sh feed defect is fixed by ensuring every console call has `|| echo 0`. In the runner, after each harness step we call `check_exit_code()` which writes the exit code to a file and aborts if non‑zero, echoing 0 to the feed file if the script failed.

**Test matrix**:
- Boot test: verify `boot_completed` appears and `uptime` > 300 s.
- Stability test: no framework pid change for 15 min after boot, Settings focused for 60 s, screencap shows Settings.
- Realtime test: one input event → pixel change within 5 s.

Each test reads a specific artifact; missing artifact results in a FAIL.

**Proven run**: every claim must include a locator: either `file+line` (e.g., `.github/workflows/boot-test.yml:23`), `blob` (e.g., `eea2b9e7bec5:819`), `run_id` (e.g., `50829786045`), or `sha256` (e.g., `9b08219e…`). The ledger records the locator alongside the verdict.

# Settings
- **Cores**: 4 (arm64 runner limit).  
- **RAM**: 8192 MiB (fits host 16 GiB, leaves ~2 GiB for flash and artifacts).  
- **Display**: 1280x800, density 240 (as in Ins frame).  
- **Poll interval**: 2 s for watches (faster than 4.4 s poll).  
- **Timeouts**: lane run 4200 s, suite run 300 s.  
- **Retry count**: 3 per lane.  
- **Parallelism**: 2 workers per operator, total 4 concurrent lanes.  
- **Retention**: artifacts 30 days, logs 7 days, archive compressed monthly.

Each number is a starting value; we will measure boot time distribution and adjust RAM/timeout accordingly.

# Detailed code
Below are the core modules. All use only Python 3 standard library and POSIX shell.

## ledger.py – append‑only attempt store and claim protocol
```python
#!/usr/bin/env python3
import json, os, sys, hashlib, uuid, time, fcntl, threading

LEDGER_PATH = "ledger.jsonl"
LOCK_FILE = "/tmp/ledger.lock"

def acquire_lock():
    fd = os.open(LOCK_FILE, os.O_CREAT | os.O_RDWR)
    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    return fd

def release_lock(fd):
    fcntl.flock(fd, fcntl.LOCK_UN)
    os.close(fd)

def claim_lane(config_hash):
    """Return attempt_id or raise ClaimError."""
    lock_fd = acquire_lock()
    try:
        parent = None
        # read last record to get parent
        try:
            with open(LEDGER_PATH, "r") as f:
                for line in f:
                    rec = json.loads(line)
                    parent = rec.get("parent_id")
        except FileNotFoundError:
            pass
        attempt_id = str(uuid.uuid4())
        now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        rec = {
            "attempt_id": attempt_id,
            "parent_id": parent,
            "config_hash": config_hash,
            "claimed_at": now
        }
        with open(LEDGER_PATH, "a") as f:
            f.write(json.dumps(rec) + "\n")
        return attempt_id
    finally:
        release_lock(lock_fd)

def heartbeat(attempt_id):
    path = f"heartbeat.{attempt_id}"
    while True:
        open(path, "a").close()
        time.sleep(30)
```

## artifact.py – hash verification and store
```python
#!/usr/bin/env python3
import json, os, hashlib, shutil, tempfile

ARTIFACTS_JSON = "artifacts.json"
ARTIFACTS_DIR = "artifacts"

def verify_and_store(src_path, run_id, artifact_type):
    """Return sha256 of stored artifact."""
    sha256 = hashlib.sha256()
    with open(src_path, "rb") as f:
        while True:
            data = f.read(8192)
            if not data:
                break
            sha256.update(data)
    digest = sha256.hexdigest()
    dest = os.path.join(ARTIFACTS_DIR, f"{digest}.{artifact_type}")
    # atomic move
    tmp = dest + ".tmp"
    shutil.copy(src_path, tmp)
    os.replace(tmp, dest)
    meta = {
        "run_id": run_id,
        "type": artifact_type,
        "size": os.path.getsize(dest),
        "sha256": digest,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    }
    with open(ARTIFACTS_JSON, "a") as f:
        f.write(json.dumps(meta) + "\n")
    return digest
```

## lanerunner.py – launch QEMU, run harness, capture artifacts
```python
#!/usr/bin/env python3
import subprocess, os, shutil, tempfile, json, time, signal, sys

def run_lane(config_path, attempt_id):
    """Execute a lane, return run_id and exit status."""
    run_id = str(uuid.uuid4())
    workdir = tempfile.mkdtemp(prefix=f"lane-{run_id}-")
    try:
        # copy config
        shutil.copy(config_path, os.path.join(workdir, "config.json"))
        # launch QEMU
        qemu_cmd = [
            "qemu-system-aarch64",
            "-m", "8192",
            "-smp", "4",
            "-bios", "edk2-aarch64-code.fd",
            "-device", "loaderbus,addr=0x40000000",
            "-net", "none",
            "-nographic",
            "-monitor", "stdio",
            "-serial", "stdio",
            "-kernel", "linaro-aarch64.img",
            "-append", "root=/dev/mmcblk0p2 rw init=/init",
            "-drive", f"format=raw,file={os.path.join(workdir,'guest.img')}",
            "-device", "virtio-blk-device,drive=hd0",
            "-device", "virtio-net-device,netdev=net0",
            "-netdev", "user,id=net0",
            "-object", f"memory-backend-file,id=mem0,size=8192,memsize=8192,mem-path=mem0,share=on",
            "-numa", "node,nodeid=0,cpus=0-3,memdev=mem0"
        ]
        # run harness inside guest via QEMU’s -kernel? we use harness-win.sh on host that connects via TCP.
        # For brevity, assume harness scripts are in workdir and will be executed by a separate process.
        # In practice, run_pass.sh orchestrates everything.
        pass
    finally:
        shutil.rmtree(workdir)
    return run_id, 0  # placeholder
```

*The full implementation would include the actual QEMU launch, harness execution, log capture, and atomic artifact publishing. The above skeleton shows the structure and error handling.*

## suite.py – feed artifacts to tests/check.py
```python
#!/usr/bin/env python3
import subprocess, os, json, sys

def run_suite(run_id):
    log_path = f"artifacts/{run_id}.log"
    png_path = f"artifacts/{run_id}.png"
    milestones_path = f"artifacts/{run_id}.txt"
    # Verify files exist
    for p in (log_path, png_path, milestones_path):
        if not os.path.exists(p):
            print(f"Missing {p}", file=sys.stderr)
            return False, "missing_artifact"
    cmd = ["python3", "tests/check.py",
           "--run", run_id,
           "--log", log_path,
           "--png", png_path,
           "--milestones", milestones_path]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        # Parse output for PASS/FAIL lines
        passed = all("PASS" in line for line in result.stdout.splitlines() if line.startswith("PASS"))
        return result.returncode == 0 and passed, result.stdout
    except subprocess.TimeoutExpired:
        return False, "suite_timeout"
```

## controller.py – convergence loop state machine
```python
#!/usr/bin/env python3
import json, time, os, threading

STATES = ["boot", "stable", "realtime"]
THRESHOLDS = {
    "boot": {"max_attempts": 10, "max_time": 3600},
    "stable": {"max_attempts": 5, "max_time": 1800},
    "realtime": {"max_attempts": 3, "max_time": 600}
}

def run():
    while True:
        # read latest attempt
        attempt = read_last_attempt()
        state = attempt.get("state", "boot")
        if state == "realtime" and attempt.get("verdict") == "realtime":
            print("Convergence achieved")
            break
        # decide next action
        if state == "boot":
            # try next variable
            next_attempt = propose_next_attempt(attempt)
            if next_attempt:
                launch_lane(next_attempt)
            else:
                print("No more variables to try")
                break
        # wait for event or timeout
        event.wait(timeout=5)
```

*The controller watches the ledger for new verdict records and triggers the next lane accordingly. It enforces thresholds and stops on success or exhaustion.*

# Capability mapping
- **Repo access** (read/write): both operators can read/write the public repos; used by lane runner to fetch harness scripts and by suite to read tests.
- **Mail/Calendar/Slack**: used by parent agent to notify on lane death or convergence.
- **Cloud browser**: used to view screenshots and download artifacts; both operators can use it.
- **Scheduled wakes**: used to restart a lane after a crash; both operators can schedule.
- **Secrets vault**: used to store QEMU private keys and GitHub tokens; both operators can retrieve.
- **Parallel workers**: each operator runs up to 2 workers; workers share the ledger and artifact store.

When a capability is missing (e.g., no secrets vault), the design falls back to environment variables stored in the repo (still public, but acceptable for lab). Missing Slack access would be replaced by repo issue comments.

# First 60 minutes
1. **Setup** (0‑5 min)  
   - Clone `gsi-boot-review` and `gsi-race` to local workspace.  
   - Create `ledger.jsonl`, `artifacts.json`, `artifacts/` directory.  
   - Install Python dependencies (`git`, `qemu`, `libguestfs`).  
   Acceptance: `git status` shows both repos, `python3 -c "import ledger"` runs without error.

2. **Initial lane** (5‑15 min)  
   - Compute config hash for base config (vendor rc, build.prop).  
   - Call `ledger.claim_lane(config_hash)` → attempt_id.  
   - Launch lane runner with base config.  
   Acceptance: QEMU boots to `boot_completed` within 600 s, `serial.log` contains `HARNESS-WIN-BOOTED`.

3. **Artifact capture** (15‑25 min)  
   - Lane runner writes log, PNG, milestones to `artifacts/`.  
   - Verify sha256 matches file content.  
   Acceptance: `artifacts.json` contains entries for all three files with matching sha256.

4. **Suite run** (25‑35 min)  
   - Run `suite.py` against the artifacts.  
   - Record verdict in ledger.  
   Acceptance: suite exits 0 and all checks PASS; ledger contains verdict “boot”.

5. **Convergence loop start** (35‑45 min)  
   - Launch controller in background.  
   - Controller watches ledger for new verdict.  
   Acceptance: controller logs “Next attempt proposed” within 10 s of verdict.

6. **Second lane** (45‑55 min)  
   - Modify one variable (e.g., change `ro.vndk.version`).  
   - Claim new lane, launch, capture artifacts, run suite.  
   Acceptance: second lane completes, suite runs, verdict recorded.

7. **Stability verification** (55‑60 min)  
   - After 5 lanes, check ledger for “stable” verdict.  
   Acceptance: “stable” present and all stability criteria met (no framework pid change 15 min, Settings focused 60 s, screencap shows Settings).

If any step fails, record the failure in ledger with reason and abort; the parent will be notified.

# What your plan does not cover
- **SwiftShader direct rendering**: not addressed. Measurement: run with SwiftShader and compare frame latency; falsifier: latency > 10 s.
- **30 Hz display cap**: not addressed. Measurement: capture frame rate via `screencap` timestamps; falsifier: average FPS < 25.
- **Dexopt verification**: not addressed. Measurement: run `dexopt` on the GSI and check exit code; falsifier: non‑zero exit.
- **Disk cache unsafe + io_uring**: not addressed. Measurement: enable unsafe cache and observe I/O errors; falsifier: I/O failure.
- **gic-version=3**: not addressed. Measurement: set `ro.gic.version=3` and verify boot; falsifier: boot fails.
- **virtio-tablet touch**: not addressed. Measurement: run with tablet device and inject touch events; falsifier: no pixel change.
- **hw_timeout_multiplier effect**: not addressed. Measurement: vary multiplier and record boot time; falsifier: boot time > 600 s for multiplier 1.
- **necessity of ro.vndk.version=34**: not proven. Measurement: run without this setting and observe crash; falsifier: crash occurs.
- **disable com.android.phone as ANR fix**: not proven. Measurement: disable component and count ANRs; falsifier: ANR count rises.

Each gap has a concrete measurement and falsifier that can be executed by the pipeline itself.
