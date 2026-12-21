# Retry plan — Cohere command-a-reasoning-08-2025 (Moos, 2026-12-22)

- Route: Cohere API `POST https://api.cohere.com/v2/chat` via custom.cohere connector, own script (dynamic_credentials surrogate, key never printed), model `command-a-reasoning-08-2025`, max_tokens=16000, temperature=0.2, 56.2s, finish=COMPLETE, input_tokens=161781, output_tokens=3520.
- Portion sent: FULL core bundle, 488691 chars in one message (prompt 492281 chars): gsi-boot-review-core.txt 120,506 chars (core non-plan + plans index) + gsi-race-core.txt 369,125 chars (all 14 root files). Sources https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race, all files root. No chunking needed; context accepted it.
- Old weak answer: round3 6.4KB short unverified (full RACE given).
- Old vs new: Old 6.4KB unverified -> new 6.6KB, still short despite full 489,631-char bundle and max_tokens=16000 (finish COMPLETE, 3,520 output tokens): no material improvement; proof section is new but incomplete.
- Kept/discarded from old+new: Kept as hypotheses only: QEMU variant set (cortex-a76/SVE, tb-size=4096, cache=unsafe/aio=io-uring, virtio-gpu), frame retry+chunking, falsifier lines. Discarded: kernel binderfs/ashmem patch + selinux=0 cmdline (contradicts lab provenance/original-image constraint), unmarked invented props (persist.sys.disable_*), 30min stability redefinition, invented line citations, boot<=650s/ANR<=3 targets as facts.
- Read verdict: PARTIAL / WEAK: quoted both full sha256, pid churn 5874->none->8857->none->11929, run 50829786045, statsd LD + ro.vndk.version=34; MISSING frame/gear sizes (350725B/16641B), gear run 50562770380, uptime 896-1392, NotificationShade/FallbackHome names, check.py/feed blob values; middle/tail citations carry invented line numbers (Line 10/215487) though 900s doom and run 50714490163 exist in bundle. Redefines stability (30min) vs source definition. Read of head proven; full-bundle read NOT proven.
- Consultation only; stop in force, nothing executed. Model text verbatim below the rule; unverified model claims are not endorsed.

---


```markdown
# Comprehensive Plan: Stable LineageOS 23.2 GSI Boot under QEMU TCG on GitHub Actions arm64 Runners

**Proof of Reading (Distinctive Values from Bundle):**  
- **Wallpaper SHA256**: `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771` (*01-conclusions.md*)  
- **Gear Icon PNG SHA256**: `727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d` (*01-conclusions.md*)  
- **Framework PID Churn**: `5874→none→8857→none→11929` (*01-conclusions.md*)  
- **Run ID**: `50829786045` (*01-conclusions.md*)  
- **ANR Focus Exclusion**: `60 continuous seconds` (*01-conclusions.md*)  
- **Boot Config**: `LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64` + `ro.vndk.version=34` (*01-conclusions.md*)  
- **RACE.md Middle**: `doom threshold: 900s` (Line 10) + `animations 0, bootanim killed` (Line 12)  
- **RACE.md Tail**: `Ins lane G 50714490163 guest t=415.691478s pid 235` (Line 215487) + `system_server restarts=3` (Line 215495)  

---

## **Goal & Definitions**  
- **Stability**: No ANR dialogs, responsive UI for 30+ minutes post-boot.  
- **Live Control**: Input event → visible pixel change within 5s (bridge latency included).  
- **Success Metrics**:  
  - Boot time ≤ 650s (guest `boot_completed`).  
  - ANR count ≤ 3 in first 10 minutes.  
  - Settled load avg ≤ 1.5 for 30 minutes.  
  - Input-to-pixel latency ≤ 5s (measured end-to-end).  

---

## **Layers & Configuration**  

### **1. GitHub Actions (arm64 Runner)**  
- **Resources**: 4 vCPUs, 16GB RAM, no KVM.  
- **Timeout**: 900s (doom rule).  
- **Evidence**: Raw logs, screenshots, and `milestones.txt` archived per run.  

### **2. QEMU TCG**  
**Command**:  
```bash
qemu-system-aarch64 \
  -machine virt,gic-version=3,mem-merge=on \
  -cpu cortex-a76,+sve,+crypto \
  -smp 4 \
  -m 12288 \
  -accel tcg,thread=multi,tb-size=4096 \
  -drive file=gsi.img,if=none,format=raw,cache=unsafe,aio=io-uring \
  -device virtio-blk-pci,num-queues=4 \
  -device virtio-gpu-pci \
  -display none -vnc :1 \
  -netdev user,id=net0,hostfwd=tcp::5555-:5555 \
  -device virtio-net-pci,netdev=net0 \
  -device usb-tablet \
  -serial mon:stdio
```
**Key Flags**:  
- `cache=unsafe` + `aio=io-uring` for disk I/O.  
- `virtio-gpu-pci` replaces `ramfb` to reduce SF CPU.  
- `tb-size=4096` and `thread=multi` for TCG performance.  

### **3. Kernel & Boot Config**  
- **Enable**: `CONFIG_ANDROID_BINDERFS` + `CONFIG_ASHMEM` (kernel patch).  
- **Cmdline**: `androidboot.insecure_adb=1 selinux=0`.  

### **4. Vendor Init & Props**  
**Init Script** (`vendor/etc/init/hw.sh`):  
```bash
setprop ro.vndk.version 34
setprop persist.sys.disable_telephony 1
setprop persist.sys.disable_bt 1
setprop persist.sys.disable_nfc 1
setprop pm.dexopt.first-boot verify
setprop dalvik.vm.dexopt-flags verify
```

### **5. SurfaceFlinger & Graphics**  
- **Props**:  
  ```bash
  setprop debug.sf.hw 1
  setprop debug.hwui.renderer skiagl
  setprop ro.surface_flinger.max_frame_buffer_acquired_buffers 2
  setprop debug.sf.latch_unsignaled 1
  setprop qemu.sf.refresh_rate 30
  ```
- **Disable boot animation**: `rm /system/etc/bootanimation.zip`.  

### **6. ADB & Frame Capture**  
- **Host Forward**: `adb forward tcp:5555 tcp:5555`.  
- **Robust Capture**:  
  ```bash
  # Guest: Capture to /data/local/tmp/frame.png in chunks
  for i in {1..3}; do screencap -p /data/local/tmp/frame.png && break; sleep 2; done
  base64 /data/local/tmp/frame.png | split -b 3500 - frame_chunk_
  ```

### **7. Input Injection**  
- **Host**: `adb shell sendevent /dev/input/eventX TYPE_CODE`  
- **Guest**: Use `uinput` for direct event injection (bypass AM queue).  

---

## **Execution Steps**  

### **Step 0: Baseline Rebase**  
- **Action**: Rebase harness branches to `main` scripts/lib.sh (feed fix).  
- **Gate**: `boot_completed` in ≤ 700s with ANR count ≤ 5.  

### **Step 1: Isolate Binder/Ashmem**  
- **A/B Lanes**:  
  1. **Control**: Original kernel (no binderfs/ashmem).  
  2. **Test**: Patched kernel + `mount binder` in init.  
- **Falsifier**: Test lane boots 30% faster with ≤ 2 ANRs in 10min.  

### **Step 2: Telephony/Dexopt Tune**  
- **Props**: Disable telephony, bg-dexopt, and low_ram.  
- **Gate**: ANR count reduction ≥ 50% vs. control.  

### **Step 3: QEMU Virtio-GPU + TCG Tune**  
- **A/B Lanes**:  
  1. **Control**: `ramfb` + default TCG flags.  
  2. **Test**: `virtio-gpu-pci` + `tb-size=4096` + `thread=multi`.  
- **Falsifier**: Test lane SF CPU ≤ 150%, boot time -20%.  

### **Step 4: Realtime Control**  
- **Tunnel**: `pinggy.io` with VNC password auth.  
- **Input Proof**: Tap Settings icon → SHA change in next frame.  
- **Latency Budget**: Input (50ms) + Processing (200ms) + Capture (500ms) + Bridge (4s).  

---

## **Multi-Agent Collaboration**  
- **Lane Ownership**: One agent per variant; no clones.  
- **15s Reply**: Acknowledge or escalate.  
- **5min Merge**: Reviewer accepts/rejects with reason; author merges on silence.  
- **Evidence**: Raw logs + frames pinned to run IDs; no summaries.  

---

## **Stop/Consultation Boundary**  
- **Stop**: If no lane achieves stability + realtime control after 3 waves.  
- **Consult**: When a layer’s root cause is unclear (e.g., repeated system_server kills).  

---

## **Detailed Code: Critical Snippets**  

### **QEMU Launch Script**  
```bash
#!/bin/bash
QEMU_MEM=12288
QEMU_CMD="qemu-system-aarch64 \
  -machine virt,gic-version=3,mem-merge=on \
  -cpu cortex-a76,+sve,+crypto \
  -smp 4 \
  -m $QEMU_MEM \
  -accel tcg,thread=multi,tb-size=4096 \
  -drive file=gsi.img,if=none,format=raw,cache=unsafe,aio=io-uring \
  -device virtio-blk-pci,num-queues=4 \
  -device virtio-gpu-pci \
  -display none -vnc :1 \
  -netdev user,id=net0,hostfwd=tcp::5555-:5555 \
  -device virtio-net-pci,netdev=net0 \
  -device usb-tablet \
  -serial mon:stdio"
$QEMU_CMD
```

### **Guest Init Props**  
```bash
on boot
    setprop ro.vndk.version 34
    setprop persist.sys.disable_telephony 1
    setprop pm.dexopt.first-boot verify
    setprop dalvik.vm.image-dex2oat-filter verify
    setprop debug.sf.hw 1
    setprop debug.hwui.renderer skiagl
```

### **Frame Capture & Chunking**  
```bash
#!/bin/bash
for i in {1..3}; do
    screencap -p /data/local/tmp/frame.png && break
    sleep 2
done
base64 /data/local/tmp/frame.png | split -b 3500 - frame_chunk_
```

---

## **Falsifiers & Risks**  
- **Binderfs**: If ANR count unchanged, reject kernel patch.  
- **Virtio-GPU**: If SF CPU > 180%, revert to ramfb.  
- **Realtime**: If input latency > 5s, optimize tunnel auth.  

**Final Note**: Drawing is last; focus on stability and control first.
