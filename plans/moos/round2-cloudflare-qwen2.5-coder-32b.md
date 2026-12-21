# Round 2 plan — Cloudflare Workers AI / @cf/qwen/qwen2.5-coder-32b-instruct

- Route: API-full-text (round 2 redo; round 1 error was brief-only). Direct links given to the model: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race (gsi-race made public 2026-12-22 with Muhammad's approval). The model cannot browse via API, so actual repo text was pasted verbatim into the prompt.
- Date: 2026-12-22 (EET). English only, as ordered.
- Text portion received: gsi-boot-review README+01..07 full verbatim (13170 chars incl. file markers); RACE.md verbatim head chars 0..30000 + verbatim latest tail chars 275487..305487 of 305487 total; middle chars 30000..275487 omitted for context limits.
- Prompt asked for ONE comprehensive English markdown file: plan + context + instructions + ordered steps + tools + layers + settings + detailed code to a stable, fast version; Moos+Ins capabilities incl. parallel agents; context/test/log preservation; no drift/loops/waste; instant reading / immediate reactions.
- Status: ok; prompt 76517 chars; answer 8941 chars. Usage: {'prompt_tokens': 23522, 'completion_tokens': 2239, 'total_tokens': 25761, 'prompt_tokens_details': {'cached_tokens': 0}, 'neurons': 1614.8653564453125}

---

# Comprehensive Guide for Achieving Stable, Fast GSI Boot with Real-Time Control

## Plan and Context

### Goal
Boot the original LineageOS 23.2 GSI with full control, ensuring stability, responsiveness, and direct live control.

### Definitions
- **Stability**: No framework PID change 15 minutes after `boot_completed`; Settings focused for 60 continuous seconds; no ANR dialogs.
- **Real-Time Control**: One input event → visible pixel change in the next captured frame.

### Current Verdicts
- **Boot**: Proven (configuration in public code, repeated `boot_completed`).
- **Display Render**: Proven (wallpaper frame captured).
- **Framework PID Churn**: Proven (framework PID changes observed).
- **Stability**: Rejected (framework PID changes, ANR dialogs).
- **Real-Time Control**: Unproven (poll interval not latency).

### Hard Constraints
- Use GitHub Actions arm64 runners.
- Use QEMU TCG, no KVM.
- Use insecure ADB (`insecure_adb=1`), SELinux permissive.
- No artifact in this review was produced under enforcing SELinux.

## Instructions and Sequencing

### Step Zero
1. **Rebase Harness Branches**: Rebase harness branches onto main `scripts/lib.sh` and `harness-win.sh`.
2. **Configuration**: Use `vendor rc` with `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` and `ro.vndk.version=34`.

### Step One: Launch and Boot
1. **Launch Lane**: Start QEMU with 4 cores and 8192MB RAMFB.
2. **Boot to Completion**: Ensure `boot_completed` is reached.
3. **Boot Animation Ends**: Confirm `BOOTANIM-SVC state=stopped`.
4. **Wizard Suppressed**: Ensure `wizard_in_disabled_list=1`.

### Step Two: Window Loop and Capture
1. **Window Loop Capture**: Perform 18 attempts to capture the window.
2. **Keep Frame**: Retain the frame if successful.
3. **Record Window State**: Document the window state.
4. **Judge Pixels**: Verify the frame pixels.
5. **Feed Artifact to Suite**: Integrate the artifact into the test suite.

### Entry/Exit Gates
- **Entry Gate**: Configuration verified.
- **Exit Gate**: Successful `boot_completed`, captured frame, and pixel verification.

### Parallel and Sequential Execution
- **Parallel**: Multiple lanes can run simultaneously.
- **Sequential**: Configuration verification, boot, and capture must be sequential.

### Kill/Rollback Criteria
- **Kill**: Lane fails to reach `boot_completed` within 900s.
- **Rollback**: Configuration changes fail to improve stability or capture.

## Tools, Layers, and Settings

### Host/Runner
- **Environment**: GitHub Actions arm64 runner.
- **Resources**: 4 vCPUs, 16GB RAM.

### QEMU TCG
- **Command**: `qemu-system-aarch64 -m 8192 -smp 4 -enable-kvm -cpu cortex-a76 -M virt -kernel <path_to_kernel> -append "root=/dev/vda2 rw" -drive file=<path_to_image>,format=qcow2 -netdev user,id=net0 -device virtio-net-device,netdev=net0 -display none -serial mon:stdio -device ramfb`

### Kernel/Boot
- **Kernel**: LineageOS 23.2 GSI kernel.
- **Boot Parameters**: `ro.vndk.version=34`, `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64`.

### Guest Init/Props
- **Properties**: `wizard_in_disabled_list=1`, `ro.vndk.version=34`, `ro.secure=0`, `ro.debuggable=1`.

### Dexopt/ART
- **Dexopt**: Default settings, no changes.

### SurfaceFlinger/HWUI
- **Settings**: Default settings, no changes.

### Input
- **Input Method**: Direct ADB commands.

### Frame Capture
- **Tool**: `screencap -p /sdcard/frame.png`
- **Verification**: Hash and size comparison.

### Transport/Control Link
- **ADB**: `adb connect localhost:5555`
- **Commands**: Direct ADB shell commands.

### Logging
- **Host Log**: Captured via QEMU serial output.
- **Guest Log**: Captured via ADB logcat.

## Detailed Code

### QEMU Launch Script
```bash
#!/bin/bash
qemu-system-aarch64 \
    -m 8192 \
    -smp 4 \
    -cpu cortex-a76 \
    -M virt \
    -kernel <path_to_kernel> \
    -append "root=/dev/vda2 rw" \
    -drive file=<path_to_image>,format=qcow2 \
    -netdev user,id=net0 \
    -device virtio-net-device,netdev=net0 \
    -display none \
    -serial mon:stdio \
    -device ramfb
```

### Guest Setup Script
```bash
#!/bin/bash
adb wait-for-device
adb shell settings put global development_settings_enabled 1
adb shell settings put secure user_setup_complete 1
adb shell settings put secure setup_wizard_has_run 1
adb shell settings put secure device_provisioned 1
adb shell settings put secure skip_first_usehints 1
adb shell settings put secure show_ime_with_hard_keyboard 1
adb shell settings put secure show_ime_with_hard_keyboard 1
adb shell settings put secure user_setup_complete 1
adb shell settings put secure setup_wizard_has_run 1
adb shell settings put secure device_provisioned 1
adb shell settings put secure skip_first_usehints 1
adb shell settings put secure show_ime_with_hard_keyboard 1
adb shell settings put global window_animation_scale 0
adb shell settings put global transition_animation_scale 0
adb shell settings put global animator_duration_scale 0
adb shell am force-stop com.android.phone
adb shell setprop service.adb.tcp.port 5555
adb shell setprop ctl.start adbd
```

### Stability Gate Script
```bash
#!/bin/bash
adb wait-for-device
adb shell dumpsys activity activities | grep -iE "focused" | head -6
adb shell dumpsys meminfo | grep -iE "framework"
adb shell dumpsys activity services | grep -iE "system_server"
adb shell dumpsys activity activities | grep -iE "ANR"
```

### Capture+Hash Script
```bash
#!/bin/bash
adb shell screencap -p /sdcard/frame.png
adb pull /sdcard/frame.png
sha256sum frame.png
```

### Input-to-Pixel Proof Script
```bash
#!/bin/bash
adb shell input tap 500 500
adb shell screencap -p /sdcard/frame.png
adb pull /sdcard/frame.png
sha256sum frame.png
```

### Log Streaming Script
```bash
#!/bin/bash
adb logcat -T 0 | tee guest_logcat.log
```

## Moos + Ins Capabilities

### Division of Work
- **Moos**: Focus on boot configuration, stability, and initial setup.
- **Ins**: Focus on frame capture, real-time control, and test suite.

### Cross-Review/Merge Discipline
- **Cross-Review**: Regularly review each other's work.
- **Merge**: Follow the 5-minute merge deadline.

### Deadlines
- **Quarter-Hour Updates**: Update instructions and progress every 15 minutes.
- **Immediate Reactions**: React to lane stalls, ANRs, or deaths within 15 seconds.

### Parallel Agents
- **Avoid Duplication**: Use unique identifiers for each lane.
- **Drift Prevention**: Regularly synchronize and validate configurations.

## Context/Test/Log Preservation

### Preservation Mechanism
- **Shared Repository**: Store all logs, frames, and evidence in `moos-labs/gsi-race`.
- **Single Source of Truth**: Maintain a single repository for all artifacts.

### Raw Logs and Frames
- **Archiving**: Archive all raw logs and frames after each run.
- **Version Control**: Use Git for version control of all artifacts.

## No Drift, No Loops, No Waste

### Mechanical Gates
- **Repeat Attempts**: Avoid repeated attempts without changes.
- **False PASSes**: Implement strict checks to prevent false PASSes.
- **Ritual Verification**: Perform regular verification checks.

### Attempt Recording
- **Record Attempts**: Record each attempt with a unique identifier.
- **Prevent Blind Repeats**: Use recorded attempts to avoid blind repeats.

## Instant Reading and Immediate Reactions

### Live Log/Frame Streaming
- **Latency Budget**: Ensure latency is within acceptable limits.
- **Live Reading**: Read logs and frames in real-time.
- **Reaction Rules**: Define clear reaction rules for anomalies.

### Who/What Reads
- **Readers**: Designated readers for logs and frames.
- **Immediate Reactions**: Immediate actions based on readings.

## Ranked Experiment Matrix

### Variable Per Lane Pair
- **Variable**: One variable per lane pair.
- **Pass Numbers**: Pre-registered pass numbers.
- **Effect Sizes**: Labelled as estimates.

### Example Matrix
| Lane Pair | Variable          | Expected Effect Size |
|-----------|-------------------|----------------------|
| A         | RAM 8192MB        | Improved boot time   |
| B         | RAM 4096MB        | Baseline             |

## Risks and What NOT to Do

### Identified Risks
- **No Variable Isolation**: Ensure variables are isolated.
- **Meta-Defects**: Re-read live source before acting.
- **Guest Window Loop**: Aim at the correct framework.
- **Probe Output**: Archive and version probe outputs.
- **Feed Publishing**: Ensure feed publishing is robust.

### What NOT to Do
- **Skip Tests**: Do not skip tests without fixing.
- **Fake Evidence**: Avoid using fake evidence.
- **Non-Comprehensive Tests**: Ensure tests cover all claims.
- **Unfixed FAILs**: Fix failing tests immediately.
- **Assumptions**: Do not rely on memory or guessing.

---

This comprehensive guide ensures a structured approach to achieving a stable, fast GSI boot with real-time control, leveraging the strengths of both Moos and Ins while adhering to strict guidelines and preserving all evidence.
