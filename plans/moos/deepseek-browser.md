# DeepSeek — browser route plan (2026-12-22)

Route: browser. Date: 2026-12-22. Source: chat.deepseek.com
(https://chat.deepseek.com/a/chat/s/0602dcf9-f47f-42ce-a936-62738a9f5c4b),
free browser route (Deep thinking + Smart Search). Sign-in was completed
by user takeover (Google sign-in by the user during takeover, after an
earlier sign-in-wall stop). Brief: `brief.md` in this folder.
Answer verbatim below, not truncated (formatting/citation superscripts
as rendered).

> **⚠ OFF-TOPIC — DO NOT TREAT AS APPLICABLE PLAN.** DeepSeek invented a
> false premise (Pixel GSI on a physical Xiaomi Redmi 9, codename
> lancelot, flashed via adb/fastboot) unrelated to the brief
> (LineageOS 23.2 GSI under QEMU TCG on arm64 GitHub runners).
> Kept raw for the record only, as evidence of model failure on this
> brief. None of its steps apply to the actual task.

---

# Pixel GSI on Redmi 9 (lancelot) — Boot Diagnosis, Stabilization, and Speed Plan

Document version: 1.0
Target device: Xiaomi Redmi 9 / Redmi 9 Prime, codename lancelot (also reported as galahad / lava in some firmware), MediaTek MT6768 Helio G80, arm64-v8a.
Objective: Diagnose and fix GSI boot failure, then reach a stable, fast Android build with minimal time, minimal context loss, and no useless retry loops.
Primary target: Pixel 16 GSI if technically feasible.
Fallback order: Pixel 15 GSI → Pixel 14 GSI → LineageOS / AOSP GSI with VNDK 29/30 support → lancelot-specific Android 16 ROM if GSI is proven infeasible on the stock vendor.
Assistants: A = Muse (browser, log reading, decision-making, file writing). B = terminal assistant on the user’s Windows PC (adb/fastboot execution, log capture).
Rule: One change per cycle. Every cycle must leave a timestamped log and a one-line state update before the next change.

## 1. Context summary: verified facts vs unknowns
### 1.1 Verified / strongly supported facts
- Device identity: lancelot is the Redmi 9 / Redmi 9 Prime family. It is A-only, not A/B, and uses dynamic partitions inside a super partition. The super partition is approximately 7 GB on this device.
- Partition layout: logical partitions include system, vendor, product, and possibly system_ext; the bootloader cannot flash logical partitions directly. fastbootd is required for system flashing and resizing.
- AVB / vbmeta: lancelot firmware typically contains vbmeta, vbmeta_system, and vbmeta_vendor. Flashing a GSI almost always requires disabling verity and verification on all present vbmeta partitions.
- Kernel version depends on firmware base: older MIUI / Android 10–11 firmware is on Linux 4.14.x; newer MIUI 12.5 / 13 firmware moves to Linux 4.19.x. Android 16 custom work for MT6768 exists, but it relies on a 4.19 kernel with backports or a custom kernel, not a 4.14 kernel without backports.
- Stock vendor API is old: lancelot launched with Android 10, vendor API level around 29. Even later MIUI 13 / Android 12 firmware is still in the vendor API 31–32 range, far below the vendor freeze level expected by modern Pixel GSIs. This is the single most important feasibility constraint.
- Android 16 custom ROMs for lancelot exist (AlphaDroid 16, Infinity X 3.12, Lunaris AOSP, LineageOS 23.2 unofficial) and recommend firmware V13.0.4.0 for lancelot. These are device-specific ROMs, not generic Pixel GSIs, and they include a matching kernel. They are the most reliable path to Android 16 on this device if the Pixel 16 GSI gate fails.
- Official Android 16 GSI exists and is built from the same AOSP/GMS sources as Pixel builds. ARM64+GMS SHA-256: 38e52cb0a3331a5ee0c653a4da2401ce74598a955acbd00aa85b6326036154c5. ARM64 SHA-256: 8227714351abe504eb27920d0e95c1b672722d2b7c9c9610dad2aee768624add.
- Official Android 15 GSI ARM64+GMS SHA-256: 8f4089d0fd00f7ed7e711bc668dae36a38535c2df4a9350bbe7c655fb6565bc2.
- Official Android 14 GSI ARM64+GMS SHA-256: 2026a0e788abf09a91421a4f83b7d766bfe1ec82707e3b6a5ca74f6c65212fc8.
- TWRP / OrangeFox can back up nvram, nvdata, nvcfg, persist, protect1, protect2, and seccfg; these are the critical MTK partitions for IMEI and modem state. nvram and nvdata must be backed up before any wipe.

### 1.2 Unknowns that must be collected before any flash
Do not assume these; Phase 1 collects them:
- Exact current build fingerprint, Android version, security patch, and kernel version.
- ro.treble.enabled, ro.vndk.version, ro.vendor.api_level, ro.board.api_level.
- ro.build.ab_update and ro.boot.slot_suffix — confirm A-only.
- Whether system is logical and its current size and free space in super.
- Which vbmeta partitions exist (vbmeta, vbmeta_system, vbmeta_vendor).
- Recovery variant and version, and whether it supports dynamic partitions and decryption.
- Current firmware base (MIUI version, Android version, 4.14 vs 4.19).
- Whether the bootloader is unlocked and whether the device is currently in a bootloop, fastboot, fastbootd, or recovery.

## 2. Roles, handoff protocol, and anti-drift rules
### 2.1 Assistant roles
A — Muse: Browser, file writing, log reasoning, web search. Allowed: Read logs, parse signatures, choose next GSI, write STATE.md and handoff instructions, verify hashes from official sources. Forbidden: Run adb/fastboot, guess partition sizes, ask for facts already in STATE.md.
B — PC terminal: adb, fastboot, PowerShell, file hashing, pulling logs. Allowed: Execute scripts, capture full outputs, append B_to_A.md, pull logs to logs/, never interpret. Forbidden: Decide next GSI, skip a backup, re-run a failed identical command without new evidence.

### 2.2 Handoff contract
Every B → A handoff must contain exactly: Timestamp; Phase number and command block executed; Absolute path to the full log file; One-line result: OK, FAIL, or PARTIAL; For failures: the last 20 lines of the log pasted into handoff/B_to_A.md.
Every A → B handoff must contain: Next phase and exact command block to run; The success criterion (what string must appear, what file must exist); The stop condition (when to stop and return the log instead of retrying); One change only.

### 2.3 Global anti-loop rules
- No flash without a verified SHA-256. A verifies the hash against the official source before B flashes.
- No flash without a completed backup of nvram, nvdata, nvcfg, persist, protect1, protect2, seccfg, and proinfo.
- Maximum two failed boot attempts per GSI version. After the second failure with the same log signature, do not retry the same image. Switch variant or roll back.
- Maximum three flash attempts total for one GSI family. Then stop and re-evaluate the vendor/kernel gate.
- If fastboot devices returns nothing for more than 10 minutes, stop. Check cable, port, driver, and whether the device is in fastbootd vs bootloader fastboot. Do not spam commands.
- Never repeat an identical command unless a new variable has changed (different image, different vbmeta, different wipe state).
- Logs are append-only. Never overwrite a previous log. If a log is unreadable, pull it again; do not reconstruct it from memory.
- Context preservation: STATE.md is the single source of truth. If A and B disagree, STATE.md wins until a new log proves otherwise.

## 3. State and log preservation layout
Create this exact tree on the PC. All paths in the scripts assume it.
C:\lancelot-gsi\
├─ STATE.md
├─ handoff\ A_to_B.md, B_to_A.md
├─ logs\ 20260101_120000_inventory.txt, 20260101_121000_backup.txt, ...
├─ backups\ nvram.img, nvdata.img, nvcfg.img, persist.img, protect1.img, protect2.img, seccfg.img, proinfo.img, SHA256SUMS.txt
├─ images\ gsi\, firmware\, recovery\
└─ scripts\ 01_inventory.ps1, 02_backup_critical.ps1, 03_pull_logs.ps1, 04_verify_hash.ps1, parse_bootlog.py

### 3.1 STATE.md template
A writes this before Phase 1 and updates it after every B handoff.
# lancelot GSI state
## Identity
- Device codename: lancelot
- Model: (from ro.product.model)
- Build fingerprint: (from ro.build.fingerprint)
- Android version: (from ro.build.version.release)
- SDK: (from ro.build.version.sdk)
- Security patch: (from ro.build.version.security_patch)
- Kernel: (from /proc/version)
- A/B or A-only: (from ro.build.ab_update / ro.boot.slot_suffix)
- Dynamic partitions: (from ro.boot.dynamic_partitions)
- Treble: (from ro.treble.enabled)
- VNDK: (from ro.vndk.version)
- Vendor API level: (from ro.vendor.api_level)
- Board API level: (from ro.board.api_level)
## Partition facts
- super size: / system logical: yes/no / system size: / free space in super: / vbmeta partitions present: / recovery variant/version:
## Current phase
- Phase: / Last action: / Last result: / Next action:
## GSI candidate
- Family: Pixel 16 / Pixel 15 / Pixel 14 / LineageOS / lancelot-ROM
- Variant: arm64 / arm64_ab
- Image path: / SHA-256 expected: / SHA-256 observed: / Hash verified by A: yes/no
## Boot attempts
| # | GSI | Variant | vbmeta flashed | Wipe method | Result | Log | Signature |
## Stop conditions hit
- [ ] Two same-signature failures / [ ] Three flash attempts / [ ] IMEI/NV loss / [ ] Fastboot not detected >10 min

### 3.2 Handoff files
handoff/A_to_B.md — A writes one block: Timestamp; Phase; Run exactly this command block; Success criterion; Stop condition; Do not run any other command.
handoff/B_to_A.md — B appends one block: Timestamp; Phase; Command block executed; Log file; Result: OK / FAIL / PARTIAL; Last 20 lines.

## 4. Boot stack layers and failure mapping
Use this to avoid random flashing. Each failure mode belongs to a layer.
- L0 Bootloader / AVB — preloader, lk, vbmeta, verified boot. Signature: Reboot under 3 seconds; logo flashes and immediately restarts; avb or vbmeta errors. Diagnostic: fastboot getvar all; vbmeta flags; bootloader fastboot vs fastbootd.
- L1 Kernel — Linux 4.14 / 4.19; BPF, modules, cmdline. Signature: Panic, Kernel panic, Unable to handle kernel NULL pointer, no adb, pstore. Diagnostic: /proc/version; pstore; dmesg if boot reaches init.
- L2 Init / first stage — init, fstab, dm-verity, mount, encryption. Signature: Bootloop around 10–15 seconds; init: ... failed, Failed to mount, metadata errors. Diagnostic: TWRP recovery.log; adb shell dmesg; pstore.
- L3 Vendor / VNDK / HAL — vendor partition, VNDK, linker namespaces, HALs. Signature: linker: cannot locate symbol, dlopen failed, vndk errors, servicemanager crashes. Diagnostic: logcat; ro.vndk.version; vendor API level.
- L4 System / framework — system partition, apex, system_server. Signature: FATAL EXCEPTION IN SYSTEM PROCESS, SystemServer crashes, zygote loop. Diagnostic: logcat; apexd; vintf.
- L5 SELinux — policy, contexts. Signature: avc: denied, init: ... permission denied, service start failures. Diagnostic: logcat; dmesg | grep avc.
- L6 Data / encryption — userdata, metadata, fscrypt. Signature: Failed to mount /data, metadata mount failure, encryption errors. Diagnostic: TWRP format data; ro.crypto.state.
Timing rule: Reboot under 3 seconds → L0 bootloader/AVB. Stop and fix vbmeta before touching the GSI. Reboot at 10–15 seconds → L1/L2 init, mount, verity, SELinux, or Treble mismatch. Pull logs before reflashing. Boot reaches boot animation then loops → L3/L4, usually VNDK, HAL, or system_server.

## 5. Phase 0 — Safety gates and prerequisites
Owner: B executes; A verifies state.
### 5.1 Preconditions
- Battery above 50%, preferably above 60%.
- Original USB cable; direct rear USB port; no hub.
- Bootloader unlocked. If not, stop; unlocking wipes data and requires Mi account binding.
- Platform-tools installed and on PATH. Verify with B: adb version; fastboot --version.
- Device is detected: adb devices -l or fastboot devices. If neither works, do not proceed. Check driver, cable, and device mode.
### 5.2 Mandatory backup notice
Before any GSI flash, the following partitions must be backed up: nvram, nvdata, nvcfg, persist, protect1, protect2, seccfg, proinfo. This is not optional. IMEI loss is the most expensive failure on MTK devices.
### 5.3 Rollback path must exist before first flash
B must download the matching stock fastboot ROM for lancelot before flashing the GSI. Verify the package contains flash_all.bat or the SP Flash Tool scatter file. Record the ROM version and path in STATE.md. If no rollback ROM is available, do not flash.

## 6. Phase 1 — Read-only inventory
Owner: B executes script; A parses the log and fills STATE.md.
### 6.1 PowerShell inventory script
Create C:\lancelot-gsi\scripts\01_inventory.ps1.
```powershell
# 01_inventory.ps1
# Read-only inventory for lancelot. No flashing, no writes to device.
$ErrorActionPreference = "Continue"
$ts   = Get-Date -Format "yyyyMMdd_HHmmss"
$root = "C:\lancelot-gsi"
$log  = Join-Path $root "logs\${ts}_inventory.txt"
New-Item -ItemType Directory -Force -Path (Split-Path $log) | Out-Null
function Write-Log { param([string]$Text); $Text | Tee-Object -FilePath $log -Append }
Write-Log "=== lancelot inventory $ts ==="
Write-Log "--- adb devices ---"
adb devices -l 2>&1 | Tee-Object -FilePath $log -Append
$state = (adb get-state 2>$null)
Write-Log "ADB_STATE=$state"
if ($state -eq "device") {
    $props = @("ro.product.device","ro.product.model","ro.product.name","ro.build.fingerprint","ro.build.version.release","ro.build.version.sdk","ro.build.version.security_patch","ro.build.display.id","ro.treble.enabled","ro.build.ab_update","ro.boot.slot_suffix","ro.boot.dynamic_partitions","ro.boot.dynamic_partitions_retrofit","ro.vndk.version","ro.vendor.api_level","ro.board.api_level","ro.board.first_api_level","ro.product.first_api_level","ro.boot.verifiedbootstate","ro.boot.flash.locked","ro.crypto.state","ro.crypto.type","ro.build.type","ro.debuggable","ro.vendor.build.fingerprint","ro.bootimage.build.fingerprint","ro.system.build.fingerprint","ro.product.build.fingerprint")
    foreach ($p in $props) { $v = (adb shell getprop $p 2>$null); Write-Log ("PROP {0} = {1}" -f $p, $v) }
    Write-Log "--- kernel ---"; adb shell cat /proc/version 2>&1 | Tee-Object -FilePath $log -Append
    Write-Log "--- cmdline ---"; adb shell cat /proc/cmdline 2>&1 | Tee-Object -FilePath $log -Append
    Write-Log "--- partitions (/proc/partitions) ---"; adb shell cat /proc/partitions 2>&1 | Tee-Object -FilePath $log -Append
    Write-Log "--- block devices ---"; adb shell ls -l /dev/block/by-name 2>&1 | Tee-Object -FilePath $log -Append
    Write-Log "--- df ---"; adb shell df -h 2>&1 | Tee-Object -FilePath $log -Append
    Write-Log "--- mounts ---"; adb shell mount 2>&1 | Tee-Object -FilePath $log -Append
    Write-Log "--- logical partition info ---"; adb shell lpdump 2>&1 | Tee-Object -FilePath $log -Append
    Write-Log "--- recovery log if present ---"
    adb shell "ls -l /tmp/recovery.log 2>/dev/null && tail -200 /tmp/recovery.log" 2>&1 | Tee-Object -FilePath $log -Append
}
Write-Log "--- fastboot getvar all ---"
fastboot getvar all 2>&1 | Tee-Object -FilePath $log -Append
Write-Log "--- fastboot critical vars ---"
foreach ($v in @("current-slot","slot-count","is-logical:system","is-logical:vendor","partition-size:system","partition-size:vendor","partition-size:super","partition-size:product","has-slot:system","has-slot:vendor")) {
    $out = (fastboot getvar $v 2>&1); Write-Log ("GETVAR {0} :: {1}" -f $v, ($out -join " | "))
}
Write-Log "=== inventory complete ==="; Write-Output "LOG=$log"
```
Run: powershell -ExecutionPolicy Bypass -File C:\lancelot-gsi\scripts\01_inventory.ps1
B then appends to handoff/B_to_A.md with the log path and Result: OK if the file exists.
### 6.2 What A extracts from the inventory
A reads the log and fills these fields in STATE.md: ro.build.ab_update and ro.boot.slot_suffix → confirm A-only; ro.boot.dynamic_partitions → true; ro.treble.enabled → must be true; ro.vndk.version → numeric VNDK level; ro.vendor.api_level → numeric vendor API level; Kernel major.minor from /proc/version; lpdump output → system size, product size, and free space in super; fastboot getvar is-logical:system → must be yes; vbmeta partition presence from ls -l /dev/block/by-name; Recovery variant from ro.build.fingerprint or TWRP version string.
If ro.treble.enabled is not true, stop: the device is not Treble-compliant and GSI flashing will not work. If ro.build.ab_update is true, the GSI variant must be arm64_ab; if false, arm64. Do not assume A-only without this check.

## 7. Decision tree — is Pixel 16 GSI feasible?
Owner: A decides; B does not choose images. Run this gate after Phase 1. Do not skip gates and do not “just try it” to see what happens.
### 7.1 Gate conditions
G1 Treble: ro.treble.enabled=true — expected true — Pass if true.
G2 Architecture: arm64-v8a — arm64-v8a — Pass.
G3 A/B: arm64_ab if ro.build.ab_update=true; arm64 if false — A-only, false — Use arm64, not arm64_ab.
G4 Vendor API / VNDK: Official Android 16 GSI is validated on Pixel devices with modern vendor API levels. Treat vendor API level ≥ 202404 as the safe threshold. Stock lancelot vendor API is around 29–32 — Fail.
G5 Kernel: 4.19 with eBPF backports, or 5.4+; 4.14 without backports is high-risk — 4.14 or 4.19 depending on firmware — Fail on 4.14; marginal on 4.19.
G6 Free space: super free space ≥ GSI system image size + 100 MB — super ~7 GB; depends on current logical partitions — Verify from lpdump.
### 7.2 Decision
If G4 fails — which it will on stock lancelot vendor — Pixel 16 GSI is not feasible on the stock vendor. Do not spend a flash attempt on it. Record Pixel 16 GSI: INFEASIBLE (vendor API < 202404) in STATE.md.
If G4 passes — only possible if a newer vendor partition has been installed — then check G5 and G6. If G5 is 4.19 and G6 has enough space, attempt Pixel 16 GSI once with the arm64 variant and the official SHA-256.
### 7.3 Fallback selection
Because G4 fails on stock lancelot, select the fallback in this order:
1. Lancelot-specific Android 16 ROM (AlphaDroid 16, Infinity X 3.12, Lunaris AOSP, LineageOS 23.2 unofficial). These are built for the device, include the correct kernel, and recommend firmware V13.0.4.0. This is the fastest route to a stable Android 16, but it is not a GSI.
2. LineageOS / AOSP GSI with explicit VNDK 29/30 support. Use a GSI family that states support for old VNDK levels. Do not use an official Google Pixel GSI; it is built for modern vendors.
3. Pixel 15 or Pixel 14 GSI only if the GSI release notes explicitly allow the device’s vendor API level. Even then, expect VNDK/linker failures on stock vendor. One attempt maximum per version, with full logs.
Hard rule: If the goal is “Android 16 on lancelot,” the lancelot-specific ROM is more likely to succeed than a Pixel 16 GSI. If the goal is strictly a GSI, use the LineageOS GSI with VNDK 30 support.

## 8. Phase 2 — Backup critical partitions
Owner: B executes; A verifies file hashes and sizes. This phase must complete before any wipe or flash.
### 8.1 PowerShell backup script
Create C:\lancelot-gsi\scripts\02_backup_critical.ps1.
```powershell
# 02_backup_critical.ps1
# Requires: device booted into TWRP, adb shell available as root.
$ErrorActionPreference = "Continue"
$ts = Get-Date -Format "yyyyMMdd_HHmmss"; $root = "C:\lancelot-gsi"
$backupDir = Join-Path $root "backups"; $log = Join-Path $root "logs\${ts}_backup.txt"
New-Item -ItemType Directory -Force -Path $backupDir | Out-Null
function Write-Log { param([string]$Text); $Text | Tee-Object -FilePath $log -Append }
$parts = @("nvram","nvdata","nvcfg","persist","protect1","protect2","seccfg","proinfo","boot","dtbo","vbmeta","vbmeta_system","vbmeta_vendor")
Write-Log "=== backup $ts ==="; Write-Log "ADB state: $(adb get-state 2>$null)"
foreach ($p in $parts) {
    $remote = "/sdcard/${p}.img"; $local = Join-Path $backupDir "${p}.img"
    Write-Log "--- $p ---"; adb shell "rm -f $remote" 2>&1 | Tee-Object -FilePath $log -Append
    $dd = adb shell "dd if=/dev/block/by-name/$p of=$remote bs=1M 2>&1" 2>&1; Write-Log ($dd -join "`n")
    if (adb shell "test -s $remote" 2>$null) {
        adb pull $remote $local 2>&1 | Tee-Object -FilePath $log -Append
        if (Test-Path $local) { $hash = (Get-FileHash $local -Algorithm SHA256).Hash; $size = (Get-Item $local).Length; Write-Log ("HASH {0} {1} SIZE {2}" -f $p, $hash, $size) } else { Write-Log "PULL_FAILED $p" }
    } else { Write-Log "DD_FAILED_OR_EMPTY $p" }
}
$manifest = Join-Path $backupDir "SHA256SUMS.txt"
if (Test-Path $manifest) { Remove-Item $manifest }
Get-ChildItem $backupDir -Filter *.img | ForEach-Object { $h = (Get-FileHash $_.FullName -Algorithm SHA256).Hash; "{0}  {1}" -f $h, $_.Name | Add-Content $manifest }
Write-Log "Manifest written: $manifest"; Write-Log "=== backup complete ==="; Write-Output "LOG=$log"
```
Run: powershell -ExecutionPolicy Bypass -File C:\lancelot-gsi\scripts\02_backup_critical.ps1
### 8.2 Verification by A
A reads the backup log and verifies: Every partition has HASH and SIZE; nvram.img and nvdata.img exist and are non-zero; The manifest contains all expected partitions; No DD_FAILED or PULL_FAILED lines. If any critical partition failed, do not proceed. Fix the TWRP root/adb access first.
### 8.3 Restore procedure if IMEI is lost
If after GSI flashing the device has no IMEI / no baseband:
adb push C:\lancelot-gsi\backups\nvram.img /sdcard/nvram.img
adb push C:\lancelot-gsi\backups\nvdata.img /sdcard/nvdata.img
adb shell "dd if=/sdcard/nvram.img of=/dev/block/by-name/nvram bs=1M"
adb shell "dd if=/sdcard/nvdata.img of=/dev/block/by-name/nvdata bs=1M"
adb shell "dd if=/sdcard/nvcfg.img of=/dev/block/by-name/nvcfg bs=1M"
adb shell "dd if=/sdcard/persist.img of=/dev/block/by-name/persist bs=1M"
adb reboot
Restore only after confirming the image hashes match SHA256SUMS.txt.

## 9. Phase 3 — Firmware base and recovery preparation
Owner: A decides whether the firmware base must change; B executes.
### 9.1 Firmware base rule
- Pixel 16 GSI on stock lancelot vendor: not feasible. Do not update firmware hoping to make it feasible; the vendor API remains too low.
- Lancelot-specific Android 16 ROM: use firmware V13.0.4.0 for lancelot. This is the recommended base for the current Android 16 ROMs.
- LineageOS / AOSP GSI with VNDK 30 support: keep the newest MIUI 13 / Android 12 firmware available for the device, because it provides the 4.19 kernel and S vendor. Older MIUI 12 / Android 11 firmware is 4.14 and R vendor and is more likely to fail on modern GSIs.
If the device is already on MIUI 13 / Android 12, do not downgrade unless the selected GSI explicitly requires an older vendor. Downgrading introduces anti-rollback risk on some Xiaomi firmware.
### 9.2 Recovery preparation
The recovery must support: Dynamic partitions / super; Decryption of /data for the current Android version; adb shell as root for backup.
If the current TWRP cannot mount /data or cannot see logical partitions, replace it with the lancelot-specific OrangeFox or the recovery recommended by the ROM author. OrangeFox is reported to support Android 10–13 decryption on lancelot and should be flashed to the recovery partition only, not boot.
fastboot flash recovery C:\lancelot-gsi\images\recovery\orangefox-lancelot.img
fastboot reboot recovery
After reboot, verify: adb shell "ls -l /dev/block/by-name"; adb shell "lpdump". If lpdump fails or /data cannot mount, stop and fix recovery before proceeding.

## 10. Phase 4 — Flash the GSI
Owner: B executes; A has already verified the hash and variant. This phase is written for an arm64 A-only dynamic-partition device. Do not use arm64_ab on lancelot unless Phase 1 proves ro.build.ab_update=true.
### 10.1 Verify the image hash before flashing
$img = "C:\lancelot-gsi\images\gsi\system.img"; $expected = "<SHA256_FROM_A>"; $actual = (Get-FileHash $img -Algorithm SHA256).Hash
if ($actual -ne $expected) { throw "HASH MISMATCH: $actual != $expected" }; Write-Output "HASH_OK $actual"
Do not flash if HASH_OK is not printed.
### 10.2 Enter fastbootd
Logical partitions cannot be flashed from bootloader fastboot. Use fastbootd.
adb reboot fastboot
# or if already in fastboot: fastboot reboot fastboot
Verify: fastboot getvar is-logical:system (expected: is-logical:system: yes); fastboot getvar is-userspace (expected: is-userspace: yes). If is-userspace is no, you are in bootloader fastboot, not fastbootd. Run fastboot reboot fastboot again.
### 10.3 Disable verity and verification on all present vbmeta partitions
Use the stock vbmeta images from the matching firmware, or an empty vbmeta if the GSI package provides one. The flags must be applied.
fastboot --disable-verity --disable-verification flash vbmeta C:\lancelot-gsi\images\firmware\vbmeta.img
fastboot --disable-verity --disable-verification flash vbmeta_system C:\lancelot-gsi\images\firmware\vbmeta_system.img
fastboot --disable-verity --disable-verification flash vbmeta_vendor C:\lancelot-gsi\images\firmware\vbmeta_vendor.img
If a partition does not exist, skip it. The XDA lancelot guide and multiple lancelot threads confirm these three partitions are present on this device and that the disable flags are required.
### 10.4 Free space and resize if needed
Check current sizes: fastboot getvar partition-size:system; fastboot getvar partition-size:product; fastboot getvar partition-size:super.
If the GSI system.img is larger than the current system partition, delete product first. This is a common step for GSIs on dynamic-partition devices.
fastboot delete-logical-partition product
Then resize system to the image size plus a small margin. Compute the size in bytes:
$imgSize = (Get-Item "C:\lancelot-gsi\images\gsi\system.img").Length; $newSize = $imgSize + 100MB; fastboot resize-logical-partition system $newSize
If resize-logical-partition fails because there is not enough free space in super, delete another unused logical partition (for example system_ext only if the GSI does not require it) or use a smaller GSI variant. Do not delete vendor.
### 10.5 Flash system
fastboot flash system C:\lancelot-gsi\images\gsi\system.img
Expected output: Sending 'system' ... OKAY and Writing 'system' ... OKAY.
### 10.6 Wipe data
A GSI change almost always requires a data format, not just a wipe. Encryption metadata and fscrypt keys from the old system must be removed. From fastbootd: fastboot -w. If fastboot -w fails, boot to recovery and use Format Data (not “Wipe”) in TWRP/OrangeFox. Then reboot to fastbootd and continue.
### 10.7 Reboot and start timing
fastboot reboot
Start a timer. Record in STATE.md: Time to first logo; Time to boot animation; Whether the device restarts before the animation; Whether adb becomes available. Do not interrupt the first boot for at least 10 minutes. First boot after a GSI flash can take longer than normal.

## 11. Phase 5 — First-boot diagnostics
Owner: B captures logs; A parses.
### 11.1 If the device boots to Android
Capture a baseline immediately:
adb shell getprop ro.build.fingerprint; adb shell getprop ro.build.version.release; adb shell getprop ro.vndk.version; adb shell getprop ro.vendor.api_level
adb shell dumpsys battery | Select-String "level"
adb shell logcat -b all -d > C:\lancelot-gsi\logs\firstboot_logcat.txt
adb shell dmesg > C:\lancelot-gsi\logs\firstboot_dmesg.txt
A parses for FATAL, ANR, avc: denied, linker, and vndk.
### 11.2 If the device bootloops
Capture before reflashing anything. This is the most important rule in the document.
If adb is available during the loop:
adb logcat -b all -d > C:\lancelot-gsi\logs\bootloop_logcat.txt
adb shell dmesg > C:\lancelot-gsi\logs\bootloop_dmesg.txt
adb shell "cat /sys/fs/pstore/console-ramoops 2>/dev/null" > C:\lancelot-gsi\logs\bootloop_pstore.txt
adb shell "cat /proc/last_kmsg 2>/dev/null" > C:\lancelot-gsi\logs\bootloop_last_kmsg.txt
If adb is not available, boot to recovery and pull:
adb pull /tmp/recovery.log C:\lancelot-gsi\logs\recovery_after_bootloop.log
adb shell "cat /sys/fs/pstore/console-ramoops 2>/dev/null" > C:\lancelot-gsi\logs\pstore_recovery.txt
Also capture fastboot state: fastboot getvar all > C:\lancelot-gsi\logs\fastboot_after_bootloop.txt
### 11.3 Python log parser for A
Create C:\lancelot-gsi\scripts\parse_bootlog.py.
```python
#!/usr/bin/env python3
"""
parse_bootlog.py — quick signature extraction for lancelot GSI boot logs.
Usage: python parse_bootlog.py <logfile> [<logfile2> ...]
"""
import re, sys
PATTERNS = {
    "AVB / vbmeta": r"\bavb\b|vbmeta|verified.?boot|avb_.*fail",
    "VNDK / vendor API": r"vndk|vendor.?api|ro\.vndk|linker.*namespace",
    "SELinux denial": r"avc:\s*denied|selinux.*denied|permission denied",
    "Mount failure": r"failed to mount|mount.*failed|cannot mount|mount.*error",
    "Fatal / crash": r"FATAL EXCEPTION|Fatal signal|init:.*fatal|system_server.*crash",
    "Linker error": r"linker.*error|cannot locate symbol|dlopen failed|library.*not found",
    "BPF / kernel": r"\bbpf\b|ebpf|kernel panic|Unable to handle kernel",
    "Encryption / metadata": r"fscrypt|metadata.*mount|decrypt.*fail|encryption.*fail",
    "Zygote / system_server": r"zygote|system_server|SystemServer",
    "apex / vintf": r"apexd|apex.*fail|vintf.*fail|hidl.*fail",
}
def main():
    if len(sys.argv) < 2:
        print("usage: parse_bootlog.py <logfile> [...]"); sys.exit(1)
    for path in sys.argv[1:]:
        print(f"\n{'='*70}\nFILE: {path}\n{'='*70}")
        try:
            with open(path, "r", errors="ignore") as f: text = f.read()
        except OSError as e:
            print(f"ERROR: {e}"); continue
        lines = text.splitlines(); print(f"lines={len(lines)}")
        for name, pat in PATTERNS.items():
            rx = re.compile(pat, re.IGNORECASE)
            hits = [ln.strip() for ln in lines if rx.search(ln)]
            print(f"\n## {name} :: {len(hits)} hit(s)")
            for h in hits[:25]: print("  " + h)
            if len(hits) > 25: print(f"  ... {len(hits)-25} more")
if __name__ == "__main__": main()
```
A runs: python C:\lancelot-gsi\scripts\parse_bootlog.py C:\lancelot-gsi\logs\bootloop_logcat.txt
### 11.4 Signature-to-action table
- avb / vbmeta / reboot under 3 seconds — L0 — Re-flash all vbmeta partitions with disable flags; verify stock vbmeta hash.
- Failed to mount / metadata / encryption — L2 / L6 — Format data in recovery, then re-flash; do not just wipe.
- linker: cannot locate symbol / vndk — L3 — Vendor/VNDK mismatch; switch to a GSI with matching VNDK or use lancelot-specific ROM.
- FATAL EXCEPTION IN SYSTEM PROCESS / zygote — L4 — System image or GSI variant mismatch; try a different GSI version.
- avc: denied for critical services — L5 — SELinux policy mismatch; usually a symptom of vendor/system mismatch, not a standalone fix.
- kernel panic / no adb / pstore — L1 — Kernel/GSI incompatibility; do not retry same kernel/GSI pair.
- No error, stuck at logo — L2/L3 — Pull pstore and recovery.log; check lpdump and mount state.
After two failures with the same signature, stop. Do not flash the same GSI again.

## 12. Phase 6 — Stability and speed settings after boot
Apply only after the device boots and has been stable for at least one hour. These settings are non-destructive and can be reverted.
### 12.1 Reduce animation overhead
adb shell settings put global window_animation_scale 0.0
adb shell settings put global transition_animation_scale 0.0
adb shell settings put global animator_duration_scale 0.0
This is the highest-value speed change on a low-end MT6768. It does not affect app performance, only perceived responsiveness.
### 12.2 Disable unnecessary background activity
Do not disable GMS entirely; it breaks Play Services and can cause more wakeups. Instead, restrict background for apps that are not needed:
adb shell cmd appops set com.google.android.gms RUN_ANY_IN_BACKGROUND ignore
This is optional and reversible: adb shell cmd appops set com.google.android.gms RUN_ANY_IN_BACKGROUND allow. For a GMS-free GSI, skip this section.
### 12.3 Run dex optimization once after first boot
adb shell cmd package bg-dexopt-job
This can take several minutes. Run it once after the device has settled, not during first boot.
### 12.4 Thermal and CPU
Do not disable thermal throttling globally; on MT6768 that can cause overheating and battery damage. Instead: Use the kernel that comes with the lancelot-specific ROM if stability is the priority; If rooted, use a kernel manager profile that keeps the little cluster active and limits the big cluster only under sustained load; Avoid “performance governor” modules for daily use.
### 12.5 Disable visual bloat
adb shell settings put global ambient_display_enabled 0
adb shell settings put secure screensaver_enabled 0
Use a lightweight launcher if the GSI ships a heavy Pixel launcher. On a 3/4 GB device, launcher redraws are a common source of lag.
### 12.6 Verify post-tweak stability
Wait 30 minutes, then:
adb shell dumpsys battery | Select-String "level"; adb shell top -n 1 -m 10; adb shell logcat -d -t 500 | Select-String "FATAL|ANR|avc: denied"
If the device reboots or system_server restarts after tweaks, revert the last tweak. One tweak at a time.

## 13. Test checklist
Run this after the device has booted and settled for one hour.
### 13.1 Boot and system
□ Boots to lockscreen within 3 minutes on subsequent boots. □ No spontaneous reboot for 24 hours. □ adb shell getprop sys.boot_completed returns 1. □ No FATAL EXCEPTION IN SYSTEM PROCESS in logcat. □ No avc: denied for system_server, zygote, installd, or vold.
### 13.2 Hardware
□ Wi-Fi scans and connects. □ Bluetooth turns on and pairs. □ Mobile data works. □ Calls work (outgoing and incoming audio). □ SMS works. □ Camera opens and captures. □ Fingerprint enrolls and unlocks. □ GPS obtains a fix. □ Sensors (rotation, proximity) work. □ Charging works at expected rate.
### 13.3 Performance and stability
□ adb shell top -n 1 -m 10 shows no runaway process above 30% sustained. □ adb shell dumpsys batterystats --charged shows no abnormal wakeup count. □ UI navigation is responsive with animations at 0. □ No thermal shutdown during a 15-minute video or navigation session. □ adb shell logcat -d | Select-String "FATAL|ANR" returns nothing critical.
### 13.4 IMEI and modem
□ adb shell getprop gsm.sim.operator.alpha shows the carrier. □ Settings → About phone → IMEI shows a valid IMEI. □ Baseband version is not unknown.
If IMEI is missing, stop all GSI work and restore nvram / nvdata / nvcfg / persist before continuing.

## 14. Anti-loop rules and stop conditions
These are mandatory. They exist to prevent wasted time and context drift.
### 14.1 Stop immediately if
- The device is not detected in fastboot or adb for more than 10 minutes.
- IMEI or baseband disappears.
- The device shows a hard-brick sign: no fastboot, no recovery, no charging indicator.
- Two consecutive boot attempts produce the same log signature.
- Three flash attempts on the same GSI family have failed.
- The backup of nvram or nvdata failed.
### 14.2 Do not do these
- Do not flash a GSI without verifying its SHA-256.
- Do not use arm64_ab on lancelot unless ro.build.ab_update=true is proven.
- Do not flash system from bootloader fastboot; use fastbootd.
- Do not skip vbmeta disable flags.
- Do not “wipe” instead of “format data” after a GSI change.
- Do not retry the same GSI version after two identical failures.
- Do not re-ask for device facts that are already in STATE.md.
- Do not let B interpret logs; B only captures and hands off.
### 14.3 Maximum attempt budget
Pixel 16: 0 flash attempts on stock vendor (gate fails) → Fallback.
Pixel 15: 1 flash attempt, 2 boot attempts per flash → Switch to Pixel 14 or LineageOS GSI.
Pixel 14: 1 / 2 → Switch to LineageOS GSI.
LineageOS GSI with VNDK 30: 1 / 2 → Switch to lancelot-specific ROM.
Lancelot-specific Android 16 ROM: 2 / 2 → Rollback to stock.
This budget prevents endless loops. If the budget is exhausted, stop and roll back.

## 15. Rollback plan
Owner: B executes; A confirms rollback ROM matches the device region and version.
### 15.1 Rollback triggers
Hard brick signs; IMEI loss that cannot be restored; Three GSI failures; The user decides to stop.
### 15.2 Stock fastboot ROM rollback
Download the lancelot fastboot ROM matching the device region. For Android 16 custom ROM work, V13.0.4.0 is the recommended base, but for a full rollback use the latest stable fastboot ROM available for the device. Extract the ROM. Confirm it contains flash_all.bat, flash_all.sh, or flash_all_lock.bat. Boot the device into fastboot: adb reboot bootloader; fastboot devices. Run the flash script from the extracted ROM directory: cd C:\lancelot-gsi\images\firmware\stock-rom; .\flash_all.bat. Do not interrupt the flash. Do not unplug the cable. After the script completes, the device reboots. First boot of stock firmware can take several minutes.
### 15.3 Restore critical partitions after rollback
If the stock ROM does not restore IMEI, restore the backups:
adb push C:\lancelot-gsi\backups\nvram.img /sdcard/nvram.img
adb push C:\lancelot-gsi\backups\nvdata.img /sdcard/nvdata.img
adb shell "dd if=/sdcard/nvram.img of=/dev/block/by-name/nvram bs=1M"
adb shell "dd if=/sdcard/nvdata.img of=/dev/block/by-name/nvdata bs=1M"
adb shell "dd if=/sdcard/nvcfg.img of=/dev/block/by-name/nvcfg bs=1M"
adb shell "dd if=/sdcard/persist.img of=/dev/block/by-name/persist bs=1M"
adb reboot
Verify IMEI and baseband after reboot.
### 15.4 If fastboot is unavailable
Use SP Flash Tool with the lancelot scatter file and the stock firmware. This is the last-resort recovery for MTK devices. Do not attempt SP Flash Tool until you have confirmed the scatter file matches lancelot and the firmware is for the correct region. A wrong preloader can hard-brick the device.

## 16. Exact image references and hashes
### 16.1 Official Google GSI releases
Android 16 ARM64+GMS SHA-256 38e52cb0a3331a5ee0c653a4da2401ce74598a955acbd00aa85b6326036154c5 — Infeasible (vendor API too low).
Android 16 ARM64 SHA-256 8227714351abe504eb27920d0e95c1b672722d2b7c9c9610dad2aee768624add — Infeasible (same reason).
Android 15 ARM64+GMS SHA-256 8f4089d0fd00f7ed7e711bc668dae36a38535c2df4a9350bbe7c655fb6565bc2 — Low probability; verify vendor API gate.
Android 14 ARM64+GMS SHA-256 2026a0e788abf09a91421a4f83b7d766bfe1ec82707e3b6a5ca74f6c65212fc8 — Low probability; verify vendor API gate.
Download page: Android Developers — Generic System Image releases. Use the official page and accept the license before downloading. Do not use mirrors for the first attempt.
### 16.2 Lancelot-specific Android 16 ROMs
These are not GSIs. They are device-specific builds with matching kernels and are the recommended fallback for Android 16 on lancelot.
- AlphaDroid 16 QPR2 — Android 16 — Recommended firmware V13.0.4.0 for lancelot — KernelSU/Susfs kernel included; vanilla build available.
- Infinity X 3.12 — Android 16 — V13.0.4.0 for lancelot — Requires included 4.19 kernel; use recommended recovery.
- Lunaris AOSP 3.13 — Android 16 — V13.0.4.0 for lancelot — Unofficial; Kaeru included.
- LineageOS 23.2 unofficial — Android 16 — V13.0.4.0 — Nightly builds available.
Source rule: Download only from the ROM author’s official thread or the linked mirror in that thread. Verify the SHA-256 if the author provides one. Do not use random Telegram mirrors.

## 17. Sequencing summary between A and B
1 B Run 01_inventory.ps1 → logs/*_inventory.txt — File exists.
2 A Parse inventory, fill STATE.md, evaluate gates → STATE.md — G1–G6 evaluated.
3 A Decide Pixel 16 feasibility → handoff/A_to_B.md — If G4 fails, fallback selected.
4 B Run 02_backup_critical.ps1 → backups/*.img, hashes — All critical partitions present.
5 A Verify backup hashes → STATE.md update — No critical failure.
6 B Prepare recovery if needed → Recovery flashed — lpdump works, /data mounts.
7 B Verify GSI hash → HASH_OK — Hash matches A’s expected value.
8 B Flash vbmeta, resize, flash system, format data → Flash log — All OKAY.
9 B Reboot and capture first-boot logs → logs/firstboot_* — Boot or bootloop log.
10 A Parse logs, decide next action → STATE.md update — Stop if signature repeats.
11 B Apply stability tweaks → Tweaks log — Device remains stable.
12 B Run test checklist → Checklist in STATE.md — Pass/fail recorded.
Handoff rule: A never asks B to “try something” without a success criterion. B never proceeds past a failed gate. If a gate fails, B stops and hands the log to A.

## 18. Quick-reference command card
# Inventory
powershell -ExecutionPolicy Bypass -File C:\lancelot-gsi\scripts\01_inventory.ps1
# Backup
powershell -ExecutionPolicy Bypass -File C:\lancelot-gsi\scripts\02_backup_critical.ps1
# Verify hash
(Get-FileHash C:\lancelot-gsi\images\gsi\system.img -Algorithm SHA256).Hash
# Enter fastbootd
adb reboot fastboot
fastboot reboot fastboot
# Verify logical partition
fastboot getvar is-logical:system
fastboot getvar is-userspace
# Disable AVB
fastboot --disable-verity --disable-verification flash vbmeta C:\lancelot-gsi\images\firmware\vbmeta.img
fastboot --disable-verity --disable-verification flash vbmeta_system C:\lancelot-gsi\images\firmware\vbmeta_system.img
fastboot --disable-verity --disable-verification flash vbmeta_vendor C:\lancelot-gsi\images\firmware\vbmeta_vendor.img
# Free space if needed
fastboot delete-logical-partition product
fastboot resize-logical-partition system 3221225472
# Flash
fastboot flash system C:\lancelot-gsi\images\gsi\system.img
# Wipe
fastboot -w
# Reboot
fastboot reboot
# Bootloop logs
adb logcat -b all -d > C:\lancelot-gsi\logs\bootloop_logcat.txt
adb shell dmesg > C:\lancelot-gsi\logs\bootloop_dmesg.txt
adb shell "cat /sys/fs/pstore/console-ramoops 2>/dev/null" > C:\lancelot-gsi\logs\bootloop_pstore.txt
# Parse
python C:\lancelot-gsi\scripts\parse_bootlog.py C:\lancelot-gsi\logs\bootloop_logcat.txt
# Speed tweaks
adb shell settings put global window_animation_scale 0.0
adb shell settings put global transition_animation_scale 0.0
adb shell settings put global animator_duration_scale 0.0
adb shell cmd package bg-dexopt-job

## 19. Final decision summary
- Pixel 16 GSI on stock lancelot vendor is not feasible. The vendor API level is too low for the official Android 16 GSI. Do not waste a flash attempt on it.
- The fastest route to stable Android 16 on lancelot is a lancelot-specific Android 16 ROM (AlphaDroid 16, Infinity X 3.12, Lunaris AOSP, LineageOS 23.2 unofficial) with firmware V13.0.4.0 and the included kernel.
- If a GSI is mandatory, use a LineageOS/AOSP GSI that explicitly supports VNDK 29/30. Do not use an official Pixel GSI on the stock vendor.
- Before any flash: inventory, backup, hash verification, and rollback ROM must all be complete.
- After any bootloop: capture logs first. Reflashing without logs guarantees a wasted loop.
- Maximum two same-signature failures, then stop. The anti-loop budget in Section 14 is binding.
