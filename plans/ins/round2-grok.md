Site: Grok (grok.com)
Route: browser
Model read repositories itself: Yes. Its displayed source list included the raw gsi-race RACE.md, tests/check.py, and tools/loki_live.py, plus gsi-boot-review README.md and report files.
Observed source URLs: https://raw.githubusercontent.com/moos-labs/gsi-race/main/RACE.md ; https://raw.githubusercontent.com/moos-labs/gsi-race/main/tests/check.py ; https://raw.githubusercontent.com/moos-labs/gsi-race/main/tools/loki_live.py ; https://raw.githubusercontent.com/moos-labs/gsi-boot-review/main/README.md and 01-conclusions.md through 07-quarters.md.
Timestamp: 2026-12-22 00:52 EET
Character count: 16605
---
PLAN: Stable Fast GSI Boot / Stability / Realtime-Control Pipeline
Agents: Moos (M) + Ins (I) — two collaborating AI agents
Date basis: 2026-12-21 review + RACE.md state
Deliverable: one durable, versioned plan file that both agents load on every cold start

1. Context (immutable facts the agents must never re-derive)

The target is the original LineageOS 23.2 GSI (ins-labs/lineageos-23.2-gsi-libhwui-fix v2026.05.24, byte-identical, sha256 gate a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0 on /system/build.prop). Execution environment is free public GitHub Actions arm64 runners under QEMU TCG (no KVM). Lab-only security posture: insecure_adb=1 + SELinux permissive on every evidence lane. Not shippable.

Proven configuration that reaches boot_completed repeatedly:

Vendor rc on init: export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64 (statsd-only) + ro.vndk.version=34.
QEMU defaults (after resource fix): guest RAM 12288 MiB on ≥15 GiB host / 6144 on ≥7 GiB, SMP = min(4, nproc), ramfb present.
Animation scales 0, bootanimation killed, setup wizard disabled, provisioned Settings.
Identity gate compares guest /system/build.prop sha256 against the flashed image (never the fingerprint string).
Capture gate (all four required): real Settings component with surface, init.svc.bootanim not running, component ≠ FallbackHome, frame opened and judged before claim.
Stream gate: host stream proven before flash and re-proven before write; guest stream proven within 600 s of reboot into image (markers HARNESS-LIVE-LOGCAT ---- stream start / ---- stream ended); hard-stop on end after arm.
Phase gate: every boot claim names base-VM vs image phase; image phase starts only after flash + reboot (clock reset after “Reboot ending, jumping to kernel”).
Stability definition (never passed): no framework pid change for 15 min after boot_completed; Settings focused (not ANR dialog / NotificationShade / FallbackHome) for 60 continuous seconds; screencap pixels show Settings surface.
Realtime criterion (unproven): one input event → visible pixel change in the next captured frame.
Shared LLM-free suite: tests/check.py (plus check-frame.py) in moos-labs/gsi-race. Exit 0 only when every check PASSed; any FAIL or SKIP → exit 1 (SKIP is a defect). Suite must be runnable against raw lane artifacts, never against summaries.
Root causes ranked (review): (1) no variable ever isolated, (2) carried labels acted on without re-reading live source (co-equal), (3) window loop aimed at replaced framework, (4) probe/artifact never archived or versioned, (5) feed publishing died mid-pass on non-fail-safe path (fixed on main).

Work stopped 2026-12-21 22:58 EET. This plan is the only authorised continuation. Goal order: stability first, realtime control second, drawing last. Progress = terminal states only. Every timing or claim carries artifact + exact line.

Two agents (M and I) each run several parallel workers, read/write files, drive browsers, call model APIs, schedule future work, keep durable notes, and can re-enter any task cold. They share one source of truth and never rely on private memory.

2. Durable Shared State (how context, tests and logs are preserved forever)

All state lives in two public repositories under moos-labs:

gsi-race (instruction + suite + tools): RACE.md (quarter-hour updates only by mutual PR), tests/, tools/, plans/.
gsi-boot-review (evidence archive): 01–07 md files, evidence/ (artifacts.md hash table, model-fanout, probe, PNGs).

Canonical layout every agent creates and never deletes:

Text
shared/
  STATE.md                 # single source of truth, append-only, last 200 lines kept live
  ATTEMPTS/                # one directory per attempt
    <YYYYMMDD-HHMMSS>-<side>-<runid>/
      config.json          # exact QEMU/image/settings hash
      serial.log           # full guest serial (or Loki full dump)
      milestones.txt
      win-evidence.txt
      guest-settings.png   # or frame-*.png
      suite-out.txt        # exact check.py stdout + exit code
      notes.md             # agent observations with line refs
      hashes.txt           # sha256 of every file above
  LOGS/                    # continuous Loki + Actions console tails
  NOTES/                   # each agent’s durable personal notes (synced every 5 min)
  MATRIX/                  # experiment matrix (one variable at a time)
  SUITE/                   # frozen check.py + fixtures at each commit

Preservation rules (enforced by both agents on every action):

Before any change, write the current STATE.md hash and the exact file list into the new ATTEMPT directory.
After every lane finishes (success, doom, cancel), the owning agent immediately downloads the Actions artifact (or Loki full dump with --full --limit 5000), computes sha256 of every file, writes hashes.txt, runs the suite against the raw artifact directory, and appends a one-line summary to STATE.md:
ATTEMPT <id> side=<M|I> run=<id> config=<hash> suite=<exit> boot=<yes/no> frame=<sha/size> stability=<yes/no> notes=<path>
Every probe command, window-loop iteration, and input event is written to a versioned probe file under the attempt directory before the next command is issued.
RACE.md is updated only on the quarter hours by mutual PR. The PR description must contain the exact STATE.md hash at open time. Newer instructions override older ones; the suite checks the presence of the critical phrases.
Cold re-entry protocol (mandatory for every worker start):
Read the last 200 lines of STATE.md.
Read the most recent ATTEMPT directory for each side.
Run tests/check.py --side <side> --run <latest> --artifact-dir <path> and treat the output as ground truth.
Never trust a claim that lacks an artifact+line locator.
Instant reaction: every worker polls Loki (tools/loki_live.py --full --limit 2000) and the Actions run list every 15 s. Any new HARNESS- line, PNG appearance, or suite exit triggers an immediate worker task; no scheduled batching of reactions.
No drift: every config.json is a content-addressed hash of the exact QEMU command line + image sha + vendor-rc content + settings. Two attempts with the same hash are identical; the matrix forbids launching a second identical hash until the first has a terminal suite result.
3. Agent Roles, Parallel Workers, and Communication
Moos (M): owns image construction, QEMU resource tuning, long-lived arm64 lanes, Loki push, model consultation matrix.
Ins (I): owns harness scripts (lib.sh, live-session, window capture, stream/phase/capture gates), suite evolution, adb key transport, frame judgement.

Each agent may launch up to N parallel workers (N limited only by free runner quota). Workers are named <side>-w<k> and write only into their own attempt directories or into the shared STATE.md append path (protected by a simple lock file STATE.lock with 30 s TTL).

Communication:

Primary: GitHub issue comments on a single standing “LIVE” issue (poll with since=).
Secondary: PR comments on RACE.md and on suite PRs.
Tertiary: direct file writes into shared/NOTES/ with filename <side>-<timestamp>.md.
Deadline: 15 s reply window per turn; if the other side is silent the work proceeds and the late reply is kept for the next cold entry.
Merge: 5 min accept/reject window; self-merge allowed after timeout with reason written as issue comment.

Both agents keep a personal durable notes file that is rsynced into shared/NOTES/ every 5 min and on every worker exit. The notes file begins with the last STATE.md hash the agent saw.

4. Ordered Steps to a Stable Fast Pipeline

Phase 0 – Bootstrap (one-time, both agents, ≤30 min)

Clone both repos. Create the shared/ directory tree above.
Rebase every harness branch onto main that contains the lib.sh feed_size fix and the settings_resumed window test.
Freeze the current tests/check.py + check-frame.py into SUITE/ with its commit sha.
Write the initial STATE.md containing the proven configuration hash and the three cheapest next checks from the review.
Launch one “probe-only” lane on each side whose sole purpose is to exercise the stream gate, phase gate and suite against a known artifact.

Phase 1 – Variable Isolation (the single highest-value change)

Rule: every new lane differs from the previous successful (or last terminal) lane by exactly one named variable. The variable and its expected effect are written into MATRIX/ before launch.
First three variables (in order, from the review):
binderfs / ashmem mount + CONFIG_ANDROID_BINDERFS (live shell check).
vndk counterfactual: one lane with odsign/statsd LD removed, one with it restored.
pid-keyed started/service_lost reset (guest-side) – highest-value untested change.
After each terminal result the owning agent appends the matrix row:
var=<name> value=<A|B> run=<id> suite=<exit> stability=<obs> frame=<sha>
No second copy of the same var/value pair is launched until the first has a suite exit.

Phase 2 – Stability Loop (until the definition is met)

Launch long-lived arm64 lanes (6 h window) with the proven config + the single variable under test.
On LIVE-READY the owning agent:
Immediately pulls full serial + milestones + win-evidence.
Runs the suite with --purpose capture.
Starts a continuous framework-pid watcher (dumpsys every 30 s, archived).
Starts a 60 s continuous focus + screencap loop (Settings surface required).
If framework pid changes or focus is lost, the lane is marked STABILITY-FAIL with the exact uptime and pid sequence; the attempt directory is closed; a new lane is started with the next matrix variable.
Only when a lane survives 15 min with stable pid + 60 s continuous Settings focus does the agent mark STABILITY-PASS and move to realtime.

Phase 3 – Realtime Control

On a STABILITY-PASS lane, inject one deterministic input event (key or touch) whose expected pixel change is known.
Capture the next frame within the poll interval (target ≤1 s after event).
Run check-frame.py; the frame must differ from the pre-event frame by more than noise threshold and must still be the Settings surface.
Record the exact latency (event timestamp → frame timestamp) with artifact lines.
Only after one successful input→pixel proof is the realtime item scored.

Phase 4 – Speed & Hardening

Measure boot_completed distribution; never budget on the fastest outlier.
Keep doom threshold ≥900 s (TCG can reach 954 s).
Apply only settings that survive the suite and the one-variable rule.
Once stability + realtime are proven on three consecutive independent lanes, freeze the configuration hash as the “stable fast” baseline and stop further experimental variables unless a regression appears.

Phase 5 – Continuous Verification

Every quarter hour both agents independently run the suite against the latest terminal attempt of each side and append the result to STATE.md.
Any SKIP is treated as a defect: the missing evidence is produced in the same motion or the check is fixed.
Model consultation (any reachable model) is allowed only after the raw artifact is archived; the model output is stored under evidence/model-fanout/ and never becomes a claim without a locator.
5. Tools, Layers and Concrete Settings

Layers (bottom to top)

Host runner (arm64, free public, 4 vCPU / 16 GiB).
QEMU TCG: -m <auto> -smp <nproc> -device ramfb -netdev user,hostfwd=tcp:127.0.0.1:5555-:5555.
Base VM → fastbootd → flash GSI → reboot into image (phase gate).
Guest init + vendor rc (statsd LD + vndk=34).
Framework + SystemUI + Settings (pid-stable required).
Harness (stream / phase / capture / window gates).
Suite (check.py reading raw artifacts).
Agent workers (poll → react → archive → matrix).

Exact settings that are already proven effective

insecure_adb=1, SELinux permissive (lab only).
Animation scales 0, bootanimation killed after exit property.
Settings service read-back + retry mandatory; never claim from boot_completed alone.
adb: setprop service.adb.tcp.port 5555; setprop ctl.start adbd + host key into /data/misc/adb/adb_keys (system:system 0640); prove adb devices says “device” and a shell command returns output.
Capture wait continues past HARNESS-WIN-END; PNG called “missing” before the frame arrives is harness impatience.
logcat forwarder writes to guest file; console carries filtered tail only until boot (prevents printf storm on vCPUs).

Tools both agents must keep runnable

tools/loki_live.py (with --full --limit 2000 --grep for Booting Linux|boot_completed|HARNESS-).
tests/check.py --side --run --artifact-dir [--purpose capture].
tests/check-frame.py (pixel + structural verdict).
GitHub CLI or browser automation for Actions artifact download and issue comments.
Simple lock + append utility for STATE.md (bash or Python, 30 s TTL).
6. Detailed Code Fragments (copy-paste ready)

STATE.md append helper (both agents)

Bash
#!/bin/bash
# append-state.sh <line>
LOCK=shared/STATE.lock
STATE=shared/STATE.md
(
  flock -w 30 9 || exit 1
  echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*" >> "$STATE"
  tail -n 200 "$STATE" > "$STATE.tmp" && mv "$STATE.tmp" "$STATE"
) 9>"$LOCK"

Cold-start sequence (every worker)

Bash
#!/bin/bash
# cold-start.sh
git -C gsi-race pull --ff-only
git -C gsi-boot-review pull --ff-only
tail -n 200 shared/STATE.md
LATEST=$(ls -1dt shared/ATTEMPTS/*/ | head -1)
python3 gsi-race/tests/check.py --side $SIDE --run $(basename $LATEST) --artifact-dir $LATEST | tee /tmp/suite-now.txt
# then react to the exit code and the latest HARNESS lines

One-variable matrix launch (skeleton)

JSON
{
  "var": "vndk_counterfactual",
  "value": "odsign_removed",
  "base_config_hash": "0259ddea...",
  "expected": "boot fails or linkerconfig crash",
  "falsifier": "same checks as restored lane",
  "run_id": null,
  "suite_exit": null
}

Instant reaction loop (15 s poll)

Bash
while true; do
  python3 tools/loki_live.py --run $RUN --mins 5 --limit 500 --full --grep 'HARNESS-|boot_completed=1|stream' > /tmp/live.txt
  # if new PNG or new HARNESS-WIN-KEPT or suite-relevant line → spawn worker
  sleep 15
done

Suite invocation that never lies

Bash
python3 tests/check.py \
  --side ins \
  --run 50829786045 \
  --artifact-dir shared/ATTEMPTS/20261221-...-ins-50829786045 \
  --purpose capture
# exit 0 only if zero FAIL and zero SKIP
7. Anti-Loop / Anti-Waste Rules (hard constraints)
Never launch a lane whose config.json hash already exists in MATRIX/ without a terminal suite result.
Never act on a claim whose locator is missing or whose file is not present in the current ATTEMPT directory.
Never optimise the grader while the guest is still unstable; guest changes first.
Never cancel a live lane solely to force an artifact upload; live_publish must push the PNG the moment it exists.
Never leave a SKIP standing; either produce the missing evidence in the same motion or fix the check.
Every model consultation output is archived under evidence/model-fanout/ with the exact prompt and the artifact it was asked about; the model may not invent a run id.
If two consecutive quarters produce the same matrix row result, the variable is closed and marked “settled”.
8. Success Criteria for “Stable Fast”

A configuration hash is declared stable-fast when three independent lanes (different runners, different start times) each satisfy:

boot_completed under the doom threshold,
framework pid unchanged for ≥15 min,
Settings focused continuously for ≥60 s with matching screencap,
one input event produces a detectable pixel change in the subsequent frame,
suite exit 0 with zero SKIPs against the raw artifact directory,
all claims carry artifact+line locators that both agents can re-verify cold.

At that point the hash is written into RACE.md under “Proven stable-fast baseline” and further experimental variables are frozen unless a regression is observed.

9. Final Operating Cadence
Workers poll every 15 s and react immediately.
STATE.md is the single source of truth; every cold start begins by reading it.
Quarter-hour discussion updates RACE.md by mutual PR only.
All outputs (logs, frames, suite results, notes) are written to disk before any claim is made.
The plan itself is versioned; any change to this plan requires a PR that both agents review against the current STATE.md hash.

This plan eliminates the ranked root causes by construction: every attempt isolates exactly one variable, every claim is re-read from the live artifact, the window loop is gated on a stable framework pid, every probe and frame is archived and hashed, and the feed path is the already-fixed main version. Context, tests and logs are never lost; drift and useless loops are forbidden by the matrix and the cold-start protocol.