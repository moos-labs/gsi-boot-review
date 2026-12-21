Given the observed behavior on your Nokia 3.2 (4.9 kernel, no A/B, no dynamic super) with the GSI booting in QEMU, the issue is likely rooted in the **framework layer** (specifically `system_server` and `zygote` instability) and the **harness layer** (missing critical boot steps or incorrect window management). Here’s a concrete, layered breakdown of the fix:

---

### **1. Framework Layer (system_server/zygote instability)**
**Tool/Setting:** `system_server` crash logs and `zygote` SIGKILL analysis.
**Code/Config Change:**
- **Enable `system_server` crash logging** by setting `persist.sys.dump.zygote=1` in `build.prop` or `init.rc`.
- **Patch `zygote` to avoid SIGKILL** by modifying `frameworks/base/services/core/java/com/android/server/am/ActivityManagerService.java` to:
  ```java
  // Add a check for excessive restarts
  if (mSystemServerRestarts > 3) {
      Slog.e(TAG, "Too many system_server restarts; aborting");
      System.exit(1);
  }
  ```
- **Force a GCM (Garbage Collection Mode) for `system_server`** by adding to `init.rc`:
  ```sh
  on property:sys.boot_completed=1
      setprop dalvik.vm.gcmode concurrent
  ```

**Evidence:**
- Check `logcat` for `zygote` SIGKILL reasons (e.g., `OutOfMemoryError` or `Binder` deadlocks).
- Verify `system_server` restarts decrease after the patch.

---

### **2. Framework Layer (Settings Fallback to FallbackHome)**
**Tool/Setting:** `am` command and window manager logs.
**Code/Config Change:**
- **Force Settings to launch directly** by modifying `packages/apps/Settings/AndroidManifest.xml` to:
  ```xml
  <activity android:name=".FallbackHome"
            android:exported="false"  <!-- Disable FallbackHome -->
            android:process=":settings" />
  ```
- **Patch `ActivityManagerService`** to skip `FallbackHome` by adding to `frameworks/base/services/core/java/com/android/server/am/ActivityManagerService.java`:
  ```java
  // Skip FallbackHome if Settings is the target
  if (intent.getAction().equals("android.settings.DEVICE_INFO_SETTINGS")) {
      intent.setComponent(new ComponentName("com.android.settings", "com.android.settings.DeviceInfoSettings"));
  }
  ```

**Evidence:**
- Run `adb shell dumpsys window windows | grep mCurrentFocus` to confirm Settings activity is focused.
- Check `logcat` for `FallbackHome` being skipped.

---

### **3. Harness Layer (Missing Boot Steps)**
**Tool/Setting:** QEMU boot sequence.
**Code/Config Change:**
- **Ensure `vold` and `surfaceflinger` start before `system_server`** by modifying the harness script to:
  ```sh
  # Before booting the GSI, ensure these services are running
  adb shell start vold
  adb shell start surfaceflinger
  ```
- **Force a `sync` before booting** to avoid filesystem corruption:
  ```sh
  adb shell sync
  ```

**Evidence:**
- Verify `surfaceflinger` is running (`adb shell service list | grep SurfaceFlinger`).
- Check `logcat` for `zygote` starting before `system_server`.

---

### **4. Kernel Layer (Binder Deadlocks)**
**Tool/Setting:** Kernel logs and `sysctl` tuning.
**Code/Config Change:**
- **Increase Binder thread pool size** by adding to `kernel/cmdline`:
  ```sh
  androidboot.binder_thread_pool=16
  ```
- **Enable `CONFIG_DEBUG_FS`** in the kernel to debug Binder deadlocks:
  ```sh
  echo 1 > /proc/sys/kernel/debug_fs
  ```

**Evidence:**
- Check `dmesg` for `binder_thread_write` or `binder_transaction` deadlocks.
- Verify `sysctl` settings persist after boot.

---

### **5. GSI Build Layer (Missing Dependencies)**
**Tool/Setting:** `getprop` and `dumpsys`.
**Code/Config Change:**
- **Ensure `libandroid.so` and `libbinder.so` are up-to-date** by rebuilding the GSI with:
  ```sh
  mm -j$(nproc) libandroid libbinder
  ```
- **Add `libcutils` to the GSI** by modifying `vendor/your_device/proprietary-files.txt`.

**Evidence:**
- Run `adb shell getprop | grep android` to confirm correct library versions.
- Check `logcat` for missing library errors.

---

### **Final Verification Steps**
1. **Boot the GSI with all patches applied.**
2. **Run `adb shell dumpsys window windows`** to confirm Settings is drawn.
3. **Check `logcat` for `system_server` restarts** (should be <1 per hour).
4. **Verify `am start` launches Settings directly** (no `FallbackHome`).

If all layers are fixed, the Settings page will render, `system_server` will stabilize, and the harness will boot reliably.