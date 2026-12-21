# Retry plan — Gemini / gemini-3-flash-preview (2026-12-22)

- Retry ordered by Muhammad 2026-12-22 01:50 EET (retry partial/weak models). Input: FULL root-only text of https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race (489,631 chars, both `-core.txt` bundles), pasted in full; prompt demanded a long comprehensive English plan quoting the frame sha, gear sha, pid churn, run ids and ANR evidence.
- Result: 13,738 chars in 32.0s (prompt 161,455 tokens, output 4,276 tokens + 1,931 thoughts, finish STOP).
- Distinctive quotes: ALL present and exact — frame sha256 `9b08219e…771` (350725B, 1280x800, run 50829786045), gear sha256 `727f0f04…d437d` (16641B, run 50562770380), pid churn `5874→none→8857→none→11929` (uptime 896–1392), ANR `FocusedWindows Application Not Responding` focus evidence.

## Old vs new verdict
- Old: `plans-moos-round2-gemini-3-flash-preview.md` (9,099 B, round 2, full RACE.md). New is ~50% longer and now also grounded in the gsi-boot-review conclusions file, not RACE.md alone.
- Kept from new: proven/witnessed/unproven evidence audit with exact values; 4-part measurable stability criteria (30-min pid persistence, load <2.0, focus integrity, zero ANR delta) + settle protocol with vitals at T+15/20/25m; "Triple Artifact" rule (run id + pixel verdict + suite line); phased roadmap with entry/exit criteria and what-NOT-to-do per phase; explicit `screencap -d 0` invalid-display warning.
- Discarded / verify before use: Pinggy/localhost.run tunnel route, `pm disable com.android.phone` + provisioning props as an untested bundle (must be one-change-at-a-time experiments, not a package), latency-budget numbers (targets, not measurements).
- Verdict: genuine improvement over the old plan — keep this as the model's primary plan; old round-2 file retained for its detailed code scripts. Family still superseded overall by `plans-moos-round3-gemini-3.8-flash.md` (39,126 B).

---

This plan provides a comprehensive technical roadmap for booting the original LineageOS 23.2 GSI on arm64 GitHub Actions runners using QEMU TCG. It is grounded strictly in the evidence provided in the `gsi-boot-review` and `gsi-race` repositories.

---

# Operational Plan: LineageOS 23.2 GSI Stability and Realtime Control (TCG/arm64)

## 1. Evidence Audit: Proven, Witnessed, and Unproven States

This audit categorizes the current state of the project based on the grading system established in `gsi-boot-review/README.md`.

### 1.1. Proven Artifacts and Observations
The following items are "proven," meaning a specific locator (run ID, SHA256, or file/line) exists in the material.

*   **Display Stack Rendering (Wallpaper):** It is proven that the display stack renders. A wallpaper frame was captured in **run 50829786045**. The file size is **350725B** with a SHA256 of `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771`. The resolution is **1280x800** (`01-conclusions.md`, item 5).
*   **The Gear-Icon PNG:** A PNG file, misleadingly named `run-50562770380-settings-about.png`, was proven to show a single centered gear icon on a dark background with no text. Its size is **16641B** and its SHA256 is `727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d` (`01-conclusions.md`, item 12).
*   **Framework PID Churn:** In **run 50829786045**, the framework PID changed three times within an uptime window of **896–1392**. The sequence was `5874→none→8857→none→11929`. This proves that 17 of 18 window-loop attempts were aimed at a replaced or dead framework (`01-conclusions.md`, item 6).
*   **ANR Focus/Window Evidence:** In the `gsi-race/RACE.md` log for the **22:15** quarter, it is proven that the `FocusedWindows Application Not Responding` dialog was focused on all 5 lanes. This confirms the presence of a visible ANR dialog blocking the UI.
*   **Boot Configuration:** The successful boot configuration is present in public code on branch `v53-arm64` of `moos-labs/gsi-boot-test`. It utilizes a vendor RC export: `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` and `ro.vndk.version=34` (`01-conclusions.md`, item 1).
*   **Security Provenance:** All successful boots were achieved using `insecure_adb=1` and `SELinux permissive` (`README.md`).

### 1.2. Witnessed and Reported States
*   **Witnessed:** Muhammad witnessed a live ping execution and the loading of internet pages (Google/Wikipedia/YouTube), as well as an "About" picture showing the LineageOS version (`03-successes.md`).
*   **Reported Only:** A broader `LD_LIBRARY_PATH` is reported to poison the vendor partition (keymint/vold loops), but no run ID was produced to prove this (`01-conclusions.md`, item 13).

### 1.3. Unproven Hypotheses
*   **Realtime Control:** The criterion of "one input event → visible pixel change in next captured frame" remains unproven. The reported 4.4s was a poll interval, not a latency measurement (`01-conclusions.md`, item 8).
*   **Stability:** Stability is currently rejected. The project has never passed the definition of "no framework pid change 15min after boot_completed" and "Settings focused for 60 continuous seconds" (`01-conclusions.md`, item 7).

---

## 2. Root-Cause Hypotheses and Falsifiers

The failures recorded in `02-failures.md` and `06-root-causes.md` suggest three primary technical blockers.

### 2.1. Hypothesis 1: Linkerconfig / VNDK Version Mismatch
**Description:** The GSI fails to boot or crashes because it expects VNDK v36 (Android 16), but the environment only provides v34 or lacks the statsd APEX.
*   **Evidence:** The only successful boots require `ro.vndk.version=34` and a manual `LD_LIBRARY_PATH` for statsd.
*   **Falsifier:** Run two parallel lanes. Lane A: current statsd/vndk34 config. Lane B: remove `ro.vndk.version=34` but keep statsd LD. If Lane B boots and reaches the same stability point, the VNDK property is not the cause.

### 2.2. Hypothesis 2: TCG-Induced Watchdog Timeouts (The PID Churn)
**Description:** The extreme slowness of TCG (emulating arm64 on arm64 without KVM) causes the `system_server` watchdog to trigger, killing the framework and causing the `5874→none→8857` churn.
*   **Evidence:** `RACE.md` (10:30 quarter) shows `system_server` transitions and zygote SIGKILLs.
*   **Falsifier:** Apply `setprop ro.hw_timeout_multiplier 10`. If the PID churn sequence stops and `system_server` uptime exceeds 30 minutes, the root cause is TCG jitter/latency.

### 2.3. Hypothesis 3: Telephony/RIL Startup Storm
**Description:** The `com.android.phone` process fails to complete startup, causing a repeating ANR storm that consumes CPU and prevents the UI from settling.
*   **Evidence:** `RACE.md` (09:30 quarter) reports `com.android.phone` "failed to complete startup" ANRs recurring.
*   **Falsifier:** Execute `pm disable com.android.phone` and `pm disable com.android.server.telecom` at the earliest possible root shell. If the load collapses from ~20 to <2.0 and ANRs stop, the telephony stack is the primary stability blocker.

---

## 3. Exact QEMU TCG arm64 Configuration (The Baseline)

To achieve a rerunnable pipeline, we must pin the configuration to the "Best-run recipe" (`04-recipe.md`) and prevent "lane drift."

### 3.1. QEMU Launch Command
The following flags are pinned as the baseline for all experiments:
```bash
qemu-system-aarch64 \
  -machine virt,gic-version=3 \
  -cpu cortex-a76 \
  -smp 4,sockets=1,cores=4,threads=1 \
  -m 8192 \
  -accel tcg,thread=multi,tb-size=1024 \
  -drive file=lineage_23.2.img,format=raw,if=none,id=hd0,cache=unsafe,aio=io_uring \
  -device virtio-blk-pci,drive=hd0,num-queues=4 \
  -netdev user,id=net0,hostfwd=tcp::5555-:5555 \
  -device virtio-net-pci,netdev=net0 \
  -device virtio-gpu-pci \
  -device ramfb \
  -display none \
  -vnc 127.0.0.1:1 \
  -device usb-tablet -device usb-kbd \
  -serial mon:stdio \
  -append "androidboot.insecure_adb=1 androidboot.selinux=permissive console=ttyAMA0"
```

### 3.2. Preservation Rules
1.  **Byte-Identical Image:** The GSI image must match the SHA gate: `a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0` (`RACE.md`).
2.  **No Casual Deletion:** Runners must be long-lived (~6h). Do not close a runner unless a layer-setting change requires a cold boot (`RACE.md`).
3.  **Provenance Labelling:** Every log must start with the Run ID and the variant name (e.g., `EXP variant=nodexopt`).
4.  **Complete Logs:** Host `qemu-host.log` and guest `logcat` must be streamed to Loki or archived as artifacts. Silence is not evidence.

---

## 4. Stability Work: Eliminating ANRs and PID Churn

Stability is the prerequisite for control. We must move from a "pool of clones" to "waves of experiments" (`decisive-experiment-matrix`).

### 4.1. Measurable Stability Criteria
A lane is "Stable" only if it meets all four criteria:
1.  **PID Persistence:** `pidof system_server` remains unchanged for 30 minutes post-`boot_completed`.
2.  **Load Ceiling:** 1-minute load average stays below **2.0** for three consecutive probes.
3.  **Focus Integrity:** `dumpsys window windows | grep mCurrentFocus` returns `com.android.settings` or the launcher, never `Application Not Responding` or `UsbDebuggingActivity`.
4.  **Zero ANR Delta:** No new files appear in `/data/anr/` after the initial 15-minute settle period.

### 4.2. The Settle Protocol (Trial Protocol)
1.  **Boot:** Wait for `sys.boot_completed=1`.
2.  **Initial Kill:** Immediately kill the Setup Wizard and disable telephony:
    ```bash
    pm disable com.android.phone
    settings put global device_provisioned 1
    settings put global user_setup_complete 1
    ```
3.  **Watchdog Adjustment:** Apply `setprop ro.hw_timeout_multiplier 10`.
4.  **Settle Window:** Wait 15 minutes. During this time, do not send ADB commands.
5.  **Vitals Check:** At T+15m, T+20m, and T+25m, record:
    *   `uptime`
    *   `cat /proc/loadavg`
    *   `pidof system_server`
    *   `ls -lt /data/anr/`

---

## 5. Live Control: ADB, Sight, and Input

Once stability is proven, we implement the "Realtime Route" (`realtime-route-20261221.md`).

### 5.1. Direct ADB and Tunneling
Since `localtunnel` is dead and `trycloudflare` is blocked, we use **Pinggy** or **localhost.run**.
*   **Command:** `ssh -p 443 -R0:127.0.0.1:6080 free.pinggy.io`
*   **Auth:** VNC must be password-protected as the URL is public.

### 5.2. Realtime Screen Sight
*   **Mechanism:** Guest `screencap` loop to `/data/local/tmp/live.png`.
*   **Transfer:** Use the "Chunking" method to bypass the 4000-char bridge truncation.
    ```bash
    # Guest side
    base64 /data/local/tmp/live.png | split -b 3000 - frame_chunk_
    # Host side
    # Reassemble chunks and verify SHA256
    ```
*   **Latency Budget:**
    *   Input Injection: 500ms
    *   Processing: 1000ms
    *   Screencap + Chunking: 2000ms
    *   Bridge Transport: 1500ms
    *   **Total Target:** < 5.0 seconds.

### 5.3. The Stickman Timed Test
To prove absolute control, we perform the following sequence:
1.  Install a lightweight drawing app via `pm install`.
2.  Launch the app: `am start -n <package>/<activity>`.
3.  Inject input for a stickman (head, torso, 4 limbs) using `input swipe` commands.
4.  Capture the final frame.
5.  **Success:** The captured frame SHA256 differs from the pre-drawing frame, and pixels show the drawn strokes.

---

## 6. Multi-Agent Execution Design

To prevent the "failures of both sides" (`02-failures.md`), we implement a strict parallel-lane protocol.

### 6.1. Shared Instructions and Deadlines
*   **Turn Deadline:** 15 seconds per turn for replies.
*   **Merge Deadline:** 5 minutes to accept/reject a PR.
*   **Quarter-Hour Updates:** `RACE.md` is updated every 15 minutes with agreed progress.

### 6.2. The "Triple Artifact" Rule
No quarter is considered "done" unless it produces a **Triple**:
1.  **The Run:** A GitHub Run ID with exactly one named variable differing from the control.
2.  **The Pixel Verdict:** A `tests-check-frame.py` output for that run's artifact.
3.  **The Suite Line:** A `tests-check.py` output showing `exit=0` (or `exit=1` with a named failure).

### 6.3. Review and Merge Rules
*   **No Solo Updates:** Whoever opens the PR, the other agent must review and merge.
*   **Evidence Standards:** Every timing claim must carry the artifact and the exact line number (e.g., `serial.log:24135`).
*   **Important Pictures Only:** Never post black frames or launcher frames unless they are evidence of a failure.

---

## 7. Sequenced Roadmap

### Phase 1: Infrastructure and Logging (Prerequisite)
*   **Entry Criteria:** `lib.sh` rebased onto main fix (`feed_size`).
*   **Tasks:** Fix `loki_live.py` truncation (raise cap to 5000 lines). Implement `tests-check.py` boot-scoping.
*   **Exit Criteria:** Suite runs against a live lane and correctly identifies `boot_completed` without skipping.
*   **What NOT to do:** Do not run stability tests with truncated logs.

### Phase 2: Stability and Settle
*   **Entry Criteria:** Phase 1 complete.
*   **Tasks:** Run the "Decisive Matrix" Wave 1 (QEMU layer) and Wave 2 (Guest layer). Identify the winner for `system_server` survival.
*   **Exit Criteria:** A lane reaches 30 minutes uptime with zero framework PID changes and load < 2.0.
*   **Risk:** TCG slowness may make 30 minutes unreachable within the 60-minute GitHub Action window. Fallback: reduce settle window to 15 minutes.

### Phase 3: Sight and Control
*   **Entry Criteria:** Phase 2 complete.
*   **Tasks:** Deploy Pinggy tunnel. Implement base64 chunking for PNG transfer.
*   **Exit Criteria:** One `input tap` command results in a pixel change in the next frame within 5 seconds.
*   **What NOT to do:** Do not use `screencap -d 0` (proven invalid Display ID in `05-unproven.md`).

### Phase 4: Demos and Automation
*   **Entry Criteria:** Phase 3 complete.
*   **Tasks:** Execute the Stickman test. Install and launch a third-party app.
*   **Exit Criteria:** Timed report from `am start` to `screencap` showing the app UI.

---

## 8. Speed: TCG-Bound Budget and Accelerations

TCG is the primary bottleneck. We must optimize without changing the GSI bytes.

### 8.1. Boot-Time Budget
*   **Measured Range:** 343s to 1066s.
*   **Typical Recent:** 648s–765s.
*   **Doom Threshold:** 900s. Any lane not reaching `boot_completed` by 900s is killed to save runner minutes.

### 8.2. Legitimate Accelerations
1.  **MTTCG:** Ensure `-accel tcg,thread=multi` is active to utilize all 4 host cores.
2.  **TB-Size:** Increase translation block cache: `-accel tcg,tb-size=1024`.
3.  **Disk I/O:** Use `cache=unsafe` and `aio=io_uring` for the userdata partition to mitigate the first-boot write storm.
4.  **Disable Dexopt:** Apply `pm.dexopt.first-boot=verify` to prevent the background compiler from starving the UI during the settle window.
5.  **Refresh Rate:** Force `settings put system peak_refresh_rate 30.0` to halve SurfaceFlinger wakeups.

---

## 9. Open Questions for the Human Judge

The following decisions require human intervention:
1.  **Resolution Divergence:** Moos lanes use 800x500 (density 120), while Ins lanes use 1280x800. Which resolution is the target for the final rerunnable pipeline?
2.  **Security vs. Lab:** The current recipe requires `insecure_adb=1` and `SELinux permissive`. Is this acceptable for the final deliverable, or must we attempt an `enforcing` boot?
3.  **The "Quarters" Loop:** Should we continue the 15-minute quarter-hour discussion cycle, or move to a purely asynchronous "Wave" based execution?
4.  **Adb Key Authorization:** The owner previously closed the route for manual adb key authorization. Should we revisit this if `insecure_adb=1` fails on future GSI versions?

**End of Plan.**