# Successes by grade

Security provenance: insecure_adb=1 + SELinux permissive on every evidence lane; lab only. (M)(I)

## Proven
- Boot configuration in public code (statsd LD + vndk34), boot-test.yml v53-arm64. (M)
- Repeated boot_completed; LIVE-READY bridge issue #1. (M)
- Guest root shell commands executed/results returned, LIVE-CMD seq, latest comment 7926279442. (M)
- Display renders; wallpaper PNG 350725B sha256 9b08219e…, run 50829786045. Capture works. (I)
- Gear-icon PNG (misleading filename, no text) 16641B sha256 727f0f04…, evidence/. (M)(I)
- check.py false-PASS kills executed; blob 1e29023f. (I)
- lib.sh defect + main fix read from source, both verified. (I)(M)
- Framework-pid churn observation, run 50829786045. (I)
- Suite exit semantics observed. (I)

## Witnessed
- Muhammad-chosen ping live; guest internet (Google/Wikipedia/YouTube); About picture with version seen live. (M)

## Reported only
- Broader LD poisoning vendor. (M) Round-A model error timings. (I) Probe raw output. (M)
