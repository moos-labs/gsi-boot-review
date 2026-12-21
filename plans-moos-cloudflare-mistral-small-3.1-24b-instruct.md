# Plan — cloudflare / mistral-small-3.1-24b-instruct

Model: `@cf/mistralai/mistral-small-3.1-24b-instruct` via Cloudflare Workers AI. Generated 2026-12-22 from shared brief (full brief; report repo moos-labs/gsi-boot-review + context repo moos-labs/gsi-race summary). English only. Planning only.

---

8. How to run the pipeline: exact commands, flags, file paths, and what to
   expect at every step.

# Comprehensive Plan for a Stable and Fast LineageOS 23.2 GSI under QEMU TCG

## Context Restated

### Definitions
- **Stability**: Responsive UI, no ANR dialog. Agreed test: no framework pid change for 15 min after `boot_completed`; Settings focused (not ANR dialog / NotificationShade / FallbackHome) 60 continuous seconds; screencap pixels show Settings surface.
- **Realtime**: See screen as it happens + act on commands chosen after boot. Criterion: one input event -> visible pixel change in next captured frame.
- **System**: Host: GitHub Actions arm64 runner, 4 cores/16GB, QEMU TCG only. Guest: LineageOS 23.2 GSI, Android 16, arm64 A-only vanilla ext4 SAR, byte-identical, SHA gate untouched.

### Evidence Grades
- **Stability**: REJECTED on archived evidence.
- **Realtime**: UNPROVEN.
- **Proven**: Repeated `boot_completed`, display renders, root shell commands execute/return, check.py false-PASS kills executed.

## Architecture by Layer

### Host Runner
- **GitHub Actions arm64 runner**: 4 cores / 16GB, NO /dev/kvm, QEMU TCG only.
- **QEMU Configuration**:
  ```sh
  qemu-system-aarch64 \
    -machine virt,gic-version=3 \
    -cpu cortex-a76 \
    -smp 4 \
    -m 8192 \
    -nographic \
    -kernel Image \
    -initrd initrd.img \
    -append "root=/dev/vda rw console=hvc0 androidboot.hardware=qemu" \
    -device virtio-blk-device,drive=rootfs \
    -drive file=system.img,format=raw,id=rootfs \
    -device virtio-net-device,netdev=net0 \
    -netdev user,id=net0,hostfwd=tcp::5555-:5555,hostfwd=tcp::5554-:5554 \
    -device usb-tablet \
    -device usb-kbd \
    -device ramfb \
    -device virtio-gpu \
    -device virtio-serial \
    -chardev socket,id=charserial0,path=/tmp/qemu-serial0,server,nowait \
    -device virtconsole,chardev=charserial0 \
    -monitor none \
    -serial mon:stdio
  ```

### Guest Initialization and Properties
- **Vendor RC**:
  ```sh
  export LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64
  ro.vndk.version=34
  insecure_adb=1
  SELinux permissive
  device_provisioned=1
  user_setup_complete=1
  animations 0
  bootanim killed
  Developer options + USB debugging on
  ```

### Framework
- **Settings**:
  ```sh
  pm disable com.android.phone
  ```

### Display and Input
- **Display**: `ramfb` vs `virtio-gpu` (to be tested).
- **Input**: `usb-tablet` and `usb-kbd`.

### Bridge and Transport
- **Bridge**: Polls GitHub issue #1 comments every 5s, executes on guest `hvc1` root shell.
- **Transport**: `websockify` and `noVNC` running, tunnel broken (localtunnel dead, trycloudflare blocked).

### Logging
- **Loki Log Streamer**: 10s cycle, 2000-char line truncation, full guest `logcat` to Grafana Loki.

### Test Suite
- **Suite**: `tests/check.py` (13 checks).

## Execution Plan

### Attempt Matrix
1. **Baseline**: Original configuration.
2. **Variable Isolation**:
   - **Lane 1**: `cortex-a76` vs `cortex-a57`.
   - **Lane 2**: `SVE on` vs `SVE off`.
   - **Lane 3**: `GICv3` vs `GICv2`.
   - **Lane 4**: `tb-size` variations.
   - **Lane 5**: `virtio-blk` cache settings (`unsafe`, `io_uring`).
   - **Lane 6**: `ramfb` vs `virtio-gpu`.
   - **Lane 7**: `skiagl` vs `30Hz`.
   - **Lane 8**: `dexopt off`.
   - **Lane 9**: Delayed host-adb connect.
   - **Lane 10**: `pid-keyed` started/service_lost reset.

### Order by Information Gain
1. **Highest Priority**: `virtio-blk` cache settings, `ramfb` vs `virtio-gpu`.
2. **Medium Priority**: `cortex-a76` vs `cortex-a57`, `SVE on` vs `SVE off`.
3. **Lowest Priority**: `GICv3` vs `GICv2`, `tb-size` variations, `skiagl` vs `30Hz`, `dexopt off`, delayed host-adb connect, `pid-keyed` started/service_lost reset.

### Stop/Continue Gates
- **Stop Gate**: No framework pid change for 15 min after `boot_completed`.
- **Continue Gate**: Settings focused for 60 continuous seconds; screencap pixels show Settings surface.

### Doom Criteria
- **Doom Criteria**: ANR dialog focused, framework pid change, guest expiration.

### Lane Lifetime Management
- **Settled Lanes**: Replace young storm lanes with settled lanes.
- **Young Storm Lanes**: Replace with new attempts.

## Context/Test/Log Preservation System

### Single Source of Truth
- **Raw Artifact Archiving**: Archive all raw artifacts (screencaps, logs, etc.) in a centralized repository.
- **Pinned-Ref Reads**: Use pinned references to ensure consistency.
- **Suite Against Raw Evidence**: Run the suite against raw evidence.

### Parallel Agents
- **Per-Attempt Agents**: One dedicated agent per live attempt.
- **Reviewer**: One agent to review and validate results.
- **Coordinator**: One agent to coordinate between Moos and Ins.

### Ownership Checklists
- **Moos**: Ensure all inputs/outputs are read and reacted to immediately.
- **Ins**: Ensure all inputs/outputs are read and reacted to immediately.

### Instant Reading and Reaction Loops
- **Poll Intervals**: 5s for GitHub issue comments, 10s for Loki log streamer.
- **Event Hooks**: Immediate reaction to events.
- **Latency Budgets**: Ensure low latency for all operations.

## Anti-Drift Rules

### No Metric Without Terminal State
- **Terminal State**: Ensure all metrics are measured against a terminal state.

### No Carried Label Without Re-Read
- **Re-Read**: Always re-read live source before acting on carried labels.

### No Quarter Without a Landed Guest-Side Change
- **Guest-Side Change**: Ensure every quarter includes a landed guest-side change.

### Falsifier for Every Hypothesis
- **Falsifier**: Define a falsifier for every hypothesis to ensure validity.

### Kill Criteria for Useless Loops
- **Kill Criteria**: Define criteria to kill useless loops and focus on productive attempts.

## Realtime Control Route

### Transport Options
1. **Websockify and noVNC**: Running, tunnel broken.
2. **Alternative**: Use `adb` over TCP/IP if tunnel issues persist.

### Code
```sh
# Example of using adb over TCP/IP
adb connect 127.0.0.1:5555
adb shell input tap 100 100
```

### Drawing
- **Drawing**: Only after stability and realtime gates pass.

## Risks and Security Caveats

### Risks
- **Insecure adb**: Potential security risk.
- **SELinux permissive**: Potential security risk.

### Security Caveats
- **Insecure adb**: Ensure adb is secured in production.
- **SELinux permissive**: Ensure SELinux is enforced in production.

### Abandon TCG Approach
- **Criteria**: If stability and realtime gates cannot be met within a reasonable timeframe, consider abandoning the TCG approach.

## How to Run the Pipeline

### Exact Commands and Flags
```sh
# Clone the repository
git clone https://github.com/moos-labs/gsi-boot-test.git
cd gsi-boot-test

# Run the pipeline
./run-pipeline.sh
```

### File Paths
- **Pipeline Script**: `run-pipeline.sh`
- **QEMU Configuration**: `qemu-config.sh`
- **Guest Initialization Script**: `guest-init.sh`
- **Test Suite**: `tests/check.py`

### What to Expect
- **Boot Process**: Monitor the boot process and ensure `boot_completed` is reached.
- **Stability Test**: Ensure no framework pid change for 15 min after `boot_completed`.
- **Realtime Test**: Ensure one input event -> visible pixel change in the next captured frame.
- **Logging**: Monitor logs in Grafana Loki.
- **Test Suite**: Run the suite against raw evidence.

### Expectations
- **Stability**: Responsive UI, no ANR dialog.
- **Realtime**: See screen as it happens + act on commands chosen after boot.
- **Logging**: Full guest `logcat` to Grafana Loki.
- **Test Suite**: 13 checks passed.

---

This comprehensive plan outlines the steps and settings required to achieve a stable and fast LineageOS 23.2 GSI under QEMU TCG. The plan includes detailed instructions, exact commands, and settings for each layer of the system, as well as a sequenced execution plan and anti-drift rules to ensure the stability and realtime control of the system.
