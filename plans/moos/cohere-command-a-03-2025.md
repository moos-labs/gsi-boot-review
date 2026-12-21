# Plan — cohere / command-a-03-2025

Generated 2026-12-22 from shared brief (report repo moos-labs/gsi-boot-review + context repo moos-labs/gsi-race summary). English only.

# Comprehensive Plan for Stable and Fast LineageOS 23.2 GSI under QEMU TCG

## 1. Context Restated + Definitions + Evidence Grades

**Goal**: Achieve a stable and fast LineageOS 23.2 GSI under QEMU TCG with the following priorities:  
1. **Stability**: Responsive UI, no ANR dialogs. Proven by:  
   - No framework PID change for 15 minutes after `boot_completed`.  
   - `Settings` app focused for 60 continuous seconds.  
   - Screencap pixels show `Settings` surface.  

2. **Realtime**: Visible pixel change in the next captured frame after one input event.  

3. **Drawing**: Only after stability and realtime gates pass.  

**Deliverable**: Free, rerunnable ROM/app-test automation pipeline.  

**Evidence Grades**:  
- **Proven**: Repeated `boot_completed`, display renders, root shell commands execute.  
- **Witnessed**: Live ping execution, internet pages loaded, About picture seen live.  
- **Rejected**: Framework PID churn, ANR dialogs focused, first-boot ANR storm.  

---

## 2. Architecture by Layer  

### **Host Runner (GitHub Actions arm64)**  
- **Settings**: 4 cores/16GB, no `/dev/kvm`, QEMU TCG only.  
- **Code**:  
  ```yaml
  runs-on: [self-hosted, Linux, ARM64, X64]
  env:
    QEMU_AUDIO_DRV: none
    QEMU_OPTS: "-smp 4 -m 8192 -machine virt -cpu cortex-a57"
  ```  

### **QEMU**  
- **Settings**:  
  ```bash
  qemu-system-aarch64 \
    -nographic \
    -ramfb \
    -device virtio-blk-device,drive=hd0 \
    -device virtio-net-device,netdev=net0 \
    -usb -device usb-tablet -device usb-kbd \
    -netdev user,id=net0,hostfwd=tcp::5555-:5555,hostfwd=tcp::5554-:5554 \
    -vnc 127.0.0.1:1 \
    -append "rootwait ro insecure_adb=1 selinux=0"
  ```  
- **Justification**: `ramfb` for faster display, `virtio-blk` with `cache=none` (proven faster), `usb-tablet` for input.  

### **Guest Init/Properties**  
- **Proven Settings**:  
  ```bash
  setprop ro.vndk.version 34
  export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64
  ```  
- **Falsifier**: Remove/restore one setting per lane to isolate causality.  

### **Framework**  
- **Stability Fixes**:  
  - Disable `com.android.phone` via `pm disable`.  
  - Kill `bootanim` and disable animations (`animator_duration_scale=0`).  
  - Set `device_provisioned=1` and `user_setup_complete=1`.  

### **Display/Input**  
- **Settings**: `800x500 density120` (Moos lanes), `1280x800` (Ins lanes).  
- **Code**:  
  ```bash
  screencap -p /sdcard/screenshot.png
  ```  
- **Falsifier**: Test `virtio-gpu` vs `ramfb` for stability.  

### **Bridge/Transport**  
- **Transport**: `websockify/noVNC` (6080->5901), broken tunnel replaced by polling GitHub issue #1 comments every 5s.  
- **Latency**: Avg 4.4s (poll interval).  

### **Logging**  
- **Loki Log Streamer**: 10s cycle, 2000-char line truncation.  
- **Code**:  
  ```bash
  logcat -v time | curl -XPOST http://loki:3100/loki/api/v1/push
  ```  

### **Test Suite**  
- **Checks**: `check.py` (13 checks), run against raw artifacts.  
- **Code**:  
  ```python
  # check.py snippet
  def check_framework_pid_stable(log):
      pids = extract_pids(log)
      return len(set(pids)) == 1
  ```  

---

## 3. Sequenced Execution Plan  

**Attempt Matrix**:  
| Lane | Variable Isolated          | Settings/Code Change                          |  
|------|----------------------------|-----------------------------------------------|  
| 1    | `virtio-blk` cache         | `cache=none` vs `cache=unsafe`                |  
| 2    | `ramfb` vs `virtio-gpu`    | Replace `ramfb` with `virtio-gpu`             |  
| 3    | `vndk.version` counterfactual | Remove `ro.vndk.version=34`                   |  
| 4    | `com.android.phone` disable | `pm disable com.android.phone` vs enabled     |  
| 5    | Input event -> pixel change | Inject input event, capture frame             |  

**Order**:  
1. **Lane 1**: Highest impact on I/O performance.  
2. **Lane 2**: Display stability.  
3. **Lane 3**: VNDK causality.  
4. **Lane 4**: ANR storm mitigation.  
5. **Lane 5**: Realtime criterion.  

**Stop/Continue Gates**:  
- **Stop**: Framework PID changes or ANR dialog detected.  
- **Continue**: Pass stability gate for 15 minutes.  

**Lane Lifetime**:  
- Settled lanes (stable for 60 minutes) are archived and replaced by new lanes.  

---

## 4. Context/Test/Log Preservation  

**System**:  
- **Raw Artifacts**: Archived in `evidence/` with SHA hashes.  
- **Pinned Refs**: Suite runs against pinned refs (`moos-labs/gsi-boot-review@<sha>`).  
- **Agent Split**:  
  - **Moos**: Coordinator + per-attempt agents.  
  - **Ins**: Reviewer + per-attempt agents.  
- **Ownership Checklists**:  
  - Every report linked to a GitHub issue.  
  - Instant reading via Loki logs and GitHub polling.  

---

## 5. Anti-Drift Rules  
1. **Terminal State**: No metric without a terminal state (e.g., ANR or stability).  
2. **Re-Read Labels**: Labels re-read from live source at every quarter.  
3. **Guest Change**: Every quarter must land a guest-side change.  
4. **Falsifier**: Every hypothesis has a falsifier (e.g., remove `vndk.version`).  
5. **Kill Criteria**: Loops with no progress killed after 3 attempts.  

---

## 6. Realtime Control Route  

**Transport**:  
1. **Ranked Options**:  
   - `websockify/noVNC` (proven but latency-bound).  
   - `adb shell input` over forwarded port 5555 (unproven but low latency).  
2. **Auth**: Insecure ADB enabled (`insecure_adb=1`), SELinux permissive.  

**Code**:  
```bash
# Host: Inject input event
adb shell input tap 100 100

# Guest: Capture frame
screencap -p /sdcard/frame.png
```  

---

## 7. Risks and Security Caveats  

**Risks**:  
- **Insecure ADB**: Open to unauthorized access.  
- **SELinux Permissive**: Security enforcement disabled.  

**Abandon TCG Criteria**:  
- Unresolvable ANR storms after 10 lane attempts.  
- Realtime criterion unmet after 5 input-pixel tests.  

---

**Proven / Unproven Summary**:  
- **Proven**: QEMU settings, `boot_completed`, display render.  
- **Unproven**: VNDK causality, realtime criterion, `virtio-gpu` stability.  
**Falsifier**: Remove one setting per lane to isolate causality.  

**Next Steps**: Execute Lane 1 (`virtio-blk` cache) and archive raw artifacts.
