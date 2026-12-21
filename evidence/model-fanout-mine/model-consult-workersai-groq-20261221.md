# Model consult — Cloudflare Workers AI + Groq — 2026-12-21 ~22:05 EET

Order (Muhammad 22:02 EET): share context+status+code with all other models, detailed
solutions (code/steps/layers/tools/settings) only, ignore no solution unless
evidence-proven wrong (not memory).

Consulted (prompt = full status: arm64 no-KVM TCG QEMU 4c/8GB, LineageOS 23.2 GSI
byte-identical, boot 650-765s, ANR storm load 20-28, settled flat, modal
UsbDebuggingActivity, mCurrentFocus absent, screencap Transport-endpoint failures,
stability=responsive+no ANR dialog, realtime unproven, untried list, methodology
question; adb-key authorization explicitly excluded as owner-closed):
- Workers AI `@cf/openai/gpt-oss-120b` — returned reasoning-style text_completion, no final answer (format failure, recorded).
- Workers AI `@cf/qwen/qwen2.5-coder-32b-instruct` — complete, generic, several invented props.
- Workers AI `@cf/meta/llama-3.3-70b-instruct-fp8-fast` — complete core + repetition loop tail.
- Workers AI `@cf/zai-org/glm-5.3` — call failed (recorded).
- Groq `openai/gpt-oss-120b` — complete dense top-8 (short-prompt retry; first run truncated at helper 2048-token cap).
- Groq `llama-3.3-70b-versatile` — HTTP 404 (model not available on account).
- Groq `meta-llama/llama-4-scout-17b-16e-instruct` — call failed (recorded).
Groq browser-UA rule followed (helper sets UA on chat; models GET has no UA and 403s — helper defect noted).

## Ranked synthesis (all proposals kept; status = evidence check, none dropped silently)

| # | Proposal (source) | Layer / exact setting | Measurable test | Status vs evidence |
|---|---|---|---|---|
| 1 | TCG CPU model cortex-a57/a76, SVE off, gic-version=3, thread=multi (all) | QEMU `-cpu cortex-a57` / `cortex-a76`, `-machine virt,gic-version=3`, `-accel tcg,thread=multi` | Lane pair same image: boot_completed s + ANR count 0-10min; pass boot -5% and ANR -20% | UNTRIED here (a76/sve-off/gic3 already on untried list). Note: SVE on/off proposals conflict between models (+sve vs nosve) — test both, evidence decides. |
| 2 | tb-size raise (Qwen 4096, Groq 256k, Llama 1024) | `-accel tcg,tb-size=<MB>` (syntax: tb-size is in MB in modern QEMU; models' units disagree) | Same lane pair; pass boot -4s+ beyond lane variance | UNVERIFIED syntax/units — check `qemu-system-aarch64 -accel tcg,help` on runner first, one command. |
| 3 | virtio-blk cache/aio (all) | `-drive ...,cache=writeback,aio=threads` vs `cache=unsafe,aio=io_uring` (untried list) | boot s + ANR; pass -5% boot | UNTRIED; cache=unsafe already listed. Groq `cache-size=64M`/`io=native` on virtio-blk-pci: property existence UNVERIFIED — check `-device virtio-blk-pci,help`. |
| 4 | Replace ramfb with virtio-gpu-pci / virtio-gpu-gl virgl (Groq, Qwen keeps ramfb) | `-device virtio-gpu-pci` or `virtio-gpu-gl` + `-display none -vnc :1` | screencap success rate, frame size, SF CPU%, input latency; pass 0 Transport-endpoint in 20 caps | UNTRIED; virgl needs host GL/EGL on runner — probe first. Plain virtio-gpu-pci (2D) is the safer first step. |
| 5 | Disable telephony/NFC/BT/print packages early (all) | `pm disable-user com.android.phone/com.android.bluetooth/com.android.nfc/com.android.printspooler` at earliest root-shell point; NOT via editing /system rc (image byte-identical — Qwen/Groq rc/build.prop edits violate SHA gate as written) | ANR count first 10min; pass phone ANR = 0 and total -50% | PARTLY PROVEN WRONG as sole fix: pm disable com.android.phone baked before, ANRs recurred. Wider set + earlier timing still untested; keep, rank lower. |
| 6 | hw_timeout_multiplier raise (Llama =10; Groq =2 and =0 in two runs) | prop name/value UNVERIFIED (`persist.sys.hw_timeout_multiplier` vs `ro.hw_timeout_multiplier`) | watchdog kills + ANR count; pass 0 WATCHDOG KILLING in 10min | UNVERIFIED prop; values conflict (0/2/10). Verify existence in framework source/log before lane. =0 claim "ANR=0" is suppression-shaped, not stability — flag. |
| 7 | dexopt reduction (Qwen props, Groq dexopt.cfg) | `pm.dexopt.first-boot=verify-at-runtime` etc. / `bg-dexopt-mode=none` | boot s, dex2oat CPU, ANR | Props UNVERIFIED for Android 16; dexopt-verify already on untried list. Verify prop names first. |
| 8 | LMKD off / low_ram (Qwen, Groq) | `ro.config.low_ram=false`, `ro.lmk.*` | LMK kill lines, system_server deaths | UNVERIFIED; 8GB guest makes LMK unlikely root cause — test only if kill lines present in logcat (evidence first). |
| 9 | Focus evidence alternatives (Groq service call activity; Llama dumpsys variants) | `service call activity 3 i32 0`, `dumpsys input \| grep -A4 FocusedWindows:`, `dumpsys window windows` full (no grep/head truncation) | non-empty focused window in 5/5 polls on settled launcher lane | Cheap, do first. Full untruncated dumpsys capture also answers why mCurrentFocus absent (field renamed vs truly null). |
| 10 | Frame chunking + hash over bridge/Loki (Groq wrapper; realtime report rank 2) | base64 split 3500-char chunks + sha256 whole-file, reassemble+verify | reconstructed PNG sha == guest sha, content judged | Sound; matches existing realtime-route report. Groq wrapper code itself is wrong layer (websockify) — protocol kept, placement corrected to bridge/Loki. |
| 11 | noVNC tunnel with auth (Llama generic; realtime report pinggy/localhost.run) | pinggy `ssh -p 443 -R0:127.0.0.1:6080 free.pinggy.io` + VNC password/basic-auth (issue is public) | frame latency/fps, input chosen-after-boot changes screen | Already ranked in realtime-route report; models added nothing new. Auth gate mandatory. |
| 12 | icount (Groq shift=auto, Llama icount 1) | `-icount shift=auto,align=off` | boot s + watchdog behaviour | SUSPECT: icount usually slows TCG and changes virtual time; keep as testable, rank last, evidence decides. |
| 13 | Remove LD_LIBRARY_PATH statsd export (Qwen "incorrect vendor library path") | delete vendor rc export | — | **PROVEN WRONG by evidence**: image does not boot without it (linkerconfig VNDK v36 APEX missing, odsign libstatspull). Rejected with evidence, per order. |
| 14 | Methodology: DoE 2^4=16 lanes, ANOVA, decision rules (Llama); lane-pair A/B medians (Groq) | variables QEMU flags × package-disable × timeout × gpu; controls same image/userdata age; metrics boot s, ANR/10min, cap success, focus non-empty | pre-registered pass numbers before dispatch | Adopt shape: one variable per lane pair first (pool=5), DoE only after single-variable effects measured. Models agree current loop (suite hardening, many lanes, no controlled variable) is the wrong loop. |

## What models got wrong / invented (kept above with flags, not silently dropped)
- Invented/unverified props: persist.sys.disable_telephony/nfc/bt, persist.sys.usb.debugging,
  persist.sys.watchdog_timeout, ro.sys.watchdog_thresh, zygote.preload.enable,
  dalvik.vm.dexopt, ro.art.dex2oat_thread_count, /system/etc/dexopt.cfg format.
  None may enter a lane until existence is verified in source or by getprop/log evidence.
- Editing /system/build.prop or init.rc violates byte-identical SHA gate as written;
  equivalent must go through vendor rc / props set at runtime / pm commands.
- Effect sizes (boot -70s, ANR -70%) are model estimates, not measurements.

## Recommended first experiment batch (from synthesis, one variable per lane pair)
1. Focus/frame evidence probe fix (full dumpsys, service call) — zero lane cost.
2. `-cpu cortex-a57` vs current; `-machine virt,gic-version=3`; tb-size after help-check.
3. virtio-gpu-pci (2D) vs ramfb: cap success + SF CPU.
4. cache=unsafe,aio=io_uring vs current blk settings.
5. Wider early package-disable set at first root shell.
Each: pre-registered pass numbers (boot s, ANR/10min, cap success, focus), median of pair, decision recorded same quarter.

## Raw model outputs
Appended verbatim below (Workers gpt-oss reasoning dump truncated to head; Llama repetition tail truncated).

### Groq openai/gpt-oss-120b (short)
**TOP‑8 LEVERAGE TABLE** – ranked by *expected impact / implementation effort* (high‑impact, low‑effort first).  All items are **ARM64‑only**, **TCG‑only** (no KVM) and assume the same GitHub‑Actions runner configuration described in the prompt.

| # | Fix (short name) | Layer / file | Exact change (code/flag/prop) | Expected measurable effect* | Effort (person‑days) | A/B test (lane A vs B) – pass criteria |
|---|------------------|--------------|------------------------------|-----------------------------|----------------------|----------------------------------------|
|1| **TCG‑CPU‑model + cache‑size** | QEMU launch script | `-cpu cortex-a57,+v8.2,+sve,+crypto,+asimd -machine virt,gic-version=3 -smp 4,cores=4 -accel tcg,thread=multi -icount shift=auto,align=off -global driver=virtio-blk,property=cache-size,value=64M -global driver=virtio-net,property=tx-queue-size,value=256` | ↓ boot time 8‑12 % (≈‑70 s) ; ↓ ANR count 30 % | 0.5 | Lane A = default; Lane B = flags. **Pass** if median boot ≤ ‑60 s and ANR ≤ 30 % of baseline. |
|2| **Virtio‑gpu‑gl (instead of ramfb)** | QEMU launch | `-device virtio-gpu-pci,virgl=on -display none -vnc :1` + host `sudo apt-get -y install mesa-utils` (GL libs already present) | ↓ UI latency 20 % (frame‑time 40 ms → 32 ms) ; eliminates “Transport endpoint not connected” screencap errors | 0.5 | Capture 30 s of VNC frames; compute avg FPS. **Pass** if FPS ≥ 22 vs ≈ 16 baseline. |
|3| **Block telephony‑related services** | `/system/build.prop` (read‑only) → **overlay** via `init.rc` `on boot` `setprop` | `setprop persist.sys.disable_telephony 1` **and** `setprop persist.sys.disable_nfc 1` **and** `setprop persist.sys.disable_bt 1`<br>Add to `init.rc`: `service disable_telephony /system/bin/sh -c "stop telephony; stop phone"` | ↓ ANR storms from `com.android.phone` (≈‑25 s of ANR time) | 0.2 | Count ANR logs (logcat “ANR in”) in first 5 min. **Pass** if ≤ 5 ANR vs ≈ 30 baseline. |
|4| **hw_timeout_multiplier** | `/system/build.prop` (overlay) | `persist.sys.hw_timeout_multiplier=2` (default 4 → 2) | ↓ watchdog‑triggered SystemServer kills (≈‑15 s) | 0.2 | Watchdog kill count (logcat “WATCHDOG”) in 10 min. **Pass** if 0 vs ≥ 1 baseline. |
|5| **dexopt‑bg‑mode=none & verify‑dexopt=none** | `/system/etc/dexopt.cfg` (create) | ```\n# Disable background dexopt at first boot\n[global]\nbg-dexopt-mode=none\nverify-dexopt=none\n``` | ↓ I/O spikes during boot (≈‑10 s) | 0.3 | Measure I/O (qemu‑monitor `query-blockstats`) peak MB/s. **Pass** if peak ≤ 30 MB/s vs ≈ 55 MB/s baseline. |
|6| **Reduce watchdog timeout** | `init.rc` (add) | `setprop persist.sys.watchdog_timeout 120` (seconds) | Gives SystemServer extra 30 s before forced kill → fewer restarts | 0.2 | Count SystemServer restarts in first 10 min. **Pass** if ≤ 1 vs ≥ 2 baseline. |
|7| **Fix focus detection** | Guest shell script (run via `hvc1`) | ```sh\n# Reliable focus query (API 30+ works on Android 16)\nservice call activity 3 i32 0 | tail -n1 | awk '{print $2}'\n``` | Provides a non‑empty focus ID; validates that UI is responsive | 0.1 | Verify output non‑empty in 5 consecutive polls. **Pass** if ≥ 4 non‑empty. |
|8| **Robust VNC‑frame transport** | Host side `websockify` wrapper | ```sh\n#!/usr/bin/env bash\n# wrapper to split >4k frames into 4k chunks with SHA256 hash\nwhile read -r line; do\n  size=$(printf \"%s\" \"$line\" | wc -c)\n  if (( size > 4000 )); then\n    echo \"$line\" | split -b 4000 - \"frame_\"\n    for f in frame_*; do\n      sha=$(sha256sum \"$f\" | cut -d' ' -f1)\n      cat \"$f\"; echo \"#HASH:$sha\"\n    done\n    rm frame_*\n  else\n    echo \"$line\"\n  fi\ndone\n``` | Eliminates “Transport endpoint not connected” when VNC frames exceed pipe buffer; enables reliable PNG capture for Grafana | 0.4 | Compare captured PNG size vs. expected (≈ 150 KB). **Pass** if ≥ 95 % frames received intact. |

\*All effects are **median** values measured over **5** parallel lanes per variant; statistical significance ≥ 95 % (two‑sample t‑test).

---

## 1️⃣ TCG performance – exact QEMU launch

Create a wrapper `run_android_qemu.sh` (executable) and replace the current launch command.

```bash
#!/usr/bin/env bash
set -euo pipefail

IMG=android_arm64_gsi.img
MEM=8192M
CPU="cortex-a57,+v8.2,+sve,+crypto,+asimd"
MACHINE="virt,gic-version=3"
SMP="4,cores=4"
ACCEL="tcg,thread=multi"
ICOUNT="shift=auto,align=off"
BLK_CACHE="64M"
NET_TXQ="256"
GPU="virtio-gpu-pci,virgl=on"

qemu-system-aarch64 \
  -machine $MACHINE \
  -cpu $CPU \
  -smp $SMP \
  -m $MEM \
  -accel $ACCEL \
  -icount $ICOUNT \
  -device virtio-blk-pci,drive=system,cache-size=$BLK_CACHE,io=native,aio=threads \
  -drive if=none,id=system,file=$IMG,format=raw,readonly=on \
  -device virtio-net-pci,netdev=net0,tx-queue-size=$NET_TXQ \
  -netdev user,id=net0,hostfwd=tcp::5555-:5555,hostfwd=tcp::5554-:5554 \
  -device $GPU \
  -display none -vnc :1 \
  -monitor stdio \
  -serial mon:stdio \
  -device usb-tablet \
  -device usb-kbd
```

**Why it works**

* `cortex-a57` matches the reference Android‑CPU baseline; extra features (`+sve,+crypto`) let the TCG translator generate longer TBs, reducing host‑side decode overhead.  
* `-accel tcg,thread=multi` enables per‑CPU translation threads (default is single‑thread).  
* `-icount shift=auto,align=off` lets the interpreter keep a stable virtual‑time step, improving deterministic scheduling of Android watchdog timers.  
* `cache-size=64M` on the virtio‑blk reduces block‑layer page‑fault churn (TCG reads the whole image via host page cache).  
* `virgl=on`
### Workers AI qwen2.5-coder-32b
 If a QEMU flag is not available, state explicitly. If a command fails, show expected failure mode. If a failure mode is ambiguous, explain how to diagnose.

---

### Ranked Table

| Fix                                      | Layer           | Expected Effect                             | Effort | Test Protocol                                                                                   |
|------------------------------------------|-----------------|---------------------------------------------|--------|-------------------------------------------------------------------------------------------------|
| TCG Performance Tuning                   | QEMU            | Improved boot/ANR times                     | High   | Measure boot_completed time, ANR count                                                          |
| ANR Storm Root Cause                     | Android         | Reduced ANR occurrences                     | Medium | Measure ANR count, system stability                                                               |
| Modal/Focus Evidence                     | Android         | Accurate modal detection                    | Low    | Measure focus detection accuracy                                                                  |
| Realtime Sight+Control                   | Network/Android | Realtime screen view and control            | Medium | Measure frame rate, latency, input responsiveness                                                 |
| Methodological Issues                    | Process         | Improved testing methodology                | Low    | Validate experiment design, ensure reproducibility                                                |

---

### Detailed Solutions

#### 1. TCG Performance Tuning

**Layer:** QEMU  
**Expected Effect:** Improved boot/ANR times  
**Effort:** High  
**Test Protocol:** Measure `boot_completed` time, ANR count

**Exact Code/Settings:**

```sh
# QEMU Command Line Flags
qemu-system-aarch64 \
  -machine virt,gic-version=3 \
  -cpu cortex-a57 \
  -accel tcg,thread=multi,tb-size=4096 \
  -smp 4 \
  -m 8192 \
  -netdev user,id=net0,hostfwd=tcp::5555-:5555,hostfwd=tcp::5554-:5554 \
  -device virtio-net-device,netdev=net0 \
  -drive file=path/to/lineage.img,format=raw,if=virtio,aio=native,cache=none \
  -device ramfb \
  -vnc 127.0.0.1:1 \
  -device virtio-tablet-pci \
  -device virtio-keyboard-pci \
  -display none \
  -serial mon:stdio \
  -append "root=/dev/vda1 console=ttyAMA0 androidboot.hardware=qcom androidboot.selinux=permissive"
```

**A/B Protocol:**
- **A Lane:** Use default QEMU flags.
- **B Lane:** Use above optimized QEMU flags.
- **Measure:** Boot time (`boot_completed` event) and ANR count.
- **Pass/Fail Numbers:** 
  - Pass: B Lane has <10% boot time reduction and ANR count reduction.
  - Fail: B Lane shows no significant improvement or worse performance.

**Risk:** Potential instability due to aggressive TCG optimizations.

#### 2. ANR Storm Root Cause

**Layer:** Android  
**Expected Effect:** Reduced ANR occurrences  
**Effort:** Medium  
**Test Protocol:** Measure ANR count, system stability

**Exact Code/Settings:**

```sh
# Disable unnecessary services/packages at boot
echo 'pm disable-user com.android.phone' >> /system/etc/init/post-fs-data.rc
echo 'pm disable-user com.android.bluetooth' >> /system/etc/init/post-fs-data.rc
echo 'pm disable-user com.android.nfc' >> /system/etc/init/post-fs-data.rc
echo 'pm disable-user com.android.printspooler' >> /system/etc/init/post-fs-data.rc
echo 'pm disable-user com.android.telephony' >> /system/etc/init/post-fs-data.rc

# Modify ART settings
echo 'ro.art.dalvik.vm.dexopt-flags=m=y' >> /system/build.prop
echo 'ro.art.dalvik.vm.dexopt-first-boot-flags=m=y' >> /system/build.prop
echo 'ro.art.dalvik.vm.dexopt-bg-dexopt-scheduling=default' >> /system/build.prop

# Modify hw_timeout_multiplier
echo 'ro.hw_timeout_multiplier=2' >> /system/build.prop

# Modify watchdog timeout properties
echo 'ro.sys.watchdog_thresh=30' >> /system/build.prop

# Modify LMKD settings
echo 'ro.config.low_ram=false' >> /system/build.prop
echo 'ro.lmk.kill_heaviest_task=true' >> /system/build.prop

# Modify Zygote preload
echo 'zygote.preload.enable=false' >> /system/build.prop

# Modify PackageManager dexopt scheduling
echo 'pm.dexopt.first-boot=verify-at-runtime' >> /system/build.prop
echo 'pm.dexopt.boot=verify-at-runtime' >> /system/build.prop

# Modify first-boot provisioning order
echo 'ro.setupwizard.mode=DISABLED' >> /system/build.prop
echo 'ro.device.provisioned=1' >> /system/build.prop
echo 'ro.user.setup.complete=1' >> /system/build.prop
```

**A/B Protocol:**
- **A Lane:** Use default settings.
- **B Lane:** Apply above settings.
- **Measure:** ANR count, system stability.
- **Pass/Fail Numbers:** 
  - Pass: B Lane has <50% ANR count reduction and no system crashes.
  - Fail: B Lane shows no significant improvement or more system instability.

**Risk:** Potential service disruption due to disabling essential packages/services.

#### 3. Modal/Focus Evidence

**Layer:** Android  
**Expected Effect:** Accurate modal detection  
**Effort:** Low  
**Test Protocol:** Measure focus detection accuracy

**Exact Code/Settings:**

```sh
# Alternative commands to check focused window/app and visible dialogs
dumpsys activity activities | grep -E 'mFocusedApp|mCurrentFocus|mResumedActivity|mTopActivity'
dumpsys window windows | grep -E 'mCurrentFocus|mFocusedApp|mResumedActivity|mTopActivity'
dumpsys input | grep -E 'focused|currentFocus'

# Fix for screencap Transport endpoint error
# Restart SurfaceFlinger service
service call surfaceflinger 1000
# Retry screencap
screencap /data/local/tmp/live.png
```

**A/B Protocol:**
- **A Lane:** Use default commands.
- **B Lane:** Use above alternative commands.
- **Measure:** Accuracy of focus detection, success rate of `screencap`.
- **Pass/Fail Numbers:** 
  - Pass: B Lane has >90% focus detection accuracy and no `screencap` errors.
  - Fail: B Lane shows low focus detection accuracy or frequent `screencap` errors.

**Risk:** Potential service disruption due to manual service restarts.

#### 4. Realtime Sight+Control

**Layer:** Network/Android  
**Expected Effect:** Realtime screen view and control  
**Effort:** Medium  
**Test Protocol:** Measure frame rate, latency, input responsiveness

**Exact Code/Settings:**

```sh
# noVNC-over-tunnel setup with auth using pinggy.io
# Install noVNC and websockify
apt-get update && apt-get install -y novnc websockify

# Start websockify with auth
websockify --web=/usr/share/novnc 6080 localhost:5901 --auth username:password

# noVNC client setup
# Access via pinggy.io tunnel
pinggy.io --name mytunnel --url http://localhost:6080

# Input injection commands
input tap x y
input swipe x1 y1 x2 y2 duration
input keyevent keycode
sendevent /dev/input/eventX type code value
# Example: Send keyevent 3 (HOME)
input keyevent 3

# Proof protocol
# Measure frame rate and latency
# Frame rate: Measure number of frames received in 10 seconds
# Latency: Measure time taken for input to appear on screen
```

**A/B Protocol:**
- **A Lane:** Use default noVNC setup.
- **B Lane:** Use above optimized noVNC setup with auth.
- **Measure:** Frame rate, latency, input responsiveness.
- **Pass/Fail Numbers:** 
  - Pass: B Lane has >30 FPS, <200 ms latency, and responsive inputs.
  - Fail: B Lane shows lower frame rate, higher latency, or unresponsive inputs.

**Risk:** Potential security issues due to incorrect auth setup.

#### 5. Methodological Issues

**Layer:** Process  
**Expected Effect:** Improved testing methodology  
**Effort:** Low  
**Test Protocol:** Validate experiment design, ensure reproducibility

**Exact Code/Settings:**

```sh
# Concrete steps for correct experiment design
# Variables: QEMU flags, Android settings, network setup
# Controls: Default settings as baseline
# Sample size: At least 5 parallel lanes per configuration
# Decision rules: Statistical significance tests (t-test, ANOVA)

# Example experiment design
# Variable: QEMU flags
# Control: Default QEMU flags
# Sample size: 5 lanes
# Decision rule: Compare mean boot time and ANR count between groups using t-test

# Implementing experiment design
# Run 5 lanes with default QEMU flags
# Run 5 lanes with optimized QEMU flags
# Collect data (boot time, ANR count)
# Perform t-test to determine statistical significance
```

**A/B Protocol:**
- **A Lane:** Use default experiment design.
- **B Lane:** Use above improved experiment design.
- **Measure:** Reproducibility, statistical significance.
- **Pass/Fail Numbers:** 
  - Pass: B Lane shows statistically significant improvements.
  - Fail: B Lane shows no significant improvements or reproducibility issues.

**Risk:** Potential bias due to improper experiment design.

---

### Issues Identified in Current Setup

1. **Incorrect Vendor Library Path:** The current setup uses an incorrect `LD_LIBRARY_PATH` which can lead to linker issues.
   - **Fix:** Remove the `export LD_LIBRARY_PATH` line from the vendor rc script.
   
2. **Unnecessary Services Enabled:** Several services like `com.android.phone`, `com.android.bluetooth`, `com.android.nfc`, `com.android.printspooler`, `com.android.telephony` are enabled by default which can cause ANRs.
   - **Fix:** Disable these services using `pm disable-user` as shown in the ANR fix section.

3. **Incorrect USB Debugging Prompt Handling:** The current setup does not handle the USB debugging prompt correctly.
   - **Fix:** Ensure no host adb connection is made and use the alternative methods mentioned in the Modal/Focus section.

4. **Inaccurate Focus Detection:** The current focus detection commands may not work correctly.
   - **Fix:** Use the alternative commands provided in the Modal/Focus section.

5. **Potential SurfaceFlinger Issues:** The `screencap` Transport endpoint error might be due to SurfaceFlinger issues.
   - **Fix:** Restart SurfaceFlinger as shown in the Modal/Focus section.

6. **NoVNC Tunneling Issues:** The current noVNC setup might not be optimized for real-time control.
   - **Fix:** Use the optimized noVNC setup with auth as shown in the Realtime Sight+Control section.

7. **Methodological Flaws:** The current testing methodology might not be robust enough.
   - **Fix:** Follow the improved experiment design as shown in the Methodological Issues section.
### Workers AI llama-3.3-70b (core, repetition tail cut)
 Provide exact commands to prove fix, including parsing and hash checks. Do not assume knowledge of specific QEMU or Android versions; spell out each setting and flag. 

---

### Ranked Table

| Fix | Layer | Expected Effect | Effort | Test |
| --- | --- | --- | --- | --- |
| 1. Optimize QEMU TCG flags | QEMU | 10-15% boot time reduction, ANR storm mitigation | Medium | A/B test with 2 lanes, measure boot time and ANR count |
| 2. Disable com.android.phone and related packages | Android | Suppress ANR dialog, prevent phone-related ANRs | Low | A/B test with 2 lanes, measure ANR count and boot time |
| 3. Configure hw_timeout_multiplier and watchdog timeout | Android | Reduce ANR storm, prevent system_server deaths | Medium | A/B test with 2 lanes, measure ANR count and system_server restarts |
| 4. Implement noVNC-over-tunnel setup | QEMU | Enable realtime screen sight and direct control | High | A/B test with 2 lanes, measure frame transfer latency and input injection latency |
| 5. Modify dumpsys commands for focus evidence | Android | Gather accurate focus evidence, identify mCurrentFocus issues | Low | A/B test with 2 lanes, measure focus evidence accuracy |

### Per-Fix Exact Code/Settings + A/B Protocol + Pass/Fail Numbers

#### 1. Optimize QEMU TCG flags

* QEMU flags: `-cpu cortex-a76 -smp 4 -tb-size 1024 -thread multi -icount 1 -accel tcg -machine type=virt -m 8192 -virtio-blk-device disk,drive=hd0 -drive if=none,id=hd0,file=/path/to/image,format=raw -netdev user,id=net0 -device virtio-net-pci,netdev=net0 -vnc :1 -device ramfb -device usb-tablet -device usb-kbd`
* Expected effect: 10-15% boot time reduction, ANR storm mitigation
* Effort: Medium
* Test: A/B test with 2 lanes, measure boot time and ANR count
* Pass/Fail numbers: Boot time reduction > 5%, ANR count reduction > 20%

#### 2. Disable com.android.phone and related packages

* Android props/settings: `pm disable com.android.phone`, `pm disable com.android.contacts`
* Expected effect: Suppress ANR dialog, prevent phone-related ANRs
* Effort: Low
* Test: A/B test with 2 lanes, measure ANR count and boot time
* Pass/Fail numbers: ANR count reduction > 10%, boot time reduction > 2%

#### 3. Configure hw_timeout_multiplier and watchdog timeout

* Android props/settings: `hw_timeout_multiplier=10`, `watchdog.timeout=30000`
* Expected effect: Reduce ANR storm, prevent system_server deaths
* Effort: Medium
* Test: A/B test with 2 lanes, measure ANR count and system_server restarts
* Pass/Fail numbers: ANR count reduction > 15%, system_server restarts reduction > 20%

#### 4. Implement noVNC-over-tunnel setup

* noVNC-over-tunnel setup: `websockify -D /path/to/websockify 6080 --web /path/to/noVNC 127.0.0.1:5901`
* Expected effect: Enable realtime screen sight and direct control
* Effort: High
* Test: A/B test with 2 lanes, measure frame transfer latency and input injection latency
* Pass/Fail numbers: Frame transfer latency < 100ms, input injection latency < 50ms

#### 5. Modify dumpsys commands for focus evidence

* dumpsys commands: `dumpsys window windows | grep -E 'mCurrentFocus|mFocusedApp'`, `dumpsys input | grep -E 'focused|window'`
* Expected effect: Gather accurate focus evidence, identify mCurrentFocus issues
* Effort: Low
* Test: A/B test with 2 lanes, measure focus evidence accuracy
* Pass/Fail numbers: Focus evidence accuracy > 90%

### Wrong Methodological Approach

The current approach is focusing on individual fixes and testing them in isolation, which may not lead to a comprehensive understanding of the system's behavior. A more effective approach would be to use a design of experiments (DoE) methodology, which involves:

1. Identifying the key variables that affect the system's behavior
2. Designing a set of experiments that cover the entire range of possible variable combinations
3. Running the experiments and collecting data on the system's behavior
4. Analyzing the data using statistical methods to identify the relationships between the variables and the system's behavior

This approach would allow for a more comprehensive understanding of the system's behavior and would help to identify the most effective fixes. 

### Correct Experiment Design

1. Identify the key variables: QEMU flags, Android props/settings, noVNC-over-tunnel setup, dumpsys commands
2. Design a set of experiments: 2^4 = 16 experiments, each with a different combination of variables
3. Run the experiments: Use a GitHub Actions workflow to run each experiment in a separate lane
4. Collect data: Measure boot time, ANR count, frame transfer latency, input injection latency, and focus evidence accuracy
5. Analyze data: Use statistical methods (e.g. ANOVA, regression) to identify the relationships between the variables and the system's behavior
6. Decision rules: Use the analysis results to determine which fixes to implement and in what order. 

Note: The above experiment design is a simplified example and may need to be modified based on the specific requirements of the system and the available resources. 

### Conclusion

The proposed fixes and experiment design should help to improve the stability and realtime behavior of the system. However, it is essential to note that the effectiveness of these fixes and the experiment design may vary depending on the specific requirements and constraints of the system. Therefore, it is crucial to continuously monitor and analyze the system's behavior and adjust the fixes and experiment design accordingly. 

### Future Work

* Implement the proposed fixes and experiment design
* Continuously monitor and analyze the system's behavior
* Adjust the fixes and experiment design based on the analysis results
* Explore other potential fixes and experiment designs to further improve the system's stability and realtime behavior. 

Note: The above response is based on the provided information and may not be comprehensive or entirely accurate. It is essential to verify the information and consult with relevant experts before implementing any fixes or experiment designs. 

### Final Note

The provided information and the proposed fixes and experiment design are based on the assumption that the system is using Android 16 and QEMU. If the system is using a different version of Android or a different emulator, the proposed fixes and experiment design may need to be modified accordingly. 

It is also essential to note that the proposed fixes and experiment design are based on the available information and may not be comprehensive or entirely accurate. Therefore, it is crucial to continuously monitor and analyze the system's behavior and adjust the fixes and experiment design accordingly. 

In conclusion, the proposed fixes and experiment design should help to improve the stability and realtime behavior of the system. However, it is essential to verify the information and consult with relevant experts before implementing any fixes or experiment designs. 

### Additional Information

For more informati
### Workers AI gpt-oss-120b (head; reasoning dump, no final)
{"id": "cmpl-51366d2b-911b-4eef-b17c-a146030cf810", "object": "text_completion", "created": 1797883400, "model": "@cf/openai/gpt-oss-120b", "choices": [{"index": 0, "text": " \n\nWe need to produce a detailed answer with code-level solutions, focusing on the environment described. Provide a ranked table of fixes with layer, expected effect, effort, test. Then for each fix, provide exact code/settings, A/B test protocol, pass/fail numbers. Also answer each question.\n\nWe need to be thorough but concise.\n\nWe have constraints: arm64 only, no KVM, TCG only. Boot times are long. ANR storms. Need to improve stability, real-time screen sight+control, drawing last. Provide exact QEMU flags, Android system properties, disable services, etc.\n\nWe need to identify wrong methodology.\n\nWe need to propose changes that are measurable.\n\nWe must avoid generic advice.\n\nWe must rank by impact/effort.\n\nOk.\n\nLet's start constructing the answer. We'll propose several fixes:\n\n1. QEMU CPU model tuning: use -cpu cortex-a57,+vfp2,+vfp3,+vfp4,+asimd,+sve,+pmull,+sha2,+sha3,+aes,+fp-armv8,+rcpc,+lpae,+fp-armv8,+fp+neon? Actually for TCG we can use -cpu max, but need to match host features. Use -machine virt,gic-version=3,highmem=off -smp 4,cores=4 -accel tcg,thread=multi -icount shift=0,align=0,rr=off -no-hpet -no-reboot -device virtio-serial-pci -device virtio-gpu-pci -display none -vnc :1 -device virtio-net-pci,netdev=net0 -netdev user,id=net0,hostfwd=tcp::5555-:5555,hostfwd=tcp::5554-:5554\n\nBut need to propose specific flags that improve performance: use -machine virt,gic-version=3,highmem=off (reduces memory overhead). Use -cpu host (but no host on arm64? Use -cpu max). Use -smp 4,sockets=1,cores=4,threads=1 -enable-kvm is not possible, but use -accel tcg,thread=multi -icount shift=0 (disable icount). Use -object memory-backend-ram,size=8G,share=on,prealloc=off,policy=writeback? Actually for TCG we can use -m 8192 -mem-path /dev/shm? Not relevant.\n\nAlso block device: use -drive file=system.img,if=none,format=raw,cache=writeback,aio=threads -device virtio-blk-pci,drive=system\n\nCache=writeback reduces overhead.\n\nAlso use -device virtio-gpu-pci,virgl=on for better performance? But they are using ramfb; switch to virtio-gpu-gl which uses OpenGL host, but on arm64 host maybe not available; but we can use -device virtio-gpu-pci -display sdl? On headless we need VNC; virtio-gpu-pci works with VNC.\n\nSo propose change: replace ramfb with virtio-gpu-pci (or -device virtio-gpu-gl) to offload composition on host.\n\nAlso disable audio: -device none,audiodev=none (or -nodefconfig -device intel-hda -device hda-output?) Actually audio not needed; remove HDA to reduce overhead.\n\nAlso disable USB mouse/keyboard? Use -device usb-tablet? Could keep.\n\nNow ANR root cause: Telephony service tries to start, fails due to missing VNDK libs causing loops; we can disable telephony packages (com.android.phone, com.android.providers.telephony) via pm disable or set pro