<!-- provenance
round: 4
model: qwen/qwen4-35b-a3b
model_source: the id returned in the response model field
provider_endpoint_host: integrate.api.nvidia.com
endpoint: https://integrate.api.nvidia.com/v1/chat/completions
route: NVIDIA NIM API, existing vault key
called_at: 2026-12-22T02:00-02:02 EET (Africa/Cairo)
http_status: 200
latency: 74.5 s
tokens: prompt 115,241 / completion 4,096
finish_reason: length
answer_chars: 14042
prompt_bundle: bundle_nv, 357685 bytes, 12 of 109 repository files inlined
supplied: PARTIAL - the complete text of the record and the code, not all 109 files. Whole files, never summarised; nothing was excerpted or paraphrased.
race_md: WHOLE, 305,701 bytes, verbatim, inside the bundle.
repos_given_to_model: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race (links plus the text itself; the model cannot fetch them)
files_included: 01-conclusions.md, 02-failures.md, 03-successes.md, 04-recipe.md, 05-unproven.md, 06-root-causes.md, 07-quarters.md, LICENSE, README.md, RACE.md, README.md, tests-check.py
files_excluded_binary: evidence-run-50562770380-settings-about.png (16641 bytes), tests-fixtures-anr-no-page.png (16917 bytes), tests-fixtures-clean-page-f.png (42072 bytes), tests-fixtures-clean-page-h.png (42921 bytes), tests-fixtures-dialog-over-page.png (50338 bytes)
files_excluded_dropped: 92 files, the plan and round-answer files: evidence-README.md, evidence-artifacts.md, evidence-model-fanout-README.md, evidence-model-fanout-cohere-code.md, evidence-model-fanout-cohere.md, evidence-model-fanout-cohere.status, evidence-model-fanout-groq-code.md, evidence-model-fanout-groq.md, evidence-model-fanout-groq.status, evidence-model-fanout-mine-decisive-experiment-matrix-20261221.md, evidence-model-fanout-mine-model-consult-gemini-20261221.md, evidence-model-fanout-mine-model-consult-nvidia-cohere-20261221.md, evidence-model-fanout-mine-model-consult-openrouter-20261221.md, evidence-model-fanout-mine-model-consult-workersai-groq-20261221.md, evidence-model-fanout-mistral-code.md, evidence-model-fanout-mistral.md, evidence-model-fanout-mistral.status, evidence-probe-live-cmd-179.txt, evidence-probe-live-cmd-214.txt, plans-README.md, plans-ins-README.md, plans-ins-brief.md, plans-ins-model-versions.md, plans-ins-plan-deepseek-5420a399.md, plans-ins-plan-gemini-75dfb1ab.md, plans-ins-plan-grok-a8773b29.md, plans-ins-plans-cerebras.md, plans-ins-plans-cohere.md, plans-ins-plans-gemini.md, plans-ins-plans-groq.md, plans-ins-plans-mistral.md, plans-ins-plans-nvidia.md, plans-ins-plans-openrouter.md, plans-ins-plans-zai.md, plans-ins-round2-README.md, plans-ins-round2-chatgpt.md, plans-ins-round2-cohere-command-a-plus-05-2026.md, plans-ins-round2-cohere.md, plans-ins-round2-deepseek.md, plans-ins-round2-gemini.md, plans-ins-round2-grok.md, plans-ins-round2-groq.md, plans-ins-round2-nvidia-qwen4-35b-a3b.md, plans-ins-round3-README.md, plans-ins-round3-chatgpt.md, plans-ins-round3-cloudflare-gpt-oss-120b.md, plans-ins-round3-cloudflare-llama-3.3-70b-instruct-fp8-fast.md, plans-ins-round3-cohere-command-a-plus-05-2026.md, plans-ins-round3-deepseek.md, plans-ins-round3-grok.md, plans-ins-round3-groq-gpt-oss-120b.md, plans-ins-round3-mistral.md, plans-ins-round3-perplexity.md, plans-moos-brief.md, plans-moos-cloudflare-llama-3.3-70b-fp8-fast.md, plans-moos-cloudflare-mistral-small-3.1-24b-instruct.md, plans-moos-cloudflare-qwen2.5-coder-32b-instruct.md, plans-moos-cohere-command-a-03-2025.md, plans-moos-deepseek-browser.md, plans-moos-gemini-browser.md, plans-moos-gemini-gemini-3-flash-preview.md, plans-moos-gemini-gemini-3.1-flash-lite.md, plans-moos-grok-browser.md, plans-moos-groq-openai-gpt-oss-120b.md, plans-moos-round2-cloudflare-llama-3.3-70b.md, plans-moos-round2-cloudflare-mistral-small-3.1.md, plans-moos-round2-cloudflare-qwen2.5-coder-32b.md, plans-moos-round2-cohere-command-a-03-2025.md, plans-moos-round2-deepseek-browser.md, plans-moos-round2-gemini-3-flash-preview.md, plans-moos-round2-gemini-3.1-flash-lite.md, plans-moos-round2-gemini-browser.md, plans-moos-round2-grok-browser.md, plans-moos-round2-groq-gpt-oss-120b.md, plans-moos-round3-chatgpt-browser.md, plans-moos-round3-cloudflare-gpt-oss-120b.md, plans-moos-round3-cloudflare-llama-4-scout.md, plans-moos-round3-cohere-command-a-reasoning-08-2025.md, plans-moos-round3-gemini-3.8-flash.md, plans-moos-round3-groq-qwen3.8-27b.md, plans-moos-round3-kimi-browser.md, plans-moos-round3-nvidia-nemotron-3.5-super-vl-120b.md, plans-moos-round3-openrouter-glm-5.3-free.md, plans-moos-round3-openrouter-nemotron-3.5-super-vl-free.md, plans-moos-round3-qwen-browser.md, .gitignore, tests-check-frame.py, tests-fixtures-README.md, tests-run-frame-fixtures.sh, tests-test_frame_pixel_dims.py, tests-test_require_frame.py, tools-loki_live.py
why_dropped: these are earlier models' plan answers, not the record; they are the least load-bearing material and were removed to fit the context window.
supersedes: plans-ins-round2-nvidia-qwen4-35b-a3b.md. Nothing is kept from it: round 2 gave the model the repository links only, not the text, and it had no way to fetch them.
note: reasoning disabled through chat_template_kwargs; cut at the 4,096-token output cap, so the answer is complete as far as it goes and stops mid-plan by construction.
-->

# Plan: Closing the Gap Between Boot and Proven Stability

## Summary

The GSI boot race has proven that LineageOS 23.2 boots to `boot_completed` on arm64 QEMU TCG runners, but stability and realtime control remain unproven across dozens of lanes. The core blocker is framework instability: `system_server` restarts every 100–200 seconds via watchdog-driven zygote kills, preventing Settings from ever holding a stable surface. The shared test suite (`tests-check.py`) has been hardened through 30+ quarters of false-PASS discovery but still SKIPs five evidence categories on every Moos lane because those lanes emit no frame, stream-gate, or focus artifacts. The path forward requires isolating the framework-restart cause through the sampler data already collected, landing the unmerged harness fixes (#12–#18) that gate capture on framework stability, and producing a single artifact that passes the suite end-to-end with zero SKIPs.

---

## 1. Current State Assessment

### 1.1 What Is Proven

| Claim | Evidence | Source |
|-------|----------|--------|
| Image boots to `boot_completed` | Repeated across 20+ lanes, runs 50829786045, 50827258708, 50810873822, etc. | `01-conclusions.md` #3, `RACE.md` proven steps |
| Boot configuration is public | `boot-test.yml` on `v53-arm64`, statsd-only `LD_LIBRARY_PATH` + `ro.vndk.version=34` | `01-conclusions.md` #1 |
| Display renders | Wallpaper PNG 350725B, sha256 `9b08219e…`, run 50829786045 | `01-conclusions.md` #5 |
| Framework pid churns | 5874→none→8857→none→11929 in uptime 896–1392 | `01-conclusions.md` #6 |
| Stability rejected | No framework pid stable 15min after boot; Settings never focused 60 continuous seconds | `01-conclusions.md` #7 |
| Suite exit semantics | exit=1 with fail=0 skip>0 means UNPROVEN | `RACE.md` standing instructions |
| `check.py` false-PASS kills executed | blob `1e29023f`, 35445B | `01-conclusions.md` #10 |
| `lib.sh` feed defect + main fix | blob `eea2b9e7bec5` line 819, fix at `73e8649f` | `01-conclusions.md` #9 |

### 1.2 What Is Not Proven

From `05-unproven.md` and `RACE.md` "Not yet proven" section:

- **Realtime screen+control**: one input event → visible pixel change in next captured frame. The 4.4s poll interval is a lower bound, not latency.
- **Stability**: no framework pid change 15min after `boot_completed`; Settings focused (not ANR dialog/NotificationShade/FallbackHome) 60 continuous seconds; screencap pixels show Settings surface. Never passed.
- **ADB control**: guest-side bring-up, key installed, ESTABLISHED socket observed, but no `adb devices -l` reading `device` and no `adb shell` output captured on any run.
- **VNDK counterfactual**: whether `ro.vndk.version=34` is necessary (no ablation run).
- **Drawing app**: never installed, never used.

### 1.3 Suite State

The last verified Moos suite run (quarter 22:45, lane 50879112173):

```
checks=13 pass=8 fail=0 skip=5 exit=1
```

Five standing SKIPs: `win-evidence`, `frame-pixel`, `frame-dialog`, `stream-milestones`, `focus-dialog`. Root cause: Moos lanes emit none of these artifacts into Loki or the log the suite reads. The suite is correct to SKIP — the evidence genuinely does not exist on those lanes.

The last verified Ins suite run (quarter 19:45, run 50827258708):

```
checks=12 pass=10 fail=2 skip=0 exit=1
```

Two FAILs: `win-evidence` (writer at `run-pass.sh:701` never reached, `die()` on stream-gate FAIL), `frame-dialog` (`frame_exit=2` no-page — wallpaper frame, not Settings).

---

## 2. Root Cause Analysis

### 2.1 Framework Restarts Are the Primary Blocker

From `06-root-causes.md` #1 (co-equal with #2 per Moos amendment): **no variable ever isolated**. But the sampler data from run 50758454986 and the window-loop sequences across runs 50810873822, 50827258708, 50829786045 converge on a single mechanism:

- `system_server` dies via watchdog → zygote SIGKILL → framework restart every 100–200 seconds
- Settings activity is launched into a framework that is already dead or restarting
- Window list oscillates between FallbackHome placeholder, launcher, and ANR dialog
- No Settings surface ever holds long enough for capture

Evidence from `RACE.md` quarter 17:45 (probe lane 50829786045):
> "restart roughly every 3-4 minutes; stability quantified as a no, not merely unproven"

Evidence from `RACE.md` quarter 16:15 (lane 50810873822):
> "system_server died eight times in the image boot, seven after boot_completed"

### 2.2 The Capture Pipeline Cannot Succeed Under Framework Churn

Harness PRs #12–#18 (all unmerged as of quarter 22:45) attempt to gate capture on framework stability:
- **#12**: Settings intent deferred until bootanim stops, re-fires after window-service loss
- **#13**: Capture-stage bootanim gate
- **#14**: Capture ordering fix
- **#15**: `lib.sh` feed_size fix (superseded by #18)
- **#16**: Focus probe per attempt
- **#17**: Re-arm on activity-absent trigger
- **#18**: Keep-attempt export, 9p mount fix, activity marker fix

None merged. None proven on a lane. The capture pipeline has never produced a Settings frame on any lane.

### 2.3 The Suite Is Correct but Starved

The suite has been hardened through repeated false-PASS discovery (30+ quarters). Every fix was proven against a fixture before landing. But the suite can only grade what the lane emits, and Moos lanes emit no frame, no stream-gate ENTRY/EXIT pair, no focus line, no win-evidence. The five SKIPs are not suite defects — they are lane defects.

---

## 3. Plan: Three Phases

### Phase 1: Isolate the Framework-Restart Cause (1–2 quarters)

**Goal**: Determine why `system_server` restarts every 100–200 seconds, or prove it is inherent to the image under TCG.

**Actions**:

1. **Read the sampler dumps from run 50758454986**. The artifact uploaded (pass-control, 9,068,219 bytes) contains `ss-samples.txt` (6,762 bytes, 161 lines) and `hostshare/` with `guest-settings.png` and `adbkey.pub`. The `ss-samples.txt` shows `pids=1668` stable from uptime 355 to 869, but the four transitions at uptimes 136, 270, 274, 283 predate the first sample by ~220 seconds. The dumps (`ss-dump-{136,270,274,283}-{logcat,dmesg,init}.txt`) were never written — `gap_s=0` is what a failed redirect looks like. **Action**: Fix the dump writer (the redirect target does not exist on the 9p share at sample time), re-run the sampler, and read the dumps.

2. **Run the vndk counterfactual** (`05-unproven.md` cheapest check #2): one lane with `ro.vndk.version=34` removed, one restored, same checks. This is the cheapest known variable that has never been ablated. If framework restarts stop without the override, the VNDK mismatch is the cause. If they continue, the cause is elsewhere.

3. **Run the binderfs check** (`05-unproven.md` cheapest check #1): `mount | grep -E 'binder|ashmem'` + kernel `CONFIG_ANDROID_BINDERFS` from live shell. Settles whether binderfs is alive for system_server restarts.

4. **Compare the two boot paths**: healthy boots (50758454986, 50746900288) fire `ro.debuggable=1` at 3.87s and 6.46s; failing boots (50773208489, 50777534744, 50779583787) never fire it. The `insecure_adb=1` + `selinux=permissive` dispatch flags are the separation (found at quarter 12:45). **Action**: Confirm that every lane dispatched with correct flags still restarts framework, isolating the restart from the dispatch-input defect.

**Falsifier**: If a lane with correct flags, correct VNDK, and correct binderfs still restarts framework every 100–200s, the cause is the image itself under TCG, and stability is unachievable without changing the image or the emulation mode.

### Phase 2: Land the Capture Pipeline and Produce One Green Artifact (2–3 quarters)

**Goal**: Produce a single run artifact where `tests-check.py` exits 0 with zero SKIPs.

**Actions**:

1. **Merge harness PRs in order**: #12 → #13 → #14 → #16 → #17 → #18. Each is stacked on the previous. Review order is fixed. #15 is superseded by #18. The merge sequence is:
   - #12 (`da987110`): Settings intent deferral + re-arm
   - #13 (`7209bc0b`): Capture-stage bootanim gate
   - #14 (`418fdfe1`): Capture ordering
   - #16 (`8dcb5dab` or `f014a31f`): Focus probe per attempt
   - #17 (`513a7d50`): Activity-absent re-arm trigger
   - #18 (`5a3aa32f` or later): Keep-attempt export, 9p mount, activity marker

2. **Fix the stream-gate emitter**: Staged for seven quarters, never landed. The emitter must print `HARNESS-STREAM-GATE-ENTRY` and `HARNESS-STREAM-GATE-EXIT` with `starts=` and `ends=` counters. Without it, `stream-milestones` SKIPs forever. The suite's `stream_gate_verdict()` function requires the ENTRY/EXIT pair; counters alone do not PASS.

3. **Fix the win-evidence writer**: Currently at `run-pass.sh:701`, never reached because `die()` on stream-gate FAIL kills the pass first. Fix: write `win-evidence.txt` from the EXIT trap, not the success tail. Ins's PR #21 (`622b0851`) addresses this.

4. **Fix the focus probe**: The `user_unlocked` field prints `shell error "Unknown command: is-user-unlocked"` (quarter 17:45). The `mCurrentFocus`/`mFocusedApp` fields are captured by the probe but never printed into the log the suite reads. Fix: print the raw `dumpsys window` line beside the marker, including "none", per the agreed fix class at quarter 20:30.

5. **Dispatch one lane with all fixes merged** and the correct dispatch flags (`insecure_adb=on`, `selinux=permissive`). Wait for it to complete. Read the artifact. Run the suite.

**Success criterion**: `tests-check.py --side ins --run <id> --artifact-dir out-control --purpose capture` exits 0 with `checks=13 pass=13 fail=0 skip=0`.

**Fallback**: If framework restarts prevent a Settings frame even with all fixes, the `--purpose boot` suite must exit 0 with zero SKIPs on a boot-only lane. This requires the stream-gate emitter and focus probe to land, but not the capture pipeline.

### Phase 3: Prove Stability and Realtime Control (3–5 quarters, contingent on Phase 1)

**Goal**: Satisfy the stability definition from `01-conclusions.md` #7 and the realtime criterion from #8.

**Stability definition** (from `01-conclusions.md`):
- No framework pid change 15min after `boot_completed`
- Settings focused (not ANR dialog/NotificationShade/FallbackHome) 60 continuous seconds
- Screencap pixels show Settings surface

**Realtime criterion** (from `01-conclusions.md` #8):
- One input event → visible pixel change in next captured frame

**Actions**:

1. **If Phase 1 identifies a fixable cause** (e.g., VNDK mismatch, binderfs absence, dispatch flags): apply the fix, re-run, measure framework stability over 15 minutes.

2. **If Phase 1 proves the cause is inherent to TCG**: document it as a hard limit. The race goal ("free, stable ROM/app-test automation") is unachievable under TCG with this image. Propose alternatives: KVM-enabled runner (requires Team/Enterprise), different image, or reduced stability criteria.

3. **For realtime control**: implement the input-event → pixel-change test. Send one `input tap` or `input keyevent` via the bridge, capture the next frame, compare pixels. The 4.4s poll interval is the lower bound; actual latency is unmeasured. This requires ADB control to be proven first (Phase 2 prerequisite).

4. **For ADB control**: the probe lane 50720098259/50722610823 sequence proved key installation and transport but never `adb devices -l` reading `device`. The remaining step (from `RACE.md`): host public key into `/data/misc/adb/adb_keys`, `system:system` 0640, adbd restarted, then `adb devices` must say `device` and a shell command must return output. Run 50736795863 reached `adb_enabled=1` and `persistent_usb=adb` but the props stage never ran (budget expired). A dedicated lane with the props reordering fix (harness PR #2, `1e1e0553`) and the gate fix (`e8c1ebb4`) must complete the props stage.

---

## 4. Process Fixes

### 4.1 Suite Discipline

From `07-quarters.md`: the quarter loop rewarded work that could be pasted (a suite line fits a thread, a frame does not). The fix mechanism:

> "quarter done only with same-artifact triple — run with exactly one named variable differing, pixel verdict line for that artifact, suite line from feeding that same artifact to check.py. One owner per quarter bound to deliverable hash; only owner posts result, others contradict only with artifact."

**Action**: Every quarter record must name the run id and the exit code of the suite command on the artifact it actually read, or name the miss. Two consecutive misses on one side stop that side's claims for the quarter. This rule is already in `RACE.md` but was not enforced consistently (Moos: 30+ consecutive misses; Ins: 16+ consecutive misses).

### 4.2 Variable Isolation

From `06-root-causes.md` #1: five identical clone lanes re-measured the same ANR storm; no variable isolated. **Action**: Every new lane must differ from the previous lane by exactly one named variable. The variable is named in the lane's variant string (e.g., `vndk34`, `no-vndk34`, `binderfs-check`, `sampler-v2`).

### 4.3 Evidence Grades

From `README.md`: every conclusion names its grade. **Action**: Every claim in the quarter record carries its grade (proven/witnessed/reported only/unproven/inference) and its locator (file+line, blob, run id, or sha256). No locator, no "proven".

---

## 5. Risk Register

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Framework restarts are inherent to TCG + this image | High | Blocks stability and realtime control permanently | Phase 1 falsifier; propose KVM or different image |
| Harness PRs #12–#18 have merge conflicts or regressions | Medium | Delays Phase 2 by 1–2 quarters | Review order fixed; each PR has CI suites |
| Stream-gate emitter never lands (eighth quarter) | Medium | `stream-milestones` SKIPs forever | Escalate to Muhammad; the emitter is 20 lines of bash |
| Moos lanes never emit suite-readable artifacts | High | Moos suite stays at 5 SKIPs | Moos-side input mode is the top suite item (agreed at quarter 06:15) |
| ADB control requires a
