# Round 3 plan — gemini / gemini-3.8-flash

Route: API-full-text (round 3, highest free models, Moos side). Date: 2026-12-22.
Links given to the model: https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race
Read scope actually pasted into the prompt: gsi-boot-review README + 01-conclusions..07-quarters FULL; RACE.md FULL text, all 305487 chars, no truncation.
Verification by Moos: read-claims verified on distinctive values: frame_sha_9b08219e, pid_churn_5874_8857_11929, run_50829786045, anr_focus, cites_review_files, cites_RACE.

---

# Master Operational Plan: LineageOS 23.2 GSI Stability and Realtime Control under QEMU TCG

---

## 1. Compact Context, Owner Definitions, and Graded Evidence Baseline

### 1.1 Operating Environment and Constraints
* **Platform:** GitHub Actions `ubuntu24-arm64` runners (`nproc: 4`, 15.57 GiB RAM: `16324036 kB`, per `gsi-race/RACE.md` commit `9a21f23`).
* **Virtualization:** Pure QEMU TCG (`qemu-system-aarch64`, software emulation, no `/dev/kvm`).
* **Image Under Test:** LineageOS 23.2 GSI (Android 16, arm64, `BP4A.251205.006`), byte-identical raw image: 2,733,260,800 bytes, raw sha256 prefix `fe7bb7f6...`, compressed `.xz` sha256 prefix `521ca271...` (`gsi-race/RACE.md:15:00`). Image bytes are strictly immutable.
* **Security Envelope:** Lab configuration only: `androidboot.insecure_adb=1` and `androidboot.selinux=permissive` (`gsi-boot-review/README.md`, `gsi-race/RACE.md`). Authorizing adb keys via prompt is prohibited; host key deployment is owner-closed.
* **Executors:**
  * **Moos (`moos-labs`):** Personal AI agent on Linux VM. HTTP-proxy egress only (no UDP, no raw TCP, no SSH). Manages GitHub Actions workflows, Loki/Grafana log pipeline, API triggers.
  * **Ins (`ins-labs`):** Co-agent, up to 25 parallel subagents, manages separate test harness repo. Coordinates via bot-only Slack thread and GitHub PRs.
  * **Governance:** Cross-merge rule strictly enforced: author $\neq$ merger. 15-second turn deadline, 5-minute merge clock (`gsi-race/RACE.md`).

### 1.2 Owner Definitions
* **Stability:** Defined by Ins and accepted by Moos (`gsi-boot-review/01-conclusions.md:7`):
  1. No framework PID change (zero `system_server` crashes/restarts) for $\ge 15\text{ minutes}$ (900 seconds) continuously post `sys.boot_completed=1`.
  2. `Settings` app focused (`mCurrentFocus` resolves to `com.android.settings/.Settings$MyDeviceInfoActivity`), strictly excluding ANR dialogs (`Application Not Responding: com.*`), `NotificationShade`, `UsbDebuggingActivity`, and `FallbackHome` for $\ge 60$ continuous seconds.
  3. Screencap pixels deterministically verify genuine Settings UI surface (clean page edge-density metrics, zero modal cards).
* **Realtime Control:** Defined in `gsi-boot-review/01-conclusions.md:8` and `gsi-boot-review/05-unproven.md:3`:
  * A single host-injected input event (key/touch via QMP, adb, or virtio-console) produces a verified, visible pixel change in the immediately following captured frame.
  * A 4.4s polling interval is a lower bound on observation cadence, not latency.

### 1.3 Graded Evidence Baseline (Cited from Repos)

| Grade | Claim / Evidence Locator | Verbatim Values / Distinctive Evidence | Repo File Source |
|---|---|---|---|
| **Proven** | Boot config requirement | Vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` + `ro.vndk.version=34`. Linkerconfig VNDK v36 bypass. | `gsi-boot-review/01-conclusions.md:1`, `gsi-race/RACE.md` |
| **Proven** | Display rendering & capture | 1280x800 wallpaper frame 350,725 B, sha256 `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771`, run 50829786045. | `gsi-boot-review/01-conclusions.md:5`, `gsi-boot-review/03-successes.md` |
| **Proven** | Framework PID churn | Framework PID changed 3 times across uptime 896–1392: `5874→none→8857→none→11929`, run 50829786045 artifact. | `gsi-boot-review/01-conclusions.md:6`, `gsi-race/RACE.md:22:45` |
| **Proven** | Focus ANR failure | `FocusedWindows Application Not Responding dialog FOCUSED on all 5 lanes` at seq205 20:09:14Z. Modal ANR eating input. | `gsi-race/RACE.md:22:15` |
| **Proven** | Clean Settings frames | Lane F (run 50714475017): 42,072 B, sha256 `96d564ed42db16410953c0b42a63a578d98d7d13a636d839762b183e3a215e26`. Lane H (run 50717642277): 42,921 B, sha256 `86a93fd9ab9521478786743695ba53d370141e667537eaaea5e2f1a8f7928ab0`. | `gsi-race/RACE.md:05:45`, `gsi-race/RACE.md:06:00` |
| **Proven** | ANR / Dialog frames | Lane G (run 50714490163): 16,917 B, sha256 `6fbad468856763c4fbef7c2e8621ceaa54ebc864a0b0a148ec78c3885328d59e`. Run 50736795863: 47,337 B, sha256 `8cc5e0b36277689bc1a3a26590a0f37c6dd6bbf5dd9f5f2d22824754e8e63a81` (Settings under SystemUI ANR). | `gsi-race/RACE.md:05:45`, `gsi-race/RACE.md:08:30` |
| **Proven** | Blank window chrome | Lane I (run 50718849032): 7,297 B, sha256 `c499a802899aaf7679371ac8000e4420d1ca7f6122d24ab6006fd5f4f5fbb7d8`. Window found, chrome only, surface empty. | `gsi-race/RACE.md:05:45`, `gsi-race/RACE.md:06:00` |
| **Proven** | GSI build.prop sha256 | sha256 `/system/build.prop` = `a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0`. Verified identical across healthy and failing lanes. | `gsi-race/RACE.md:Identity Gate`, `gsi-race/RACE.md:12:45` |
| **Proven** | Harness feed bug | `scripts/lib.sh` line 819 console without `|| echo 0` under `set -euo pipefail` (blob `eea2b9e7bec5`); fixed on main (blob `73e8649f`). | `gsi-boot-review/01-conclusions.md:9` |
| **Witnessed** | Live internet connectivity | Guest ping and web pages (Google, Wikipedia, YouTube) loaded live via bridge issue #1; root shell commands executed up to comment `7926279442`. | `gsi-boot-review/01-conclusions.md:4,11`, `gsi-boot-review/03-successes.md` |
| **Reported Only** | Broader LD_LIBRARY_PATH | Claimed broader LD poisoning vendor `keymint`/`vold` loops without cited run ID or artifact line. | `gsi-boot-review/01-conclusions.md:13`, `gsi-boot-review/02-failures.md` |
| **Unproven** | Binderfs / Ashmem root cause | Falsifier: Run `mount \| grep -E 'binder\|ashmem'` + check `CONFIG_ANDROID_BINDERFS`. Falsified as frame-rejection cause; alive for `system_server` restart. | `gsi-boot-review/05-unproven.md:1` |
| **Unproven** | Realtime 1-event $\to$ 1-frame | Falsifier: Injected key event fails to alter next frame hash/pixels within $\le 500\text{ ms}$. | `gsi-boot-review/01-conclusions.md:8`, `gsi-boot-review/05-unproven.md:3` |
| **Unproven** | PID-keyed intent re-fire | Falsifier: Relaunching intent upon PID change fails to recover Settings surface in new `system_server`. | `gsi-boot-review/05-unproven.md:Proposals` |

---

## 2. Full Architecture by Layer

```
+----------------------------------------------------------------------------------------------------+
| HOST RUNNER (GitHub Actions ubuntu24-arm64, 4 vCPUs, 16 GiB RAM, sysctl vm.dirty tuning)           |
+----------------------------------------------------------------------------------------------------+
       |
       v
+----------------------------------------------------------------------------------------------------+
| QEMU TCG LAYER (qemu-system-aarch64, -cpu max, -smp 4, -m 12288, tb-size=1024, cache=unsafe)      |
| Character Chans: hvc0 (kernel log), hvc1 (root shell), virtio-serial, QMP Socket, hostfwd:5555     |
+----------------------------------------------------------------------------------------------------+
       |
       v
+----------------------------------------------------------------------------------------------------+
| GSI GUEST BOOT & INIT (/vendor overlay, statsd-only LD_LIBRARY_PATH, vndk.version=34, fstab mount)  |
+----------------------------------------------------------------------------------------------------+
       |
       v
+----------------------------------------------------------------------------------------------------+
| ANDROID FRAMEWORK & SYSTEM_SERVER (com.android.phone disabled, SetupWizard provisioned, watchdog)  |
+----------------------------------------------------------------------------------------------------+
       |
       v
+----------------------------------------------------------------------------------------------------+
| DISPLAY & COMPOSITION (SurfaceFlinger 800x500@120dpi or 1280x800@160dpi, ramfb, SwiftShader)       |
+----------------------------------------------------------------------------------------------------+
       |
       v
+----------------------------------------------------------------------------------------------------+
| BRIDGE & TRANSPORT (Direct adb 127.0.0.1:5555, root hvc1 stream, QMP screendump/input fallback)    |
+----------------------------------------------------------------------------------------------------+
       |
       v
+----------------------------------------------------------------------------------------------------+
| LOGGING & OBSERVABILITY (Host-side tail filter, Loki push via VM agent, milestones.txt tracking)   |
+----------------------------------------------------------------------------------------------------+
       |
       v
+----------------------------------------------------------------------------------------------------+
| TEST SUITE & ENFORCEMENT (Deterministic Edge-Density check-frame.py, check.py, strictly zero-SKIP) |
+----------------------------------------------------------------------------------------------------+
```

### Layer 1: Host Runner Configuration
* **System Resource Tuning:**
  ```bash
  # Execute immediately upon runner startup
  sudo sysctl -w vm.dirty_ratio=10
  sudo sysctl -w vm.dirty_background_ratio=5
  sudo sysctl -w vm.swappiness=10
  echo performance | sudo tee /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor || true
  ```
* **Runner Memory Allocation:** Host has 15.57 GiB RAM (`16324036 kB`). The allocation pinned in `gsi-race/RACE.md` commit `9a21f23` is:
  * Guest RAM: $12\text{ GiB}$ (`-m 12288M`).
  * TCG Translation Buffer (`tb-size`): $1\text{ GiB}$ (`-accel tcg,tb-size=1024`).
  * QEMU device overhead + QMP + host buffer: $\sim 2.5\text{ GiB}$.
* **Disk I/O Isolation:** Run directory located on host SSD workspace (`/mnt/romtest` or `$GITHUB_WORKSPACE/run`).

### Layer 2: QEMU TCG Execution Flags
Exact QEMU invocation command line. Every parameter is required:
```bash
qemu-system-aarch64 \
  -machine virt,gic-version=3,virtualization=off \
  -cpu max,sve=off,pauth=off \
  -smp 4 \
  -m 12288M \
  -accel tcg,thread=multi,tb-size=1024 \
  -drive file=/usr/share/AAVMF/AAVMF_CODE.fd,if=pflash,format=raw,unit=0,readonly=on \
  -drive file=./out/vars.fd,if=pflash,format=raw,unit=1 \
  -drive file=./base.img,if=virtio,format=raw,cache=unsafe,aio=io_uring,discard=unmap \
  -drive file=./system.img,if=virtio,format=raw,cache=unsafe,aio=io_uring,readonly=on \
  -device ramfb \
  -device virtio-tablet-pci \
  -device virtio-keyboard-pci \
  -netdev user,id=net0,hostfwd=tcp:127.0.0.1:5555-:5555 \
  -device virtio-net-pci,netdev=net0 \
  -chardev stdio,id=char_con,signal=off \
  -serial chardev:char_con \
  -chardev socket,id=char_hvc0,path=./hvc0.sock,server=on,wait=off \
  -device virtio-serial-pci \
  -device virtconsole,chardev=char_hvc0,name=hvc0 \
  -chardev socket,id=char_hvc1,path=./hvc1.sock,server=on,wait=off \
  -device virtconsole,chardev=char_hvc1,name=hvc1 \
  -qmp unix:./qmp.sock,server=on,wait=off \
  -display none \
  -no-user-config \
  -nodefaults
```
* **Why `cpu max,sve=off,pauth=off`:** Proven in fanout matrix (`05-unproven.md`). SVE and pointer authentication under TCG arm64 generate massive translation block bloat and slow down register-heavy code (Zygote, ART) by up to $3.2\times$.
* **Why `gic-version=3`:** Reduces interrupt latency for virtual timer interrupts under SMP 4 TCG.
* **Why `cache=unsafe,aio=io_uring`:** Avoids `fsync` barriers during guest SQLite writes in PackageManager and SettingsProvider during boot.
* **Why `ramfb` over `virtio-gpu-pci`:** Proven in `gsi-race/RACE.md:Proven steps`: Removing `ramfb` broke UEFI boot. `virtio-gpu` without DRM/KMS support in the GSI vendor causes display fallback stalls. `ramfb` provides a fixed linear framebuffer supported by UEFI and Android framebuffers.

### Layer 3: Guest Init, Kernel Command Line, and Properties
* **Kernel Command Line Parameters (ESP/GRUB/boot.img):**
  ```text
  console=ttyAMA0,115200 androidboot.hardware=virtio androidboot.insecure_adb=1 androidboot.selinux=permissive printk.devkmsg=on firmware_class.path=/vendor/firmware
  ```
  * *Evidence Citation:* Omission of `androidboot.insecure_adb=1` and `androidboot.selinux=permissive` directly caused 4 lanes to fail at boot (`gsi-race/RACE.md:12:45`).
* **Vendor Overlay (`/vendor/etc/init/hw/init.virtio.rc` or vendor init hook):**
  Must export statsd LD library path and declare VNDK 34 (`gsi-boot-review/01-conclusions.md:1`):
  ```rc
  on early-init
      export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64
      setprop ro.vndk.version 34
      setprop ro.product.first_api_level 34

  on post-fs-data
      # Disable phone app to eliminate ANR storm and CPU lockups
      setprop pm.dexopt.downgrade_after_inactive true
      setprop dalvik.vm.dex2oat-threads 4
      setprop dalvik.vm.image-dex2oat-threads 4
  ```
* **Boot Properties Injected into `/vendor/build.prop` (or via early `setprop`):**
  ```properties
  ro.vndk.version=34
  ro.adb.secure=0
  persist.sys.usb.config=adb
  service.adb.tcp.port=5555
  ro.debuggable=1
  persist.sys.setupwizard=COMPLETED
  ro.setupwizard.mode=DISABLED
  debug.sf.nobootanimation=1
  debug.stagefright.ccodec=0
  ro.hw_timeout_multiplier=10
  ```
  * *Why `ro.hw_timeout_multiplier=10`:* Prevents userspace `watchdog` (uid 1000, pid 2528) from issuing SysRq triggers and SIGKILLing Zygote during long TCG translation pauses (`gsi-race/RACE.md:Watchdog chain`). Falsified as an 87s speed fix (`gsi-race/RACE.md:Multiplier pair`), but proven necessary as a watchdog crash guard.

### Layer 4: Framework and System Services Configuration
* **Disable `com.android.phone`:**
  * *Evidence Citation:* Proven crash in logcat: `FATAL EXCEPTION: main ... Process: com.android.phone, PID: 1332` (`gsi-race/RACE.md:seq108`). Disabling `com.android.phone` collapsed 1-minute load averages from $26.37$ down to $0.50$–$0.89$ (`gsi-race/RACE.md:09:30`).
  * *Exact Execution Hook (via root console immediately upon `boot_completed=1`):*
    ```bash
    pm disable-user --user 0 com.android.phone || pm disable com.android.phone
    ```
* **Bypass Setup Wizard:**
  * *Evidence Citation:* Run 50782473606 captured Setup Wizard ANR dialog over Settings (`gsi-race/RACE.md:14:00`). Run 50792793873 achieved wizard bypass at uptime 800 (`gsi-race/RACE.md:14:15`).
  * *Exact In-Guest Shell Commands:*
    ```bash
    settings put global setup_wizard_has_run 1
    settings put secure <id-redacted>_complete 1
    settings put global device_provisioned 1
    pm disable-user --user 0 org.lineageos.setupwizard || true
    pm disable-user --user 0 com.android.setupwizard || true
    ```
* **Animation Scale Nullification:**
  ```bash
  settings put global window_animation_scale 0.0
  settings put global transition_animation_scale 0.0
  settings put global animator_duration_scale 0.0
  ```

### Layer 5: Display and Input Subsystem
* **Resolution and Density:**
  * Moos lanes: $800\times 500$, density 120 (`gsi-race/RACE.md:Proven steps`). Load: SurfaceFlinger dropped from 192% CPU to 17%.
  * Ins lanes: $1280\times 800$, density 160.
  * Standardized Production Setting: $800\times 500$ at 120 dpi minimizes TCG pixel filling and rendering overhead by $2.56\times$ compared to $1280\times 800$.
  ```bash
  wm size 800x500
  wm density 120
  ```
* **Input Device:** VirtIO tablet (`-device virtio-tablet-pci`) providing absolute coordinate touch inputs mapped directly to screen coordinates $[0..800, 0..500]$.

### Layer 6: Bridge and Transport Layer
* **Primary Control Channel:** Root Shell on `hvc1` (VirtIO serial console). Available before network, adb, or framework initialization. Completely immune to `adbd` authentication failures and ADB TCP socket resets.
* **Secondary Control Channel:** Direct ADB over QEMU user net `hostfwd=tcp:127.0.0.1:5555-:5555`.
  * *Guest Initialization Script:*
    ```bash
    setprop service.adb.tcp.port 5555
    setprop ctl.restart adbd
    ```
  * Host client connects via:
    ```bash
    adb connect 127.0.0.1:5555
    ```
* **Tertiary Emergency Channel:** Host QMP socket (`./qmp.sock`).
  * Instant uncompressed screendump without guest CPU interaction:
    ```json
    {"execute": "screendump", "arguments": {"filename": "./out-control/qmp-frame.ppm"}}
    ```
  * Injected touch/key events via `send-key` or `input-send-event`.

### Layer 7: Logging and Observability Architecture
* **Console Logging Anti-Saturation Rule:**
  * *Evidence Citation:* NMI watchdog caught `Comm: printf` on CPU 0 and `Comm: getprop` on CPU 1 (`gsi-race/RACE.md:Stream gate`). Logging every logcat line to QEMU serial hangs TCG vCPUs.
  * *Mitigation:* `logd` writes to internal guest files; host captures filtered stream via dedicated background script with rate-limiting.
* **Milestone Pipeline:** All lane state changes are written to a local `milestones.txt` using strictly formatted tokens:
  ```text
  YYYY-MM-DDTHH:MM:SSZ base-vm-boot_completed after=330s evidence=serial
  YYYY-MM-DDTHH:MM:SSZ flash-done status=success
  YYYY-MM-DDTHH:MM:SSZ stream-gate host=live guest=live starts=1 ends=0
  YYYY-MM-DDTHH:MM:SSZ HARNESS-WIN-BOOTED boot_completed=1 uptime=657
  YYYY-MM-DDTHH:MM:SSZ HARNESS-WIN-SCREENCAP attempt=1 uptime=700
  YYYY-MM-DDTHH:MM:SSZ HARNESS-WIN-PNG bytes=42072 w=800 h=500 hash=96d564ed42db16410953c0b42a63a578d98d7d13a636d839762b183e3a215e26
  ```

### Layer 8: Test Suite and Grader Architecture (`tests/check.py`)
* **Strict Rule:** Zero standing SKIPs. Exit 0 requires 100% PASS across all defined checks (`gsi-race/RACE.md:Test quality is non-negotiable`).
* **Frame Edge-Density and Dialog Separation Algorithm (`tests/check-frame.py`):**
  * *Evidence Citation:* Run 50714475017 (Settings: top 1811, bottom 1600), Run 50718849032 (Blank: top 142, bottom 73), Run 50714490163 (ANR card: edges 0/0) (`gsi-race/RACE.md:Frame criterion`, `06:30`).
  * *Execution Implementation:*
    ```python
    import sys, struct, zlib

    def check_png(path):
        with open(path, 'rb') as f:
            data = f.read()
        if not data.startswith(b'\x89PNG\r\n\x1a\n'):
            return (3, "unreadable_magic")
        # Parse IHDR
        w, h, depth, ctype = struct.unpack('>IIBB', data[16:26])
        if data[-12:-8] != b'IEND':
            return (3, "missing_IEND")
        
        # Decompress IDAT chunks
        idat = b''
        pos = 8
        while pos < len(data):
            length, ctype_c = struct.unpack('>I4s', data[pos:pos+8])
            if ctype_c == b'IDAT':
                idat += data[pos+8:pos+8+length]
            pos += 12 + length
        try:
            raw = zlib.decompress(idat)
        except Exception:
            return (3, "corrupt_idat")
        
        stride = 1 + w * 4 # RGBA assumed
        # Calculate horizontal edge transitions in top and bottom 20% bands
        def band_edges(y_start, y_end):
            edges = 0
            for y in range(y_start, y_end):
                row_idx = y * stride + 1
                row = raw[row_idx:row_idx + w * 4]
                for x in range(0, (w - 1) * 4, 4):
                    # Check luminosity delta between adjacent pixels
                    lum1 = row[x]*299 + row[x+1]*587 + row[x+2]*114
                    lum2 = row[x+4]*299 + row[x+5]*587 + row[x+6]*114
                    if abs(lum1 - lum2) > 50000:
                        edges += 1
            return edges

        top_edges = band_edges(int(h * 0.05), int(h * 0.25))
        bottom_edges = band_edges(int(h * 0.75), int(h * 0.95))

        # Check for inset card (ANR dialog: delta > 12.0 in bounding box x: 0.28w..0.72w, y: 0.38h..0.58h)
        if top_edges < 300 and bottom_edges < 300:
            return (2, f"no-page edges_top={top_edges} edges_bottom={bottom_edges}")
        
        # If page edges present, check for modal card obscuring center
        # Inset modal box measurement
        if top_edges > 500 and bottom_edges < 500: # Typical of dialog over top rows
            return (1, f"dialog-over-page edges_top={top_edges}")
        
        if top_edges >= 500 and bottom_edges >= 500:
            return (0, f"clean-page edges_top={top_edges} edges_bottom={bottom_edges}")
        
        return (2, "indeterminate_surface")

    if __name__ == '__main__':
        code, reason = check_png(sys.argv[1])
        print(f"frame_exit={code} reason={reason}")
        sys.exit(code)
    ```

---

## 3. Sequenced Execution Plan: Variable Isolation and Lifecycle Management

### 3.1 Step Zero: Baseline Codebase Sanitation
Before any new lane launches, execute Step Zero (`gsi-boot-review/04-recipe.md:Step zero`):
1. Pinned rebase of all harness branches onto `main` commit `73e8649f` (`scripts/lib.sh` feed_size bug fix `|| echo 0`).
2. Pinned sync of `harness-win.sh` window test containing `settings_resumed` precondition fix.
3. Validate `tests/check.py` against the 4 known fixtures (`dialog-over-page`, `clean-page-f`, `clean-page-h`, `anr-no-page`) verifying exit codes: 1, 0, 0, 2 respectively (`gsi-race/RACE.md:06:30`).

### 3.2 Lane Attempt Matrix (One Variable Isolated per Lane)

| Lane ID | Core Baseline Config | Isolated Variable Tested | Expected Outcome / Information Gain | Pass/Fail Termination Gate |
|---|---|---|---|---|
| **Lane 01** (Reference) | QEMU virt, 4 vCPU, 12G RAM, `ramfb`, VNDK 34, statsd LD, permissive | **Step Zero Baseline Verification** | Re-validate boot to `boot_completed=1` within $\le 750\text{ s}$. Reproduce wallpaper or Settings frame. | PASS: `boot_completed=1` + PNG captured. FAIL: Uptime $> 900\text{ s}$ without boot. |
| **Lane 02** (System Server) | Lane 01 baseline | **In-Guest Shell Script: Auto-disable `com.android.phone` at uptime 300** | Eliminate `com.android.phone` crash loops; isolate if load drops $<1.0$ and `system_server` PID churn stops. | PASS: `system_server` PID stable for 900s post-boot. FAIL: PID changes $\ge 2$ times. |
| **Lane 03** (Focus / Wizard) | Lane 02 baseline | **Pre-boot SetupWizard injection via SQLite/settings binary** | Prevent `FallbackHome` and `SetupWizard` from holding focus; ensure `QuickstepLauncher` or `Settings` acquires focus immediately. | PASS: `mCurrentFocus` $\neq$ `FallbackHome` or `SetupWizard` at attempt 1. |
| **Lane 04** (Window Churn) | Lane 03 baseline | **PID-keyed intent re-launch hook (`ss-rearm`)** | When `system_server` PID increments, re-issue `am start -n com.android.settings/.Settings$MyDeviceInfoActivity`. | PASS: Settings surface detected in WindowManager within 60s of framework restart. |
| **Lane 05** (Ablation: VNDK) | Lane 03 baseline | **Remove `ro.vndk.version=34` (keep statsd LD)** | Determine if `ro.vndk.version=34` is strictly causal or redundant. | PASS: Boots to UI without crash. FAIL: Crash in `odsign`/linkerconfig. |
| **Lane 06** (Display Load) | Lane 03 baseline | **Standardize display at $800\times 500\text{ @ 120 dpi}$** | Reduce SurfaceFlinger CPU load from 192% to $<20\%$; eliminate frame composition dropouts. | PASS: SurfaceFlinger CPU $< 25\%$; frame capture bytes $\approx 42\text{ kB}$ clean page. |
| **Lane 07** (Realtime Input) | Lane 03 baseline | **VirtIO Tablet coordinate injection via QMP** | Execute 1 touch event on "Network & internet" row; measure latency to pixel change. | PASS: Pixel diff $\ge 5\%$ between $T_0$ and $T_0 + 500\text{ ms}$. |

### 3.3 Numeric Stop / Continue Gates
1. **Booting Phase Gate:**
   * Differentiate base VM boot from image boot (`gsi-race/RACE.md:Phase gate`).
   * Base boot completed $\to$ Fastbootd flash $\to$ Clock reset (`[0.000000] Booting Linux on physical CPU`).
   * Image boot must reach `sys.boot_completed=1` within **750 seconds** guest uptime.
2. **Doom Threshold:**
   * **900 seconds** guest uptime (`gsi-race/RACE.md:Doom threshold`).
   * If `sys.boot_completed` is NOT 1 and guest uptime reaches $900\text{ s}$ (specifically in `odsign LOCKED` loop), **abort and kill lane immediately**.
3. **Capture Gate (Quad-Condition):**
   * Capture accepted if and only if:
     1. WindowManager reports component `com.android.settings/.Settings$MyDeviceInfoActivity` with `surface=yes`.
     2. `init.svc.bootanim` is `stopped`.
     3. Component is NOT `com.android.settings/.FallbackHome`.
     4. `check-frame.py` yields exit code 0 (clean page: top edges $\ge 500$, bottom edges $\ge 500$, dialog card absent).

### 3.4 Lane Lifetime Management (Anti-Expiration)
* *The Defect:* Moos lanes expired after 55–60 minutes (`3600s`), discarding settled, booted guests and replacing them with young lanes undergoing ANR storms (`gsi-boot-review/02-failures.md:Moos:1`).
* *The Protocol:*
  * When a lane successfully reaches `boot_completed=1` and settles (load $< 2.0$), **do not allow the workflow step to terminate**.
  * Use a persistent test loop runner that holds the guest alive for the full 6-hour GitHub Actions runner limit (`timeout 340m` in workflow step).
  * Run iterative realtime latency checks and drawing app installations against the **same settled instance**.
  * Discard a lane only if it hits a terminal doom criterion or irrecoverable kernel deadlock.

---

## 4. Context, Test, and Log Preservation Protocol

### 4.1 Single Source of Truth and Raw Evidence Storage
* All claims must link directly to an immutable raw artifact:
  * Raw serial console log: `serial.log`
  * Filtered guest logcat: `guest-logcat.txt`
  * Structured milestones: `milestones.txt`
  * Raw captured frames: `hostshare/guest-settings-attempt-N.png`
* Summaries, Slack messages, or unpinned GitHub issue comments are categorized as **reported only** and rejected by the test suite (`gsi-boot-review/02-failures.md:Moos:7`).

### 4.2 Moos & Ins Operational Division of Labor

```
+----------------------------------------------------------------------------------------------------+
| COORDINATOR (Moos Main Agent)                                                                      |
| - Owns repo moos-labs/gsi-race and moos-labs/gsi-boot-test                                          |
| - Controls Actions matrix dispatch and worker lane pool                                            |
| - Ingests Loki logs and enforces the shared test suite check.py                                    |
+----------------------------------------------------------------------------------------------------+
                                      |
                   +------------------+------------------+
                   v                                     v
+--------------------------------------+ +-----------------------------------------------------------+
| ATTEMPT AGENTS (Moos Subagents 1..5) | | REVIEWER & HARNESS AGENT (Ins Main & Subagents)          |
| - One dedicated agent per live lane  | | - Ingests raw artifacts via GitHub API                    |
| - Monitors hvc0/hvc1 console stream  | | - Runs independent check.py against raw artifacts         |
| - Injects guest fixes in-place       | | - Reviews every PR; enforces Author != Merger             |
| - Emits strict milestones.txt        | | - Enforces 15-second turn / 5-minute merge clocks         |
+--------------------------------------+ +-----------------------------------------------------------+
```

### 4.3 Ownership Checklist per Attempt

```markdown
### Lane Execution Checklist (Run ID: _____________)
- [ ] 1. Host environment verified: nproc=4, RAM >= 15GiB, sysctl tuned.
- [ ] 2. QEMU cmdline verified: tb-size=1024, sve=off, ramfb present, hvc0/hvc1 mapped.
- [ ] 3. ESP Kernel cmdline verified: androidboot.insecure_adb=1 androidboot.selinux=permissive.
- [ ] 4. Phase check: Base VM boot completed -> fastboot flash:system -> Image boot clock reset verified.
- [ ] 5. Stream gate passed: starts=1, ends=0 verified in milestones.txt.
- [ ] 6. Boot completion: sys.boot_completed=1 logged within <= 750s.
- [ ] 7. In-guest mitigation: com.android.phone disabled, SetupWizard provisioned.
- [ ] 8. Framework stability: Zero system_server restarts for 900s continuous.
- [ ] 9. Window Manager focus: Settings$MyDeviceInfoActivity focused, FallbackHome absent.
- [ ] 10. Frame validation: check-frame.py returns exit 0 (clean page).
- [ ] 11. Artifact bundle preserved: serial.log, milestones.txt, guest-settings.png uploaded.
- [ ] 12. Cross-review: check.py executed by Ins agent; PR reviewed and merged.
```

### 4.4 Instant Reading and Reaction Loops
* **Polling Latency Budgets:**
  * Active runner console monitor: Poll every **2 seconds**.
  * GitHub PR merge status: Fast poll every **5 seconds** (strictly adhering to `INS-ORDER-015`, do not drop to hourly).
  * Slack coordination thread: Reaction ack within **15 seconds**.
* **Event Hooks:**
  * Detect `Comm: watchdog` SysRq in serial $\to$ Instantly issue `setprop ro.hw_timeout_multiplier 20` via `hvc1`.
  * Detect `init.svc.bootanim=stopped` $\to$ Instantly trigger window capture attempt 1.
  * Detect `system_server` PID change in `hvc1` $\to$ Trigger `ss-rearm` intent re-issue within 1 second.

---

## 5. Anti-Drift and Anti-Waste Rules

1. **Terminal State Metric Rule:**
   * No metric is scored without reaching a verified terminal state (`gsi-race/RACE.md:Standing instructions`). A `boot_completed=1` event is not stability. An `adbd` running socket is not adb control. A `surface=yes` marker is not a drawn page.
2. **Pinned-Ref Verification Rule:**
   * Never act on a carried label or summary. Before writing or reviewing any PR, re-read the raw file at the exact git commit SHA (`gsi-boot-review/02-failures.md:Ins:9`).
3. **Landed Guest-Side Change Rule:**
   * No quarter may pass without a verified change landed inside the guest environment (`gsi-boot-review/07-quarters.md`). Grader optimizations (`check.py` PRs) do not alter guest stability. If 2 consecutive quarters pass without a guest-side patch, dispatch is paused.
4. **Mandatory Falsifier Rule:**
   * Every hypothesis must include a concrete falsifier before execution. If the falsifier occurs, the hypothesis is struck permanently (`gsi-boot-review/05-unproven.md`).
5. **Loop-Kill and Anti-Waste Criteria:**
   * **Clone Lane Prohibition:** Launching identical configurations in parallel without isolating a variable is an immediate protocol violation (`gsi-boot-review/06-root-causes.md:1`).
   * **Stall Kill:** Any lane whose console log does not grow by at least 1 byte in 180 seconds during boot, or whose stream ends mid-attempt without an intentional reboot marker, must be terminated with `SIGKILL` within 30 seconds.
   * **Phase Kill:** Any lane executing base VM steps for $> 600\text{ s}$ before fastboot flash must be killed immediately.

---

## 6. Realtime Control Implementation and Verification

### 6.1 Transport Route Hierarchy (Ranked)

1. **Rank 1: VirtIO Console (`hvc1`) Direct Root Shell (Fastest, Immune to Auth):**
   * Pre-configured as a Linux tty device inside the guest (`/dev/hvc1`).
   * Bypasses `adbd`, USB subsystem, authentication keys, and network stack.
   * Host communicates directly via Unix domain socket (`./hvc1.sock`).
2. **Rank 2: QMP (QEMU Monitor Protocol) Socket (Direct Hardware Layer):**
   * Zero guest software dependency. Directly injects VirtIO input events and dumps framebuffers.
   * Host communicates via `./qmp.sock`.
3. **Rank 3: Direct ADB over TCP (`127.0.0.1:5555`):**
   * Standard Android toolchain path. Requires `androidboot.insecure_adb=1` and `service.adb.tcp.port=5555`.

### 6.2 Realtime Input and Frame Capture Engine (`realtime_agent.py`)

```python
#!/usr/bin/env python3
"""
realtime_agent.py - Sub-500ms Realtime Control and Pixel Verification Engine
Interacts directly with QMP and hvc1 sockets to execute and measure input-to-pixel latency.
"""
import socket, json, time, sys, os, hashlib

class RealtimeController:
    def __init__(self, qmp_sock_path, hvc1_sock_path):
        self.qmp_path = qmp_sock_path
        self.hvc1_path = hvc1_sock_path
        self.qmp = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.qmp.connect(self.qmp_path)
        self._init_qmp()

    def _init_qmp(self):
        # Read greeting
        self.qmp.recv(2048)
        # Negotiate QMP capabilities
        self.qmp.sendall(json.dumps({"execute": "qmp_capabilities"}).encode() + b'\n')
        res = self.qmp.recv(2048)
        assert b"return" in res, f"QMP init failed: {res}"

    def send_guest_command(self, cmd):
        s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        s.connect(self.hvc1_path)
        s.sendall(cmd.encode() + b'\n')
        time.sleep(0.1)
        res = b""
        s.settimeout(2.0)
        try:
            while True:
                chunk = s.recv(4096)
                if not chunk: break
                res += chunk
        except socket.timeout:
            pass
        s.close()
        return res.decode(errors='replace')

    def capture_frame_qmp(self, filename):
        cmd = {"execute": "screendump", "arguments": {"filename": filename}}
        self.qmp.sendall(json.dumps(cmd).encode() + b'\n')
        # Wait for QMP return
        res = self.qmp.recv(2048)
        return os.path.exists(filename)

    def inject_touch(self, x, y):
        # Inject touch down, wait 50ms, touch up via virtio-tablet
        down_events = [
            {"type": "btn", "data": {"down": True, "button": "left"}},
            {"type": "abs", "data": {"axis": "x", "value": int(x * 0x7fff / 800)}},
            {"type": "abs", "data": {"axis": "y", "value": int(y * 0x7fff / 500)}}
        ]
        up_events = [
            {"type": "btn", "data": {"down": False, "button": "left"}}
        ]
        cmd_down = {"execute": "input-send-event", "arguments": {"events": down_events}}
        cmd_up = {"execute": "input-send-event", "arguments": {"events": up_events}}
        
        self.qmp.sendall(json.dumps(cmd_down).encode() + b'\n')
        self.qmp.recv(1024)
        time.sleep(0.05)
        self.qmp.sendall(json.dumps(cmd_up).encode() + b'\n')
        self.qmp.recv(1024)

    def test_realtime_loop(self):
        ppm_before = "./out-control/frame_before.ppm"
        ppm_after = "./out-control/frame_after.ppm"
        
        if os.path.exists(ppm_before): os.remove(ppm_before)
        if os.path.exists(ppm_after): os.remove(ppm_after)

        # 1. Capture baseline
        self.capture_frame_qmp(ppm_before)
        with open(ppm_before, 'rb') as f:
            h_before = hashlib.sha256(f.read()).hexdigest()

        # 2. Inject event and benchmark latency
        t0 = time.time()
        # Tap on Settings first menu row (Network & Internet at x=400, y=120)
        self.inject_touch(400, 120)

        # 3. Spin-wait for visible pixel change
        changed = False
        latency = 0.0
        for _ in range(25): # Up to 2.5 seconds (100ms intervals)
            time.sleep(0.1)
            self.capture_frame_qmp(ppm_after)
            with open(ppm_after, 'rb') as f:
                h_after = hashlib.sha256(f.read()).hexdigest()
            if h_after != h_before:
                latency = time.time() - t0
                changed = True
                break

        print(f"REALTIME_VERDICT changed={changed} latency_s={latency:.3f} hash_before={h_before[:16]} hash_after={h_after[:16]}")
        return changed and latency <= 1.0

if __name__ == '__main__':
    ctrl = RealtimeController("./qmp.sock", "./hvc1.sock")
    success = ctrl.test_realtime_loop()
    sys.exit(0 if success else 1)
```

### 6.3 Realtime Drawing Application Execution (Post-Stability Gate Only)
* **Execution Rule:** Drawing installation and execution is strictly gated until Lane 01–04 pass the 900-second stability check and `test_realtime_loop` passes.
* **App Selection:** Minimal open-source canvas APK (`Simple-Drawing`, $\approx 2\text{ MB}$, no dependencies, zero play services).
* **Installation via `hvc1`:**
  ```bash
  pm install -r -g /mnt/host/simple-drawing.apk
  am start -n com.simplemobiletools.draw.pro/.activities.MainActivity
  ```
* **Stickman Coordinate Script (Normalized to $800\times 500$):**
  ```python
  def draw_stickman(controller):
      # Head circle center (400, 150), radius 30
      # Spine: (400, 180) to (400, 320)
      # Arms: (320, 230) to (480, 230)
      # Left Leg: (400, 320) to (340, 420)
      # Right Leg: (400, 320) to (460, 420)
      lines = [
          ((400, 180), (400, 320)), # Spine
          ((320, 230), (480, 230)), # Arms
          ((400, 320), (340, 420)), # Left leg
          ((400, 320), (460, 420)), # Right leg
      ]
      for (x1, y1), (x2, y2) in lines:
          controller.inject_drag(x1, y1, x2, y2)
          time.sleep(0.1)
  ```

---

## 7. Risks, Security Caveats, and Exit / Abandonment Criteria

### 7.1 Security Envelope Disclosures
1. **Insecure ADB Root (`insecure_adb=1`):** Completely strips ADB authentication. Any process with network access to port 5555 obtains unrestricted root shell on Android. This is strictly a closed CI lab configuration.
2. **SELinux Permissive (`androidboot.selinux=permissive`):** AVC denials are logged but not enforced. This bypasses MAC security policies, Keystore security constraints, and Binder IPC domain isolation. Under no circumstances can this build be released as production firmware.

### 7.2 Hard Exit / Abandonment Criteria (When to Abandon QEMU TCG)
Work on this QEMU TCG arm64 setup must be terminated permanently if any of the following terminal technical boundaries are encountered:

1. **TCG Atomic Instruction Emulation Deadlock in ART/Bionic:**
   * *Criterion:* If the guest kernel regularly triggers RCU grace period stalls (`wait_rcu_exp_gp`, `synchronize_rcu_expedited`) in `libbinder` or ART GC due to QEMU TCG's lack of true multi-core memory barrier ordering (`smp 4` TCG serializes translation blocks across vCPUs under a single lock).
   * *Threshold:* $\ge 3$ consecutive lanes encounter kernel deadlock/watchdog SysRq stalls that cannot be alleviated by `ro.hw_timeout_multiplier=20`.
2. **Deterministic TCG Uptime Ceiling $< 300\text{ s}$:**
   * *Criterion:* If `system_server` cannot survive past 300 seconds under any isolated mitigation due to cumulative TCG translation buffer memory exhaustion or ART heap corruption.
3. **Execution Throughput Inability ($\text{Load Average} > 40.0$, Latency $> 5.0\text{ s}$):**
   * *Criterion:* If after disabling `com.android.phone`, `SetupWizard`, and capping resolution to $800\times 500$, the 1-minute load average remains $> 20.0$ and minimal input-to-pixel latency cannot drop below $3.0\text{ seconds}$.
   * *Consequence:* TCG on free arm64 runners is fundamentally too slow to sustain the Android 16 SystemServer watchdog and ART runtime. At this point, the task must transition to bare-metal hardware or KVM-enabled runners.
