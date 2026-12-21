# Confirmed conclusions

Security provenance on every success below: insecure_adb=1 + SELinux permissive; lab recipe, not shippable. (M)(I)

1. Proven (M)(I): the configuration our booting lanes carried — vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` (statsd only) + `ro.vndk.version=34` — is present in public code, `.github/workflows/boot-test.yml` on branch `v53-arm64` of moos-labs/gsi-boot-test.
2. Unproven (I, accepted M): that this configuration is the *cause* via a missing VNDK v36 APEX / linkerconfig crash. Falsifier: one lane setting removed, one restored, same checks.
3. Proven (M): image boots repeatedly to boot_completed (bridge issue #1 LIVE-READY comments, public repo moos-labs/gsi-boot-test). Reported only (M): recent-lane range ~650–765s guest, per-lane values not listed here. 196s boot spread (305.570238 vs 501.549596) is a proven observation (I); its cause is unproven.
4. Witnessed (M), scoped proven only per-comment: commands executed on guest root shell and results returned per LIVE-CMD sequence bridge issue #1, latest comment 7926279442; comment-to-run-id mapping not listed here, so the general claim is witnessed until each cited comment is paired with its run id.
5. Proven (I): display stack renders — wallpaper frame 350725B, sha256 9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771, 1280x800, run 50829786045. Capture works; judgement of the PNG was broken; transport unexercised.
6. Proven (I): framework pid changed three times in uptime 896–1392 (5874→none→8857→none→11929), run 50829786045 artifact. Inference (I): 17 of 18 window-loop attempts aimed at a replaced framework.
7. Proven (M)(I): stability rejected — by conclusion 6, not by probe recollection. Stability definition (I): no framework pid change 15min after boot_completed; Settings focused (not ANR dialog/NotificationShade/FallbackHome) 60 continuous seconds; screencap pixels show Settings surface. Never passed.
8. Unproven (M)(I): realtime screen+control. Criterion: one input event → visible pixel change in next captured frame. 4.4s was poll interval (lower bound), not latency (I).
9. Proven (I): scripts/lib.sh feed defect on harness branches (blob eea2b9e7bec5, line 819, console without `|| echo 0`, set -euo pipefail line 3); fix already on main (blob 73e8649f, feed_size() 813–815, pushed echo 915) — verified from source by both. PR #15 superseded.
10. Proven (I): check.py false-PASS kills executed (boot_completed =1 then =0: old PASS, fixed FAIL; blob 1e29023f 35445B). Suite exit = fails+skips; exit=1 is normal with standing SKIPs.
11. Witnessed (M): Muhammad-chosen ping executed live; guest internet pages loaded. No archived log line published.
12. Proven (M)(I, pixels read by both): PNG run-50562770380-settings-about.png 16641B sha256 727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d shows a single centred gear icon on dark background, no text — filename misleading. Witnessed (M): an About picture with LineageOS version was seen live; this file does not evidence it.
13. Reported only (M): broader LD_LIBRARY_PATH poisons vendor (keymint/vold loops) — no run id/line produced.
14. Unproven (M)(I): Settings page drawn+captured; drawing app; pid-keyed started/service_lost reset; all model hypotheses (see 05-unproven.md).
