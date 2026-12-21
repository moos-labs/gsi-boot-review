Model/site: Grok (grok.com)
Route: browser
Captured UTC: 2026-12-21T22:22:54Z
Character count: 16593

# GSI BOOT STABILITY ENGINEERING PLAN
## LineageOS 23.2 / Android 16 arm64 GSI — Stable Fast Boot under QEMU TCG (GitHub Actions arm64) and Physical Device Path (Nokia 3.2 class)
### Version 1.0 — 2026-12-21
### Joint Agent Execution Contract (Moos + Ins lineage)

---

## 0. CONTEXT (IMMUTABLE SOURCE OF TRUTH)

### 0.1 Historical Record
Public repository `moos-labs/gsi-boot-review` (commit state as of 2026-12-21) documents a multi-day, multi-agent failure to achieve stable boot + post-boot control of the LineageOS 23.2 GSI (Android 16, arm64) under QEMU TCG on GitHub Actions arm64 runners. Key facts extracted from REVIEW-equivalent files (01–07 + evidence/):

- Boot to `sys.boot_completed=1` is achievable and repeatable (proven, LIVE-READY bridge, image branch `v53-arm64`).
- Configuration that reaches boot_completed: vendor rc export of `LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64` (statsd only) + `ro.vndk.version=34`, `insecure_adb=1`, SELinux permissive, setup wizard disabled, QEMU 4 cores / 8192 MiB / ramfb.
- Stability definition never met: framework PID must remain constant for ≥15 min after boot_completed; Settings must be focused (not ANR/NotificationShade/FallbackHome) for ≥60 continuous seconds; screencap must show Settings surface pixels.
- Observed failures: framework PID churn (5874 → none → 8857 → none → 11929 within uptime 896–1392 s on run 50829786045); window-loop probes targeting replaced frameworks; ANR storms on identical lanes; feed_size defect in `scripts/lib.sh` (fixed on main, still present on some harness branches); check.py false-PASS paths; probe output never versioned/archived; suite run against summaries rather than raw guest artifacts.
- Root causes ranked: (1) no variable isolation (identical lanes), (2) acting on carried labels without re-reading live source, (3) probes aimed at replaced framework, (4) missing raw artifact archival, (5) non-fail-safe feed paths.
- Best-run recipe (proven steps only) exists in 04-recipe.md; excludes all unproven hypotheses (pid-keyed reset, broader LD_LIBRARY_PATH, realtime input→pixel, binderfs, etc.).
- Security provenance of every success: lab-only (insecure_adb + permissive SELinux). Not shippable.
- Work stopped 2026-12-21 22:58 EET. This plan is the sole authorised continuation.

Nokia 3.2 physical path is secondary: same GSI image family, same Treble requirements, same vendor/HAL surface. QEMU TCG is the primary deterministic laboratory; physical device is the final acceptance gate.

### 0.2 Goal
Produce a stable, fast GSI boot configuration and harness that:
1. Reaches `boot_completed` in ≤180 s wall time (target <120 s) under the documented QEMU config.
2. Holds framework PID constant ≥15 min.
3. Keeps Settings (or equivalent control surface) focused ≥60 s continuous.
4. Accepts one input event and produces a visible pixel change in the next captured frame (realtime proof).
5. Archives every raw artifact, probe, log, and decision with content-addressed hashes so any agent can re-enter cold and continue without drift, loops, or lost context.
6. Runs under two collaborating AI agents, each able to spawn parallel workers, with durable notes and immediate reaction to all available outputs.

### 0.3 Non-Goals
- Production SELinux-enforcing / locked-boot configuration (lab first).
- New GSI image builds (use existing LineageOS 23.2 / equivalent Treble GSI).
- Unrelated device ports.

---

## 1. AGENT INSTRUCTIONS (BINDING CONTRACT)

### 1.1 Roles
- **Agent-A (Moos lineage)**: Owns lane orchestration, QEMU launch matrix, serial/log capture, variable isolation experiments, physical-device bridge.
- **Agent-B (Ins lineage)**: Owns probe design, pixel/frame judgement, stability criteria enforcement, check.py / suite evolution, artifact hashing and archival.
- Both agents share a single durable workspace and may spawn up to N parallel workers (N limited by runner quota; default 4 concurrent lanes).

### 1.2 Hard Rules (no exceptions)
1. **Never act on a carried label.** Before any decision that references a prior claim, re-read the live source at a pinned SHA or run-id. Record the read locator.
2. **One variable per lane.** Every experiment changes exactly one knob from the proven baseline. Identical lanes are forbidden after the first measurement.
3. **Raw artifacts only.** Suite and judgements consume only content-addressed blobs (sha256). Summaries are derived, never primary.
4. **Immediate reaction.** Any worker that finishes writes its full output (stdout, stderr, serial.log, frames, dumpsys, hashes) to the shared durable store within 5 s. Both agents poll the store continuously; new artifacts trigger immediate evaluation, not batch windows.
5. **No silent loops.** A sequence that repeats a failed configuration without an explicit “why this is different” note is aborted after two iterations.
6. **Cold re-entry.** Any agent (or new worker) must be able to resume from the durable store alone: state.json + artifact index + decision log are sufficient.
7. **Evidence grades enforced.** Every conclusion carries proven / witnessed / reported-only / unproven / inference + locator. Unproven items require an explicit falsifier before execution.

### 1.3 Durable Store Layout (immutable contract)

workspace/
state.json # single source of current status (see schema)
decisions/ # append-only decision log (ISO timestamp + agent + rationale + refs)
artifacts/
index.json # sha256 → {path, run_id, lane, type, size, created}
by-run/<run_id>/ # serial.log, logcat, dumpsys-, frames/.png, probes/*.txt
by-sha// # content-addressed copies
baselines/
proven-config.json # frozen best-known working config
recipe.md # living copy of 04-recipe.md + deltas
experiments/
<exp_id>/ # one-variable change description + expected + falsifier
notes/
agent-a.md # Moos durable notes (append)
agent-b.md # Ins durable notes (append)
matrix/
variable-isolation.md # living table of every knob tested

Text

state.json schema (strict):
```json
{
  "schema_version": 1,
  "last_updated": "ISO-8601",
  "current_phase": "baseline|isolation|stability|realtime|physical",
  "proven_baseline": { "config_hash": "...", "run_ids": [], "boot_time_s": null },
  "active_lanes": [],
  "pending_artifacts": [],
  "stability_status": "unknown|failed|passed",
  "realtime_status": "unknown|failed|passed",
  "next_actions": [],
  "aborts": []
}
1.4 Context Preservation Protocol
On every worker start: load state.json + last 50 decisions + artifact index. Never reload full history.
On every significant observation: append to decisions/ with full locator (run_id, sha256, file:line).
Artifact ingestion is atomic: write to temp → compute sha256 → move to by-sha/ and by-run/ → update index.json → notify both agents via shared queue file.
Agents re-enter cold by reading only state.json + index.json + the decision log tail. No chat history required.
2. ORDERED STEPS (STRICT SEQUENCING)
Phase 0 — Workspace Bootstrap (both agents, sequential, ≤10 min)
Clone / pull moos-labs/gsi-boot-review and the harness repo (moos-labs/gsi-boot-test or successor) at pinned SHAs recorded in state.json.
Create the durable store layout above.
Import every existing evidence artifact from gsi-boot-review/evidence/ into artifacts/by-sha/ and update index.json. Record original run_ids.
Freeze the proven baseline from 04-recipe.md into baselines/proven-config.json.
Write initial state.json (phase=baseline, stability=unknown).
Both agents append “bootstrap complete” notes with the SHAs they read.
Phase 1 — Baseline Re-confirmation (Agent-A primary, Agent-B secondary)

Goal: reproduce the best-run recipe under the current main harness and prove boot_completed + frame capture still work.

Agent-A launches exactly one lane with the frozen proven-config.json.
Capture full serial.log, logcat, boot timing, framework PID timeline, one wallpaper frame, one Settings attempt.
Agent-B immediately ingests the artifacts, computes hashes, runs the current check.py / suite against the raw blobs, and updates state.json.
If boot_completed fails or frame is missing → abort and open decision log with the exact diff from the historical proven run.
Record boot wall time. Target ≤180 s.
Phase 2 — Variable Isolation Matrix (parallel workers, one variable each)

Goal: identify the minimal set of knobs that keep framework PID stable.

Agent-A generates the matrix from 05-unproven.md + new hypotheses; each row is one change from baseline + falsifier.
Launch up to 4 concurrent lanes (or runner limit). Each lane is a distinct experiment ID.
Mandatory first three cheapest checks (from review):
a. binderfs / ashmem mount + kernel CONFIG presence.
b. vndk.version counterfactual (34 vs absent / 36).
c. pid-keyed started/service_lost reset (guest-side).
On lane completion: Agent-B judges stability criteria within 30 s of artifact arrival. Update matrix/variable-isolation.md and state.json.
Any lane that improves PID stability becomes the new candidate baseline; freeze it only after a second independent confirmation lane.
Phase 3 — Stability Lock (serial confirmation)
Take the best candidate from Phase 2.
Run three sequential long-duration lanes (≥20 min uptime).
Success criteria (all must pass):
framework PID constant after boot_completed + 60 s.
Settings focused ≥60 continuous seconds (dumpsys window + pixel surface).
No ANR dialog, no FallbackHome, no NotificationShade takeover.
On success: update proven_baseline, mark stability_status=passed, advance phase.
Phase 4 — Realtime Control Proof
Inject one synthetic input event (key or touch via adb or QEMU monitor).
Capture the next frame within ≤1 s.
Pixel-diff the frame against the pre-event frame. Any non-zero delta in the expected region = pass.
Record latency. Fail if poll interval >1 s or no pixel change.
On pass: realtime_status=passed.
Phase 5 — Fast Path Optimisation
Profile boot timeline (init, zygote, system_server, bootanim, package manager, surfaceflinger).
Apply only changes that have already survived isolation (no new variables).
Target: boot_completed ≤120 s, total time-to-stable-Settings ≤180 s.
Re-run full stability + realtime suite after every optimisation batch.
Phase 6 — Physical Device Gate (Nokia 3.2 class)
Flash the identical GSI image + the proven vendor rc / property set.
Repeat Phases 1–4 on device (adb + serial if available).
Accept only if the same stability and realtime criteria pass.
Document any device-specific deltas as new experiments (back to Phase 2).
Phase 7 — Final Packaging
Produce a single reproducible recipe.md + config JSON + harness patch set.
Content-address every deliverable.
Archive the entire workspace as a single signed tarball with index.
Both agents sign the final state.json.
3. TOOLS
Tool	Owner	Purpose
GitHub Actions arm64 runners + QEMU TCG	Agent-A	Lane execution
adb / QEMU monitor	both	Guest control, input injection
serial.log + logcat capture	Agent-A	Primary evidence
screencap + pixel-diff	Agent-B	Frame judgement
check.py / harness suite	Agent-B	Automated criteria
sha256sum + content-addressed store	both	Artifact integrity
jq / yq	both	state.json & index manipulation
parallel workers (agent-spawned)	both	Concurrent lanes
Durable note files	both	Cold re-entry
Browser / GitHub API	both	Run inspection, PR status
Model APIs (optional)	both	Hypothesis generation only; never primary evidence

All tools must be invoked with explicit version pins recorded in decisions/.

4. LAYERS
Hardware / Emulation Layer — QEMU TCG (4c/8G/ramfb) or physical Nokia 3.2 (Treble, unlocked or lab-unlocked).
Bootloader / AVB Layer — Lab: disabled verification or Google GSI keys. Physical: device-specific unlock state.
Kernel / Binder Layer — Android binderfs, ashmem, VNDK surface.
Vendor / HAL Layer — Minimal vendor image + the proven statsd-only LD_LIBRARY_PATH + ro.vndk.version.
System Image Layer — LineageOS 23.2 GSI (or byte-identical successor).
Framework Layer — system_server / zygote stability, window manager, surfaceflinger.
Harness Layer — scripts/lib.sh, harness-win.sh, check.py, LIVE-READY / LIVE-CMD bridge.
Agent Orchestration Layer — durable store, state.json, parallel workers, decision log.
Evidence Layer — content-addressed artifacts, grades, falsifiers.

Changes are permitted only at one layer per experiment.

5. SETTINGS (PROVEN BASELINE — FREEZE UNTIL ISOLATED)
YAML
# baselines/proven-config.json (excerpt)
image: lineage-23.2-gsi-arm64 (v53-arm64 branch, SHA locked)
qemu:
  cores: 4
  memory_mb: 8192
  display: ramfb
  accel: tcg
  extra: []          # no KVM
properties:
  ro.vndk.version: "34"
  insecure_adb: "1"
  # SELinux: permissive (lab only)
vendor_rc:
  - export LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64
setup_wizard: disabled
provisioned: true
wincap: on
stage: control
density: 120          # or 160; divergence never isolated — treat as variable
resolution: 1280x800  # or 800x500; isolate later

Any deviation is an experiment with its own ID and falsifier.

6. DETAILED CODE / AUTOMATION SNIPPETS
6.1 Artifact Ingestion (Agent-B, run on every lane finish)
Bash
#!/usr/bin/env bash
set -euo pipefail
RUN_ID="$1"
SRC_DIR="$2"
STORE="workspace/artifacts"

mkdir -p "$STORE/by-run/$RUN_ID" "$STORE/by-sha"
for f in "$SRC_DIR"/*; do
  [ -f "$f" ] || continue
  sha=$(sha256sum "$f" | cut -d' ' -f1)
  cp -a "$f" "$STORE/by-run/$RUN_ID/$(basename "$f")"
  ln -sf "../../by-run/$RUN_ID/$(basename "$f")" "$STORE/by-sha/$sha"
  jq --arg sha "$sha" --arg path "by-run/$RUN_ID/$(basename "$f")" \
     --arg run "$RUN_ID" --arg type "$(file -b --mime-type "$f")" \
     --arg size "$(stat -c%s "$f")" \
     '. + [{sha256:$sha, path:$path, run_id:$run, type:$type, size:($size|tonumber), created:(now|todate)}]' \
     "$STORE/index.json" > /tmp/idx && mv /tmp/idx "$STORE/index.json"
done
# notify
echo "$RUN_ID" >> workspace/pending_artifacts
6.2 Stability Probe (guest-side, versioned)
Bash
#!/system/bin/sh
# probe-stability.sh — must be content-addressed and versioned in harness
UPTIME=$(cat /proc/uptime | cut -d. -f1)
PID=$(pidof system_server || echo none)
FOCUSED=$(dumpsys window 2>/dev/null | grep -E 'mCurrentFocus|mFocusedApp' | head -3)
echo "UPTIME=$UPTIME"
echo "FRAMEWORK_PID=$PID"
echo "FOCUSED:"
echo "$FOCUSED"
# caller captures output and hashes it
6.3 One-Variable Lane Launcher (Agent-A)
Bash
#!/usr/bin/env bash
set -euo pipefail
EXP_ID="$1"
BASE="baselines/proven-config.json"
DELTA="experiments/$EXP_ID/delta.json"   # single key change
OUT="artifacts/by-run/$EXP_ID"
mkdir -p "$OUT"
# merge base + delta → temporary config
jq -s '.[0] * .[1]' "$BASE" "$DELTA" > /tmp/config-$EXP_ID.json
# launch QEMU / workflow with the merged config, capture everything to $OUT
# on exit: call artifact ingestion
6.4 Immediate Reaction Loop (both agents)
Bash
# poll loop (run as background worker)
while true; do
  if [ -s workspace/pending_artifacts ]; then
    RUN=$(head -1 workspace/pending_artifacts)
    # process, judge, update state.json, append decision
    # remove from pending only after state is consistent
    sed -i '1d' workspace/pending_artifacts
  fi
  sleep 2
done
6.5 Decision Log Append
Bash
append_decision() {
  local agent="$1" rationale="$2" refs="$3"
  printf '%s\t%s\t%s\t%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$agent" "$rationale" "$refs" \
    >> workspace/decisions/log.tsv
}
7. SUCCESS CRITERIA (FINAL GATE)

A configuration is declared stable and fast only when all of the following are proven with locators:

boot_completed wall time ≤120 s (target) / ≤180 s (hard).
Framework PID constant from T+60 s after boot_completed for ≥15 min.
Settings (or designated control surface) focused continuously ≥60 s; pixel surface matches.
One injected input → non-zero pixel delta in next frame ≤1 s later.
All artifacts content-addressed; state.json and decision log allow cold re-entry by a third agent.
Recipe is reproducible from the frozen baseline + the ordered list of surviving deltas.
Both agents have signed the final state.json.

Until then, the plan continues. No declaration of victory without the locators.

8. ABORT CONDITIONS
Two consecutive lanes with identical configuration that fail the same way → force variable change or matrix redesign.
Any agent acts on a claim without a live pinned read → decision is invalidated and must be re-executed.
Artifact store inconsistency (missing sha, broken link) → halt all lanes until repaired.
Runner quota exhaustion → queue, do not drop context.

END OF PLAN
This document is the single source of execution authority. All subsequent work must reference it by section and update the durable store accordingly.