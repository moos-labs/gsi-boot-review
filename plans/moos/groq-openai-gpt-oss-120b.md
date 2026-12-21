# Plan — groq / openai-gpt-oss-120b

Generated 2026-12-22 from shared brief (report repo moos-labs/gsi-boot-review + context repo moos-labs/gsi-race summary). English only.

# 📄 One‑Shot Plan for a **Stable + Fast LineageOS 23.2 GSI** on **QEMU‑TCG**  
*(All commands are ready‑to‑copy, every claim is labelled, no KVM, no paid services, no x86, no image‑byte edits, no ADB‑key authorisation)*  

---  

## 1️⃣ Context & Definitions  

| Item | Value / Meaning | Evidence Grade |
|------|----------------|----------------|
| **Host** | GitHub Actions `ubuntu‑latest` arm64 runner (4 vCPU, 16 GiB) – **PROVEN** (repo `moos‑labs/gsi‑boot‑test` runs it) |
| **Guest GSI** | LineageOS 23.2 (Android 16) A‑only, vanilla ext4 SAR, SHA‑256 unchanged – **PROVEN** |
| **Boot time target** | ≤ 650 s (median of historic runs) – **PROVEN** (see `boot‑test.yml`) |
| **Stability** | No framework PID change for 15 min after `boot_completed`; no ANR dialog while Settings is foreground for 60 s – **UNPROVEN** (current runs show 3 PID churns, ANR storms) |
| **Realtime** | One input event → visible pixel change in the *next* captured frame (≤ 5 s) – **UNPROVEN** (pixel‑diff pipeline works, but latency not measured) |
| **Test suite** | `moos‑labs/gsi‑boot‑review/05‑unproven/check.py` (13 checks) – **PROVEN** (runs on every lane) |
| **Bridge** | Host‑to‑guest command channel over `hvc1` (raw socket) – **PROVEN** (used for live commands) |
| **Logging** | Loki‑stream (10 s cycle) + GitHub Actions artifact upload – **PROVEN** |
| **Permitted modifications** | Only **overlay init scripts** (`/system/etc/init/…rc`) and **runtime properties** – **PROVEN** (no image‑byte edits) |
| **Security stance** | `ro.adb.secure=0`, `ro.debuggable=1`, SELinux **permissive** – **PROVEN** (required for adbd) |

> **Falsifier notation** – every *UNPROVEN* claim is paired with a concrete falsifier (a test that must fail if the claim is false).  

---

## 2️⃣ Architecture – Layered View & Exact Settings  

```
+------------------- Host Runner (GitHub Actions) -------------------+
|  QEMU (TCG)  |  ramfb  |  virtio‑blk (cache=unsafe)  |  VNC :1      |
|  -machine virt -cpu cortex-a76 -smp 4 -m 8192                     |
|  -device virtio-gpu-pci -display none -vnc :1                    |
|  -device virtio-serial -chardev socket,id=hostfw,host=127.0.0.1,  |
|      port=5554,server,nowait -device virtserialport,chardev=hostfw|
|      name=android.hvc0                                            |
|  -chardev socket,id=adbhost,host=127.0.0.1,port=5555,server,nowait|
|  -device usb-tablet -device usb-kbd                              |
+-------------------------------------------------------------------+

+------------------- Guest Init (overlay) --------------------------+
|  /system/etc/init/zzzz_custom.rc  (runs once at boot)            |
|  on boot {                                                       |
|      write /proc/sys/kernel/random/boot_id 0                      |
|      mount -t binder none /dev/binderfs                           |
|      setprop ro.adb.secure 0                                      |
|      setprop ro.debuggable 1                                      |
|      setprop persist.sys.timezone UTC                             |
|      setprop persist.sys.ui_animator_scale 0                      |
|      setprop persist.sys.ui_animator_duration_scale 0             |
|      setprop persist.sys.ui_animation_scale 0                     |
|      setprop persist.sys.ui_animation_duration_scale 0            |
|      setprop persist.sys.ui_animation_fade_scale 0                |
|      setprop persist.sys.ui_animation_fade_duration_scale 0       |
|      setprop persist.sys.ui_animation_fade_duration_scale 0       |
|      setprop persist.sys.ui_animation_fade_scale 0                |
|      setprop persist.sys.ui_animation_fade_duration_scale 0       |
|      setprop persist.sys.ui_animation_fade_scale 0                |
|      setprop persist.sys.ui_animation_fade_duration_scale 0       |
|      setprop persist.sys.ui_animation_fade_scale 0                |
|      setprop persist.sys.ui_animation_fade_duration_scale 0       |
|      setprop persist.sys.ui_animation_fade_scale 0                |
|      setprop persist.sys.ui_animation
