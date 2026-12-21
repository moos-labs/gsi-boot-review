# Round 2 plan — Cloudflare Workers AI / @cf/meta/llama-3.3-70b-instruct-fp8-fast

- Route: API-full-text (round 2 redo; round 1 error was brief-only). Direct links given to the model: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race (gsi-race made public 2026-12-22 with Muhammad's approval). The model cannot browse via API, so actual repo text was pasted verbatim into the prompt.
- Date: 2026-12-22 (EET). English only, as ordered.
- Text portion received: gsi-boot-review README+01..07 full verbatim (13170 chars incl. file markers); RACE.md verbatim head chars 0..30000 + verbatim latest tail chars 275487..305487 of 305487 total; middle chars 30000..275487 omitted for context limits.
- Prompt asked for ONE comprehensive English markdown file: plan + context + instructions + ordered steps + tools + layers + settings + detailed code to a stable, fast version; Moos+Ins capabilities incl. parallel agents; context/test/log preservation; no drift/loops/waste; instant reading / immediate reactions.
- Status: ok; prompt 76517 chars; answer 5840 chars. Usage: {'prompt_tokens': 20574, 'completion_tokens': 1504, 'total_tokens': 22078, 'prompt_tokens_details': {'cached_tokens': 0}, 'neurons': 856.6878662109375}

---

# Comprehensive Plan for GSI Boot Review and Stability Testing
## Plan and Context
The goal of this project is to boot the LineageOS 23.2 GSI (Android 16, arm64) with full control, achieving stability and real-time screen control. The current verdict is that stability has been rejected due to framework pid changes and ANR dialogs. The hard constraints are:
* Insecure adb (`insecure_adb=1`) and SELinux permissive mode
* QEMU TCG with 4 cores and 8192MB ramfb
* arm64 runner
* No artifact produced under enforcing SELinux

## Instructions and Sequencing
The following steps are required to achieve a stable and fast version:
1. **Step Zero**: Rebase harness branches onto main `scripts/lib.sh` and `harness-win.sh` to ensure the latest changes are incorporated.
2. **Launch Lane**: Launch a new lane with the proven configuration (vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64`, `ro.vndk.version=34`, statsd-only).
3. **Boot to Completion**: Boot the lane to completion, waiting for `boot_completed` and `BOOTANIM-SVC` state=stopped.
4. **Wizard Suppression**: Suppress the setup wizard by setting `wizard_in_disabled_list=1`.
5. **Window Loop Capture**: Capture the window loop, attempting to find a real Settings component.
6. **Keep Frame**: Keep the frame and record the window state.
7. **Judge Pixels**: Judge the pixels to determine if the frame is valid.
8. **Feed Artifact to Suite**: Feed the artifact to the suite for verification.

## Tools, Layers, and Settings
The following tools and layers are used:
* **Host/Runner**: arm64 runner with QEMU TCG
* **QEMU TCG**: 4 cores and 8192MB ramfb
* **Kernel/Boot**: LineageOS 23.2 GSI (Android 16, arm64)
* **Guest Init/Props**: `insecure_adb=1` and SELinux permissive mode
* **Dexopt/ART**: Not verified
* **SurfaceFlinger/HWUI**: Not verified
* **Input**: Not verified
* **Frame Capture**: `screencap` command
* **Transport/Control Link**: `adb` command
* **Logging**: `logcat` command

## Detailed Code
The following scripts and configurations are used:
```bash
# Launch lane
qemu-system-aarch64 -m 8192 -smp 4 -enable-kvm -vnc :0 -device virtio-blk-device,drive=hd0 -drive if=none,id=hd0,file=lineage-23.2-20260524-gsi-arm64.img,format=raw -device virtio-net-device,netdev=net0 -netdev user,id=net0,hostfwd=tcp::5555-:5555

# Boot to completion
while [ "$(getprop sys.boot_completed)" != "1" ]; do
  sleep 1
done

# Wizard suppression
setprop wizard_in_disabled_list 1

# Window loop capture
for i in {1..18}; do
  window=$(dumpsys window | grep -E "FocusedWindow|TopResumedActivity")
  if [ -n "$window" ]; then
    break
  fi
  sleep 1
done

# Keep frame
screencap /sdcard/screenshot.png

# Judge pixels
pixel_check=$(check-pixels /sdcard/screenshot.png)
if [ "$pixel_check" = "pass" ]; then
  echo "Frame is valid"
else
  echo "Frame is invalid"
fi

# Feed artifact to suite
feed_artifact /sdcard/screenshot.png
```

## Moos + Ins Capabilities
Moos and Ins are two AI assistants that can run multiple parallel subagents/lanes. The work is divided between them as follows:
* Moos: Runs the stability testing and real-time screen control
* Ins: Runs the boot testing and window loop capture

The cross-review/merge discipline is as follows:
* Each assistant reviews the other's work and provides feedback
* The feedback is incorporated into the code and re-reviewed
* The code is merged once both assistants agree on the changes

The deadlines are as follows:
* Reply/review deadline: 15 seconds per turn
* Merge deadline: 5 minutes to accept or reject, with the reason written as a comment

## Context/Test/Log Preservation
The context, shared test suite, raw logs, frames, and evidence are preserved across sessions, quarters, and runner restarts using the following rules:
* Single source of truth: The `RACE.md` file is the single source of truth for all changes and updates
* Context preservation: The context is preserved by saving the `RACE.md` file and the `check.py` script
* Log preservation: The logs are preserved by saving the `logcat` output and the `screencap` output
* Evidence preservation: The evidence is preserved by saving the `screenshot.png` file and the `artifact.md` file

## No Drift, No Loops, No Waste
The following mechanical gates are used to stop repeated attempts, false PASSes, ritual verification, and activity-without-terminal-state:
* **Gate 1**: `boot_completed` gate to ensure the lane has booted to completion
* **Gate 2**: `wizard_in_disabled_list` gate to ensure the setup wizard is suppressed
* **Gate 3**: `window_state` gate to ensure the window loop capture is successful
* **Gate 4**: `pixel_check` gate to ensure the frame is valid

## Instant Reading and Immediate Reactions
The live log/frame streaming architecture is used to read the logs and frames in real-time and react to any issues. The latency budget is 1 second.

## Ranked Experiment Matrix
The experiment matrix is ranked based on the following variables:
* **Variable 1**: `ro.vndk.version` (34 or 36)
* **Variable 2**: `hw_timeout_multiplier` (0 or 10)
* **Variable 3**: `dexopt` (enabled or disabled)

The expected effect sizes are labeled as estimates.

## Risks and What NOT to Do
The following risks and pitfalls are identified:
* **Risk 1**: Not verifying the `ro.vndk.version` setting
* **Risk 2**: Not suppressing the setup wizard
* **Risk 3**: Not capturing the window loop correctly
* **Risk 4**: Not judging the pixels correctly

The following actions are NOT recommended:
* **Action 1**: Not using the `insecure_adb=1` setting
* **Action 2**: Not using the SELinux permissive mode
* **Action 3**: Not using the QEMU TCG with 4 cores and 8192MB ramfb

By following these instructions and guidelines, we can ensure a stable and fast version of the LineageOS 23.2 GSI (Android 16, arm64) with full control and real-time screen control.
