# Round 2 plan — Gemini / gemini-3.1-flash-lite

- Route: API-full-text (round 2 redo; round 1 error was brief-only). Direct links given to the model: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race (gsi-race made public 2026-12-22 with Muhammad's approval). The model cannot browse via API, so actual repo text was pasted verbatim into the prompt.
- Date: 2026-12-22 (EET). English only, as ordered.
- Text portion received: gsi-boot-review README+01..07 full verbatim (13170 chars incl. file markers); RACE.md FULL text, all 305487 chars, no truncation.
- Prompt asked for ONE comprehensive English markdown file: plan + context + instructions + ordered steps + tools + layers + settings + detailed code to a stable, fast version; Moos+Ins capabilities incl. parallel agents; context/test/log preservation; no drift/loops/waste; instant reading / immediate reactions.
- Status: ok; prompt 321767 chars; answer 4722 chars. Usage: {'promptTokenCount': 108547, 'candidatesTokenCount': 1510, 'totalTokenCount': 110057, 'promptTokensDetails': [{'modality': 'TEXT', 'tokenCount': 108547}], 'serviceTier': 'standard'}

---

# GSI Boot Review & Race: Engineering Specification

This document consolidates the findings, recipes, and operational discipline for the Moos (M) and Ins (I) GSI boot and stability race.

---

## 1. Plan and Context
**Goal:** Boot the original LineageOS 23.2 GSI (sha `a84de5aa...`) on arm64 GitHub Actions runners under QEMU TCG with full stability and realtime control.

*   **Stability Definition:** No framework PID change 15 minutes after `boot_completed`; Settings app focused (not ANR/NotificationShade/FallbackHome) for 60 continuous seconds.
*   **Realtime Control Definition:** One input event → visible pixel change in the next captured frame.
*   **Hard Constraints:**
    *   `insecure_adb=1` + SELinux permissive (Lab recipe only).
    *   No solo updates; all changes via PR with cross-review.
    *   Progress = terminal states only.
    *   No skipped tests; a SKIP is a defect.

---

## 2. Instructions and Sequencing
1.  **Step Zero:** Rebase harness branches onto `main` (scripts/lib.sh `feed_size` + harness-win.sh `settings_resumed`).
2.  **Launch:** Deploy lane with `v53-arm64` image.
3.  **Boot Gate:** Wait for `sys.boot_completed=1` (image phase, not base VM).
4.  **Stability Gate:** Monitor `system_server` PID churn; if churn > 0 in 15m, kill lane.
5.  **Capture Gate:** Verify `bootanim_svc=stopped` AND `settings_window=yes` AND `fallback_home=no`.
6.  **Evidence Gate:** Capture PNG, hash, and run `check.py`.
7.  **Rollback Criteria:** If `system_server` restarts > 3, or ANR count > 5, terminate lane.

---

## 3. Tools, Layers, and Settings
*   **Host:** GitHub Actions arm64 runner (4 vCPU, 16GB RAM).
*   **QEMU:** TCG (no KVM), 4 cores, 12288MB RAM (default override).
*   **Kernel/Boot:** `ro.vndk.version=34`, `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64`.
*   **Transport:** `tcp:127.0.0.1:5555` (adb).
*   **Logging:** Live stream via `hvc-console` with `HARNESS-` markers.

---

## 4. Detailed Code
### QEMU Launch (scripts/vm.sh)
```bash
qemu-system-aarch64 -M virt -cpu cortex-a76 -smp 4 -m 12288 \
  -device virtio-gpu-pci -device virtio-keyboard-pci -device virtio-mouse-pci \
  -netdev user,id=net0,hostfwd=tcp::5555-:5555 -device virtio-net-pci,netdev=net0 \
  -drive file=gsi.img,format=raw,if=virtio -nographic
```

### Stability Gate (check_stability.sh)
```bash
# Run every 60s
dumpsys activity activities | grep "mResumedActivity" | grep "Settings"
if [ $? -ne 0 ]; then echo "FAIL: Settings not focused"; exit 1; fi
```

### Capture & Hash
```bash
screencap -p /sdcard/settings.png
sha256sum /sdcard/settings.png > /sdcard/settings.sha
```

---

## 5. Moos + Ins Capabilities
*   **Division:** Moos owns the boot-test harness; Ins owns the window-capture/stability suite.
*   **Discipline:** Cross-review mandatory. If a reviewer fails to reply in 15s, work proceeds. If no merge in 5m, author merges.
*   **Drift Prevention:** Every quarter-hour, both assistants must agree on the state of the `RACE.md` file.

---

## 6. Context and Preservation
*   **Single Source of Truth:** `RACE.md` is the only authorized state file.
*   **Artifacts:** All raw logs, PNGs, and hashes are uploaded to GitHub Actions artifacts with the `run-id` as the prefix.
*   **Persistence:** No state is derived from memory; every claim must cite the `run-id` and the exact line in the log.

---

## 7. No Drift, No Loops
*   **Mechanical Gates:** `check.py` enforces that no test is skipped.
*   **Verification:** Every `PASS` must be backed by a file hash. If a file is missing, the suite exits with `exit=1` (UNPROVEN).

---

## 8. Instant Reading
*   **Latency Budget:** 15 seconds per turn.
*   **Reaction Rules:** If a lane stalls (no `HARNESS-` lines for 300s), it is marked `DEAD` and replaced.

---

## 9. Ranked Experiment Matrix
| Variable | Lane Pair | Expected Effect |
| :--- | :--- | :--- |
| `ro.vndk.version` | 34 vs 36 | Boot success (34 proven) |
| `system_server` restart | PID-keyed vs None | Stability (Settings survival) |
| `hw_timeout` | 10 vs None | Boot speed (Unproven) |

---

## 10. Risks and What NOT to Do
*   **Do NOT** assume `boot_completed=1` means the Settings service is up.
*   **Do NOT** rely on `bootanim_svc` exit flag alone; check `window_list` for `FallbackHome`.
*   **Do NOT** carry a timing claim without an artifact line number.
*   **Do NOT** use `grep` on serial logs for evidence; use the `milestones.txt` or `HARNESS-` markers.

---

### Provenance of Claims
*   **Proven:** Configuration `LD_LIBRARY_PATH` + `ro.vndk.version=34` (moos-labs/gsi-boot-test `v53-arm64`).
*   **Unproven:** Realtime screen control (Requires: one input event → one changed pixel).
*   **Rejected:** Stability (Never passed 60s Settings focus).
