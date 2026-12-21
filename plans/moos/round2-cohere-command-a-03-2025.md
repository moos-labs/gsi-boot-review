# Round 2 plan — Cohere / command-a-03-2025

- Route: API-full-text (round 2 redo; round 1 error was brief-only). Direct links given to the model: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race (gsi-race made public 2026-12-22 with Muhammad's approval). The model cannot browse via API, so actual repo text was pasted verbatim into the prompt.
- Date: 2026-12-22 (EET). English only, as ordered.
- Text portion received: gsi-boot-review README+01..07 full verbatim (13170 chars incl. file markers); RACE.md verbatim head chars 0..90000 + verbatim latest tail chars 215487..305487 of 305487 total; middle chars 90000..215487 omitted for context limits.
- Prompt asked for ONE comprehensive English markdown file: plan + context + instructions + ordered steps + tools + layers + settings + detailed code to a stable, fast version; Moos+Ins capabilities incl. parallel agents; context/test/log preservation; no drift/loops/waste; instant reading / immediate reactions.
- Status: ok; prompt 196517 chars; answer 7356 chars. Usage: {'billed_units': {'input_tokens': 64375, 'output_tokens': 2318}, 'tokens': {'input_tokens': 64870, 'output_tokens': 2321}, 'cached_tokens': 464}

---

# GSI Boot Review and Race Plan

## 1. Plan and Context

**Goal:** Boot LineageOS 23.2 GSI (Android 16, arm64) with full control, stability, and realtime screen control under QEMU TCG on GitHub Actions arm64 runners.

**Stability Definition:**
- No framework PID change 15 minutes after `boot_completed`.
- Settings focused continuously for 60 seconds.
- Screencap shows Settings surface.

**Realtime Control Definition:**
- Input event → visible pixel change in next captured frame.

**Current Verdicts:**
- Boot to `boot_completed` proven (M).
- Display renders proven (I).
- Stability rejected due to framework PID churn (I).
- Realtime control unproven (M, I).

**Hard Constraints:**
- Insecure adb (`insecure_adb=1`).
- SELinux permissive.
- Lab recipe, not shippable.

## 2. Instructions and Sequencing

**Step Zero:**
- Rebase harness branches onto `main` `scripts/lib.sh` and `harness-win.sh` (M, I).

**Configuration (Proven):**
- Image: LineageOS 23.2 GSI v2026.05.24 (byte-identical SHA gate).
- QEMU: 4 cores, 8192MB RAM.
- Vendor RC: `LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64`, `ro.vndk.version=34`.
- Setup wizard disabled.

**Sequenced Steps:**
1. **Launch Lane:** With proven config.
2. **Boot to Completion:** Wait for `boot_completed`.
3. **Boot Animation Ends:** Wait for `BOOTANIM-SVC state=stopped`.
4. **Wizard Suppressed:** Verify `wizard_in_disabled_list=1`.
5. **Window Loop Capture:** 18 attempts, capture frames.
6. **Keep Frame:** Verify `HARNESS-WIN-KEPT` with bytes and hash.
7. **Record Window State:** Verify `HARNESS-WIN-PNG` with window state.
8. **Judge Pixels:** Verify frame content.
9. **Feed Artifact to Suite:** Mandatory step, incomplete without it.

**Parallelism:**
- Steps 1-4 run in parallel across lanes.
- Steps 5-9 must complete sequentially per lane.

**Kill/Rollback Criteria:**
- Lane exceeds doom threshold (900s for Moos, 1800s for Ins).
- Critical artifact missing (e.g., frame capture).
- Suite fails with unrecoverable error.

## 3. Tools, Layers, and Settings

**Host/Runner:**
- GitHub Actions arm64 runners.
- QEMU TCG with 4 cores, 8192MB RAM.

**Kernel/Boot:**
- LineageOS 23.2 GSI kernel.
- `CONFIG_ANDROID_BINDERFS` unproven.

**Guest Init/Props:**
- `ro.vndk.version=34`.
- `LD_LIBRARY_PATH` set in vendor RC.

**Dexopt/ART:**
- Dexopt off (unproven).

**SurfaceFlinger/HWUI:**
- `ramfb` vs `virtio-gpu` unproven.
- `skiagl/30Hz` unproven.

**Input:**
- `virtio-tablet` touch unproven.

**Frame Capture:**
- `screencap -d 0` invalid Display Id (disproven).

**Transport/Control Link:**
- `adb` over TCP (`tcp:127.0.0.1:5555`).

**Logging:**
- `logcat` captured in every lane.
- `serial.log` for guest output.

**Exact Flags/Commands:**
- `QEMU_MEM=8192`.
- `QEMU_SMP=4`.
- `insecure_adb=1`.
- `SELINUX=permissive`.

## 4. Detailed Code

**QEMU Launch Script:**
```bash
#!/bin/bash
QEMU_MEM=${QEMU_MEM:-8192}
QEMU_SMP=${QEMU_SMP:-4}
qemu-system-aarch64 \
    -m $QEMU_MEM \
    -smp $QEMU_SMP \
    -drive file=image.img,format=raw \
    -device virtio-gpu-pci \
    -serial stdio \
    -append "root=/dev/vda androidboot.hardware=virtio_arm64"
```

**Guest Setup Script:**
```bash
#!/bin/bash
set -euxo pipefail

# Disable com.android.phone
pm disable com.android.phone

# Set developer options
settings put global development_settings_enabled 1
settings put secure adb_enabled 1
```

**Stability Gate Script:**
```bash
#!/bin/bash
set -euxo pipefail

# Wait for boot_completed
while ! getprop sys.boot_completed | grep -q '1'; do sleep 1; done

# Monitor framework PID
initial_pid=$(pidof system_server)
sleep 900
final_pid=$(pidof system_server)

if [ "$initial_pid" != "$final_pid" ]; then
    echo "Stability failed: framework PID changed"
    exit 1
fi

# Verify Settings focus
dumpsys window windows | grep -q "mCurrentFocus.*Settings"
```

**Capture and Hash Script:**
```bash
#!/bin/bash
set -euxo pipefail

screencap -p /sdcard/capture.png
sha256sum /sdcard/capture.png
```

**Input-to-Pixel Proof Script:**
```bash
#!/bin/bash
set -euxo pipefail

input tap 100 100
sleep 1
screencap -p /sdcard/after_input.png

# Compare hashes
before_hash=$(sha256sum /sdcard/before_input.png | cut -d' ' -f1)
after_hash=$(sha256sum /sdcard/after_input.png | cut -d' ' -f1)

if [ "$before_hash" == "$after_hash" ]; then
    echo "Realtime control failed: no pixel change"
    exit 1
fi
```

**Log Streaming Script:**
```bash
#!/bin/bash
set -euxo pipefail

adb logcat -v time > /mnt/logs/logcat.log &
tail -f /mnt/logs/logcat.log | nc localhost 12345
```

## 5. Moos + Ins Capabilities

**Work Division:**
- **Moos:** Focuses on boot stability, ANR analysis, and realtime control.
- **Ins:** Focuses on frame capture, pixel verification, and suite development.

**Cross-Review Discipline:**
- Each assistant reviews their own and the other's work.
- Failures are reported first, with full transparency.

**Deadlines:**
- 15-second reply window per turn.
- 5-minute merge deadline for PRs.

**Parallel Agents:**
- Each assistant runs multiple subagents/lanes in parallel.
- Cross-review ensures no duplication or drift.

## 6. Context/Test/Log Preservation

**Single Source of Truth:**
- All context, test results, logs, frames, and evidence stored in the shared repo.
- Raw logs and frames preserved across sessions, quarters, and runner restarts.

**Mechanisms:**
- Artifact hashes and paths recorded in `RACE.md`.
- Suite results logged with run IDs and exit codes.
- Context preserved in `RACE.md` and `gsi-boot-review` repos.

## 7. No Drift, No Loops, No Waste

**Mechanical Gates:**
- Suite runs at every quarter hour and runner start.
- Two consecutive suite misses stop claims for the quarter.

**Attempt Recording:**
- Every attempt recorded with run ID, artifact, and verdict.
- Repeated attempts without terminal state stopped.

## 8. Instant Reading and Immediate Reactions

**Live Streaming Architecture:**
- Logs and frames streamed live with <1s latency.
- Latency budget: 500ms for log streaming, 1s for frame capture.

**Reaction Rules:**
- Stall: Retry input event.
- ANR: Kill lane and rollback.
- Death: Restart lane with fresh config.

## 9. Ranked Experiment Matrix

| Variable Pair          | Expected Effect | Estimated Effect Size |
|------------------------|-----------------|-----------------------|
| `hw_timeout_multiplier` vs `ramfb` | Boot time reduction | Medium |
| `virtio-gpu` vs `ramfb` | Frame capture stability | High |
| `dexopt off` vs `on` | Boot time reduction | Small |

## 10. Risks and What NOT to Do

**Failures/Root Causes:**
- **No variable isolation:** Identical lanes produced identical failures.
- **Carried labels:** Acting on stale data without re-reading live source.
- **Guest window loop:** Aimed at replaced framework.

**What NOT to Do:**
- **Do not** carry unproven configurations as fixes.
- **Do not** rely on memory or guessing for settings.
- **Do not** skip suite runs or leave tests unfixed.
- **Do not** conflate enabled with proven for `adb` control.

**Verification Commands:**
- `mount | grep -E 'binder|ashmem'` to verify `binderfs`.
- `getprop ro.vndk.version` to verify VNDK version.
- `screencap -p /sdcard/test.png` to verify frame capture.

**Exact File Paths:**
- `scripts/lib.sh` for harness library.
- `harness-win.sh` for window test.
- `tests/check.py` for shared suite.
- `artifacts/` for raw evidence files.
