# Round 3 plan — cohere / command-a-reasoning-08-2025

Route: API-full-text (round 3, highest free models, Moos side). Date: 2026-12-22.
Links given to the model: https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race
Read scope actually pasted into the prompt: gsi-boot-review README + 01-conclusions..07-quarters FULL; RACE.md FULL text, all 305487 chars, no truncation.
Verification by Moos: ⚠ PARTIAL/UNVERIFIED read: only cites_review_files, cites_RACE of the distinctive-value checks present.

---

```markdown
# GSI Stability & Realtime Control Plan for QEMU TCG on ARM64 Runners

## 1. Context Restated (Proven/Unproven)
- **Scope**: QEMU TCG (no KVM) on GitHub Actions ARM64 runners (4vCPU, 14-16GB RAM). Target: LineageOS 23.2 GSI (Android 16).  
- **Goals**:  
  - **Stability**: No framework PID changes 15min post-boot; Settings activity focused 60s continuously.  
  - **Realtime Control**: Input event → visible pixel change in next frame (<4.4s latency).  
- **Security**: `insecure_adb=1` + `selinux=permissive` (lab-only, **unproven** shippable).  
- **Evidence Grades**: All claims cite repo files (e.g., `gsi-boot-review/01-conclusions.md` statsd LD path).

---

## 2. Architecture by Layer (Exact Settings)

### **Host Runner**  
- **QEMU Command** (proven in `gsi-boot-review/04-recipe.md`):  
  ```bash
  qemu-system-aarch64 -machine virt -cpu cortex-a76 -smp 4 -m 12288 -tb-size 1M \
    -drive file=gsi.img,cache=none -device virtio-gpu-pci -ramfb \
    -netdev user,id=net0 -device virtio-net-pci,netdev=net0 \
    -kernel uefi.bin -append "rootwait root=/dev/vda"
  ```
- **RAM/vCPU**: 12288MB (default) or 16384MB (test variable).  

### **Guest Init/Props**  
- **Critical Props** (proven in `gsi-boot-review/01-conclusions.md`):  
  ```bash
  setprop ro.vndk.version 34
  export LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64
  ```
- **ADB**: `adb_enabled=1`, `persist.sys.usb.config=adb`, `service.adb.tcp.port=5555`.  

### **Framework Stability**  
- **Gates**:  
  - `system_server` PID stable for 15min post-boot.  
  - ANR count flat for 15min (no new `ActivityNotResponding`).  

### **Display/Input**  
- **Capture**: `screencap -d /data/settings.png` (1280x800).  
- **Input**: `adb shell input tap 100 100`.  

### **Bridge/Transport**  
- **ADB Tunnel**: `hostfwd=tcp:127.0.0.1:5555-:5555` (QEMU cmdline).  
- **Log Forwarding**: `logcat -v time` → host via `adb logcat`.  

### **Logging**  
- **Loki Push**: Live `HARNESS-*` markers (e.g., `boot_completed`, `window_state`).  
- **Artifacts**: Raw logs, PNGs, and `milestones.txt` (starts/ends) per lane.  

### **Test Suite**  
- **Command**: `python3 tests/check.py --log serial.log --milestones milestones.txt --png frame.png`.  
- **Gates**:  
  - `boot_completed=1` with uptime <900s.  
  - `stream-gate: starts=1 ends=0`.  
  - `frame-pixel: top_edges>500` (non-blank page).  

---

## 3. Sequenced Execution Plan

### **Attempt Matrix (Isolated Variables)**  
| Lane | QEMU Mem | tb-size | virtio-blk cache | hw_timeout_multiplier | SELinux |  
|------|----------|--------|-------------------|-----------------------|---------|  
| A    | 12284    | 1M      | `none`            | `10`                  | `permissive` |  
| B    | 16384    | 2M      | `unsafe`          | (none)                | `enforcing` |  
| **Falsifier**: Remove `ro.vndk.version=34` in lane C.  

### **Order by Information Gain**  
1. **Stability First**: Lanes A-B isolate memory/tb-size/SELinux.  
2. **Realtime Second**: Input → pixel test only after stability gates pass.  
3. **Doom Criteria**: Kill lanes with uptime >900s or ANR count >5 in 5min.  

### **Stop/Continue Gates**  
- **Boot**: `boot_completed=1` in <900s (repo: `gsi-race/RACE.md` doom threshold).  
- **Stability**: Flat ANR count for 15min + `system_server` PID unchanged.  
- **Realtime**: Input event → pixel change in next `screencap` (<4.4s poll interval).  

---

## 4. Context/Log Preservation  
- **Single Source**: `milestones.txt` (e.g., `stream-gate starts=1 ends=0`).  
- **Raw Artifacts**: PNGs (sha256), logcat, and QEMU cmdline per lane.  
- **Moos/Ins Split**:  
  - **Per-Attempt Agents**: 25 parallel lanes (12 Moos, 13 Ins).  
  - **Reviewer**: Alternating merger (non-author) checks diffs against raw artifacts.  
  - **Coordinator**: Pins `RACE.md` refs hourly to prevent stale reads.  

---

## 5. Anti-Drift Rules  
1. **Re-Read Live Sources**: Every quarter, re-fetch `ro.vndk.version` and `LD_LIBRARY_PATH`.  
2. **No Metric Without Terminal State**: ANR count only after 15min post-boot.  
3. **Falsify Every Hypothesis**: Test VNDK v34 removal (falsifier: stability unchanged).  
4. **Kill Loops**: 3 consecutive quarters with no guest change → abandon config.  

---

## 6. Realtime Control Route  
**Transport**: ADB `input tap` → `screencap` → pixel diff.  
**Gate**: `frame-pixel top_edges>500` (non-blank page).  
**Only After**: Stability gates pass (no ANRs for 15min).  

---

## 7. Risks & Security  
1. **Insecure ADB**: `adb_enabled=1` with `secure=0` (lab-only).  
2. **SELinux Permissive**: Disables MAC policy enforcement.  
3. **Abandon TCG If**:  
   - ANRs persist despite config changes.  
   - Realtime latency >4.4s consistently.  
   - Physical hardware required (e.g., carrier cert).  

---

## 8. Measurable Pass/Fail Gates  
| **Gate**               | **Pass Condition**                          | **Repo Source**                  |  
|------------------------|---------------------------------------------|-------------------------------|  
| `boot_completed`       | `=1` in <900s                               | `gsi-boot-review/03-successes.md` |  
| `stream-gate`          | `starts=1 ends=0`                          | `gsi-race/RACE.md`              |  
| `frame-pixel`          | `top_edges>500` (non-blank)                 | `gsi-boot-review/05-unproven.md` |  
| **Stability**          | ANR count flat for 15min                   | `gsi-boot-review/07-quarters.md` |  
| **Realtime**           | Input → pixel change in next frame          | `gsi-race/RACE.md`              |  

**Ownership Checklists**:  
- Moos: Even-numbered lanes, suite runs, Loki pushes.  
- Ins: Odd-numbered lanes, artifact verification, merge reviews.  

**Instant Reaction**: Poll logs every 15s; act on `ANR` or `system_server` restart within 5s.  
```markdown
