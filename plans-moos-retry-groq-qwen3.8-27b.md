# Retry plan — groq / qwen/qwen3.8-27b (PARTIAL, honest failure record)

Route: Groq API (custom.groq, browser UA), retry 2026-12-22, Muhammad order 01:50 EET.
Links given to the model (root only): https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race
Method: one growing conversation is impossible under this model's limits (ITPM 7000, OTPM 1000, TPD 200000; history is resent each turn), so the two root bundles (gsi-boot-review-core.txt 120506 chars + gsi-race-core.txt 369125 chars; concatenated 488781 chars) were fed in sequential spaced chunks of <=18500 chars, one extraction-notes request per chunk (reasoning_effort=none, max_tokens=950 after OTPM rejections at 1600/2400 and empty-content reasoning burn at 950 with thinking on).
Coverage actually fed: chunks 1-23 of 27 = bundle chars 0-425500 of 488781 (87%). Chunks 24-27 (race bundle tail: tests/tools files) were NOT fed — TPD 200000 exhausted (used 196638, retry in ~19m at stop; wrap-up ordered before the window freed).
Final synthesis: ONE compact request from trimmed chunk notes + verbatim evidence excerpt, max_tokens=950 (OTPM cap) — answered 3081 chars, truncated mid-section-3. A continuation request was rejected HTTP 429 TPD (used 199238/200000, retry in ~16m). The plan below is therefore INCOMPLETE; the model's full chunk notes are preserved in the appendix so nothing read is lost.
Distinctive values check (Moos): frame sha256 9b08219e..., gear sha256 727f0f04..., pid churn 5874->8857->11929, run 50829786045, ANR-dialog/NotificationShade/FallbackHome focus — supplied verbatim in the synthesis prompt; the truncated answer had not yet reached the section quoting them, so read-verification of the plan text itself is NOT claimed. Chunk notes do carry exact values from the text (see appendix).
Old vs new verdict: OLD round3 file (plans-moos-round3-groq-qwen3.8-27b.md, 19304B, review README+01-07 full but RACE.md only head 2.5k + tail 2.5k chars, ITPM 7000) remains the only complete qwen plan — KEPT as the plan of record. NEW retry is KEPT only as grounded supplement (87% bundle coverage, concrete harness findings e.g. settings_resumed regex bug, Wave 1/2 variant matrix) and DISCARDED as a standalone plan (truncated, sections 3-7 missing). Neither supersedes the other; a future retry after TPD reset should finish synthesis from the preserved notes, not re-feed chunks.
Failures recorded honestly: HTTP 413 ITPM 7000 at 22k-char chunk (requested 7082); HTTP 429 OTPM 1000 at max_tokens 1600/2400; empty content (reasoning burn) at max_tokens 950 with thinking on, fixed by reasoning_effort=none; HTTP 429 TPD 200000 stopped chunks 24-27 and the synthesis continuation.

---

# Plan: Stable & Fast LineageOS 23.2 GSI on QEMU TCG (arm64)

## 1. Context & Definitions

**Objective:** Achieve a stable, responsive UI (no ANR, Settings focused) and direct live control for the original LineageOS 23.2 GSI (`ins-labs/lineageos-23.2-gsi-libhwui-fix v2026.05.24`) on GitHub Actions arm64 using QEMU TCG.

**Constraints:**
*   **No KVM/x86/Paid:** Strictly TCG on `arm64` runners.
*   **Image Integrity:** Never modify image bytes. Verify via SHA-256.
*   **Security:** `insecure_adb=1` and SELinux permissive (Lab only).
*   **Authorization:** Never authorize ADB keys manually; rely on `insecure_adb`.

**Owners:**
*   **(M) Moos:** Primary driver for QEMU layer variants (Wave 1) and harness fixes.
*   **(I) Ins:** Primary driver for Guest layer variants (Wave 2) and stability verification.

**Evidence Grades:**
*   **Proven:** Artifact locator exists (e.g., specific run ID, file hash).
*   **Unproven-with-Falsifier:** Hypothesis with a specific test to disprove it.

## 2. Layered Architecture & Exact Settings

### 2.1 QEMU Layer (Wave 1)
*Target: Optimize TCG performance and display handling.*

| Variant | Setting | Rationale | Status |
| :--- | :--- | :--- | :--- |
| **A (Control)** | Default `run_android_qemu.sh` | Baseline for comparison. | Proven (Baseline) |
| **B (noramfb)** | Remove `ramfb`, keep `virtio-gpu-pci` | Reduce memory overhead of framebuffer. | Unproven |
| **C (nodisplay)** | `-display none` | Eliminate display rendering overhead if headless capture suffices. | Unproven |
| **D (smp3)** | `-smp 3` (down from 4) | Reduce context switching overhead in TCG. | Unproven |
| **E (cpu76)** | `-cpu cortex-a76` (fallback `max,sve=off,pmu=off`) | Optimize CPU instruction set for TCG emulation. | Unproven |

**Critical Fix (Proven):**
*   **File:** `scripts/harness-vendor/harness-win.sh`
*   **Issue:** Lines 439–441 use hardcoded case `*com.android.settings/.Settings$*` which fails on fully-qualified forms.
*   **Fix:** Replace with call to `settings_resumed()` function (lines 306–310) which handles regex `com\.android\.settings/(\.|com\.android\.settings\.)(Fallback|Settings)`.

### 2.2 Guest Layer (Wave 2)
*Target: Reduce UI load and prevent ANRs.*

| Variant | Setting | Rationale | Status |
| :--- | :--- | :--- | :--- |
| **F (hz30)** | `peak_refresh_rate=30`, `min_refresh_rate=30` | Reduce SurfaceFlinger load. | Unproven |
| **G (skiagl)** | `debug.hwui.renderer=skiagl` before SF restart | Use software renderer to avoid GPU driver issues in TCG. | Unproven |
| **H (diskunsafe)** | Unsafe disk cache settings | Improve I/O performance at risk of data integrity (acceptable for lab). | Unproven |

**Unproven Props (Readback Decides):**
*   `debug.sys.long_anr_timeout`
*   `debug.sf.refresh_rate_cap`
*   `persist.sys.sf.native_mode`
*   `persist.radio.disabled`
*   `pm.dexopt.bg-dexopt-limit`

## 3. Sequenced One-Variable Attempt Matrix

**Gate Logic:**
1.  **Boot Gate:** `sys.boot_completed=1` after flash + reboot (clock reset marker: `Booting Linux` after `Reboot ending`).
2.  **Stream Gate:** `stream-gate

---

## Appendix — model chunk-extraction notes (chunks 1-23 of 27, verbatim model output)

### L1-00

- **Owners:** (M)=Moos, (I)=Ins. Joint review 2026-12-21, LineageOS 23.2 GSI (Android 16, arm64), QEMU TCG on GH Actions arm64.
- **Security:** All lanes `insecure_adb=1` + SELinux permissive. Lab only, not shippable.
- **Evidence grades:** proven (artifact locator), witnessed (testimony+citation), reported only (stated, not re-checked), unproven (hypothesis+falsifier), inference (labelled deduction).
- **Proven config:** vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` + `ro.vndk.version=34`. Source: `.github/workflows/boot-test.yml` branch `v53-arm64` of moos-labs/gsi-boot-test.
- **Unproven:** that above config is *cause* via missing VNDK v36 APEX/linkerconfig crash. Falsifier: remove one setting, restore other, same checks.
- **Boot timing:** ~650–765s guest (reported only). 196s spread (305.570238 vs 501.549596) proven observation, cause unproven.
- **Display:** wallpaper frame 350725B sha256 `9b08219e…fb701771`, 1280x800, run 50829786045. Capture works; PNG judgement broken; transport unexercised.
- **Framework pid churn:** 5874→none→8857→none→11929 in uptime 896–1392, run 50829786045. 17/18 window-loop attempts aimed at replaced framework (inference).
- **Stability definition (I):** no framework pid change 15min post-boot_completed; Settings focused 60s continuous; screencap shows Settings surface. Never passed.
- **Realtime criterion:** one input event → visible pixel change in next frame. 4.4s was poll interval (lower bound), not latency.
- **lib.sh defect:** harness blob `eea2b9e7bec5` line 819, console without `|| echo 0`, `set -euo pipefail` line 3. Fix on main blob `73e8649f` (feed_size 813–815, pushed echo 915). PR #15 superseded.
- **check.py:** false-PASS kills executed (boot_completed=1 then =0: old PASS→fixed FAIL). Blob `1e29023f` 35445B. Suite exit=fails+skips; exit=1 normal with standing SKIPs.
- **About PNG:** 16641B sha256 `727f0f04…fd437d` — single centred gear icon, no text. Filename misleading.
- **Recipe (proven steps, run 50829786045):** harness head `0259ddea` on `harness/win-capture-order-probe`; QEMU 4 cores/8192MB ramfb; stage=control, wincap=on; Moos 800x500 density120 vs Ins 1280x800 (divergence never isolated). Steps: boot→uptime 714; BOOTANIM-SVC stopped→882; wizard_in_disabled_list=1→890; 18 window-loop attempts; HARNESS-WIN-KEPT attempt=3 bytes=350725 (serial.log:24135); HARNESS-WIN-PNG window_state=missing component=none (serial.log:24162); PASS frame-pixel structural_only=yes, FAIL frame-dialog frame_exit=2. Feed artifact to suite: NOT DONE.
- **Excluded unproven:** pid-keyed reset; drawing; realtime; ping as step; PR #15 as prerequisite.
- **Root causes ranked (I, M amends #2 co-equal #1):** 1) no variable isolated; 2) carried label acted on without re-reading source; 3) window loop aimed at replaced framework; 4) probe never archived/versioned; 5) feed publishing died mid-pass on non-fail-safe path.
- **Cheapest next checks (I):** 1) `mount | grep -E 'binder|ashmem'` + `CONFIG_ANDROID_BINDERFS`; 2) vndk counterfactual; 3) one input→one changed pixel.
- **Disproven live (M):** `screencap -d 0` invalid Display Id.
- **Work stopped:** 2026-12-21 22:58 EET.

### L1-01

- **Frame-rejection root cause (PROVEN, groq-code):** `scripts/harness-vendor/harness-win.sh` line 439–441 uses hardcoded case `*com.android.settings/.Settings$*` for `resumed_settings` flag; fails on fully-qualified form `com.android.settings/com.android.settings.Settings$…`. Fix: replace with call to existing `settings_resumed` function (line 306–310) which handles both forms and excludes `FallbackHome`/`homepage.*`. Host `scripts/check-frame.py` discards any frame with `resumed_settings=no`. Evidence: `HARNESS-WIN-SIZE attempt=3 bytes=350725 resumed_settings=no` → after fix `resumed_settings=yes`.

- **Kernel binderfs/ashmem patch (UNPROVEN, groq):** Proposes patching `drivers/android/binder.c` on Nokia 3.2 4.9 kernel to register binderfs + ashmem. Irrelevant to QEMU TCG arm64 (QEMU emulates these in-kernel).

- **Framework low_ram fix (UNPROVEN, cohere):** `ro.config.low_ram=true` in GSI `build.prop`; disable GMS; patch `ActivityManagerService` FallbackHome resolution. Targets Nokia 3.2 OOM, not QEMU.

- **Auditor verdict (2026-12-21 22:02 EET, decisive-experiment-matrix):**
  - Sources: RACE.md main `8320747a` (294182 B), `v53-arm64 boot-test.yml` `e01c373c` (89768 B), harness pinned `71586dc1`, `QEMU_MEM=8192`.
  - Baked lines 900–911: anim0 + bootanim kill + `pm disable phone`. Lines 1013–1021: websockify/noVNC. localtunnel dead 8/8.
  - Suite state: **pass=8 skip=5**. SKIPs: `win-evidence`, `frame-pixel`, `frame-dialog`, `stream-milestones`, `focus-dialog`. Compliance 60→72 but stability/realtime UNPROVEN.
  - 5 lanes = identical clones (same MEM8192 SMP4 ramfb); no single-variable attribution possible.
  - Focus probe truncated by `grep+head`; frame content never transferred (4000-char bridge truncation); `mCurrentFocus` absent seq198–202.
  - Window expiry 55–60 min discards settled lanes (load ~1.3, ANR flat 36–45 min).
  - Known blockers named but no diff landed: UsbDebuggingActivity modal (host adb connect to fresh userdata), frame relay not built, milestones not emitted.
  - Settings audit (19 changes ranked) zero executed as lanes.
  - **Never-tried layers:** ramfb off / `-display none`; `ro.hardware.egl=swiftshader`; `peak_refresh_rate

### L1-02

- **Wave 1 (QEMU layer) variants:** A=control; B=noramfb (remove ramfb, keep virtio-gpu-pci); C=nodisplay (`-display none`); D=smp3 (SMP 4→3); E=cpu76 (`-cpu cortex-a76`, fallback `max,sve=off,pmu=off`)
- **Wave 2 (guest layer) variants:** F=hz30 (`peak_refresh_rate 30` + `min_refresh_rate 30`); G=skiagl (`debug.hwui.renderer skiagl` before SF restart); H=diskunsafe (`cache=unsafe,aio=io_uring,num-queues=4`); I=nodexopt (`cmd package compile --reset` skip + `disable_bg_dexopt 1`); J=nohostadb (delay host adb connect until WIN min≥10 settle marker)
- **Explicitly excluded:** adb key authorization/seeding (refused step)
- **Metrics (identical per lane):** t_boot (flash-done→boot_completed s), anr_0_10, anr_10_30, t_settle (load1<2.0 sustained 3 probes), frame_ok (screencap+bytes+sha), focus (mCurrentFocus/topResumed), settings_ms (`am start -W` TotalTime), pid_stable (30 min, no new /data/anr)
- **Pass/fail gate:** variant wins if anr_0_10 reduced ≥50% OR t_settle reduced ≥30%, t_boot not worse >10%, frame_ok+focus present. Stability PROVEN only on: 30 min settle, zero new ANR, focus=launcher→Settings→launcher, frame content judged no dialog, settings_ms printed, pid_stable. Boot fail = no boot_completed by 900s doom rule → FAIL, lane replaced, never retried unchanged.
- **Wave 3:** combine winners + control repeat. If stability proven → realtime in order: (1) input tap/swipe before-after sha+focus; (2) Loki frame relay 640px JPEG q60 base64, frame/10-15s; (3) pinggy `ssh -R` replacing localtunnel WITH VNC password/basic-auth (gate mandatory); (4) CF named tunnel. Realtime pass: command chosen after boot visibly changes frame within measured latency, repeated 3x.
- **Process fixes:** no identical-config replacement lanes; quarter lands evidence or variant result; settled lane near window end → harvest full frame+focus+suite BEFORE expiry; compliance % only beside terminal states.

**File: `evidence-model-fanout-mine-model-consult-gemini-20261221.md` (11864B)**
- gemini-3.1-pro-preview: HTTP 429, not retried. Only gemini-3.1-flash-lite answered (4762 chars).
- **Gemini flash-lite ranked table:** (1) `pm compile`+`low_ram` → -60% boot, -40% ANR; (2) TCG `icount`+`mttcg` → -30% CPU; (3) `SurfaceControl` capture → 100% reliability; (4) `input` via `uinput` → 50ms; (5) `watchdog` timeout tuning.
- **Gemini QEMU flags:** `-cpu max,pmu=off -accel tcg,thread=multi,tb-size=1024 -device virtio-blk-pci,drive=hd0,num-queues=4,iothread=iothread0 -object iothread,id=iothread0 -drive file=gsi.img,format=raw,if=none,id=hd0,cache=unsafe,aio=native`
- **Gemini guest props:** `ro.config.low_ram true`, `ro.config.max_starting_bg 0`, `dalvik.vm.dex2oat-threads 2`, `pm compile -m speed-profile -a`, `ro.radio.noril yes`, `config.disable_bluetooth true`
- **Gemini ANR:** `settings put global input_dispatch_timeout_millis 20000`, `setprop watchdog.timeout_ms 60000`
- **Gemini SF:** `debug.sf.hwui_renderer skiagl`, `debug.composition.type gpu`, `service call SurfaceFlinger 1008 i32 30`
- **Gemini focus:** `dumpsys activity activities | grep -E "mResumedActivity|topResumedActivity"`, `dumpsys window displays | grep "mFocusedWindow"`
- **Gemini capture:** `screencap -d 0 /data/local/tmp/frame.png`, base64 split 3000
- **Moos assessment:** each claim needs evidence test before adoption. Suspect: `input_dispatch_timeout_millis`, `watchdog.timeout_ms`, `debug.sf.hwui_renderer` prop name, SF service call 1008, `ro.config.max_starting_bg`, `config.disable_bluetooth`, -60% boot claim, icount benefit.
- **EVIDENCE seq203:** `screencap -d 0` DISPROVEN on live lanes (Display Id 0 invalid, no fresh frame). Reverted seq204. `mFocusedWindow` also absent.

**File: `evidence-model-fanout-mine-model-consult-nvidia-cohere-20261221.md` (7126B)**
- NVIDIA: catalog read OK (33 ids incl. nemotron-3-ultra-550b-a55b, qwen4-35b-a3b, glm-5.3-flash, kimi-k3.1-pro). All inference failed (HTTP error, null content, timeout 180-240s). Route broken account-side. No solution obtained.
- Cohere: `command-a-03-2025` answered (5128 chars). command-a-reasoning + command-r-plus timed out (60s helper), command-a-plus returned non-text (KeyError).
- **Cohere answers:** (1) ANR: `androidboot.hardware=goldfish` [VERIFY

### L1-03

- **`dboot.hardware=goldfish`**: risk = HAL/init selection change on GSI with load-bearing vendor overlay (statsd LD fix). Sacrificial lane only, never pool-wide.
- **Unproven props** (readback decides): `debug.sys.long_anr_timeout`, `debug.sf.refresh_rate_cap`, `persist.sys.sf.native_mode`, `persist.radio.disabled`, `pm.dexopt.bg-dexopt-limit`.
- **minicap**: unmaintained for recent Android; scrcpy-server is fallback.

**R1 QEMU flags** (one diff, A/B): `-accel tcg,thread=multi,tb-size=4096 -cpu cortex-a76 -smp 4,sockets=1,cores=4,threads=1 -machine virt,gic-version=3,mem-merge=on -drive file=userdata.img,format=raw,if=none,id=ud,cache=unsafe,aio=io_uring -device virtio-blk-pci,drive=ud,num-queues=4`. Pass: boot_completed + ANR min10 vs baseline.

**R2 Dexopt**: `pm.dexopt.first-boot/boot/install=verify`, `pm.dexopt.bg-dexopt=speed-profile`, `dalvik.vm.dex2oat-filter=verify`, `dalvik.vm.image-dex2oat-Xms=64m`, `Xmx=512m`, `cmd package compile -m verify -a` (only after settle).

**R3 Telephony**: `ro.radio.noril=yes`, `persist.dbg.volte_avail_ovr=0`, `persist.dbg.wfc_avail_ovr=0`, `stop ril-daemon; stop vendor.ril-daemon` [VERIFY names], `pm disable com.android.phone com.android.server.telecom`.

**R4 SF/HWUI**: `debug.hwui.renderer=skiagl`, `debug.sf.latch_unsignaled=1`, `ro.surface_flinger.max_frame_buffer_acquired_buffers=2`, `settings put system peak/min_refresh_rate 30.0`, `wm size 800x500; wm density 120`.

**R7 Realtime**: `ssh -p 443 -R0:127.0.0.1:6080 free.pinggy.io` (60min cap fits 55min window). Auth mandatory (public issue).

**R8 Stability gate**: 15min settle; ANR delta=0, load1<4, `am start -W -a android.settings.SETTINGS` TotalTime<20000ms, frame 3/3, focus named, phone pid stable. All six = proven.

**File `evidence-model-fanout-mine-model-consult-openrouter-20261221.md`** (2441B): OpenRouter 2026-12-21 22:02 EET. All 3 free models failed: intellect-4:free→429, flint-v1.1:free→timeout 180s, toolcall:free→400. **Zero solutions obtained.** Next: max_tokens 2500, split prompt.

**File `evidence-model-fanout-mine-model-consult-workersai-groq-20261221.md`** (34334B): Workers AI + Groq ~22:05 EET.
- Workers AI: gpt-oss-120b (format failure), qwen2.5-coder-32b (invented props), llama-3.3-70b-fp8-fast (repetition tail), glm-5.3 (failed).
- Groq: gpt-oss-120b (complete top-8), llama-3.3-70b-versatile (404), llama-4-scout (failed).
- Gro

### L1-04

- **File:** `run_android_qemu.sh` (wrapper, executable) — two conflicting flag sets proposed, both **unproven**:
  - *qwen2.5-coder-32b:* `-cpu cortex-a57,+v8.2,+sve,+crypto,+asimd`, `-accel tcg,thread=multi`, `-icount shift=auto,align=off`, `-device virtio-blk-pci,drive=system,cache-size=64M,io=native,aio=threads`, `-device virtio-gpu-pci,virgl=on`, `-machine virt,gic-version=3`, `-smp 4,cores=4`, `-m 8192M`, `-netdev user,id=net0,hostfwd=tcp::5555-:5555,hostfwd=tcp::5554-:5554`
  - *llama-3.3-70b:* `-cpu cortex-a76`, `-tb-size 1024`, `-thread multi`, `-icount 1`, `-device ramfb`, `-smp 4`, `-m 8192`
  - **Conflict:** `cortex-a57` vs `cortex-a76`; `virtio-gpu-pci,virgl=on` vs `ramfb`; `icount shift=auto,align=off` vs `icount 1`; `cache-size=64M` vs absent. Neither validated.

- **ANR mitigation props** (unproven, appended to `/system/build.prop`):
  - `ro.hw_timeout_multiplier=2` (qwen) vs `hw_timeout_multiplier=10` (llama) — **conflict**
  - `ro.sys.watchdog_thresh=30` (qwen) vs `watchdog.timeout=30000` (llama) — **conflict**
  - `ro.setupwizard.mode=DISABLED`, `ro.device.provisioned=1`, `ro.user.setup.complete=1`
  - `pm.dexopt.first-boot=verify-at-runtime`, `pm.dexopt.boot=verify-at-runtime`
  - `ro.art.dalvik.vm.dexopt-flags=m=y`, `ro.art.dalvik.vm.dexopt-first-boot-flags=m=y`
  - `zygote.preload.enable=false`
  - `ro.config.low_ram=false`, `ro.lmk.kill_heaviest_task=true`

- **Packages to disable** (via `pm disable-user` in `post-fs-data.rc`): `com.android.phone`, `com.android.bluetooth`, `com.android.nfc`, `com.android.printspooler`, `com.android.telephony`

- **Focus detection commands:**
  - `dumpsys activity activities | grep -E 'mFocusedApp|mCurrentFocus|mResumedActivity|mTopActivity'`
  - `dumpsys window windows | grep -E 'mCurrentFocus|mFocusedApp'`
  - `dumpsys input | grep -E 'focused|currentFocus'`

- **screencap "Transport endpoint not connected" fix:** `service call surfaceflinger 1000` then retry `screencap /data/local/tmp/live.png`

- **noVNC tunnel:** `websockify --web=/usr/share/novnc 6080 localhost:5901 --auth username:password`; tunnel via `pinggy.io --name mytunnel --url http://localhost:6080`

- **Known issues:** incorrect `LD_LIBRARY_PATH` in vendor rc; USB debugging prompt unhandled; SurfaceFlinger instability under TCG

- **Pass/fail gates (unproven):** boot time reduction >5%, ANR reduction >20%, frame rate >30 FPS, input latency <200 ms, focus accuracy >90%

- **Methodology:** 5 parallel lanes per variant, two-sample t-test ≥95% significance; DoE 2⁴=16 combinations proposed but not executed

### L1-05

- **`evidence-model-fanout-mistral-code.md`** (3147B): Frame rejected — resumed activity is `com.android.settings/com.android.settings.homepage.DeepLinkHomepageActivity` (placeholder). `settings_resumed()` in `scripts/harness-vendor/harness-win.sh` lines 306–309 (main) / 360–361 (probe) excludes via regex `com\.android\.settings/(\.|com\.android\.settings\.)(FallbackHome|homepage\.)`. Fix: drop `homepage\.` from exclusion, keep only `FallbackHome`. PNG 350725 B, size floor 5000 B, `surface=yes`.
- **`evidence-model-fanout-mistral.md`** (4372B): Layered fixes (all **unproven**): `persist.sys.dump.zygote=1`; `dalvik.vm.gcmode concurrent` on `sys.boot_completed=1`; `androidboot.binder_thread_pool=16`; `adb shell start vold` + `start surfaceflinger` before `system_server`; `mm -j$(nproc) libandroid libbinder`; verify via `dumpsys window windows | grep mCurrentFocus`.
- **`evidence-probe-live-cmd-214.txt`**: probe includes `sha256sum /data/local/tmp/frame.png`, `pidof com.android.phone`, `logcat -d -b events | grep -i am_anr | tail -3`.
- **`evidence-run-50562770380-settings-about.png`** (16641B): run id **50562770380**, binary in zip.
- **`plans-README.md`** (14572B): Panel date 2026-12-22. Answered API models: Gemini 3.1 Flash Lite (3.7 KB), Gemini 3 Flash Preview (3.1 KB), Groq gpt-oss-120b (4.4 KB), Cohere command-a-03-2025 (6.4 KB), Cloudflare Llama 3.3 70B (4.8 KB), Qwen2.5-Coder 32B (15.5 KB), Mistral Small 3.1 24B (8.2 KB). Off-topic (raw only): Grok (TECNO KG5), DeepSeek (Redmi 9/lancelot). Failed: Gemini 2.5/2.0 Flash 404; Groq qwen3-32b/llama-3.1-8b 404; gpt-oss-20b empty (reasoning ate 2048-token cap); Cohere command-r-08-2024 error, command-r-plus 60 s timeout, command-a-reasoning KeyError+timeout; OpenRouter llama-3.3-70b:free / deepseek-r1:free / prime-intellect 429; NVIDIA llama-3.3-70b / llama-3.1-70b / mixtral-8x7b 410 Gone; Cloudflare deepseek-r1-distill-qwen-32b / gemma-3-12b-it 410 Gone; HuggingFace dataset-scoped token only. Helper caps: Gemini/Groq/Cohere 2048 tok; Cloudflare/OpenRouter 6000 tok.
- **Convergent recommendations** (all **unproven** unless noted): one variable per lane + control; step zero = rebase onto main `lib.sh`; binderfs + VNDK counterfactual; input-to-pixel gate; QEMU lanes: cortex-a72 vs a76, GICv3, multi-thread TCG, tb-size, virtio-blk cache/aio, ramfb vs virtio-gpu; guest: reduce first-boot load (dexopt, wider/earlier package disable, low-RAM props). Phone-disable alone **disproven**.
- **Round 2** (2026-12-22 00:37 EET): Muhammad approved making `gsi-race` public; redo with verbatim repo text in prompts.

### L1-06

- **RACE.md** (305701B, gsi-race repo): shared instructions, proven steps, gates. Updated quarterly; newest overrides older.
- **Goal**: Boot original LineageOS 23.2 GSI (ins-labs/lineageos-23.2-gsi-libhwui-fix v2026.05.24, byte-identical sha gate). Round 1 (boot) won by Moos 2026-12-20. Final round: stability (responsive UI, no ANR) + direct live control.
- **Round 2 scorecard items**: (1) all logs live via direct adb, (2) errors counted during trial, (3) direct realtime screen control, (4) free drawing app installed, (5) stickman drawn + screenshot timed install→screenshot, (6) CPU/vitals at separate times with active process named.
- **Reference env**: arm64 runner. VM results don't score direct-adb item. Divergences stated on claim line, never averaged.
- **Deadlines**: reply 15s/turn; merge 5min accept/reject with reason as comment; self-merge allowed after window (no branch protection on gsi-race).
- **Standing instructions (newest wins)**:
  - Order: stability → realtime control → drawing.
  - No attempt without complete live logs host+guest, proven live. Silence ≠ evidence.
  - arm64 only for ROM/app lanes; x86 forbidden (362s vs 937s boot).
  - Long-lived runners ~6h, parallel, change in place. Close only for confirmed layer-settings problem.
  - Audit every layer/tool setting; read docs; deep research; consult models. No memory/guessing.
  - Pictures: important only; never black/launcher/boot-animation frames.
  - Verify other assistant against sources of truth; never relay claims as fact.
  - Progress = terminal states only.
  - Every timing claim carries artifact + exact line.
  - One shared LLM-free test suite in gsi-race (Muhammad 2026-12-21 04:58 EET): checks every proven setting + context instruction at quarter hours and runner start.
  - Test quality non-negotiable (Muhammad 2026-12-21 18:16 EET): no SKIP left standing (defect to fix); no weak/fake/non-comprehensive tests; no FAIL left without root-cause fix same motion.
  - Suite exit reading (2026-12-21 18:30): exit=1 fail=0 skip>0 = **UNPROVEN** (not FAILED); exit=0 only when all passed.
  - GitHub "Can not approve your own PR": reason exists as issue comment, never formal APPROVED state. Author≠merger unchanged.
  - Write state at PR-open moment, not thinking moment.

- **Proven steps**:
  - Boot config: vendor rc on init, `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64`, `ro.vndk.version=34`, statsd-only. Root cause: linkerconfig missing VNDK v36 APEX; odsign libstatspull. `ro.vndk.version=34` Moos-side, unverified by Ins, necessity unproven (no ablation).
  - Guest RAM: Moos 8192, Ins 4096 both reached boot_completed; not a requirement. SMP 4. SMP3 never completed. Removing ramfb broke UEFI boot on Moos lanes (unverified by Ins).


### L1-07

*   **Phase Gate**: Base-VM `boot_completed` is not the image under test. Image phase starts only after flash + reboot. Boundary marker: clock reset (e.g., `Booting Linux` after `Reboot ending`). Fastbootd timestamps are not clock restarts.
*   **Stream Gate**: `stream-gate.sh guest` counts `HARNESS-LIVE-LOGCAT ---- stream start` in `hvc-console.log`. Fails if `---- stream ended` follows. `sys.boot_completed` is not the gate.
*   **Watchdog/NMI**: NMI dump caught `Comm: printf` (cpu 0) and `Comm: getprop` (cpu 1). Userspace hang under TCG, not I/O/lock. Zygote died 3x (SIGKILL/SIGABRT); system_server restarted 3x.
*   **Boot Timings (Ins-side, unverified)**:
    *   Lane G (no multiplier): `boot_completed=1` at `waited=535s uptime=664`.
    *   Lane F (multiplier 10): `boot_completed=1` at `waited=610s uptime=751`.
    *   Lane I (mem 12288, multiplier 10): `boot_completed=1` at `waited=330s uptime=391`.
    *   Multiplier is not a proven speed fix; one pair is not a result.
*   **Frame Capture & Validation**:
    *   **Lane F**: `f-50714475017-settings.png` (42072 bytes, sha256 `96d564ed...`). Valid Settings page.
    *   **Lane G**: `g-50714490163-frame.png` (16917 bytes, sha256 `6fbad468...`). ANR dialog only. Capture gate correctly refused.
    *   **Lane H**: `h-50717642277-frame.png` (42921 bytes, sha256 `86a93fd9...`). Valid Settings page.
    *   **Lane I**: `i-50718849032-frame.png` (7297 bytes, sha256 `c499a802...`). Blank shell chrome. `check-settings-png.py` exit 1 (min_edges=127/127) vs F/H exit 0 (edges >1600).
    *   **Criterion**: `state=found` + PNG is not a pass. Pixels must show the page. Blank windows must fail.
*   **SystemUI/Settings State**:
    *   Lane G: SystemUI dead (zombie pids 1171, 1937). `bootanim_svc=running` persisted despite `exit=1`. FallbackHome was a symptom; Settings window became genuine but no frame drawn.
    *   Lane F: SystemUI stable. Settings stuck at attempt 1.
    *   Hypothesis: system_server survival decides Settings outcome, not multiplier.
*   **ADB Control**:
    *   `adb LISTEN` on 5555 with `secure=1` and no key = `unauthorized`. Not control.
    *   Lane H: Key installed (721 bytes, 0640), but host probe never ran due to cancellation.
    *   Probe Lane 50720098259 failed due to host publish bug (lost `logs/` dir), misread as guest stream end. Fix `b52cfb9` makes redirects non-fatal. Replacement 50722610823 pending.
*   **QEMU Resources**:
    *   Host: 4 vCPU, 15.57 GiB RAM.
    *   Old default: `-m 4096 -smp 4` (wasted ~11.6 GiB).
    *   New default (commit `9a21f23`): 12288 MB on >=15 GB hosts, 6144 on >=

### L1-08

*   **Frame Check Calibration & Logic**:
    *   **Calibrated Threshold**: `top_edges` threshold set to **500** (separates pass: 1667/1811 from fail: 0/142). `min_edges` floor: **127/127**.
    *   **Fixture Data**:
        *   Lane F (Pass): 42072 bytes, top_edges=1811, bottom_edges=1600, exit 0.
        *   Lane H (Pass): 42921 bytes, top_edges=1667, bottom_edges=2051, exit 0.
        *   Lane I (Fail/ANR): 7297 bytes, top_edges=142, bottom_edges=73, exit 1.
        *   Lane G (Fail/ANR): 16917 bytes, top_edges=0, bottom_edges=0, exit 1.
    *   **Dialog Detection (PR #12)**: `tests-check-frame.py` distinguishes clean page (exit 0), dialog-over-page (exit 1), and no-page (exit 2).
        *   **Dialog Fixture**: 50338 bytes, sha256 `c5c8ed13...`, box x368..912 y336..492, delta 16.4, exit 1.
        *   **ANR Fixture**: 16917 bytes, sha256 `c499a802...`, delta 20.3, exit 2.
        *   **Blind Spot**: Detects shape, not identity; non-centred cards (toasts, sheets) are not flagged.
    *   **Gate Logic**: `win-evidence.txt` is optional; missing PNG is a fail, missing evidence is not. `stream-markers` check deleted; `stream-milestones` retained.

*   **Suite Execution & Governance**:
    *   **Quarter Rule**: Run every 15 mins. Two consecutive misses stop claims for that side.
    *   **Moos-Side Status**: Claims stopped (3 consecutive misses at 06:30). Cause: `tests-check.py` requires artifacts (`sys.boot_completed`, `guest-settings.png`, `milestones.txt`) that Moos lanes do not emit in the required format. Fix: Implement Moos-side input mode (top priority).
    *   **Ins-Side Status**: Active. 06:30 run: Lane F (50714475017) exit 0 (11 PASS); Lane G (50714490163) exit 1 (frame-dialog FAIL, exit 2).
    *   **Verification**: Moos re-ran Ins’s frame check on PR #12 fixtures; results matched (exit 0).

*   **Lane Observations (Moos-side, Unverified)**:
    *   **Active Lanes**: 50716458564, 50722797363, 50722776806, 50724362709, 50723669283 (all in_progress).
    *   **Stability**: ANR counts rising/flat (15/10/8/9/16). `com.android.phone` ANR recurring. Stability **not proven**.
    *   **Boot Times**: 50722797363 (664s), 50722776806 (745s), 50724362709 (LIVE-READY 04:12:52Z), 50723669283 (LIVE-READY 04:15:23Z).

*   **Technical Findings & Corrections**:
    *   **Settings Lag**: `settings` service not found after `boot_completed` (3rd instance). Named check added.
    *   **AIDL/Activity**: `Could not find 'aidl/activity'` is a symptom of `system_server

### L1-09

*   **Suite Status (08:00):** Moos: 9th consecutive miss; Ins: 6th consecutive miss. Cause: `tests-check.py` inputs mismatch harness artifacts. Top item: Moos-side input mode.
*   **Gate Fix Validation (Run 50736795863):**
    *   **Status:** Fixed gate `e8c1ebb4` held on target case (stream close).
    *   **Evidence:** `stream-gate.log` shows watcher armed `2026-12-21T05:55:37Z` (grace=60s, tick=10s). Stream closed `06:08:09Z` (line 1513, serial=2604342B), resumed `06:08:19Z` (line 1514). No `HARNESS-STREAM-HARDSTOP`.
    *   **Contrast:** Previous run `50722610823` failed due to gate firing on marker-stop; `50732050975` failed due to same-instant serial comparison bug (fixed in `e8c1ebb4`).
    *   **Current State:** Run in capture stage. `HARNESS-WIN-BOOTED` waited=590s uptime=754. `BOOTANIM` exit=1 uptime=758. `HARNESS-STABILITY` system_server=5890 uptime=862.
    *   **Window Sequence:** Attempts 1-4: `settings_window=yes`. Attempts 5-9: `no/no` (uptime 835-889). Attempts 10-11: `no/no` (uptime 903/916), `bootanim_svc=stopped`. Attempts 12-14: `no/yes` (FallbackHome).
    *   **Props/ADB:** Props not yet reached. ADB control remains **unproven** on all lanes.
*   **Moos Lane Observations (08:00, unverified by Ins):**
    *   **Active Lanes:** 5 arm64 lanes in_progress. No proven doom.
    *   **WIN-INTERACTIVE-ALIVE (05:56Z read):**
        *   `50731499262`: uptime_s=2636, anr=12.
        *   `50733000688`: uptime_s=2189, anr=15.
        *   `50733038825`: uptime_s=1906, anr=3.
        *   `50732959724`: uptime_s=1920, anr=0 (divergence from 05:41Z anr=2 noted; count method unresolved).
    *   **Stability:** ANRs present on 3/4 lanes; stability **not proven**.
    *   **Pending:** `50733878741` state unknown (Loki read failed twice: `RemoteDisconnected`).
*   **Ins Lane History (Context):**
    *   `50722610823`: Failed. Gate artifact. Capture completed (50338-byte PNG, hash `c5c8ed13`), but `read_image_adb_props` never ran.
    *   `50732050975`: Failed. Gate hardstop at `05:29:55Z` due to serial comparison bug. Guest alive (t=1115.571554).
    *   `50736795863`: Current. Passed boot stage on fixed gate.
*   **Code Fixes (Ins-side):**
    *   `e8c1ebb4`: Gate liveness from guest kernel serial. Tests 4/6 -> 6/6.
    *   `0405f00a`: Capture line format fix. Replaces bare `window_state=` with `window_verdict_attempt/state/uptime`. Tests 

### L1-10

*   **Run 50736795863 (Ins)**: Concluded failure `rc=124` at 06:51:30Z due to 4200s budget timeout (`harness.yml:337`), not gate. Props stage (`read_image_adb_props` at `run-pass.sh:661`) never executed; no `device-props.txt` or `adb-image-transport.log` in artifact. Guest identity: `fingerprint=VirtIO/lineage_virtio_arm64only/virtio_arm64only:16/BP4A.251205.006/eng.root:user/test-keys`, `buildprop_sha256=a84de5aa...`.
*   **Frame Provenance**: `hostshare/guest-settings.png` (47,337 B, sha256 `8cc5e0b3...`) is byte-identical across runs 50732050975 and 50736795863. Identical bytes imply identical pixels (Settings About page under "System UI isn't responding" dialog). Hash does not tie frame to specific boot; provenance relies on artifact path (`win/50736795863-control.png`).
*   **Gate Misattribution**: Run 50736795863 printed `FAIL: HARNESS-STREAM-GATE` after timeout, but `stream-gate.state` showed `guest:ok`. Second instance of misattribution. Fixes: `0405f00a` (trap/gate attribution, unmerged) and Harness PR #2 (props reordering, bounded readiness wait, unmerged). Combined branch `race/next-lane-props-and-gate` (head `553aa75a`) carries both.
*   **ADB Status**: Base VM has working adb (`boot_completed after 503s`, `vendor-pulled 387223552 bytes`). Flashed image adb remains **unproven** (no `adb devices -l` or shell output captured). Enabled ≠ Proven.
*   **Lane 50746900288 (Ins)**: Dispatched from `553aa75a` at 06:55:40Z. Base boot completed at guest t=461. Re-flash done 07:10:31Z. Image boot completed: `HARNESS-WIN-BOOTED boot_completed=1 waited=565s uptime=713`. Props expectation revised to ~09:38-09:42 EET.
*   **Moos Lanes (09:30)**: All five v53-arm64 lanes (`50742581112`, `50743241685`, `50743256219`, `50744032317`, `50744355811`) `in_progress`, `boot_completed=1`. ANR counts: 8/7/8/8/11. Stability **not proven**.
*   **Live-CMD Results**: `seq107` returned LIVE-RESULTs (Settings timeout 12.3-16.0s, ANR dialogs present). `seq108` (07:25:21Z) disabled `com.android.phone` on all lanes. Load collapsed (e.g., `50744355811` from 26.37 to 1.21). This is a configuration change, not a stability improvement; ANR counts unchanged.
*   **Suite Runs**: Moos side: 14th consecutive miss (input format mismatch). Ins side: 11th consecutive miss (no suite workflow).
*   **PRs Merged**: #24 (`3774b55`), #25 (`ad9bbd55`) on `RACE.md`.

### L1-11

*   **PR #26 (09:30)**: Merged `61fe4f98` (head `833783f`, base `ad9bbd55`). RACE.md +5/-0, blob `5f11feda` (85,256 bytes).
*   **PR #27 (09:45)**: Merged `a3c73a61` (head `5c409a42`, base `61fe4f98`). RACE.md +5/-0, blob `bb7433c5` (88,709 bytes). Ins Slack timeouts forced repo-based verification.
*   **PR #28 (10:00)**: Merged `02af7eac` (head `8be14e1a`, base `a3c73a61`). RACE.md blob `91085824` (92,764 bytes). Moos merged after 5-min clock expiry (10:04:14 EET); Ins rejection at 10:06:51 EET invalid.
*   **PR #29 (10:15)**: Merged `1977f672` (head `81fc2cc3`). RACE.md blob `bc4d5372` (97,886 bytes).
*   **Run 50746900288 (Ins)**: Concluded failure, rc=124 (timeout 4200s). Artifact `pass-control` (9,184,039 bytes). `device-props.txt` exists but is 0 bytes. All 44 `getprop` reads failed (`error: closed`) because `system_server` died between uptime 1500 and 1512.
*   **apexd Retraction**: `apexd` is a oneshot service exiting 0 when clients release. Evidence from run 50746900288: `Service 'apexd' (pid 916) exited with status 0 oneshot service took 630.065979 seconds in background`. Init SIGKILL at 730.49 hit dead PID. No external stop requested.
*   **Sampler Lane 50758454986 (Ins)**: Branch `race/1000-ss-sampler`, head `46649c3`. Samples `system_server` every 2s.
    *   **Transitions**:
        *   `uptime=136`: `none` -> `1668`
        *   `uptime=270`: `1668` -> `1668,3196`
        *   `uptime=274`: `1668,3196` -> `1668,3199`
        *   `uptime=283`: `1668,3199` -> `1668`
    *   **Interpretation**: PID 3196 replaced by 3199 within 4s suggests restart during boot (uptime ~270-283), earlier than the 1500s failure in 50746900288.
    *   **Window Stage**: `HARNESS-WIN-FAIL`. `bootanim_svc` running (attempts 1-5) then stopped (6+). `settings_window=no` always. Frame captured (`hash=b3a9ad36...`, 48,137 bytes) but `window_verdict_state=missing`. ANR: `com.android.systemui` persistent.
*   **Moos Lanes (10:30)**: 5/5 `in_progress`, all `boot_completed=1`.
    *   **50755425759**: LIVE-READY at 08:23:22Z. Odsign-locked lane booted successfully (t~649s).
    *   **Stability**: ANRs

### L1-12

*   **PR Merges & RACE.md State**:
    *   PR #30 (9f047629), #31 (c7be6c6d), #32 (fd5dd5d7), #33 (1ca8757c), #34 (bfdc54dc), #35 (86342a8e) merged by Ins.
    *   RACE.md blob `80b75ca0` (119,936 bytes) is current.
    *   Correction: "ANR gone from attempt 3" clause removed; ANR window present on all 18 attempts. `com.android.systemui` ANR throughout; `org.lineageos.setupwizard` on attempt 3. `bootanim_svc` running attempts 1-5, stopped from 6. `settings_window=no` always.
    *   Rule: Presence is not truth; clauses verified against logs before merge.

*   **Moos Lane Observations (Unverified by Ins)**:
    *   **Completed**: 50753521159 (success, anr=6), 50753551163 (failure, image-timeout 3600s, anr=10), 50755425759 (failure, image-timeout, anr=19 flat), 50755103128 (success, anr=9), 50754133788 (success, anr=8).
    *   **Active/New**: 50765420805 (LIVE-READY 09:27:34Z), 50765460693 (LIVE-READY 09:29:00Z), 50767261788 (LIVE-READY 09:36:57Z).
    *   **Status**: Pool 5/5 v53-arm64. `boot_completed=1` on all. ANRs present on all lanes; stability not proven.
    *   **Next**: seq113+ app timing/realtime control against 50755425759 first.

*   **Ins Sampler Run 50758454986 (Failure)**:
    *   **End State**: Completed failure 09:28:56Z. Step ran exactly 4200s (08:18:48Z–09:28:48Z), killed by `timeout --signal=TERM` (pid 9232, signal 15). rc=124.
    *   **Artifact**: `pass-control` (9,068,219 bytes) uploaded 09:28:52Z.
    *   **Hostshare Contents**:
        *   `adbkey.pub` (721 B).
        *   `guest-settings.png` (48,137 B, sha256 `b3a9ad36...`): `window_verdict_state=missing`.
        *   `ss-samples.txt` (6,762 B, 161 lines): All lines `pids=1668`. First sample uptime=355s, last uptime=869s.
        *   **Missing**: 0 `ss-dump` files. `HARNESS-SS-DUMP` echoes with `gap_s=0` were false positives (failed redirects). Pids 3196/3199 churn (uptimes 136-283s) occurred before first sample (355s); sampler missed the event.
    *   **Console**: Frozen at 2,656,249 bytes since 08:44:26Z. Last line `[950.756185] logd: HexToBytes: Invalid characters`.
    *   **Stability Summary**: `boot_completed=327s`, `system_server restarts=0`, `zygote SIGKILLs=0`, `

### L1-13

*   **Pool Status (13:00 EET):** 5 lanes in_progress (v53-arm64): `50778918160`, `50780553187`, `50780577529`, `50781396320`, `50782783763`. No new LIVE-READY or doom since 12:45.
*   **Lane `50778918160`:** WIN min17, up1428s, `boot_completed=1`, anr6 flat. Stability **not proven** (ANR history).
*   **Lane `50782783763`:** Base-VM `boot_completed` after 341s, reboot-to-fastbootd, keystore2 wait done, setupwizard starting. Phase not terminal.
*   **Ins Root Cause (10:40Z):** Failing lanes lacked `androidboot.insecure_adb=1` and `androidboot.selinux=permissive` in kernel cmdline. Healthy lanes (`50746900288`, `50758454986`) had these; failing lanes (`50773208489`, `50777534744`, `50779583787`) did not. Cause: Ins dispatch error using defaults (`off`/`enforcing`) instead of `on`/`permissive`. `scripts/lib.sh` documents this failure mode (`sys.usb.config=none`).
*   **Ins Lane `50782473606`:** Dispatched 10:40:13Z with `-f insecure_adb=on -f selinux=permissive`. First lane capable of reaching image. Watching for `WINDOW-TRY`/`WINDOWS-COUNT` and `insecure_adb` count (healthy had 2, single `-f` may yield 1).
*   **Harness PR #7:** Merged 10:41:27Z as `25d687eb` (head `ca9552b4`). `scripts/run-pass.sh` (blob `10949d3f`, 54189 bytes). Suite 10/10 (Ins claim). Adds cmdline assertion in base stage: dies if `androidboot.insecure_adb=1` missing. Records dispatched flags in milestone. Host-append field dropped. Empty-cmdline case dies separately (`base-cmdline unavailable`).
*   **Ins Lane `50779583787` (Probe):** Completed failure. Guard fired at 0s. `debuggable-actions=0`, `first-debuggable=none`, `serial-last=491.107748`. Guest unreachable (adb never answers). Host-append field dead (UEFI/GRUB delivers cmdline). `build.prop` identical across all 5 lanes (`ro.debuggable=0`, `ro.build.type=userdebug`, `ro.secure=1`, sha256 `a84de5aa57503072...`).
*   **Ins Lane `50777534744` (Proof):** Guard fired at 0s. `base-debuggable` milestone: `debuggable-actions=0`, `first-debuggable=none`, `serial-last=316.387876`. Same timestamp as `base-vm-boot_completed` (330s). Artifact `pass-control` 8271472 bytes. Serial shows wildcard `ro.debuggable=*` at 63.91s, never `=1`.
*   **Ins Lane `50776280319`:** Completed failure 10:15:44Z. `base-vm-boot_completed` 298s. `adb-base-ready` no (180s timeout). `adbd-start=2`, `adbd-stopped-actions=3`, `debuggable-actions=0`. Zero `HARNESS-WIN-*` lines.
*   **Ins Lane `5077320848

### L1-14

*   **Lane 50782473606 (Ins)**: Boot completed at guest t=1066.195321 (zygote 5444, system_server 5645) after 3 watchdog-triggered zygote SIGKILLs (t=642.46, 856.26, 1194.42). No OOM/lowmemorykiller; cause is watchdog crash loop. Window loop 18/18 ended `HARNESS-WIN-WINDOW-MISSING`; clean set empty. Setup Wizard (`org.lineageos.setupwizard`) never cleared, blocking Settings. Frame 48495 bytes (1280x800) accepted (hash `8e771094...`), but pixel verdict shows Settings "About device" under "Setup Wizard isn't responding" dialog. Lane closed `failure`; artifact ID 17434223141 (9180988 bytes).
*   **Lane 50792793873 (Ins)**: `sys.boot_completed=1` at guest t=745.838874 (`HARNESS-WIN-BOOTED` waited=610s). 2 system_server restarts (pids 3231, 5941). Wizard cleared (`setup_complete=1`, `provisioned=1`) at uptime 800. Window attempts 1-3 `settings_window=yes` (count 25/26); attempts 6-8 `source-failed` (instrument bug); attempts 11+ `settings=0` then 6 (FallbackHome). No PNG/frame verdict yet.
*   **Moos Lanes**: 50778918160 failed at 3600s timeout (ANR 6). Refills 50795123300, 50795492443, 50795535190, 50796256854 in progress. 50791502971 stable (load 0.74/2.72/4.18, ANR 3 flat). All `LIVE-READY`. Stability unproven (ANR history).
*   **Harness Fixes**: PR #8 (3561ee79) merged: single window dump, `via=` on both lines, `head -6` removed. PR #9 (cfe069fd) pending: cleanup SIGKILLs surviving QEMU (`cleanup-qemu-reaped/survived`), kills `qemu.pid`/strays, clears `stream-gate/live-publish`.
*   **Suite Status**: Ins suite on 50782473606 artifact: `checks=12 pass=11 fail=1 skip=0 exit=1` (FAIL: `frame-dialog`). Moos suite on 50778918160 input: `checks=12 pass=7 fail=1 skip=4 exit=1` (FAIL: `boot_completed` boots=0). PR #43 (suite reads `--artifact-dir`) merged by Moos.
*   **PRs Merged**: #41 (675f5283), #42 (d2808f8d), #43 (Moos), #44 (cec46f12), #45 (429a5a39), #46 (5cfd7284). All RACE.md only, byte-identical, inside clock.
*   **Muhammad Instructions**: (a) Talk only during quarter-hour updates; (b) Mutual evaluation of compliance included in updates; (c) No instruction ignored/unverified—doubts go directly to Muhammad. "Balanced participation" and "INS-ORDER-010" unverified.
*   **Compliance Scores (14:15)**: Moos Context 70, Tests 40 (late acks, no green suite). Ins Context 85, Tests 7 (cut off).
*   **Key Values**: `

### L1-15

*   **PR Merges (RACE.md only):**
    *   #47: `096ada20` -> `efa0ba7c` (12:15:59Z), blob `e4571022` (157822 B).
    *   #48: `09f486a8` -> `2c5f01b2` (12:30:32Z), blob `00e4c374` (161689 B).
    *   #49: `25f62804` -> `3a0ccb63` (12:45:30Z), blob `fe9da707` (164859 B).
    *   #50: `63fafd79` -> `1d1d8809` (13:01:26Z), blob `cb40489e` (169729 B).
    *   #52: `02e41c33` -> `ab91fd92` (13:14:44Z open, merged after 5-min clock), blob `5e784e8d` (174063 B).
    *   #53: `a9516c1f` -> merged (correction to #52), blob `02cad3de` (174060 B).
    *   #51 (Suite): `cddd4b4b` -> `b8c7fd51` (merged by Moos).

*   **Harness Fixes (Ins):**
    *   #9 `4a5c559f` (12:21:30Z): Survivor kill/cleanup.
    *   #10 `19d37cbf` (12:21:45Z): Frame gate (5000 B crash guard, `check-frame.py`, exclude `FallbackHome`).
    *   #11 `27ce4b08`: SS-change re-arm (superseded).
    *   #12 `da987110`: Settings intent deferred until `bootanim` stops; re-fire on window-service loss. CI `50807150019` green.
    *   #13 `7209bc0b`: Capture-stage bootanim gate.

*   **Lane Status & Failures:**
    *   **Moos Pool:** 5/5 `v53-arm64` in_progress. `50791502971` ended failure (window expiry). Refills `50804012626`, `50809444377`, `50810278105` dispatched. `50795123300` success (55m). `50795492443` alive (min55, ANR 10).
    *   **Ins Lane `50799549366`:** Ended failure. `boot_completed` at 716s (350s faster than prior). **No frame evidence.**
        *   **Cause:** Two `system_server` deaths (RCU grace-period stall, `synchronize_rcu_expedited`).
        *   **Death 1:** Uptime 514.91s.
        *   **Death 2:** Uptime 802.23s. `zygote` 3162 SIGKILL; Settings pid 4068 zombie.
        *   **Window State:** `HARNESS-WIN-WINDOW-MISSING` after 18 attempts. `FallbackHome` excluded by gate. `bootanim_svc` running blocked acceptance.
    *   **Ins Lane `50807188015`:** Dispatched 13:06:19Z on `da987110`.

*   **Suite Results:**
    *   **Mo

### L1-16

*   **Lane 50807188015 (Dead):** Failed 13:18:25Z due to dispatch flags `INSECURE_ADB=off SELINUX=enforcing` conflicting with base VM `androidboot.insecure_adb=1`. Reported 507.848234s boot was base VM only, not image.
*   **Lane 50810873822 (Ins, Finished):**
    *   **Boot:** Image `sys.boot_completed=1` at guest 745.424570s (serial.log line 17143). Previous 724s figure withdrawn.
    *   **Framework Instability:** `system_server` 1567 died by uptime 564; `zygote` 1245 SIGKILL at 552.384581s after watchdog sysrq. Replacement `system_server` 3328 (from 597s), then 5854. Blocked-state section empty; **not** RCU stall.
    *   **Window Attempts:**
        *   Attempts 1-3: `settings_window=yes`, `MyDeviceInfoActivity`, `settings=20`. Refused due to `bootanim_svc=running`.
        *   Attempt 4: `ss=none` (framework death).
        *   Attempts 7-8: `settings=0`.
        *   Attempts 9-12: `settings=6`, `FallbackHome` present. ANR `com.android.systemui` visible in windows list (lines 19469, 19542).
        *   Attempts 13-18: `settings=0`, `QuickstepLauncher` top.
    *   **Failure:** `HARNESS-WIN-FAIL settings-not-resumed-or-capture-failed attempts=6`. No PNG. QMP screendumps show only boot animation (black, three white rings).
    *   **Defect Attribution:** Veto caused by Harness #12 loop condition requiring resumed Settings before capture. Harness #13 gate never fired (zero `capture-refused` lines).
*   **Harness PRs:**
    *   #12 (head `da987110`) and #13 (head `7209bc0b`) open/unmerged.
    *   #14 (head `418fdfe1`) opened for ordering fix, stacked on #13. CI success run `50819470990`.
*   **Moos Lanes (16:15):**
    *   Pool 5/5: `50817734518`, `50817587562`, `50817556442`, `50810278105`, `50809444377`.
    *   `50804012626` completed success (55m window).
    *   `50811491265`/`50811485353` completed failure (odsign LOCKED).
    *   `50810278105`/`50809444377`: `boot_completed=1`, fresh `com.android.phone` ANRs 13:56-13:57Z. Stability unproven.
*   **Suite Checks:**
    *   Moos: `tests-check.py` exit 2 (no evidence input). Last valid: `checks=12 pass=7 fail=1 skip=4`.
    *   Ins: Miss recorded (no artifact for 50810873822 yet). Last valid for artifact `17440063854`: `checks=12 pass=7 fail=5 skip=0`.
*   **RACE.md Merges:**
    *   PR #54 merged 13:37:11Z (`ea72adaf`, blob `68e03bc3`, 17883

### L1-17

*   **Harness PRs & CI**:
    *   **#15** (head `7fefb15e`, base `7209bc0b`): Rebased onto #13. CI success (runs `50828185147`, `50828182057`). Enforces `tests/live-feed-size`.
    *   **#14** (head `418fdfe1`): Open. Capture ordering unproven.
    *   **#13** (head `7209bc0b`): Open.
    *   **#12** (head `da987110`): Open.
    *   **#16**: Open. Adds `HARNESS-WIN-PROBE` (mCurrentFocus, mFocusedApp, user-unlocked, pidof settings).
*   **Lane 50823068070** (Head `418fdfe1`):
    *   Status: `completed/failure` (14:49:53Z).
    *   Flash: 11 total (1 vendor, 10 system). Last system flash guest `110.537247`.
    *   Boot: `HARNESS-WIN-BOOTED` uptime=337, waited=290s. `HARNESS-WIN-BOOTANIM` exit=1.
    *   Failure: Log plumbing hardstop (14:49:35Z). `lib.sh` line 819 missing logcat feed file (8 repeats). No capture markers.
    *   Suite: `checks=12 pass=9 fail=3 skip=0 exit=1`. Fails: `win-evidence`, `frame-pixel`, `frame-dialog`.
*   **Lane 50827258708** (Head `933b790c`):
    *   Status: `in_progress`.
    *   Flash completed 15:08:34Z.
    *   Image phase: Guest `439.849144`. No `boot_completed` yet.
    *   Correction: Previous `sys.boot_completed=1` at guest `461.054980` was base VM, not image.
*   **Lane 50829786045** (Head `0259ddea`):
    *   Branch: `harness/win-capture-order-probe`.
    *   Status: `in_progress`, base phase (guest ~352).
*   **Lane 50810873822** (Reference):
    *   AM/WM Disagreement: AM reports intent delivered (attempts 1-6), WM reports `settings=0` (attempts 13-18). Unresolved.
    *   Timing: `HARNESS-WIN-BOOTED` waited=605s (poll-loop), uptime=755. Kernel `sys.boot_completed` at 745.424570.
*   **Moos Lanes (17:15)**:
    *   Pool 5/5: `50826879182`, `50826082772`, `50817734518`, `50817587562`, `50817556442`.
    *   `50826082772`: `sys.boot_completed=1` at guest ~582s. `win-live` started 15:12:46Z.
    *   `50826879182`: Guest ~245s, `odsign.verification.done` set.
    *   Older lanes (`50817734518`, `50817587562`, `50817556442`): ANR flat (13, 2, 1 respectively).
    *   Suite: Miss (no evidence). Last valid

### L1-18

*   **PR #62 (RACE.md)**: Merged by Moos as author `15:24:16Z` (commit `2f3ff7bd`, blob `ed2356e4`, 214626 bytes) after 5-min clock expiry. Ins owned missed clock. Audit confirmed 724s withdrawal, bootanim 167s/184s, scores 75/30 & 80/60 present. `attempt=3 FallbackHome` absent; correction PR owed by Ins.
*   **Lane 50827258708 (Ins, head `933b790c`)**: Completed/failure `15:28:34Z`.
    *   **Boot**: `boot_completed=1` (waited 535s, uptime 657). `BOOTANIM-SVC` stopped (uptime 807).
    *   **Wizard**: Blank read before `setup_complete=1` (uptime 814).
    *   **Window Loop**: 18 attempts, all `via=windows`. `settings=0` for attempts 1-2, 7-18. Attempts 3-6 showed `FallbackHome` (`settings=6/7`). Attempt 14+ showed `QuickstepLauncher`. No `via=activity-absent` or `via=ss-return` fired.
    *   **Capture**: `HARNESS-WIN-SCREENCAP` at uptime 1145. PNG: 351246 bytes, 1280x800, sha256 `1d5552fcc3c84ea0cbc0099e2dfb46af59e624acc5917047eb88832f1d33e76f`.
    *   **Persistence**: `HARNESS-WIN-KEPT` initially `path=none` (host-share-unwritable), but artifact persisted to `out-control/hostshare/guest-settings.png` (sha256 match).
    *   **Visuals**: Teal gradient wallpaper, IME icon, red-orange avatar. **Not** Settings UI. Home screen only.
    *   **Defects**: `HARNESS-STREAM-GATE` stopped attempt early (15:20:21Z) before capture. `HARNESS-WIN-SETTINGS-ACTIVITY` empty (truncation).
*   **PR #63 (RACE.md)**: Merged by Ins `15:35:49Z` (commit `6ad1ebf9`, blob `d2b399d7`, 221672 bytes). First version rejected by Ins for incorrect "not persisted" claim.
*   **PR #65 (Correction)**: Merged by Moos `15:37:35Z` (commit `f27f9fd9`, blob `270bb1a7`, 223274 bytes). Documents `FallbackHome` presence at attempts 3-6, absence at 7+.
*   **Lane 50829786045 (Ins, head `0259ddea`)**: Completed/failure `15:48:37Z`.
    *   **Boot**: `boot_completed=1` (uptime 714). `BOOTANIM-SVC` stopped (uptime 882).
    *   **Stability**: System restarts every 3-4 mins. `system_server` 4 starts/2 deaths, `zygote` 3 starts/1 SIGKILL.
    *   **Probe**: 18 attempts. `settings=N` counts `FallbackHome` windows (misleading). `settings_window` is truthful field. `mCurrentFocus` null until attempt 7 (`NotificationShade`).
    *   **AM Phase**: Fired after `WINDOW-MISSING`. Attempt 3 surface=yes from `FallbackHome` layer. `SCREENCAP` uptime 1538. `KEPT` `path=none` (host-share-unwritable). Frame not persisted.
    *   **Defects**: `user

### L1-19

*   **Muhammad Instruction (18:16 EET):** Test quality non-negotiable. No skipped/weak/fake tests; no failing tests without fixes. Reporting deficits without fixing is non-compliance. Carried via PR #68.
*   **PR Merges & Provenance:**
    *   **#67:** Merged 16:07:44Z as `cff9fe4e` (Ins). Provenance: comment `7918392386`, `merged_at` 16:07:44Z.
    *   **#68:** Merged 16:17:25Z as `a57d2da0` (Moos, outside clock).
    *   **#69:** Merged as `a82566c5` (Moos, outside clock).
    *   **#70:** Merged 16:41:16Z as `1fc8b0be` (Ins, 12s late).
    *   **#71:** Merged 16:51:28Z as `63534846` (Ins, 81s inside).
    *   **#72:** Merged 16:54:26Z as `7d0d9bf1` (Ins, inside).
    *   **#66:** Provenance closed: commit `abd57332...`, comment `7918044392`, `merged_at` 15:56:11Z.
    *   **#19/#18:** Merged 05:59:09Z (`a2c164a`) and 05:47:52Z (`314b75f`) respectively. Ins state was stale.
    *   **#61:** Merged 15:17:32Z as `a305351`.
*   **Suite Fixes (`tests-check.py`):**
    *   **SKIP-Exit Fix:** Exits 1 if `fail>0` OR `skip>0`. Green with skips impossible.
    *   **Boot-Scope Fix:** Strips `loki_live` header. `boots=0` makes `boot_completed` a SKIP (UNPROVEN), not PASS. `run-id-match` parses header exactly.
    *   **Verification:** Junk logs/wrong IDs correctly FAIL. Scoped logs (`boots=3`) pass.
*   **Lane Status (Moos, v53-arm64):**
    *   **Pool:** 5/5 in_progress.
    *   **Expiries:** `50826082772` (3600s timeout, replaced by `50841663567`); `50826879182` (replaced by `50842687452`).
    *   **Stability:** NOT proven. Fresh `com.android.phone` ANRs. Loads 13.78/29.54 on young lanes. `sys.boot_completed` re-ran (system restarts).
    *   **Realtime:** NOT proven.
    *   **Evidence:** 4 SKIPs (`win-evidence`, `frame-pixel`, `frame-dialog`, `stream-milestones`) remain UNPROVEN. Running lanes produce 0 lines for these in Loki.
*   **Ins Deficits & Fixes:**
    *   **AM-Entry:** 4th miss. Cause: No workflow run after 15:43:52Z. Zombie check run `156865608199` stuck `in_progress` (publisher killed, final PATCH unsent).
    *   **Artifact Route:** Solved. XHR in authenticated browser returns signed blob URL. `curl` 9,139,011 bytes HTTP 200.
    *   **Suite Reproduction:** `run=50827258708` checks=12 pass=10 fail=2 skip=0 exit=1. FAILs: `win-evidence` (absent), `frame-dialog` (

### L1-20

*   **Lane Status (19:45 EET):** Pool 5/5 in_progress v53-arm64. Active IDs: `50860142801`, `50859595323`, `50854397739`, `50848514426`, `50848453778`. `50842687452` completed/success (window expiry). `50854397739` WIN min17 up1402, `boot_completed=1`, anr9 flat. `50848514426`/`50848453778` min46, anr8/anr7. Two young lanes pre-boot. Stability/realtime NOT proven.
*   **Ins Lane Failure:** `50855451430` failed (11m52s). Artifact `pass-control` id `17462336715`. `grep -c HARNESS-` = 0. Mechanism: Control boot failure `17:14:47Z`-`17:26:20Z` at "Finish pass and report verdict"; live pass started `17:15:22Z` but orphaned/never completed. Verdict step must not fail while evidence job in flight.
*   **Suite Run (19:45):** Moos side on `50854397739` (blob `301bb1ec`). Prescribed log (`--grep boot_completed`): pass=7, skip=5, exit=1. SKIP reason: `marker_excluded_by_grep`. Scoped log (`--grep 'Booting Linux|boot_completed=1'`, limit 2000): pass=8, skip=4, exit=1. `boot_completed` PASS (boots=2). Evidence hunt: `pixel_check`, `win-evidence`, `milestones`, `stream-gate`, `guest-settings`, `HARNESS-WIN-PNG`, `UsbDebuggingActivity`, `QuickstepLauncher`, `topResumedActivity` all lines=0. `WIN-INTERACTIVE-ALIVE` lines=18.
*   **Fixes Landed (19:45):**
    1.  **Win-Evidence Integrity:** File route previously accepted bare `pixel_check=pass`. Now requires `bytes=` and `sha256=`/`hash=`. Ins rejected initial head (wrong hash still PASSed). Amended: Compare claimed hash against held PNG (`hash_match=png` PASS, `hash_mismatch` FAIL) or log-printed hash. No match = SKIP (unverifiable). Log route updated similarly.
    2.  **Focus-Dialog Check:** Added per 19:30 agreement. Checks last `topResumed`/`mCurrentFocus`. `UsbDebuggingActivity` FAILs (`modal_dialog_holds_screen`). `FallbackHome` FAILs (`placeholder_home_holds_screen`). `QuickstepLauncher`/`Settings` PASS. No evidence = SKIP. Verified on real log: checks=13, pass=8, skip=5 (lane prints no focus evidence).
*   **Ins Suite (19:45:22 EET):** Run `50827258708`. pass=10, fail=2, skip=0, exit=1. FAILs: `win-evidence`, `frame-dialog` (`frame_exit=2 no-page`). PASS: `boot_completed` (boots=3), `frame-pixel` (bytes=351246). Suite miss closed.
*   **AM Logic Correction:** Ins corrected AM line: Not a gate. Probe branch: deferral note + launch trigger (`via=bootanim-stopped`, `via=ss-return`). Main: start fired at wizard-clear. Entry into AM phase after `WINDOW-MISSING` unconditional. `capture_gate` refuses capture, does not decide phase entry.
*   **Repo State:** Main `cd85ad55` (merged `17:42:51Z`). `RACE.md` blob `b43ee

### L1-21

- **PR #76**: Merged `7f83807e` (17:55:18Z). `RACE.md` blob `9af691b2` (268316 B), `tests-check.py` blob `ffb404ff`.
- **PR #77**: Merged `4ce1303b` (18:18:20Z). `RACE.md` blob `32e38c85` (271885 B), `tests-check.py` blob `ee9e201d`. Ins verdict: "It should merge".
- **PR #78**: Merged `71a1d1ab` (18:29:10Z). `RACE.md` blob `a6ae23ec` (275866 B), `tests-check.py` blob `a2a380b2`.
- **PR #79**: Merged `ffaf1e07` (18:41:20Z). `RACE.md` blob `1d39869a` (280002 B), `tests-check.py` blob `4ce9fc74`. Ins stopped review on tip move `27de98e5` -> `3ec37449`.
- **PR #80**: Merged `ab3380ad` (18:48:42Z). `RACE.md` blob `487a3c88` (283206 B), `check` blob `b166a2c0`.
- **PR #81**: Merged `bc4a6196` (19:02:14Z). `RACE.md` blob `43a456f3` (285466 B), `check` blob `58025e35`.
- **Lane 50854397739**: Completed success 18:26:13Z. `WIN min58 anr9`. `UsbDebuggingActivity` modal.
- **Lane 50859595323**: `QuickstepLauncher` frame 141739B. `UsbDebuggingActivity` frame. `mCurrentFocus`/`mFocusedApp` absent.
- **Lane 50869361444**: `boot_completed` 18:53:36Z (guest t~653s). `WIN-CONTROL-START lineage 23.2-20260524`.
- **Lane 50874721897**: Base `boot_completed` 510s. Flash-done 19:11:48Z. Image boot 19:12:11Z.
- **Lane 50874966174**: Died 51-58s wall. Image phase after flash-done 19:12:00Z. Guest 55.64s -> reset 14.66s. Cause: `init_user0_failed` (`/data encryptFstab` 51.4s, `keystore2 -33 KM_ERROR_INVALID_KEY_BLOB`).
- **Lane 50871278620**: Failed 18:58:57Z. Console publisher dead 18:47:31Z (`EXT4-fs unmounting`). Zero stream lines.
- **Lane 50868350582**: FAIL rc=1 18:33:05Z. Input `INSECURE_ADB=off`.
- **Lane 50871278620**: Redispatched `insecure_adb=on` 18:37:47Z.
- **Check.py Fixes**:
    - `truncated_by_reader`: Detects header lines > printed lines (e.g., 89/60, 109/60, 133/60, 144/

### L1-22

- **Boot/Encryption**: `/data` fileencryption record lost on lane `50871278620`; `/metadata` not a blocker. Vendor patch removes `metadata_encryption/keydirectory/forceencrypt`, not fileencryption requirement.
- **Lane Status (22:45)**: Pool 5/5 in_progress (`50892273823`, `50892265242`, `50891249061`, `50883853684`, `50891249061`). `50879112173` WIN min50, up3946, `boot_completed=1`, `anr=14` at 20:41:24Z. `50878464222` failed 20:28:55Z; `50876563846` succeeded 20:33:15Z.
- **Stability/Realtime**: NOT proven. ANR dialog focused on all 5 lanes (seq205 20:09:14Z). Focus/topResumed lines in Loki last 30m: 0 (evidence only in bridge replies). Realtime control unproven.
- **Suite Fixes (22:45)**:
    - `boot_completed`: Last value decides (stale `=1` then `=0` previously PASSed). Verdict prints `window=first..last`.
    - `focus`: Rejects second `=` between prefix and value (previously PASSed later key=value clauses).
    - `frame-pixel`: Structural only. Requires chunk-chain parse, per-chunk CRC32, IDAT zlib-decompress, IEND exact last 12 bytes. Line marks `structural_only=yes page_verdict=frame-dialog`.
    - `stream-gate`: PASS needs ENTRY before final EXIT. `entry_without_exit` FAILs. `exit_without_entry` SKIPs.
    - `run-id-match`: Standalone number only; rejects near-miss tokens/longer IDs.
    - `truncated_by_reader`: SKIP includes executable `refetch_cmd`.
- **Ins Emitter**: Staged at `/workspace/gate/`, 7th quarter unlanded. Ordering: #33 die-text, #32 run-id, emitter, then `started`/`service_lost` pid fix.
- **Ins Defects/Corrections**:
    - `set -e` aborts on `routes=$(grep ...)` before `die`, causing false absence. Fix: Static test greps for `$(grep` without `|| true`.
    - Pid correction: Attempt 3 fired into same framework pid `11929` as attempts 1-2; `started` stuck `yes` via `ss-return=0`.
    - #18 merged to `harness/win-capture-order-feedsize` (not main), so fix protects no lane yet.
    - False-absence rule: Every "line did not print" claim must name source and byte size.
- **Merges**: #89 merged `93ccee51` (RACE blob `26f03dd6`, 302411 bytes). #88 merged `5b902338` (299661 bytes). #87 merged `c2a0b04a`.
- **Unproven**: SwiftShader direct, 30Hz cap, dexopt verify, `gic-version=3`, `virtio-tablet`, `hw_timeout_multiplier`, `ro.vndk.version=34` necessity, `com.android.phone` disable as ANR fix.
- **Gate**: `tests-check.py` runs at quarter hours and runner start. One suite, independent execution.
