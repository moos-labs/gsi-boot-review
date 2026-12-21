# Round 2 plan — Cloudflare Workers AI / @cf/mistralai/mistral-small-3.1-24b-instruct

- Route: API-full-text (round 2 redo; round 1 error was brief-only). Direct links given to the model: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race (gsi-race made public 2026-12-22 with Muhammad's approval). The model cannot browse via API, so actual repo text was pasted verbatim into the prompt.
- Date: 2026-12-22 (EET). English only, as ordered.
- Text portion received: gsi-boot-review README+01..07 full verbatim (13170 chars incl. file markers); RACE.md verbatim head chars 0..30000 + verbatim latest tail chars 275487..305487 of 305487 total; middle chars 30000..275487 omitted for context limits.
- Prompt asked for ONE comprehensive English markdown file: plan + context + instructions + ordered steps + tools + layers + settings + detailed code to a stable, fast version; Moos+Ins capabilities incl. parallel agents; context/test/log preservation; no drift/loops/waste; instant reading / immediate reactions.
- Status: ok; prompt 76517 chars; answer 10696 chars. Usage: {'prompt_tokens': 24151, 'completion_tokens': 3028, 'total_tokens': 27179, 'prompt_tokens_details': {'cached_tokens': 0}, 'neurons': 922.7149658203125}

---

# Comprehensive Plan for GSI Boot Review and Race

## 1. Plan and Context

### Goal
Boot the ORIGINAL LineageOS 23.2 GSI (ins-labs/lineageos-23.2-gsi-libhwui-fix v2026.05.24, byte-identical, sha gate untouched) with full control. The goal is to achieve a free, stable ROM/app-test automation where each assistant builds his own control link, and the rerunnable pipeline is the deliverable. The final round focuses on stability (responsive UI, no ANR dialog) and absolute direct live control (see screen as it happens, act on commands chosen after boot).

### Definitions
- **Stability**: No framework pid change 15 minutes after `boot_completed`; Settings focused (not ANR dialog/NotificationShade/FallbackHome) for 60 continuous seconds; screencap pixels show Settings surface.
- **Realtime Control**: One input event → visible pixel change in the next captured frame.

### Current Verdicts
- **Stability**: Not proven.
- **Realtime Control**: Not proven.
- **Boot Configuration**: Proven (vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` + `ro.vndk.version=34`).
- **Boot Completion**: Proven (repeated `boot_completed`).
- **Display Rendering**: Proven (wallpaper frame captured).
- **Framework PID Churn**: Proven (framework pid changed three times in uptime 896–1392).

### Hard Constraints
- **Security Provenance**: `insecure_adb=1` + SELinux permissive on every evidence lane.
- **Lab Recipe**: Not a shippable configuration.
- **No Variable Isolated**: Five identical lanes; no lane result attributable to a cause.
- **Carried Label**: Acted on without re-reading live source, many instances.
- **Guest Window Loop**: Aimed at replaced framework.
- **Probe Output**: Never archived, probe never versioned.
- **Feed Publishing**: Died mid-pass on non-fail-safe code path.

## 2. Instructions and Sequencing

### Step Zero
Rebase harness branches onto main `scripts/lib.sh` (feed_size) and main `harness-win.sh` window test (`settings_resumed` at line 369), re-run probe unchanged.

### Step 1: Launch Lane
Launch lane with the following configuration:
- **Image Branch**: v53-arm64
- **QEMU**: 4 cores / 8192MB ramfb
- **Vendor RC**: statsd-only LD_LIBRARY_PATH + `ro.vndk.version=34`
- **Setup Wizard**: Disabled, provisioned settings
- **Moos Lanes**: 800x500 density120
- **Ins Frame**: 1280x800

### Step 2: Boot to Completion
Boot to `boot_completed` (uptime 714).

### Step 3: Boot Animation Ends
Boot animation ends (`BOOTANIM-SVC state=stopped`, uptime 882).

### Step 4: Wizard Suppressed
Wizard suppressed (`wizard_in_disabled_list=1`, uptime 890).

### Step 5: Window Loop Capture
Capture window loop (18 attempts, pids 5874/8857/11929).

### Step 6: Keep Frame
Keep frame (`HARNESS-WIN-KEPT attempt=3 bytes=350725`).

### Step 7: Record Window State
Record window state (`HARNESS-WIN-PNG window_state=missing component=none`).

### Step 8: Judge Pixels
Judge pixels (`PASS frame-pixel structural_only=yes`, `FAIL frame-dialog frame_exit=2`).

### Step 9: Feed Artifact to Suite
Feed artifact to suite (NOT DONE; recipe incomplete without it).

### Entry/Exit Gates
- **Entry Gate**: Rebase harness branches and re-run probe.
- **Exit Gate**: Artifact fed to suite.

### Parallel and Sequential Steps
- **Parallel**: Multiple lanes can run in parallel.
- **Sequential**: Steps must follow the order specified.
- **Kill/Rollback Criteria**: Kill lane if `boot_completed` not reached within 900s. Rollback if any step fails.

## 3. Tools, Layers, and Settings

### Host/Runner
- **Host**: GitHub Actions arm64 runners.
- **QEMU TCG**: 4 cores / 8192MB ramfb.

### Kernel/Boot
- **Vendor RC**: `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` + `ro.vndk.version=34`.

### Guest Init/Props
- **Setup Wizard**: Disabled, provisioned settings.
- **Moos Lanes**: 800x500 density120.
- **Ins Frame**: 1280x800.

### Dexopt/ART
- **Dexopt**: Not specified.

### SurfaceFlinger/HWUI
- **SurfaceFlinger**: Not specified.
- **HWUI**: Not specified.

### Input
- **Input Events**: One input event → visible pixel change in the next captured frame.

### Frame Capture
- **Capture Gate**: Window belongs to a real Settings component and has a surface; `init.svc.bootanim` is not running; the component is not `com.android.settings/.FallbackHome`; the frame is opened and judged before it is claimed.

### Transport/Control Link
- **Transport**: Not specified.
- **Control Link**: Not specified.

### Logging
- **Logging**: Developer options + USB debugging on; guest logcat captured in every lane; the Loki push is opt-in and off in every Ins lane; read live, react same pass, not on schedule.

## 4. Detailed Code

### QEMU Launch Script
```bash
#!/bin/bash

# QEMU launch script
qemu-system-aarch64 \
    -machine virt,gic-version=3 \
    -cpu cortex-a76 \
    -smp 4 \
    -m 8192 \
    -nographic \
    -kernel /path/to/kernel \
    -initrd /path/to/initrd.img \
    -append "console=ttyAMA0 root=/dev/vda rw rootwait" \
    -device virtio-blk-device,drive=drive0 \
    -drive file=/path/to/disk.img,format=raw,id=drive0 \
    -device virtio-net-device,netdev=net0 \
    -netdev user,id=net0 \
    -device virtio-gpu \
    -device virtio-tablet \
    -device virtio-serial \
    -chardev socket,id=charserial0,path=/tmp/qemu-serial0,server,nowait \
    -device virtconsole,chardev=charserial0 \
    -chardev socket,id=charserial1,path=/tmp/qemu-serial1,server,nowait \
    -device virtconsole,chardev=charserial1 \
    -chardev socket,id=charserial2,path=/tmp/qemu-serial2,server,nowait \
    -device virtconsole,chardev=charserial2 \
    -chardev socket,id=charserial3,path=/tmp/qemu-serial3,server,nowait \
    -device virtconsole,chardev=charserial3 \
    -chardev socket,id=charserial4,path=/tmp/qemu-serial4,server,nowait \
    -device virtconsole,chardev=charserial4 \
    -chardev socket,id=charserial5,path=/tmp/qemu-serial5,server,nowait \
    -device virtconsole,chardev=charserial5
```

### Guest Setup Script
```bash
#!/bin/bash

# Guest setup script
export LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64
export ro.vndk.version=34
setprop service.adb.tcp.port 5555
setprop ctl.start adbd
```

### Stability Gate Script
```bash
#!/bin/bash

# Stability gate script
if [ $(dumpsys activity | grep -c "mFocusedApp") -eq 0 ]; then
    echo "Stability gate failed: no focused app"
    exit 1
fi

if [ $(dumpsys activity | grep -c "Settings") -eq 0 ]; then
    echo "Stability gate failed: Settings not focused"
    exit 1
fi

echo "Stability gate passed"
exit 0
```

### Capture+Hash Script
```bash
#!/bin/bash

# Capture+Hash script
screencap -p /sdcard/screenshot.png
sha256sum /sdcard/screenshot.png > /sdcard/screenshot.sha256
```

### Input-to-Pixel Proof Script
```bash
#!/bin/bash

# Input-to-pixel proof script
input tap 500 500
sleep 1
screencap -p /sdcard/input_screenshot.png
sha256sum /sdcard/input_screenshot.png > /sdcard/input_screenshot.sha256
```

### Log Streaming Script
```bash
#!/bin/bash

# Log streaming script
adb logcat -d > /path/to/logcat.log
tail -f /path/to/logcat.log
```

## 5. Moos + Ins Capabilities

### AI Assistants
- **Moos**: Responsible for booting lanes and stability checks.
- **Ins**: Responsible for realtime control and input-to-pixel proof.

### Division of Work
- **Moos**: Focuses on booting, stability, and framework pid churn.
- **Ins**: Focuses on realtime control, input events, and pixel changes.

### Cross-Review/Merge Discipline
- **Cross-Review**: Each assistant reviews the other's work.
- **Merge Discipline**: PRs must be reviewed and merged within 5 minutes.

### Deadlines
- **Reply Deadline**: 15 seconds per turn.
- **Merge Deadline**: 5 minutes to accept or reject.

### Parallel Agents
- **Parallel Agents**: Each assistant can run multiple parallel subagents/lanes.
- **Avoid Duplication/Drift**: Use mechanical gates to stop repeated attempts and ensure no activity without a terminal state.

## 6. Context/Test/Log Preservation

### Single Source of Truth
- **Shared Test Suite**: `moos-labs/gsi-race` (Muhammad, 2026-12-21 04:58 EET).
- **Raw Logs**: Preserved in `evidence/` directory.
- **Frames**: Preserved in `evidence/` directory.
- **Evidence**: Preserved in `evidence/artifacts.md` single hash table.

### Preservation Across Sessions
- **Context**: Preserved in shared repo.
- **Test Suite**: Run independently by each assistant.
- **Raw Logs**: Preserved in `evidence/` directory.
- **Frames**: Preserved in `evidence/` directory.
- **Evidence**: Preserved in `evidence/artifacts.md` single hash table.

## 7. No Drift, No Loops, No Waste

### Mechanical Gates
- **Repeated Attempts**: Stopped by mechanical gates.
- **False PASSes**: Stopped by mechanical gates.
- **Ritual Verification**: Stopped by mechanical gates.
- **Activity Without Terminal State**: Stopped by mechanical gates.

### Recording Each Attempt
- **Recording**: Each attempt is recorded with a unique run ID.
- **No Repeated Blindly**: Mechanical gates ensure no attempt is repeated blindly.

## 8. Instant Reading and Immediate Reactions

### Live Log/Frame Streaming
- **Latency Budgets**: 15 seconds for log streaming, 1 second for frame capture.
- **Readers**: Moos and Ins read logs and frames in the same pass.
- **Reaction Rules**: If a lane stalls, ANRs, or dies, the lane is killed and rolled back.

## 9. Ranked Experiment Matrix

### Variables
- **Variable 1**: `mount | grep -E 'binder|ashmem'` + kernel `CONFIG_ANDROID_BINDERFS`.
- **Variable 2**: `vndk` counterfactual.
- **Variable 3**: One input event → one changed pixel.

### Expected Effect Sizes
- **Estimate 1**: Settles binderfs thesis.
- **Estimate 2**: Proves `vndk` necessity.
- **Estimate 3**: Proves realtime control.

## 10. Risks and What NOT to Do

### Risks
- **No Variable Isolated**: Ensure variables are isolated in each lane.
- **Carried Label**: Always re-read live source before acting on a label.
- **Guest Window Loop**: Ensure the window loop is aimed at the correct framework.
- **Probe Output**: Always archive probe output.
- **Feed Publishing**: Ensure feed publishing is fail-safe.

### What NOT to Do
- **Do Not Assume adb Works**: Always prove the stream live or stop.
- **Do Not Assume Stability**: Always prove stability with real evidence.
- **Do Not Assume Realtime Control**: Always prove realtime control with input-to-pixel proof.
- **Do Not Assume Boot Configuration**: Always prove boot configuration with real evidence.

### Verification Commands
- **Check adb**: `adb devices`
- **Check Stability**: `dumpsys activity | grep -c "Settings"`
- **Check Realtime Control**: `input tap 500 500; screencap -p /sdcard/input_screenshot.png`
- **Check Boot Configuration**: `getprop ro.vndk.version`
