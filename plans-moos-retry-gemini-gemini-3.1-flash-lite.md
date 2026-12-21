# Retry plan — Gemini / gemini-3.1-flash-lite (2026-12-22)

- Retry ordered by Muhammad 2026-12-22 01:50 EET (retry partial/weak models). Input: FULL root-only text of https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race (489,631 chars, both `-core.txt` bundles), pasted in full; prompt demanded a long comprehensive English plan quoting the frame sha, gear sha, pid churn, run ids and ANR evidence.
- Result: 4,815 chars in 7.8s (prompt 161,455 tokens, output 1,619 tokens, finish STOP) despite the explicit length demand.
- Distinctive quotes: ALL present and exact — frame sha256 `9b08219e…771`, gear sha256 `727f0f04…d437d`, pid churn `5874→none→8857→none→11929` (uptime 896–1392), run ids 50829786045 / 50707537548, ANR focus evidence.

## Old vs new verdict
- Old: `plans-moos-round2-gemini-3.1-flash-lite.md` (5,887 B, round 2, full RACE.md) — longer than this retry and carries detailed code sections (QEMU launch, stability gate, capture/hash scripts) this retry does not match.
- Kept from new: the compact exact evidence audit and the ranked hypothesis/falsifier table as a quick-reference supplement.
- Discarded / not trusted from new: "patch ActivityManagerService", `ro.config.low_ram=true`, `pm compile -m verify -a`, paid-tunnel question — unverified suggestions, not in the proven material; do not act on them without a decisive experiment.
- Verdict: retry did NOT improve on the old plan; the model remains weak/short for this task. Keep the old round-2 file as this model's primary plan; this file is kept only for the verified quote audit. Family is superseded by `plans-moos-round3-gemini-3.8-flash.md` (39,126 B).

---

This plan outlines the systematic path to booting the LineageOS 23.2 GSI under QEMU TCG on arm64 GitHub runners, achieving stability, and establishing a live-control automation pipeline.

---

### 1. Evidence Audit: Provenance and State
The following values are the baseline for all future experiments. Any deviation must be logged.

*   **Wallpaper Frame:** 350,725B, sha256 `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771` (Run 50829786045).
*   **Gear-Icon PNG:** 16,641B, sha256 `727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d`.
*   **Framework PID Churn:** Sequence `5874→none→8857→none→11929` (Run 50829786045, uptime 896–1392).
*   **GitHub Run IDs:** 50829786045, 50707537548.
*   **ANR Focus Evidence:** `dumpsys input` shows `Application Not Responding` dialogs focused on multiple lanes (e.g., Run 50722610823).

**Status:** The boot is proven; stability is rejected; realtime control is unproven.

---

### 2. Root-Cause Hypotheses & Falsifiers

| Hypothesis | Rank | Falsifier / Decisive Experiment |
| :--- | :--- | :--- |
| **SystemServer OOM/Watchdog** | 1 | Monitor `logcat` for `WATCHDOG` kills; if present, increase `hw_timeout_multiplier`. |
| **VNDK/Linker Mismatch** | 2 | Ablation: Remove `ro.vndk.version=34` and `LD_LIBRARY_PATH` exports; if boot fails, hypothesis is confirmed. |
| **Window Loop Aimed at Placeholder** | 3 | Check `dumpsys window` for `FallbackHome` vs `Settings` activity; if `FallbackHome` is focused, patch `ActivityManagerService`. |
| **TCG CPU Contention** | 4 | Run lane with `-cpu cortex-a76` vs `-cpu max`; if boot time improves >10%, TCG emulation cost is the bottleneck. |

---

### 3. Baseline QEMU TCG Configuration
Pin the following recipe to ensure reproducibility. **Never modify the GSI image bytes.**

*   **QEMU Flags:** `-cpu cortex-a76 -accel tcg,thread=multi,tb-size=1024 -smp 4 -m 8192 -device virtio-blk-pci,drive=hd0,cache=unsafe,aio=io_uring -device virtio-gpu-pci -display none -vnc :1`.
*   **Provenance:** `insecure_adb=1` + `SELinux permissive` (Lab-only).
*   **Preservation:** Every lane must archive `serial.log`, `logcat`, and `dmesg`. Use `loki_live.py` for realtime log streaming.

---

### 4. Stability Work: Eliminating ANRs
Stability is defined as: **No framework PID change 15 minutes post-boot; Settings surface focused for 60 continuous seconds.**

*   **Trial Protocol:**
    1.  Boot to `boot_completed`.
    2.  Disable background dexopt: `setprop pm.dexopt.bg-dexopt-limit 0`.
    3.  Monitor `am_anr` events via `logcat -b events`.
    4.  If ANRs persist, increase `input_dispatch_timeout_millis` to 20,000ms.
*   **Success Metric:** Zero `am_anr` events in a 15-minute window.

---

### 5. Live Control & Realtime Sight
*   **Direct ADB:** Use `adb connect 127.0.0.1:5555` after `adbd` is confirmed running.
*   **Screen Sight:** Use `screencap -d 0` to `/data/local/tmp/frame.png`.
*   **Latency Budget:** Input injection (50ms) + Processing (200ms) + Capture (500ms) + Bridge (4s) = ~4.75s total.
*   **Drawing Test:** Inject `input tap` at coordinates (400, 250) and verify pixel change in the subsequent frame capture.

---

### 6. Multi-Agent Execution Design
*   **Lanes:** Each agent manages 5 parallel lanes.
*   **Review Rules:** PRs require a 5-minute review window. If no response, the author merges.
*   **Evidence Standards:** Every claim must link to a specific run ID and artifact hash.
*   **Deadlines:** 15-second response time for Slack/thread communication.

---

### 7. Sequenced Roadmap

1.  **Phase 1 (Logs):** Rebase `scripts/lib.sh` to main. Establish stable log streaming.
2.  **Phase 2 (Stability):** Isolate `system_server` restarts. Apply `ro.config.low_ram=true`.
3.  **Phase 3 (Sight/Control):** Implement chunked PNG transfer (4000-char bridge limit).
4.  **Phase 4 (Demos):** Stickman drawing test via `input tap` sequences.

**What NOT to do:** Do not modify the GSI image. Do not use x86. Do not ignore "SKIP" results in the test suite.

---

### 8. Speed: TCG-Bound Boot Budget
*   **Budget:** 650s–765s (current).
*   **Accelerations:**
    *   `cache=unsafe` for virtio-blk.
    *   Disable NFC, Bluetooth, and RIL services via `pm disable-user`.
    *   Use `pm compile -m verify -a` to skip heavy dexopt during boot.

---

### 9. Open Questions for Human Judge
1.  **Selinux Enforcement:** Should we attempt to move to `enforcing` mode, or is the current `permissive` lab-only status acceptable for the duration of the automation pipeline development?
2.  **Tunneling:** Given the failure of `localtunnel`, should we authorize a specific paid tunnel service, or continue with the `pinggy` fallback?
3.  **Attribution:** Does the current "author-merge" rule provide sufficient oversight, or should we mandate a 1-hour cooling-off period for all PRs?