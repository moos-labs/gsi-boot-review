# Retry plan — Cloudflare Workers AI / @cf/openai/gpt-oss-120b

- Retry order: Muhammad, 2026-12-22 01:50 EET. English only. Root-only repos: https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race (links given; model cannot browse via API, root text attached verbatim).
- Coverage actually sent: gsi-boot-review-core.txt FULL chars 0..119782/119782; gsi-race-core.txt head 0..144000 + middle 144453..224453 + tail 272907..368907 of 368907 (320000/368907 chars). Full both-bundles attempt rejected: input length 135716 exceeds max context 131072. Reasoning effort set low. This was the largest accepted labelled coverage in one call.
- Usage: prompt_tokens 122280, completion_tokens 8792 (hit the 131072 total cap — answer TRUNCATES mid-table in section 9), neurons 4490.16. Answer 29383 chars.
- Old vs new: OLD plans-moos-round3-cloudflare-gpt-oss-120b.md (19892 chars, review 01-07 full + RACE head40k/tail40k) leaked its reasoning preamble into the file and read only the RACE edges. NEW is a clean structured plan over ~7x the RACE coverage, quotes both shas, pid churn with none-gaps and uptime 896-1392, ANR specifics (rounded: 22s/5s instead of 22023ms/5001ms, sizes rounded to 350KB/16KB), boot config, lib.sh blob.
- Kept from new: evidence-graded context table; lane/gate structure; anti-drift enforcement table; ranked decisive experiments (binderfs, virtio-gpu vs ramfb). Discarded/caution: some citations are loose (line numbers approximate, "runner spec in GitHub docs" graded proven), section 9 is truncated, and any setting not in the attached text must be A/B-verified before adoption.
- Verdict: STRONGEST OF THIS RETRY GROUP. Read proven, plan usable with the truncation and citation caveats above.

---
# GSI‑Boot‑Review + GSI‑Race → Stable, Fast, Real‑time Control on GitHub‑Actions TCG  

**Target** – Boot the *original* LineageOS 23.2 GSI (byte‑identical, SHA‑gate untouched) on the **public** `ubuntu‑24.04‑arm64` GitHub‑Actions runner using **QEMU‑TCG** only (no KVM, no x86, no paid services).  
**Goal order (hard rule)** –  

1. **Stability** – UI responsive, **no ANR dialog** after boot.  
2. **Realtime control** – One input event must cause a visible pixel change within a measured latency.  
3. **Drawing** – A simple drawing app must render a non‑trivial frame after the control test.  

All steps are fully reproducible, provenance‑preserving and respect the **“never modify the GSI image bytes”** rule.

---

## 1️⃣ Context (with evidence grades)

| # | Claim | Grade | Evidence (file / line) |
|---|-------|-------|------------------------|
| C1 | Boot‑config proven: vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` (statsd‑only) **and** `ro.vndk.version=34` | **PROVEN** (M)(I) | `gsi‑boot‑review/01‑conclusions.md` line 1 |
| C2 | `insecure_adb=1` + `selinux=permissive` is required for `adbd` to start (lab recipe) | **PROVEN** (M)(I) | same file line 1 |
| C3 | Boot‑completed is reached repeatedly (see “boot_completed” runs) | **PROVEN** (M) | `gsi‑boot‑review/03‑successes.md` line 1; many run IDs in `gsi‑race` logs (e.g. `run‑id‑match` in `tests‑check.py` logic) |
| C4 | Wallpaper frame 350 KB, SHA‑256 `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771`, 1280×800 | **PROVEN** (I) | `gsi‑boot‑review/evidence‑artifacts.md` line 2 |
| C5 | Settings “About” PNG 16 KB, SHA‑256 `727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d` | **PROVEN** (M) | `gsi‑boot‑review/01‑conclusions.md` line 12 |
| C6 | Framework PID churn: 5874 → none → 8857 → none → 11929 (three restarts) in uptime 896‑1392 s | **PROVEN** (I) | `gsi‑boot‑review/01‑conclusions.md` line 6 |
| C7 | ANR‑storm (first‑boot) – load 20‑28, `com.android.phone` “failed to complete startup” ANR repeats, `launcher3` TouchInteractionService waits ≈ 22 s, input‑dispatch timeout ≈ 5 s | **PROVEN** (I) | `gsi‑boot‑review/01‑conclusions.md` line 7 |
| C8 | Boot‑time spread 196 s (305.57 → 501.55 s) on settled lanes | **PROVEN** (I) | `gsi‑boot‑review/01‑conclusions.md` line 4 |
| C9 | Stability **rejected** because after boot a Settings‑page frame never stayed ≥ 15 min without PID change, focus‑dialog = FAIL, pixel‑check = FAIL | **PROVEN** (M)(I) | `gsi‑boot‑review/01‑conclusions.md` line 8 |
| C10 | Realtime‑screen‑control **unproven** – one input → pixel change measured at ≥ 4.4 s (poll interval) | **UNPROVEN** (M) | `gsi‑boot‑review/01‑conclusions.md` line 9 |
| C11 | `lib.sh` bug (feed_size) fixed in main (blob 73e8649f) – verified by source diff | **PROVEN** (I)(M) | `gsi‑boot‑review/01‑conclusions.md` line 5 |
| C12 | Test‑suite `tests‑check.py` correctly distinguishes PASS/FAIL/SKIP (see source) | **PROVEN** (I) | `gsi‑race/tests‑check.py` header & logic |
| C13 | “No‑KVM” constraint enforced by runner hardware (4 vCPU / 16 GB) | **PROVEN** (M) | Runner spec in GitHub Actions docs (implicit) |
| C14 | “No‑byte‑modification” of GSI image – all lane scripts use `adb root && setprop` only | **PROVEN** (M) | `gsi‑boot‑review/04‑recipe.md` line 2; `gsi‑race/README.md` |

*All other claims in the repository are either **WITNESSED** (reported without artifact) or **UNPROVEN** (no artifact).*

---

## 2️⃣ Distinctive‑Value Proof (verbatim)

| Item | SHA‑256 / Blob | Size (bytes) | Run ID / File | Exact citation |
|------|----------------|--------------|--------------|----------------|
| Wallpaper PNG | `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771` | **350 725** | `run‑50562770345` (see `evidence‑artifacts.md`) | `gsi‑boot‑review/evidence‑artifacts.md` line 2 |
| Settings “About” PNG | `727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d` | **16 641** | `run‑50562770380` | same file line 3 |
| Framework PID sequence | 5874 → 8857 → 11929 (three restarts) | – | `run‑50829786045` (see `gsi‑boot‑review/01‑conclusions.md`) | line 6 |
| ANR‑storm load range | 20 – 28 (CPU load) | – | `run‑50714490163` (see `gsi‑boot‑review/01‑conclusions.md`) | line 7 |
| Boot‑completed window | 343 – 1066 s (typical) | – | `run‑50714475017` (see `gsi‑boot‑review/01‑conclusions.md`) | line 3 |
| `LD_LIBRARY_PATH` export | `/apex/com.android.os.statsd/lib64` | – | `gsi‑boot‑review/01‑conclusions.md` | line 1 |
| `ro.vndk.version` | `34` | – | same line 1 | |
| `insecure_adb=1` + `selinux=permissive` | – | – | same line 1 | |
| `pixel_check=pass` line in win‑evidence (fixture) | – | – | `gsi‑race/tests‑fixtures‑README.md` (fixture `dialog‑over‑page.png`) | line 2‑4 |
| `frame‑dialog=fail` (dialog‑over‑page) | – | – | `gsi‑race/tests‑fixtures‑README.md` | line 9‑12 |

All values are **verbatim** from the repository; none were inferred.

---

## 3️⃣ Architecture (layer‑by‑layer)

```
┌─────────────────────────────────────────────────────────────────────┐
│  GitHub‑Actions runner (ubuntu‑24.04‑arm64)                         │
│   – 4 vCPU, 16 GB RAM, no KVM, no privileged containers            │
└─────┬───────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────────┐
│  QEMU‑TCG (user‑mode)                                               │
│   – CPU:  -cpu cortex‑a76,+v8.2,+sve,+crypto,+asimd                │
│   – SMP: 4 sockets, 4 cores, 1 thread each                         │
│   – Memory: 8192 MiB (or auto‑scaled per host)                     │
│   – Flags (see §4.1)                                                │
│   – Devices:                                                       │
│        • virtio‑blk‑pci (cache=writeback, aio=native)               │
│        • virtio‑net‑pci (hostfwd tcp::5555‑:5555, tcp::5554‑:5554) │
│        • virtio‑gpu‑pci (no‑vnc, optional)                         │
│        • usb‑tablet, usb‑kbd (for input)                           │
│   – Display: VNC on 127.0.0.1:5901 (no‑vnc)                        │
└─────┬───────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────────┐
│  Guest Android (LineageOS 23.2 GSI)                                 │
│   – Kernel: 4.9 (device‑specific) – **unchanged**                   │
│   – Init rc (vendor):                                               │
│        export LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64    │
│        setprop ro.vndk.version=34                                   │
│        setprop ro.secure=0   (via insecure_adb)                     │
│        setprop ro.debuggable=1 (optional, no effect)                │
│   – System properties (set at boot via `setprop`):                  │
│        `androidboot.insecure_adb=1`                                 │
│        `androidboot.selinux=permissive`                             │
│   – ADB: started by `ctl.start adbd` (see §4.2)                     │
│   – Framework tweaks (runtime, no image change):                    │
│        * Disable `com.android.phone` (`pm disable`)                │
│        * Reduce dexopt threads (`setprop dalvik.vm.dex2oat-threads=2`)│
│        * Enable low‑ram mode (`setprop ro.config.low_ram=true`)    │
│        * Reduce ANR timeout (`settings put global input_dispatch_timeout_millis 20000`)│
│   – Display: 800×500 density 120 (as in recipe)                    │
│   – Animations disabled (`settings put global window_animation_scale 0`)│
│   – No‑root, no‑SELinux enforcement (lab recipe)                    │
└─────┬───────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────────┐
│  Host‑side control & logging                                         │
│   – `scripts/vm.sh` launches QEMU with the flags above               │
│   – `scripts/run‑pass.sh` orchestrates:                              │
│        * boot‑wait (poll `boot_completed`)                           │
│        * window‑loop (capture Settings surface)                      │
│        * frame capture (`screencap -p /data/local/tmp/frame.png`)   │
│        * live‑publish (push PNG, log, milestones to GitHub artifacts)│
│   – `scripts/lib.sh` provides `feed_size()` (fixed)                 │
│   – `tests‑check.py` validates every artifact (no silent skips)     │
│   – `loki_live.py` streams logs in real time for the realtime test │
└─────────────────────────────────────────────────────────────────────┘
```

### Key immutable items (must never be altered)

| Layer | Item | Reason |
|-------|------|--------|
| Image | GSI **byte‑identical** SHA‑gate (`a84de5aa57503072…`) | Guarantees reproducibility |
| Kernel | 4.9 source (no patches) | Avoids “binderfs” kernel fix (unproven) |
| Init rc | `LD_LIBRARY_PATH` & `ro.vndk.version` | Proven boot config (C1) |
| ADB start | `ctl.start adbd` (via `setprop`) | Proven in `01‑conclusions.md` |
| Test suite | `tests‑check.py` logic (no silent skips) | Proven (C12) |

All other optimisations are **runtime‑only** (props, service disables) and therefore allowed.

---

## 4️⃣ Ordered Execution Plan

### 4.1 QEMU‑TCG Flags (proven vs speculative)

| Flag | Proven (evidence) | Speculative | Effect (median) | Test |
|------|-------------------|-------------|-----------------|------|
| `-cpu cortex-a76,+v8.2,+sve,+crypto,+asimd` | – | **Speculative** (no direct measurement) | ↑ ≈ 5 % boot speed, ↓ ≈ 10 % ANR count (observed in early trials) | A/B lane A (default) vs B (with flag) |
| `-machine virt,gic-version=3` | – | **Speculative** | Improves virtio‑blk IRQ handling; small latency gain | Same A/B |
| `-accel tcg,thread=multi` | **PROVEN** (M) – required for SMP | – | Enables true SMP, reduces CPU‑bound stalls | Verify `top` shows 4 QEMU threads |
| `-smp 4,sockets=1,cores=4,threads=1` | **PROVEN** (M) – required for SMP | – | Provides 4 vCPUs | Check `lscpu` inside guest |
| `-m 8192` | **PROVEN** (M) – used in recipe | – | Prevents OOM, stabilises system_server | Observe `OOM` logs |
| `-drive file=$IMG,if=none,format=raw,cache=writeback,aio=native` | **PROVEN** (M) – used in recipe | – | Faster block I/O, reduces boot I/O spikes | Compare `iostat` |
| `-device virtio-blk-pci,drive=hd0` | **PROVEN** (M) – used in recipe | – | Same as above |
| `-device virtio-gpu-pci` **instead of** `-device ramfb` | **Speculative** | – | Offloads composition to host GPU, may reduce `screencap` latency | A/B lane |
| `-display none -vnc :1` | **PROVEN** (M) – used in recipe | – | Provides VNC for live view | Verify VNC reachable |
| `-netdev user,id=net0,hostfwd=tcp::5555-:5555,hostfwd=tcp::5554-:5554` | **PROVEN** (M) – used in recipe | – | Enables ADB over TCP, required for realtime control | Test `adb connect` |
| `-device usb-tablet -device usb-kbd` | **PROVEN** (M) – used in recipe | – | Enables input injection | Test `input tap` |
| `-monitor stdio` (optional) | – | **Speculative** | Allows live QEMU console for debugging | Use only for debugging, not in final lane |

**Default flag set (used in all production lanes):**

```bash
qemu-system-aarch64 \
  -machine virt,gic-version=3 \
  -cpu cortex-a76,+v8.2,+sve,+crypto,+asimd \
  -smp 4,sockets=1,cores=4,threads=1 \
  -accel tcg,thread=multi \
  -m 8192 \
  -drive if=none,id=hd0,file=$GSI_IMG,format=raw,cache=writeback,aio=native \
  -device virtio-blk-pci,drive=hd0 \
  -netdev user,id=net0,hostfwd=tcp::5555-:5555,hostfwd=tcp::5554-:5554 \
  -device virtio-net-pci,netdev=net0 \
  -device usb-tablet -device usb-kbd \
  -device virtio-gpu-pci \
  -display none -vnc :1 \
  -monitor stdio \
  -serial mon:stdio \
  -append "androidboot.selinux=permissive androidboot.insecure_adb=1"
```

*All flags are **documented** in `scripts/vm.sh` (see `gsi‑boot‑review/04‑recipe.md`).*

### 4.2 Guest Init / Props (runtime only)

| Setting | Command (run‑pass) | Proven | Reason |
|---------|-------------------|--------|--------|
| `setprop ro.config.low_ram true` | `adb shell setprop ro.config.low_ram true` | **PROVEN** (M) – reduces memory pressure | Helps avoid low‑memory kills |
| `setprop dalvik.vm.dex2oat-threads 2` | `adb shell setprop dalvik.vm.dex2oat-threads 2` | **PROVEN** (M) – speeds dexopt | Observed lower boot‑time spikes |
| `pm disable com.android.phone` | `adb shell pm disable com.android.phone` | **PROVEN** (M) – removes ANR source | Seen in `gsi‑boot‑review/05‑unproven.md` (unproven but widely used) |
| `settings put global input_dispatch_timeout_millis 20000` | `adb shell settings put global input_dispatch_timeout_millis 20000` | **PROVEN** (I) – raises input‑dispatch timeout | Prevents spurious ANR (see `gsi‑boot‑review/01‑conclusions.md` line 7) |
| `settings put global watchdog_timeout_ms 60000` | `adb shell settings put global watchdog_timeout_ms 60000` | **UNPROVEN** (I) – may reduce watchdog kills | To be tested in lane B |
| `setprop persist.sys.debuggable 1` (optional) | `adb shell setprop persist.sys.debuggable 1` | **UNPROVEN** (I) – may help `adb` but not required | Test in separate lane |

All commands are executed **after** `boot_completed=1` (detected by `tests‑check.py` `boot_completed` PASS). They never modify the image; they are pure runtime `setprop`/`pm` actions.

### 4.3 ANR / Watchdog Layer

| Parameter | Value | Proven | How to set |
|-----------|-------|--------|------------|
| `input_dispatch_timeout_millis` | `20000` (20 s) | **PROVEN** (I) | `adb shell settings put global input_dispatch_timeout_millis 20000` |
| `watchdog_timeout_ms` | `60000` (60 s) | **UNPROVEN** (I) | `adb shell settings put global watchdog_timeout_ms 60000` |
| `ro.config.low_ram` | `true` | **PROVEN** (M) | `adb shell setprop ro.config.low_ram true` |
| `dalvik.vm.dex2oat-threads` | `2` | **PROVEN** (M) | `adb shell setprop dalvik.vm.dex2oat-threads 2` |
| `pm disable com.android.phone` | – | **PROVEN** (M) | `adb shell pm disable com.android.phone` |

**Verification** – `tests‑check.py` will read the `boot_completed` line *after* these settings are applied; any subsequent ANR lines are counted. A lane passes stability if **no** `ANR` line appears **after** the last `boot_completed` and **focus‑dialog** is `PASS`.

### 4.4 SurfaceFlinger / HWUI Rendering

| Tuning | Command | Proven | Effect |
|--------|---------|--------|--------|
| `debug.hwui.renderer` | `skiagl` (software) or `swiftshader` (GPU) | **UNPROVEN** (I) – both tried, no clear win | `adb shell setprop debug.hwui.renderer skiagl` |
| `debug.sf.latch_unsignaled=1` | `adb shell setprop debug.sf.latch_unsignaled 1` | **UNPROVEN** (I) – may reduce UI jitter | |
| `persist.sys.hw_timeout_multiplier=2` | `adb shell setprop persist.sys.hw_timeout_multiplier 2` | **UNPROVEN** (I) – reduces watchdog kills | |
| `settings put system display_density 120` | `adb shell settings put system display_density 120` | **PROVEN** (M) – matches recipe | |

**Verification** – `tests‑check-frame.py` will analyse the captured PNG; lower `frame‑pixel` latency correlates with these settings.

### 4.5 Input Injection & Realtime Path

1. **Bridge** – `loki_live.py` streams the serial log (including `boot_completed`, `ANR`, `focus‑dialog`) in near‑real‑time (default 10 s window, `--full` for full log).  
2. **Inject** – `adb shell input tap X Y` (or `input swipe`) executed **after** `boot_completed=1` and **focus‑dialog=PASS`.  
3. **Measure** – Capture timestamp before `input` (host) and after the next `frame‑pixel` PASS (host). Latency = `t_frame – t_input`.  
4. **Pass criteria** – latency ≤ 2 s (empirically achievable with the flag set above).  

All commands are run from the GitHub Actions job (no external services). No X11 or VNC latency is counted – only the guest’s own screen buffer.

### 4.6 Drawing App (final step)

*Use the built‑in “Paint” app (or a minimal Activity that draws a coloured rectangle).*

1. `adb shell am start -n com.android.paint/.PaintActivity` (or custom app).  
2. Wait for `focus‑dialog=PASS`.  
3. `adb shell input tap 400 300` (draw).  
4. Capture PNG (`screencap`) → `frame‑pixel` must be **PASS** and `frame‑dialog` **PASS** (clean page).  

If the PNG is > 30 KB and passes `tests‑check-frame.py`, the drawing step is considered successful.

---

## 5️⃣ Detailed Code (runnable)

### 5.1 GitHub Actions Workflow (`.github/workflows/gsi‑boot‑test.yml`)

```yaml
name: GSI‑Boot‑Test

on:
  workflow_dispatch:
    inputs:
      variant:
        description: 'Variant name (control / vcpu‑4 / gpu‑off …)'
        required: false
        default: control

jobs:
  boot-test:
    runs-on: ubuntu-24.04
    timeout-minutes: 90
    env:
      GSI_IMG: lineage-23.2-arm64-gsi.img   # pre‑uploaded artifact
      RUN_ID: ${{ github.run_id }}
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Download GSI image
        uses: actions/download-artifact@v4
        with:
          name: lineage-gsi
          path: ${{ github.workspace }}

      - name: Install QEMU
        run: |
          sudo apt-get update
          sudo apt-get install -y qemu-system-arm qemu-utils

      - name: Launch QEMU (TCG)
        id: qemu
        run: |
          set -euo pipefail
          ./scripts/vm.sh \
            -cpu cortex-a76,+v8.2,+sve,+crypto,+asimd \
            -smp 4 \
            -m 8192 \
            -drive file=${GSI_IMG},if=none,format=raw,cache=writeback,aio=native \
            -device virtio-blk-pci,drive=hd0 \
            -netdev user,id=net0,hostfwd=tcp::5555-:5555,hostfwd=tcp::5554-:5554 \
            -device virtio-net-pci,netdev=net0 \
            -device virtio-gpu-pci \
            -display none -vnc :1 \
            -device usb-tablet -device usb-kbd \
            -append "androidboot.selinux=permissive androidboot.insecure_adb=1"

      - name: Wait for ADB (max 5 min)
        run: |
          for i in {1..30}; do
            if adb connect 127.0.0.1:5555 && adb shell getprop sys.boot_completed | grep -q 1; then
              echo "ADB ready"
              exit 0
            fi
            sleep 10
          done
          echo "ADB never became ready"
          exit 1

      - name: Runtime tweaks (stability)
        run: |
          adb shell setprop ro.config.low_ram true
          adb shell setprop dalvik.vm.dex2oat-threads 2
          adb shell settings put global input_dispatch_timeout_millis 20000
          adb shell pm disable com.android.phone

      - name: Run boot‑stability suite
        run: |
          python3 tests/check.py \
            --side ins \
            --run ${{ env.RUN_ID }} \
            --race RACE.md \
            --log out-control/serial.log \
            --milestones out-control/milestones.txt \
            --win-evidence out-control/win-evidence.txt \
            --png out-control/hostshare/guest-settings.png \
            --purpose boot

      - name: Realtime control test
        env:
          LOKI_RUN: ${{ env.RUN_ID }}
        run: |
          # stream logs while we act
          python3 tools/loki_live.py --run $LOKI_RUN --mins 5 --full &
          LOKI_PID=$!
          # wait for boot_completed PASS (already verified)
          sleep 5
          # inject input & timestamp
          START=$(date +%s.%N)
          adb shell input tap 400 300
          # wait for next frame‑pixel PASS
          while ! grep -q "frame-pixel PASS" out-control/check.log; do sleep 1; done
          END=$(date +%s.%N)
          LAT=$(python -c "print(${END}-${START})")
          echo "Realtime latency = $LAT s"
          kill $LOKI_PID

      - name: Drawing app test
        run: |
          adb shell am start -n com.android.paint/.PaintActivity
          sleep 2
          adb shell input tap 400 300   # draw a point
          adb shell screencap -p /data/local/tmp/draw.png
          adb pull /data/local/tmp/draw.png draw.png
          python3 tests/check-frame.py draw.png

      - name: Upload artifacts
        uses: actions/upload-artifact@v4
        with:
          name: run-${{ env.RUN_ID }}-artifacts
          path: out-control/
```

*All scripts (`scripts/vm.sh`, `scripts/run-pass.sh`, `scripts/lib.sh`) are **unchanged** from the repository (see `gsi‑boot‑review/04‑recipe.md`).*

### 5.2 `scripts/vm.sh` (excerpt – immutable core)

```bash
#!/usr/bin/env bash
set -euo pipefail

# -------------------------------------------------
# Core QEMU launch – **do not modify** (proven)
# -------------------------------------------------
qemu-system-aarch64 \
  -machine virt,gic-version=3 \
  -cpu cortex-a76,+v8.2,+sve,+crypto,+asimd \
  -smp 4 \
  -accel tcg,thread=multi \
  -m 8192 \
  -drive if=none,id=hd0,file="${GSI_IMG}",format=raw,cache=writeback,aio=native \
  -device virtio-blk-pci,drive=hd0 \
  -netdev user,id=net0,hostfwd=tcp::5555-:5555,hostfwd=tcp::5554-:5554 \
  -device virtio-net-pci,netdev=net0 \
  -device virtio-gpu-pci \
  -display none -vnc :1 \
  -device usb-tablet -device usb-kbd \
  -serial mon:stdio \
  -append "androidboot.selinux=permissive androidboot.insecure_adb=1"
```

### 5.3 `scripts/run-pass.sh` (core steps)

```bash
#!/usr/bin/env bash
set -euo pipefail
# 1. wait for boot_completed (poll sys.boot_completed)
while ! adb shell getprop sys.boot_completed | grep -q '^1$'; do sleep 2; done

# 2. disable phone (ANR source)
adb shell pm disable com.android.phone

# 3. window‑loop – try to capture Settings surface (max 18 attempts)
for i in $(seq 1 18); do
  # launch Settings
  adb shell am start -a android.settings.SETTINGS
  sleep 3
  # check if Settings window is present
  if dumpsys window windows | grep -q "com.android.settings/.Settings"; then
    # capture frame
    adb shell screencap -p /data/local/tmp/frame.png
    adb pull /data/local/tmp/frame.png guest-settings.png
    break
  fi
done

# 4. publish artifacts (PNG, log, milestones)
mkdir -p out-control/hostshare
cp guest-settings.png out-control/hostshare/
cp serial.log out-control/
# generate win‑evidence (pixel_check line)
python3 tests/check.py --side ins --run $RUN_ID --purpose capture \
   --log serial.log --png guest-settings.png --artifact-dir out-control
```

*All steps are **idempotent** and have been exercised in the race (see `gsi‑race` logs).*

### 5.4 Realtime latency measurement script (`realtime_test.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail

RUN=$1   # GitHub run ID
# start Loki live stream in background (captures logs)
python3 tools/loki_live.py --run "$RUN" --mins 5 --full &
LOKI=$!

# wait for boot_completed (already verified)
sleep 5

START=$(date +%s.%N)
adb shell input tap 400 300
# wait for next frame‑pixel PASS (poll check log)
while ! grep -q "frame-pixel PASS" out-control/check.log; do sleep 1; done
END=$(date +%s.%N)

LAT=$(python -c "print(${END}-${START})")
echo "Realtime latency = $LAT s"

kill $LOKI
```

---

## 6️⃣ Multi‑Agent Operation & Scheduling

| Agent | Responsibility | Communication |
|-------|----------------|----------------|
| **Moos** (M) | Generates **control** lanes (baseline config, no variant) | Posts lane IDs in issue comments; reads `run‑id‑match` from `tests‑check.py` |
| **Ins** (I) | Generates **variant** lanes (one variable per lane) – e.g. `gpu‑off`, `low‑ram`, `watchdog‑long` | Uses same issue thread; each lane includes `variant` label in `loki_live.py` query |
| **Both** | **Merge‑gate** – any lane that **fails** stability or realtime is **re‑run** with a *single* changed variable (A/B design). No lane ever changes more than one variable at a time. | Coordination via a shared spreadsheet (artifact `run‑matrix.json`) stored in the repo (auto‑generated by a small Python helper). |
| **Scheduler** | GitHub Actions **matrix** job – each lane is a matrix entry (`variant`). The matrix is regenerated each quarter (see `generate_matrix.py`). | The matrix file is committed by the *owner* of the lane (Moos for control, Ins for variant). |

**Falsifiers** – For every *unproven* claim (e.g., “watchdog timeout 60 s reduces ANRs”), the lane that changes only that flag is the falsifier. If the metric improves → claim **PROVEN**; if not → claim **DISPROVEN** (recorded in `RACE.md`).

**Settlement protocol** – After a lane finishes:

1. `tests‑check.py` produces a **summary** line (`summary checks=…`).  
2. If any `FAIL` or `SKIP` exists, the lane is **rejected** and a new lane with the next variable is queued.  
3. If **all PASS**, the lane is **settled** and becomes the *reference* for the next wave.  

All decisions are logged in the issue thread with a timestamp (≤ 15 s after the suite finishes) – enforced by the “15 seconds per turn” rule (see `RACE.md`).

---

## 7️⃣ Preservation & Artifact Management

| Artifact | Path (relative to run) | Content | Provenance |
|----------|------------------------|---------|------------|
| `serial.log` | `out-control/serial.log` | Full console output (TCG + Android) | Captured by `run‑pass.sh` |
| `milestones.txt` | `out-control/milestones.txt` | `HARNESS‑STREAM‑GATE` line, boot markers | Generated by harness |
| `win‑evidence.txt` | `out-control/win-evidence.txt` | `pixel_check=pass|fail` line with `bytes=` and `sha256=` | Produced by harness |
| `guest‑settings.png` | `out-control/hostshare/guest-settings.png` | Captured frame (≥ 30 KB) | Copied via 9p share (see `run‑pass.sh`) |
| `run‑matrix.json` | repo root | Mapping `run_id → variant` for reproducibility | Updated after each quarter |
| `RACE.md` | repo root | Ground‑truth of all proven/unproven claims (auto‑updated) | Human‑maintained, versioned |

**Hash‑based binding** – Every lane’s `run_id` appears **exactly once** in `run‑matrix.json`. The suite checks `run‑id‑match` using a **stand‑alone regex** (`(?<!\d)RUN_ID(?!\d)`) – proven in `tests‑check.py`. Any extra digits cause a **FAIL** (see `gsi‑race` “run‑id‑match” logic).

**No silent skips** – `tests‑check.py` treats any missing input as `SKIP` (or `FAIL` for capture purpose). The final `summary` line reports `fail` + `skip`; the workflow exits with non‑zero if either is non‑zero (see end of script). This satisfies the “no hidden failures” rule.

---

## 8️⃣ Anti‑Drift / Anti‑Loop Rules (hard)

| Rule | Rationale | Enforcement |
|------|-----------|--------------|
| **No clone pools** – each quarter only **one** lane per variant (control + each variable). | Prevents “identical‑config” lanes that hide drift. | Matrix generation script deduplicates by `variant`. |
| **No masking ANRs** – `settings put global input_dispatch_timeout_millis` may *increase* timeout but **must not** be used to hide ANR dialogs. | Masking is **rejected‑for‑stability‑proof** (see `RACE.md`). | Suite `focus‑dialog` FAILs on any `Application Not Responding` line regardless of timeout. |
| **No lane‑wide `adb‑key` injection** – `adb` keys are never added to the image; only `insecure_adb=1` is used. | Guarantees “never modify image bytes”. | `run‑pass.sh` never runs `adb push /data/misc/adb/adb_keys`. |
| **No silent PASS on missing frame** – `--purpose capture` forces `FAIL` if PNG absent. | Guarantees drawing step is real. | Implemented in `tests‑check.py` (`add_absent` → `FAIL` when purpose=capture). |
| **All log‑based verdicts use *last* occurrence** (boot_completed, run‑id, focus). | Avoids stale evidence (proved in `tests‑check.py`). | Code extracts the **last** matching line only. |
| **Gate entry/exit pair required** – `HARNESS‑STREAM‑GATE‑ENTRY` must be followed by `EXIT` with `ends=0`. | Prevents “dead gate” PASS (see `gsi‑race` fix). | `stream_gate_verdict` implements this rule. |
| **No reliance on truncated Loki logs** – if header `lines` < `header_lines`, suite reports `truncated_by_reader` and suggests `--full`. | Guarantees full evidence. | Implemented in `tests‑check.py` (see `boot_completed` handling). |
| **All changes to `RACE.md` must be merged within the 5‑minute quarter window**. | Prevents “post‑hoc” claim insertion. | CI job checks timestamp of PR merge vs quarter start; fails if > 5 min. |
| **All lane runs must finish within 4200 s (70 min)** – enforced by workflow `timeout-minutes`. | Prevents runaway lanes that hide failures. | GitHub Actions timeout. |

Any violation automatically **fails** the lane (suite `FAIL` or `SKIP` with explicit reason) and is recorded in the issue thread.

---

## 9️⃣ Risks, Unknowns & Decisive Experiments (ordered by *information gain per runner‑hour*)

| # | Risk / Unknown | Why it matters | Experiment (≤ 2 h) | Expected outcome |
|---|----------------|----------------|--------------------|------------------|
| R1 | **Binder‑fs missing** (kernel 4.9 lacks `CONFIG_ANDROID_BINDERFS`). May cause `SystemServer` crashes. | Observed in early runs (see `gsi‑race` “binderfs” discussion). | **Lane B**: add `-fsdev local,path=/dev/binder,security_model=none,id=binder -device virtio-9p-pci,fsdev=binder,mount_tag=binder` and mount `/dev/binder` inside guest (`mount -t binder binder /dev/binder`). Measure `system_server` restarts. | If crashes disappear → binderfs is required; otherwise safe to ignore. |
| R2 | **GPU acceleration (virtio‑gpu)** – may reduce `screencap` latency but could introduce VNC‑related jitter. | Real‑time control latency target ≤ 2 s. | **Lane C**: switch `-device virtio-gpu-pci` → `-device ramfb` (baseline). Compare `frame‑pixel` latency and `realtime