# Retry record — groq / openai/gpt-oss-120b (NO PLAN — honest failure record)

Route: Groq API (custom.groq, browser UA), retry 2026-12-22, Muhammad order 01:50 EET.
Links given to the model (root only): https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race
Method: one growing conversation is impossible under this model's limits (TPM 8000, TPD 200000; history is resent each turn), so the two root bundles (gsi-boot-review-core.txt 120506 chars + gsi-race-core.txt 369125 chars; concatenated 488781 chars) were fed in sequential spaced chunks of <=18500 chars, one extraction-notes request per chunk, then consolidation (L2) groups of 3 notes.
Coverage actually fed: ALL 27 of 27 chunks (100% of both bundles) at extraction level; consolidation completed for groups 1-4 of 9 only. Final synthesis was NOT produced: compact final attempt rejected HTTP 429 TPD (used 199247/200000, requested 3697, retry in ~21m at wrap-up). No plan text exists from this retry; the model's extraction + partial consolidation notes are preserved verbatim in the appendix.
Distinctive values check (Moos): frame sha256 9b08219e..., gear sha256 727f0f04..., pid churn 5874->8857->11929, run 50829786045, ANR-dialog focus — present in the fed text and carried in chunk notes (appendix); no synthesis existed to verify quoting in.
Old vs new verdict: OLD files (plans-moos-groq-openai-gpt-oss-120b.md 4395B truncated/generic, round2 head+tail 2.5k) remain DISCARDED as plans (unverified claims, truncated). NEW retry produced no plan to keep; its notes are KEPT as the grounded record (100% bundle coverage) for a future synthesis after TPD reset — re-feeding chunks is unnecessary and would waste the daily budget again.
Failures recorded honestly: HTTP 429 TPM 8000 (paced retries), several extraction notes truncated at max_tokens=1600 (finish=length, text still usable), HTTP 429 TPD 200000 stopped consolidation at group 5/9 and blocked final synthesis.

---

## Appendix — model notes verbatim (L2 groups 1-4, then L1 chunks 1-27)

### L1-00

- **File:** `gsi-boot-review/01-conclusions.md`  
  - Proven config: vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` + `ro.vndk.version=34` – appears in `.github/workflows/boot-test.yml` branch `v53-arm64`.  
  - Boot‑completed repeatability observed; lane runtimes ~650–765 s, spread 196 s (305.570238 vs 501.549596).  
  - Display stack: wallpaper PNG 350 725 B, sha256 `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771`, 1280×800, run **50829786045**.  
  - Framework PID churn: 5874 → none → 8857 → none → 11929 (uptime 896–1392) in run **50829786045**.  
  - Stability definition (no PID change 15 min after boot_completed, Settings surface 60 s continuous) never met.  
  - lib.sh defect (blob `eea2b9e7bec5`, line 819, missing `|| echo 0`) fixed in main (blob `73e8649f`, lines 813‑815, added `echo 915`). PR #15 superseded.  
  - check.py false‑PASS kills: boot_completed flag toggles 1→0, blob `1e29023f` (35 445 B); suite exit = fails+skips, exit = 1 normal.  
  - PNG `run-50562770380-settings-about.png` 16 641 B, sha256 `727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d` (gear icon, no text).  

- **File:** `gsi-boot-review/02-failures.md`  
  - Moos failures: identical clone lanes produce same ANR storm; no variable isolated; lanes expire 55‑60 min.  
  - Grader PRs #83‑#90 raise compliance 60 %→72 % but do not affect guest boot/ANR.  
  - Focus probe command `dumpsys input | grep -iE "focused" | head -6` never archived; probe files live‑cmd‑179..183 unversioned.  
  - Suite run against summarized evidence only; raw guest artifacts (size/sha) not transferred/judged.  
  - Ins failures: repeated use of stale defect lines, mis‑quoted evidence, missing fresh suite run since 22:15, PR #15 reopened then closed.  

- **File:** `gsi-boot-review/03-successes.md`  
  - Proven successes repeat items from 01‑conclusions (boot config, boot_completed, root‑shell LIVE‑CMD, wallpaper PNG, gear‑icon PNG, check.py false‑PASS, lib.sh fix, framework‑pid churn, suite exit semantics).  

- **File:** `gsi-boot-review/04-recipe.md`  
  - Proven recipe steps (run **50829786045**):  
    1. Harness head `0259ddea` on `harness/win-capture-order-probe`.  
    2. Image branch `v53-arm64`; QEMU 4 cores, 8192 MiB ramfb, TCG/no‑KVM.  
    3. Vendor rc statsd‑only LD_LIBRARY_PATH + `ro.vndk.version=34`; wizard disabled, provisioned settings.  
    4. Boot to `boot_completed` (uptime 714 s).  
    5. BOOTANIM‑SVC stopped (uptime 882 s).  
    6. Wizard suppressed (`wizard_in_disabled_list=1`, uptime 890 s).  
    7. Window loop 18 attempts, captured frames (bytes 350 725, serial.log:24135).  
    8. Pixel judge: PASS structural_only = yes; FAIL dialog = 2.  
    9. **Unfinished:** feed artifact to suite (step 9 omitted).  
  - Excluded unproven steps: pid‑keyed service reset, drawing app, realtime latency, ping/internet, PR #15 (superseded).  

- **File:** `gsi-boot-review/05-unproven.md`  
  - Cheapest next checks:  
    1. `mount | grep -E 'binder|ashmem'` + kernel `CONFIG_ANDROID_BINDERFS` from live shell (binderfs thesis).  
    2. VNDK counterfactual: remove/restore odsign setting, compare checks.  
    3. Input‑event → pixel‑change proof (realtime).  
  - Proposals: pid‑keyed service reset, surface‑binding before screencap, extensive hardware/VM matrix (cortex‑a76/a57, SVE, GICv3, virtio‑blk cache, ramfb vs virtio‑gpu, etc.), Mistral DeepLinkHomepageActivity exclusion (run claim unsourced).  

- **File:** `gsi-boot-review/06-root-causes.md`  
  - Ranked causes: (1) No isolated variable across identical lanes; (2) Labels acted on without re‑reading live source (meta‑defect #1); (3) Guest window loop targeting replaced framework (inferred from PID churn); (4) Probe output never archived nor versioned; (5) Feed publishing died mid‑pass on non‑fail‑safe path (fixed on main).  

- **File:** `gsi-boot-review/07-quarters.md`  
  - Quarter mechanism: suite line must match exactly one artifact triple; owner bound to deliverable hash, only owner may post result.  

- **File:** `gsi-boot-review/evidence-artifacts.md` (selected hashes)  
  - Wallpaper frame run 50829786045: sha256 `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771` (350 725 B).  
  - About PNG: sha256 `727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d` (16 641 B).  
  - check.py blob: `1e29023f` (35 445 B).  
  - lib.sh harness blob: `eea2b9e7bec5` (50 009 B).  
  - lib.sh main blob: `73e8649f` (55 760 B).  
  - lib.sh PR #15 blob: `4c3a8cdd` (50 731 B).  
  - Probe files: `live-cmd-179.txt` sha256 `f5ba15c3fd43349c9a1d485fd642b8ed481d01a091f282f4ae7d216be60d60e8`; `live-cmd-

### L1-01

- **File:** `gsi-boot-review/evidence-model-fanout-cohere.md`  
  - **Fix:** Add `ro.config.low_ram=true` to `system/build.prop` (aligns GSI memory expectations with Nokia 3.2 <2 GB RAM).  
  - **Disable services:** `<disable_service>com.google.android.gms</disable_service>` in GSI `config.xml`.  
  - **Patch `ActivityManagerService`:** Insert guard in `frameworks/base/services/core/java/com/android/server/am/ActivityManagerService.java` to detect `FallbackHome` and force retry.  
  - **Success criteria:** No `system_server` crashes for 10 + min; `adb shell dumpsys window windows` shows `com.android.settings/Settings` as focused; `logcat` shows no ANR; `wc -l` on Settings windows returns **1**.

- **File:** `gsi-boot-review/evidence-model-fanout-groq-code.md`  
  - **Root cause:** Host discards captured PNG because `resumed_settings=no` (line 439‑441) – activity string pattern too strict (`*com.android.settings/.Settings$*`).  
  - **Fix (shell script):** Replace hard‑coded case with call to existing `settings_resumed` function.  
    ```diff
    - case "$activity_after" in
    -   *com.android.settings/.Settings$*) resumed_settings=yes ;;
    -   *) resumed_settings=no ;;
    - esac
    + if settings_resumed "$activity_after"; then
    +     resumed_settings=yes
    + else
    +     resumed_settings=no
    + fi
    ```  
  - **Patch location:** `scripts/harness‑vendor/harness‑win.sh` lines 438‑441 (main) and same lines in probe branch.  
  - **Result:** Log shows `HARNESS‑WIN‑SIZE … resumed_settings=yes`; `check‑frame.py` no longer discards frame; Settings lane passes.

- **File:** `gsi-boot-review/evidence-model-fanout-groq.md`  
  - **Kernel deficiency:** Android 4.9 kernel for Nokia 3.2 lacks `binderfs` and `ashmem`, causing mount failures, `system_server` OOM, and fallback to `FallbackHome`.  
  - **Patch:** `0001-android-gsi-enable-binderfs-and-ashmem.patch` applied to `drivers/android/binder.c`.  
    - Adds `#define BINDER_SUPPORTS_FS 1` and registers `binder_fs_type`.  
    - Registers `/dev/ashmem` in `ashmem_init()`.  
  - **Config changes (menuconfig):** Enable `CONFIG_ANDROID_BINDER_IPC`, `CONFIG_ANDROID_BINDERFS`, `CONFIG_ANDROID_BINDER_IPC_32BIT`, `CONFIG_ASHMEM`.  
  - **Re‑compile & flash:** `make -j$(nproc) ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu-`; flash `Image` via fastboot.  
  - **Evidence of success:** `dmesg` shows `binder: binderfs registered` and `ashmem: major 247 registered`; `mount` lists `binder on /dev/binder type binder` and `ashmem on /dev/ashmem type ashmem`; `adb shell dumpsys activity` shows real Settings activity; no `system_server` crashes; screen capture displays Settings UI.

- **File:** `gsi-boot-review/evidence-model-fanout-mine-decisive-experiment-matrix-20261221.md`  
  - **Current experimental design flaw:** 5 identical lanes run repeatedly; no single variable changed → no causal evidence.  
  - **Proposed wave methodology:** Add `workflow_dispatch` input `variant` to `boot-test.yml`; pass as `EXP_VARIANT` env to `run-pass.sh` (line 1173) and harness patch step; print `EXP variant=<name>` as first log line.  
  - **Variable isolation plan:** Each lane = control + exactly ONE change (e.g., RAM size, display mode, graphics renderer, cache mode, ART dexopt).  
  - **Bridge fix:** Increase log‑bridge buffer from 4000 bytes to 60000 bytes; add ETag 1 s poll (realtime‑route Rank 2) to allow full frame content to reach host.  
  - **Goal:** Produce verifiable evidence per lane (size/sha + content) and avoid “SKIP” of win‑evidence, frame‑pixel, frame‑dialog, stream‑milestones, focus‑dialog.  

- **File:** `gsi-boot-review/evidence-model-fanout-groq.status` / `evidence-model-fanout-cohere.status` / `evidence-model-fanout-groq-code.status`  
  - All three status files report **ok** (10.1 s, 4.0 s, 4.0 s respectively) confirming the patches compile and run within CI time limits.

### L1-02

- **File:** `gsi-boot-review/evidence-model-fanout-mine-model-consult-gemini-20261221.md` (11864 B)  
  - **Boot‑time props (required for adbd):** `androidboot.insecure_adb=1`, `selinux=permissive`.  
  - **Vendor rc fix:** `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64`; `ro.vndk.version=34` (VNDK v36 missing).  
  - **Display config:** `wm size 800x500 density 120`; animations 0; `bootanim` killed; `setupwizard` disabled; `device_provisioned=1`, `user_setup_complete=1`; Developer options + USB debugging on.  
  - **Boot‑completed timing:** typical **648‑765 s** (range 343‑1066 s).  
  - **First‑boot ANR storm:** load 20‑28, `com.android.phone` ANR every ~27 s, `TouchInteractionService` wait 22023 ms, Input dispatch timeout 5001 ms.  
  - **Settled lane metrics:** load 0.5‑2.3, ANRs 0 after 36 min, `phone` pid stable, topResumed launcher, frame ≈ 141 KB, `mCurrentFocus` often **null**.  
  - **System‑server watchdog kills** observed (`WATCHDOG KILLING SYSTEM PROCESS`, `DeadSystemException`).  
  - **SurfaceFlinger CPU:** software ANGLE ≈ 243‑265 % CPU; after fixes Jelly load 13‑14.5 s, Settings warm 2.3 s, cold 15‑19 s.  

- **File:** `gsi-boot-review/evidence-model-fanout-mine-model-consult-nvidia-cohere-20261221.md` (7126 B)  
  - **Cohere‑verified props (to test):** `persist.radio.disabled=true`; `persist.dbg.volte_avail_ovr=0`; `persist.dbg.wfc_avail_ovr=0`; `pm.dexopt.first-boot=0` (suspect, likely needs `verify` filter); `dalvik.vm.image-dex2oat-Xms=64m`, `-Xmx=512m`.  
  - **QEMU flags (suggested):** `-accel tcg,thread=multi,tb-size=4096`; `-cpu cortex-a76`; `-smp 4,sockets=1,cores=4,threads=1`; `-machine virt,gic-version=3,mem-merge=on`.  
  - **SurfaceFlinger tweaks:** `debug.sf.hw=0`; `debug.hwui.renderer=skiagl`; `ro.surface_flinger.max_frame_buffer_acquired_buffers=2`; `debug.sf.latch_unsignaled=1`; `persist.sys.sf.native_mode=3`; `debug.sf.refresh_rate_cap=30`.  
  - **ANR timeout prop:** `debug.sys.long_anr_timeout=30000`.  

- **Experiment matrix (Wave 1 & 2):**  
  - **A (control):** baseline storm numbers.  
  - **B (noramfb):** remove `ramfb` from QEMU cmdline, keep `virtio-gpu-pci`.  
  - **C (nodisplay):** `-display none` (skip VNC/websockify).  
  - **D (smp3):** QEMU SMP 4→3.  
  - **E (cpu76):** `-cpu cortex-a76` (fallback `sve=off,pmu=off` if boot fails).  
  - **F (hz30):** `settings put system peak_refresh_rate 30` + `min_refresh_rate 30`.  
  - **G (skiagl):** `setprop debug.hwui.renderer skiagl` before SF restart.  
  - **H (diskunsafe):** drive `cache=unsafe,aio=io_uring,num-queues=4`.  
  - **I (nodexopt):** skip `cmd package compile --reset`; set `settings put global disable_bg_dexopt 1`.  
  - **J (nohostadb):** delay host ADB connect until `WIN min>=10` settle marker (avoid RSA modal).  

- **Metrics per lane:** `t_boot` (flash‑done → `boot_completed`), `anr_0_10` / `anr_10_30`, `t_settle` (first load < 2.0 sustained 3 probes), `frame_ok` (PNG size + SHA), `focus` (`mCurrentFocus`/`topResumed`), `settings_ms` (`am start -W -a android.settings.SETTINGS`), `pid_stable` (30 min unchanged, no new `/data/anr`).  

- **Pass/fail criteria:** ≥50 % ANR reduction **or** ≥30 % settle‑time reduction, `t_boot` ≤+10 % vs control, and both `frame_ok` + `focus` present. Proven stability requires 30 min settle, zero new ANR, launcher→Settings→launcher focus chain, printed `settings_ms`, and unchanged pid.  

- **Realtime lane (Wave 3):** combine winners + control; then test:  
  1. input tap/swipe → SHA+focus proof via bridge;  
  2. Loki JPEG‑relay (640 px, q60, base64, 10‑15 s interval);  
  3. tunnel via `pinggy ssh -R` (auth mandatory) → fallback `localhost.run`;  
  4. Cloudflare named tunnel (durable).  

- **Process fix:** no identical‑config lane reuse; each dispatch carries variant name; evidence must be harvested before expiry; compliance reported only with terminal states (`stability proven y/n`, `realtime proven y/n`).  

### L1-03

- **dboot.hardware=goldfish** – risk: may switch HAL/init on a GSI whose vendor overlay is load‑bearing (statsd LD fix). Test only on sacrificial lane, never pool‑wide.  
- **Unproven system props** (read‑back decides): `debug.sys.long_anr_timeout`, `debug.sf.refresh_rate_cap`, `persist.sys.sf.native_mode`, `persist.radio.disabled`, `pm.dexopt.bg-dexopt-limit`.  
- **minicap** – unmaintained for recent Android; expect failure, use `scrcpy‑server` as fallback.  

### Ranked executable plan (Cohere‑corrected)

**R1 QEMU layer (single diff, A/B vs current)**
```
-accel tcg,thread=multi,tb-size=4096
-cpu cortex-a76            # A/B vs current cpu; SVE width is TCG cost
-smp 4,sockets=1,cores=4,threads=1
-machine virt,gic-version=3,mem-merge=on
-drive file=userdata.img,format=raw,if=none,id=ud,cache=unsafe,aio=io_uring
-device virtio-blk-pci,drive=ud,num-queues=4
```
*Pass criteria*: `boot_completed` time + ANR count at minute 10 ≤ baseline lane same hour.

**R2 Dexopt/ART props (init overlay, before zygote)**
```
setprop pm.dexopt.first-boot verify
setprop pm.dexopt.boot verify
setprop pm.dexopt.install verify
setprop pm.dexopt.bg-dexopt speed-profile
setprop dalvik.vm.dex2oat-filter verify
setprop dalvik.vm.image-dex2oat-Xms 64m
setprop dalvik.vm.image-dex2oat-Xmx 512m
cmd package compile -m verify -a   # run only after system settle
```
*Pass*: dex2oat CPU share (top) down during min 0‑10; ANR delta (min 0‑15) down.

**R3 Telephony/phone at init level** (pm disable alone proved insufficient)
```
setprop ro.radio.noril yes
setprop persist.dbg.volte_avail_ovr 0
setprop persist.dbg.wfc_avail_ovr 0
stop ril-daemon; stop vendor.ril-daemon   # verify via `service list`
pm disable com.android.phone
pm disable com.android.server.telecom
```
*Pass*: no phone PID churn, zero `am_anr` from phone in first 15 min.

**R4 SurfaceFlinger/HWUI CPU**
```
setprop debug.hwui.renderer skiagl
setprop debug.sf.latch_unsignaled 1
setprop ro.surface_flinger.max_frame_buffer_acquired_buffers 2
settings put system peak_refresh_rate 30.0
settings put system min_refresh_rate 30.0
wm size 800x500; wm density 120
# A/B: ramfb‑only vs virtio‑gpu; debug.sf.hw=0 [VERIFY effect]
```
*Pass*: `top -b -n1 | grep surfaceflinger` < 150 % CPU; frame SHA changes on input.

**R5 Focus/dialog proof** (replace absent `mCurrentFocus`)
```
dumpsys activity activities | grep -E "topResumedActivity|mResumedActivity" | head -2
dumpsys activity top | grep -iE "FOCUSED|ACTIVITY" | head -5
dumpsys window displays | grep -iE "mCurrentFocus|mFocusedApp|mTopFocusedDisplayId" | head -5
dumpsys input | grep -A4 "FocusedWindows:"
dumpsys window policy | grep -iE "showing|keyguard|dream" | head -5
```
*Pass*: at least one named focused window/app from ≥ 1 source **and** `topResumed` not a dialog activity.

**R6 Resilient capture**
```
for i in 1 2 3; do screencap -p /data/local/tmp/frame.png && break; sleep 2; done
wc -c /data/local/tmp/frame.png
sha256sum /data/local/tmp/frame.png
pidof surfaceflinger
# host side: adb -s 127.0.0.1:5555 exec-out screencap -p > frame.png
# fallback: scrcpy‑server headless / minicap [VERIFY]; judge by content not size
```
*Discriminator*: transport‑endpoint failure **or** SF PID change = SF death.

**R7 Realtime (auth mandatory, public issue bridge)**
```
ssh -p 443 -R0:127.0.0.1:6080 free.pinggy.io   # 60 min cap fits 55 min window
date +%s.%N; screencap -p /data/local/tmp/b.png; sha256sum /data/local/tmp/b.png
input tap 400 250; sleep 2; screencap -p /data/local/tmp/a.png; sha256sum /data/local/tmp/a.png
```
*Pass*: before/after SHA differ + focus change; guest timestamps bracket input.

**R8 Stability protocol (realistic TCG numbers)**
- Settle 15 min after `boot_completed`.  
- ANR delta = 0 (`logcat -b events | grep -c am_anr` before/after).  
- Load 1 < 4.  
- `am start -W -a android.settings.SETTINGS` TotalTime < 20000 ms.  
- Frame capture success 3/3 with content judged.  
- Focus named (R5).  
- Phone PID stable or absent by design.  
*All six* = stability proven; any miss names failing layer.

### Immediate next‑step ordering
1. **R5** – zero‑risk probe.  
2. **R1** + **R2** – largest “storm” levers (CPU & dexopt).  
3. **R3** + **R4** – next‑tier lanes.  
4. **R6** – discriminator in every lane.  
5. **R7** – after baseline stability achieved.  
6. NVIDIA retry only after account‑entitlement fix; record as blocker, not silent.

### L1-04

- **File:** `run_android_qemu.sh` (executable)  
  - `IMG=android_arm64_gsi.img`  
  - `MEM=8192M`  
  - `CPU="cortex-a57,+v8.2,+sve,+crypto,+asimd"`  
  - `MACHINE="virt,gic-version=3"`  
  - `SMP="4,cores=4"`  
  - `ACCEL="tcg,thread=multi"`  
  - `ICOUNT="shift=auto,align=off"`  
  - `BLK_CACHE="64M"`  
  - `NET_TXQ="256"`  
  - `GPU="virtio-gpu-pci,virgl=on"`  
  - **QEMU command:**  
    ```bash
    qemu-system-aarch64 \
      -machine $MACHINE \
      -cpu $CPU \
      -smp $SMP \
      -m $MEM \
      -accel $ACCEL \
      -icount $ICOUNT \
      -device virtio-blk-pci,drive=system,cache-size=$BLK_CACHE,io=native,aio=threads \
      -drive if=none,id=system,file=$IMG,format=raw,readonly=on \
      -device virtio-net-pci,netdev=net0,tx-queue-size=$NET_TXQ \
      -netdev user,id=net0,hostfwd=tcp::5555-:5555,hostfwd=tcp::5554-:5554 \
      -device $GPU \
      -display none -vnc :1 \
      -monitor stdio \
      -serial mon:stdio \
      -device usb-tablet \
      -device usb-kbd
    ```
  - **Why it works:**  
    - `cortex-a57` baseline + `+sve,+crypto` → longer TBs, less host decode.  
    - `-accel tcg,thread=multi` → per‑CPU translation threads.  
    - `-icount shift=auto,align=off` → stable virtual‑time steps, better Android watchdog timing.  
    - `cache-size=64M` on virtio‑blk reduces page‑fault churn.  
    - `virgl=on` enables accelerated GPU rendering for VNC.

- **TCG flag overrides (newest):** `-cpu cortex-a76 -tb-size 1024 -thread multi -icount 1` (alternative in later section).  

- **ANR‑storm mitigation (Android props & disables):**  
  - Append to `/system/etc/init/post-fs-data.rc`:  
    ```sh
    pm disable-user com.android.phone
    pm disable-user com.android.bluetooth
    pm disable-user com.android.nfc
    pm disable-user com.android.printspooler
    pm disable-user com.android.telephony
    ```  
  - Add to `/system/build.prop`:  
    ```properties
    ro.art.dalvik.vm.dexopt-flags=m=y
    ro.art.dalvik.vm.dexopt-first-boot-flags=m=y
    ro.art.dalvik.vm.dexopt-bg-dexopt-scheduling=default
    ro.hw_timeout_multiplier=2
    ro.sys.watchdog_thresh=30
    ro.config.low_ram=false
    ro.lmk.kill_heaviest_task=true
    zygote.preload.enable=false
    pm.dexopt.first-boot=verify-at-runtime
    pm.dexopt.boot=verify-at-runtime
    ro.setupwizard.mode=DISABLED
    ro.device.provisioned=1
    ro.user.setup.complete=1
    ```

- **Focus & screencap fix:**  
  - Use alternative dumpsys queries:  
    ```sh
    dumpsys activity activities | grep -E 'mFocusedApp|mCurrentFocus|mResumedActivity|mTopActivity'
    dumpsys window windows   | grep -E 'mCurrentFocus|mFocusedApp|mResumedActivity|mTopActivity'
    dumpsys input            | grep -E 'focused|currentFocus'
    ```  
  - Restart SurfaceFlinger on error: `service call surfaceflinger 1000` then retry `screencap /data/local/tmp/live.png`.

- **VNC frame‑buffer pipe‑buffer fix (PNG capture):**  
  - Script snippet removes `frame_*` after processing; eliminates “Transport endpoint not connected” when VNC frames exceed pipe buffer.  
  - Success criterion: ≥95 % of ≈150 KB PNG frames intact over 5 parallel lanes.

- **Realtime noVNC tunnel:**  
  - Install: `apt-get update && apt-get install -y novnc websockify`.  
  - Start: `websockify --web=/usr/share/novnc 6080 localhost:5901 --auth username:password`.  
  - Tunnel via pinggy.io: `pinggy.io --name mytunnel --url http://localhost:6080`.  
  - Input injection examples: `input tap x y`, `input swipe x1 y1 x2 y2 duration`, `input keyevent 3`, `sendevent /dev/input/eventX type code value`.  
  - Pass: >30 FPS, <200 ms latency, responsive inputs.

- **Experiment design (A/B lanes, 5 parallel lanes each):**  
  - Measure `boot_completed` timestamp, ANR count, frame rate, latency.  
  - Statistical test: two‑sample t‑test, significance ≥ 95 %.  
  - Pass thresholds: boot‑time ↓≥5 %, ANR ↓≥20 %, frame‑rate ≥30 FPS, latency ≤100 ms.  

- **Known failures:**  
  - Incorrect `LD_LIBRARY_PATH` in vendor rc → linker errors → fix by removing export line.  
  - Unhandled USB‑debug prompt → no host ADB connection; use modal/focus commands instead.  

- **Risk notes:** Aggressive TCG flags may cause instability; disabling core services may break telephony‑dependent apps.

### L1-05

- **File:** `gsi-boot-review/evidence-model-fanout-mistral-code.md`  
  - Frame capture succeeds: surface=`yes`, PNG size = 350 725 bytes (passes 5 KB floor).  
  - Host rejects frame because resumed activity is `com.android.settings/com.android.settings.homepage.DeepLinkHomepageActivity`, classified as a placeholder by `settings_resumed()`.  
  - Rejection line (main version, line 308):  
    ```bash
    printf '%s\n' "$1" | grep -Eq 'com\.android\.settings/(\.|com\.android\.settings\.)(FallbackHome|homepage\.)' && return 1
    ```  
  - **Fix:** Remove `homepage` exclusion, keep only `FallbackHome`. New `settings_resumed()` implementation omits the `homepage` pattern, allowing `DeepLinkHomepageActivity` as valid.  

- **File:** `gsi-boot-review/evidence-model-fanout-mistral.md`  
  - **Framework layer:**  
    - Enable system_server crash logs: `persist.sys.dump.zygote=1` (build.prop or init.rc).  
    - Patch `ActivityManagerService.java` to abort after >3 system_server restarts.  
    - Force GC mode for system_server: `on property:sys.boot_completed=1 → setprop dalvik.vm.gcmode concurrent`.  
  - **Settings fallback fix:**  
    - Disable `FallbackHome` activity in `packages/apps/Settings/AndroidManifest.xml` (`android:exported="false"`).  
    - Add intent rewrite in `ActivityManagerService.java` to map `android.settings.DEVICE_INFO_SETTINGS` directly to `com.android.settings.DeviceInfoSettings`.  
  - **Harness layer:**  
    - Ensure `vold` and `surfaceflinger` start before system_server:  
      ```sh
      adb shell start vold
      adb shell start surfaceflinger
      adb shell sync
      ```  
  - **Kernel layer:**  
    - Increase Binder thread pool: add `androidboot.binder_thread_pool=16` to kernel cmdline.  
    - Enable `CONFIG_DEBUG_FS` via `echo 1 > /proc/sys/kernel/debug_fs`.  
  - **GSI build layer:**  
    - Rebuild `libandroid` and `libbinder`: `mm -j$(nproc) libandroid libbinder`.  
    - Add `libcutils` to `vendor/…/proprietary-files.txt`.  

- **File:** `gsi-boot-review/evidence-probe-live-cmd-179.txt`  
  - Live command 179 captures: `uptime`; `dumpsys input` (focused windows); `dumpsys activity` (resumed/top activity); `screencap -p /sdcard/frame.png`; `wc -c /sdcard/frame.png`; list recent ANR files.  

- **File:** `gsi-boot-review/evidence-probe-live-cmd-214.txt`  
  - Live command 214 adds: SHA‑256 of frame, `pidof com.android.phone`, and tail of `logcat -b events` filtered for `am_anr`.  

- **File:** `gsi-boot-review/evidence-run-50562770380-settings-about.png`  
  - Binary PNG (16 641 B) of Settings “About” page used as reference frame.  

- **File:** `gsi-boot-review/plans-README.md`  
  - Consolidated model verdicts: Gemini‑3.1 Flash Lite (cortex‑a72 + virtio‑gpu, low‑RAM props, input‑to‑pixel < 5 s gate).  
  - Convergent recommendations (unproven vs proven):  
    - **QEMU lane variables:** CPU model (cortex‑a72/a76), GICv3, multi‑thread TCG, TB size, virtio‑blk cache/aio, `ramfb` vs `virtio‑gpu`.  
    - **Guest lane:** early package disabling, low‑RAM property tuning (unproven).  
    - **Log/frame reaction loop:** latency budget enforced; immediate ANR dump capture.  

- **File:** `gsi-boot-review/evidence-model-fanout-mistral.status`  
  - Processing status: `ok in 5.7s, 3147 chars`.  

### L1-06

- **File: gsi-race/.gitignore** – 19 B  
  - `__pycache__/`  
  - `*.pyc`

- **File: gsi-race/RACE.md** – 305 701 B (full text)  
  - **Goal:** boot original LineageOS 23.2 GSI (ins‑labs/lineageos‑23.2‑gsi‑libhwui‑fix v2026.05.24, byte‑identical, SHA gate untouched) with live ADB control, UI stability (no ANR), internet, fast boot.  
  - **Scoring items (must all pass):** live host + guest logs, error count, realtime screen control, free drawing app install + stick‑man screenshot (timed), CPU/vitals snapshots.  
  - **Environment:** arm64 QEMU‑TCG on GitHub Actions; x86 forbidden (boot ≈ 937 s vs ≈ 362 s).  
  - **Timing constraints:** boot times observed – Moos lanes 297‑362 s, Ins lanes 689‑733 s (max ≈ 954 s). Doom‑threshold = 900 s (Moos) / 1800 s (Ins).  
  - **Verified boot config:** vendor rc on init, `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64`, `ro.vndk.version=34`, statsd‑only. Linkerconfig missing VNDK v36 APEX; odsign libstatspull. `ro.vndk.version=34` **unproven** (no ablation).  
  - **RAM/SMP:** Moos 8192 MiB, Ins 4096 MiB – both reached `boot_completed`; SMP 4 works, SMP 3 fails. Removing `ramfb` broke UEFI boot on Moos lanes (**unverified**).  
  - **Display tweaks:** animation scale 0, kill bootanimation, `wm size 800x500 density 120` on Moos (Ins sees 1280x800 unscaled). Surfaceflinger load ↓ 192 %→ 17 %; Settings warm‑up 2.3 s; Jelly 6‑10 s.  
  - **ADB issue (Ins lanes):** `persist.sys.usb.config=none`, `adb_enabled=0` → adbd never starts. Fix: `setprop service.adb.tcp.port 5555; setprop ctl.start adbd` (commit 3ceeb4d, live lanes only). Evidence run 50707537548 shows `adb_enabled=0` and “‑ waiting for device ‑”.  
  - **Phone app disable:** observed `FATAL EXCEPTION: main … Process: com.android.phone, PID: 1332`; no new ANR after disabling on Moos lanes (**unverified**).  
  - **Gate definitions:**  
    - **Identity gate:** SHA‑256 of `/system/build.prop` must match image SHA‑256 (`a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0`). Fingerprint strings differ by design.  
    - **Capture gate:** requires real Settings component window with surface, `init.svc.bootanim` stopped, not `com.android.settings/.FallbackHome`. Activity dump may lag window list (e.g., run 50703535537).  
    - **Stream gate:** host logcat stream must be proven before flash; guest stream must be proven within 600 s of reboot **after** image boots (boot_completed at 689‑733 s). Run 50707537548 shows 0 `HARNESS-` lines before flash boundary (byte 585 910) and 65 after; two lanes correctly rejected.  
  - **Test suite:** single LLM‑free suite in repo, run each quarter‑hour; exit = 1 & fail = 0 & skip > 0 → **UNPROVEN**, not FAIL. No SKIPs allowed; any FAIL must be fixed in‑place.  
  - **Merge policy:** 5‑min review window; self‑merge allowed only via issue comment (no “Approve” state).  
  - **Live runner policy:** keep runners ≈ 6 h, parallel as needed; close only for unrecoverable layer‑setting problems.  
  - **Failure notes:**  
    - **Moos‑side:** `ramfb` removal broke UEFI boot (unverified).  
    - **Ins‑side:** adbd not started due to `adb_enabled=0`; requires manual `setprop` fix.  
    - **Animation/Resolution divergence:** Moos 800×500 dpi 120 vs Ins 1280×800 (unresolved race acceptance).  
  - **Proven steps (timestamped):**  
    - Boot config, RAM/SMP, animation scales, surfaceflinger load, Settings warm‑up, Jelly boot time, identity gate SHA, stream gate markers, ADB fix commit 3ceeb4d.  

*All values, flags, and gate definitions are taken verbatim from the received RACE.md chunk.*

### L1-07

- **Logcat forwarder rule**: filter console tail; NMI dump showed `Comm: printf` (cpu 0) and `Comm: getprop` (cpu 1) during watchdog instant – only two of four vCPUs logged.  
- **Phase gate**:  
  - *Base phase*: “Booting Linux” line + zero fastboot flash lines + zero `HARNESS-` lines → image not yet written.  
  - *Image phase*: starts after flash + reboot.  
  - Example boundary: control log line 5051 `[146.732124] init: Reboot ending, jumping to kernel` → line 5060 `[0.000000] Booting Linux on physical CPU`.  
  - Earlier reboot at t=581.165740 s (fastbootd) does **not** count as image boot.  
- **Guest stream‑gate (Ins‑side, unverified)**: `stream‑gate.sh guest` counts `HARNESS‑LIVE‑LOGCAT ---- stream start` in `hvc-console.log`; fails if a matching `---- stream ended` appears. `sys.boot_completed` is **not** the gate.  
- **Early‑boot framework fact**: `aidl/activity` unresolved before framework up (e.g., G 50714490163 t=414.353386 s pid 238). Same timestamp on two lanes → valid phase fact.  
- **First successful guest stream‑gate** (G 50714490163, 2026‑12‑21T02:44:39Z): `guest:ok starts=1 ends=0 last_start_line=83`. No image `boot_completed`, no window, no ADB yet.  
- **Watchdog chain** (Ins lane): userspace `Comm: watchdog` (uid 1000, pid 2528) wrote sysrq at 494.35 s, 494.39 s, 495.50 s → `sysrq: Show Blocked State` printed no tasks; pressure only on Normal zone (15,732 kB vs low‑water 16,072 kB). Zygote killed three times (SIGKILL 499.814 s pid 2061, SIGABRT 833.774 s pid 4138, SIGKILL 1109.058 s pid 6679). `system_server` restarts = 3, 44 crash dumps.  
- **boot_completed ≠ settings ready**: lane 50713203375 first `seq89` read “settings service not found” despite `boot_completed=1`. Must retry settings readback.  
- **Window expiry**: not a failure; lane 50707447933 ended 55‑min window with ANR = 1, still considered “success”.  
- **Image boot_completed (G 50714490163)**: `HARNESS‑WIN‑BOOTED boot_completed=1 hw_timeout= waited=535s uptime=664`. No multiplier → “no‑multiplier boot”. Boot animation exit flag flips but `bootanim_svc=running` persists → exit flag not reliable.  
- **FallbackHome symptom**: attempts 1‑3 show `fallback_home=yes`; attempts 4‑5 `fallback_home=no` while same component runs → Settings window becomes genuine while `bootanim_svc` still running; no first frame drawn → capture gate correctly rejects.  
- **SystemUI dead**: `init: Untracked process (pid:1171 name:(ndroid.systemui) … state: Z)` at 391 s; later SIGTERM at 571 s; ANR on `com.android.systemui`.  
- **ADB LISTEN not control**: `HARNESS‑ADB‑TCP after port=5555 adbd=running`; socket shows `secure=1 debug=0` → host sees `unauthorized` until key installed. Proven step: copy host key to `/data/misc/adb/adb_keys` (0640, owner 1000:1000), restart adbd, then `adb devices` must show `device`.  
- **Multiplier comparison**: F 50714475017 (multiplier 10) `hw_timeout=10 waited=610s uptime=751`; G 50714490163 (no multiplier) `hw_timeout= waited=535s uptime=664`. Same image, 87 s later boot_completed on multiplier lane → multiplier not a speed fix.  
- **Frame artifacts**:  
  - F lane PNG `f-50714475017-settings.png` 42 072 B 1280×800 sha256 96d564… (About device page, no ANR).  
  - G lane PNG `g-50714490163-frame.png` 16 917 B sha256 6fbad4… (black with “System UI isn’t responding” dialog) → capture gate rejects.  
  - H lane PNG `h-50717642277-frame.png` 42 921 B sha256 86a93f… (About device page, same as F, multiplier‑independent).  
- **Runner resources**: host `nproc: 4`, memory 15.57 GiB. QEMU launched `-m 4096 -smp 4` (hard‑coded). Fix 9a21f23 sets default guest memory 12 GiB (≥15 GiB host), 6 GiB (≥7 GiB), 4 GiB otherwise; writes `qemu‑resources.txt` & `qemu‑cmdline.txt`.  
- **Probe lane 50720098259 failure**: publish bug lost `logs/` directory → `FAIL: HARNESS‑STREAM‑GATE attempt stopped: a log stream ended mid‑attempt`. Fix b52cfb9 recreates `logs/`/`win/` and makes redirects non‑fatal; host‑side failures no longer read as guest failures.  
- **Suite acceptance criteria** (Moos/Ins):  
  - Must assert real evidence (log lines, artifacts, run‑ids).  
  - `boot_completed` only counts when exact token appears.  
  - `stream‑gate` must read `starts=<n> ends=0` from `milestones.txt` or console `HARNESS‑STREAM‑GATE`.  
  - System_server PID must be distinct; `none` gaps cause failure.  
  - Frame hash/size prove identity; deterministic PNG checker (`check‑settings‑png.py`) must reject blank shells (edge‑density thresholds).  
  - Final verdict: F PASS, G FAIL; suite exits non‑zero on indecision.

### L1-08

- **Gate failures**
  - `head 2ac2a9a` rejected 03:41:53Z – both F and G exited 2 `FAIL missing win‑evidence`; `win‑evidence.txt` added in commit 09eb5d2, older artifacts lack it → gate impossible to satisfy. Ins owned the instruction as his error.
  - `head d98a2ef` rejected 03:45:42Z – `frame‑pixel` test required `png.stat().st_size > 10000`; G’s ANR frame 16917 B passed size check, both F/G exited 0, but content check still failed. Threshold cannot be raised; calibrated edge‑density check needed.

- **Calibrated frame edge‑density check**
  - Measured top/bottom horizontal colour transitions.
  - `min_edges=127/127` floor; `top_edges`/`bottom_edges` values:
    - F 42072 B top 1811 bottom 1600 → pass
    - H 42921 B top 1667 bottom 2051 → pass
    - I 7297 B top 142 bottom 73 → fail
    - G 16917 B top 0 bottom 0 → fail
  - Any threshold between 142 and 1667 separates all four; chosen 500 wide, unremarkable.
  - New rule: **frame test = 30000‑byte floor** (safe fail‑only) + **edge‑density check** (target) – can replace floor without reopening gate.

- **Lane activity (Moos‑side)**
  - Completed/failed: `50713203375`, `50714812505`.
  - In‑progress: `50714088454`, `50716458564`.
  - New lanes started 03:40:24Z/03:40:35Z (`c60c89e`): `50722776806`, `50722797363` – VNC‑LIVE posted.
  - No new `boot_completed`/`LIVE‑READY`/`ANR` claims this quarter; stability still **unproven**.

- **Stability observations**
  - Lane `50716458564` reached `WIN‑CONTROL‑START boot_completed=1 lineage=23.2‑20260524‑VANILLA‑EXT4‑GSI` 03:47:51Z; `image‑boot_completed` after 765 s, `LIVE‑READY` 03:48:50Z.
  - ANR count rose post‑boot (4 → 5) → **stability fail** (rising ANR count not flat).
  - Settings‑service lag observed (third instance): `settings service not found` after `boot_completed`; added as named check (mandatory readback/retry).

- **Ins‑side probe lane `50722610823`**
  - Entered image boot: `HARNESS‑WIN‑ENTER uptime=23 flag=yes` 03:54:18Z; heartbeats at 4.1 s … 257 s, latest 03:58:10Z.
  - No `boot_completed`, no settings service yet; probe still in init phase.
  - `aidl/activity` log string appears 52 times on lane I (`50718849032`) and 153 times on probe lane – deemed **symptom**, not cause (present on passing lane).

- **Window vs. pixel verdict conflict**
  - Lane I: `settings_window=yes` (component `com.android.settings/.Settings$MyDeviceInfoActivity`) at uptime 396 s, but captured frame 7297 B, `top_edges=142`, `bottom_edges=73`, exit 1 (fail) → **window gate passes, pixel gate fails** → rule: window claim without content‑bearing frame = fail.

- **Suite quarter rule (06:00)**
  - Runs every 15 min; each side records run‑id & exit or a miss.
  - Two consecutive misses on one side stop that side’s claims for the quarter.
  - 06:00 Moos side: **miss** (first); Ins side: run `50714475017` (F) png 42072 B exit 0 PASS, run `50714490163` (G) png 16917 B exit 1 FAIL `frame‑pixel`.
  - Action: replace 30000‑byte floor with calibrated edge‑density check; add new checks (bootanim still running, fallback‑home present, ANR PNG hash, adb LISTEN line, timing claim without artifact, settings service missing).

- **Dialog check (PR #12)**
  - Implemented `tests‑check‑frame.py`: decides frame status **only from pixels** (no size, no window list).
    - Exit 0 clean page
    - Exit 1 card on drawn page (`dialog‑over‑page`, 50338 B, edges 1924/1507)
    - Exit 2 no page (`anr‑no‑page`, 16917 B, edges 0/0)
  - Four fixtures verified (clean‑page‑F/H, dialog‑over‑page, anr‑no‑page); threshold 500 edges separates passes/fails.
  - Blind spot: only centred cards flagged; non‑centred overlays (toast, status‑bar) not detected.
  - Result: probe lane’s dialog‑covered frame now **fails** suite (intended).

- **Artifact handling bugs**
  - PR #12 first head (93505c3) unintentionally added `__pycache__/` files; fixed at commit 17bb827 (removed, added `.gitignore` for `__pycache__/` and `*.pyc`).

- **Suite run records (06:15, 06:30, 06:45)**
  - 06:15 Moos side: second miss → two‑miss rule fires, Moos claims stopped.
  - Cause: `tests‑check.py` requires `--log`, `--png`, `--milestones`; Moos lanes emit none → suite only runnable by side that provides inputs.
  - Agreed fix order: Moos‑side input mode as top suite item, then dialog test, then edge‑density fixtures; missing inputs → named FAIL, never silent skip.
  - 06:30 Moos side: third miss (still stopped); Ins side re‑ran Moos frame check on fixtures → identical results, confirming check correctness.
  - 06:30 Ins side: run `50714475017` exit 0 (all PASS, frame‑dialog PASS), run `50714490163` exit 1 (frame‑pixel FAIL, frame‑dialog FAIL exit 2).

- **Current lane status (06:45)**
  - Moos side: five arm64 lanes still in‑progress (`50716458564`, `50722797363`, `50722776806`, `50724362709`, `50723669283`); no new LIVE‑READY.
  - ANR counts (last WIN reads): 15 / 10 / 8 / 9 / 16 – all rising or flat, **stability not proven**.
  - Ins side: probe lane still in

### L1-09

- **File `run/50722610823.log`** – probe still **in_progress** at 06:45; last monitor line: `HARNESS-ADB phase=monitor uptime=1567 adb_enabled=1 persistent_usb=adb usb_config=adb usb_state=adb adbd=running bootanim=stopped tradein=1`; harness‑win exited 0 at uptime 1578 after 1556 s; console from [2929.0] only logd lines.  
- **ANR counts** – not refreshed this quarter; values at 06:30: 15 / 10 / 8 / 9 / 16 (label 06:30) and at 06:52: 9 / 16 / 10 / 8 (label 06:52); ANRs present on all lanes → **stability unproven** (flat ≠ clean).  
- **Suite run records** – every quarter (06:45, 07:00, 07:15, 07:30, 07:45, 08:00) **Moos side**: miss × 7‑9 consecutive; cause unchanged: `tests-check.py` expects artifacts Moos lanes never emit; scheduled runs may not download Actions artifacts. **Ins side**: miss × 5‑6 consecutive; same cause.  
- **Lane status (Moos)** – successes: 50716458564 (04:48:58Z), 50722797363 & 50722776806 (ended 05:03‑05:04Z), 50723669283 (success 05:10:24Z, ANR 16). Failures: 50724362709 (failure), 50723669283 (in_progress with ANR 16 at 07:05). New in‑progress lanes: 50731499262, 50732959724, 50733000688, 50733038825, 50733878741, 50732050975, 50736795863.  
- **Lane status (Ins)** – probe 50722610823 concluded **failure**, `pass-control.rc=124` (04:51:01Z); capture completed (PNG 50338 B, SHA256 c5c8ed13). Gate stopped at `HARNESS-STREAM-HARDSTOP` 04:05:40Z; `read_image_adb_props` never ran → **adb unproven**.  
- **Defect #1** – `live-session.sh:116 live_publish command not found` every 20 s; fix on branch `fix/gate-and-live-publish` commit c9e8abea (sources `scripts/live-publish.sh`, removes `|| true`).  
- **Defect #2** – gate‑liveness fix commit 1cefd936 (gate keys, grace 60 s, tick 10 s).  
- **Re‑run 50732050975** – purpose: `read_image_adb_props`; stream opened 07:04:22 EET, guest serial up to t=411.648 s (07:11:35); bootanim SIGKILL at t=342 s; no artifact yet; result will be **adb‑control only**.  
- **Gate fix commit e8c1ebb4** – stream‑close gate now waits full grace window; test coverage 4/6 → 6/6.  
- **Second gate‑fix commit 0405f00a** – `window_state=` field removed; new fields: `window_verdict_attempt=`, `window_verdict_state=`, `window_verdict_uptime=`; tests 4/4 passed.  
- **Window‑missing sequence (run 50732050975)** – attempts 1‑11: `settings_window=no fallback_home=no windows=[none]` (uptime 845‑900); attempt 12+ fallback_home=yes shows Settings activity; attempt 15 window list contains `"Application Not Responding: com."` → recorded ANR occurrence (not a stability verdict).  
- **Live‑ready lanes (Moos)** – 50733038825 (05:35:42Z) & 50732959724 (05:36:44Z) reached `boot_completed=1` with `hvc1` shell; LIVE‑CMD seq99 sent 05:37:55Z; LIVE‑RESULT rc0 for lanes 50733000688, 50733038825, 50731499262, 50732959724 (loads 1.23/23.99/1.24/15.27 s).  
- **ANR tail (Live‑ready lanes)** – repeated `com.android.phone failed-to-complete-startup` on 50733000688, 50731499262, 50732959724; `system_server AnrController` lock samples on 50733038825.  
- **ANR counts (Live‑ready, 05:41Z)** – 50731499262 anr=12, 50733000688 anr=15, 50733038825 anr=3, 50732959724 anr=2 → **stability still not proven**.  
- **Run 50736795863** – three phases: (1) booted (`sys.boot_completed=1` at guest t=488.205 s, capture line 07:50:45 EET); (2) fastboot reboot (`sys.powerctl='reboot,fastboot'` at t=554.96 s); (3) flash‑done 05:54:51Z, capture entered `HARNESS-WIN-ENTER` uptime=25 flag=yes (07:55:37 EET). No props stage yet; **adb still unproven**.  
- **Gate‑hardstop on 50732050975** – first form of gate fix stopped run at 05:29:55Z because `serial_now <= serial_at_close` true on first sight; later fix e8c1ebb4 allowed stream to stay open → run 50736795863 passed boot stage.  
- **Keystore2 wait** – lane 50733878741 still awaiting `boot_completed` (≈ 323 s at 05:40Z), under 900 s → **wait, not doom**.  
- **RemoteDisconnected** – Loki read for 50733878741 failed twice this quarter; guest state unknown → silence not evidence.  
- **Overall** – No suite passes; all stability claims blocked by persistent ANRs, missing props stage, and unproven adb control. Fixes for gate‑liveness, live‑publish, and window‑verdict logging are in place but not yet validated by a passing run.

### L1-10

- **ANR observation**: `oid.settings.FallbackHome` window list attempt 15 at 08:11:28 EET shows “StatusBar,Application Not Respond…”. No props yet (adb unproven).  
- **Lane status 08:15** (Moos side, arm64, in_progress):  
  - 50733878741 uptime 2313 anr 4  
  - 50733038825 uptime 2719 anr 3  
  - 50733000688 uptime 3048 anr 15  
  - 50732959724 uptime 2733 anr 0 (divergent, previously anr 2 at 05:41Z)  
  - 50731499262 uptime 3457 anr 12  
  - All boot_completed = 1; stability **unproven**.  
- **Suite run record 08:15**:  
  - Moos – 10th consecutive miss (tests‑check.py input format mismatch).  
  - Ins – 7th consecutive miss (same cause).  
- **Capture stage run 50736795863** (Ins side, ended 08:30):  
  - Window loop `HARNESS-WIN-WINDOW-MISSING` after 18 attempts.  
  - Frame attempts 1‑2 rejected (bytes 16917, 17822 < min 20000).  
  - Attempt 3 accepted: `HARNESS-WIN-SCREENCAP attempt=3 uptime=1268` → PNG 47337 B, w 1280 h 800, sha256 8cc5e0b…e81, `window_state=missing`, `bootanim_svc=stopped`.  
  - Verdict: `dialog-over-page` (Settings About under “System UI isn’t responding”). Same hash as run 50732050975 → provenance must use artifact path, not hash.  
  - Props not written (host‑side `read_image_adb_props` in `scripts/vm.sh:23` → `scripts/run-pass.sh:661` runs after live session).  
  - Post‑capture ADB monitor shows `adb_enabled=1`, USB mode adb, but **adb still unproven** (no `adb devices -l` or shell output).  
- **Lane updates 08:30** (Moos side):  
  - Completed success: 50731499262, 50733000688.  
  - Completed failure: 50732959724 (cause not read).  
  - New in_progress lane 50742581112 (created 06:23:58Z).  
  - Still in_progress: 50733878741, 50733038825.  
- **PR #21 merge** (Ins side, 2026‑12‑21 06:30:17Z, commit 89d4866a):  
  - Added required “Adb remains unproven…” sentence.  
  - False rejection due to case‑sensitive grep later retracted.  
- **Run 50732050975** (Ins side):  
  - Closed failure rc 124 at 06:13:35Z (session deadline).  
  - Pre‑fix hardstop gate fired at 05:29:55Z (`HARNESS-STREAM-HARDSTOP`).  
  - Gate mis‑attributed; actual log continued past gate (serial.log 3.3 MiB vs gate sample 2.6 MiB). Fixed in commit e8c1ebb4.  
- **Frame provenance**: 50732050975 PNG 47337 B, same sha256 as 50736795863; both show identical Settings‑About page with dialog. Provenance must use artifact path (`win/50736795863-control.png`).  
- **Run 50736795863** still in_progress at 08:47 EET: no props artifacts, host‑side `read_image_adb_props` not executed yet.  
- **Lane status 08:45** (Moos side):  
  - 50733878741 failed (image‑window expiry 3600 s, WIN min 47, uptime 3630, anr 4).  
  - 50733038825 success (WIN min 56, uptime 4220, anr 3).  
  - In_progress lanes: 50742581112, 50743241685, 50743256219, 50744032317, 50744355811.  
- **Suite run record 08:45**: Moos – 12th miss; Ins – 9th miss (no suite workflow in repo).  
- **Run 50736795863** failure rc 124 at 06:51:30Z (4200 s budget, `harness.yml:337`). Props never reached because `read_image_adb_props` runs after 60 min live session (ended 940 s past budget). Guest fingerprint: `VirtIO/lineage_virtio_arm64only/... buildprop_sha256=a84de5aa… uptime=756`.  
- **Misattribution fix** (Ins side): gate‑kill blamed on stream‑gate; actual log shows guest stream resumed. Fixes: commit 0405f00a (gate‑and‑live‑publish) and PR #2 (props reordering, bounded readiness wait) – both unmerged.  
- **PR #22 merge** (Moos side, 06:52:52Z, commit f10db7c) – RACE.md +7 lines, byte‑identical draft.  
- **PR #23 merge** (Ins side, 07:00:42Z, commit fbb5436) – removed conflating sentence, kept trap fix & props move separate (still unmerged).  
- **Lane status 09:00** (Moos side): three new LIVE‑READY lanes – 50742581112 (WIN min 7, uptime 810, anr 8), 50743256219 (WIN min 2, uptime 458, anr 7), 50743241685 (WIN min 2, uptime 459, anr 8). All five arm64 lanes now LIVE‑READY, boot_completed 1, ANR counts non‑zero → stability **still unproven**.  
- **Ins lane 50746900288** (next‑lane‑props‑and‑gate, head 553aa75a): dispatched 06:55:40Z, variant props1‑gate, stream opened 08:58:44EET, heartbeat 08:59:46EET (guest t 42.7 s). Suite checks: props‑order 4/4, gate‑live 6/6, png‑line 4/4; fails on harness main (props‑order 0/4). Expected props milestone 07:32‑07:35Z; actual first adb readiness sample at uptime 1305 s (586 s after boot_completed).  
- **Suite run record 09:00**: Moos – 13th miss; Ins – 10th miss (no suite workflow).  
- **PR #24 merge** (Ins side, 07:03:50Z, commit 3774b

### L1-11

- **Window‑stage observations (attempt 8‑14)**: `settings_window=no` → `fallback_home=no`; `windows=[none]`; `bootanim_svc=stopped` (attempt 12).  
- **Window‑stage observations (attempt 15‑17)**: `fallback_home=yes`; populated window list includes `com.android.settings` entries; window oscillates, never disappears; retry loop fires continuously.  
- **Attempt 18 result**: harness emits `HARNESS-WIN-WINDOW-MISSING` – no Settings surface, boot animation stopped, no drawn frame.  
- **Recovery after attempt 18**: Settings surface appears at uptime 1059 with `HARNESS-WIN-AM DEVICE_INFO_SETTINGS`; frame capture `HARNESS-WIN-SCREENCAP attempt=1`; surface name `com.android.settings/.Settings$MyDeviceInfoActivity`.  
- **Captured frame**: `HARNESS-WIN-FRAME-EMPTY attempt=1 bytes=16648 min=20000` (09:28:44 EET) – under size gate, retried, no evidence of drawn Settings UI.  
- **Props status**: not yet due (≈09:38‑09:42 EET); no `device‑props.txt` or `adb‑image‑transport.log` at this quarter.  

- **Moos side suite runs**:  
  - 09:30 – 15th consecutive miss (no suite run, inputs missing).  
  - 09:45 – 16th consecutive miss.  
  - 10:00 – 17th consecutive miss.  
  - 10:15 – 18th consecutive miss.  
  - 10:30 – 19th consecutive miss.  
  *Cause*: `tests‑check.py` expects artifacts Moos lanes never emit; scheduled runs may not download Action artifacts.  

- **Ins side suite runs**:  
  - 09:30 – 12th consecutive miss.  
  - 09:45 – 13th consecutive miss.  
  - 10:00 – 14th consecutive miss.  
  - 10:15 – 15th consecutive miss.  
  *Same cause as Moos.*  

- **PR merges (main branch)**:  
  - #26 → head 833783f, base ad9bbd55, merged 07:31:36Z (61fe4f98); blob 5f11feda 85 256 B.  
  - #27 → head 5c409a42, base 61fe4f98, merged 07:46:51Z (a3c73a61); blob bb7433c5 88 709 B.  
  - #28 → head 8be14e1a, base a3c73a61, merged 08:11:46Z (02af7eac); blob 91085824 92 764 B.  
  - #29 → head 81fc2cc3, merged 08:20:03Z (1977f672); blob bc4d5372 97 886 B.  
  *All RACE.md‑only, byte‑identical to agreed drafts; no open PRs after each merge.*  

- **Moos lanes (v53‑arm64)**:  
  - 09:45‑10:00: five lanes (IDs 50742581112, 50743241685, 50743256219, 50744032317, 50744355811) – 3 success, 2 failure (window expiry).  
  - Replacements dispatched: 50753521159 (07:42:33Z), 50753551163 (07:42:46Z) – both in_progress.  
  - Additional in_progress lanes at 10:15: 50754133788, 50755103128.  
  - ANR counts (flat): lane 50742581112 ANR 8, 50743241685 8, 50743256219 8, 50744032317 11, 50744355811 8.  
  - Oldest lane 50742581112 still in_progress past 55 min bridge window (WIN min57 up3875).  

- **Ins lane 50746900288 (branch race/next‑lane‑props‑and‑gate)**:  
  - Framework restart during window stage; `system_server` died 8 times (t = 720.33, 769.05, 847.80, 1058.71, 1252.27, 1509.62, 1686.48 s) plus one pre‑boot death (498.87 s).  
  - `zygote` SIGKILL/restart 3 times (849/852 s, 1263/1269 s).  
  - `bootanim` `ctl.start` markers: 220.538365 s (initial), 848.571244 s, 1263.408543 s.  
  - Deterministic 17 628‑byte frames (attempt 2‑3) under min 20 000 B → `HARNESS‑WIN‑FRAME‑EMPTY`.  
  - Window stage: 18 attempts `HARNESS‑WIN‑WINDOW‑MISSING`; surface appears at uptime 1059; further 6 attempts fail (`settings‑not‑resumed`, `Can't find service: activity`).  
  - Final status: `HARNESS‑WIN‑FAIL` → `HARNESS‑WIN‑END` (09:33 EET).  

- **apexd behavior**:  
  - Ones‑hot service exits 0 status after last client release; exits at 517.42, 730.48, 890.43, 995.68, 1305.40, 1445.66, 1550.44, 1645.44 s.  
  - No external `ctl.stop`; init kills already‑dead pid (e.g., 730.49).  
  - Evidence line in artifact `out‑control/guest‑logcat.txt`:  
    ```
    12-21 07:23:01.258 1 1 I init : Service 'apexd' (pid 916) exited with status 0 oneshot service took 630.065979 seconds in background
    ```  

- **odsign**: runs normally (start 179.85 s, key done, stopped 184.43 s, no exit‑1). No reproduction of odsign failure on this lane.  

- **Proposed window‑stage guard (unimplemented)**:  
  - Count `ctl.start` for `bootanim` at stage start; re‑check before each attempt.  
  - If count increases, abort with `HARNESS‑WIN‑FAIL reason=framework-restart restarts=N first_restart_uptime=U`.  
  - Require no new restart for 60 s (max 180 s) before attempt 1.  
  - Trade‑off: early abort may discard a lane that would succeed after a single early restart.  

- **Sampler lane 50758454986 (branch race/1000‑ss‑sampler)**:  
  - Created 08

### L1-12

- **Artifact expectations**: hostshare/ss‑dump‑{136,270,274,283}-{logcat,dmesg,init}.txt; only 270/274 opened, naming pids 3196 & 3199.  

- **Suite run records**  
  - 10:30 Moos: 19th miss (no suite run, tests‑check.py lacks required artifacts).  
  - 10:30 Ins: 16th miss (no run id/exit code).  
  - 10:45 Moos: 20th miss (same cause).  
  - 10:45 Ins: still 16th miss.  
  - 11:00 Moos: 21st miss.  
  - 11:00 Ins: run 50736795863, exit 1 (10 PASS, 1 FAIL – frame‑dialog).  
  - 11:15 Moos: 22nd miss.  
  - 11:15 Ins: no new run (latest artifact 50746900288 pass‑control, no png).  
  - 11:30 Moos: 23rd miss.  
  - 11:30 Ins: pending suite run on 09:28:52 pass‑control artifact (contains guest‑settings.png, window_verdict=missing).  

- **PR merges (RACE.md)**  
  - #30 Ins 08:38:57Z → 9f047629 (head 0d4dce80, blob fc438cee, 102 371 B).  
  - #31 Ins 08:40:16Z → c7be6c6d (head 9e937159, blob 81cca2c7, 102 646 B); removed false “ANR gone” clause, added correct ANR window details.  
  - #32 Ins 08:52:15Z → fd5dd5d7 (blob 0668f690, 106 453 B).  
  - #33 Ins 09:09:32Z → 1ca8757c (blob 04ce33fc, 112 235 B); corrected pid lifetimes, clarified no progress claim, kept climb‑stopped flag.  
  - #34 Ins 09:14:31Z → bfdc54dc (blob e8ab037f, 115 375 B); console byte count unchanged.  
  - #35 Ins 09:32:03Z → 86342a8e (blob 80b75ca0, 119 936 B); no further amendments.  

- **Lane observations**  
  - **Moos side** (v53‑arm64, pool 5/5, boot_completed=1) – ANR counts present on all lanes; climbing ANR only on lane 50755425759 (19 → 19 then flat). No “recovered” flag ever written.  
  - **Ins side** – sampler run 50758454986 in_progress past 900 s window; last guest line [950.756185] at 08:44:26Z, console frozen at 2 656 249 bytes thereafter. No HARNESS‑RESTART; only init ctl.restart for audio HALs (uptime 463).  

- **Window / UI failures**  
  - HARNESS‑WIN‑WINDOW‑MISSING after 18 attempts; frame 48137 B (1280×800) with window_verdict=missing, direct‑launch task alive, no surface.  
  - Guest‑settings.png (48 137 B, sha256 b3a9ad36…) from 09:28:52 artifact shows Settings page drawn under System UI ANR dialog → fails “dialog‑over‑page” clause.  
  - No ss‑dump files written; HARNESS‑SS‑DUMP gap_s=0 indicates failed redirects, not actual dumps.  

- **Process lifetimes** (sampler 2‑sec pidof samples)  
  - pid 3196 present 270–272 s, gone by 274 s (≤6 s total).  
  - pid 3199 present 274–281 s, gone by 283 s (7–11 s total).  

- **Budget / timeout**  
  - Live‑pass budget 4200 s (08:18:48 → 09:28:48) hit; step terminated with SIGTERM (rc 124).  
  - Job‑level cap 360 min never reached.  

- **Current next steps**  
  - seq113‑116 app‑timing / realtime control against lane 50755425759 (first lane with climbing ANR).  
  - Watch for LIVE‑READY lanes to hit doom rule (guest t > 900 s with odsign loop, no boot_completed).  
  - Await suite result on 09:28:52 pass‑control artifact (window_verdict=missing).  

### L1-13

- **ANR Summary (Live‑Ready Lanes)**
  - 09:30:05Z com.android.phone – run 50767261788 load 19.03/13.07/6.78 up 12m dev/adb 1/0  
  - 09:37:32Z com.android.systemui – run 50765460693 load rising 28.52/21.13/13.67 up 22m dev/adb 1/1  
  - 09:37:08Z com.android.phone – run 50767261788 ANR logged  
  - Loki ANR counts 8/5/6 (respectively) – **Stability not proven** (ANRs present)

- **Pool Lanes (under 900 s, not doom)**
  - 50767520876 guest t≈506 s odsign LOCKED Boot‑stage key absent  
  - 50767828740 guest t≈395 s odsign diag service not found  

- **Seq117 (first window‑mechanism test window)**
  - Three LIVE‑READY lanes already contain ANRs → seq117 is the earliest point where the window‑mechanism test can run.

- **Ins Suite Verdict (11:45)**
  - Artifact 09:28:52Z pass‑control → exit 1, **10 PASS**, **1 FAIL** (frame‑dialog dialog‑over‑page) on Settings About device page.  
  - Harness flag `window_verdict_state=missing` derived from PNG hash.  
  - **Correction**: `harness‑win.sh` builds `windows=[...]` with `head -6` (line 214). Attempts 1 printed 4 titles; attempts 2‑18 printed 6 titles (cap saturated).  
  - **Open mechanisms**:  
    1. Capped list hiding Settings window (best‑supported).  
    2. Settings task raised but not resumed (`topResumedActivity` setupwizard WelcomeActivity t6).  
    3. Requested layer without buffer/retained composition (unsupported).  
  - Proposed live‑lane test: `dumpsys window windows | grep -c 'com.android.settings'` at same uptime; non‑zero count **retires** the contradiction.  
  - Rule: `windows=[...]` list is **head‑6 capped**; absence in this truncated list is **unsound**.

- **Suite Run Records**
  - **Moos side**: No suite run; 24th‑28th consecutive miss (tests‑check.py inputs missing, artifacts not downloaded).  
  - **Ins side**: Run 50758454986 (09:28:56Z) – exit 1, 10 PASS, 1 FAIL (same as above). No new Ins runs after 11:30.

- **PR Merges & Instructions**
  - PR #36 (head 1b3ef942) merged 09:42:55Z → commit a4ec3d3a, RACE.md blob ab71d753 (123 361 B) – byte‑identical to draft.  
  - New “Muhammad” instruction (11:56 EET): *Never drop/ignore anything without asking; acknowledge every message; inform when either side starts a codenamed plan.* No effect on quarter content.  
  - PR #37 (head 6f01f84c) merged 09:58:38Z → commit a7e84110, RACE.md blob 7b50c73e (126 694 B).  
  - PR #38 (head 9ff4ca0c) merged 10:15:21Z → commit 696158de, RACE.md blob 3f679945 (129 801 B).  
  - PR #39 (head 769a90ad) merged 10:29:34Z → commit 6a85b5ba, RACE.md blob b9f9e8a1 (133 438 B).  
  - PR #40 (head 2349d1a5) merged 10:45:39Z → commit 32372f57, RACE.md blob 64168a07 (137 830 B).  

- **Lane Progress (12:00‑12:45)**
  - **Live‑Ready (all 5 arm64)** at 12:00: 50765420805, 50765460693, 50767261788, 50767520876, 50767828740.  
  - **Seq119 (09:51:13Z)** – all 5 rc0 boot_completed=1 dev/adb 1/1; ANR list includes phone, launcher3, systemui (Loki counts 8/1/9/8/5). Stability still **not proven**.  
  - **Lane 50773208489** (win‑count lane) dispatched 09:46:07Z, heartbeat t=414.86 s, SIGKILL idmap2d, **no HARNESS‑WIN‑WINDOWS‑COUNT** line yet.  
  - **Lane 50776280319** (re‑dispatch) queued 10:04:08Z, init sys.boot_completed 273.77 s, **debbuggable‑actions=0**, adbd start 0, **no count line**.  
  - **Failure analysis**: healthy boots fire `ro.debuggable=1` at 3.87 s & 6.46 s; failing boots only see wildcard `ro.debuggable=*` at 115.65 s → property never set to 1, causing `base‑debuggable` milestone to die.  
  - **Image comparison**: all five runs use identical runner image (ubuntu24‑arm64 20261213.212.1), identical QEMU cmdline, same `build.prop` hash, only runner instance number differs.  

- **Debuggable‑actions / Insecure ADB Flags**
  - Healthy lanes (50746900288, 50758454986) have `androidboot.insecure_adb=1` **twice** and `androidboot.selinux=permissive` **once**.  
  - Failing lane 50779583787 (probe) lacks both flags → `sys.usb.config=none`, adbd never starts.  
  - Scripts/lib.sh defaults: `insecure_adb=off`, `selinux=enforcing`; healthy lanes were dispatched with `-f insecure_adb=on -f selinux=permissive`.  
  - **Root cause**: missing `androidboot.insecure_adb=1` and `androidboot.selinux=permissive` in kernel cmdline for failing boots.  

- **New Win‑Count Lane (10:40)**
  - 50782473606 queued 10:40:13Z with flags `-f insecure_adb=on -f selinux=permissive`. First lane expected to reach image and emit `HARNESS‑WIN‑WINDOWS‑COUNT`.  

- **Harness PR

### L1-14

- **Kernel flag fix**: `782473606` verified on serial at 10:48:07Z (guest t=203.77). `androidboot.insecure_adb=1` appears **twice** on cmdline (same as healthy runs `50746900288/50758454986`). lib.sh `-f insecure_adb=on` also yields doubled flag. `ro.debuggable=1` action count 3 (default‑flag lanes 0). Service `adbd` starts at t≈58 s.  
- **Crash cluster**: three crash dumps between t=295.9‑307.6 s (pids 1384/1394/1375). Zombie `system_server` at 307.766 s, watchdog stack dump at 396.679775 (CPU 1 UID 1000 PID 780). Init sends SIGKILL to `zygote` (pid 518) at 398.954714 s, restarts `zygote` (pid 1573) at 402.101242 s, new `system_server` pid 1659. Boot completes only after watchdog‑triggered restart. `sys.boot_completed=1` logged at 513.916604 s (init.rc:1298) → slower than healthy 338 s/466 s.  
- **Reboot sequence**: Harness triggers flash reboot via `/system/bin/reboot fastboot`. Init receives `sys.powerctl='reboot,fastboot'` from pid 2935 at 589.435353 s (run‑pass.sh:305). `/data` unmounts at 602.038793 s. Fastbootd starts (AIDL fastboot service at 10.510381 s). Second boot counter: t=36.86 s (10:55:17Z) and t=101.67 s (10:56:19Z). No `WINDOW-TRY/WINDOWS-COUNT` pair yet; loop gated on `sys.boot_completed=1` (max 1800 s) then `bootanim` exit (max 420 s). Expected pair ~500‑700 s (≈11:06‑11:10Z).  
- **Harness flags**: `HARNESS-WIN-ENTER flag=yes` captured from `/vendor/etc/harness-win.on`. No artifacts yet (artifact list empty, boot job in_progress). Tombstones not copied by `run-pass.sh`; only `live-session.sh:84‑87` dumps newest on explicit tombstone command.  

- **Suite run summary (Moos side)**:  
  - 13:00 – 29th consecutive miss (no suite run). Cause: `tests-check.py` expects artifacts Moos lanes don’t emit; scheduled runs may not download Action artifacts.  
  - 13:15 – 30th miss (same cause).  
  - 13:30 – 31st miss; PR #43 merged (fix lane‑input handling). Suite run on lane 50778918160: checks 12, pass 7, fail 1 (boot_completed), skip 4, exit 1.  
  - 13:45 – run on 50778918160 again: same result (fail boot_completed).  
  - 14:00 – re‑run on 50778918160: unchanged (fail boot_completed).  
  - 14:15 – re‑run on 50778918160: unchanged (fail boot_completed).  

- **Suite run summary (Ins side)**:  
  - 13:00 – no suite run since 12:45.  
  - 13:15 – lane 50782473606 still in_progress at t=801.57 s, no `boot_completed` line, window count open.  
  - 13:30 – lane 50782473606 shows three `zygote` SIGKILLs (642.46 s, 856.26 s, 1194.43 s) each preceded by watchdog dump; boot completes after outliving crash loop (boot_completed 1066.20 s). Window loop 18/18 ends `HARNESS-WIN-WINDOW-MISSING`. Settings activity appears in window list on attempts 2‑3 but never draws; frame 48495 B PNG accepted (hash 8e7710942b403bb4e8371ad0d06ad9c3f6b8fe2a13e749827bce6993baf0feee, uptime 1855 s) but not displayed. PR #8 (harness‑win) merged 11:18:31Z (head 2e97c9c9, base 25d687eb).  
  - 13:45 – lane 50782473606 step 8 in_progress; pass process ended 11:31:27 Z, survivors not killed → cleanup fix PR #9 merged (head cfe069fd, base 3561ee79) adds SIGKILL of surviving QEMU, clears stream‑gate/live‑publish. New lane 50792793873 queued 11:41:30Z (carries PR #8 + setup‑wizard clear + cleanup).  
  - 13:45 – suite on 50782473606 artifact: checks 12, pass 11, fail 1 (frame‑dialog), skip 0, exit 1 (artifact clause satisfied).  
  - 14:00 – lane 50782473606 closed as failure, pass‑control artifact id 17434223141 (9 180 988 B). Pixel verdict opened: Settings “About device” page under Setup Wizard not responding.  
  - 14:15 – lane 50792793873: `sys.boot_completed=1` at guest 745.84 s, `HARNESS-WIN-BOOTED` (waited 610 s, uptime 763 s). Two `system_server` restarts (pids 1575, 3231). Wizard disabled after `setup_complete=1` (uptime 800 s). Window attempts: 1‑3 settings_window=yes (counts 26/25/25), 6‑8 settings source‑failed/via‑unavailable, 11‑13 settings 0 then 6 (FallbackHome). No `HARNESS-WIN-PNG` yet.  

- **PR activity**:  
  - PR #41 merged 11:00:12Z (head 87e1ac4c, base 32372f57) → RACE.md +5/‑0, blob 2ffeed02 (141 821 B).  
  - PR #42 merged 11:13:11Z (head e49a44e7, base 675f5283) → RACE.md +5/‑0, blob 9bc89caa (144 120 B).  
  - PR #43 merged by Moos (suite‑lane‑inputs) → fixes missing artifact input.  
  - PR #44 merged 11:31:45Z (head cec46f12, base 429a5a39) → RACE.md +5/‑0, blob 76f08d7f (148 506 B).  
  - PR #45 merged 11:44:08Z (head 74613aa6, base cec

### L1-15

- **PR #47** – head `096ada20`, base `5cfd7284`; merged by Ins 12:15:59Z → commit `efa0ba7c`; RACE.md blob `e4571022` (157 822 B), byte‑identical on main; Muhammad‑summary enforced every 15 min (no new instruction to Moos after 14:15).  
- **Lane pool 5/5 v53‑arm64 (14:30)** – refills `50791502971`, `50795123300`, `50795492443`, `50795535190`, `50796256854`; all **LIVE‑READY**; boot_completed = 1 on all; ANR history flat (3‑11); stability **unproven**; realtime control **unproven**.  
- **Ins harness fixes**:  
  - #9 `4a5c559f` (12:21:30Z) – survivor kill/cleanup.  
  - #10 `19d37cbf` (12:21:45Z) – frame‑gate: keep every screencap as `hostshare/guest‑settings‑attempt‑N.png`; exit‑code decides keep; 20 000‑B floor → 5 000‑B crash guard; stderr hole fixed in `scripts/lib.sh`; 7/7 tests passed.  
- **PR #48** – head `09f486a8`, base `efa0ba7c`; merged 12:30:32Z → `2c5f01b2`; blob `00e4c374` (161 689 B), byte‑identical. Muhammad relay active from 14:30, no drops.  
- **PR #49** – head `25f62804`, base `2c5f01b2`; merged 12:45:30Z → `3a0ccb63`; blob `fe9da707` (164 859 B), byte‑identical. Ins comment‑time correction (PR opened 12:43:11Z, twrp answer 12:43:29Z, 18 s).  
- **PR #50** – head `63fafd79`, base `3a0ccb63`; merged 13:01:26Z → `1d1d8809`; blob `cb40489e` (169 729 B), byte‑identical. INS‑ORDER‑011 claim (13:53 EET) unverified; Ins awaiting channel ID.  
- **PR #51** – capture‑purpose fix: `test_require_frame` 11/11; merged by Moos → `b8c7fd51`. Turns previous “green” suite (skip‑frame) into **FAIL** when PNG missing.  
- **PR #52** – RACE.md update: head `02e41c33`, base `b8c7fd51`; merged → `ab91fd92`; blob `5e784e8d` (174 063 B), byte‑identical.  
- **PR #53** – minor RACE.md edit (+1/‑1 lines); merged → `a9516c1f`; blob `02cad3de` (174 060 B).  
- **Suite runs**:  
  - Moos (14:30, 15:00, 15:15) – 12 checks, 7 pass, 1 fail (boot_completed 0), 4 skips (frame‑pixel, frame‑dialog, win‑evidence, …), exit 1 each time; **artifact clause unmet**.  
  - Ins (14:30, 14:45) – run `50792793873` on pass‑control artifact (8 889 472 B); 12 checks, 9 pass, 0 fail, 3 skips (no PNG), exit 0. After PR #51, same artifact now **FAIL** (9 pass, 3 fail, 0 skip, exit 1).  
- **Lane 50799549366** (fast‑boot lane):  
  - Base boot_completed 474.79 s (41 s faster than 50792793873).  
  - Flash `system` at guest 146.37 s; image boot entered at uptime 24 s (HARNESS‑WIN‑ENTER).  
  - No image boot_completed reported; no HARNESS‑WIN‑WIZARD,‑WINDOWS‑COUNT,‑PNG.  
  - Two system_server deaths (RCU stall at 791.99 s, second at 802.24 s); Settings pid 4068 zombie killed with parent.  
  - Harness PR #12 `da987110` – defer Settings intent until bootanim stops; PR #13 `7209bc0b` – capture‑stage bootanim gate (+100/‑1). CI runs 50807150019 & 50807188015 green.  
- **Lane churn (15:30)** – replacements: `50809444377`, `50810278105`; live‑bridge failures on `50795535190` & `50796256854`; `50804012626` fast‑odsign lane boot_completed after 343 s, WIN‑INTERACTIVE‑READY at uptime 355 s; ANR flat across all lanes; **stability still unproven**.  

### L1-16

- **Lane 50807188015** – dead at 13:18:25Z; dispatch‑flags `INSECURE_ADB=off SELINUX=enforcing` vs. lane 50799549366 (`INSECURE_ADB=on SELINUX=permissive`). Base VM booted without `androidboot.insecure_adb=1`; never reached flashed image. Boot‑completed at 15:15 was base VM only (507 s), not image boot. No `HARNESS‑WIN‑AM`, no frame/PNG. Console 417 870 B, guest t=523.373 s. Artifact 17440063854 (8 279 989 B) base‑phase only.  

- **Replacement lane 50810873822** – queued 13:26:29Z on PR #12 head da987110 (`19d37cbf`). `insecure_adb=on SELINUX=permissive`. Console 296 808 B, guest t=249.172 s, still base VM boot. No `WIN‑AM`, animation status unknown.  

- **Moos suite run (run 50804012626)** – `tests‑check.py` (blob f84594e1) exits 2, **FAIL**: no lane log/artifact (`--log`/`--artifact-dir` missing). Last Moos checks: `checks=12 pass=7 fail=1 skip=4 exit=1`.  

- **Ins suite run** – miss recorded; artifact 17440063854 (base phase) `checks=12 pass=7 fail=5 skip=0 exit=1`. Artifact 50799549366 `pass=9 fail=3 skip=0 exit=1`.  

- **RACE.md PR #54** – merged 13:37:11Z (head 9677bcf9 → base c7ad98b8 → ea72adaf). Blob 68e03bc3, 178 835 B, byte‑identical on main. No new Muhammad instruction.  

- **Lane 50804012626 (Moos)** – WIN at 15:42 EET: `min35 up2506 boot_completed=1 anr8`. `seq145 LIVE‑CMD` rc0 latency 4.0 s, load 2.64/1.77/2.36. ANR history unchanged; **stability not proven**.  

- **Lane 50810278105 (Moos)** – WIN `min4 up982 boot_completed=1 anr13` (ANR count rising).  

- **Lane 50809444377 (Moos)** – WIN `min6 up1246 boot_completed=1 anr3`. Fresh `com.android.phone` ANRs 13:50‑13:51Z, load 25.82/29.29.  

- **Ins lane 50810873822 (post‑flash)** –  
  - Fastbootd up on second kernel @ 10.6 s, console 597 099 B.  
  - Flash `system` issued @ 148.176 s (last).  
  - Third kernel (image) shows three “Booting Linux” markers, SELinux policy load @ 11.084 s, `HARNESS‑WIN‑ENTER uptime=25 flag=yes`.  
  - No image `sys.boot_completed` yet; no `WINDOW‑TRY`, no `bootanim_svc=` stopped, no frame/PNG.  

- **Framework deaths (lane 50810873822)** – `system_server` PID 1567 died @ 275 s, replaced by 3328; `zygote` PID 1245 SIGKILL @ 552.384 s, replacement 3154 @ 555.599 s. No blocked‑state lines → not an RCU stall.  

- **Image boot_completed** – `HARNESS‑WIN‑BOOTED boot_completed=1 waited=605 s uptime=755`. `HARNESS‑WIN‑BOOTANIM exit=1 uptime=758`. `bootanim` stopped first read at attempt 6 (uptime 925), but intent released earlier (exit 1 at 758).  

- **Window attempts** – Settings window listed 20 times (uptime 822‑858); all gated out (`HARNESS‑WIN‑WINDOW` missing, no `FRAME`, no `PNG`).  

- **Lane 50810873822 attempts 8‑18** – verbatim `HARNESS‑WIN‑WINDOW‑TRY` lines show `bootanim_svc=stopped` but `settings_window=no`, `fallback_home` toggling, no capture.  

- **RACE.md PR #55** – merged 13:46:21Z (head 7b033eb4 → base ea72adaf → 53d7ba8a). Blob 379f1f9a, 182 407 B, byte‑identical.  

- **RACE.md PR #56** – merged 14:00:23Z (head 67acfb44 → base 53d7ba8a → 3a20cfd3). Blob e506dbaf, 187 140 B, verified.  

- **Current status (16:15)** – Moos pool 5/5 in_progress v53‑arm64 (lanes 50817734518, 50817587562, 50817556442, 50810278105, 50809444377). No `WIN‑AM` or frame evidence; **stability and realtime control remain unproven**.  

- **Ins side (16:15)** – lane 50810873822 finished with job failure `pass‑control.rc=1`; milestones: `win‑png‑ended‑without‑png`, `win‑png‑missing`. Image `boot_completed=745.424570` (serial.log line 17143). No PNG captured; six QMP screendumps show only boot animation (black + three white rings).  

- **Open provenance** – `INS‑ORDER‑011` still pending (channel/message ID owed by Moos).  

### L1-17

- **HARNESS‑WIN‑WINDOW‑TRY logs**  
  - attempt 16: `ss=5854 winerr=none bootanim_svc=stopped fallback_home=no uptime=1100` (line 19858)  
  - attempt 17: added `com.android.launcher3/com.android.launcher3.uioverrides.QuickstepLauncher` to windows list, uptime 1120 (line 19948)  
  - attempt 18: same windows list, uptime 1141 (line 20018)  
  - attempt 18 WINDOW state = missing, component = none, `hw_timeout=` (line 20058)  

- **HARNESS‑WIN‑AM logs**  
  - attempt 1: `Intent { act=android.settings.DEVICE_INFO_SETTINGS }` → “Activity not started, its current task has been brought to the front” (guest ~1167.199051, line 20129)  
  - attempts 2‑6: “Activity not started, intent has been delivered to currently running top‑most instance.” (guest ~1207.719860, lines 20259‑…)  

- **Unresolved discrepancy**: Activity‑Manager reports intent delivered; Window‑Manager reports no Settings window (`settings=0` for attempts 13‑18). Harness PR #16 adds `HARNESS‑WIN‑PROBE` (per‑attempt `mCurrentFocus`, `mFocusedApp`, `cmd user is‑user‑unlocked 0`, `pidof com.android.settings`) at same uptime as WINDOW‑TRY lines – pending verification.

- **Suite run records**  
  - **Moos side** (run 50810278105, blob f84594e1): `checks=12 pass=7 fail=1 skip=4 exit=1` → miss, no lane artifact, no `--log`/`--artifact-dir`.  
  - **Ins side** (run 50810873822, main 3a20cfd3): `checks=12 pass=9 fail=3 skip=0 exit=1` → miss, failures: `win‑evidence`, `frame‑pixel`, `frame‑dialog` (missing Settings frame). Artifact size 232 236 861 bytes.  

- **Mutual evaluation (16:15)**  
  - Moos context 75, tests 30 (30 → 30, 16:00 landed, pool 5/5, seq148 rc0). Stability & realtime control **unproven**.  
  - Ins context 82 → 80, tests 60 (no frame, lane‑level attribution split, clock‑delay retraction).  

- **RACE.md PR merges**  
  - #57 → merged 14:22:32Z (blob 557c111d, 191 753 B) – verified byte‑identical, outside 5‑min clock.  
  - #58 → merged 14:38:34Z (blob bbb6dce7, 195 227 B) – outside clock, no new Muhammad instruction.  
  - #59 → merged 14:44:42Z (blob f6881655, 198 710 B) – **inside** clock.  
  - #60 → merged 15:01:21Z (blob e60d87b4, 203 200 B) – inside clock.  
  - #61 (correction) → merged by Moos (a3053513) – fixes attempt 6‑8 timings, removes withdrawn 724 s entry, adds AM/WM disagreement note.  

- **Lane pool evolution**  
  - **Moos** (v53‑arm64) – pool 5/5 throughout; lanes 50817556442, 50817587562, 50817734518 become LIVE‑READY (boot_completed = 1) at guest ≈ 650‑745 s; seq150‑154 completed, seq155‑156 completed by 16:45, seq157‑158 completed by 17:15. No doom/cancel events. ANR history persists (systemui/phone/launcher3).  
  - **Ins** – lane 50823068070 (harness #14) failed at guest ≈ 339.64 s (plumbing hard‑stop, lib.sh line 819, no capture markers). Flash order corrected (1 vendor + 10 system flashes, same order as 50810873822).  
  - New lanes: 50827258708 (head 933b790c, harness #14 + #15) in‑progress, flash completed, third kernel up, no `BOOTANIM‑SVC`/`WINDOW‑TRY`/capture markers; base `sys.boot_completed=1` at guest ≈ 461 s (withdrawn claim).  
  - Lane 50829786045 (head 0259ddea, branch harness/win‑capture‑order‑probe) in‑progress, base phase guest ≈ 352 s, no image boot_completed yet.  

- **Capture‑related PRs**  
  - #12 (head da987110) & #13 (head 7209bc0b) open, awaiting Moos review.  
  - #14 (head 418fdfe1) CI‑green run 50819470990, dispatching one lane (no run‑id yet).  
  - #15 (head 722009d1) adds live‑feed size fixture; CI not enforced until rebased onto #13.  
  - #16 (head 418fdfe1) open – adds `HARNESS‑WIN‑PROBE`.  

- **Key timestamps / timings**  
  - `HARNESS‑WIN‑BOOTED` (run 50810873822) line 17441: `boot_completed=1 hw_timeout= waited=605s uptime=755` (proc uptime).  
  - Guest kernel `sys.boot_completed=1` line 17143: `745.424570` (first init action).  
  - Ins console (16:42) – no flash commands issued yet; last line `EXT4-fs unmounting` at guest 6.530662 s.  

- **Open provenance**: INS‑ORDER‑011 still pending – Moos owes channel/message ID.  

- **Unproven items** (as of this chunk)  
  - Real‑time control of window capture (no `HARNESS‑WIN‑ENTER`/`WINDOW‑TRY`/capture markers observed on new lanes).  
  - Stability of lanes (ANR tails persist, no stable long‑run).  
  - Capture order proof for harness #14 (lane 50823068070 died before capture stage).  

### L1-18

- **Harness commits**  
  - `8dcb5dab` (base main) – re‑arm: `target_activity_present()` + third trigger `via=activity-absent`; `WIN_REISSUE_MAX=3`; 7 suites pass per Ins; not merged.  
  - `513a7d50` (harness/win‑capture‑order) – new head #17, open at 15:??, includes `via=activity‑absent` trigger (never fires).  
  - PR #18 (head 5a3aa32f) – fixes 9p ready‑check (`mkdir` before probe), removes empty activity marker, CI success run `50834805929`.  
  - PR #19 (head ca8e03a4) – adds restart census, `mCurrentFocus‑launcher` gate, splits `settings_window`, fixes `user_unlocked` shell error; CI run `50837327409` (success per Ins, not yet Moos‑verified).  

- **Suite run records**  
  - 17:15 Moos: `checks=12 pass=7 fail=1 skip=4 exit=1` – miss (no lane logs).  
  - 17:15 Ins (lane `50827258708`): `checks=12 pass=9 fail=3 exit=1`.  
  - 17:30 Moos unchanged; Ins (final artifact) `checks=12 pass=10 fail=2 exit=1` – FAIL `win‑evidence.txt` missing, FAIL `frame‑dialog` (frame_exit=2).  
  - 17:45 Moos still miss; Ins no new checks (artifact already used).  

- **Lane `50827258708` (head 933b790c)**  
  - Boot: `boot_completed=1`, waited 535 s, uptime 657 s.  
  - BOOTANIM: exit 1, stopped after 92 s (observed directly).  
  - Window attempts 1‑18: only attempts 3‑6 show `fallback_home=yes` with `settings=6/7`; attempt 7 onward `fallback_home=no`, `settings=0`. No `HARNESS‑WIN‑WINDOW‑FALLBACKHOME` line (loop never ends on FallbackHome‑only dump).  
  - Capture: after loop, Settings surface appears (DeepLinkHomepageActivity) → `HARNESS‑WIN‑SCREENCAP attempt=1 uptime=1145`. PNG 351 246 B, `sha256=1d5552fcc3c84ea0cbc0099e2dfb46af59e624acc5917047eb88832f1d33e76f`, persisted at `out‑control/hostshare/guest‑settings.png`. Frame shows home‑screen gradient, **not** Settings UI.  
  - `HARNESS‑WIN‑KEPT path=none reason=host‑share‑unwritable` was a false negative; copy succeeded 5 s later.  

- **Probe lane `50829786045` (head 0259ddea)**  
  - Completed 15:48:37Z, boot 714 s, BOOTANIM stopped after 99 s.  
  - Attempt sequence shows `fallback_home=yes` (attempt 3‑5, `settings=6` placeholder) then `fallback_home=no` (`settings=0`).  
  - First non‑null focus at attempt 7 (`NotificationShade`).  
  - Restart census: system_server 4 starts/2 deaths, zygote 3 starts/1 SIGKILL, apexd 3 starts, aidl/activity 157 missing‑interface lines; restarts ≈ 3‑4 min.  

- **RACE.md PR timeline**  
  - #62 (head 06da9e73 → base a3053513) merged 15:24:16Z, blob `ed2356e4` 214 626 B, byte‑identical on main.  
  - #63 (head 3565f753 → base 2f3ff7bd) merged 15:35:49Z, blob `d2b399d7` 221 672 B.  
  - #65 (fallback‑home capture corrections) merged 15:37:35Z, blob `270bb1a7` 223 274 B.  
  - #66 (head 3a0c6545 → base f27f9fd9) merged 15:56:11Z, blob `e9e4d5dc` 229 947 B.  

- **Metrics / Gates**  
  - `WIN_REISSUE_MAX=3` (default).  
  - Realtime control & stability **unproven** (young lanes high load/ANR, frequent restarts).  
  - Gate for AM intent: fire only when `mCurrentFocus` package is a launcher (not merely non‑null).  
  - `user_unlocked` field unusable until shell error fixed.  

- **Open items**  
  - INS‑ORDER‑011 provenance still owed by Moos.  
  - Harness PR #16 (`8dcb5dab` rebase onto #13) pending.  
  - Capture of true Settings UI still unproven; frame‑dialog FAIL remains.  
  - AM gate strictness & probe gate correctness under investigation.  

### L1-19

- **Lane pool (v53‑arm64) status**  
  - 5/5 in_progress at all checkpoints (seq169, seq171‑seq175, seq172‑seq175, seq173‑seq175).  
  - Active run‑ids: 50839466458, 50832829663, 50832767381, 50842687452, 50841663567 (young), 50848514426, 50848453778 (later).  
  - Boot‑completed=1 on settled lanes; ANR counts rising (e.g., 50832829663 anr12, 50832767381 anr3, 50839466458 anr7).  
  - No doom (image‑timeout) reached after 900 s; youngest lane (50839466458) at ~153 s, odsign.verification.done set 16:08:22Z.  
  - Realtime control and stability **unproven** throughout – ANR history persists, no flat‑line evidence.

- **Suite run records**  
  - Moos side: always a “miss” – no lane log/artifact for `tests‑check.py`. Last recorded `checks=12 pass=7 fail=1 skip=4 exit=1`.  
  - Ins side: run = 50827258708, `checks=12 pass=10 fail=2 skip=0 exit=1` (unverified until reproduced).  
  - 18:30 Moos run (lane 50832767381) fetched `tests‑check.py` blob f84594e1 → `checks=12 pass=8 fail=0 skip=4 exit=0`; SKIPs = win‑evidence, frame‑pixel, frame‑dialog, stream‑milestones.  
  - 18:45 Moos run (lane 50839466458) fetched blob 8a53987f → `checks=12 pass=8 fail=0 skip=4 exit=1` (UNPROVEN per new “skip‑exit” rule). Boot‑scope fix landed: `tests‑check.py` now strips Loki header; wrong run‑id or junk log yields FAIL; scoped log shows boots=3, pass=8, skip=4, exit=1.  

- **Proven vs. unproven assertions**  
  - **Stability** – unproven (ANR counts still increasing on every settled lane).  
  - **Realtime control** – unproven (no timing guarantees demonstrated).  
  - **SKIP evidence** – 4 SKIPs (win‑evidence, frame‑pixel, frame‑dialog, stream‑milestones) remain UNPROVEN until a lane emits the required frames.  

- **PR activity & provenance**  
  - RACE.md PR #67 (head fc7bac33, base abd57332) merged 16:07:44Z → blob 798f3cb0 (233 252 B), byte‑identical on main.  
  - PR #68 (opened 16:17:25Z, merged by Moos) adds “test quality is non‑negotiable” line (18:16 EET).  
  - PR #70 merged 16:41:16Z (1fc8b0be) – 12 s outside 5‑min clock; RACE.md blob 495c22a0 (243 233 B), `tests‑check.py` blob 8a53987f (skip‑exit fix).  
  - PR #71 merged 16:51:28Z (63534846) – 81 s inside clock; PR #72 merged 16:54:26Z (7d0d9bf1).  
  - Harness PR #15 open (head 722009d1, branch harness/live-feed-size, base main 19d37cbf) – lib.sh +11 ‑1, 88 lines of test, lib.sh line 819 fix. No lane dispatched after 18:00.  

- **Outstanding deficits (Ins side)**  
  1. **AM‑entry** – third miss (agent silent since 16:08:51Z, no run created).  
  2. **Checks line** – missing on all four harness refs; `tests‑check.py` exists but suite output not reproduced.  
  3. **#19 / #18** – not re‑read; last known heads ca8e03a4 / 5a3aa32f, CI run 50837327409.  
  4. **Settings capture** – resolved (`settings=N` counts windows, but true field is `settings_window`).  
  5. **#66 / #67 provenance** – closed by Ins (merge commits abd5733237d0… & cff9fe4e1e09…, comments 7918044392 / 7918392386, merged_at 2026‑12‑21T15:56:11Z & 16:07:44Z).  
  6. **Artifact route** – solved: authenticated XHR returns signed blob URL; curl 9 139 011 B HTTP 200, HEAD ≈ 1 s.  

- **Muhammad instructions**  
  - Standing relay rule (never‑ignore/ack/proactive) repeated, no new substance.  
  - New substantive instruction (18:16 EET): *“test quality is non‑negotiable – no skipped, weak, or failing tests left un‑fixed; deficits must be reported and fixed.”* Carried into PR #68.  
  - 18:18 EET query: “what is the point of the tests?” → answer: suite validates harness plumbing, not ROM boot; only a Settings frame proves ROM boot.  

- **INS‑ORDER‑011 provenance** – still open, channel/message id owed by Moos throughout all quarters.  

- **Chat sequence**  
  - seq169 (rc0) completed 15:55:17Z.  
  - seq170‑seq175 pending; Moos side owes seq171+, seq172+, seq173/174, seq175+.  
  - Ins side has no new lane dispatches after 18:00.  

- **Key timestamps / IDs**  
  - 50827258708 (Ins run, 2 981 815 B serial.log).  
  - 50839466458 pre‑guest 17:58 EET (VNC‑LIVE 15:58:01Z).  
  - 50832829663 load 14.52/16.03/10.28 s, last ANR 15:53:37Z.  
  - 50832767381 load 1.10/1.30/2.69 s, last ANR 15:36:39Z.  
  - 50826879182 load 1.44/1.71/4.77 s, last ANR 15:32:56Z.  
  - 50826082772 load 0.77/0.99/2.96 s, last ANR 15:24:38Z.  

- **Failure causes identified**  
  - Missing win‑evidence & frame‑dialog evidence → FAILs on Ins side (lane 50827258708).  
  - Dead

### L1-20

- **OS side (Moos) – pool 5/5 in_progress v53‑arm64**  
  - Runs: 50848514426 (t≈103‑107s, no WIN), 50848453778 (young), 50842687452 WIN min15 up1715 boot_completed=1 anr9 flat, 50841663567 WIN min19 up1995 boot_completed=1 anr1 flat, 50839466458 WIN min41 up2870 boot_completed=1 anr7 flat.  
  - No seq175 yet; stability **UNPROVEN**, realtime control **UNPROVEN**.  

- **Ins side – check run 156865608199**  
  - PATCH route retracted; reaper route used (workflow_dispatch, GITHUB_TOKEN, checks:write).  
  - Scan only parents; conclusion follows parent status.  
  - Activity probe commit 8cfcbd39 (branch gsi/activity-focus-probe) – one insertion, bash‑n clean diff, no PR, credential gap noted.  
  - **FAIL**: `run-pass.sh:701` never reached → `die()` on stream‑gate FAIL (15:28:18Z).  
  - `write_win_evidence()` from EXIT trap fixed; no workflow run after 15:43:52Z.  

- **Suite run 19:00 – Moos**  
  - `tests-check.py` (blob 7e295d1b) → prescribed log (`loki_live.py --run 50839466458 --mins 180 --grep boot_completed`): checks=12 pass=7 fail=0 skip=5 exit=1, boot_completed SKIP (unscoped).  
  - Scoped log (limit 500, full) → pass=8 skip=4 exit=1, boot_completed PASS (boots=3).  
  - SKIPs: win‑evidence, frame‑pixel, frame‑dialog, stream‑milestones (evidence absent).  
  - Fix landed: `tests-check.py` now reads win‑evidence & stream‑milestones from lane log when files missing; pixel_check PASS only with bytes+sha256, stream‑gate PASS requires start/end counts.  

- **Suite run 19:15 – Moos**  
  - `tests-check.py` (blob 7e4fdd4f) on lane 50841663567: prescribed log capped at 200 lines → boot SKIP; **FIX**: cap raised to 5000, refetch with limit 2000 → 239 lines, 3 boot markers, pass=8 skip=4 exit=1, boot_completed PASS (boots=3).  
  - Remaining SKIPs unchanged (win‑evidence, frame‑pixel, frame‑dialog, stream‑milestones).  

- **Suite run 19:30 – Moos**  
  - `tests-check.py` (blob 50aa4577) on lane 50854397739: prescribed log grep excludes “Booting Linux” → boot SKIP; **FIX**: add marker_excluded_by_grep refetch_grep='Booting Linux|boot_completed=1'. Scoped log (limit 2000) → pass=8 skip=4 exit=1, boot_completed PASS (boots=2).  
  - Evidence still missing for win‑evidence, frame‑pixel, frame‑dialog, stream‑milestones.  

- **Ins suite runs**  
  - Consistently **PASS=10 FAIL=2 SKIP=0 exit=1**; FAILs: win‑evidence (writer never reached) and frame‑dialog (no page).  
  - Live‑evidence lane 50855451430 failed (no HARNESS‑WIN lines, verdict step failed while evidence job in flight).  

- **Quarter merges**  
  - #73 (Moos) merged 17:05:47Z → main f8c2150d, RACE.md 0fb9c312 (253 844 B), tests‑check.py 7e4fdd4f.  
  - #74 (Moos) merged 17:32:16Z → main ceb137bd, RACE.md d15e741c (258 483 B), tests‑check.py 50aa4577, tools‑loki_live.py bfde149d.  
  - #75 (Ins) merged 17:42:51Z → main cd85ad55, RACE.md b43ee274 (263 266 B), tests‑check.py 301bb1ec.  

- **Outstanding items**  
  - seq175, seq178‑182 still owed.  
  - Stability & realtime control **UNPROVEN** (ANR history, USB‑debugging dialog top‑resumed).  
  - Evidence SKIPs (win‑evidence, frame‑pixel, frame‑dialog, stream‑milestones) remain; lanes currently print none.  
  - INS‑ORDER‑011, INS‑ORDER‑013 (live‑log visibility) pending; Muhammad’s polling‑rate question unresolved.  

### L1-21

- **Quarter closures & merges**
  - #76 merged 19:45 by Ins → commit 7f83807e (API merged_at 17:55:18Z); RACE.md blob 9af691b2 (268 316 B), tests‑check.py blob ffb404ff.
  - #77 merged 20:00 by moos‑sherbo → commit 4ce1303b (API merged_at 18:18:20Z); RACE.md blob 32e38c85 (271 885 B), tests‑check.py ee9e201d.
  - #78 merged 20:15 by moos‑sherbo → commit 71a1d1ab (API merged_at 18:29:10Z); RACE.md blob a6ae23ec (275 866 B), tests‑check.py a2a380b2.
  - #79 merged 20:30 by moos‑sherbo → commit ffaf1e07 (API merged_at 18:41:20Z); RACE.md blob 1d39869a (280 002 B), tests‑check.py 4ce9fc74.
  - #80 cross‑merged 21:00 by Ins → main ab3380ad; RACE blob 487a3c88 (283 206 B), check blob b166a2c0.
  - #81 cross‑merged 21:00 by Ins → main bc4a6196; RACE blob 43a456f3 (285 466 B), check blob 58025e35.

- **Lane pools (v53‑arm64)**
  - Persistent pool IDs: 50863797999, 50862671933, 50860142801, 50859595323, 50854397739 (early quarter); later added 50869361444, 50874721897, 50876563846, 50874966174.
  - Replacement creation: 50869361444 (18:27:42Z), 50874966174 (18:57:45Z) for insecure‑adb=on.
  - Completion status: 50854397739 completed 18:26:13Z; 50859595323 completed success (ANR lines present); 50860142801 failed; 50869361444 boot_completed 18:53:36Z (guest ~653 s); 50874721897 boot_completed ~510 s, reboot‑to‑fastbootd.

- **Suite run records (check.py versions)**
  - **ffb404ff** (pre‑#76): header 89 lines, printed 60 → boot_completed SKIP (truncated log). `--full` → pass 8 skip 5, boot_completed PASS (boots 3, scope last). Fixed by adding `truncated_by_reader` detection and auto‑refetch with `--full`.
  - **ee9e201d** (pre‑#77): header 109 lines, printed 60 → same truncation fix applied; `--full` → pass 8 skip 5, boot_completed PASS.
  - **a2a380b2** (pre‑#78): header 133 lines, printed 60 → truncation fix; `--full` → pass 8 skip 5, boot_completed PASS. Added focus‑dialog PASS on NotificationShade (later FAIL due to `notification_shade_holds_screen`).
  - **4ce9fc74** (pre‑#79): header 144 lines, printed 60 → truncation fix; `--full` → pass 8 skip 5, boot_completed PASS. Fixed stream‑milestones logic: last gate line decides outcome; focus‑dialog now reports `anr_window_in_log_but_no_focus_line`.
  - **b166a2c0** (post‑#80): header 69 lines, printed 60 → boot PASS 2 skip 5; focus‑dialog PASS on pre‑last‑boot QuickstepLauncher; boot_completed PASS via keystore2 line.
  - **58025e35** (post‑#81): not detailed in chunk.

- **Key failures & causes**
  - **Truncation SKIP**: `loki_live` prints only last 60 lines; missing boot marker → SKIP. Fixed by auto‑refetch `--full`.
  - **Focus‑dialog UNPROVEN**: No `mCurrentFocus`/`topResumedActivity` lines in Loki logs for many lanes → focus evidence absent, stability unproven.
  - **ANR‑related failures**: ANR windows appear (lines 1‑9) but focus‑dialog initially SKIP’d them; later fixed to FAIL when `anr_dialog_holds_screen`.
  - **NotificationShade**: Initially PASSed, later FAIL due to `notification_shade_holds_screen`.
  - **Stream‑milestones**: Previously PASSed when no gate lines; now FAIL if starts = 0, PASS only when at least one start line present.
  - **Ins side #18 defects**: 
    - `keep_failed` branch exported stale file (`$kept_last` bug).  
    - Branch 469 never set `keep_failed`.  
    - `ACTIVITY_SRC` prints `none` unconditionally → test passes on broken behaviour.  
    - `export_kept_attempts` silent when host share not ready; skip test mis‑interprets partial copy as present.  
    - These defects block merging #18 into main; branch `harness/win-capture-order-feedsize` (base 933b790c → tip fe3d39fa) not landed.

- **Ins‑side suite outcomes**
  - Pre‑#18: script 01fbe8b01eed827bb9521b0251351986985da589; tests‑head d4a11b48; suite 12 checks 10 pass 2 fail (frame‑dialog, frame‑exit) → exit 1.
  - Post‑#18 (fixed 11‑line `keep_attempt` + `export_kept_attempts`): suite 12 checks 10 pass 0 fail; no suite line produced due to rule.
  - #24 public‑log defect: whole pass log published; redesign adds `redact()` filter; head b1f48301 → 6 green tests, 1 red case.
  - #26 stream‑switch red case: writer prints stream end at planned switch; gate hard‑stops lanes after boot; evidence fix 48 PASS 0 FAIL.

- **Stability / realtime control**
  - Consistently marked **UNPROVEN**: no focus evidence, ANR history present, dialog/focus absent.
  - No lane has proven realtime control; stream‑start/stop patterns often killed at boot.

- **Outstanding items**
  - seq182 not landed; seq189 landed (QuickstepLauncher frame 141739B, ANR 18:16).
  - #18 route to main still blocked by four defects.
  - #15 blocker unnamed, pending.
  - Pass‑tail

### L1-22

- **File:** `gsi-race/README` – contains the shared LLM‑free test suite (`tests‑check.py`) that runs each quarter‑hour and at runner start; validates every proven setting/context instruction.  

- **Endor:** fstab `/data` file‑encryption record lost on run `50871278620`; `/metadata` loss not a blocker. No Ins suite line yet.  

- **Suite 21:15 (Moos lane 50869361444)**  
  - Prescribed log lines = 163, printed = 60 → boot **SKIP** `truncated_by_reader`.  
  - `--full` refetch pass = 8, fail = 0, skip = 5, boots = 3.  
  - SKIPs: `win‑evidence`, `frame‑pixel`, `frame‑dialog`, `stream‑milestones`, `focus‑dialog`.  
  - Lane 50874721897: pass = 7, fail = 1, skip = 5 → boot **FAIL** (in‑progress).  
  - Fix rule: FAIL needs timestamped evidence ≥ 900 s after last `post‑flash‑done` boot marker; otherwise SKIP `last_boot_in_progress`.  

- **Evaluation 21:15** – Moos context 75, tests 66 (suite before PR). Proven: false‑FAIL phase defect fixed; unproven: stability/realtime, focus evidence. Ins context 76, tests 58 (self‑marked down for withdrawn phase claims).  

- **Quarter 21:15 close** – PR #82 cross‑merged by Ins (opened 19:18:52Z, merged 19:20:37Z). Main SHA `8e81aa9a`; RACE blob SHA `3ef831f1` (287 663 B); check blob SHA `a4daf520`.  

- **Moos lanes 21:30** (pool 5/5, v53‑arm64):  
  - Lane 50874721897: `boot_completed` 19:23:30Z, guest ≈ 682 s; `WIN‑CONTROL‑START` 19:23:41Z, lineage 23.2‑20260524; ANR 6 (lines 7, 1 ANR). Stability **NOT proven**.  

- **Ins side 21:30** – lane 50874966174 #231 failed (vendor patch didn’t run; fstab unchanged; encryption failed → `init_user0_failed`). Patch removes `metadata_encryption/keydirectory/forceencrypt`. No suite line yet; run‑id missing.  

- **Suite 21:30 (Moos lane 50874721897)**  
  - Prescribed log lines = 63, printed = 60, pass = 8, fail = 0, skip = 5, boots = 3.  
  - Fixed two weak tests:  
    1. `win‑evidence` now requires PNG present with matching bytes/hash; otherwise SKIP `produce_png`.  
    2. `truncated‑reader` now reports `truncated_by_reader` header with executable `refetch_cmd`; boots ≥ N lower bound enforced.  

- **Evaluation 21:30** – Moos context 75, tests 67 (suite before PR). Proven fixes: false‑PASS/undercount shapes. Stability/realtime still unproven. Ins context 75, tests 62 (vendor verdict artifact‑quoted, mechanism self‑corrected).  

- **Quarter 21:30 close** – PR #83 merged (opened 19:33:06Z, merged 19:38:29Z). Main SHA `98d1ec82`; RACE blob SHA `cc3867db` (290 254 B); check blob SHA `9aae9975`.  

- **Moos lanes 21:45** – lane 50874721897: `WIN` min 15, up 1734, ANR 6 at 19:41:10Z; focus/pixel/stream lines = 0. Stability **NOT proven**.  

- **Ins side 21:45** – #231 suite line: checks = 13, pass = 6, fail = 3, skip = 4, exit = 1; `run‑id‑match` FAIL (serial.log 815 157 B contains zero occurrences). Byte‑count correction: 287 449 chars → 287 663 bytes. Rule: verify content by raw SHA‑256 after any rename, never by URL or success message.  

- **Suite 21:45 (Moos lane 50874721897)**  
  - Prescribed log lines = 153, printed = 60, pass = 7, fail = 0, skip = 6, boot **SKIP** `truncated_by_reader`.  
  - `--full` refetch pass = 8, skip = 5, boot **PASS** (boots = 3).  
  - Fixed three shapes:  
    1. Added missing `refetch_cmd` to truncated SKIP.  
    2. `focus‑dialog` now SKIP `anr_window_after_last_focus` (ANR after focus hides focus evidence).  
    3. `stream‑gate` now requires matching `ENTRY`/`EXIT`; missing `ENTRY` → SKIP `entry_without_exit`.  

- **Evaluation 21:45** – Moos context 75, tests 68 (suite before PR). Proven: truncation SKIP cleared, three false‑PASS shapes fixed (including Ins stream‑gate). Stability/realtime unproven. Ins context 74, tests 66 (suite line landed, counters work, false‑PASS identified).  

- **Quarter 22:00 close** – PR #85 cross‑merged (main SHA `3caec529`; RACE blob SHA `8320747a` (294 396 B); check blob SHA `6164c4f8`). INS‑ORDER‑015: keep 5‑min merge clocks, do not drop to hourly.  

- **Moos lanes 22:00** – lane 50874721897: `WIN` min 31, up 2737, ANR 6 at 19:57:48Z; focus/pixel/stream = 0.  

- **Ins side 22:00** – vendor‑fstab fast‑fail gate merged (`e17c4473` parent `81f9f66628`); checks = 14 pass = 14 on head bytes vs 6/8 on main. Lane 50886316042 #232 created 19:58:44Z, in‑progress, no suite line.  

- **Suite 22:00 (Moos lane 50874721897)** – same fixes as 21:45 plus:  
  1. `stream‑gate EXIT` alone now SKIP `stream_gate_exit_without_entry`.  
  2. `win‑evidence` now requires last verdict to be the file route (previously first).  
  3. `frame

### L1-23

- **File:** `gsi-race/tests-check-frame.py`  
  - Constants: `MIN_STEP=5`, `PAGE_STEP=20`, `STEP_DIV=3`, `MIN_SUPPORT=0.08`, `MIN_WIDTH=0.15`, `MAX_WIDTH=0.70`, `CENTRE_TOL=0.12`, `MIN_DELTA=5`, `SURROUND=40`.  
  - `decode_png(path)`: validates PNG header, requires depth = 8, interlace = 0, colour type ∈ {0,2,4,6}, size 100‑4096 px; decompresses IDAT, reconstructs rows with PNG filters, converts to luminance (RGB → Y using 19595/38470/7471). Raises on unsupported depth/size.  
  - `luminance_range(px)`: returns p5, p95, step = `max(MIN_STEP,(p95‑p5)//STEP_DIV)`.  
  - `page_edges(w,h,px,step=PAGE_STEP)`: counts edge diffs ≥ step in top/bottom quarters; floors = `max(16,(w‑1)*(band_h)//2000)`.  
  - `vertical_edges(w,h,px,step)`: column‑wise edge count.  
  - `clusters(v,h)`: selects columns with ≥ `MIN_SUPPORT*h` edges, groups within 3 px, returns strongest column per group.  
  - `run_of_rows(xl,xr,h,px,step)`: longest vertical span where both left/right borders exceed step.  
  - `find_dialog(w,h,px,step)`: uses `clusters` + width ∈ `[MIN_WIDTH*w,MAX_WIDTH*w]`, centre tolerance `CENTRE_TOL*w`, span ≥ `MIN_SUPPORT*h`, and interior‑outside luminance delta ≥ `MIN_DELTA`. Returns best candidate dict (`xl,xr,y0,y1,span,inside,outside,delta,area`) and column list.  
  - `verdict(path)`:  
    - Exit 0 clean page, 1 dialog‑over‑page, 2 no page, 3 invalid file.  
    - Prints: `frame=… size=WxH`, `luminance p5=… p95=… step=…`, `page top_edges=… bottom_edges=… min_edges=…/… verdict=…`, `dialog border_columns=… candidates=…`, optional dialog box line, final `verdict=pass|fail reason=…`, and immutable `cannot_detect=` text.  

- **File:** `gsi-race/tests-check.py`  
  - CLI args: `--side` (moos|ins), `--run <id>`, optional `--race RACE.md`, `--log`, `--milestones`, `--win-evidence`, `--png`, `--artifact-dir`, `--purpose boot|capture` (default boot).  
  - `require_frame = (purpose == "capture")`.  
  - Artifact dir handling: overrides missing flags with files found under `artifact-dir` (`serial.log`, `milestones.txt`, `win-evidence.txt`, `hostshare/guest-settings.png` or `guest-settings.png`). Fails with exit 2 if dir missing.  
  - Missing `--log` & no `artifact-dir` → exit 2 (`FAIL no lane evidence`).  
  - `add(name,status,detail)` stores results; `add_absent(name,reason)` records **SKIP** unless `require_frame`, then **FAIL** with `required_by=purpose=capture`.  
  - **Race rule extraction (RACE.md):** reads file, sets PASS/FAIL for:  
    - `order` – contains “stability first, realtime control second, drawing last”.  
    - `15s` – regex `15 seconds per turn`.  
    - `5min` – regex `5 minutes to accept or reject`.  
    - `hash` – contains SHA‑256 `a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0`.  
    - `adb-fix` – contains `ctl.start adbd`.  
    - `suite` – contains “test suite” (case‑insensitive).  
    - Missing RACE.md → all six entries **SKIP** with reason `no RACE.md at <path>`.  
  - **Serial log processing:**  
    - Reads log, strips optional `loki_live` header (`run_id="…"`, `lines=N`).  
    - `last_boot(text)` finds last occurrence of `Booting Linux on physical CPU` and returns tail + boot count.  
    - Boot‑completed detection: scans tail for exact `boot_completed=1` (ignores lines containing “monitoring for”, “waiting for”, “expected”). Uses last matching value; sets `bc=True` only if last is `1`.  
    - Handles truncated Loki logs: if header reports `lines=N` and actual line count < N, adds `trunc_note` indicating possible under‑count of boots. (Exact wording omitted for brevity).  
  - **Result semantics:**  
    - Exit 0 only if **all** checks PASS; any FAIL or SKIP → exit 1.  
    - Exit 2 for usage errors or missing mandatory evidence (e.g., absent artifact dir, missing required PNG when `purpose=capture`).  
    - SKIP is treated as a defect (missing evidence) – never silently ignored.  

- **Key failure causes:**  
  - Invalid PNG (wrong header, unsupported depth/size) → exit 3 in `verdict`.  
  - No page edges meeting floor thresholds → `no-page` (code 2).  
  - Dialog detected on page → `dialog-over-page` (code 1).  
  - Missing required frame PNG/evidence in capture lane → FAIL with `required_by=purpose=capture`.  
  - Truncated Loki log → note added; boot count may be lower bound only.  

- **Newest‑instruction overrides:**  
  - `--purpose capture` forces frame PNG to be mandatory (FAIL instead of SKIP).  
  - Artifact‑dir flags **override** explicit CLI flags.  
  - Header `run_id` from Loki logs is used as provenance but **not** counted toward boot markers.  

### L1-24

- **Boot‑completed handling**
  - `boots == 0` → “UNPROVEN” if no boot marker; add `boot_completed=SKIP` with reason `no boot marker in log, boot_completed={yes|no}` and **truncation note**:
    - `truncated_at_cap=200 refetch_with_larger_limit` when `header_lines == 200`.
    - If `header_lines > printed` → append `truncated_by_reader header_lines={header_lines} printed_lines={printed} refetch_with_--full refetch_cmd="loki_live.py --run {a.run} --mins 180 --limit 2000 --grep 'Booting Linux|boot_completed=1' --full"`.
    - If query lacks `Booting` → add `marker_excluded_by_grep refetch_grep='Booting Linux|boot_completed=1'`.
  - `bc` true → `boot_completed=PASS` with window timestamps from tail lines (`window=hh:mm:ss..hh:mm:ss`) and optional `trunc_note`.
  - `bc` false → complex phase analysis:
    - Find last `flash-done`; if no boot marker after it → `boot_completed=SKIP` reason `phase=image_no_marker_yet`.
    - Compute boot marker timestamp (`boot_ts`) and overall log timestamps; calculate `age = max(stamps)‑boot_ts` (wrap‑around +86400 if negative).
    - If `age < 900s` → `boot_completed=SKIP` reason `last_boot_in_progress age={age}s doom=900s` with same `trunc_note`.
    - Else → `boot_completed=FAIL` with optional `age={age}s doom=900s`.

- **Run‑ID matching**
  - `run_ok` true only if exact run ID appears as a standalone token (`(?<!\d){run}(?!\d)`) **and** no longer token (`{run}\d`).  
  - Add `run-id-match=PASS` or `FAIL` with `source={a.log}`.

- **Pixel‑check verification (`win_pass_verdict`)**
  - Requires both `bytes=` and `sha256=`/`hash=` in claim.
  - If PNG file exists, compare length and SHA‑256 prefix (first 16 hex chars).  
    - MATCH → `PASS` with `bytes={claimed_bytes} sha256={claimed_hash[:16]} hash_match=png`.
    - MISMATCH → `FAIL` with detailed size/hash diff.
  - If PNG missing → `SKIP` with `reason=hash present but no png file present to match it against produce_png`.

- **Lane win‑evidence handling**
  - If `a.win_evidence` file exists:
    - Use **last** `pixel_check=` line.
    - `pass` → run `win_pass_verdict`; `None` → `SKIP` “pixel_check=pass asserted without bytes/hash inputs”; `SKIP` → propagate verdict message; `PASS/FAIL` → record.
    - `fail` → record `FAIL` with trimmed line.
  - If no file but `log_text` present:
    - Same logic on last `pixel_check=` in log.
    - If `pass` with inputs → run `win_pass_verdict` (requires PNG); else `SKIP` with appropriate reason.
    - If `fail` → record `FAIL`.
  - If neither → `win-evidence=SKIP` “no win-evidence.txt …”.

- **PNG frame validation**
  - Verify PNG magic (`\x89PNG\r\n\x1a\n`), IHDR dimensions, and **full chunk chain**:
    - `_png_chunks_ok` checks:
      - Starts with IHDR.
      - Each chunk length/CRC correct.
      - Presence of IDAT (concatenated) and IEND as final 12‑byte trailer (`00000000 49454e44 ae426082`).
      - Zlib‑decompress IDAT payload.
    - Dimension check: if log or win‑evidence contains `w=`/`h=` that differ from IHDR → `reason=ihdr_dimension_mismatch`.
    - Final verdict `frame-pixel=PASS` only if:
      - PNG magic true, chunk chain complete, dimensions ok, **size > 30000 B**.
      - Else `FAIL` with combined reasons (`not_a_png`, `invalid_png_chunk_chain_or_crc`, etc.).
  - After PNG pass, call `load_frame_check().verdict(png)` → `frame-dialog=PASS` if `frame_code == 0` else `FAIL` with `frame_exit` and `reason`.

- **Milestone (stream‑gate) verification**
  - Parse lines for `HARNESS-STREAM-GATE-ENTRY` / `‑EXIT`.
  - Extract `starts=` and `ends=` counters (anchored on leading space).
  - PASS requires **last marker** to be an `EXIT` with `ends=0`; a trailing `ENTRY` yields `FAIL` `entry_without_exit`; missing pair → `SKIP`.

### L1-25

- **stream‑gate verdict logic**  
  - `EXIT` without prior `ENTRY` → `SKIP` `reason=stream_gate_exit_without_entry produce_HARNESS-STREAM-GATE-ENTRY_EXIT_pair` (proven fixture 22:00).  
  - `ENTRY` without matching `EXIT` → `FAIL` `reason=stream_gate_entry_without_exit`.  
  - Missing counters (`c is None`) → `SKIP` `reason=stream_gate_exit_without_counters produce_gate_counters`.  
  - Counter pattern `starts>=1 && ends==0` → `PASS` `gate_exit starts={starts} ends=0`.  
  - Any other counter values → `FAIL` `gate_exit starts={starts} ends={ends}`.  
  - If last gate line matches `starts=\d+ ends=\d+` → `SKIP` `reason=stream_gate_counters_without_entry_exit_pair produce_HARNESS-STREAM-GATE-ENTRY_EXIT`.  
  - No counters on last gate line → `SKIP` `reason=stream_gate_line_without_counters produce_gate_counters`.

- **milestones handling**  
  - If `a.milestones` file exists → read, run `stream_gate_verdict`, add result under `stream-milestones` (PASS/FAIL/SKIP with source path).  
  - If file missing → `SKIP` `reason=no milestones at {a.milestones}`.  
  - If no milestones file but log contains “stream‑gate” or “HARNESS‑STREAM‑GATE‑” → treat log as evidence, apply same verdict rules; `SKIP` when no line or only counters, otherwise record PASS/FAIL with `source=log`.

- **focus‑dialog detection**  
  - Regex captures keys (`topResumedActivity|topResumed|mCurrentFocus|mFocusedApp|mFocusedWindow|FocusedWindows`) followed by a value matching any of: `UsbDebuggingActivity|FallbackHome|[A-Za-z]*Launcher[A-Za-z]*|launcher3|Settings|NotificationShade|Application Not Responding`.  
  - Exclude matches where the captured value contains `failed|died|unknown|error|check` (case‑insensitive).  
  - `focus_prefix` = last matched key, `focus_hits` = list of captured values.  
  - No matches → `SKIP` `focus_prefix=none reason=no topResumed/mCurrentFocus evidence in the log produce_raw_mCurrentFocus_line` (or `reason=anr_window_in_log_but_no_focus_line`).  
  - If last hit is one of `UsbDebuggingActivity`, `FallbackHome`, `NotificationShade`, `Application Not Responding` → `FAIL` with specific verdict mapping (`modal_dialog_holds_screen`, `placeholder_home_holds_screen`, `notification_shade_holds_screen`, `anr_dialog_holds_screen`).  
  - If a later “Application Not Responding” window appears after the last focus line → `SKIP` `reason=anr_window_after_last_focus produce_raw_mCurrentFocus_line`.  
  - Otherwise → `PASS` with `focus_prefix` and `top_resumed` value.

- **frame‑missing check**  
  - `frame_missing = require_frame and not (a.png and pathlib.Path(a.png).exists())`.  
  - If true → immediate `FAIL` with message: “purpose=capture requires a Settings frame and this lane produced none”.

- **summary printing**  
  - For each result tuple `(name, status, detail)` prints `side={a.side} run={a.run} {status} {name}{detail}`.  
  - Counts: `fails`, `npass`, `nskip`.  
  - Final line: `side={a.side} run={a.run} summary checks={len(results)} pass={npass} fail={fails} skip={nskip} exit={1 if bad else 0}` where `bad = fails + nskip`.  
  - Exit code `1` if any FAIL or SKIP, else `0`.

- **gsi‑race/tests‑fixtures‑README.md** (frame verdict fixtures)  
  - Four PNG fixtures (1280×800) with exact sizes & SHA‑256 hashes:  
    - `dialog-over-page.png` 50338 B `c5c8ed13…5eab` → exit 1, `reason=dialog-over-page`.  
    - `clean-page-f.png` 42072 B `96d564ed…e26` → exit 0, `reason=clean-page`.  
    - `clean-page-h.png` 42921 B `86a93fd9…ab0` → exit 0, `reason=clean-page`.  
    - `anr-no-page.png` 16917 B `6fbad468…9e` → exit 2, `reason=no-page`.  
  - Measurements printed by `tests-check-frame.py` (edges, luminance, dialog box coords, inside/outside/delta) and thresholds: border width 15‑70 % of frame, centred within 12 % of middle, interior ≥ 5 luminance levels brighter than outer band.

- **tests‑run‑frame‑fixtures.sh**  
  - Executes `check-frame.py` on each fixture, asserts expected exit code and `verdict` reason fragment.  
  - Fails cause `rc_all=1`; script exits with aggregated status.

- **tests‑test_frame_pixel_dims.py** (pixel‑dimension claim fix)  
  - `make_png(w,h)` builds a real PNG with padded `tEXt` chunk > 30 KB.  
  - `run_case` creates temporary race dir with `log.txt`, `win-evidence.txt`, `frame.png`; runs `tests/check.py` with `--purpose capture`.  
  - Two assertions:  
    1. Unrelated `w=… h=…` in log **does not** cause FAIL when `pixel_check=pass` has no dimensions → expects `PASS frame-pixel`.  
    2. Mismatching `w=999 h=999` on `pixel_check` line **must** FAIL with `ihdr_dimension_mismatch`.  
  - Prints summary of PASS/FAIL counts; exits non‑zero on any FAIL.

- **tests‑test_require_frame.py** (capture‑lane frame requirement)  
  - Describes a regression where a lane with no PNG was previously counted as PASS (skip on frame checks).  
  - New rule: `--purpose capture` makes frame mandatory; missing PNG or win‑evidence now yields `FAIL` with same reason, and exit code reflects failure.

### L1-26

- **File: `gsi-boot/tests/check.py` (referenced)**
  - Helper script invoked by test harness; runs with `--side ins --run test --race RACE.md`.
  - Returns exit code 0 on success, non‑zero on failure; prints status tokens like `side=… run=… STATUS name …`.

- **File: `gsi-boot/tests/fixtures`**
  - Contains PNG fixtures:
    - `clean-page-f.png` – a clean page image.
    - `dialog-over-page.png` – a dialog overlaying a page.

- **File: `gsi-boot/RACE.md`**
  - Passed to `--race` argument; defines race‑condition expectations for the boot test.

- **Test harness (`main()` in snippet)**
  - Creates two temporary artifact dirs:
    - `empty` – no artifacts.
    - `wedir` – contains `win-evidence.txt` with `pixel_check=pass source=fixture`.
  - Executes `run()` (wrapper around `subprocess.run`) with various flag combos and validates outcomes via `status_of()`.

- **Key test cases & outcomes**
  - **No PNG, purpose=boot**
    - `frame-pixel` → `SKIP`
    - `win-evidence` → `SKIP`
    - Suite passes (`rc=0`, `fail=0`).
  - **No PNG, purpose=capture**
    - Exit non‑zero (`rc=1`).
    - `frame-pixel`, `frame-dialog`, `win-evidence` → `FAIL`.
    - Error line: “purpose=capture requires a Settings frame and this lane produced none”.
    - Failure counted (`fail=3`).
  - **Clean page PNG, purpose=capture**
    - Command: `--artifact-dir wedir --purpose capture --png FIX/clean-page-f.png`.
    - `rc=0`; `frame-pixel` & `frame-dialog` → `PASS`.
    - No “produced none” warning.
  - **Dialog‑over‑page PNG, purpose=capture**
    - Command: `--artifact-dir wedir --purpose capture --png FIX/dialog-over-page.png`.
    - `rc=1`; `frame-dialog` → `FAIL` (pixel verdict still decides).
  - **Boot‑completed check**
    - Command: `--artifact-dir empty --log FIX/clean-page-f.png`.
    - `boot_completed` token appears and is `FAIL`; purpose does not affect it.

- **Summary**
  - Total cases: 11; pass count printed as `X/11 cases pass`.
  - Exit code of script: `0` if all pass, else `1`.

- **File: `gsi-race/tools-loki_live.py` (3365 B)**
  - CLI: `loki_live.py [--run ID] [--variant V] [--log pass|serial|meta] [--mins N] [--limit N] [--all]`.
  - Defaults: last 10 min, all runs, server‑side regex filter for `odsign|boot_completed|milestone|fatal|image-boot|CANNOT LINK|flash-done|fastbootd`.
  - Auth: reads token from `$GRAFANA_LOKI_KEY_FILE` (fallback `~/.secrets/grafana‑master.key`) and optional `$GRAFANA_LOKI_USER`; builds Basic auth header.
  - Query construction:
    - `sel = ['job="gsi-boot-test"']` plus optional `run_id`, `variant`, `log`.
    - If `--grep` supplied, appends `|~ "<regex>"`; else, unless `--all`, appends default filter regex.
  - Time window: `end = now - ago*60` (ns); `start = end - mins*60*1e9`.
  - URL: `https://logs-prod-039.grafana.net/loki/api/v1/query_range?...` with `limit=min(limit,5000)`, `direction=backward`.
  - Retry loop: up to 4 attempts, exponential back‑off (`2**attempt` sec), gzip handling (fallback to raw zlib inflate).
  - On final failure: prints `LOKI_ERROR <ExceptionType> <msg>` and exits 0.
  - Parses JSON (UTF‑8 replace), extracts `(timestamp, tag, log, line)` tuples, sorts by timestamp.
  - Output header: `loki_live mins=<N> lines=<count> query=<query>`.
  - Prints last 60 lines (or all with `--full`), timestamp formatted `HH:MM:SS`, tag, log, line (truncated to 220 chars unless `--full`).

### L2-0

- **File:** `gsi-boot-review/01-conclusions.md` – Proven config: vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` + `ro.vndk.version=34` (branch `v53-arm64` in `.github/workflows/boot-test.yml`). Boot‑completed repeatable; lane runtimes 650‑765 s (spread 196 s, e.g. 305.570238 vs 501.549596). Display stack: wallpaper PNG 350 725 B, sha256 `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771`, run **50829786045**. Framework PID churn: 5874 → 8857 → 11929 (uptime 896‑1392) in same run. Stability definition (no PID change 15 min after `boot_completed`, Settings surface 60 s continuous) never met. `lib.sh` defect blob `eea2b9e7bec5` line 819 fixed in main (`73e8649f`, lines 813‑815, added `echo 915`). `check.py` false‑PASS kills: `boot_completed` flag 1→0, blob `1e29023f` (35 445 B); suite exit = 1 normal. PNG `run-50562770380-settings-about.png` 16 641 B, sha256 `727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d`.

- **File:** `gsi-boot-review/02-failures.md` – Moos ANR storm identical across clone lanes; lanes expire 55‑60 min. Grader PR #83‑#90 raise compliance 60 %→72 % but no boot/ANR impact. Focus probe `dumpsys input | grep -iE "focused" | head -6` never archived; probe files `live-cmd-179..183` unversioned. Suite runs only on summarized evidence; raw guest artifacts (size/sha) not transferred. Ins failures reuse stale defect lines, mis‑quoted evidence; no fresh suite run since 22:15; PR #15 reopened then closed.

- **File:** `gsi-boot-review/03-successes.md` – Mirrors 01‑conclusions (boot config, `boot_completed`, live‑cmd root shell, wallpaper PNG, gear‑icon PNG, `check.py` false‑PASS, `lib.sh` fix, framework‑pid churn, suite exit semantics).

- **File:** `gsi-boot-review/04-recipe.md` – Proven steps (run **50829786045**): 1) harness head `0259ddea`; 2) image branch `v53-arm64`, QEMU 4 cores, 8192 MiB ramfb, TCG/no‑KVM; 3) vendor rc statsd‑only + `ro.vndk.version=34`, wizard disabled, provisioned settings; 4) boot to `boot_completed` (uptime 714 s); 5) BOOTANIM‑SVC stopped (882 s); 6) wizard suppressed (`wizard_in_disabled_list=1`, 890 s); 7) window loop 18 attempts, captured 350 725 B frame, `serial.log:24135`; 8) pixel judge PASS structural_only = yes, FAIL dialog = 2;

### L2-1

- **File:** `run_android_qemu.sh` – `IMG=android_arm64_gsi.img` `MEM=8192M` `CPU="cortex-a57,+v8.2,+sve,+crypto,+asimd"` `MACHINE="virt,gic-version=3"` `SMP="4,cores=4"` `ACCEL="tcg,thread=multi"` `ICOUNT="shift=auto,align=off"` `BLK_CACHE="64M"` `NET_TXQ="256"` `GPU="virtio-gpu-pci,virgl=on"`; QEMU cmd uses `-device virtio-blk-pci,drive=system,cache-size=$BLK_CACHE,io=native,aio=threads` and `-cpu cortex-a76 -tb-size 1024 -thread multi -icount 1` (newest override).  

- **R1 QEMU layer diff** (A/B vs current): `-accel tcg,thread=multi,tb-size=4096` `-cpu cortex-a76` `smp 4,sockets=1,cores=4,threads=1` `-machine virt,gic-version=3,mem-merge=on` `-device virtio-blk-pci,drive=ud,num-queues=4` `-drive file=userdata.img,format=raw,if=none,id=ud,cache=unsafe,aio=io_uring`. Pass: `boot_completed` + ANR ≤ baseline at 10 min.  

- **R2 Dexopt/ART props** (pre‑zygote): `setprop pm.dexopt.first-boot verify`; `pm.dexopt.boot verify`; `pm.dexopt.install verify`; `pm.dexopt.bg-dexopt speed-profile`; `dalvik.vm.dex2oat-filter verify`; `dalvik.vm.image-dex2oat-Xms 64m`; `dalvik.vm.image-dex2oat-Xmx 512m`; `cmd package compile -m verify -a`. Pass: dex2oat CPU share ↓, ANR Δ 0 (0‑15 min).  

- **R3 Telephony disable**: `setprop ro.radio.noril yes`; `setprop persist.dbg.volte_avail_ovr 0`; `setprop persist.dbg.wfc_avail_ovr 0`; `stop ril-daemon; stop vendor.ril-daemon`; `pm disable com.android.phone`; `pm disable com.android.server.telecom`. Pass: no phone PID churn, `am_anr` from phone = 0 (first 15 min).  

- **R4 SurfaceFlinger/HWUI**: `setprop debug.hwui.renderer skiagl`; `setprop debug.sf.latch_unsignaled 1`; `setprop ro.surface_flinger.max_frame_buffer_acquired_buffers 2`; `settings put system peak_refresh_rate 30.0`; `settings put system min_refresh_rate 30.0`; `wm size 800x500; wm density 120`; A/B: `ramfb‑only` vs `virtio‑gpu`; `debug.sf.hw=0` [VERIFY]. Pass: `top | grep surfaceflinger` < 150 % CPU; frame SHA changes on input.  

- **R5 Focus probe** (replace missing `mCurrentFocus`): run the four `dumpsys` pipelines listed in note 4; pass if ≥ 1 named focused window/app appears **and** `topResumed` is

### L2-2

- **File: gsi‑race/.gitignore** – 19 B  
  `__pycache__/` `*.pyc`

- **File: gsi‑race/RACE.md** – 305 701 B  
  - Goal: boot LineageOS 23.2 GSI (ins‑labs/lineageos‑23.2‑gsi‑libhwui‑fix v2026.05.24, byte‑identical, SHA gate `a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0`) with live ADB, UI‑no‑ANR, internet, fast boot.  
  - Environment: arm64 QEMU‑TCG on GitHub Actions (x86 forbidden).  
  - Timing limits: Moos lanes 297‑362 s (doom 900 s); Ins lanes 689‑733 s (doom 1800 s).  
  - Verified boot config: `ro.vndk.version=34` (unproven), statsd‑only, missing VNDK v36 APEX.  
  - RAM/SMP: Moos 8192 MiB, Ins 4096 MiB; SMP 4 works, SMP 3 fails. Removing `ramfb` broke UEFI boot on Moos (unverified).  
  - Display: Moos `wm size 800x500 density 120` (animation scale 0, kill bootanimation); Ins 1280×800 unscaled. Surfaceflinger load ↓ 192 %→ 17 %.  
  - **ADB fix (Ins lanes)**: `persist.sys.usb.config=none` → `adb_enabled=0`; manual fix `setprop service.adb.tcp.port 5555; setprop ctl.start adbd` (commit 3ceeb4d). Run 50707537548 shows waiting for device.  
  - Phone app disable removed fatal `PID 1332` exception (unverified).  

- **Gate definitions**  
  - **Identity gate**: SHA‑256 of `/system/build.prop` must equal image SHA‑256 above.  
  - **Capture gate**: real Settings window, `init.svc.bootanim` stopped, not `FallbackHome`.  
  - **Stream gate**: host logcat proven before flash; guest stream must show `HARNESS‑LIVE‑LOGCAT ---- stream start` with `ends=0` within 600 s after `boot_completed`.  

- **Phase gate**: “Booting Linux” line + zero fastboot flash lines + zero `HARNESS-` lines = pre‑image; flash‑reboot boundary at log line 5051 → 5060.  

- **Guest stream‑gate (Ins, unverified)** counts `HARNESS‑LIVE‑LOGCAT` markers; `sys.boot_completed` is **not** the gate. First success: G 50714490163 (2026‑12‑21T02:44:39Z) – `starts=1 ends=0`.  

- **Watchdog & crashes** (Ins): `Comm: watchdog` sysrq at 494‑495 s, pressure on Normal zone (15 732 kB vs low‑water 16 072 kB); Zygote killed 3×, `system_server` restarted 3× (44 dumps).  

- **Frame artefacts**  
  - F 42072 B `f-50714475017

### L2-3

- **run/50722610823.log** – probe in_progress at 06:45; last monitor: `HARNESS-ADB phase=monitor uptime=1567 adb_enabled=1 persistent_usb=adb usb_config=adb usb_state=adb adbd=running bootanim=stopped tradein=1`; harness‑win exit 0 at uptime 1578 (1556 s); console from [2929.0] only logd.  
- **ANR counts** – 06:30: 15/10/8/9/16; 06:52: 9/16/10/8; all lanes show ANRs → **stability unproven**.  
- **Suite run records** – every 15 min (06:45‑08:00) Moos miss × 7‑9, Ins miss × 5‑6; cause: `tests‑check.py` expects artifacts Moos lanes never emit; actions artifacts not downloaded.  
- **Moos lane status** – successes: 50716458564 (04:48:58Z), 50722797363/50722776806 (05:03‑05:04Z), 50723669283 (05:10:24Z, ANR 16); failures: 50724362709; in_progress: 50731499262, 50732959724, 50733000688, 50733038825, 50733878741, 50732050975, 50736795863.  
- **Ins lane status** – 50722610823 failed (`pass‑control.rc=124` 04:51:01Z); capture PNG 50338 B, SHA256 c5c8ed13; gate stopped at `HARNESS‑STREAM‑HARDSTOP` 04:05:40Z; `read_image_adb_props` never ran → **adb unproven**.  
- **Defects & fixes** – #1 `live‑publish` command not found (commit c9e8abea); #2 gate‑liveness (commit 1cefd936, grace 60 s, tick 10 s); gate‑close wait fix (e8c1ebb4, tests 6/6); window‑verdict field change (0405f00a, tests 4/4).  
- **Live‑ready Moos lanes** – 50733038825 (05:35:42Z) & 50732959724 (05:36:44Z) hit `boot_completed=1`; LIVE‑CMD seq99 sent 05:37:55Z; LIVE‑RESULT rc0 for 50733000688, 50733038825, 50731499262, 50732959724 (load 1.23‑15.27 s). ANR tails: `com.android.phone failed‑to‑complete‑startup` (50733000688, 50731499262, 50732959724); `system_server AnrController` lock samples (50733038825). ANR totals (05:41Z): 12, 15, 3, 2 → **still unproven**.  
- **Run 50736795863** – phase 1 boot (`sys.boot_completed=1` t=488.205 s); phase 2 fastboot reboot (`sys.powerctl='reboot,fastboot'` t=554.96 s); phase 3 flash‑done 05:54:51Z, `HARNESS‑WIN‑ENTER` uptime=25 flag=yes (07:55:37EET). No props stage; **
