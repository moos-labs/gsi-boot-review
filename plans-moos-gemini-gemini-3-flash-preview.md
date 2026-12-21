# Plan — gemini / gemini-3-flash-preview

Generated 2026-12-22 from shared brief (report repo moos-labs/gsi-boot-review + context repo moos-labs/gsi-race summary). English only.

# Plan: LineageOS 23.2 GSI Stability & Realtime Control (QEMU TCG)

## 1. Context & Evidence Grades
*   **Goal:** Stable LineageOS 23.2 (Android 16) on arm64 TCG. Stability = 15m framework uptime. Realtime = 1-frame latency input-to-pixel.
*   **Host:** GitHub Actions arm64 (4 cores, 16GB RAM). **Proven.**
*   **QEMU:** TCG mode, `virtio-blk`, `ramfb`, `hvc1` console. **Proven.**
*   **Guest:** LineageOS 23.2 GSI (arm64, A-only). **Proven.**
*   **Stability:** **REJECTED.** Framework PID churn (crashes) and ANR storm (com.android.phone).
*   **Realtime:** **UNPROVEN.** Pixel change detection logic was broken; transport latency ~4.4s.
*   **VNDK Fix:** `ro.vndk.version=34` + `LD_LIBRARY_PATH` for statsd. **UNPROVEN** (Causal link to boot success vs. coincidence).

## 2. Architecture by Layer

### Layer 1: Host & QEMU (The Engine)
*   **CPU:** `-cpu cortex-a76` (Modern instructions, better TCG mapping than a57). **UNPROVEN-with-falsifier: Compare vs cortex-a57.**
*   **Machine:** `-machine virt,gic-version=3 -accel tcg,thread=multi,tb-size=512`.
*   **Memory:** `-m 8192`.
*   **Storage:** `-drive file=system.img,if=virtio,format=raw,cache=unsafe,discard=unmap`.
*   **Display:** `-device ramfb -device virtio-tablet-pci -device virtio-keyboard-pci`.
*   **Network:** `-netdev user,id=n1,hostfwd=tcp::5555-:5555 -device virtio-net-pci,netdev=n1`.
*   **Console:** `-chardev stdio,id=con0 -device virtio-serial-pci -device virtconsole,chardev=con0`.

### Layer 2: Guest Init & Properties (The Fix)
*   **Linker/VNDK:**
    ```bash
    # Set via /vendor/build.prop or setprop in init
    ro.vndk.version=35 # Match Android 15/16 transition
    export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64:/system/lib64:/vendor/lib64
    ```
*   **ANR Suppression (Critical):**
    ```bash
    # Disable heavy background services causing TCG thrashing
    pm disable com.android.phone
    pm disable com.android.bluetooth
    settings put global window_animation_scale 0
    settings put global transition_animation_scale 0
    settings put global animator_duration_scale 0
    ```
*   **Performance Props:**
    ```bash
    debug.stagefright.ccodec 0         # Disable hardware codecs
    dalvik.vm.dex2oat-filter=verify    # Stop background compilation
    dalvik.vm.image-dex2oat-filter=verify
    ro.config.low_ram=true             # Force low-ram optimizations
    ```

### Layer 3: Bridge & Transport (The Nerve)
*   **Command Route:** Poll GitHub Issue #1 every 1s (reduced from 5s).
*   **Execution:** `cat /dev/hvc1` for root shell.
*   **Screencap:** `screencap -p /dev/shm/frame.png` (Memory-backed for speed).

## 3. Sequenced Execution Plan (Isolation Matrix)

| Lane | Variable | Hypothesis | Gate (Pass/Fail) |
| :--- | :--- | :--- | :--- |
| **L1** | `cpu=cortex-a76` | Higher TCG efficiency reduces ANR storm. | Load < 10 at 10m. |
| **L2** | `pm disable phone` | Removing telephony stack stops PID churn. | Framework PID stable 15m. |
| **
