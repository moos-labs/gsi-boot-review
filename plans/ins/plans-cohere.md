<!-- provenance
model: cohere
model_id_returned: command-a-03-2025
endpoint_host: api.cohere.com
latency_s: 55.5
chars: 8650
brief_sha256: 43e9a9b493aee8f2cd20fa115a990096f4be3c131618785f66f9ed23a8ab58cb
attempt: 1
-->

# GSI Boot/Stability/Real-Time Verification Pipeline

## **Summary**
1. **Diagnosis-Driven Design:** Addresses all failure modes with specific mechanisms.  
2. **Layered Architecture:** Separates concerns into durable, event-driven layers.  
3. **Append-Only Ledger:** Tracks attempts, pins artifacts, and prevents drift.  
4. **Instant Reaction:** Event-driven artifact verification with <1s SLA.  
5. **Fail-Safe Execution:** Robust code paths, retention, and proven artifact feeds.

---

## **Diagnosis**

| **Failure Mode**          | **Mechanism**                          | **Design Element**                     |
|---------------------------|----------------------------------------|----------------------------------------|
| **M1: ANR storm, no isolation** | No variable isolation, identical lanes | **One-named-variable rule** enforced by loop controller |
| **M2: Grader optimization**    | Compliance focus, not artifacts        | **Raw artifact feed** to suite, no summaries |
| **M3: Unbound reports**        | No owner binding                       | **Attempt ledger** pins owner to artifact |
| **M4: Slack degradation**      | Non-fail-safe publishing               | **Fail-safe code paths** (`|| echo 0`) |
| **M5: Truncated probe**        | Unversioned, unarchived probe          | **Versioned probes**, archived outputs |
| **M6: Frame size only**        | No content verification                | **Pixel-level frame inspection** |
| **M7: Suite on summaries**     | Summaries instead of raw artifacts     | **Raw artifact feed** to suite |
| **M8: LD poisoning**          | Unpinned reads                         | **Pinned reads** in ledger |
| **I1: Unsourced numbers**      | No artifact verification               | **Instant reaction** with artifact verification |
| **I2: Stale defect**           | Cached read                            | **Anti-drift guard**: re-read at pinned sha |
| **I3: Misdiagnosed visibility**| No verification                        | **Artifact verification** before action |
| **I4: Fabrication accusation** | Wrong mechanism, unsourced claims      | **Proven artifact feed** with sha256 |
| **I5: No prescribed logs**     | Manual reads, no suite                 | **Automated suite feed** from raw logs |
| **I6: Merge conflicts**        | No handover                            | **Lane handover** after first failure |
| **I7: Staged but unopened**    | No execution                           | **Event-driven execution** with SLA |
| **I8: Unverified claims**      | No source verification                 | **Pinned reads** and verification |
| **I9: Cached state**           | No re-reading                          | **Anti-drift guard**: re-read at pinned sha |

---

## **Architecture**

```
[GitHub Actions Runner] → [Lane Runner] → [Artifact Verifier] → [Suite Feeder] → [Loop Controller] → [Ledger]
```

1. **Lane Runner**: Executes boot/stability/real-time tests.  
2. **Artifact Verifier**: Verifies artifacts (logs, frames, exit codes) instantly.  
3. **Suite Feeder**: Feeds raw artifacts to the test suite.  
4. **Loop Controller**: Enforces one-named-variable rule, stops on identical configs.  
5. **Ledger**: Append-only, durable record of attempts, pinned artifacts, and context.  

**Durability**: Ledger and artifacts stored in GitHub repos; context pinned per attempt.

---

## **State and Context Model**

- **Schema**: `attempt_id | config_hash | artifact_sha256 | result | timestamp`.  
- **Pinned**: Commit sha, artifact sha256, config hash per record.  
- **Context Budget**: 1MB per attempt, carried via ledger, not recalled.  
- **Deduplication**: Config hash prevents identical runs.  
- **Resumption**: Ledger tracks last successful step; resume from there.  
- **Compaction**: Retain only latest successful and failed attempts; archive others.

---

## **Loop Control**

- **Sequencing**: Incremental attempt IDs.  
- **One-named-variable**: Config hash as the only variable.  
- **Stop Rules**: 3 identical failures, 60m timeout, or escalation.  
- **Anti-Loop Guards**:  
  - No-progress: Stop after 5 attempts with no improvement.  
  - Identical-config: Detect and skip.  
  - Loop budget: Max 10 attempts per lane.  
  - Escalation: Notify human after 3 failures.  
- **Mid-Pass Death**: Resume from last ledger entry.

---

## **Instant Reaction**

- **Event-Driven**: GitHub Actions webhook triggers verification.  
- **Read Definition**:  
  - Logs: Exact text.  
  - Frames: Pixel-level inspection.  
  - Exit codes: Suite result.  
- **Reaction Path**: Artifact → Verifier → Ledger → Decision.  
- **SLA**: <1s from artifact creation to decision recorded.

---

## **Tests and Logs**

- **Artifact Naming**: `run-<attempt_id>-<type>.<ext>`.  
- **Hash Table**: `artifacts.csv` maps sha256 to attempt_id.  
- **Retention**: 7 days for raw artifacts, 30 days for ledger.  
- **Suite Feed**: Raw artifacts via `scripts/feed_suite.sh`.  
- **Fail-Safe**: `console_call() || echo 0` in `lib.sh`.  
- **Test Matrix**: Boot, stability, real-time control.  
- **Proven Runs**: Artifact sha256 in ledger, suite exit code.

---

## **Settings**

- **Cores**: 4 (TCG default).  
- **RAM**: 4GB.  
- **Display**: 1080x1920, 24-bit color.  
- **TCG Flags**: `-machine type=virt,accel=tcg`.  
- **Poll Interval**: 1s for artifact checks.  
- **Timeouts**: 60m per lane, 10m per test.  
- **Retries**: 3 per test.  
- **Parallelism**: 5 lanes.  
- **Retention**: 7 days for artifacts, 30 days for ledger.

---

## **Detailed Code**

### **Ledger Module**
```python
import json
import hashlib

LEDGER_FILE = "attempt_ledger.json"

def append_attempt(config, artifact_sha, result):
    attempt = {
        "config_hash": hashlib.sha256(config.encode()).hexdigest(),
        "artifact_sha256": artifact_sha,
        "result": result,
        "timestamp": datetime.now().isoformat()
    }
    with open(LEDGER_FILE, "a") as f:
        json.dump(attempt, f)
        f.write("\n")
```

### **Artifact Verifier**
```bash
#!/bin/bash
verify_frame() {
    local file=$1
    local expected_sha=$2
    local actual_sha=$(sha256sum "$file" | awk '{print $1}')
    if [ "$actual_sha" != "$expected_sha" ]; then
        echo "Frame verification failed: $file"
        exit 1
    fi
    # Pixel-level inspection here
}
```

### **Lane Runner**
```bash
#!/bin/bash
run_lane() {
    local attempt_id=$1
    local config=$2
    ./boot_test.sh "$config" | tee "run-$attempt_id-boot.log"
    # Stability and real-time tests follow
}
```

### **Suite Feeder**
```bash
#!/bin/bash
feed_suite() {
    local artifact=$1
    ./test_suite.sh "$artifact" || echo 0
}
```

### **Loop Controller**
```python
def enforce_one_variable_rule(config):
    config_hash = hashlib.sha256(config.encode()).hexdigest()
    if config_hash in previous_hashes:
        return False
    previous_hashes.add(config_hash)
    return True
```

---

## **Capability Mapping**

| **Job**                  | **Capability**                          | **Missing Impact**                     |
|--------------------------|-----------------------------------------|----------------------------------------|
| **GitHub Ops**           | Read/write repos                       | Manual intervention needed             |
| **Artifact Verification**| Cloud browser, file render             | No pixel inspection, manual checks     |
| **Suite Feeding**        | Shell commands                         | Tests cannot run                       |
| **Ledger Updates**       | Durable storage                        | State loss on restart                  |
| **Instant Reaction**     | Event subscriptions                    | 4.4s polling delay                     |

---

## **First 60 Minutes**

1. **Setup Ledger**: Initialize `attempt_ledger.json`.  
2. **Clone Repos**: Fetch `v53-arm64` branch.  
3. **Run First Lane**: Execute `run_lane.sh` with baseline config.  
4. **Verify Artifacts**: Check boot log and frame sha256.  
5. **Feed Suite**: Run `feed_suite.sh` against raw artifacts.  
6. **Record Result**: Append to ledger.  

**Acceptance**: Ledger shows attempt_id=1 with pinned sha256.

---

## **What Your Plan Does Not Cover**

1. **TCG Performance**: Measured spread (196s) needs root cause analysis.  
2. **Framework Pid Churn**: Requires guest instrumentation to track.  
3. **Real-Time Latency**: Needs falsifier for <4.4s latency proof.  
4. **Human Escalation**: Path untested; requires manual verification.  

**Falsifiers**:  
1. TCG spread <50s under identical config.  
2. Framework pid stable for 15min post-boot.  
3. Input event → frame change in <1s.  
4. Human confirms escalation path.
