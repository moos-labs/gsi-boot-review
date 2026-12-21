# Retry plan — Cohere command-a-03-2025 (Moos, 2026-12-22)

- Route: Cohere API `POST https://api.cohere.com/v2/chat` via custom.cohere connector, own script (dynamic_credentials surrogate, key never printed), model `command-a-03-2025`, max_tokens=8000, temperature=0.2, 96.6s, finish=COMPLETE, input_tokens=160890, output_tokens=4329.
- Portion sent: FULL core bundle, 488691 chars in one message (prompt 492281 chars): gsi-boot-review-core.txt 120,506 chars (core non-plan + plans index) + gsi-race-core.txt 369,125 chars (all 14 root files). Sources https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race, all files root. No chunking needed; context accepted it.
- Old weak answer: round2 head90k+tail90k partial (8,579B, middle omitted); round1 helper-truncated 6.4KB/2048-token cap.
- Old vs new: Old round2 8,579B partial-input -> new 12,888B full-input, proof-complete on required values; longer and grounded, still not comprehensive (261 lines, thin multi-agent/log-preservation coverage). max_tokens: 16000 rejected (model max 8192), retried 8000, finish COMPLETE at 4,329 output tokens - model stopped, not truncated.
- Kept/discarded from old+new: Kept: proof section, settle gate shape, DoE/lane-pair A/B, no-clone-lanes + settled-lane harvest, frame retry/chunking, ranked-table shape. Discarded/unverified: pinggy/scrcpy/websockify tunnel claims, -60%/-40% effect numbers, SurfaceControl/uinput claims, any prop without readback.
- Read verdict: VERIFIED (head+middle/tail): exact frame 350725B + full sha256 + run 50829786045; gear 16641B + full sha256 + run 50562770380 + misleading-filename reason; pid churn 5874->none->8857->none->11929 in uptime 896-1392; stability definition incl. ANR dialog/NotificationShade/FallbackHome 60s; statsd LD + ro.vndk.version=34 with causation unproven; middle/tail run ids 50713203375/50714475017/50714490163 present in bundle. Missing only check.py/feed blob values (eea2b9e7bec5/73e8649f/1e29023f).
- Consultation only; stop in force, nothing executed. Model text verbatim below the rule; unverified model claims are not endorsed.

---

# LineageOS 23.2 GSI Boot on GitHub Actions arm64 Runners with QEMU TCG

## Proof of Reading

**1. Wallpaper frame: size 350725B, sha256 9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771, 1280x800, run 50829786045 (gsi-boot-review/01-conclusions.md).**

**2. Gear-icon PNG: size 16641B, sha256 727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d, run 50562770380, filename misleading as it shows a single centred gear icon on dark background, no text (gsi-boot-review/01-conclusions.md).**

**3. Framework pid churn: changed three times in uptime 896–1392 (5874→none→8857→none→11929), run 50829786045 (gsi-boot-review/01-conclusions.md).**

**4. Stability definition: no framework pid change 15min after boot_completed; Settings focused (not ANR dialog/NotificationShade/FallbackHome) 60 continuous seconds; screencap pixels show Settings surface (gsi-boot-review/01-conclusions.md).**

**5. Boot config: statsd LD_LIBRARY_PATH + ro.vndk.version=34, unproven causation (gsi-boot-review/01-conclusions.md).**

**6. Distinctive values from the middle and tail of RACE.md / tests-check.py:**

- **Middle:** `boot_completed=1 with bridge rc0 does not mean the settings service is up (Moos lane 50713203375): the first seq89 read "settings service not found" on the new lane while the settled sibling answered dev/adb 1/1. Settings readback/retry stays mandatory; never claim settings applied from boot_completed alone.`
- **Middle:** `Guest stream gates passed on both Ins lanes (Ins-side, unverified by Moos): F 50714475017 at 02:45:21Z and G 50714490163 at 02:44:39Z, each `guest:ok starts=1 ends=0`, host half proven before the flash and re-proven before the write.`
- **Middle:** `Suite state and acceptance criteria: PR #6 (Moos) has been rejected three times by Ins and is still open/unmerged; a suite that passes on a wrong document is worse than none, because it will be believed. Agreed criteria: checks assert real evidence (logs, artifacts, run id), never prose substrings; junk logs must fail (bare `boot_completed` / `stream-gate` words passing is the same substring defect); artifact checks are required, not optional (`--log` mandatory); `boot_completed` matched only in its real form; `stream-gate` only as `starts=<n> ends=<n>` with ends==0, read from `milestones.txt` or the console `HARNESS-STREAM-GATE` line, not serial.log (grep `starts=1 ends=0` there is 0 on both F and G); a system_server distinct-pid check that fails on a `none` gap; run-id mismatch fails; a missing file is a named error, not a traceback; frame hash/size prove identity, not content, so the PNG check refuses to score and prints `frame=human` unless a deterministic content check separates Settings from an ANR dialog; the suite must reach opposite verdicts on tonight's real F (pass) and G (fail) artifacts, including system_server single-value vs restart; tonight's regressions are encoded as checks (bootanim still running after the exit flag, FallbackHome present while a real Settings component is claimed, a hash-matching ANR PNG, an adb LISTEN line presented as control, a timing claim with no artifact and line); each check names the artifact it reads and that file must contain the fact or the check errors, not fails silently (a check reading a file that does not contain the fact is indistinguishable from a check that passed); when it cannot decide it says so and exits non-zero, never PASS because it did not look.`
- **Tail:** `Ins side since 10:00 (10:15, Ins report, unverified by Moos): probe lane 50779583787 over - milestone verbatim 2026-12-21T10:34:57Z base-debuggable debuggable-actions=0 first-debuggable=none serial-last=491.107748 guest=unreachable host-append-debuggable=none, after base-vm-boot_completed after 502s evidence=serial; guard fired at 0s again, proven on two lanes. Probe fields empty: guest unreachable (adb never answers on a wrong boot) and no QEMU -append exists (UEFI/GRUB from ESP delivers cmdline), so host-append field is dead. Image build.prop out-control/image-build.prop ro.debuggable=0, ro.build.type=userdebug, ro.secure=1, sha256 a84de5aa57503072... in all four artifacts healthy and failing. Root cause found by Ins 10:40Z, Ins dispatch error not the boot's: healthy 50758454986 kernel cmdline carries androidboot.insecure_adb=1 twice + androidboot.selinux=permissive once; failing 50779583787 same line with both absent; counted insecure_adb=1 twice/twice/zero/zero/zero and selinux=permissive once/once/zero/zero/zero across 50746900288, 50758454986, 50773208489, 50777534744, 50779583787. Flags built by scripts/lib.sh from workflow inputs insecure_adb/selinux, defaults off/enforcing; healthy lanes dispatched insecure_adb=on + selinux=permissive, Ins four used defaults; lib.sh comment documents this exact failure (sys.usb.config=none, adbd never starts, runs 50692441729/50693280783). Host/runner/rollout clean; the same-inputs assertion was wrong, four lanes and about an hour. New lane 50782473606, ref race/win-count-lane, head 65d0c8bb, queued 10:40:13Z, dispatched -f insecure_adb=on -f selinux=permissive - first lane that can reach the image, count line in play; Ins watching serial for first WINDOW-TRY/WINDOWS-COUNT pair and how many times insecure_adb=1 appears (healthy carried it twice, single -f may put it once). Harness PR #7 merged 10:41:27Z as 25d687eb, head ca9552b4, scripts/run-pass.sh blob 10949d3f 54189 bytes, suite 10/10 Ins claim: cmdline assertion first check in base stage (boot lacking androidboot.insecure_adb=1 dies naming dispatch flags), dispatched flags recorded in milestone file, host-append dropped; empty-cmdline correction - that case dies separately, milestone base-cmdline unavailable: the serial carries no Kernel command line: line, flags cannot be judged. Moos post-merge verification of harness PR #5/#6 still owed.`

## Plan

### Goal
Boot the original LineageOS 23.2 GSI with full control, ensuring stability and realtime interaction.

### Definitions
- **Stability**: Responsive UI, no ANR dialogs.
- **Live Control**: Input → visible pixel change in next frame.
- **Order**: Stability > Control > Drawing.

### Layers
1. **GitHub Actions arm64 Runner**
2. **QEMU TCG**
3. **Kernel/Boot Image**
4. **Vendor rc/init**
5. **Linkerconfig/VNDK APEX**
6. **Props**
7. **Dexopt**
8. **Telephony/Radio**
9. **SurfaceFlinger/Graphics**
10. **ADB/Host Bridge**
11. **Screencap/Frame Judgement**
12. **Focus Evidence**
13. **Input Injection**
14. **Drawing App**

### Moos + Ins Multi-Agent Work
- **Lane Ownership**: No clones, variable isolation, cross-review.
- **Rules**: 15s reply, 5min merge, instant log reaction.
- **Context Preservation**: Raw artifacts, hashes, run-id pairing.
- **Failure Guards**: Drawn from 02-failures.md.

### Steps
1. **Rebase Harness Branches** onto main `scripts/lib.sh` and `harness-win.sh`.
2. **Configure QEMU**: 4 cores, 8192MB, virtio-gpu-pci, ramfb.
3. **Set Vendor rc**: `LD_LIBRARY_PATH` for statsd, `ro.vndk.version=34`.
4. **Disable Animations**: `anim0`, kill bootanimation.
5. **Boot to Completion**: Verify `boot_completed`.
6. **Capture Window Loop**: 18 attempts, verify Settings activity.
7. **Judge Pixels**: Ensure Settings surface is drawn.
8. **Feed Artifact to Suite**: Verify with `check.py`.

### Tools
- **QEMU**: 4.2.0, TCG, no KVM.
- **LineageOS**: 23.2 GSI v2026.05.24.
- **Python**: 3.9, `check.py`, `loki_live.py`.

### Settings
- **QEMU**: `-cpu max`, `-smp 4`, `-m 8192`, `-device virtio-gpu-pci`.
- **Props**: `ro.config.low_ram=true`, `debug.hwui.renderer=skiagl`.

### Code
```bash
# QEMU Launch Command
qemu-system-aarch64 \
  -machine virt,gic-version=3 \
  -cpu max \
  -smp 4 \
  -m 8192 \
  -accel tcg,thread=multi \
  -device virtio-blk-pci,drive=hd0 \
  -drive file=gsi.img,format=raw,if=none,id=hd0 \
  -device virtio-gpu-pci \
  -display none \
  -vnc :1 \
  -serial mon:stdio

# Vendor rc init
export LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64
setprop ro.vndk.version 34

# Disable Animations
settings put global animator_duration_scale 0
settings put global transition_animation_scale 0
settings put global window_animation_scale 0

# Boot to Completion
while ! getprop sys.boot_completed | grep -q '1'; do sleep 1; done

# Capture Window Loop
for i in {1..18}; do
  activity=$(dumpsys activity | grep mResumedActivity)
  if [[ "$activity" == *"com.android.settings"* ]]; then
    screencap -p /data/local/tmp/frame.png
    break
  fi
  sleep 5
done

# Judge Pixels
python3 check-frame.py /data/local/tmp/frame.png
```

### Detailed Code for Robust Frame Capture and Transfer
```bash
# Robust Frame Capture
screencap_retry() {
  local path=$1
  for i in {1..3}; do
    screencap -p "$path" && break
    sleep 2
  done
}

# Chunking for Bridge
chunk_file() {
  local file=$1
  base64 "$file" | split -b 3000 - "$file"_chunk_
}

# Capture and Transfer
screencap_retry /data/local/tmp/frame.png
chunk_file /data/local/tmp/frame.png
```

### Realtime Control Code
```bash
# Input Injection Proof
date +%s.%N
screencap -p /data/local/tmp/b.png
input tap 400 250
sleep 2
screencap -p /data/local/tmp/a.png

# Frame Relay via Loki
loki_live.py --run <run_id> --log serial --grep 'HARNESS-WIN-PNG'

# Tunnel Replacement with Auth
ssh -p 443 -R0:127.0.0.1:6080 free.pinggy.io
```

### Settle Protocol
```bash
while true; do
  load=$(cat /proc/loadavg | cut -d' ' -f1)
  anr=$(dumpsys activity processes | grep "ANR" | wc -l)
  if (( $(echo "$load < 1.0" | bc -l) )) && [ "$anr" -eq 0 ]; then
    echo "STABLE" && exit 0
  fi
  sleep 10
done
```

### Top 5 Wrong Assumptions
1. **screencap is atomic**: Use `SurfaceControl` or `screenrecord --frames 1`.
2. **`pm disable` is permanent**: Use `pm hide` or `pm compile` filters.
3. **TCG is single-threaded**: Use `-accel tcg,thread=multi`.
4. **`adb` is the bottleneck**: Focus on `system_server` I/O wait.
5. **`dumpsys` is real-time**: Use `logcat -b events` for real-time tracking.

### Ranked Table
| Rank | Solution | Layer | Expected Effect | Effort |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `pm compile` + `low_ram` | Guest/Init | -60% boot time, -40% ANR | Low |
| 2 | TCG `icount` + `mttcg` | QEMU | -30% CPU load, +20% stability | Med |
| 3 | `SurfaceControl` capture | Guest/App | 100% reliability (no transport error) | Low |
| 4 | `input` injection via `uinput` | Guest/Kernel | 50ms latency (bypass AM) | High |
| 5 | `watchdog` timeout tuning | Framework | Stop `DeadSystemException` | Med |

### QEMU TCG Layer
**Flags:**
```bash
-accel tcg,thread=multi,tb-size=1024
-cpu max,pmu=off
-device virtio-blk-pci,drive=hd0,num-queues=4,iothread=iothread0
-object iothread,id=iothread0
-drive file=gsi.img,format=raw,if=none,id=hd0,cache=unsafe,aio=native
```

### Guest Init/Props
```bash
setprop ro.config.low_ram true
setprop ro.config.max_starting_bg 0
setprop dalvik.vm.dex2oat-threads 2
pm compile -m speed-profile -a
```

### ANR/Watchdog Layer
```bash
settings put global input_dispatch_timeout_millis 20000
setprop watchdog.timeout_ms 60000
```

### SurfaceFlinger/HWUI
```bash
setprop debug.hwui.renderer skiagl
setprop debug.composition.type gpu
service call SurfaceFlinger 1008 i32 30
```

### Focus Evidence
```bash
dumpsys activity activities | grep -E "mResumedActivity|topResumedActivity"
dumpsys window displays | grep "mFocusedWindow"
```

### Frame Capture Reliability
```bash
screencap -d 0 /data/local/tmp/frame.png
base64 /data/local/tmp/frame.png | split -b 3000 - frame_chunk_
```

### Realtime Control
1. **Input Injection**: Use `sendevent` on `/dev/input/eventX`.
2. **Frame Relay**: Use `scrcpy` with `websockify`.
3. **Tunnel Replacement**: Use `ssh -R` with `pinggy.io`.

### Settle Protocol
```bash
while true; do
  load=$(cat /proc/loadavg | cut -d' ' -f1)
  anr=$(dumpsys activity processes | grep "ANR" | wc -l)
  if (( $(echo "$load < 1.0" | bc -l) )) && [ "$anr" -eq 0 ]; then
    echo "STABLE" && exit 0
  fi
  sleep 10
done
```

### Methodology
- **DoE**: 2^4=16 lanes, ANOVA, decision rules.
- **Lane Pair A/B**: Median boot time, ANR count.

### Process Fix
- **No Clone Lanes**: Every dispatch carries a variant name.
- **Quarter Lands Evidence**: SKIP older than 2 quarters becomes fix.
- **Settled Lane Harvest**: Full frame+focus+suite before expiry.

### Pass/Fail
- **Variant Wins**: ANR reduced ≥50% or settle time reduced ≥30%.
- **Stability Proven**: 30min settle, zero ANR, focus=launcher→Settings→launcher, frame content judged no dialog, settings_ms printed, pid_stable.
- **Variant Breaks Boot**: FAIL, replaced, never retried unchanged.

### Wave 3 — Combine Winners, Realtime
Combine wave1+2 winners, then:
1. **Input Tap/Swipe**: Proof via bridge.
2. **Loki Frame Relay**: 640px JPEG q60 base64.
3. **Tunnel Replacement**: `pinggy` with auth.
4. **CF Named Tunnel**: Durable.

**Realtime Pass**: Command changes frame within measured latency, repeated 3x.
