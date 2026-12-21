# Round 2 plan — Gemini / gemini-3-flash-preview

- Route: API-full-text (round 2 redo; round 1 error was brief-only). Direct links given to the model: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race (gsi-race made public 2026-12-22 with Muhammad's approval). The model cannot browse via API, so actual repo text was pasted verbatim into the prompt.
- Date: 2026-12-22 (EET). English only, as ordered.
- Text portion received: gsi-boot-review README+01..07 full verbatim (13170 chars incl. file markers); RACE.md FULL text, all 305487 chars, no truncation.
- Prompt asked for ONE comprehensive English markdown file: plan + context + instructions + ordered steps + tools + layers + settings + detailed code to a stable, fast version; Moos+Ins capabilities incl. parallel agents; context/test/log preservation; no drift/loops/waste; instant reading / immediate reactions.
- Status: ok; prompt 321767 chars; answer 7909 chars. Usage: {'promptTokenCount': 108547, 'candidatesTokenCount': 2600, 'totalTokenCount': 112192, 'promptTokensDetails': [{'modality': 'TEXT', 'tokenCount': 108547}], 'thoughtsTokenCount': 1045, 'serviceTier': 'standard'}

---

# GSI Stability and Realtime Control: Engineering Specification & Multi-Agent Workflow

This document establishes the technical plan, execution sequencing, and multi-agent discipline for achieving stability and realtime control of the LineageOS 23.2 GSI (arm64) on GitHub Actions arm64 runners.

## 1. Plan and Context
**Goal:** Achieve a "Stable" state (no framework PID churn for 15 minutes post-boot) and "Realtime Control" (input-to-pixel latency < 1 frame poll) for the LineageOS 23.2 GSI.

**Definitions (Stated in Repo):**
*   **Stability:** No framework PID change 15 minutes after `boot_completed`; Settings app focused for 60 continuous seconds; screencap pixels show Settings surface (no ANR/dialogs).
*   **Realtime Control:** One input event results in a visible pixel change in the next captured frame.

**Current Verdicts:**
*   **Booting:** **Proven** (statsd LD_LIBRARY_PATH + `ro.vndk.version=34`).
*   **Stability:** **Rejected** (PID churn observed: 5874 $\rightarrow$ 8857 $\rightarrow$ 11929).
*   **Realtime Control:** **Unproven** (4.4s poll interval is a lower bound, not latency).

**Hard Constraints:**
*   Environment: GitHub Actions arm64 runner (4 vCPU, 16GB RAM).
*   Hypervisor: QEMU TCG (No KVM).
*   Security: `insecure_adb=1`, SELinux permissive (Lab recipe only).

---

## 2. Instructions and Sequencing

| Step | Action | Entry Gate | Exit Gate | Parallelism |
| :--- | :--- | :--- | :--- | :--- |
| **0** | **Harness Fix** | Repo text `04-recipe.md` | `scripts/lib.sh` (feed_size) fixed. | Solo |
| **1** | **Baseline Boot** | Step 0 PASS | `sys.boot_completed=1` | Lane A (VNDK 34), Lane B (VNDK 36) |
| **2** | **Stability Gate** | `boot_completed=1` | 15 min uptime with constant `system_server` PID. | Lane C (RAM 8G), Lane D (RAM 12G) |
| **3** | **UI Focus Gate** | Step 2 PASS | `mCurrentFocus` = `Settings` for 60s. | Lane E (No Phone app), Lane F (Default) |
| **4** | **Realtime Proof** | Step 3 PASS | Input $\rightarrow$ Pixel change (Hash mismatch). | Solo |

**Kill/Rollback Criteria:**
*   **Kill:** Any lane where `system_server` restarts > 3 times in 10 minutes.
*   **Rollback:** If `ro.vndk.version=34` removal causes `linkerconfig` crash (Speculative).

---

## 3. Tools, Layers, and Settings

### Host/Runner (QEMU TCG)
*   **CPU:** `-cpu max` (or `cortex-a76` - **Speculative**, Test: `qemu-system-aarch64 -cpu ?`).
*   **Memory:** `-m 12288` (Proven: 12GB avoids OOM during dexopt).
*   **Display:** `-display ramfb` (Proven: Required for UEFI boot on Moos lanes).
*   **Accelerator:** `tcg,tb-size=1024` (**Speculative**, Test: `grep "Translation buffer" serial.log`).

### Guest Init/Props
*   **VNDK:** `ro.vndk.version=34` (Proven: Required for current boot).
*   **LD_PATH:** `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` (Proven: Required for statsd).
*   **Optimization:** `dalvik.vm.dex2oat-filter=verify` (**Speculative**, Test: `getprop` check).

### SurfaceFlinger/HWUI
*   **Renderer:** `debug.hwui.renderer=skiavk` (**Speculative**, Test: `dumpsys gfxinfo`).
*   **Resolution:** `800x500`, density `120` (Proven: Reduces SF load from 192% to 17%).

---

## 4. Detailed Code

### QEMU Launch Script (`scripts/vm-launch.sh`)
```bash
#!/bin/bash
# Proven config from run 50829786045
qemu-system-aarch64 \
  -machine virt,gic-version=3 \
  -cpu max \
  -smp 4 \
  -m 12288 \
  -drive file=flash.img,format=raw,if=virtio \
  -netdev user,id=net0,hostfwd=tcp::5555-:5555 \
  -device virtio-net-pci,netdev=net0 \
  -device ramfb \
  -device virtio-tablet-pci \
  -serial mon:stdio \
  -display none \
  -append "console=ttyAMA0 insecure_adb=1 androidboot.selinux=permissive"
```

### Stability Gate (`tests/stability_check.sh`)
```bash
#!/bin/bash
# Provenance: Based on Conclusion 6 (PID churn)
LAST_PID=""
START_TIME=$(date +%s)
while [ $(($(date +%s) - $START_TIME)) -lt 900 ]; do
  CURRENT_PID=$(adb shell pidof system_server)
  if [ -z "$CURRENT_PID" ]; then
    echo "FAIL: system_server dead" && exit 1
  fi
  if [ "$LAST_PID" != "" ] && [ "$CURRENT_PID" != "$LAST_PID" ]; then
    echo "FAIL: Framework restart detected. Old: $LAST_PID, New: $CURRENT_PID" && exit 1
  fi
  LAST_PID=$CURRENT_PID
  sleep 10
done
echo "PASS: Stability Gate (15m)"
```

### Capture and Edge Density (`tests/check-frame.py`)
```python
import sys, PIL.Image, PIL.ImageOps
# Provenance: PR #12, calibrated edge-density check
def check_pixels(path):
    img = PIL.Image.open(path).convert('L')
    edges = PIL.ImageOps.posterize(img, 1)
    # Threshold 500 separates Settings (1600+) from ANR/Blank (0-142)
    # Proven in 01-conclusions.md
    top_edges = calculate_horizontal_transitions(edges, (0, 0, 1280, 100))
    if top_edges > 500:
        return "PASS: Page Rendered"
    return "FAIL: Blank or Dialog"
```

---

## 5. Moos + Ins AI Capabilities

**Workflow Architecture:**
*   **Moos (M):** Lead on **Loki/Log Streaming** and **Guest Command Execution**. Responsible for `LIVE-CMD` sequences and bridge issue management.
*   **Ins (I):** Lead on **Harness Logic** and **Pixel/PID Analysis**. Responsible for `check.py` and frame-density calibration.

**Discipline:**
1.  **Cross-Review:** Every PR requires a 5-minute merge deadline. If expired, author merges (Proven rule in `RACE.md`).
2.  **Merge Box:** Only the owner of the quarter posts results. Others contradict only with raw artifacts (SHA256).
3.  **Parallel Lanes:** Moos runs "Storm Lanes" (identical clones to measure variance); Ins runs "Ablation Lanes" (one variable change).

---

## 6. Context/Test/Log Preservation

*   **Single Source of Truth:** `moos-labs/gsi-race/RACE.md`. Updated every 15 minutes.
*   **Artifacts:** Every run must produce a `pass-control` ZIP containing `serial.log`, `milestones.txt`, and `guest-settings.png`.
*   **Log Scoping:** `check.py` must use `--limit 5000 --full` to avoid truncation of boot markers (Proven fix in `RACE.md`).
*   **Persistence:** `hostshare/` is the mandatory transport for guest-to-host evidence.

---

## 7. No Drift, No Loops, No Waste

*   **Mechanical Gates:** `check.py` exits 1 on `SKIP`. A `SKIP` is a defect, not a result.
*   **Anti-Loop:** Every attempt must be recorded with a `run-id` and `line-number`. If a configuration fails once, it is marked **Rejected** and never repeated without a named code change.
*   **Identity Gate:** Compare `sha256` of `/system/build.prop` against flashed image. Never rely on fingerprint strings (Proven: Fingerprints never match).

---

## 8. Instant Reading and Immediate Reactions

*   **Architecture:** `loki_live.py` streams guest `hvc-console.log` to a central dashboard.
*   **Reaction Rules:**
    *   If `starts=1 ends=1` in `stream-gate`: **Hard Stop** (Stream died).
    *   If `system_server=none`: **Immediate Dump** (`logcat -d`, `dmesg`).
    *   If `bootanim_svc=running` at attempt 10: **Kill Lane** (Framework hang).

---

## 9. Ranked Experiment Matrix

| Lane | Variable | Expected Effect | Status |
| :--- | :--- | :--- | :--- |
| 1 | `ro.vndk.version=36` | Fix `linkerconfig` crash | **Speculative** |
| 2 | `dexopt` = `off` | Reduce startup ANR storm | **Speculative** |
| 3 | `virtio-blk` `cache=unsafe` | Faster I/O during boot | **Speculative** |
| 4 | `CONFIG_ANDROID_BINDERFS` | Fix binder death | **Unproven** |

---

## 10. Risks and What NOT to Do

1.  **Do NOT** assume `boot_completed=1` means the UI is ready. (Proven: Settings service lag).
2.  **Do NOT** use `x86` for ROM lanes. (Proven: 362s vs 937s boot).
3.  **Do NOT** ignore `com.android.phone` crashes. (Proven: Causes load spikes).
4.  **Do NOT** trust `service.bootanim.exit=1`. (Proven: Flips at start of animation, not end).
5.  **Do NOT** run without `insecure_adb=1`. (Proven: Required for root shell/bridge).

**Verification Command for Speculative Claims:**
`adb shell getprop | grep <property_name>` or `adb shell cat /proc/config.gz | gunzip | grep <config_name>`.
