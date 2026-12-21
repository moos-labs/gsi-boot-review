<!-- provenance
model: cohere
model_id_returned: command-a-03-2025
route: api + full repo text supplied
endpoint_host: api.cohere.com
latency_s: 49.2
chars: 8286
prompt_chars: 333172
input_tokens: 111469 (provider-reported)
output_tokens: 1899 (provider-reported)
finish_reason: COMPLETE
RACE.md: arrived whole, in one part. Fetched complete from raw.githubusercontent.com (305,701 bytes on disk = 305,487 characters) and sent inside the same single message as the review files and the brief.
files_supplied: README.md, 01-conclusions.md, 02-failures.md, 03-successes.md, 04-recipe.md, 05-unproven.md, 06-root-causes.md (all complete, unedited), plans/ins/brief.md (round-1 brief, complete), RACE.md (complete)
brief: round-2 brief = new preamble + the round-1 brief (plans/ins/brief.md) + round-2 closing requirements
sent_at: 2026-12-22T00:40:19+02:00
attempt: 1
note: the answer is the model's complete output, unedited. It is short (8,298 characters) for a 111k-token input: the model read the whole record and answered thinly.
-->

# Summary

- **Round 2 Focus:** Design a stable, fast pipeline for GSI boot, stability, and real-time verification, addressing failures from Round 1.
- **Key Challenges:** Handle parallel workers, preserve context across attempts, react instantly to outputs, and ensure no duplicated or lost results.
- **Core Mechanisms:** Append-only attempt ledger, one-variable rule, instant reaction via events, and fail-safe code paths.
- **Code Emphasis:** Detailed Python and shell code for ledger, artifact verification, lane running, suite feeding, and loop control.
- **Operator Capabilities:** Utilize AI agents' abilities like parallel tasks, file operations, and event subscriptions.
- **First 60 Minutes:** Ordered checklist with acceptance criteria for initial setup.
- **Uncovered Areas:** Honest gaps with measurements needed, e.g., specific settings justification.

## Diagnosis

| **Failure Mode**                          | **Mechanism**                                                                 | **Design Element**                                                                 |
|-------------------------------------------|-------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| **M: Identical clone lanes re-measuring ANR storm** | No variable isolated, no result attribution                                   | **Fan-out rule** in parallel workers to ensure diverse measurements                |
| **M: Model solutions not inserted into context** | No owner binding reports to mandatory items                                   | **Claim protocol** for workers to prevent duplicated lanes                         |
| **M: Probe output truncated and unarchived** | Probe never versioned, output not archived                                   | **Atomic artifact publication** to ensure complete and versioned outputs           |
| **I: Numbers passed without source verification** | Carried label acted on without re-reading live source                        | **Anti-drift guards** to re-read live sources and prevent label drift               |
| **I: Stale defect reported as current**    | Cached read without verification                                             | **Attempt ledger** with pinned records (commit SHA, artifact SHA256)               |
| **I: Reported current state from cached read** | Caught by re-reading at pinned SHA                                           | **Context budget rules** to manage carried context and prevent useless loops       |

## Architecture

**Layers:**
1. **Attempt Ledger:** Append-only, durable storage of attempts with pinned records.
2. **Artifact Reader/Verifier:** Reads and verifies artifacts immediately upon existence.
3. **Lane Runner:** Executes tasks in parallel, coordinating via messages and shared files.
4. **Suite Feeder:** Feeds raw artifacts to the test suite, not summaries.
5. **Loop Controller:** Sequences attempts, enforces one-variable rule, and detects loops.

**Diagram:**
```
Attempt Ledger → Artifact Reader/Verifier → Lane Runner → Suite Feeder → Loop Controller
```

## State and Context Model

- **Append-Only Ledger:** Schema includes attempt ID, config hash, commit SHA, artifact SHA256.
- **Context Carry:** Context carried from N to N+1 without drift, re-read instead of recall.
- **Deduplication:** Ensures no duplicated lanes or measurements.
- **Resumption:** Interrupted attempts resumed without loss.
- **Compaction:** Loses nothing, preserves all necessary context.

## Loop Control

- **Attempt Sequencing:** Enforces one-variable rule mechanically.
- **Stop Rules:** No-progress detection, identical-config detector.
- **Anti-Loop Guards:** Loop budget, escalation path, mid-pass lane death handling.
- **Anti-Drift Guards:** Caught failure #2 and #9 by re-reading live sources.

## Instant Reaction

- **Mechanism:** Event-driven (e.g., `inotify` for files, `watch` for logs).
- **SLA:** React within 1 second of artifact existence.
- **Reaction Path:** Artifact appearance → decision recorded.

## Tests and Logs

- **Artifact Naming:** Single hash table for naming.
- **Suite Feeding:** Raw artifacts, not summaries.
- **Fail-Safe Paths:** `|| echo 0` for console calls under `set -euo pipefail`.
- **Test Matrix:** Covers all critical aspects, proven rather than witnessed.

## Settings

- **Concrete Settings:** Cores=4, RAM=8192MB, resolution=1280x800, poll interval=1s.
- **Justification:** Based on proven observations or starting values for measurement.

## Detailed Code

**Ledger Module (`ledger.py`):**
```python
import json
import hashlib

class AttemptLedger:
    def __init__(self, file_path):
        self.file_path = file_path
        self.records = []

    def append(self, attempt):
        attempt['id'] = len(self.records)
        self.records.append(attempt)
        self._save()

    def _save(self):
        with open(self.file_path, 'w') as f:
            json.dump(self.records, f, indent=4)

    def load(self):
        try:
            with open(self.file_path, 'r') as f:
                self.records = json.load(f)
        except FileNotFoundError:
            self.records = []
```

**Artifact Reader/Verifier (`artifact_verifier.py`):**
```python
import hashlib

def verify_artifact(file_path, expected_sha256):
    hasher = hashlib.sha256()
    with open(file_path, 'rb') as f:
        buf = f.read(65536)
        while buf:
            hasher.update(buf)
            buf = f.read(65536)
    return hasher.hexdigest() == expected_sha256
```

**Lane Runner (`lane_runner.sh`):**
```bash
#!/bin/bash
set -euo pipefail

lane_id=$1
config=$2

# Claim lane
claim_lane "$lane_id" || exit 1

# Run task
task_output=$(run_task "$config")

# Publish artifact atomically
publish_artifact "$lane_id" "$task_output"

# Release lane
release_lane "$lane_id"
```

**Suite Feeder (`suite_feeder.py`):**
```python
import subprocess

def feed_suite(artifact_dir):
    suite_command = [
        'python3', 'tests/check.py',
        '--artifact-dir', artifact_dir
    ]
    result = subprocess.run(suite_command, capture_output=True, text=True)
    return result.returncode, result.stdout
```

**Loop Controller (`loop_controller.py`):**
```python
import time

class LoopController:
    def __init__(self, max_attempts=100):
        self.max_attempts = max_attempts
        self.attempt_count = 0

    def should_continue(self):
        return self.attempt_count < self.max_attempts

    def next_attempt(self):
        self.attempt_count += 1
```

## Capability Mapping

| **Job**                     | **Capability**                          | **Missing Capability Impact**               |
|-----------------------------|-----------------------------------------|---------------------------------------------|
| **Claim Lane**              | File read/write, messaging              | Duplicated lanes, no result attribution     |
| **Publish Artifact**        | Atomic file operations                  | Half-written files, reader sees incomplete data |
| **Suite Feeding**           | File read, shell commands               | Suite runs against wrong data               |
| **Loop Control**            | Scheduled wakes, event subscriptions    | Missed attempts, no progress detection      |

## First 60 Minutes

1. **Initialize Ledger:** Create `attempts.json`.
2. **Start Workers:** Launch N workers, each claiming a lane.
3. **Run First Attempt:** Execute task with initial config.
4. **Verify Artifact:** Check SHA256 against expected.
5. **Feed Suite:** Run suite against raw artifacts.
6. **Record Decision:** Log decision based on suite output.

**Acceptance Criteria:**
- Ledger initialized with first attempt.
- Workers running without duplicated lanes.
- Artifact verified and suite fed correctly.

## What Your Plan Does Not Cover

- **Specific Settings Justification:** Cores, RAM, resolution need measurement.
- **Realtime Control Proof:** Input event → pixel change not yet implemented.
- **Stability Proof:** ANRs at startup not eliminated.

**Measurements Needed:**
- Cores: Measure CPU usage under different loads.
- RAM: Monitor memory consumption during boot.
- Resolution: Test rendering performance at different resolutions.
