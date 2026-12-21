# Model consult — NVIDIA + Cohere — 2026-12-21 22:02 EET order

Prompt sent (full context/status/evidence, code-only demand, adb-key authorization excluded):
`model-consult-prompt-20261221.txt`. Raw: `model-consult-raw-nvidia-cohere-20261221.md`,
`model-consult-raw2-nvidia-cohere-20261221.md`.

## Reachability (evidence, not memory)
- NVIDIA catalog read OK (33 ids incl. nemotron-3-ultra-550b-a55b, qwen4-35b-a3b,
  glm-5.3-flash, kimi-k3.1-pro). Chat: nemotron-ultra HTTP error, qwen4 + nemotron-lightning
  returned `null` content, glm/minimax timed out 180–240s, gemma-3-12b HTTP error.
  Matches CONNECTOR.md known entitlement defect (catalog reads, inference 404/hang).
  **No NVIDIA solution obtained; none ignored — route is broken account-side.**
- Cohere catalog OK. `command-a-03-2025` answered (5128 chars, below).
  command-a-reasoning + command-r-plus timed out (helper 60s), command-a-plus returned
  non-text content (helper KeyError). One usable model answer.

## Cohere command-a-03-2025 — verbatim substance, ranked as given
1. ANR storm: kernel `androidboot.hardware=goldfish` [VERIFY]; props
   `persist.radio.disabled=true`, `persist.dbg.volte_avail_ovr=0`, `persist.dbg.wfc_avail_ovr=0`;
   `pm.dexopt.first-boot=0`, `pm.dexopt.bg-dexopt-limit=0` [VERIFY — values suspect, see audit];
   `dalvik.vm.image-dex2oat-Xms=64m/-Xmx=512m`; QEMU
   `-accel tcg,thread=multi,tb-size=4096 -cpu cortex-a76 -smp 4,sockets=1,cores=4,threads=1 -machine virt,gic-version=3,mem-merge=on`;
   `debug.sys.long_anr_timeout=30000` [VERIFY]. Pass: boot <900s, <5 ANR.
2. SF CPU: `debug.sf.hw=0`, `debug.hwui.renderer=skiagl`,
   `ro.surface_flinger.max_frame_buffer_acquired_buffers=2`, `debug.sf.latch_unsignaled=1`,
   `persist.sys.sf.native_mode=3` [VERIFY], ramfb only, `debug.sf.refresh_rate_cap=30` [VERIFY].
   Pass: SF <150%.
3. Focus: `dumpsys activity top | grep FOCUSED` when mCurrentFocus absent.
4. Capture: minicap headless `-P 800x500@120 -S` [VERIFY Android16 compat].
5. Realtime: scrcpy+websockify, `input tap`, sendevent, pinggy `ssh -R 80:localhost:6080`.
   (scrcpy/websockify command as given is wrong shape; corrected below.)
6. Stability script: input latency + frame time + ANR count loop; pass <100ms/<200ms/<5 per 10min
   (latency numbers unrealistic under TCG+bridge; corrected below).

## Audit — nothing dropped, suspect items become A/B tests, not facts
Per Muhammad: ignore no solution unless evidence-proven wrong. Suspect ≠ dropped; each
[VERIFY] item gets a one-lane A/B with readback (`getprop`, logcat, ANR delta) before adoption:
- `pm.dexopt.first-boot=0`: dexopt values are compiler filters
  (verify/quicken/speed-profile/speed/everything), `0` likely ignored. Test `=verify` instead.
- `androidboot.hardware=goldfish`: risks changing HAL/init selection on a GSI whose vendor
  overlay is load-bearing (statsd LD fix). Test only on a sacrificial lane, never pool-wide.
- `debug.sys.long_anr_timeout`, `debug.sf.refresh_rate_cap`, `persist.sys.sf.native_mode`,
  `persist.radio.disabled`, `pm.dexopt.bg-dexopt-limit`: existence unproven; readback decides.
- minicap: unmaintained for recent Android; test, expect failure, scrcpy-server is fallback.

## Ranked executable plan (Cohere + corrected exact forms)
### R1 QEMU layer (one diff, A/B vs current)
```
-accel tcg,thread=multi,tb-size=4096
-cpu cortex-a76            # A/B vs current cpu; SVE width is TCG cost
-smp 4,sockets=1,cores=4,threads=1
-machine virt,gic-version=3,mem-merge=on
-drive file=userdata.img,format=raw,if=none,id=ud,cache=unsafe,aio=io_uring
-device virtio-blk-pci,drive=ud,num-queues=4
```
Pass: boot_completed time + ANR count at min10 vs baseline lane same hour.

### R2 Dexopt/ART props (init overlay, before zygote)
```
setprop pm.dexopt.first-boot verify
setprop pm.dexopt.boot verify
setprop pm.dexopt.install verify
setprop pm.dexopt.bg-dexopt speed-profile
setprop dalvik.vm.dex2oat-filter verify
setprop dalvik.vm.image-dex2oat-Xms 64m
setprop dalvik.vm.image-dex2oat-Xmx 512m
cmd package compile -m verify -a   # only after settle, never during storm
```
Pass: dex2oat CPU share in `top` during min0–10 down; ANR delta min0–15 down.

### R3 Telephony/phone at init level (pm disable already proved insufficient)
```
setprop ro.radio.noril yes
setprop persist.dbg.volte_avail_ovr 0
setprop persist.dbg.wfc_avail_ovr 0
stop ril-daemon; stop vendor.ril-daemon   # service names [VERIFY] via `service list`
pm disable com.android.phone; pm disable com.android.server.telecom
```
Pass: no phone pid churn, zero phone am_anr in first 15min.

### R4 SF/HWUI CPU
```
setprop debug.hwui.renderer skiagl
setprop debug.sf.latch_unsignaled 1
setprop ro.surface_flinger.max_frame_buffer_acquired_buffers 2
settings put system peak_refresh_rate 30.0
settings put system min_refresh_rate 30.0
wm size 800x500; wm density 120
# A/B: ramfb-only vs virtio-gpu; debug.sf.hw=0 [VERIFY effect]
```
Pass: SF %CPU (`top -b -n1 | grep surfaceflinger`) <150%, frame sha changes on input.

### R5 Focus/dialog proof (replace absent mCurrentFocus)
```
dumpsys activity activities | grep -E "topResumedActivity|mResumedActivity" | head -2
dumpsys activity top | grep -iE "FOCUSED|ACTIVITY" | head -5
dumpsys window displays | grep -iE "mCurrentFocus|mFocusedApp|mTopFocusedDisplayId" | head -5
dumpsys input | grep -A4 "FocusedWindows:"
dumpsys window policy | grep -iE "showing|keyguard|dream" | head -5
```
Pass: a named focused window/app from ≥1 source + topResumed not a dialog activity.

### R6 Resilient capture
```
for i in 1 2 3; do screencap -p /data/local/tmp/frame.png && break; sleep 2; done
wc -c /data/local/tmp/frame.png; sha256sum /data/local/tmp/frame.png; pidof surfaceflinger
# host: adb -s 127.0.0.1:5555 exec-out screencap -p > frame.png
# fallback test: scrcpy server headless / minicap [VERIFY], judge by content not size
```
Transport-endpoint + SF pid change = SF death; record both, that is the discriminator.

### R7 Realtime (auth mandatory, public issue bridge)
```
# runner: websockify already 6080->5901; add VNC password + pinggy:
ssh -p 443 -R0:127.0.0.1:6080 free.pinggy.io   # 60min cap fits 55min window
# input proof zero-change first:
date +%s.%N; screencap -p /data/local/tmp/b.png; sha256sum /data/local/tmp/b.png
input tap 400 250; sleep 2; screencap -p /data/local/tmp/a.png; sha256sum /data/local/tmp/a.png
```
Pass: before/after sha differ + focus change, guest timestamps bracket input.

### R8 Stability protocol (realistic TCG numbers)
Settle window 15min after boot_completed: ANR delta = 0 (`logcat -b events | grep -c am_anr`
before/after), load1 <4, `am start -W -a android.settings.SETTINGS` TotalTime <20000ms,
frame capture 3/3 success with content judged, focus named (R5), phone pid stable or absent-by-design.
All six = stability proven for that lane; any miss names the failing layer.

## Next
A/B R1+R2 first (largest storm lever), R5 immediately (probe-only, zero risk),
R3/R4 next lanes, R6 discriminator in every seq probe, R7 after stability.
NVIDIA retry only after account inference entitlement fixed; record as blocker, not silence.
