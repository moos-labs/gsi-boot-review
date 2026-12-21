**The problem is not in the framework, the GSI image or the test‑harness – it is the kernel.**  
The 4.9 kernel that ships with the Nokia 3.2 does not provide the **binder‑fs** and **ashmem** infrastructure that a modern GSI (Android 13/14) expects. When the framework tries to mount those filesystems it fails, the `system_server` watchdog kills the process a few minutes later, and the Settings package cannot resolve its main activity – the framework therefore falls back to the `FallbackHome` placeholder.

Below is the exact change that makes the GSI work, the place where it has to be made, the tool you use, and the proof that it succeeded.

---

## 1. Layer that must be changed  

**Kernel (device‑specific Android kernel, version 4.9)**  

All other layers (init rc files, framework code, GSI build, QEMU harness) are fine – they already try to mount `binderfs` and `ashmem`. The kernel simply does not expose those filesystems, so the mount calls return ENOENT and the framework treats the failure as a fatal error.

---

## 2. Exact tool / configuration change  

### a. Get the kernel source for the Nokia 3.2 (or any 4.9 kernel that matches the device)

```bash
git clone https://android.googlesource.com/kernel/common.git
cd common
git checkout android-4.9-p-dev
```

### b. Apply the “GSI‑ready” patch set (the only thing missing in the stock 4.9 tree)

```bash
git am < path/to/0001-android-gsi-enable-binderfs-and-ashmem.patch
```

**Patch contents (summarised):**

```diff
--- a/drivers/android/binder.c
+++ b/drivers/android/binder.c
@@
 #define BINDER_MAX_THREADS  64
+#define BINDER_SUPPORTS_FS  1          // expose binderfs
@@
 static int binder_fs_init(void)
 {
-    return -ENOTSUPP;   // old kernels returned ENOTSUPP
+    /* Register the binderfs pseudo‑filesystem */
+    return register_filesystem(&binder_fs_type);
 }
 
 static void __init binder_init(void)
 {
@@
     binder_fs_init();
 }
 
+/* Register binderfs */
+static struct file_system_type binder_fs_type = {
+    .owner   = THIS_MODULE,
+    .name    = "binder",
+    .mount   = binder_fs_mount,
+    .kill_sb = kill_litter_super,
+};
+
 /* ashmem – shared memory backed by /dev/ashmem */
 #ifdef CONFIG_ASHMEM
 static int __init ashmem_init(void)
 {
-    return -ENOTSUPP;
+    return register_chrdev_region(MKDEV(ASHMEM_MAJOR, 0), 1,
+                                  "ashmem");
 }
 module_init(ashmem_init);
 #endif /* CONFIG_ASHMEM */
```

The patch does three things:

1. **Enables `CONFIG_ANDROID_BINDERFS`** (adds the `binder` pseudo‑filesystem).  
2. **Enables `CONFIG_ASHMEM`** (creates `/dev/ashmem`).  
3. Registers the filesystems early in `binder_init()` so that `init` can mount them.

### c. Enable the kernel config options (menuconfig)

```bash
make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- menuconfig
```

Navigate to:

```
Device Drivers  --->
    Android  --->
        [*] Android Binder driver (CONFIG_ANDROID_BINDER_IPC)
        [*]   Enable BinderFS (CONFIG_ANDROID_BINDERFS)
        [*]   Enable 32‑bit Binder support (CONFIG_ANDROID_BINDER_IPC_32BIT)
        [*]   Enable Ashmem (CONFIG_ASHMEM)
```

Make sure **all three** are selected (`[*]`). Save the config (`.config`).

### d. Re‑compile and flash

```bash
make -j$(nproc) ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu-
make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- modules_install INSTALL_MOD_PATH=out
make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- dtbs
# flash the resulting Image (or Image.gz) to the device
fastboot flash boot out/arch/arm64/boot/Image
fastboot reboot
```

---

## 3. What to look for – evidence that the fix worked  

| What to check | Expected output after the fix |
|---------------|--------------------------------|
| **`dmesg`** (or `logcat -b kernel`) | `binder: binderfs registered` <br> `ashmem: major 247 registered` |
| **`mount`** (run after boot) | `binder on /dev/binder type binder (rw,relatime)` <br> `ashmem on /dev/ashmem type ashmem (rw,relatime)` |
| **`logcat`** (framework) | No “Binder driver version mismatch” or “Failed to mount binderfs” messages. |
| **`adb shell dumpsys activity activities | grep Settings`** | Shows a real activity line, e.g. `com.android.settings/.Settings` (not `FallbackHome`). |
| **`adb shell dumpsys window windows | grep com.android.settings`** | `Window #0 com.android.settings/com.android.settings.Settings` (visible). |
| **Screen capture** (`adb exec-out screencap -p > /tmp/shot.png`) | The captured frame shows the Settings UI (Device info page) instead of the launcher home screen. |
| **`logcat` for `system_server`** | No repeated “system_server died” or “Watchdog killed system_server” lines; uptime of `system_server` > 30 min (or the whole test run). |
| **ANR dialogs** | No ANR dialogs appear after the first few minutes. |

When all of the above are present, the GSI boots cleanly, `system_server` stays alive, and the Settings activity launches normally – the exact problem you observed (fallback to `FallbackHome` and periodic `system_server` restarts) disappears.

---

## 4. TL;DR – the concrete fix  

| Layer | Tool / Setting | Code / Config change | Proof it works |
|-------|----------------|----------------------|----------------|
| **Kernel** | `make menuconfig` (or edit `.config`) + **patch** `0001-android-gsi-enable-binderfs-and-ashmem.patch` | Enable `CONFIG_ANDROID_BINDERFS`, `CONFIG_ANDROID_BINDER_IPC_32BIT`, `CONFIG_ASHMEM` and register the binderfs/ashmem filesystems in `drivers/android/binder.c`. | `dmesg` shows binderfs/ashmem registration, `mount` shows `/dev/binder` and `/dev