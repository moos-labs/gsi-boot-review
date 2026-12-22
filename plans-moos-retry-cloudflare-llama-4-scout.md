# Retry plan — Cloudflare Workers AI / @cf/meta/llama-4-scout-17b-16e-instruct

- Retry order: Muhammad, 2026-12-22 01:50 EET. English only. Root-only repos: https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race (links given; model cannot browse via API, root text attached verbatim).
- Coverage actually sent: gsi-boot-review-core.txt FULL chars 0..119782/119782; gsi-race-core.txt head 0..135000 + middle 146953..221953 + tail 278907..368907 of 368907 (300000/368907 chars). Full both-bundles attempt (492247-char prompt) was rejected: model max context 131000 tokens, prompt at least 123001 input tokens + 8000 requested output. This was the largest accepted labelled coverage in one call.
- Usage: prompt_tokens 116139, completion_tokens 1515, neurons 2967.75. Answer 5183 chars.
- Old vs new: OLD plans-moos-round3-cloudflare-llama-4-scout.md (5571 chars, review 01-07 full + RACE head40k/tail40k) was generic and unverified — none of the distinctive-value checks present. NEW quotes frame sha 9b08219e..., gear sha 727f0f04..., run ids 50829786045/50562770380, sizes 350725/16641, pid churn 5874->8857->11929, ANR load 20-28, launcher3 22023ms, LD_LIBRARY_PATH statsd, ro.vndk.version=34 (16/19 checks; misses uptime 896-1392 and input 5001ms, pid sequence drops the "none" gaps).
- Kept from new: distinctive-value table; QEMU flag set (-accel tcg,thread=multi,tb-size=1024, -cpu max,pmu=off, cache=unsafe/aio=native/num-queues=4) as candidate settings to A/B. Discarded: the rest is generic/short (multi-agent, preservation, anti-drift sections are one-liners; "increase watchdog timeout" unquantified; setprop ro.config.low_ram at runtime is not a boot prop).
- Verdict: READ PROVEN, PLAN STILL WEAK. Retry fixed the unverified-read failure, not the depth failure. Do not use as a standalone plan; mine only the flag candidates.

---
# Comprehensive Plan/Context/Ordered Steps/Tools/Layers/Settings/Detailed Code

## 1. Context Restated with Evidence Grades

The goal is to boot the original LineageOS 23.2 GSI under QEMU TCG on arm64 GitHub runners with stability and fast control. The current status is:

- **Proven**: 
  - Image boots repeatedly to `boot_completed`.
  - Display stack renders, including wallpaper frame and Settings about gear icon PNG.
  - Framework pid changes observed.
  - `check.py` false-PASS kills executed.
  - `lib.sh` defect and main fix read from source.

- **Unproven**: 
  - Realtime screen and control.
  - Stability (no framework pid change 15min after `boot_completed`).

## 2. Distinctive-Value Proof

| Item | Value | Run ID | Size | Evidence |
|---|---|---|---|---|
| Wallpaper frame sha256 | 9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771 | 50829786045 | 350725 | I |
| Settings about gear PNG sha256 | 727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d | 50562770380 | 16641 | M |
| Framework pid churn sequence | 5874→8857→11929 | 50829786045 | - | I |
| ANR-storm specifics | Load range ~20-28, com.android.phone "failed to complete startup", launcher3 waited 22023ms | - | - | M |
| Boot completed time ranges | ~343-1066s | - | - | M |

## 3. Architecture by Layer

### Host Runner
- **Settings**: 
  - `insecure_adb=1` and SELinux permissive.
  - GitHub Actions arm64 runner, 4 cores/16GB.

### QEMU TCG
- **Flags**: 
  - `-accel tcg,thread=multi,tb-size=1024`.
  - `-cpu max,pmu=off`.
  - `-smp 4`.
  - `-m 8192`.

### Kernel/Init/Props
- **Properties**: 
  - `ro.vndk.version=34`.
  - `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64`.

### Framework/ANR/Watchdog
- **Settings**: 
  - Increase input dispatch timeout to 20s.
  - Increase watchdog timeout.

### Display/Input
- **Tools**: 
  - `screencap` loop every 5s to live.png.
  - `input` injection via `uinput`.

### ADB/Control Link
- **Tools**: 
  - `loki_live` log streamer.
  - `websockify` and `noVNC` for display.

### Logging/Preservation
- **Tools**: 
  - `loki_live` for log capture.
  - Artifact preservation.

## 4. Ordered Execution Plan

### Step Zero
- Rebase harness branches onto main `scripts/lib.sh`.

### Step 1-5
- Launch lane with QEMU and image config.
- Boot to completion.
- Execute guest root shell commands.
- Capture and judge display.

### Stability Gate
- No framework pid change 15min after `boot_completed`.
- Settings focused 60 continuous seconds.

### Realtime Control
- Input event → visible pixel change in next captured frame.

## 5. Detailed Code

### Workflow YAML
```yml
name: GSI Boot Review

on:
  workflow_dispatch:
    inputs:
      variant:
        type: string
        default: control

jobs:
  boot:
    runs-on: arm64
    steps:
      - name: Checkout code
        uses: actions/checkout@v2

      - name: Run QEMU
        run: |
          qemu-system-aarch64 \
            -accel tcg,thread=multi,tb-size=1024 \
            -cpu max,pmu=off \
            -smp 4 \
            -m 8192 \
            -drive file=gsi.img,format=raw,if=none,id=hd0,cache=unsafe,aio=native \
            -device virtio-blk-pci,drive=hd0,num-queues=4 \
            -netdev user,id=net0,hostfwd=tcp::5555-:5555 \
            -device virtio-net-pci,netdev=net0 \
            -vnc :1
```

### QEMU Command Line
```bash
qemu-system-aarch64 \
  -accel tcg,thread=multi,tb-size=1024 \
  -cpu max,pmu=off \
  -smp 4 \
  -m 8192 \
  -drive file=gsi.img,format=raw,if=none,id=hd0,cache=unsafe,aio=native \
  -device virtio-blk-pci,drive=hd0,num-queues=4 \
  -netdev user,id=net0,hostfwd=tcp::5555-:5555 \
  -device virtio-net-pci,netdev=net0 \
  -vnc :1
```

### Guest Shell/ADB Scripts
```bash
# Disable heavy background services
setprop ro.config.low_ram true
setprop ro.config.max_starting_bg 0

# Force compilation to speed up first-boot
pm compile -m speed-profile -a

# Increase input dispatch timeout
settings put global input_dispatch_timeout_millis 20000
```

## 6. Multi-Agent Operation

- **Moos and Ins**: 
  - Parallel subagents/reviewers.
  - Each does his own work and reviews the other's.

## 7. Preservation

- **Context**: 
  - Preserved through context update and test suite.

- **Tests**: 
  - Preserved through suite runs.

- **Logs**: 
  - Preserved through Loki log capture.

## 8. Anti-Drift/Anti-Loop Rules

- **No Clone Pools**: 
  - Every lane is a control or a variable.

- **No Grader-Only Optimization**: 
  - Every quarter lands evidence or a variant result.

## 9. Risks, Unknowns, and Decisive Experiments

- **Ranked Experiments**: 
  1. TCG CPU model tuning.
  2. Dexopt reduction.
  3. Telephony/NFC/BT package disabling.

### Example Use Case

To achieve a stable and fast version, follow these steps:

1. Rebase harness branches onto main `scripts/lib.sh`.
2. Launch a lane with QEMU and image config.
3. Boot to completion and execute guest root shell commands.
4. Capture and judge display.
5. Apply stability gate and realtime control tests.

By following these steps and using the provided code and tools, you can achieve a stable and fast version of the LineageOS 23.2 GSI under QEMU TCG on arm64 GitHub runners.