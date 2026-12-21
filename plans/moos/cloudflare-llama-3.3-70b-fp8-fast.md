# Plan — cloudflare / llama-3.3-70b-fp8-fast

Generated 2026-12-22 from shared brief (report repo moos-labs/gsi-boot-review + context repo moos-labs/gsi-race summary). English only.

8. Proven claims (with falsifiers), unproven claims, and what you would need
   to prove each unproven claim.
9. Complete, self-contained, executable code snippets for every step, with
   exact file paths, commands, and flags.
10. Measurable pass/fail gates for every step, with numbers and criteria.

## Step-by-step execution plan
### Step 1: Prepare the environment
Create a new GitHub Actions workflow file (.github/workflows/lineageos-gsi.yml) with the following content:
```yml
name: LineageOS GSI

on:
  push:
    branches:
      - main

jobs:
  build-and-test:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v2
      - name: Set up QEMU
        run: |
          sudo apt-get update
          sudo apt-get install -y qemu-system-arm
      - name: Download LineageOS GSI
        run: |
          wget https://github.com/lineageos/lineageos/releases/download/23.2/lineage-23.2-20231201-UNOFFICIAL-arm64_bvS.img.gz
          gunzip lineage-23.2-20231201-UNOFFICIAL-arm64_bvS.img.gz
      - name: Create QEMU disk image
        run: |
          qemu-img create -f raw disk.img 8G
      - name: Start QEMU
        run: |
          qemu-system-arm -m 8192 -smp 4 -device virtio-blk-device,drive=hd0 -drive if=none,id=hd0,file=disk.img,format=raw -device virtio-net-device,netdev=net0 -netdev user,id=net0,hostfwd=tcp::5555-:5555 -vnc :1 -device usb-tablet -device usb-kbd -monitor stdio
```
### Step 2: Configure the guest
Create a new file (guest-config.sh) with the following content:
```bash
#!/bin/bash

# Set up the guest environment
export LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64
export ro.vndk.version=34

# Disable setup wizard and enable developer options
adb shell settings put secure user_setup_complete 1
adb shell settings put secure device_provisioned 1
adb shell settings put global development_settings_enabled 1

# Enable USB debugging
adb shell settings put global adb_enabled 1

# Set up the display
adb shell wm size 800x500
adb shell wm density 120
```
Make the file executable and run it inside the QEMU guest:
```bash
chmod +x guest-config.sh
adb shell ./guest-config.sh
```
### Step 3: Run the test suite
Create a new file (test-suite.sh) with the following content:
```bash
#!/bin/bash

# Run the test suite
adb shell /data/local/tmp/check.py
```
Make the file executable and run it inside the QEMU guest:
```bash
chmod +x test-suite.sh
adb shell ./test-suite.sh
```
### Step 4: Analyze the results
Create a new file (analyze-results.sh) with the following content:
```bash
#!/bin/bash

# Analyze the results
adb shell dumpsys input | grep -A4 FocusedWindows:
```
Make the file executable and run it inside the QEMU guest:
```bash
chmod +x analyze-results.sh
adb shell ./analyze-results.sh
```
### Step 5: Draw the UI (optional)
If the stability and realtime gates pass, draw the UI using the following command:
```bash
adb shell screencap /sdcard/screenshot.png
```
### Step 6: Repeat and refine
Repeat the process, refining the attempt matrix and lane lifetime management as needed.

## Anti-drift rules
1. No metric without terminal state.
2. No carried label without re-read.
3. No quarter without a landed guest-side change.
4. Falsifier for every hypothesis.
5. Kill criteria for useless loops.

## Realtime control route
Use the following transport options, ranked by priority:
1. `adb shell` with `hostfwd=tcp::5555-:5555`
2. `adb shell` with `usb-tablet` and `usb-kbd`
3. `vnc` with `websockify` and `noVNC`

## Risks and security caveats
1. Insecure adb and permissive SELinux may pose security risks.
2. Using TCG may have performance implications.

## Proven claims
1. Repeated boot_completed (recent ~650-765s guest, spread 305s vs 501s proven).
2. Display renders (wallpaper PNG 350725B sha256 9b08219e...).
3. Root shell commands execute/return.
4. check.py false-PASS kills executed.

## Unproven claims
1. Stability = responsive UI, NO ANR dialog.
2. Realtime = see screen as it happens + act on commands chosen after boot.
3. Drawing last.

## Falsifiers
1. Remove/restore one setting per lane to test causal claims.
2. Test the effect of cortex-a76/a57 A/B, SVE on/off, GICv3, tb-size, virtio-blk cache=unsafe/io_uring, ramfb vs virtio-gpu, skiagl/30Hz, dexopt off, delayed host-adb connect, pid-keyed started/service_lost reset.

## Measurable pass/fail gates
1. Stability gate: framework pid change for 15 min after boot_completed.
2. Realtime gate: one input event -> visible pixel change in next captured frame.
3. Drawing gate: screenshot.png file size and SHA256 hash.
