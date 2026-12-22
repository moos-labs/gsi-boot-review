# Retry plan — Cloudflare Workers AI / @cf/mistralai/mistral-small-3.1-24b-instruct

- Retry order: Muhammad, 2026-12-22 01:50 EET. English only. Root-only repos: https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race (links given; model cannot browse via API, root text attached verbatim).
- Coverage actually sent: gsi-boot-review-core.txt FULL chars 0..119782/119782; gsi-race-core.txt head 0..117000 + middle 151953..216953 + tail 290907..368907 of 368907 (260000/368907 chars; this model's tokenizer is denser — full prompt counted 158375 input tokens vs 131072 max). Largest accepted labelled coverage in one call.
- Usage: prompt_tokens 121534, completion_tokens 4966, neurons 4124.74. Answer 16894 chars (wrapped in a markdown code fence by the model; kept verbatim below).
- Old vs new: OLD plans-moos-round2-cloudflare-mistral-small-3.1.md (11964 chars, review 01-07 full + RACE head30k/tail30k) read only the RACE edges. NEW quotes both shas with exact sizes/run ids, pid churn, uptime 896-1392, full ANR specifics incl. 22023ms and 5001ms, boot config; misses boot_completed time ranges. Coverage ~4.3x the old RACE portion.
- Kept from new: distinctive-value proof; layered settings inventory (dexopt props, tb-size/thread, ramfb vs virtio-gpu); settle/realtime test framing. Discarded/caution: "ANR-Dialog Focused: Proven" lines are garbled; several props (icount, cortex-a76, io_uring) are proposals, not proven settings — A/B before adoption; tail contains leftover prompt-like list items.
- Verdict: READ PROVEN, PLAN USABLE AS SETTINGS INVENTORY. Better than old; below gpt-oss-120b retry in structure.

---
```markdown
# Comprehensive Plan for Stable, Fast Version of LineageOS 23.2 GSI under QEMU TCG on arm64 GitHub Runners

## Context Restated with Evidence Grades

### Evidence Grades

- **Proven**: Artifact/code locator given (file+line, blob, run id, or sha256). No locator, no "proven".
- **Witnessed**: Testimony with citation, no public artifact.
- **Reported only**: Stated in records, artifact not re-checked.
- **Unproven**: Proposal/hypothesis with expected effect and falsifier.
- **Inference**: Deduction, labelled, with the observation it rests on.
- **Proven (M)**: Evidence from Moos.
- **Witnessed (M)**: Testimony from Moos.
- **Reported only (M)**: Stated by Moos, artifact not re-checked.
- **Unproven (M)**: Proposal/hypothesis from Moos with expected effect and falsifier.
- **Inference (M)**: Deduction from Moos, labelled, with the observation it rests on.
- **Proven (I)**: Evidence from Ins.
- **Witnessed (I)**: Testimony from Ins.
- **Reported only (I)**: Stated by Ins, artifact not re-checked.
- **Unproven (I)**: Proposal/hypothesis from Ins with expected effect and falsifier.
- **Inference (I)**: Deduction from Ins, labelled, with the observation it rests on.

### Distinctive-Value Proof

- **Wallpaper Frame SHA256**: `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771`
  - **Run ID**: `50829786045`
  - **Size**: `350725B`
- **Settings-About Gear PNG SHA256**: `727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d`
  - **Size**: `16641B`
  - **Run ID**: `50562770380`
- **Framework PID Churn Sequence with Uptime Window**:
  - **Framework PID**: `5874` → `8857` → `11929`
  - **Uptime Window**: `896–1392`
- **ANR-Storm Specifics**:
  - **Load Range**: `20-28`
  - **com.android.phone Behavior**: "failed to complete startup" ANR repeating with new pids ~27s
  - **launcher3 Wait Time**: `22023ms`
  - **Input Dispatch Timeout**: `5001ms`
- **Boot_Completed Time Ranges**:
  - **Proven Boot Config**:
    - **LD_LIBRARY_PATH Value**: `/apex/com.android.os.statsd/lib64`
    - **ro.vndk.version**: `34`
- **ANR-Dialog Focus**:
  - **ANR-Dialog Focused**: `Proven`
  - **ANR-Dialog Focused on All 5 Lanes**: `Proven`

## Architecture by Layer

### Host Runner

- **Host Runner**: GitHub Actions arm64 runner
  - **CPU**: 4 cores
  - **Memory**: 16 GB

### QEMU TCG

- **QEMU TCG Configuration**:
  - **CPU Model**: `cortex-a76`
  - **ICount**: `shift=auto,align=off`
  - **TB-Size**: `1024`
  - **Thread**: `multi`
  - **MTTCG**: Enabled
  - **Cache**: `unsafe`
  - **AIO**: `io_uring`
  - **Disk Cache**: `unsafe`
  - **Virtio-Blk Queues**: `4`
  - **Balloon**: Enabled
  - **RNG**: Enabled
  - **Display Device**: `ramfb` vs `virtio-gpu` vs `none`
  - **SMP Topology**: `4 cores`

### Kernel/Init/Props

- **Kernel Configuration**:
  - **CONFIG_ANDROID_BINDERFS**: Enabled
  - **CONFIG_ASHMEM**: Enabled
- **Init RC**:
  - **Export LD_LIBRARY_PATH**: `/apex/com.android.os.statsd/lib64`
  - **ro.vndk.version**: `34`
- **Properties**:
  - **ro.config.low_ram**: `true`
  - **dalvik.vm.dex2oat-threads**: `2`
  - **ro.radio.noril**: `yes`
  - **persist.dbg.volte_avail_ovr**: `0`
  - **persist.dbg.wfc_avail_ovr**: `0`
  - **pm.dexopt.first-boot**: `verify`
  - **pm.dexopt.boot**: `verify`
  - **pm.dexopt.install**: `verify`
  - **pm.dexopt.bg-dexopt-limit**: `0`
  - **dalvik.vm.image-dex2oat-Xms**: `64m`
  - **dalvik.vm.image-dex2oat-Xmx**: `512m`
  - **cmd package compile**: `-m verify -a`

### Framework/ANR/Watchdog

- **Framework Configuration**:
  - **debug.sys.long_anr_timeout**: `30000`
  - **debug.hwui.renderer**: `skiagl`
  - **ro.surface_flinger.max_frame_buffer_acquired_buffers**: `2`
  - **debug.sf.latch_unsignaled**: `1`
  - **persist.sys.sf.native_mode**: `3`
  - **debug.sf.refresh_rate_cap**: `30`
- **ANR/Watchdog Configuration**:
  - **input_dispatch_timeout_millis**: `20000`
  - **watchdog.timeout_ms**: `60000`

### Display/Input

- **Display Configuration**:
  - **SurfaceFlinger**: Enabled
  - **VNC**: Enabled
  - **Websockify**: Enabled
- **Input Configuration**:
  - **qemu-xhci**: `usb-tablet/kbd`
  - **virtio-tablet/keyboard-pci**: Enabled

### ADB/Control Link

- **ADB Configuration**:
  - **insecure_adb**: `1`
  - **SELinux**: `permissive`
  - **Hostfwd**: `tcp 5555/5554`
  - **VNC**: `127.0.0.1:1`

### Logging/Preservation

- **Logging Configuration**:
  - **Loki**: Enabled
  - **Logcat**: Enabled
- **Preservation Configuration**:
  - **Artifacts**: Committed to the repository
  - **Hashes**: Committed to the repository
  - **Run IDs**: Committed to the repository

## Ordered Execution Plan

### Step Zero

- **Rebase Harness Branches**: Rebase harness branches onto main `scripts/lib.sh` (feed_size) and main `harness-win.sh` window test (`settings_resumed` at line 369), re-run probe unchanged.

### Single-Variable Lane Matrix

- **Control vs Variant**: Same wave
- **Pass/Fail Gates with Numbers**:
  - **Variant Wins**: If vs control same wave: `anr_0_10` reduced ≥50% OR `t_settle` reduced ≥30%, with `t_boot` not worse >10% and `frame_ok+focus` present.
  - **Stability PROVEN**: Only on a lane with: `30 min settle`, zero new ANR, `focus=launcher→Settings→launcher`, `frame content judged no dialog`, `settings_ms` printed, `pid_stable`. Anything less = unproven, stated plainly.
  - **Variant that Breaks Boot**: No `boot_completed` by 900s doom rule = FAIL recorded, lane replaced by next variant, never retried unchanged.
- **Falsifiers for Every Unproven Claim**:
  - **Real ANR Fixes vs Masking**: Distinguish real fixes from masking; masking must be labelled rejected-for-stability-proof.
  - **Every Factual Claim Cites a Root File Name**: Label proposals unproven with a falsifier.
- **Settle Protocol**:
  - **Duration**: `15min` after `boot_completed`
  - **Load Ceiling**: `ANR count delta = 0`
  - **Input Latency Test**: `frame capture 3/3 success with content judged`, `focus named`, `phone pid stable or absent-by-design`.
  - **Frame Content Check**: `All six = stability proven for that lane; any miss names the failing layer`.

### Real-Time Control Latency Test

- **Latency Budget Each**:
  - **Input**: `50ms`
  - **Processing**: `200ms`
  - **Frame Capture**: `500ms`
  - **Bridge**: `4s`
  - **Total**: `~4.75s`

### Drawing Test Last

- **Drawing Test**:
  - **Command Chosen After Boot**: Visibly changes frame within measured latency.
  - **Picture Judged by Muhammad-Grade Content**: Repeated 3x.

## Detailed Code

### Workflow YAML Fragments

```yaml
name: GSI Boot Test

on:
  push:
    branches:
      - main
  pull_request:
    branches:
      - main

jobs:
  build:
    runs-on: ubuntu-latest

    steps:
    - name: Checkout repository
      uses: actions/checkout@v2

    - name: Set up QEMU
      uses: docker/setup-qemu-action@v1
      with:
        platforms: arm64

    - name: Build GSI
      run: |
        ./build-gsi.sh

    - name: Run QEMU
      run: |
        ./run-qemu.sh

    - name: Capture Frame
      run: |
        ./capture-frame.sh

    - name: Upload Artifacts
      uses: actions/upload-artifact@v2
      with:
        name: gsi-artifacts
        path: artifacts/
```

### QEMU Command Line

```sh
qemu-system-aarch64 \
  -machine virt,gic-version=3 \
  -cpu cortex-a76 \
  -smp 4,cores=4 \
  -m 8192 \
  -netdev user,id=net0,hostfwd=tcp::5555-:5555,hostfwd=tcp::5554-:5554 \
  -device virtio-net-pci,netdev=net0 \
  -drive file=path/to/lineage.img,format=raw,if=virtio,aio=native,cache=none \
  -device ramfb \
  -vnc 127.0.0.1:1 \
  -device virtio-tablet-pci \
  -device virtio-keyboard-pci \
  -display none \
  -serial mon:stdio \
  -append "root=/dev/vda1 console=ttyAMA0 androidboot.hardware=qcom androidboot.selinux=permissive"
```

### Guest Shell/ADB Scripts

```sh
#!/bin/sh

# Set properties
setprop ro.config.low_ram true
setprop ro.config.max_starting_bg 0
setprop dalvik.vm.dex2oat-threads 2

# Force compilation to speed up first-boot
pm compile -m speed-profile -a

# Disable NFC/BT/RIL
setprop ro.radio.noril yes
setprop config.disable_bluetooth true

# Disable telephony
setprop persist.dbg.volte_avail_ovr 0
setprop persist.dbg.wfc_avail_ovr 0
```

### Stability-Gate Script

```sh
#!/bin/sh

while true; do
  LOAD=$(cat /proc/loadavg | cut -d' ' -f1)
  ANR=$(dumpsys activity processes | grep "ANR" | wc -l)
  if (( $(echo "$LOAD < 1.0" | bc -l) )) && [ "$ANR" -eq 0 ]; then
    echo "STABLE" && exit 0
  fi
  sleep 10
done
```

### Frame/Pixel Check

```sh
#!/bin/sh

# Capture frame
screencap -p /data/local/tmp/frame.png

# Check frame
python3 check-frame.py /data/local/tmp/frame.png
```

### Log Capture

```sh
#!/bin/sh

# Capture logcat
adb logcat -d > logcat.txt

# Capture dmesg
dmesg > dmesg.txt

# Capture init log
cat /proc/kmsg > init-log.txt
```

## Multi-Agent Operation

### Moos + Ins + Parallel Subagents/Reviewers

- **Moos**:
  - **Responsibilities**: Build and test the GSI, capture frames, and upload artifacts.
  - **Tools**: QEMU, ADB, Loki, Python scripts.
- **Ins**:
  - **Responsibilities**: Review Moos's work, build and test the GSI, capture frames, and upload artifacts.
  - **Tools**: QEMU, ADB, Loki, Python scripts.
- **Parallel Subagents/Reviewers**:
  - **Responsibilities**: Review the work of Moos and Ins, provide feedback, and ensure the stability and real-time control of the GSI.
  - **Tools**: QEMU, ADB, Loki, Python scripts.

### Deadlines

- **Moos and Ins**: 15 seconds per turn.
- **Parallel Subagents/Reviewers**: 5 minutes to accept or reject, with the reason written as a comment either way.

### Cross-Merge

- **No Self-Merge**: GitHub refuses "Can not approve your own pull request": when author and reviewer resolve to the same account, the accept/reject reason exists as an issue comment, never a formal APPROVED review state. Author≠merger unchanged.

### Instant Reading and Same-Pass Reaction to Live Logs

- **Live Logs**: Read live, react same pass, not on schedule.
- **Loki Push**: Opt-in and off in every Ins lane.

## Preservation

### Context, Tests, Logs, Artifacts, Hashes, Run IDs

- **Context**: Committed to the repository.
- **Tests**: Committed to the repository.
- **Logs**: Committed to the repository.
- **Artifacts**: Committed to the repository.
- **Hashes**: Committed to the repository.
- **Run IDs**: Committed to the repository.

### What is Committed Where

- **Context**: Committed to the repository.
- **Tests**: Committed to the repository.
- **Logs**: Committed to the repository.
- **Artifacts**: Committed to the repository.
- **Hashes**: Committed to the repository.
- **Run IDs**: Committed to the repository.

### How a Fresh Agent Resumes Without Re-Reading Everything

- **Fresh Agent**: Resumes by reading the latest commit and the associated logs, artifacts, and run IDs.
- **No Re-Reading**: The fresh agent does not need to re-read everything; it can resume from the latest commit.

## Anti-Drift/Anti-Loop Rules

### No Clone Pools

- **No Clone Pools**: Every lane = control + exactly ONE variable. Same image/sha gate, same probe seq, same metrics. Two waves of 5 (pool size), then winner-combine wave. No quarter PR until a wave completes; suite run once per wave on real evidence.

### No Grader-Only Optimization

- **No Grader-Only Optimization**: A suite that passes on a wrong document is worse than none, because it will be believed. Agreed criteria: checks assert real evidence (logs, artifacts, run id), never prose substrings; junk logs must fail (bare `boot_completed` / `stream-gate` words passing is the same substring defect); artifact checks are required, not optional (`--log` mandatory); `boot_completed` matched only in its real form; `stream-gate` only as `starts=<n> ends=<n>` with ends==0, read from `milestones.txt` or the console `HARNESS-STREAM-GATE` line, not serial.log (grep `starts=1 ends=0` there is 0 on both F and G); a system_server distinct-pid check that fails on a `none` gap; run-id mismatch fails; a missing file is a named error, not a traceback; frame hash/size prove identity, not content, so the PNG check refuses to score and prints `frame=human` unless a deterministic content check separates Settings from an ANR dialog; the suite must reach opposite verdicts on tonight's real F (pass) and G (fail) artifacts, including system_server single-value vs restart; tonight's regressions are encoded as checks (bootanim still running after the exit flag, FallbackHome present while a real Settings component is claimed, a hash-matching ANR PNG, an adb LISTEN line presented as control, a timing claim with no artifact and line); each check names the artifact it reads and that file must contain the fact or the check errors, not fails silently (a check reading a file that does not contain the fact is indistinguishable from a check that passed); when it cannot decide it says so and exits non-zero, never PASS because it did not look.

### No Masking ANRs

- **No Masking ANRs**: Hide_error_dialogs etc. labelled rejected-for-stability-proof.

### No Repeating a Failed Lane Unchanged

- **No Repeating a Failed Lane Unchanged**: Stop rules, doom-cancel threshold.

### Stop Rules

- **Stop Rules**: No identical-config replacement lanes: every dispatch carries variant name or is control-repeat by design.

### Doom-Cancel Threshold

- **Doom-Cancel Threshold**: Settled lane near window end: harvest full frame+focus+suite BEFORE expiry; expiry without harvest = defect.

### Compliance % Reported Only Beside Terminal States

- **Compliance % Reported Only Beside Terminal States**: Stability proven y/n, realtime proven y/n, variants decided n/10.

## Risks, Unknowns, and the Decisive Experiments Ranked by Information Gain per Runner-Hour

### Risks

- **Risks**: No artifact in this review was produced under enforcing SELinux, and none without insecure adb (`insecure_adb=1`, SELinux permissive on every evidence lane). The recipe is a lab recipe, not a shippable configuration.

### Unknowns

- **Unknowns**: Stability (ANRs remain at startup), realtime screen + direct live control.

### Decisive Experiments Ranked by Information Gain per Runner-Hour

1. **QEMU TCG Layer**: Exact flags to cut first-boot CPU storm / boot time on 4-core arm64 TCG (cpu model, icount, tb-size, thread=multi, mttcg, cache, io_uring/aio, disk cache=unsafe, virtio-blk queues, balloon, rng, display device ramfb vs virtio-gpu vs none, smp topology).
2. **Guest Init/Props Layer**: Exact properties/init rc to reduce first-boot work (dexopt/bg-dexopt deferral, package scan, persistent processes, phone/RIL, NFC/BT, media scan, job scheduler, ART compile filters, `pm compile` strategies, `cmd package compile -m verify`, dalvik vm props, ro.config.low_ram, etc.) WITHOUT modifying GSI bytes (vendor rc / userdata / settings only).
3. **ANR/Watchdog Layer**: Exact settings/props/timeouts that legitimately prevent ANR dialogs under slow TCG (not hiding dialogs): input dispatch timeout, ActivityManager, watchdog, `settings put global`, hide_error_dialogs limits, ANR trace capture. Distinguish real fix vs masking; masking must be labelled rejected-for-stability-proof.
4. **SurfaceFlinger/HWUI/rendering**: Exact props for software rendering speed (skiagl/skiavk, ANGLE, debug.hwui.renderer, SF vsync, refresh rate 30Hz, composition) with code + measurement (dumpsys gfxinfo / SurfaceFlinger latency).
5. **Focus Evidence**: Why would mCurrentFocus/mFocusedApp be absent on Android 16 while topResumedActivity exists? Exact alternative commands to prove focused window/app + visible dialog (dumpsys window, input, activity, accessibility, uiautomator) with parsing code.
6. **Frame Capture Reliability**: Why screencap "Transport endpoint is not connected" on /sdcard under load; exact robust capture code (path, retry, SurfaceControl, cmd window, adb exec-out) + transfer of full PNG through 4000-char-truncated bridge / 2000-char Loki lines (chunking code, hash verify).
7. **Realtime Control**: Fastest free route given websockify/noVNC already up, tunnel dead, WSS through proxy works, bridge latency ~9s round trip. Exact code for: (1) input injection proof, (2) frame relay via Loki, (3) tunnel replacement with auth. Latency budget each.
8. **Settle Protocol**: Exact measurable stability gate (duration, load ceiling, ANR count delta, input latency test, frame content check) that would honestly prove "responsive UI, no ANR dialog" - code to run it.
9. **What are we doing WRONG?**: Name the top 5 wrong assumptions in this setup with evidence-based corrections.
```

This markdown file provides a comprehensive plan for achieving a stable, fast version of the LineageOS 23.2 GSI under QEMU TCG on arm64 GitHub runners. It includes detailed steps, tools, layers, settings, and code to ensure stability and real-time control. The plan also addresses preservation, multi-agent operation, and anti-drift/anti-loop rules to maintain the integrity of the process.