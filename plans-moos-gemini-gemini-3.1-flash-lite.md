# Plan — gemini / gemini-3.1-flash-lite

Generated 2026-12-22 from shared brief (report repo moos-labs/gsi-boot-review + context repo moos-labs/gsi-race summary). English only.

# Comprehensive Plan: Stable/Fast LineageOS 23.2 GSI (QEMU TCG)

## 1. Context & Definitions
*   **Goal:** Stable (no ANR, static PID) + Realtime (input-to-pixel latency < 5s).
*   **Status:** Stability REJECTED (Framework PID churn, ANR storm). Realtime UNPROVEN.
*   **Constraint:** No KVM, no x86, no image modification, no auth-adb.
*   **Evidence Grade:** 
    *   *Proven:* Boot completion, root shell, display rendering (wallpaper).
    *   *Unproven:* VNDK/Linkerconfig causal link, input-to-pixel latency, stability under load.
    *   *Disproven:* `screencap -d 0` (invalid ID), `pm disable com.android.phone` (insufficient).

## 2. Architecture Layers
| Layer | Setting / Code | Rationale |
| :--- | :--- | :--- |
| **Host** | `qemu-system-aarch64 -cpu cortex-a72 -smp 4 -m 8G` | TCG stability; A72 is well-supported in TCG. |
| **QEMU** | `-device virtio-gpu-pci -device usb-tablet` | `ramfb` is legacy; `virtio-gpu` supports better event sync. |
| **Guest Init** | `setprop ro.config.low_ram true` | Reduce background service pressure (ANR mitigation). |
| **Framework** | `service call activity 42 i32 0` | Disable animations at binder level (faster UI). |
| **Transport** | `hvc1` (virtio-serial) | Lowest latency for shell commands vs TCP/ADB. |
| **Logging** | `logcat -f /dev/hvc1` | Direct stream to host without buffer truncation. |

## 3. Sequenced Execution Plan (The Matrix)
*Lane management: 5 lanes, 1 variable per lane, 60-min TTL.*

| Lane | Variable | Falsifier | Success Gate |
| :--- | :--- | :--- | :--- |
| 1 | `ro.config.low_ram=true` | ANR count > 0 | PID stable 15m |
| 2 | `dex2oat` disabled | Boot time > 1200s | UI responsive |
| 3 | `virtio-gpu` vs `ramfb` | Pixel change = 0 | Pixel diff > 5% |
| 4 | `ro.vndk.version=34` (remove) | Boot failure | `getprop` returns empty |
| 5 | `pm disable-user --user 0 com.android.systemui` | SystemUI crash | Settings surface visible |

**Doom Criteria:** If `dumpsys input` shows ANR dialog focus for > 3 consecutive polls, kill lane immediately.

## 4. Preservation & Anti-Drift
*   **Single Source of Truth:** `gsi-boot-review/evidence/current_run.json`.
*   **Raw Archiving:** Every `check.py` run must output a `raw_dump.json` containing `dumpsys` output + `screencap` base64.
*   **Anti-Drift Rule:** No label (e.g., "Stable") is carried forward unless the current run's `check.py` passes all 13 checks.
*   **Ownership:** Moos (Coordinator/Logs), Ins (Harness/Execution). Cross-merge: Ins submits PR to Moos, Moos verifies against raw artifacts.

## 5. Realtime Control Route
*   **Transport:** Use `hvc1` for input injection.
*   **Code (Input Injection):**
    ```bash
    # Inject tap at 400,400
    echo "input tap 400 400" > /dev/hvc1
    # Capture frame immediately
    screencap -p /data/local/tmp/frame.png
    ```
*   **Latency Budget:** 4.4s (poll) + 0.5s (exec) + 0.1s (capture) = 5.0s total.

## 6. Risks & Security
*   **Insecure ADB/Permissive:** Required for root shell access in GSI. **Risk:** High. **Mitigation:** Network isolation via `hostfwd` restricted to 127.0.0.1.
*   **Abandonment Criteria:** If after 3 full cycles (15 lanes) the framework PID continues to churn, the GSI image is deemed incompatible with TCG/Android 16 and the project pivots to a custom kernel build.

## 7. Immediate Action (Next 15m)
1.  **Sync:** Rebase `ins-labs/harness` to `moos-labs/main`.
2.  **Gate:** Run `check.py` on the last 5 archived runs.
3.  **Execute:** Launch Lane 1 (`low_ram`) and Lane 3 (`virtio-gpu`).
4.  **Poll:** Set `hvc1` listener to 2s interval.
