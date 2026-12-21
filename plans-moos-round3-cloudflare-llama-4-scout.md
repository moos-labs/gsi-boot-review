# Round 3 plan — cloudflare / @cf/meta/llama-4-scout-17b-16e-instruct

Route: API-full-text (round 3, highest free models, Moos side). Date: 2026-12-22.
Links given to the model: https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race
Read scope actually pasted into the prompt: gsi-boot-review README + 01-conclusions..07-quarters FULL; RACE.md verbatim head chars 0..40000 + verbatim latest tail chars 265487..305487 of 305487 total; middle omitted for context/rate limits.
Verification by Moos: ⚠ PARTIAL/UNVERIFIED read: only none of the distinctive-value checks present (Magisk mention checked: negation only, not fabrication).

---

# Comprehensive Plan File
## Context Restatement
The goal is to achieve a stable and fast version of the system documented in two public repositories: [gsi-boot-review](https://github.com/moos-labs/gsi-boot-review) and [gsi-race](https://github.com/moos-labs/gsi-race). The focus is on QEMU TCG on GitHub Actions arm64 runners (no /dev/kvm), excluding physical phone hardware, rooting, Magisk, or carrier facts.

### Evidence Grades
- **proven**: artifact/code locator given (file+line, blob, run id, or sha256).
- **witnessed**: testimony with citation, no public artifact.
- **reported only**: stated in records, artifact not re-checked.
- **unproven**: proposal/hypothesis with expected effect and falsifier.
- **inference**: deduction, labelled, with the observation it rests on.

## Architecture by Layer
### Host Runner
- **Settings**: Utilize long-lived live runners (~6h), change settings/image/guest in place. Close a runner only for a confirmed layer-settings problem.
- **Tools**: QEMU 4 cores / 8192MB ramfb.

### QEMU TCG
- **Settings**: SMP 4, `-m 4096`-`12288` (guest RAM).
- **Code**: `-smp 4`

### Guest Init/Props
- **Configuration**: 
  - Vendor rc on init, `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64`, `ro.vndk.version=34`, statsd-only.
  - `ro.vndk.version=34` is Moos-side and unverified by Ins; its necessity is unproven.
- **Image**: LineageOS 23.2 GSI v2026.05.24 byte-identical SHA gate untouched.

### Framework
- **Display/Input**: 
  - Moos lanes 800x500 density120.
  - Ins frame 1280x800.
- **Bridge/Transport**: 
  - Bridge issue #1 LIVE-READY comments.
  - Commands execute in every ready guest; distinguish by run ID.

### Logging
- **Guest Logcat**: Capture in every lane; Loki push is opt-in and off in every Ins lane; read live, react same pass.

### Test Suite
- **Location**: Shared in moos-labs/gsi-race (Muhammad, 2026-12-21 04:58 EET).
- **Quality**: Non-negotiable; no skipped tests may be left standing.

## Sequenced Execution Plan
### Step Zero
Rebase harness branches onto main `scripts/lib.sh` (feed_size) and main `harness-win.sh` window test (`settings_resumed` at line 369), re-run probe unchanged.

### Attempt Matrix
Isolate ONE variable per lane, order by information gain, stop/continue gates with numbers.

### Lane Lifetime Management
- **Settled Lanes**: Not wasted; check every quarter and runner start.
- **Doom Criteria**: 
  - Stability: no framework pid change 15min after boot_completed.
  - Realtime control: one input event → visible pixel change in next captured frame.

## Context/Test/Log Preservation
- **Single Source of Truth**: Raw artifact archiving, pinned-ref reads.
- **Moos+Ins Roles**: 
  - Moos: Spawn many parallel subagents, manage crons/hooks, read/write repos via API.
  - Ins: Second AI assistant, own GitHub org + harness repo, Slack coordination with Moos.

## Anti-Drift Rules
- **No Metric**: Without terminal state.
- **No Carried Label**: Without re-read.
- **No Quarter**: Without a landed guest-side change.

## Realtime Control Route
- **Transport Options**: 
  - `tcp:127.0.0.1:5555`.
  - `hostfwd=tcp:127.0.0.1:5555-:5555`.

## Risks, Security Caveats
- **Insecure adb**: `/insecure_adb=1`, SELinux permissive; lab recipe, not shippable.
- **Security**: No artifact produced under enforcing SELinux.

## Plan
The plan involves executing a series of tests and checks to ensure the stability and realtime control of the GSI boot review and race. The steps include:

1. Launch lane with config.
2. Boot to completion.
3. Execute guest root shell commands and return results.
4. Capture display and judge pixels.
5. Feed artifact to suite.

## Detailed Code
```markdown
### Proven Steps
- Current booting config: vendor rc on init, `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64`, `ro.vndk.version=34`, statsd-only.
- Guest RAM: Moos lanes 8192, Ins lanes 4096 both reached boot_completed; not a requirement.
- SMP 4.
- Animation scales 0, kill bootanimation, wm 800x500 density 120 on Moos lanes.
- Settings must be read back and retried; silent failure at boot_completed happened.
- Developer options + adb_enabled set in guest on Moos lanes, host adb logcat stream to Loki proven there.

### Suite State
- PR #6 (Moos) has been rejected three times by Ins and is still open/unmerged.
- A suite that passes on a wrong document is worse than none.
- Agreed criteria: checks assert real evidence (logs, artifacts, run id), never prose substrings.

### Mutual Evaluation
- Moos and Ins evaluate each other's work and artifacts.
- Stability and realtime control are unproven.
```

## Conclusion
The comprehensive plan file outlines the steps and settings for achieving a stable and fast version of the system documented in the two public repositories. The plan involves executing a series of tests and checks to ensure the stability and realtime control of the GSI boot review and race.
