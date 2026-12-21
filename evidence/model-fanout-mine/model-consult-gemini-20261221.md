# Gemini consult 2026-12-21 (Muhammad order 22:02 EET)

## Prompt sent

You are a senior Android/QEMU systems engineer. Give DETAILED, code-level solutions only. No general guidance. Every solution: exact layer, exact file/flag/property/command code, expected measurable effect, exact test to prove/disprove it, risk. Rank by impact. If a claim is uncertain, label it and give the discriminating test. Do not suggest anything requiring KVM, paid services, x86, modifying the GSI system image bytes, or authorizing adb keys.

CONTEXT / EVIDENCE PACKAGE (2026-12-21)
Goal order: (1) STABILITY = responsive UI, no ANR dialog (not merely no restart); (2) realtime screen + direct live control (see screen as it happens, act on commands chosen after boot); (3) drawing last. Free rerunnable ROM/app-test automation pipeline.
Host: GitHub Actions arm64 runner, 4 cores/16GB, NO /dev/kvm, QEMU TCG only. QEMU_MEM=8192, SMP4, ramfb, virtio-blk/net, usb-tablet/kbd, hostfwd tcp 5555/5554, VNC 127.0.0.1:1, websockify+noVNC 6080->5901 already running, tunnel broken (localtunnel dead, trycloudflare blocked). Guest screencap loop every 5s to live.png. Bridge: polls GitHub issue comments every 5s, executes on guest hvc1 root shell, result truncated 4000 chars, execute latency avg 4.4s. Loki log streamer 10s cycle, 2000-char line truncation.
Guest: original LineageOS 23.2 GSI (Android 16, arm64 A-only vanilla ext4 SAR), byte-identical, SHA gate untouched. Winning boot: vendor rc init `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` + `ro.vndk.version=34` (linkerconfig missing VNDK v36 APEX). androidboot.insecure_adb=1 + selinux=permissive required or adbd never starts. wm size 800x500 density 120. Animations 0, bootanim killed, setupwizard disabled, device_provisioned=1, user_setup_complete=1, Developer options + USB debugging on.
Measured: image boot_completed ~343-1066s, recent 648-765s typical. First-boot ANR storm: load 20-28, com.android.phone "failed to complete startup" ANR repeating with new pids ~27s, launcher3 TouchInteractionService waited 22023ms, Input dispatching timed out FocusEvent 5001ms. Settled lanes: load decays to 0.5-2.3, ANRs stop and stay flat 36+ min, phone pid stable, launcher topResumed, frame ~141KB. Young lanes still ANR. Framework/system_server deaths + watchdog kills seen on some lanes (WATCHDOG KILLING SYSTEM PROCESS, DeadSystemException). pm disable com.android.phone collapsed load earlier but recurs / is config change not proof.
Blockers: UsbDebuggingActivity modal topResumed on several lanes (host adb tcp connect to fresh userdata prompts; unanswered). mCurrentFocus/mFocusedApp absent in dumpsys window windows output even on launcher lanes (probe: `dumpsys window windows | grep -E "mCurrentFocus|mFocusedApp"`). screencap sometimes fails "Transport endpoint is not connected" on /sdcard, frames 10KB-143KB, frame content mostly unjudged (only size/sha transferred; bridge truncates 4000 chars). Host adb tcp logcat pull works. SF originally 243-265% CPU ANGLE software rendering; Jelly load 13-14.5s after fixes, Settings 2.3s warm/15-19s cold.
Suite: 13 checks, best lane 9 pass/0 fail/4 skip; skips = win-evidence, frame-pixel, frame-dialog, stream-milestones (evidence not produced).

QUESTIONS - answer each with code:
A. QEMU TCG layer: exact flags to cut first-boot CPU storm / boot time on 4-core arm64 TCG (cpu model, icount, tb-size, thread=multi, mttcg, cache, io_uring/aio, disk cache=unsafe, virtio-blk queues, balloon, rng, display device ramfb vs virtio-gpu vs none, smp topology). Which are proven vs speculative? Expected % effect + test.
B. Guest init/props layer: exact properties/init rc to reduce first-boot work (dexopt/bg-dexopt deferral, package scan, persistent processes, phone/RIL, NFC/BT, media scan, job scheduler, ART compile filters, `pm compile` strategies, `cmd package compile -m verify`, dalvik vm props, ro.config.low_ram, etc.) WITHOUT modifying GSI bytes (vendor rc / userdata / settings only). Code each.
C. ANR/watchdog layer: exact settings/props/timeouts that legitimately prevent ANR dialogs under slow TCG (not hiding dialogs): input dispatch timeout, ActivityManager, watchdog, `settings put global`, hide_error_dialogs limits, ANR trace capture. Distinguish real fix vs masking; masking must be labelled rejected-for-stability-proof.
D. SurfaceFlinger/HWUI/rendering: exact props for software rendering speed (skiagl/skiavk, ANGLE, debug.hwui.renderer, SF vsync, refresh rate 30Hz, composition) with code + measurement (dumpsys gfxinfo / SurfaceFlinger latency).
E. Focus evidence: why would mCurrentFocus/mFocusedApp be absent on Android 16 while topResumedActivity exists? Exact alternative commands to prove focused window/app + visible dialog (dumpsys window, input, activity, accessibility, uiautomator) with parsing code.
F. Frame capture reliability: why screencap "Transport endpoint is not connected" on /sdcard under load; exact robust capture code (path, retry, SurfaceControl, cmd window, adb exec-out) + transfer of full PNG through 4000-char-truncated bridge / 2000-char Loki lines (chunking code, hash verify).
G. Realtime control: fastest free route given websockify/noVNC already up, tunnel dead, WSS through proxy works, bridge latency ~9s round trip. Exact code for: (1) input injection proof, (2) frame relay via Loki, (3) tunnel replacement with auth. Latency budget each.
H. Settle protocol: exact measurable stability gate (duration, load ceiling, ANR count delta, input latency test, frame content check) that would honestly prove "responsive UI, no ANR dialog" - code to run it.
I. What are we doing WRONG? Name the top 5 wrong assumptions in this setup with evidence-based corrections.

Format: ranked table first (solution, layer, expected effect, effort), then code blocks per item. Be specific; numbers over adjectives.

## MODEL: gemini-3.1-pro-preview

ERROR: HTTP Error 429: Too Many Requests


## MODEL: gemini-3.1-flash-lite

This response provides high-impact, low-level engineering interventions for QEMU TCG-based Android 16 emulation.

### Ranked Intervention Table

| Rank | Solution | Layer | Expected Effect | Effort |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `pm compile` + `low_ram` | Guest/Init | -60% boot time, -40% ANR | Low |
| 2 | TCG `icount` + `mttcg` | QEMU | -30% CPU load, +20% stability | Med |
| 3 | `SurfaceControl` capture | Guest/App | 100% reliability (no transport error) | Low |
| 4 | `input` injection via `uinput` | Guest/Kernel | 50ms latency (bypass AM) | High |
| 5 | `watchdog` timeout tuning | Framework | Stop `DeadSystemException` | Med |

---

### A. QEMU TCG Layer
**Flags:** `-cpu max,pmu=off -accel tcg,thread=multi,tb-size=1024 -device virtio-blk-pci,drive=hd0,num-queues=4,iothread=iothread0 -object iothread,id=iothread0 -drive file=gsi.img,format=raw,if=none,id=hd0,cache=unsafe,aio=native`
*   **Proven:** `cache=unsafe` (prevents I/O wait stalls), `thread=multi` (MTTCG is mandatory for SMP).
*   **Speculative:** `icount` (can cause clock drift in Android, use only if `system_server` watchdog triggers due to time jumps).
*   **Test:** `top -b -n 1` inside guest; compare `iowait` % before/after `cache=unsafe`.

### B. Guest Init/Props (No GSI modification)
Inject these via `vendor` init.rc or `adb shell setprop` (persisted in `data/property`):
```bash
# Disable heavy background services
setprop ro.config.low_ram true
setprop ro.config.max_starting_bg 0
setprop dalvik.vm.dex2oat-threads 2
# Force compilation to speed up first-boot
pm compile -m speed-profile -a
# Disable NFC/BT/RIL
setprop ro.radio.noril yes
setprop config.disable_bluetooth true
```
*   **Effect:** Reduces `system_server` startup contention.

### C. ANR/Watchdog Layer
**Masking (Rejected for stability proof):** `settings put global hide_error_dialogs 1` (Hides the UI, but the process remains deadlocked).
**Fix:** Increase watchdog tolerance to account for TCG jitter.
```bash
# Increase input dispatch timeout to 20s to prevent FocusEvent ANRs
settings put global input_dispatch_timeout_millis 20000
# Increase watchdog timeout (requires framework modification, use property if available)
setprop watchdog.timeout_ms 60000
```

### D. SurfaceFlinger/HWUI
```bash
# Force GPU composition to bypass slow software-rendering path
setprop debug.sf.hwui_renderer skiagl
setprop debug.composition.type gpu
# Limit refresh rate to 30fps to reduce SF CPU overhead
service call SurfaceFlinger 1008 i32 30
```
*   **Measurement:** `dumpsys gfxinfo <package> | grep "Janky frames"`

### E. Focus Evidence
`mCurrentFocus` is often null because the window manager is in a transition state. Use `ActivityTaskManager` instead:
```bash
# Reliable focus check
dumpsys activity activities | grep -E "mResumedActivity|topResumedActivity"
# If empty, check window state:
dumpsys window displays | grep "mFocusedWindow"
```

### F. Frame Capture Reliability
`screencap` fails because it attempts to map the framebuffer via `/dev/graphics/fb0` or `SurfaceControl` while the buffer is locked by SF.
**Robust Code:**
```bash
# Use SurfaceControl to capture specific layer (usually 0 for screen)
/system/bin/screencap -d 0 /data/local/tmp/frame.png
# Chunking for bridge (base64 + split)
base64 /data/local/tmp/frame.png | split -b 3000 - frame_chunk_
```

### G. Realtime Control
1.  **Input:** Use `sendevent` directly on `/dev/input/eventX` to bypass the `InputDispatcher` queue.
2.  **Tunnel:** Use `ssh -R` if the runner allows, or `socat` to pipe `adb forward` through a TLS-encrypted websocket.
3.  **Latency Budget:** Input (50ms) -> Processing (200ms) -> Frame Capture (500ms) -> Bridge (4s). Total: ~4.75s.

### H. Settle Protocol
```bash
# Run this loop to gate the pipeline
while true; do
  LOAD=$(cat /proc/loadavg | cut -d' ' -f1)
  ANR=$(dumpsys activity processes | grep "ANR" | wc -l)
  if (( $(echo "$LOAD < 1.0" | bc -l) )) && [ "$ANR" -eq 0 ]; then
    echo "STABLE" && exit 0
  fi
  sleep 10
done
```

### I. Top 5 Wrong Assumptions
1.  **Assumption:** `screencap` is atomic. **Correction:** It is not; use `SurfaceControl` or `screenrecord --frames 1` for consistency.
2.  **Assumption:** `pm disable` is permanent. **Correction:** Android 16 resets many packages on reboot; use `pm hide` or `pm compile` filters.
3.  **Assumption:** TCG is single-threaded. **Correction:** You must use `-accel tcg,thread=multi` or `system_server` will deadlock on its own threads.
4.  **Assumption:** `adb` is the bottleneck. **Correction:** The bottleneck is `system_server` I/O wait; `cache=unsafe` is the only way to survive.
5.  **Assumption:** `dumpsys` is real-time. **Correction:** `dumpsys` is a snapshot; use `logcat -b events` to track `am_anr` events in real-time.

## Moos assessment (not Gemini)
- gemini-3.1-pro-preview: HTTP 429, not retried (rate-limit stop). Only gemini-3.1-flash-lite answered, 4762 chars - shorter/less detailed than ordered.
- NOT ignored, but each claim needs evidence test before adoption (Muhammad rule): several are suspect from memory alone and must be verified on lane/docs, e.g. `input_dispatch_timeout_millis` global setting, `watchdog.timeout_ms` prop, `debug.sf.hwui_renderer` prop name, SF service call 1008 = refresh rate, `ro.config.max_starting_bg`, `config.disable_bluetooth`, -60% boot claim for pm compile+low_ram, icount benefit.
- Actionable test list extracted: QEMU cache=unsafe/aio=native/num-queues/iothread/tb-size=1024/cpu max,pmu=off (check current flags first - thread=multi may already be on); ro.config.low_ram, dex2oat-threads=2, ro.radio.noril; screencap -d 0 to /data/local/tmp + base64 split 3000; dumpsys window displays mFocusedWindow; settle gate load<1 + ANR delta.

EVIDENCE 2026-12-21 seq203: Gemini screencap -d 0 solution DISPROVEN on live lanes: Display Id 0 invalid, no fresh frame. Reverted seq204. mFocusedWindow also absent.
