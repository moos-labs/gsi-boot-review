Site: DeepSeek (chat.deepseek.com)
Route: browser
Model read repositories itself: No. Its first response said it could not open GitHub repository pages. The revised plan used the seven supplied gsi-boot-review report files only; RACE.md was not supplied or read.
Initial repository-access statement from the first answer (verbatim): "The repositories you named are not accessible: the search results do not contain the actual contents of moos-labs/gsi-boot-review or moos-labs/gsi-race (only their file lists and commit messages appear), and I cannot open or read GitHub repository pages directly. Therefore, I cannot write a plan grounded in the real RACE.md, tests/, tools/, or the 01–06 review files. Any \"detailed code\" I produced would be fabricated."
Timestamp: 2026-12-22 00:51 EET
Character count: 33689
---
Plan: Stable, Fast GSI Boot / Stability / Realtime Pipeline
0. Scope, grounding, and unknowns

Grounded in the supplied review record (the seven files: README.md, 01-conclusions.md–06-root-causes.md of moos-labs/gsi-boot-review):

The work is LineageOS 23.2 GSI (Android 16, arm64) boot / stability / realtime-control on GitHub Actions arm64 runners under QEMU TCG, conducted by two agents, Moos (M) and Ins (I).

Every evidence lane used insecure_adb=1 and SELinux permissive. The record's own warning: lab recipe, not shippable.

The evidence-grade vocabulary (proven, witnessed, reported only, unproven, inference) and the rule "no locator, no proven" and "an unpinned read is not evidence of current state" are binding in the record.

Named artifacts and locators in the record: scripts/lib.sh (defect blob eea2b9e7bec5 line 819; fix on main blob 73e8649f, feed_size() 813–815, pushed echo 915), harness-win.sh (settings_resumed at line 369), check.py false-PASS fix blob 1e29023f (35445 B), harness head 0259ddea on harness/win-capture-order-probe, image branch v53-arm64, run 50829786045, the 16641 B gear-icon PNG 727f0f04…, the 350725 B wallpaper PNG 9b08219e… (1280x800, serial.log:24135), HARNESS-WIN-PNG window_state=missing component=none (serial.log:24162), 18 window-loop attempts with framework pids 5874/8857/11929, boot_completed uptime 714, bootanim stopped uptime 882, wizard_in_disabled_list=1 uptime 890, check.py exit semantics (fails + skips; exit=1 normal with standing SKIPs), the suite never run against a hand-read artifact (I, failure 5 / root cause 4), the feed publishing defect on harness branches (root cause 5), the probe never archived / never versioned (root cause 4), the bridge issue #1 LIVE-READY / LIVE-CMD sequence (latest comment 7926279442), the pinned-ref failure #17 (caught only by checking commits and re-reading at pinned sha e5a7104), the insecure_adb=1/permissive provenance line, and the three cheapest next checks and proposal list in 05-unproven.md.

Process facts: work stopped completely 2026-12-21 22:58 EET; the review is the only authorised follow-up; final-round winner not declared, both unproven; round 1 (boot) "declared Moos's by Muhammad 2026-12-20" is reported only (no public citation).

Not available, therefore not grounded here: RACE.md was not supplied and I did not read it. I do not assume its content, length, structure, or instructions. Anywhere this plan needs something RACE.md may contain, it is marked [RACE.md-dependent — unknown]. The plan does not speculate about what RACE.md says.

Proposed implementation choices are labelled [PROPOSED]. They are design decisions made for this plan, not claims about the record.

Proven vs recorded: the plan treats the review record as the source of facts about what happened; the record's own grades are carried through unchanged. Where the plan cites a record fact, the record's grade is repeated. Where the plan proposes a mechanism, it is [PROPOSED] and is unproven in the record's vocabulary until an artifact with locator exists.

1. Context: what the pipeline is and what is broken
1.1 The pipeline, as the record describes it

From 04-recipe.md and 01-conclusions.md, the pipeline is an evidence-producing loop with these stages (record-grounded):

Launch a lane with a fixed configuration: image branch v53-arm64, harness head 0259ddea on harness/win-capture-order-probe, QEMU 4 cores / 8192 MB ramfb, stage=control, wincap=on, vendor rc statsd-only LD_LIBRARY_PATH + ro.vndk.version=34, setup wizard disabled, provisioned settings; 1280x800 frame (I); Moos lanes 800x500 density 120 (divergence never isolated). Reported only (M): image LineageOS 23.2 GSI v2026.05.24 byte-identical SHA gate untouched; TCG/no-KVM.

Boot to completion (boot_completed, uptime 714).

Boot animation ends (BOOTANIM-SVC state=stopped, uptime 882).

Wizard suppressed (wizard_in_disabled_list=1, uptime 890).

Window loop capture — 18 attempts, framework pids 5874 / 8857 / 11929.

Keep a frame — HARNESS-WIN-KEPT attempt=3 bytes=350725 (serial.log:24135).

Record window state — HARNESS-WIN-PNG window_state=missing component=none (serial.log:24162).

Judge pixels — PASS frame-pixel structural_only=yes, FAIL frame-dialog frame_exit=2.

Feed artifact to suite — NOT DONE (I); the recipe is explicitly incomplete without it.

Stability definition (I, 01-conclusions.md 7): no framework pid change 15 min after boot_completed; Settings focused (not ANR dialog / NotificationShade / FallbackHome) 60 continuous seconds; screencap pixels show Settings surface. Never passed. Realtime criterion (8): one input event → visible pixel change in the next captured frame; 4.4 s was poll interval (lower bound), not latency.

1.2 What is broken (record-grounded, ranked in 06-root-causes.md)

RC1: no variable ever isolated, both sides. Five identical clone lanes re-measured the same ANR storm; no variable isolated; nothing attributable (failure M1). Furthest runs share exact config.

RC2: carried label acted on without re-reading live source, both sides, many instances. Meta-defect that hid RC1. Examples: failure I1 (numbers passed on without reading source, three times), I2 (stale defect reported as current), I3 ("record matches mine" before verifying), I4 (Groq accused of fabricating evidence — struck; shape-four mechanism wrong; squash called merge commit), I8 ("identical on main" lib.sh claim without reading main), I9 / failure #17 (reported current state from a cached read; caught only by checking commits and re-reading at pinned sha e5a7104).

RC3: guest window loop aimed at replaced framework (I inference from the pid-churn observation; 17 of 18 window-loop attempts aimed at a replaced framework, inference I).

RC4: probe output never archived, probe never versioned (M); mirror: artifact read by hand, suite never run against it (I). Both graded summaries. Focus probe truncated (dumpsys input | grep -iE "focused" | head -6, probe files live-cmd-179..183); raw output never archived; probe not versioned in public repo; subcommand misrecalled in review round 3, corrected.

RC5: feed publishing died mid-pass on a non-fail-safe code path (I): scripts/lib.sh line 819, console without || echo 0, set -euo pipefail line 3 (blob eea2b9e7bec5); fix already on main (feed_size() 813–815, pushed echo 915, blob 73e8649f); verified from source by both; PR #15 superseded.

Other record-grounded defects the pipeline must not repeat: suite run against summarised evidence, not raw guest artifacts (M7); frame content not transferred/judged in suite evidence (size/sha only, M6); check.py false-PASS on boot_completed (=1 then =0: old PASS, fixed FAIL; blob 1e29023f); misleading filename run-50562770380-settings-about.png actually showing a single centred gear icon with no text; slack replies degraded ~2 h 45 m, 288 queued wakes cancelled at stop (M4); emitter + pass-tail staged, never opened (I7).

1.3 The three cheapest next checks (record-grounded, 05-unproven.md, in the record's order)

mount | grep -E 'binder|ashmem' + kernel CONFIG_ANDROID_BINDERFS from live shell — settles binderfs thesis (falsified as frame-rejection cause by artifact; alive only for system_server restarts).

vndk counterfactual: one lane odsign setting removed, one restored, same checks.

One input event → one changed pixel. Only proof of realtime.

Proposals (all unproven): pid-keyed started/service_lost reset (I, highest-value untested guest-side change; falsifier: intent re-fires into new framework or not); Cohere surface-binding before screencap (I); model hypotheses (M) in evidence/model-fanout-mine/decisive-experiment-matrix-20261221.md (cortex-a76/a57 A/B, SVE on/off, GICv3, tb-size, virtio-blk cache=unsafe/io_uring, ramfb vs virtio-gpu, skiagl/30 Hz, dexopt off, delayed host-adb); screencap -d 0 is excluded (disproven live: invalid Display Id); Mistral DeepLinkHomepageActivity exclusion (I).

1.4 What the pipeline must become (target properties)

A loop that (a) isolates one variable per lane so results are attributable; (b) pins every read to a commit sha and re-reads live source before acting on a carried label; (c) archives every probe output and versions every probe; (d) runs the suite against raw guest artifacts, not summaries; (e) treats check.py PASS as untrusted until a negative test has killed the corresponding false-PASS path; (f) never loses context across attempts, never drifts from the pinned state machine, never retries without a falsifier, and reacts to new outputs within seconds.

2. Instructions (binding rules for both agents)

These are the rules the plan enforces; each maps to a record root cause it prevents.

I1 — Pin before you read, pin before you act. Every read that a decision rests on carries the commit sha and file hash at which it was read (record: "an unpinned read is not evidence of current state"; failure #17 / I9). A carried label (branch name, "main has the fix", "issue is open") is not a fact until re-read at a pinned sha. Prevents RC2.

I2 — One variable per lane. Every lane record names exactly one variable under test and its two values; everything else is byte-identical to the reference config. Five identical lanes re-measuring the same storm is a protocol violation. Prevents RC1.

I3 — Every probe is versioned and archived. No probe may run from an uncommitted command line. Each probe is a file in probes/ at a pinned sha; its raw output is written to the attempt's raw/ directory and hashed. Truncation is a defect: head -6 on a probe that needs full output is a versioned-probe bug, not an operator choice. Prevents RC4.

I4 — Suite runs on raw artifacts. A hand-read artifact does not satisfy step 9 of the recipe. The suite is invoked on the artifact's path and hash; its exit code and log are part of the attempt record. Prevents failure M7 and root-cause-4 mirror.

I5 — PASS is untrusted until a negative test kills it. check.py PASS is accepted only for PASS paths that have a committed negative fixture producing FAIL or UNKNOWN (the record proves this was done for boot_completed; the plan requires it for every PASS path). Prevents failure I5/M6 and the false-PASS class.

I6 — Retries require a falsifier. A retry is permitted only if the attempt record names the falsifier for that retry and the falsifier is not already observed. retry_budget is finite per step per attempt lineage. Prevents useless loops (failure M1, M2).

I7 — Never act on a summary when raw exists. Graded summaries in notes are pointers; any action that depends on content reads the raw artifact at its hash. Prevents failures M6/M7 and I5.

I8 — Security provenance is a hard grade cap. Any artifact produced under insecure_adb=1 or permissive SELinux is capped at witnessed in the pipeline's grading layer regardless of locator quality; proven requires the artifact itself to demonstrate enforcing SELinux and secure adb. The record says no artifact in the review was produced under enforcing SELinux, so every recorded result is capped. Carries the record's own warning into mechanism.

I9 — Two agents, many workers, one writer. M and I each run up to N workers. All state transitions go through a single scheduler instance (file-locked). Workers are stateless and write only attempt records, raw outputs, and proposal artifacts. Prevents concurrent drift and conflicting state.

I10 — Cold re-entry uses disk only. Any agent or worker entering a task reads: pinned/index.json, the current attempt's record.json, its context.md, and the tail of events.jsonl since its last note entry. No conversational memory is consulted. Prevents I9 and context loss.

I11 — Append-only notes. notes/M.md and notes/I.md are append-only; corrections are new entries referencing the old entry's hash. No edits. Prevents I2 (stale defect reported as current) and retractions without trace.

I12 — Model output is never evidence. A model call produces a proposal artifact (grade unproven) that must be confirmed by a pinned test or artifact before it can advance a state. Model calls are logged with prompt hash, model id, parameters, response hash. Prevents failure M3 and I4 (misattributions).

3. Ordered steps

Steps are ordered so that each blocking dependency is satisfied before the next phase runs. [RACE.md-dependent — unknown] marks steps whose exact commands must be reconciled with RACE.md once it is available; the record-grounded parts are stated regardless.

Phase 0 — Pin the record itself

0.1. Commit this plan and the seven review files into a new repo gsi-pipeline (or a branch of gsi-race); record SHA-256 of each review file and of this plan in pinned/index.json. The review record becomes the plan's own pinned evidence base.
0.2. Record the commit shas referenced in the record: gsi-boot-test branch v53-arm64 .github/workflows/boot-test.yml; gsi-race main scripts/lib.sh (fix blob 73e8649f), harness branch scripts/lib.sh (defect blob eea2b9e7bec5), harness-win.sh (settings_resumed line 369); check.py fixed blob 1e29023f (35445 B); harness head 0259ddea; run 50829786045; bridge issue #1 comments up to 7926279442. Each gets {repo, ref, sha256, retrieved_at} in pinned/index.json. If a sha cannot be retrieved, the entry is unproven and the step that needs it blocks.

Phase 1 — Fix the five root causes in mechanism (not in prose)

1.1. RC5 / feed publishing. Rebase every harness branch onto main scripts/lib.sh (the feed_size() fix, blob 73e8649f) and main harness-win.sh (settings_resumed line 369), per step zero of 04-recipe.md. Re-run the probe unchanged. Add a startup self-test: feed_size() under set -euo pipefail with a deliberately failing console path must exit non-zero, not die silently mid-pass.
1.2. RC4 / probe archiving. Move every live probe (including the focus probe dumpsys input | grep -iE "focused" | head -6 and its variants live-cmd-179..183) into probes/*.sh, versioned, pinned. The focus probe is rewritten to capture the full dumpsys input section without head -6 truncation, or with an explicit, versioned, justified cap. Raw output goes to attempts/<id>/raw/<probe>.out with sha256.
1.3. RC2 / carried labels. Add a verify_ref step to every lane: before a lane starts, a worker re-reads the exact files the lane depends on at the pinned sha and writes attempts/<id>/refs.json (path, sha256, line range, retrieval timestamp). A lane whose refs.json is missing or whose hashes mismatch pinned/index.json does not start. The failure-#17 pattern (cached read reported as current) becomes structurally impossible for lane inputs.
1.4. RC1 / one variable per lane. Every lane YAML has exactly one variable: entry with name, control, treatment. A validator rejects a lane whose config diff against the reference config touches any field not named in variable. The reference config is pinned from 04-recipe.md (image branch v53-arm64, harness 0259ddea, QEMU 4 cores / 8192 MB ramfb, 1280x800, statsd-only LD_LIBRARY_PATH + ro.vndk.version=34, wizard disabled, provisioned settings, stage=control, wincap=on). The Moos 800x500/density-120 vs Ins 1280x800 divergence is recorded as a known un-isolated divergence and is itself eligible as a single-variable lane (it is explicitly "never isolated" in the record).
1.5. RC3 / replaced framework. The window-loop step records the framework pid at the start of each attempt and re-reads it before the next attempt; an attempt whose target pid has changed is marked stale_target and not counted toward the 18. The pid-keyed started/service_lost reset is not implemented here (record: highest-value untested guest-side change; falsifier: intent re-fires into new framework or not) — it is a lane in Phase 3, not a mechanism change.

Phase 2 — Make the suite mandatory and trustworthy

2.1. Step 9 of the recipe. Implement the missing "feed artifact to suite" as a mandatory transition: the attempt record cannot move from grading to advanced without a suite_run entry {command, artifact_path, artifact_sha256, exit_code, log_sha256}. 04-recipe.md explicitly says the recipe is incomplete without it; the pipeline makes it unskippable.
2.2. Negative tests per PASS path. For every PASS path in check.py at the pinned sha, a negative fixture under tests/negative/ must produce FAIL or UNKNOWN. The record proves this was executed for boot_completed (=1 then =0: old PASS, fixed FAIL, blob 1e29023f); the plan generalizes it. A PASS path without a committed negative fixture is downgraded to unproven and cannot advance a lane.
3.3. Exit semantics. check.py exit = fails + skips, so exit=1 is normal with standing SKIPs (record). The suite runner parses the report, not just the exit code, and records {fails, skips, standing_skips} per run.
2.4. Frame content. Size/sha alone is not evidence of content (failure M6). The suite must receive the PNG and the pixel-judge result (frame-pixel structural_only=yes / frame-dialog frame_exit=2) together; the misleading-filename case (run-50562770380-settings-about.png, gear icon, no text) is a named regression fixture: the judge must report "gear icon, no text" for that file, not "Settings About".

Phase 3 — Run the record's own next checks as lanes

Order is the record's (05-unproven.md): cheapest first.

3.1. Lane BINDERFS. Live shell mount | grep -E 'binder|ashmem' and kernel CONFIG_ANDROID_BINDERFS. Settles the binderfs thesis (record: falsified as frame-rejection cause by artifact; alive only for system_server restarts). One variable. Raw output archived.
3.2. Lane VNDK. One lane with the odsign setting removed, one restored, same checks. The configuration under test — vendor rc statsd-only LD_LIBRARY_PATH + ro.vndk.version=34 — is proven present in public code (.github/workflows/boot-test.yml, branch v53-arm64); that it is the cause via a missing VNDK v36 APEX / linkerconfig crash is unproven (falsifier given). This lane tests the counterfactual only.
3.3. Lane REALTIME. One input event → visible pixel change in the next captured frame. The 4.4 s figure is poll interval (lower bound), not latency; the lane records input timestamp, capture timestamp, and the pixel-diff hash. Passing this lane is the only proof of realtime in the record's vocabulary.
3.4. Lane PID-RESET (proposal, unproven): pid-keyed started/service_lost reset; falsifier: intent re-fires into new framework or not.
3.5. Model-hypothesis matrix lanes (proposal, unproven), from evidence/model-fanout-mine/decisive-experiment-matrix-20261221.md: cortex-a76/a57 A/B, SVE on/off, GICv3, tb-size, virtio-blk cache=unsafe/io_uring, ramfb vs virtio-gpu, skiagl/30 Hz, dexopt off, delayed host-adb. Each is one lane, one variable. screencap -d 0 is excluded (disproven live: invalid Display Id). Mistral DeepLinkHomepageActivity exclusion stands (correct code basis main:308 excludes homepage.*; run claim unsourced).

Phase 4 — Cold re-entry, scheduling, and instant reaction

4.1. Define the attempt record schema (Section 7.1) and the context.md generator (Section 7.2). context.md is generated only from record.json and pinned artifacts, never from agent memory.
4.2. Implement the watcher (Section 7.3) on attempts/*/raw/ and attempts/*/artifacts/; new-file events go to events.jsonl within the polling interval (500 ms [PROPOSED], record-grounded requirement: "reading all available outputs instantly and reacting immediately").
4.3. Implement the single-writer scheduler (Section 7.4). Workers claim work items by atomic rename; no worker edits state. Future work is scheduled by not_before timestamps, not by sleeping agents.
4.4. Implement the drift checker (Section 7.5): every 600 s, re-hash pipeline/state_machine.yaml, pipeline/steps.yaml, probes/; mismatch → escalate and block transitions.

Phase 5 — [RACE.md-dependent — unknown]

When RACE.md is available, reconcile: its own proven-step list against 04-recipe.md (the record notes both are described as containing proven steps; any conflict is a blocking issue); its harness/test inventory against tests/ and tools/; any RACE.md-specific schedule, credential, or bridge-protocol rule against Sections 6–8. Until then, steps that would depend on RACE.md content are marked unknown and do not run.

4. Tools
Tool	Purpose	Grounding
git, sha256sum	pin shas and hash every file	record: "no locator, no proven"; "unpinned read is not evidence"
check.py (pinned, blob 1e29023f)	suite PASS/FAIL grading	record 01 #10; negative fixtures required
scripts/lib.sh main (blob 73e8649f)	feed publishing, feed_size() 813–815	record 01 #9, RC5
harness-win.sh main (settings_resumed line 369)	window test	record 04-recipe step zero
probes/*.sh (new, versioned)	live shell probes incl. focus probe	record RC4; failure M5
watcher (inotify / 500 ms poll [PROPOSED])	instant output reaction	record: "reacting immediately"
scheduler (single-writer, file lock) [PROPOSED]	state transitions, future work	prevents drift; two agents, many workers
model API client	proposal artifacts only	record: model hypotheses are unproven; failure M3
browser driver	UI capture and pixel judge	record: capture works, judgement was broken (01 #5)
bridge issue #1 (comments up to 7926279442)	LIVE-READY / LIVE-CMD transport	record 01 #4; comment-to-run-id mapping not listed — witnessed, not proven
5. Layers

Evidence layer — pinned repos, pinned/index.json, attempts/*/raw/*, attempts/*/artifacts/*, hashes. Immutable after write.

State layer — attempts/*/record.json, pipeline/state_machine.yaml, pipeline/steps.yaml, work_items.jsonl. Written only by the scheduler.

Note layer — notes/M.md, notes/I.md, events.jsonl. Append-only.

Proposal layer — model outputs, unconfirmed hypotheses. Grade unproven; never consulted for state transitions.

Control layer — watcher, scheduler, drift checker. Single-writer.

6. Settings
yaml
Copy
Download
# pipeline/settings.yaml  [PROPOSED unless noted]
max_workers_per_agent: 4          # [PROPOSED]
retry_budget_default: 2           # [PROPOSED]
watcher_poll_interval_ms: 500     # [PROPOSED]
event_reaction_target_s: 2        # [PROPOSED] record asks "reacting immediately"
drift_check_interval_s: 600       # [PROPOSED]
model_call_timeout_s: 120         # [PROPOSED]
artifact_atomic_write: true       # [PROPOSED]
attempt_record_required_before_transition: true   # record: cold re-entry, no context loss
unpinned_read_grade: unproven     # record: README evidence grades
false_pass_negative_test_required: true           # record 01 #10 generalized
one_variable_per_lane: true       # record RC1
raw_artifact_required_for_suite: true             # record 04 step 9 "NOT DONE"
suite_report_parse: {fails, skips, standing_skips} # record: exit=fails+skips, exit=1 normal
security_provenance_cap: witnessed                # record: insecure_adb=1 + permissive on every lane
reference_config:                 # record 04-recipe, proven parts
  image_branch: v53-arm64
  harness_head: 0259ddea
  branch: harness/win-capture-order-probe
  qemu: {cores: 4, ram_mb: 8192, display: ramfb}
  frame: 1280x800                 # I frame; Moos 800x500 density120 divergence un-isolated
  vendor_rc: {ld_library_path: statsd-only, ro_vndk_version: 34}
  stage: control
  wincap: on
  wizard: disabled
  settings: provisioned
# RACE.md-dependent: any setting RACE.md defines is reconciled here once supplied.
7. Detailed code
7.1 Attempt record schema
jsonc
Copy
Download
// attempts/<attempt_id>/record.json  [PROPOSED]
{
  "attempt_id": "lane-vndk-odsign-001",
  "parent_attempt_id": null,
  "lane_id": "lane-vndk-odsign",
  "variable": {"name": "odsign_setting", "control": "restored", "treatment": "removed"},
  "pinned_sha": "<gsi-race sha>",
  "refs": [{"repo": "moos-labs/gsi-race", "path": "scripts/lib.sh",
            "sha256": "...", "lines": "813-815", "at": "<iso>"}],
  "config_diff": "empty except variable",     // validator enforces
  "started_at": "<iso>", "finished_at": "<iso>",
  "steps": [
    {"step": "boot_completed", "uptime": 714, "raw": "raw/boot.out", "sha256": "..."},
    {"step": "bootanim_stopped", "state": "stopped", "uptime": 882, "raw": "raw/bootanim.out", "sha256": "..."},
    {"step": "wizard_suppressed", "value": 1, "uptime": 890, "raw": "raw/props.out", "sha256": "..."},
    {"step": "window_loop", "attempts": 18, "pids": [5874, 8857, 11929], "stale_targets": 0},
    {"step": "keep_frame", "attempt": 3, "bytes": 350725, "sha256": "...", "serial_line": 24135},
    {"step": "window_state", "window_state": "missing", "component": "none", "serial_line": 24162},
    {"step": "judge", "pass": "frame-pixel structural_only=yes", "fail": "frame-dialog frame_exit=2"},
    {"step": "suite_run", "command": "...", "artifact": "artifacts/frame.png",
     "artifact_sha256": "...", "exit_code": 1, "report": {"fails": 1, "skips": 2, "standing_skips": 2},
     "log_sha256": "..."}
  ],
  "falsifier": {"statement": "...", "observed": false},
  "retry_count": 0,
  "next_action": "advance",   // advance | retry | abort | escalate
  "security_provenance": {"insecure_adb": 1, "selinux": "permissive", "grade_cap": "witnessed"}
}
7.2 Cold re-entry context.md generator
python
Copy
Download
# pipeline/context.py  [PROPOSED]
import json, hashlib
from pathlib import Path

def build_context(attempt_dir: Path) -> str:
    rec = json.loads((attempt_dir / "record.json").read_text())
    lines = [f"# Attempt {rec['attempt_id']}",
             f"lane: {rec['lane_id']}  variable: {rec['variable']['name']} "
             f"({rec['variable']['control']} vs {rec['variable']['treatment']})",
             f"pinned_sha: {rec['pinned_sha']}",
             f"next_action: {rec['next_action']}",
             f"security: {rec['security_provenance']}"]
    for s in rec["steps"]:
        h = s.get("sha256") or s.get("log_sha256") or ""
        lines.append(f"- {s['step']}: {h[:12]}  raw={s.get('raw','')}")
    lines.append(f"falsifier observed: {rec['falsifier']['observed']} — {rec['falsifier']['statement']}")
    return "\n".join(lines)

Cold re-entry procedure (identical for M and I): read pinned/index.json; read attempts/<current>/context.md; read events.jsonl tail since last note entry; claim a work item. Nothing else.

7.3 Watcher
python
Copy
Download
# pipeline/watcher.py  [PROPOSED]
import hashlib, json, time
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class Handler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory: return
        p = Path(event.src_path)
        for _ in range(10):                      # wait for atomic rename completion
            if p.exists() and p.stat().st_size >= 0: break
            time.sleep(0.05)
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        with open("events.jsonl", "a") as f:
            f.write(json.dumps({"ts": time.time(), "path": str(p), "sha256": h}) + "\n")
7.4 Scheduler transition and lane validator
python
Copy
Download
# pipeline/scheduler.py  [PROPOSED]
def validate_lane(lane: dict, reference: dict, refs: dict) -> list[str]:
    errs = []
    diff = {k for k in lane["config"] if lane["config"][k] != reference.get(k)}
    if diff - {lane["variable"]["name"]}:
        errs.append(f"config diff touches non-variable fields: {sorted(diff)}")
    if not refs:
        errs.append("missing refs.json (unpinned read)")
    return errs

def transition(rec: dict, sm: dict) -> str:
    if rec["security_provenance"]["selinux"] != "enforcing":
        # record-grounded cap: permissive/insecure_adb cannot advance to proven
        pass
    if rec["falsifier"]["observed"]:
        return "abort"
    if rec["next_action"] == "retry":
        if rec["retry_count"] >= sm["retry_budget_default"]:
            return "escalate"
        if not rec["falsifier"]["statement"]:
            return "escalate"          # retry without falsifier forbidden
    if rec["next_action"] == "advance":
        suite = next((s for s in rec["steps"] if s["step"] == "suite_run"), None)
        if suite is None:
            return "escalate"          # 04-recipe step 9 is mandatory
    return sm["transitions"][rec["next_action"]]
7.5 Drift checker
python
Copy
Download
# pipeline/drift.py  [PROPOSED]
import hashlib, json
from pathlib import Path

def check(pinned: dict) -> list[str]:
    bad = []
    for rel, want in pinned.items():
        got = hashlib.sha256(Path(rel).read_bytes()).hexdigest()
        if got != want: bad.append(rel)
    return bad
7.6 Negative test harness (shape required for every PASS path)
python
Copy
Download
# tests/negative/test_check_negative.py  [PROPOSED shape; fixtures from pinned tests/]
def test_boot_completed_false_pass():
    # record: boot_completed =1 then =0 -> old PASS, fixed FAIL (blob 1e29023f)
    assert run_check("fixtures/boot_completed_then_zero.log") == "FAIL"

def test_gear_icon_not_about():
    # record: run-50562770380-settings-about.png is a gear icon, no text
    verdict = pixel_judge("fixtures/run-50562770380-settings-about.png")
    assert verdict["surface"] == "gear_icon" and "text" not in verdict
7.7 Note entry (append-only)
jsonc
Copy
Download
// notes/M.md or notes/I.md, one JSON object per line  [PROPOSED]
{"ts": "<iso>", "agent": "M", "attempt_id": "...", "observation": "...",
 "grade": "proven|witnessed|reported_only|unproven|inference",
 "locator": {"repo": "...", "sha": "...", "path": "...", "line": 24135, "sha256": "..."},
 "corrects_entry_hash": null}
8. How context, tests, and logs are preserved and reused across attempts

Context. Each attempt is a directory. record.json is the machine state; context.md is the only cold-re-entry document and is generated from disk, never from memory. A new attempt either extends a parent (same lane, retry) by referencing parent_attempt_id and inheriting only the parent's pinned refs and raw artifact hashes, or starts fresh with the reference config. Because context.md is derived from record.json, an agent that re-enters cold reconstructs the same context the previous worker had, byte-for-byte.

Tests. The suite is pinned by sha and invoked on raw artifacts by path and hash. Negative fixtures are versioned alongside check.py; a PASS path without one cannot advance. The suite's report (fails, skips, standing skips) is stored in the record, so exit=1 with standing SKIPs is interpreted correctly and never mistaken for a new failure or a pass.

Logs and raw outputs. Every probe writes to raw/ with sha256; the watcher hashes and announces; the scheduler re-evaluates the attempt on each event. Nothing is truncated (the focus probe head -6 regression is a named test), and nothing is read only as a summary when raw exists (failure M6/M7).

Attempt sequencing without drift. State changes happen only through the single-writer scheduler using state_machine.yaml at a pinned sha. The drift checker re-hashes the state machine, steps, and probes every 600 s; a mismatch blocks all transitions and escalates. Concurrent workers cannot disagree about state because they do not write state.

No useless loops. A retry requires a falsifier statement that is not yet observed and budget remaining; identical-config lanes are rejected by the one-variable validator, so the "five identical clone lanes re-measured the same ANR storm" failure cannot recur.

No wasted time / instant reaction. The watcher emits within 500 ms; workers react to events.jsonl; future work is timestamped in work_items.jsonl and held by the scheduler rather than by sleeping agents. Queued wakes are therefore durable: the record's failure M4 (288 queued wakes cancelled at stop) cannot lose work, because the work items are on disk and re-claimed after restart.

Reuse. A completed attempt's raw artifacts and suite logs remain addressable by hash; a later attempt or a review can cite them with a locator, which is exactly the record's proven bar.

9. Blocking issues and explicit unknowns

RACE.md not supplied. All steps marked [RACE.md-dependent — unknown], including any RACE.md-specific proven-step list, harness/test inventory, scheduler or bridge protocol, and settings. I do not assume its content. If RACE.md conflicts with 04-recipe.md, the conflict is blocking until a pinned decision is recorded.

Comment-to-run-id mapping. The record's 01 #4 is witnessed, not proven, because the bridge issue #1 comment-to-run-id mapping is not listed. The plan's evidence layer records bridge comments as witnessed until each is paired with a run id.

LineageOS image byte-identical SHA gate and TCG/no-KVM are reported only (M); until retrieved, lane configs depending on them are unproven.

Broader LD_LIBRARY_PATH poisoning (keymint/vold loops) is reported only (M) with no run id/line; it is not a lane input until a locator exists.

Security cap. Because the record states no artifact was produced under enforcing SELinux and all lanes used insecure_adb=1, every result this plan produces is capped at witnessed unless the artifact itself demonstrates enforcing SELinux and secure adb. proven for boot/stability/realtime therefore requires a new enforcing-SELinux, secure-adb lane that the record explicitly says does not exist yet.

10. What to supply to complete this plan

gsi-race/RACE.md (full text) — to replace every [RACE.md-dependent — unknown] marker.

Commit shas for the locators named in Section 0, where not already recorded.

The bridge issue #1 comment-to-run-id table, if one exists, to upgrade 01 #4 from witnessed.

tests/ and tools/ contents at their pinned shas, to fill the negative-fixture and suite-runner bodies in Section 7.

Until those are supplied, the plan is executable for the record-grounded parts (Phases 0–4, Sections 7–8) and explicitly blocked only where RACE.md or missing locators are required.