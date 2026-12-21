# Round 3 plan — groq / qwen/qwen3.8-27b

Route: API-full-text (round 3, highest free models, Moos side). Date: 2026-12-22.
Links given to the model: https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race
Read scope actually pasted into the prompt: gsi-boot-review README + 01-conclusions..07-quarters FULL; RACE.md verbatim head chars 0..2500 + verbatim latest tail chars 302987..305487 of 305487 total; middle omitted for context/rate limits.
Verification by Moos: read-claims verified on distinctive values: frame_sha_9b08219e, pid_churn_5874_8857_11929, run_50829786045, cites_review_files, cites_RACE.
Prior failed attempts in this slot: qwen/qwen3.8-27b (RACE head12000+tail12000): HTTP 413 {"error":{"message":"Request too large for model `qwen/qwen3.8-27b` in organization `<id-redacted>` service tier `on_demand` on input tokens per minute (ITPM): Limit 7000, Requested 11981, please reduce your message size and try again. Need more tokens? Upgrade to Dev Tier today at https://console.groq.com/settings/billing","type":"tokens","code":"rate_limit_exceeded"}} 

---

# GSI TCG Stability & Realtime Control Plan (v1.0)

**Status:** DRAFT FOR IMMEDIATE EXECUTION
**Scope:** QEMU TCG on GitHub Actions arm64 runners. No KVM. No x86. No paid services.
**Security Context:** Lab recipe only. `insecure_adb=1`, SELinux permissive. Not shippable.
**Primary Goal:** Achieve **Stability** (no framework PID churn, stable UI focus) and **Realtime Control** (input -> pixel change < 500ms) on LineageOS 23.2 GSI (arm64).

---

## 1. Context, Definitions, and Evidence Grades

### 1.1 Compact Context
The current state of `moos-labs/gsi-boot-review` and `moos-labs/gsi-race` indicates a system that boots to `boot_completed` but fails stability due to `system_server` (framework) PID churn (5874 -> 8857 -> 11929 in ~500s). Previous attempts failed due to:
1.  **Drift:** Optimizing grader scripts (`check.py`) instead of guest state.
2.  **Stale Labels:** Acting on cached assumptions (e.g., "identical on main") without re-reading pinned refs.
3.  **Unisolated Variables:** Running 5 identical clone lanes, yielding no causal data.
4.  **Probe Defects:** Truncated `dumpsys` output, unarchived raw logs, and false-PASS logic in the test suite.

### 1.2 Owner Definitions
*   **Moos (M):** Primary executor for boot configuration, QEMU flags, and host-side transport. Owns `moos-labs/gsi-boot-test`.
*   **Ins (I):** Primary executor for guest-side probes, suite logic, and artifact validation. Owns `ins-labs` harness.
*   **Muhammad:** Final judge. Declares winners based on artifact evidence, not testimony.

### 1.3 Evidence Grades (Strict)
*   **Proven:** Artifact/code locator provided (file+line, blob sha, run ID, or sha256 of artifact). *No locator = No Proven.*
*   **Witnessed:** Testimony with citation, no public artifact.
*   **Reported Only:** Stated in records, artifact not re-checked.
*   **Unproven:** Hypothesis with expected effect and falsifier.
*   **Inference:** Deduction labeled as such, resting on specific observation.

### 1.4 Key Evidence from Repos
*   **Boot Config (Proven):** `vendor rc` exports `LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64` and sets `ro.vndk.version=34`. Source: `moos-labs/gsi-boot-test/.github/workflows/boot-test.yml` (branch `v53-arm64`).
*   **Stability Failure (Proven):** Framework PID changed 3 times in uptime 896–1392s. Source: `gsi-boot-review/01-conclusions.md` item 6, Run `50829786045`.
*   **Display Success (Proven):** Wallpaper frame captured, 350725B, sha256 `9b08219e...`. Source: `gsi-boot-review/01-conclusions.md` item 5.
*   **Suite Defect (Proven):** `check.py` previously passed false positives (e.g., `boot_completed=1` then `=0`). Fixed in blob `1e29023f`. Source: `gsi-boot-review/01-conclusions.md` item 10.

---

## 2. Architecture by Layer

### Layer 1: Host Runner (GitHub Actions arm64)
*   **Runner:** `ubuntu-24.04-arm64` (or equivalent long-lived ~6h runner).
*   **Constraints:** No `/dev/kvm`. TCG only. Egress via HTTP proxy.
*   **Setup:**
    ```bash
    # Install QEMU if not pre-installed (verify version)
    sudo apt-get update && sudo apt-get install -y qemu-system-arm qemu-utils
    # Verify TCG mode
    qemu-system-aarch64 --help | grep -i tcg
    ```

### Layer 2: QEMU TCG Configuration
*   **CPU:** `cortex-a76` (matches GSI target).
*   **Cores:** 4 (Proven in `04-recipe.md`).
*   **RAM:** 8192 MB.
*   **Display:** `ramfb` (Proven in `04-recipe.md`). *Do not use virtio-gpu yet; isolate variables.*
*   **Network:** `user` mode with `hostfwd` for ADB.
*   **Flags:**
    ```bash
    qemu-system-aarch64 \
      -machine virt,highmem=on \
      -cpu cortex-a76 \
      -smp 4 \
      -m 8192 \
      -display none \
      -vga none \
      -device ramfb \
      -netdev user,id=n0,hostfwd=tcp:127.0.0.1:5555-:5555 \
      -device virtio-net-device,netdev=n0 \
      -drive file=gsi.img,format=raw,if=virtio \
      -serial stdio \
      -monitor unix:/tmp/qemu-monitor.sock,server,nowait \
      -pidfile /tmp/qemu.pid
    ```
*   **Why:** `ramfb` is the proven display backend in Run `50829786045`. `cortex-a76` matches the GSI's expected CPU features.

### Layer 3: Guest Init & Properties
*   **Image:** `ins-labs/lineageos-23.2-gsi-libhwui-fix` v2026.05.24 (Byte-identical SHA gate).
*   **Vendor RC Modifications (Proven):**
    *   `export LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64`
    *   `ro.vndk.version=34`
*   **Setup Wizard:** Disabled (`wizard_in_disabled_list=1`).
*   **ADB:** `insecure_adb=1` (Lab only).
*   **SELinux:** Permissive (Lab only).

### Layer 4: Framework & Stability
*   **Target:** `system_server` PID stability.
*   **Metric:** No PID change for 15 minutes after `boot_completed`.
*   **Current Failure:** PID churn (5874 -> 8857 -> 11929).
*   **Hypothesis:** Binder/Ashmem issues or VNDK mismatch.
*   **Action:** Isolate `ro.vndk.version=34` vs `35`/`36`.

### Layer 5: Display & Input
*   **Display:** `ramfb` framebuffer.
*   **Input:** `virtio-tablet` (Unproven, next step).
*   **Capture:** `screencap` via ADB.
*   **Validation:** Chunk-chain PNG validator (Proven fix in `check.py`).

### Layer 6: Bridge & Transport
*   **ADB:** Direct TCP `127.0.0.1:5555` (Host) -> `:5555` (Guest).
*   **Latency Budget:** < 500ms for input->pixel.
*   **Auth:** None (insecure_adb).

### Layer 7: Logging & Test Suite
*   **Logs:** `serial.log` (QEMU stdio), `logcat` (Guest), `host.log` (QEMU stderr).
*   **Suite:** `tests/check.py` (Shared, LLM-free).
*   **Artifacts:** Raw PNGs, raw logs, PID sequences.

---

## 3. Sequenced Execution Plan

### Step 0: Context & Suite Reset (Immediate)
1.  **Rebase Harness:** Moos rebases `moos-labs/gsi-boot-test` harness branches onto `main` to pick up `feed_size()` fix (blob `73e8649f`) and `settings_resumed` window test (line 369).
2.  **Suite Validation:** Ins runs `tests/check.py` against the *last known good* artifact (Run `50829786045` wallpaper PNG) to confirm the suite passes a valid PNG and fails a corrupted one.
3.  **Artifact Archive:** Both agents archive the raw `serial.log` and `logcat` from Run `50829786045` to `evidence/` in their respective repos.

### Step 1: Stability Isolation (Variable: VNDK Version)
*   **Goal:** Determine if `ro.vndk.version=34` is causing framework churn.
*   **Lanes:**
    *   **Lane A (Control):** `ro.vndk.version=34` (Current Proven Config).
    *   **Lane B (Test):** `ro.vndk.version=35` (Hypothesis: VNDK v36 APEX missing causes crash).
*   **Isolation:** Only `ro.vndk.version` changes. All other QEMU flags, image bytes, and guest props identical.
*   **Duration:** 20 minutes post-boot.
*   **Pass/Fail Gate:**
    *   **PASS:** `system_server` PID unchanged for 15 minutes.
    *   **FAIL:** PID change detected.
*   **Evidence:** `ps -ef | grep system_server` timestamped every 10s.

### Step 2: Binder/Ashmem Check (Variable: Kernel Config)
*   **Goal:** Verify `binderfs` is mounted and `CONFIG_ANDROID_BINDERFS` is enabled.
*   **Command:** `mount | grep -E 'binder|ashmem'` and `zcat /proc/config.gz | grep CONFIG_ANDROID_BINDERFS`.
*   **Lane:** Single lane, same config as Lane A.
*   **Pass/Fail Gate:**
    *   **PASS:** `binder` mounted on `/dev/binder`, `CONFIG_ANDROID_BINDERFS=y`.
    *   **FAIL:** Missing mount or config.
*   **Evidence:** Raw command output archived.

### Step 3: Realtime Control (Variable: Input Latency)
*   **Goal:** Prove one input event causes visible pixel change in < 500ms.
*   **Setup:**
    *   Install `virtio-tablet` in QEMU.
    *   Enable `touch` in guest.
    *   Open Settings app (stable focus).
*   **Test:**
    1.  Capture baseline frame (T0).
    2.  Send `input tap 640 400` via ADB.
    3.  Capture next frame (T1).
    4.  Compare pixels.
*   **Pass/Fail Gate:**
    *   **PASS:** Pixel change detected in T1, `T1 - T0 < 500ms`.
    *   **FAIL:** No change or latency > 500ms.
*   **Evidence:** Timestamped frames, `input` command log, pixel diff report.

### Step 4: Drawing App (Variable: App Installation)
*   **Goal:** Install free drawing app, draw stickman, capture screenshot.
*   **Prerequisite:** Stability (Step 1) and Realtime (Step 3) must PASS.
*   **App:** `com.example.drawing` (Free, open-source).
*   **Test:**
    1.  `adb install drawing.apk`.
    2.  Launch app.
    3.  Draw stickman via `input swipe`.
    4.  `screencap` to PNG.
*   **Pass/Fail Gate:**
    *   **PASS:** PNG shows stickman, install-to-screenshot time < 30s.
    *   **FAIL:** App crash, no drawing, or timeout.
*   **Evidence:** APK SHA, install log, final PNG.

### Stop/Continue Gates
*   **Doom Criteria:**
    *   3 consecutive lanes with framework PID churn > 2 times in 15 min.
    *   QEMU crash or guest kernel panic.
    *   Suite false-PASS detected (suite passes invalid artifact).
*   **Lane Lifetime:** Max 6 hours. If no progress in 2 hours, kill lane and re-evaluate.
*   **Quarter Check:** Every 15 minutes, both agents must post a status update with *new* artifact evidence. No updates = lane paused.

---

## 4. Context, Test, and Log Preservation

### 4.1 Single Source of Truth
*   **Repo:** `moos-labs/gsi-race` (Shared instructions).
*   **Context File:** `RACE.md` (Updated every quarter hour).
*   **Suite:** `tests/check.py` (Shared, LLM-free).

### 4.2 Raw Artifact Archiving
*   **Location:** `evidence/` in both repos.
*   **Naming:** `run-{ID}-{timestamp}-{variable}.log/png`.
*   **Hashing:** Every artifact must have a SHA256 hash recorded in `artifacts.md`.

### 4.3 Pinned-Ref Reads
*   **Rule:** All code reads must specify the commit SHA.
*   **Example:** `lib.sh` at `73e8649f` (main), not "current main".

### 4.4 Suite Against Raw Evidence
*   **Rule:** `check.py` must run against *raw* guest artifacts (PNGs, logs), not summarized reports.
*   **Validation:** Suite must fail on corrupted PNGs (chunk-chain check) and false-PASS scenarios (boot_completed flip).

### 4.5 Moos+Ins Split
*   **Moos:**
    *   Owns QEMU launch, host-side logs, ADB transport.
    *   Posts host-side evidence (QEMU stderr, serial.log).
*   **Ins:**
    *   Owns guest-side probes, suite logic, artifact validation.
    *   Posts guest-side evidence (logcat, PNGs, PID sequences).
*   **Reviewer:** The other agent reviews the first agent's evidence.
*   **Coordinator:** Muhammad (final judge).

### 4.6 Ownership Checklists
*   **Moos Checklist:**
    *   [ ] QEMU launched with correct flags.
    *   [ ] Host logs archived.
    *   [ ] ADB connection verified.
*   **Ins Checklist:**
    *   [ ] Guest boot completed.
    *   [ ] Logcat captured.
    *   [ ] PNGs captured and validated.
    *   [ ] Suite run against artifacts.

### 4.7 Instant Reading & Reaction
*   **Poll Interval:** 15 seconds for ADB status, 1 minute for log tail.
*   **Event Hooks:** GitHub Actions webhook for new artifacts.
*   **Latency Budget:** < 5s from artifact creation to suite execution.

---

## 5. Anti-Drift Rules

1.  **No Metric Without Terminal State:** Every metric must have a clear PASS/FAIL condition.
2.  **No Carried Label Without Re-Read:** All assumptions must be re-verified against pinned refs.
3.  **No Quarter Without Landed Guest-Side Change:** Each 15-minute quarter must produce a new guest-side artifact (log, PNG, PID sequence).
4.  **Falsifier for Every Hypothesis:** Every hypothesis must have a specific test that can disprove it.
5.  **Kill Criteria for Useless Loops:** If a lane produces no new evidence for 2 hours, kill it.

---

## 6. Realtime Control Route

### 6.1 Transport Options (Ranked)
1.  **ADB TCP (Proven):** `adb connect 127.0.0.1:5555`. Low latency, simple.
2.  **WebSocket (Unproven):** Higher overhead, more complex.
3.  **Raw TCP (Unproven):** Lowest latency, but requires custom protocol.

### 6.2 Auth
*   **ADB:** `insecure_adb=1` (No auth).
*   **WebSocket:** Token-based (Unproven).

### 6.3 Drawing Only After Gates Pass
*   **Gate 1:** Stability (No PID churn).
*   **Gate 2:** Realtime (Input -> Pixel < 500ms).
*   **Action:** Install drawing app, draw stickman, capture screenshot.

---

## 7. Risks, Security, and Abandonment Criteria

### 7.1 Risks
*   **TCG Performance:** QEMU TCG is slow. Boot times may exceed 10 minutes.
*   **Memory Pressure:** 8GB RAM may be insufficient for heavy apps.
*   **Network Latency:** GitHub Actions runners may have high network latency.

### 7.2 Security Caveats
*   **Insecure ADB:** `insecure_adb=1` allows any host to connect. **Lab only.**
*   **SELinux Permissive:** No security enforcement. **Lab only.**
*   **No KVM:** No hardware virtualization. **Performance risk.**

### 7.3 Abandonment Criteria
*   **Abandon TCG if:**
    *   Boot time > 15 minutes consistently.
    *   Framework PID churn > 5 times in 15 minutes despite VNDK isolation.
    *   Realtime latency > 2 seconds consistently.
    *   QEMU crashes > 3 times per hour.

---

## 8. Detailed Code Snippets

### 8.1 QEMU Launch Script (`launch_qemu.sh`)
```bash
#!/bin/bash
set -euo pipefail

IMAGE_PATH="gsi.img"
SERIAL_LOG="serial.log"
QEMU_PID_FILE="/tmp/qemu.pid"

# Launch QEMU
qemu-system-aarch64 \
  -machine virt,highmem=on \
  -cpu cortex-a76 \
  -smp 4 \
  -m 8192 \
  -display none \
  -vga none \
  -device ramfb \
  -netdev user,id=n0,hostfwd=tcp:127.0.0.1:5555-:5555 \
  -device virtio-net-device,netdev=n0 \
  -drive file=$IMAGE_PATH,format=raw,if=virtio \
  -serial stdio \
  -monitor unix:/tmp/qemu-monitor.sock,server,nowait \
  -pidfile $QEMU_PID_FILE \
  > $SERIAL_LOG 2>&1 &

echo "QEMU launched with PID $(cat $QEMU_PID_FILE)"
```

### 8.2 ADB Connect & Probe (`probe_guest.sh`)
```bash
#!/bin/bash
set -euo pipefail

ADB_HOST="127.0.0.1"
ADB_PORT="5555"

# Connect
adb connect $ADB_HOST:$ADB_PORT

# Wait for boot
adb wait-for-device

# Check boot_completed
BOOT_COMPLETED=$(adb shell getprop sys.boot_completed)
if [ "$BOOT_COMPLETED" != "1" ]; then
  echo "Boot not completed"
  exit 1
fi

# Capture PID sequence
for i in {1..15}; do
  PID=$(adb shell ps -ef | grep system_server | awk '{print $2}')
  echo "Time: $(date +%s), PID: $PID"
  sleep 10
done

# Capture screenshot
adb exec-out screencap -p > screenshot.png
echo "Screenshot captured: $(sha256sum screenshot.png | awk '{print $1}')"
```

### 8.3 Test Suite (`tests/check.py`)
```python
import hashlib
import struct
import zlib
import sys

def validate_png_chunk_chain(data):
    """Validate PNG chunk chain and CRCs."""
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        return False, "Invalid PNG signature"
    
    pos = 8
    while pos < len(data):
        if pos + 8 > len(data):
            return False, "Truncated chunk header"
        
        length = struct.unpack('>I', data[pos:pos+4])[0]
        chunk_type = data[pos+4:pos+8]
        
        if pos + 12 + length > len(data):
            return False, "Truncated chunk data"
        
        chunk_data = data[pos+8:pos+8+length]
        crc = struct.unpack('>I', data[pos+8+length:pos+12+length])[0]
        
        # Verify CRC
        calc_crc = zlib.crc32(chunk_type + chunk_data) & 0xffffffff
        if calc_crc != crc:
            return False, f"CRC mismatch in chunk {chunk_type}"
        
        pos += 12 + length
        
        if chunk_type == b'IEND':
            break
    
    return True, "Valid PNG"

def check_boot_completed(log_content):
    """Check if boot_completed is 1 in the last line."""
    lines = log_content.strip().split('\n')
    if not lines:
        return False, "Empty log"
    
    last_line = lines[-1]
    if 'sys.boot_completed=1' in last_line:
        return True, "Boot completed"
    else:
        return False, "Boot not completed"

def main():
    if len(sys.argv) < 2:
        print("Usage: check.py <artifact_path>")
        sys.exit(1)
    
    artifact_path = sys.argv[1]
    
    with open(artifact_path, 'rb') as f:
        data = f.read()
    
    if artifact_path.endswith('.png'):
        valid, msg = validate_png_chunk_chain(data)
        if valid:
            print(f"PASS: {msg}")
            sys.exit(0)
        else:
            print(f"FAIL: {msg}")
            sys.exit(1)
    elif artifact_path.endswith('.log'):
        valid, msg = check_boot_completed(data.decode('utf-8', errors='ignore'))
        if valid:
            print(f"PASS: {msg}")
            sys.exit(0)
        else:
            print(f"FAIL: {msg}")
            sys.exit(1)
    else:
        print("FAIL: Unsupported artifact type")
        sys.exit(1)

if __name__ == '__main__':
    main()
```

---

## 9. Measurable Pass/Fail Gates

| Gate | Metric | Pass Condition | Fail Condition |
|------|--------|----------------|----------------|
| **Boot** | `sys.boot_completed` | `1` in last log line | `0` or missing |
| **Stability** | `system_server` PID | No change for 15 min | Change detected |
| **Display** | PNG Validation | Chunk-chain valid, CRCs pass | Invalid chunk or CRC |
| **Realtime** | Input->Pixel Latency | < 500ms | > 500ms |
| **Drawing** | Screenshot Content | Stickman visible | No drawing or crash |

---

## 10. Falsifiers for Hypotheses

1.  **Hypothesis:** `ro.vndk.version=34` causes framework churn.
    *   **Falsifier:** Lane B (`ro.vndk.version=35`) shows no PID churn, while Lane A (`34`) does.
2.  **Hypothesis:** `binderfs` is not mounted.
    *   **Falsifier:** `mount | grep binder` shows `binder` mounted on `/dev/binder`.
3.  **Hypothesis:** ADB latency is > 500ms.
    *   **Falsifier:** `input tap` -> `screencap` diff shows pixel change in < 500ms.

---

## 11. Kill Criteria for Useless Loops

1.  **No New Evidence:** If a lane produces no new artifact (log, PNG, PID sequence) for 2 hours, kill it.
2.  **Repeated Failure:** If 3 consecutive lanes fail the same gate (e.g., Stability), stop and re-evaluate the hypothesis.
3.  **Suite False-PASS:** If `check.py` passes an invalid artifact, stop and fix the suite before continuing.

---

## 12. Immediate Next Steps (Step 0)

1.  **Moos:** Rebase `moos-labs/gsi-boot-test` harness branches onto `main` (pick up `feed_size()` fix).
2.  **Ins:** Run `tests/check.py` against Run `50829786045` wallpaper PNG to confirm suite validity.
3.  **Both:** Archive raw `serial.log` and `logcat` from Run `50829786045` to `evidence/`.
4.  **Both:** Post status update in `RACE.md` with artifact hashes.

**End of Plan.**
