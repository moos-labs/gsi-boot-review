# Best-run recipe — proven steps only

Security provenance: insecure_adb=1 + SELinux permissive; lab recipe, not shippable. (M)(I)

Step zero (I): rebase harness branches onto main `scripts/lib.sh` (feed_size) and main `harness-win.sh` window test (`settings_resumed` at line 369), re-run probe unchanged. Cheapest known-good change, already written.

Configuration (proven, run 50829786045 (I) + public workflow (M)): harness head 0259ddea on harness/win-capture-order-probe; image branch v53-arm64; QEMU 4 cores / 8192MB ramfb. Reported only (M): image LineageOS 23.2 GSI v2026.05.24 byte-identical SHA gate untouched; TCG/no-KVM. stage=control, wincap=on; vendor rc statsd-only LD_LIBRARY_PATH + ro.vndk.version=34; setup wizard disabled, provisioned settings; Moos lanes 800x500 density120 vs Ins frame 1280x800 — divergence never isolated (M).

Steps with artifact lines (I):
1. Launch lane with config above.
2. Boot to completion — boot_completed, uptime 714.
3. Boot animation ends — BOOTANIM-SVC state=stopped, uptime 882.
4. Wizard suppressed — wizard_in_disabled_list=1, uptime 890.
5. Window loop capture — 18 attempts, pids 5874/8857/11929.
6. Keep frame — HARNESS-WIN-KEPT attempt=3 bytes=350725 (serial.log:24135).
7. Record window state — HARNESS-WIN-PNG window_state=missing component=none (serial.log:24162).
8. Judge pixels — PASS frame-pixel structural_only=yes, FAIL frame-dialog frame_exit=2.
9. Feed artifact to suite — NOT DONE (I); recipe incomplete without it.

Excluded as unproven: pid-keyed started/service_lost reset; any second config; drawing; realtime; ping/internet as steps; PR #15 as prerequisite (superseded).
