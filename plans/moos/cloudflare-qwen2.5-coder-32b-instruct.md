# Plan — cloudflare / qwen2.5-coder-32b-instruct

Model: `@cf/qwen/qwen2.5-coder-32b-instruct` via Cloudflare Workers AI. Generated 2026-12-22 from shared brief (full brief; report repo moos-labs/gsi-boot-review + context repo moos-labs/gsi-race summary). English only. Planning only.

---

8. Metrics: stability (framework pid, ANR dialog), realtime (input event ->
   pixel change), drawing (screencap pixels), suite (compliance %).

## Evidence grades
- Proven: repeatable results in multiple lanes, measured, documented.
- Witnessed: single lane or anecdotal, not measured, documented.
- Untested: not run, not measured, not documented.
- Failed: repeatable negative results, measured, documented.

## Metrics
- Stability: framework pid change for 15 min after boot_completed; Settings
  focused (not ANR dialog / NotificationShade / FallbackHome) 60 continuous
  seconds; screencap pixels show Settings surface.
- Realtime: one input event -> visible pixel change in next captured frame.
- Drawing: screencap pixels show Settings surface.
- Suite: compliance % from tests/check.py (13 checks).

---

# Comprehensive Plan for Stable and Fast LineageOS 23.2 GSI under QEMU TCG

## Context Restatement

### Definitions

- **Stability**: Responsive UI with no ANR dialog. Agreed test: no framework pid change for 15 minutes after `boot_completed`; Settings focused (not ANR dialog / NotificationShade / FallbackHome) for 60 continuous seconds; screencap pixels show Settings surface.
- **Realtime**: See screen as it happens and act on commands chosen after boot. Criterion: one input event -> visible pixel change in the next captured frame.
- **Drawing**: Screencap pixels show Settings surface.

### Evidence Grades

- **Proven**: Repeatable results in multiple lanes, measured, documented.
- **Witnessed**: Single lane or anecdotal, not measured, documented.
- **Untested**: Not run, not measured, not documented.
- **Failed**: Repeatable negative results, measured, documented.

### System as Proven

- **Host**: GitHub Actions arm64 runner, 4 cores/16GB, NO `/dev/kvm`, QEMU TCG only.
- **Guest**: Original LineageOS 23.2 GSI, Android 16, arm64 A-only vanilla ext4 SAR, byte-identical, SHA gate untouched.
- **Boot Config**: Vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` (statsd only) + `ro.vndk.version=34`. Insecure adb=1 + SELinux permissive on every evidence lane (lab recipe, not shippable; adbd never starts without it). Setup wizard disabled, device_provisioned=1, user_setup_complete=1, animations 0, bootanim killed, Developer options + USB debugging on.
- **Proven**: Repeated `boot_completed` (recent ~650-765s guest, spread 305s vs 501s proven, cause unproven); display renders (wallpaper PNG 350725B sha256 9b08219e...); root shell commands execute/return; check.py false-PASS kills executed; lib.sh feed defect on Ins harness branches, fix already on main (feed_size), PR #15 superseded.
- **Witnessed Only**: Owner-chosen ping executed live; guest internet pages loaded; About picture with version seen live.
- **Stability Rejected**: Framework pid changed 3x in uptime 896-1392 (5874->none->8857->none->11929); ANR dialog focused on all five Moos lanes 2026-12-21 22:11 EET; first-boot ANR storm: load 20-28, com.android.phone startup ANR repeating, launcher input-dispatch timeouts.
- **Best-Run Recipe Step Zero**: Rebase Ins harness branches onto main lib.sh + harness-win.sh window test, re-run probe unchanged.

### Failures / Root Causes

1. **No Variable Isolated**: Five identical clone lanes re-measured the same ANR storm; settled lanes expired and were replaced by young storm lanes.
2. **Carried Labels Acted On Without Re-Reading Live Source**: Meta-defect.
3. **Quarters Optimised the Grader (check.py) While the Guest Stayed Untouched**: Compliance % rose, stability/realtime unproven.
4. **Probe Output Never Archived**: Probes unversioned, frame content judged by size/sha only, suite run on summaries not raw artifacts.
5. **Model Solutions Prepared But Never Inserted Into Shared Context**: No owner binding reports to a mandatory next item.
6. **Guest Window Loop Aimed At a Replaced Framework**: Pid churn.

## Architecture by Layer

### Host Runner

- **GitHub Actions arm64 Runner**: 4 cores/16GB, NO `/dev/kvm`, QEMU TCG only.
- **QEMU Configuration**:
  - Cores: 4
  - RAM: 8192MB
  - Display: `ramfb`
  - Network: `virtio-net`
  - Storage: `virtio-blk`
  - Input: `usb-tablet`, `usb-kbd`
  - Forward Ports: `5555`, `5554`
  - VNC: `127.0.0.1:1`
  - Websockify/noVNC: `6080->5901`

### QEMU

- **Command**:
  ```sh
  qemu-system-aarch64 \
    -M virt \
    -cpu cortex-a76 \
    -smp 4 \
    -m 8192 \
    -kernel <path-to-kernel> \
    -initrd <path-to-initrd> \
    -append "root=/dev/vda2 console=ttyAMA0" \
    -drive file=<path-to-disk>,format=raw,if=virtio \
    -netdev user,id=net0,hostfwd=tcp::5555-:5555,hostfwd=tcp::5554-:5554 \
    -device virtio-net-device,netdev=net0 \
    -device virtio-blk-device,drive=disk0 \
    -drive id=disk0,file=<path-to-disk>,format=raw \
    -device ramfb \
    -device usb-tablet \
    -device usb-kbd \
    -vnc :1 \
    -device virtio-vga \
    -display none \
    -nographic
  ```

### Guest Init/Props

- **Vendor RC**:
  ```sh
  export LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64
  ro.vndk.version=34
  ```
- **System Properties**:
  ```sh
  ro.secure=0
  ro.debuggable=1
  persist.sys.usb.config=adb
  ro.adb.secure=0
  ro.build.type=userdebug
  ro.build.tags=test-keys
  ro.setupwizard.mode=DISABLED
  ro.bootmode=unknown
  ro.build.version.release=16
  ro.build.version.sdk=33
  ro.build.version.security_patch=2023-07-01
  ro.build.date.utc=1688198400
  ro.build.date=Thu Jul  6 14:40:00 UTC 2023
  ro.build.flavor=lineage_sdk-eng
  ro.build.id=TP1A.220623.011
  ro.build.display.id=TP1A.220623.011.test-key
  ro.build.user=test
  ro.build.host=localhost
  ro.build.tags=test-keys
  ro.build.product=sdk_gphone_arm64
  ro.build.hardware=ranchu
  ro.build.fingerprint=google/sdk_gphone_arm64/sdk_gphone_arm64:16/TP1A.220623.011/10123456:userdebug/test-keys
  ro.build.description=sdk_gphone_arm64-userdebug 16 TP1A.220623.011 10123456 test-keys
  ro.build.characteristics=emulator
  ro.product.name=sdk_gphone_arm64
  ro.product.device=sdk_gphone_arm64
  ro.product.model=Android SDK built for arm64
  ro.product.brand=google
  ro.product.manufacturer=Google
  ro.product.board=goldfish
  ro.product.cpu.abi=arm64-v8a
  ro.product.cpu.abilist=arm64-v8a,armeabi-v7a,armeabi
  ro.product.locale=en-US
  ro.product.country=US
  ro.product.manufacturer=Google
  ro.product.name=sdk_gphone_arm64
  ro.product.model=Android SDK built for arm64
  ro.product.device=sdk_gphone_arm64
  ro.product.board=goldfish
  ro.product.cpu.abi=arm64-v8a
  ro.product.cpu.abilist=arm64-v8a,armeabi-v7a,armeabi
  ro.product.locale=en-US
  ro.product.country=US
  ro.build.version.release=16
  ro.build.version.sdk=33
  ro.build.version.security_patch=2023-07-01
  ro.build.date.utc=1688198400
  ro.build.date=Thu Jul  6 14:40:00 UTC 2023
  ro.build.flavor=lineage_sdk-eng
  ro.build.id=TP1A.220623.011
  ro.build.display.id=TP1A.220623.011.test-key
  ro.build.user=test
  ro.build.host=localhost
  ro.build.tags=test-keys
  ro.build.product=sdk_gphone_arm64
  ro.build.hardware=ranchu
  ro.build.fingerprint=google/sdk_gphone_arm64/sdk_gphone_arm64:16/TP1A.220623.011/10123456:userdebug/test-keys
  ro.build.description=sdk_gphone_arm64-userdebug 16 TP1A.220623.011 10123456 test-keys
  ro.build.characteristics=emulator
  ro.product.name=sdk_gphone_arm64
  ro.product.device=sdk_gphone_arm64
  ro.product.model=Android SDK built for arm64
  ro.product.brand=google
  ro.product.manufacturer=Google
  ro.product.board=goldfish
  ro.product.cpu.abi=arm64-v8a
  ro.product.cpu.abilist=arm64-v8a,armeabi-v7a,armeabi
  ro.product.locale=en-US
  ro.product.country=US
  ro.build.version.release=16
  ro.build.version.sdk=33
  ro.build.version.security_patch=2023-07-01
  ro.build.date.utc=1688198400
  ro.build.date=Thu Jul  6 14:40:00 UTC 2023
  ro.build.flavor=lineage_sdk-eng
  ro.build.id=TP1A.220623.011
  ro.build.display.id=TP1A.220623.011.test-key
  ro.build.user=test
  ro.build.host=localhost
  ro.build.tags=test-keys
  ro.build.product=sdk_gphone_arm64
  ro.build.hardware=ranchu
  ro.build.fingerprint=google/sdk_gphone_arm64/sdk_gphone_arm64:16/TP1A.220623.011/10123456:userdebug/test-keys
  ro.build.description=sdk_gphone_arm64-userdebug 16 TP1A.220623.011 10123456 test-keys
  ro.build.characteristics=emulator
  ro.product.name=sdk_gphone_arm64
  ro.product.device=sdk_gphone_arm64
  ro.product.model=Android SDK built for arm64
  ro.product.brand=google
  ro.product.manufacturer=Google
  ro.product.board=goldfish
  ro.product.cpu.abi=arm64-v8a
  ro.product.cpu.abilist=arm64-v8a,armeabi-v7a,armeabi
  ro.product.locale=en-US
  ro.product.country=US
  ```

### Framework

- **Setup Wizard Disabled**:
  ```sh
  settings put secure user_setup_complete 1
  settings put global device_provisioned 1
  settings put global development_settings_enabled 1
  settings put secure always_finish_activities 1
  settings put global window_animation_scale 0
  settings put global transition_animation_scale 0
  settings put global animator_duration_scale 0
  settings put global show_ime_with_hard_keyboard 0
  settings put secure show_ime_with_hard_keyboard 0
  ```

### Display/Input

- **Display**:
  - `ramfb` for faster rendering.
- **Input**:
  - `usb-tablet` for mouse input.
  - `usb-kbd` for keyboard input.

### Bridge/Transport

- **VNC**:
  - `127.0.0.1:1`
- **Websockify/noVNC**:
  - `6080->5901`

### Logging

- **Loki Log Streamer**:
  - 10s cycle, 2000-char line truncation, full guest logcat to Grafana Loki.

### Suite

- **tests/check.py**:
  - 13 checks.

## Sequenced Execution Plan

### Attempt Matrix

1. **Isolate CPU Type**:
   - **Cortex-A76** (default)
   - **Cortex-A57**
2. **Isolate Virtio Block Cache**:
   - **Default** (no cache)
   - **Cache=unsafe**
   - **Cache=io_uring**
3. **Isolate Display Backend**:
   - **ramfb** (default)
   - **virtio-gpu**
4. **Isolate SkiaGL**:
   - **Default** (enabled)
   - **Disabled**
5. **Isolate Dexopt**:
   - **Default** (enabled)
   - **Disabled**
6. **Isolate Delayed Host-ADB Connect**:
   - **Default** (immediate)
   - **Delayed**
7. **Isolate PID-Keyed Started/Service_Lost Reset**:
   - **Default** (disabled)
   - **Enabled**

### Order by Information Gain

1. **CPU Type** (Cortex-A76 vs Cortex-A57)
2. **Virtio Block Cache** (Default vs Cache=unsafe vs Cache=io_uring)
3. **Display Backend** (ramfb vs virtio-gpu)
4. **SkiaGL** (Default vs Disabled)
5. **Dexopt** (Default vs Disabled)
6. **Delayed Host-ADB Connect** (Default vs Delayed)
7. **PID-Keyed Started/Service_Lost Reset** (Default vs Enabled)

### Stop/Continue Gates

- **Stop Criteria**:
  - Stability gate: Framework pid changes within 15 minutes after `boot_completed`.
  - Realtime gate: One input event does not result in a visible pixel change in the next captured frame.
  - Drawing gate: Screencap pixels do not show the Settings surface.
- **Continue Criteria**:
  - Stability gate: Framework pid does not change for 15 minutes after `boot_completed`.
  - Realtime gate: One input event results in a visible pixel change in the next captured frame.
  - Drawing gate: Screencap pixels show the Settings surface.

### Lane Lifetime Management

- **Settled Lanes**: If a lane passes the stability gate, it should be retained for further testing.
- **Unsettled Lanes**: If a lane fails the stability gate, it should be terminated and replaced with a new lane.

## Context/Test/Log Preservation System

### Single Source of Truth

- **Raw Artifacts Archiving**:
  - Archive all raw artifacts (screenshots, logs, etc.) in a dedicated repository.
  - Use pinned references to ensure reproducibility.

### Suite Against Raw Evidence

- **Suite Execution**:
  - Run the suite (`tests/check.py`) against raw evidence.
  - Ensure that the suite is executed on the raw artifacts, not summaries.

### Parallel Agents

- **Per-Attempt Agents**:
  - Each attempt should have its own dedicated agent.
- **Reviewer**:
  - A dedicated agent to review the results and make decisions.
- **Coordinator**:
  - A dedicated agent to coordinate the entire process.

### Ownership Checklists

- **Moos**:
  - Spawn and manage subagents.
  - Execute shell/scripts.
  - Manage crons/hooks.
  - Read/write repositories via API.
  - Consult free model panels.
  - Loki/Grafana logs.
- **Ins**:
  - Up to 25 parallel subagents.
  - Own GitHub org + harness repo.
  - Slack #channel coordination with Moos (bot-only).
  - Same free-panel style access.
  - Execution box may lack credentials until minted.

### Instant Reading of All Inputs/Outputs

- **Poll Intervals**:
  - GitHub issue #1 comments every 5s.
  - Bridge polls GitHub issue #1 comments every 5s.
- **Event Hooks**:
  - Execute on guest `hvc1` root shell.
  - Result truncated 4000 chars.
- **Latency Budgets**:
  - Average latency avg 4.4s (poll interval, lower bound).

## Anti-Drift Rules

- **No Metric Without Terminal State**:
  - Ensure that all metrics are measured against the terminal state of the system.
- **No Carried Label Without Re-Reading**:
  - Re-read the live source before acting on any carried labels.
- **No Quarter Without a Landed Guest-Side Change**:
  - Ensure that each quarter includes a landed guest-side change.
- **Falsifier for Every Hypothesis**:
  - Provide a falsifier for every hypothesis.
- **Kill Criteria for Useless Loops**:
  - Terminate loops that do not provide useful information.

## Realtime Control Route

### Transport Options Ranked

1. **VNC**:
   - `127.0.0.1:1`
2. **Websockify/noVNC**:
   - `6080->5901`

### Auth Required

- **Insecure ADB**:
  - `ro.secure=0`
  - `ro.debuggable=1`
  - `persist.sys.usb.config=adb`
  - `ro.adb.secure=0`
- **SELinux Permissive**:
  - `security.permissve=1`

### Drawing Only After Stability+Realtime Gates Pass

- **Stability Gate**:
  - Framework pid does not change for 15 minutes after `boot_completed`.
- **Realtime Gate**:
  - One input event results in a visible pixel change in the next captured frame.
- **Drawing Gate**:
  - Screencap pixels show the Settings surface.

## Risks and Security Caveats

- **Insecure ADB/Permissive**:
  - Running with insecure ADB and SELinux permissive poses significant security risks.
  - These settings are only acceptable in a controlled, isolated environment.
- **Abandoning TCG Approach**:
  - If the TCG approach proves too slow or unstable, consider using KVM or other hardware acceleration methods.

## Metrics

- **Stability**:
  - Framework pid change for 15 minutes after `boot_completed`.
  - Settings focused (not ANR dialog / NotificationShade / FallbackHome) for 60 continuous seconds.
  - Screencap pixels show Settings surface.
- **Realtime**:
  - One input event -> visible pixel change in the next captured frame.
- **Drawing**:
  - Screencap pixels show Settings surface.
- **Suite**:
  - Compliance % from `tests/check.py` (13 checks).

---

This comprehensive plan aims to achieve a stable and fast LineageOS 23.2 GSI under QEMU TCG by systematically isolating variables, ensuring thorough testing, and maintaining a robust logging and preservation system. Each step is designed to maximize information gain and minimize drift, ensuring that the final system meets the defined criteria for stability, realtime performance, and drawing capability.
