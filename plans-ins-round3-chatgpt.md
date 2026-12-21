<!-- provenance
round: 3
model: not displayed by the site (chatgpt.com, config-b, no account signed in; no version string on the page)
provider_endpoint_host: chatgpt.com
endpoint: https://chatgpt.com/ (browser session, no API)
route: browser chat, logged-out session on config-b; no new account, no key
called_at: 2026-12-22, before 01:11 EET (Africa/Cairo)
http_status: n/a (browser)
latency: n/a (browser session, not timed)
tokens: not returned by the site
finish_reason: n/a
answer_chars: 53142 (the model's own count in the file's first block)
prompt_chars: n/a - browser route
race_md: not supplied; the model claims to have read part of it
repos_given_to_model: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race
repos_fetched_by_model: PARTIAL - verified by the panel runner against both trees, not taken on trust
verdict: FAIL on repository structure, PASS on a few values. The file cites eleven paths that exist in neither repository (AGENT-I.md, AGENT-M.md, CURRENT.md, DECISIONS.md, EXPERIMENTS.md, NEXT-ACTIONS.md, PIPELINE-PLAN.md, RUNNERS.md, TASKS.md, accepted-actions.md, adb_transport.py); every blob in both trees was listed (gsi-race 13 files, gsi-boot-review 70 files) and none of those names is among them. It does reproduce real RACE.md values: v2026.05.24 twice, 12288 once, HARNESS-LIVE-LOGCAT twice, FallbackHome three times, boot_completed five times, but not the 64-character image sha256, the one value that cannot be guessed. Grading: partial read, fabricated repository structure - do not follow the file references.
-->
# Round 3 response
- Site: chatgpt.com
- Route: browser
- Repo-access claim: No complete read claim; exact limitation sentence: "The actual tests/ and tools/ file contents were not exposed by the GitHub directory views available during this review; their exact implementations must be inspected at the pinned checkout before changes are made."
- Character count (answer body only): 53142

The plan below is the complete proposed PIPELINE-PLAN.md. It distinguishes verified repository facts from hypotheses and specifies the implementation, two-agent coordination, parallel workers, evidence preservation, automated testing, and event-driven execution.

GSI RACE — Comprehensive Pipeline Engineering and Execution Plan

Filename: PIPELINE-PLAN.md
Language: English
Project: Moos + Ins — LineageOS 23.2 GSI boot, stability, realtime control and application automation
Primary repository: moos-labs/gsi-race
Evidence repository: moos-labs/gsi-boot-review
Objective: Build a fast, reproducible, evidence-driven pipeline that two collaborating AI agents can operate continuously, independently and safely, without losing context, duplicating work, trusting stale information, or entering unproductive retry loops.

1. Context and source-of-truth hierarchy
1.1 Project objective

The project is to boot the original LineageOS 23.2 GSI:

Source image: ins-labs/lineageos-23.2-gsi-libhwui-fix
Image version: v2026.05.24
Architecture: ARM64.
Original image identity must remain unchanged.
The existing SHA-256 identity gate must never be weakened or bypassed.
Execution environment: GitHub Actions ARM64 runners using QEMU TCG.
The deliverable is a free, repeatable automation pipeline.

The project has three ordered objectives:

Stability: A functioning Android framework and responsive UI without ANR dialogs or framework instability.
Realtime control: Direct, observable interaction with the actual guest, with verified screen updates.
Application automation: Install a free drawing application, draw a stick figure using the control interface, and preserve the resulting screenshot and timing evidence.

Performance and internet access are additional objectives, but must never be used to disguise a stability failure.

The ARM64 runner is the reference scoring environment. Results from other architectures or environments must remain separately identified.

1.2 Repository responsibilities

The repositories have different purposes.

gsi-boot-review

Contains the retrospective, evidence grades, failure analysis, proven recipe, unproven hypotheses, and process findings.

Its README identifies the actual review files:

README.md
01-conclusions.md
02-failures.md
03-successes.md
04-recipe.md
05-unproven.md
06-root-causes.md
07-quarters.md
evidence/

The review identifies five central problems:

Repeated lanes without variable isolation.
Acting on remembered configuration instead of rereading live source.
Framework PID replacement invalidating window-control attempts.
Probe output not being archived and probes not being versioned.
Log publishing failing during execution.

It also establishes that boot success does not establish stability or realtime control.

gsi-race

Is the operational repository and the authoritative location for:

RACE.md
tests/
tools/
Execution instructions.
Evidence validation.
Shared operational decisions.
Runner management.
Reproducible experiment records.

Do not recreate the historical test suite or replace its scripts blindly. Inventory and inspect the actual current implementation before changing it.

1.3 Evidence hierarchy

Every statement must carry an evidence classification.

Classification	Meaning
PROVEN	Directly supported by a reproducible artifact, source locator, run ID and exact line or content.
WITNESSED	Observed by an agent but not supported by a publicly preserved artifact.
REPORTED	Communicated by another party but not independently checked.
UNPROVEN	Hypothesis awaiting an experiment.
INFERENCE	Explicit deduction from identified observations.
RETRACTED	Previously stated claim shown to be wrong.

A claim without a locator cannot be PROVEN.

Every observation must also carry the repository commit SHA against which it was checked.

Never promote an inference into a fact through repetition.

1.4 Security boundary

Historical evidence was collected with insecure ADB and permissive SELinux.

This is a laboratory configuration, not a production configuration.

The pipeline must:

Run only in disposable, isolated test environments.
Never expose an unauthenticated ADB service to public interfaces.
Keep guest control ports loopback-bound or behind authenticated, private transport.
Keep private keys, API tokens and runner credentials outside public artifacts.
Never change the original image to make a test pass.
Never present permissive SELinux or insecure ADB as a deployable security configuration.
Record security settings explicitly in every run.

A secure production configuration requires its own independent validation.

2. Final system architecture

The pipeline must operate as a collection of independent layers controlled by one orchestration system.

text
                 TWO COLLABORATING AI AGENTS
                  MOOS                INS
                    |                  |
              Main agent          Main agent
                    |                  |
              Parallel workers   Parallel workers
                    |                  |
                    +--------+---------+
                             |
                   SHARED COORDINATOR
                             |
             +---------------+---------------+
             |               |               |
         CONTEXT          EXPERIMENT       EVIDENCE
         MANAGER          SCHEDULER        MANAGER
             |               |               |
             +---------------+---------------+
                             |
                     RUNNER MANAGER
                             |
              +--------------+--------------+
              |              |              |
            ARM64-1        ARM64-2        ARM64-N
              |              |              |
             QEMU           QEMU           QEMU
              |              |              |
          ANDROID GSI     ANDROID GSI    ANDROID GSI
              |              |              |
         Guest probes     Guest probes    Guest probes
              +--------------+--------------+
                             |
                       LIVE INGESTION
                             |
               +-------------+-------------+
               |             |             |
             Logs          Frames       Metrics
               |             |             |
               +-------------+-------------+
                             |
                     EVIDENCE NORMALIZER
                             |
                     SHARED TEST SUITE
                             |
                   INDEPENDENT VERIFIERS
                             |
                 DECISION / NEXT EXPERIMENT
                             |
                  DURABLE CONTEXT UPDATE


The main orchestration principle:

Execution, evidence collection, interpretation, testing and context preservation must proceed concurrently.

No agent should wait until an entire six-hour runner finishes before examining available output.

3. Two-agent collaboration model
3.1 Agent responsibilities

Both agents have equal access to the shared repository and independent execution capabilities.

Their responsibilities are divided to reduce duplicated work.

Agent M — Execution and systems owner

Primary responsibilities:

ARM64 runner orchestration.
QEMU configuration.
Guest boot and system behavior.
Host and guest logging.
Live ADB verification.
Stability measurements.
Performance profiling.
Framework and SystemUI diagnosis.
Experiment execution.

Agent M may create multiple workers.

Suggested workers:

Runner lifecycle worker.
Guest diagnostics worker.
Stability monitoring worker.
QEMU performance worker.
Live control worker.
Agent I — Independent verification and engineering owner

Primary responsibilities:

Test suite development.
Evidence integrity.
Log parser correctness.
Artifact verification.
Window and frame validation.
Independent source inspection.
Regression tests.
Pipeline failure analysis.
Security and publishing validation.

Suggested workers:

Test-suite worker.
Evidence and artifact worker.
Window/frame verification worker.
Harness code review worker.
Documentation and context worker.

These assignments are defaults, not restrictions. Workers can exchange tasks through the coordinator.

3.2 Main agents remain responsible

Workers must never become independent sources of truth.

Every worker receives:

A task ID.
An owner.
A bounded scope.
The current repository SHA.
Relevant evidence references.
Expected output.
Acceptance conditions.
A deadline or expiration condition.

Every worker returns a structured result:

json
{
  "task_id": "TASK-0001",
  "owner": "agent-M",
  "worker": "guest-diagnostics-01",
  "base_sha": "COMMIT_SHA",
  "status": "completed",
  "claim": "System_server PID remained unchanged",
  "classification": "PROVEN",
  "run_ids": [],
  "artifacts": [],
  "log_references": [],
  "exact_lines": [],
  "limitations": [],
  "next_action": null
}


The main agent independently checks important claims before accepting them.

A worker completing a task does not automatically mean the task has passed.

3.3 Worker isolation

Parallel workers must not edit the same files simultaneously.

Use:

Separate Git worktrees or branches.
Separate runner leases.
Separate output directories.
Explicit file ownership.
Independent experiment identifiers.

The shared coordinator owns integration.

Workers can read everything, but write only to their assigned workspace.

3.4 Durable notes and cold re-entry

Every agent and worker must be able to resume after context loss.

Create:

text
state/
    CURRENT.md
    AGENT-M.md
    AGENT-I.md
    TASKS.md
    DECISIONS.md
    EXPERIMENTS.md
    NEXT-ACTIONS.md
    RUNNERS.md
    CLAIMS.jsonl
    EVENTS.jsonl
    checkpoints/


Each agent maintains its own notes.

CURRENT.md is the short authoritative entry point.

It must contain:

Current main branch SHA.
Current RACE.md SHA.
Current test-suite SHA.
Active experiment.
Active runners.
Latest suite results.
Open failures.
Unproven claims.
Pending reviews.
Immediate next actions.
Last checkpoint timestamp.

Each worker writes its own checkpoint before yielding.

Cold re-entry protocol

On every new activation, an agent must:

Read state/CURRENT.md.
Read its own agent notes.
Read outstanding tasks.
Read the current repository SHA.
Check the actual working tree.
Read the latest events.
Read all unprocessed worker outputs.
Inspect active runner state.
Inspect pending artifacts.
Verify the source of the last claimed result.
Resume from the last incomplete task.

The agent must not ask the other agent to reconstruct information already present in durable state.

Do not rely on conversation history as persistent project storage.

4. Context preservation and evidence continuity

This is a critical architectural requirement.

The pipeline must never discard information because a context window becomes full, an agent restarts, a worker expires, or a new experiment begins.

4.1 Immutable evidence storage

Create one directory per experiment:

text
evidence/
    RUN_ID/
        manifest.json
        environment/
        host/
        guest/
        console/
        logcat/
        diagnostics/
        probes/
        windows/
        frames/
        metrics/
        tests/
        reports/
        checksums.sha256


Never reuse a run directory.

Never overwrite an original artifact.

A corrected interpretation must produce a new report referencing the original artifact.

4.2 Manifest format

Every run must have a manifest.

json
{
  "run_id": "RUN_ID",
  "created_at": "ISO8601",
  "agent": "M",
  "worker": "runner-01",
  "git_commit": "COMMIT_SHA",
  "image_version": "v2026.05.24",
  "image_sha256": "EXPECTED_SHA256",
  "architecture": "arm64",
  "runner_id": "RUNNER_ID",
  "qemu_version": "VERSION",
  "qemu_command_sha256": "HASH",
  "configuration_sha256": "HASH",
  "experiment_id": "EXP-0001",
  "variable_changed": "none",
  "baseline_run_id": null,
  "phase": "initializing",
  "security_profile": "isolated-lab",
  "artifact_status": "collecting",
  "test_status": "pending"
}


Update the manifest as the experiment progresses, preserving an append-only event history.

4.3 Logs must be streamed and preserved

Never rely on a final log upload.

Implement a live evidence writer on both host and guest.

Every stream needs:

Unique stream ID.
Run ID.
Start marker.
End marker.
Monotonic sequence number.
Timestamp.
Source.
Byte offset.
Current byte count.
SHA-256 checkpoints.

For example:

text
HARNESS-LIVE-LOGCAT
  run_id=RUN_ID
  stream_id=guest-logcat
  event=START
  sequence=1
  timestamp=ISO8601


The end marker:

text
HARNESS-LIVE-LOGCAT
  run_id=RUN_ID
  stream_id=guest-logcat
  event=END
  sequence=FINAL_SEQUENCE
  bytes=BYTE_COUNT
  sha256=HASH


A missing end marker means incomplete evidence.

Silence must never be interpreted as the absence of errors.

4.4 Durable log ingestion

Use an append-only ingestion process.

Conceptually:

python
def ingest(stream, event):
    assert event.run_id == stream.run_id
    assert event.sequence == stream.next_sequence

    raw = serialize(event)

    stream.archive.append(raw)
    stream.sha256.update(raw)

    stream.next_sequence += 1

    publish_event(event)
    schedule_relevant_checks(event)


The production implementation must handle:

Partial writes.
Reconnection.
Duplicate delivery.
Sequence gaps.
Interrupted uploads.
Backpressure.
Disk exhaustion.
Writer crashes.

Do not silently discard records.

When a sequence gap is detected, mark the stream incomplete and request the missing range.

Do not invent missing lines.

4.5 Immediate reaction to new output

Use an event-driven architecture.

Every new event must be published immediately to:

The evidence archive.
The live event index.
The relevant diagnostic worker.
The experiment coordinator.
The applicable test checks.

The coordinator must not wait for a scheduled quarter-hour review.

Quarter-hour reviews are for consolidation, not initial reaction.

The live event path should use:

Filesystem watchers.
WebSocket or message-queue notifications.
GitHub Actions run polling where necessary.
Incremental log readers.
Artifact publication events.
Runner heartbeat events.

Use exponential backoff only for unavailable remote services, not for reading local output that has already arrived.

4.6 Context snapshots

Create a checkpoint whenever:

A significant boot phase completes.
A new failure occurs.
A hypothesis is falsified.
A frame is captured.
A test run finishes.
A configuration changes.
An agent changes ownership.
A runner is stopped.
A worker is restarted.

Each checkpoint must contain:

text
checkpoint_id
timestamp
repository_sha
run_ids
current_phase
completed_tasks
incomplete_tasks
new_evidence
new_failures
new_decisions
hypotheses_falsified
next_actions
artifact_hashes


Keep both the original evidence and the compact interpretation.

Summaries must never replace raw evidence.

5. Ordered implementation plan
Phase 0 — Establish the actual current state

Before modifying anything:

Clone both repositories.
Fetch all remote branches.
Record the current main SHA of both repositories.
Inspect the complete file trees.
Read every relevant Markdown file.
Read every file in tests/.
Read every file in tools/.
Inspect existing GitHub Actions workflows.
Inspect existing scripts and their callers.
Inspect recent commits and open pull requests.
Run the existing test suite unchanged.
Record its exact output.
Identify existing defects.
Create the initial baseline checkpoint.

Suggested commands:

bash
git clone https://github.com/moos-labs/gsi-race.git
git clone https://github.com/moos-labs/gsi-boot-review.git

cd gsi-race

git fetch --all --prune
git status --short
git rev-parse HEAD
git branch -a

find . -type f -not -path './.git/*' | sort

find tests tools -type f -print | sort


Inspect scripts before execution:

bash
find tools tests -type f \
  \( -name '*.sh' -o -name '*.py' \) -print


Run the existing test suite using its documented interface.

Do not invent a new interface before understanding the existing one.

Deliverable: state/BASELINE.md.

Phase 1 — Stabilize the evidence transport

This phase precedes further performance experiments.

Implement:

Live host logging.
Live guest logging.
Console capture.
Logcat capture.
Stream markers.
Immediate persistence.
Artifact hashes.
Incremental artifact publishing.
Crash-safe finalization.
Independent host and guest stream verification.

The existing work identifies a crucial problem: a stream can appear available and then terminate during boot or image flashing.

Therefore, stream verification must be repeated:

Before flashing.
Immediately before writing.
After reboot into the image.
During boot.
During the stability observation.
During the control experiment.

A stream that terminates after a successful gate is a hard failure for the affected evidence lane.

The guest stream gate must be tied to the image boot phase, not merely boot_completed.

Phase 2 — Correct the harness

Inspect and validate the existing implementations of:

scripts/lib.sh
scripts/vm.sh
harness-win.sh
Guest initialization scripts.
Existing probe scripts.
Existing artifact publishers.

The review already identifies two particularly important defects:

The historical feed_size() pipeline defect involving set -euo pipefail.
Incorrect window testing against replaced framework processes.

Rebase harness branches onto the verified fixes already present on main before starting new experiments.

Do not assume a historical branch contains the current correction.

For every fix:

Identify the affected code.
Identify all callers.
Add a regression fixture.
Run the fixture before and after the change.
Run the complete suite.
Verify the merged main branch.
Process identity

Every guest-side framework operation must be associated with a process identity.

Track:

text
system_server_pid
zygote_pid
observation_timestamp
guest_uptime


Before issuing a dependent operation, confirm that the relevant process is still the same process.

If the PID changes:

Invalidate dependent state.
Cancel stale window operations.
Reset the affected observation sequence.
Reacquire the framework.
Preserve the restart evidence.

Never reuse a successful activity observation after a framework restart.

Phase 3 — Establish a controlled ARM64 baseline

Use ARM64 only.

The reference environment must remain consistent.

Historical findings include:

Four virtual CPUs.
QEMU TCG.
RAM configurations of 4096 and 8192 MB both reaching boot completion.
An earlier 900-second timeout incorrectly killing a lane that was still booting.
Other boot observations extending to approximately 954 seconds.
Framework and SystemUI failures even after boot completion.

Do not choose a timeout from the fastest historical run.

Use:

Explicit boot deadlines.
Phase-specific timeouts.
Heartbeats.
A separate overall execution budget.
An orderly evidence-preserving termination path.

The existing 1800-second historical timeout is a safer initial ceiling for investigating slow ARM64 boot behavior than assuming a 900-second completion guarantee. Validate the actual current runner behavior before standardizing it.

Do not confuse timeout expiry with a successful stability result.

QEMU resource configuration

Use the existing resource-aware implementation where verified.

The documented resource policy introduced:

12288 MB guest memory on hosts with at least 15 GB.
6144 MB on hosts with at least 7 GB.
4096 MB below that.
QEMU_MEM as an explicit override.
SMP capped at available host CPUs.
Recorded QEMU command line and resource allocation.

Inspect the current scripts/vm.sh before carrying this policy forward.

Record:

text
qemu-resources.txt
qemu-cmdline.txt
host-env.txt


Never infer resources from the workflow YAML when the actual runtime values can be recorded.

Phase 4 — Verify image identity and boot phases

The pipeline must distinguish:

Base VM boot.
Fastboot/fastbootd.
Image flashing.
Reboot into the original image.
Image boot.
Framework startup.
Boot completion.

A boot_completed=1 observation before the image-flash boundary proves nothing about the image.

The identity check must compare the SHA-256 of the guest /system/build.prop with the corresponding file from the flashed image.

Do not compare the vendor-owned fingerprint string.

Do not weaken the original image SHA gate.

Every boot event must carry:

text
run_id
phase
guest_uptime
host_timestamp
image_identity
boot_marker


A phase ambiguity must result in UNPROVEN, never PASS.

Phase 5 — Stabilize Android before attempting control

This is the highest-priority technical phase.

Do not begin drawing or realtime-control scoring while the guest is unstable.

Collect continuously:

boot_completed.
system_server PID.
Zygote PID.
SystemUI process state.
ANR counts.
Crash counts.
Boot animation service state.
Window-manager state.
Focused window.
Settings service availability.
CPU load.
Memory pressure.
Process-specific CPU and memory measurements.

Every probe must preserve its complete raw output.

Do not pipe away the information needed for later diagnosis.

In particular, a command such as:

bash
dumpsys input | grep -iE "focused" | head -6


is insufficient as the only archived focus evidence.

Capture the original output, then derive structured fields from it.

Settings configuration

Historical evidence indicates that settings writes can silently fail or occur before the settings service is available.

Therefore:

Wait for the service.
Apply the intended setting.
Read it back.
Retry with a bounded timeout.
Preserve the raw command and output.
Record the final value.
Fail the configuration gate if the expected value is not verified.

Do not treat a successful shell return code as proof that a property or setting was applied.

Framework stability

Use the established review definition as the initial acceptance criterion:

No framework PID change during the required observation window.
Settings must be focused continuously for at least 60 seconds.
No ANR dialog.
No notification shade or placeholder home screen.
The captured pixels must actually show the Settings surface.

Use a 15-minute continuous stability window after boot completion as the initial benchmark.

All observations must be timestamped and attributable to the same run.

A flat ANR count is not sufficient if an ANR dialog remains visible.

A successful screenshot does not prove stability.

Phase 6 — Implement real window and frame verification

The window capture pipeline must validate four independent conditions:

The window belongs to the real Settings component and has a valid surface.
Boot animation service is stopped.
The component is not FallbackHome.
The actual PNG has been opened and evaluated.

service.bootanim.exit=1 is not proof that boot animation has stopped.

Use the actual service state.

Do not trust only dumpsys activity.

The window manager is the primary source for window and surface state.

Capture:

Window list.
Surface state.
Current focus.
Resumed activity.
Framework PID.
Boot animation state.
Screenshot.
Screenshot hash.
Screenshot dimensions.
Frame validation

A file existing does not mean it contains the intended screen.

A matching hash proves identity, not semantic correctness.

The frame validator must distinguish:

Actual Settings page.
Launcher.
FallbackHome.
Setup wizard.
Boot animation.
Black screen.
ANR dialog.
Settings page underneath an ANR dialog.
Other unexpected screens.

Use a layered validator:

PNG signature.
Valid IHDR.
Valid dimensions.
Complete image structure.
Pixel-level structural analysis.
Dialog detection.
Human visual review when classification is ambiguous.

The historical edge-density method can be retained as an initial structural signal, but not treated as a universal semantic classifier.

Every image verdict must identify the image it evaluated.

The validator must not allow an emitter to manufacture a PASS marker that the test suite then trusts without independently inspecting the actual PNG.

Phase 7 — Verify direct ADB control

ADB availability must be tested as an actual control operation.

The following are not sufficient:

A TCP port is open.
A socket is listening.
adbd is running.
A property reports debugging enabled.
The guest accepts a connection but returns unauthorized.

The acceptance test is:

Host connects to the actual guest.
adb devices identifies the guest as device.
A harmless shell command executes.
The command returns its expected output.
The same stream remains alive during the control test.

Use authenticated ADB keys and private transport.

The documented guest-side adbd startup procedure is a lab diagnostic, not permission to expose unauthenticated ADB.

Preserve the distinction between:

text
TCP_REACHABLE
ADB_AUTHENTICATED
ADB_SHELL_WORKING
ADB_STREAM_LIVE


Only the last two establish useful control.

Phase 8 — Implement realtime screen control

Once stability and ADB gates pass, build the control layer.

The architecture should contain:

text
controller/
    session.py
    adb_transport.py
    input.py
    screen_capture.py
    frame_stream.py
    latency.py
    protocol.py


Use a persistent authenticated control session.

Avoid repeated full process creation for every input event.

Each input request should have:

json
{
  "run_id": "RUN_ID",
  "event_id": "EVENT_ID",
  "sequence": 1,
  "action": "tap",
  "coordinates": {
    "x": 100,
    "y": 100
  },
  "issued_at": "ISO8601"
}


The actual implementation must validate coordinates against the guest display dimensions.

Each input must be associated with:

Command timestamp.
Guest acknowledgement.
Resulting frame timestamp.
Frame hash.
Visible change verdict.
Realtime acceptance

The essential proof is:

One input event produces one independently observed visible pixel change in a subsequent frame.

Measure:

text
command_latency
guest_ack_latency
capture_latency
frame_delivery_latency
total_visible_latency


Do not use a periodic polling interval as the claimed interaction latency.

A 4.4-second polling interval, for example, is a lower-bound observation interval, not a measurement of the underlying event latency.

Prefer event-triggered capture where supported.

Use bounded capture intervals only as a fallback.

Phase 9 — Application installation and drawing

This phase begins only after stability and realtime control are independently proven.

Use a free application suitable for basic drawing.

The sequence is:

Verify internet availability.
Verify application package identity.
Install the application.
Verify package installation.
Launch it.
Verify the actual application window.
Use the realtime control interface.
Draw the stick figure.
Capture the resulting screen.
Validate the image.
Record install-to-screenshot timing.

The drawing test must be repeatable.

Record the individual input events and the resulting frames.

Do not substitute an image generated on the host for the actual guest drawing.

The final screenshot must originate from the guest display.

6. Experiment design and configuration management
6.1 One variable at a time

This rule addresses the most important root cause in the review.

Every diagnostic experiment must have:

A baseline.
One explicitly named changed variable.
An unchanged control configuration.
Identical acceptance checks.
A run ID.
A complete evidence package.

Example:

json
{
  "experiment_id": "EXP-VNDK-001",
  "baseline": {
    "ro.vndk.version": "34"
  },
  "treatment": {
    "ro.vndk.version": "CONTROLLED_ALTERNATIVE"
  },
  "changed_variables": [
    "ro.vndk.version"
  ],
  "image_sha256": "UNCHANGED",
  "architecture": "arm64",
  "qemu_resources": "UNCHANGED",
  "required_tests": [
    "image_identity",
    "boot_completed",
    "system_server",
    "stability",
    "frame"
  ]
}


The actual value must be selected from a reviewed experiment definition, not guessed.

If multiple settings change, classify the experiment as exploratory rather than causal.

6.2 Experiment queue

Create:

text
experiments/
    queue.json
    definitions/
    results/
    rejected/


Each experiment has:

text
experiment_id
hypothesis
baseline_run
changed_variable
expected_effect
falsifier
required_evidence
priority
owner
status


Prioritize inexpensive, decisive tests.

The review's next-check ordering provides a starting point:

Binder and ashmem state inspection.
Controlled VNDK/odsign counterfactual.
One input event followed by a verified pixel change.

The review's other hypotheses must remain explicitly unproven until tested.

These include:

PID-keyed lifecycle handling.
Surface-binding improvements.
CPU model changes.
SVE settings.
GIC configuration.
TCG translation block sizing.
Storage backend and cache settings.
Graphics backend changes.
Display refresh settings.
Dexopt behavior.

Do not launch the entire hypothesis matrix simultaneously.

6.3 Experiment promotion

A successful experimental setting is not automatically a standard configuration.

Promotion requires:

A complete baseline result.
A complete treatment result.
Exactly one named change.
Identical acceptance criteria.
Independent verification.
Repeated confirmation.
Regression tests.
A documented decision.
A reviewed merge.

If an effect cannot be isolated, retain it as exploratory.

7. Test-suite engineering

The shared LLM-free test suite is a core component of the pipeline.

It must validate real evidence without depending on either agent's interpretation.

7.1 Requirements

The suite must:

Run independently under both agents.
Use the same source and same evidence.
Read raw artifacts.
Validate the run ID.
Validate hashes.
Validate phase boundaries.
Validate complete streams.
Validate timestamps.
Validate image contents.
Validate framework identity.
Validate stability.
Validate ADB.
Validate realtime control.
Reject missing evidence.
Reject malformed evidence.
Reject stale evidence.
Reject misleading labels.

A test must not pass merely because a particular word occurs in a log.

7.2 Test result semantics

Use three distinct outcomes:

PASS

All required evidence exists and satisfies the criterion.

FAIL

Evidence exists and disproves the criterion.

UNPROVEN

Required evidence is absent, incomplete, truncated or ambiguous.

No SKIP may be silently carried forward as a completed test.

For the operational release gate:

text
exit_code = 0  only if PASS count > 0 and FAIL = 0 and UNPROVEN = 0
exit_code = 1  if any FAIL or UNPROVEN exists


Also print the distinction explicitly.

Never describe exit=1, fail=0, skip>0 as a demonstrated technical failure. It is UNPROVEN, with missing evidence that must be obtained.

The final acceptance suite must have zero unresolved skips.

7.3 Proposed suite architecture

Retain tests/check.py as the central entry point if that remains the current interface.

Organize the implementation into logical modules:

text
tests/
    check.py
    core/
        manifest.py
        evidence.py
        results.py
        timestamps.py
        hashes.py
        phases.py
    checks/
        test_identity.py
        test_boot.py
        test_streams.py
        test_framework.py
        test_stability.py
        test_windows.py
        test_frames.py
        test_adb.py
        test_control.py
        test_performance.py
    fixtures/
        positive/
        negative/
        incomplete/
        malformed/
        regressions/


These are proposed module boundaries. Reconcile them with the actual current repository structure before implementation.

7.4 Test runner implementation

A simple core pattern:

python
from dataclasses import dataclass
from enum import Enum
from pathlib import Path


class Status(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    UNPROVEN = "UNPROVEN"


@dataclass
class Result:
    name: str
    status: Status
    reason: str
    run_id: str
    artifact: str | None = None
    line: int | None = None


def evaluate(checks):
    results = []

    for check in checks:
        try:
            result = check()
            results.append(result)
        except FileNotFoundError as exc:
            results.append(
                Result(
                    name=check.__name__,
                    status=Status.UNPROVEN,
                    reason=f"Missing evidence: {exc}",
                    run_id="unknown"
                )
            )
        except Exception as exc:
            results.append(
                Result(
                    name=check.__name__,
                    status=Status.UNPROVEN,
                    reason=f"Evidence processing error: {exc}",
                    run_id="unknown"
                )
            )

    passed = sum(r.status == Status.PASS for r in results)
    failed = sum(r.status == Status.FAIL for r in results)
    unproven = sum(r.status == Status.UNPROVEN for r in results)

    print(
        f"checks={len(results)} "
        f"pass={passed} "
        f"fail={failed} "
        f"unproven={unproven}"
    )

    for result in results:
        print(
            f"{result.status.value} "
            f"{result.name}: "
            f"{result.reason}"
        )

    return 0 if failed == 0 and unproven == 0 else 1


Production checks must additionally validate the manifest, evidence provenance, artifact hashes, and test applicability.

An internal parser error must never become PASS.

7.5 Regression fixtures

For every false-PASS or false-FAIL defect:

Save the smallest real or synthetic reproducing fixture.
Preserve its original expected result.
Implement the correction.
Demonstrate the old incorrect verdict.
Demonstrate the corrected verdict.
Run the complete suite.
Commit both the implementation and fixture.

Fixtures must cover:

Base VM boot mistaken for image boot.
Boot animation exit flag while service remains running.
FallbackHome counted as Settings.
ANR dialog above Settings.
SystemUI failure.
Framework PID disappearance.
Framework PID replacement.
Incomplete guest stream.
Stream start without end.
Stream end without start.
Stream restart.
Truncated logs.
Incorrect run IDs.
Missing artifacts.
Hash mismatch.
Invalid PNG.
PNG with valid structure but wrong content.
ADB LISTEN mistaken for authenticated control.
Realtime command without a resulting visible change.
Stale or contradictory evidence.
Timing claims without an artifact and exact line.

A real positive and negative artifact pair must both be evaluated.

The historical F/G lane pair is a valuable regression reference, subject to the limitations recorded in the evidence.

8. Live event-driven monitoring
8.1 No waiting for complete runs

The event processor must react to every meaningful output as soon as it arrives.

Examples:

Event	Immediate action
Runner started	Record environment and runner lease.
Host stream started	Validate host evidence.
Image flash completed	Mark image phase boundary.
Guest stream started	Validate guest stream gate.
Boot marker	Begin image boot tracking.
boot_completed	Start framework and stability probes.
PID changed	Invalidate dependent observations.
ANR detected	Capture diagnostics and classify.
Window appeared	Inspect surface and boot animation.
PNG created	Hash, archive and validate.
Stream ended	Hard-stop dependent scoring.
Test result emitted	Update task state and experiment decision.
8.2 Event processing code

Conceptual implementation:

python
def on_event(event):
    archive_event(event)

    if not validate_event_identity(event):
        mark_unproven(event.run_id, "invalid_event_identity")
        return

    update_run_state(event)

    handlers = HANDLERS.get(event.type, [])

    for handler in handlers:
        schedule_once(
            run_id=event.run_id,
            event_id=event.event_id,
            handler=handler
        )

    publish_checkpoint_if_needed(event)


Use idempotency keys to prevent duplicate processing.

A replayed event must not create a duplicate experiment or issue repeated control commands.

8.3 Reading all available output

The monitoring workers must maintain per-stream offsets.

On activation:

python
for stream in active_streams:
    offset = checkpoint_offset(stream.id)

    for event in read_from(stream, offset):
        on_event(event)


After processing:

python
save_offset(stream.id, event.sequence)


Use bounded queues and backpressure.

Prioritize:

Stream death.
Framework crashes.
ANR evidence.
Boot-phase changes.
Window state.
Frames.
Metrics.
Informational output.

Never let verbose boot output block critical failure events.

9. Runner management and parallel execution
9.1 Long-lived runners

Use long-lived runners where economical.

The existing operational instructions favor approximately six-hour sessions.

Do not close a runner simply because its current experiment failed.

Reuse it when:

Its host configuration is valid.
The image is intact.
The evidence transport is healthy.
The guest remains recoverable.
The next experiment can be isolated in place.

Replace it only when a confirmed layer or settings defect makes recovery impractical.

9.2 Runner state machine
text
ALLOCATED
    |
INITIALIZING
    |
HOST_STREAM_VERIFIED
    |
BASE_VM_READY
    |
IMAGE_FLASHING
    |
IMAGE_BOOT
    |
GUEST_STREAM_VERIFIED
    |
BOOT_COMPLETED
    |
FRAMEWORK_MONITORING
    |
STABILITY_TEST
    |
REALTIME_TEST
    |
APPLICATION_TEST
    |
FINALIZING
    |
COMPLETED / FAILED


A runner can also enter:

text
UNPROVEN
RECOVERING
ABORTED


Every transition must be recorded.

9.3 Parallelism policy

Run multiple ARM64 lanes when runner capacity permits.

However, distinguish two kinds of parallel work:

Replicated baseline lanes

Same image, same configuration, same tests. Used to estimate repeatability and variability.

Controlled treatment lanes

One named variable differs from the baseline.

Do not mix the results.

Avoid five identical lanes repeatedly reproducing an already-established failure without producing new evidence.

Every new lane must answer a specific question or provide a justified repeatability measurement.

9.4 Resource scheduler

Implement:

text
scheduler/
    runner_pool.py
    leases.py
    experiment_queue.py
    timeouts.py
    reaper.py


Each runner lease contains:

json
{
  "runner_id": "RUNNER-01",
  "run_id": "RUN-ID",
  "agent": "M",
  "experiment_id": "EXP-001",
  "status": "active",
  "last_heartbeat": "ISO8601",
  "deadline": "ISO8601",
  "last_log_offset": 0,
  "evidence_complete": false
}


The reaper must make two observations before classifying an apparently inactive runner.

Check:

Actual workflow status.
Last heartbeat.
Guest progress.
Last console byte.
Current execution phase.
Artifact availability.

A stale publisher must not make a running guest appear dead.

A dead runner must not remain marked alive indefinitely.

10. AI model and browser tools

Both main agents and their workers may use model APIs, browser automation and scheduled execution.

These tools must be used as independent diagnostic resources, not as authorities.

10.1 Model consultation

For difficult technical questions, consult multiple models in parallel.

Give each model:

The exact question.
Relevant source code.
Relevant raw logs.
The current repository SHA.
Known counterevidence.
The expected falsifier.

Ask for:

Competing explanations.
Relevant source-code paths.
Specific tests.
Expected observations.
Alternative explanations.
Cheapest decisive experiment.

Do not ask several models to rewrite the same general project plan.

Use them to answer specific unresolved questions.

Every response must be saved:

text
evidence/model-consultations/
    QUESTION-ID/
        prompt.md
        model-a.md
        model-b.md
        model-c.md
        comparison.md
        accepted-actions.md


An AI suggestion is UNPROVEN until tested.

10.2 Browser automation

Use browser workers for:

GitHub workflow inspection.
Run status.
Pull request review.
Artifact availability.
Documentation research.
API status.
Source verification.

Every browser observation must preserve:

URL.
Retrieval timestamp.
Repository or run identifier.
Relevant response content.
Any authentication limitation.

Never trust a cached browser page for current state.

Refresh the actual source before making a current-state claim.

10.3 Future scheduling

Each agent can schedule recurring work.

Use recurring tasks for:

Runner heartbeat inspection.
Pending artifact detection.
Suite execution.
Pull request status.
Context checkpointing.
Quarter-hour reconciliation.

Use event notifications for actual failures and newly available evidence.

Do not create hundreds of repeated scheduled wakes.

The previous backlog of cancelled wakes demonstrates why one central scheduler is preferable.

One scheduler should own recurring jobs, while workers subscribe to the events relevant to their assignments.

10.4 Model and browser concurrency

Parallelize independent research and inspection.

Do not parallelize conflicting writes.

Model responses should be collected concurrently and consolidated by the assigned main agent.

The agent must immediately update the experiment queue when a model identifies a falsifiable, relevant hypothesis.

11. Git, code review and shared documentation
11.1 One shared source of truth

RACE.md must remain the authoritative shared operational instruction document.

Use the existing English-only convention.

Newer agreed instructions override older conflicting ones.

Every significant change must be traceable.

11.2 PR process

For every code or instruction change:

Read current main.
Record the base SHA.
Create a dedicated branch.
Make the smallest coherent change.
Add tests.
Run tests.
Inspect the full diff.
Open a pull request.
Have the other agent review the actual current head.
Record acceptance or rejection and the reason.
Merge only the reviewed head.
Verify the main branch.
Record the merge SHA.
Update durable context.

Do not review a head that changes while being reviewed.

If the head changes, review the new head.

A merge success message is not proof that the intended content landed.

Verify the actual file content and commit SHA.

11.3 Documentation update

Every quarter-hour reconciliation should update:

Current operational state.
Newly verified facts.
Newly falsified hypotheses.
Experiment results.
Current test-suite state.
Outstanding defects.
Next actions.

Do not append unbounded duplicated narrative.

Use concise indexed records and preserve full logs separately.

12. Performance engineering

Performance work begins only after reliable measurement and a stable baseline.

12.1 Metrics

Record:

Image boot time.
Boot-completed time.
Boot-animation termination time.
Framework startup time.
Settings availability time.
First valid frame time.
Stable UI time.
ADB connection time.
Input acknowledgement time.
Visible frame-change time.
Application installation time.
CPU utilization.
Memory usage.
System load.
Framework restarts.
ANR counts.
Crash counts.

Each metric must include:

text
run_id
phase
start_event
end_event
source_artifact
start_line
end_line
calculation

12.2 Avoid measurement contamination

The historical watchdog observations identified excessive console printing as a possible contributor to CPU pressure.

Therefore:

Store full logcat inside the guest where practical.
Forward filtered diagnostic output.
Avoid printing every guest line during early boot.
Avoid repeated expensive dumpsys calls.
Sample process information at controlled intervals.
Use asynchronous artifact publishing.
Separate diagnostic workload from performance measurements.

Measure the overhead introduced by probes.

12.3 Performance experiment order
Establish a reliable baseline.
Measure boot and framework behavior.
Measure CPU and memory.
Identify dominant costs.
Select one variable.
Run controlled treatment.
Repeat.
Compare distributions.
Verify stability is unchanged or improved.
Promote only after regression tests.

Never accept a faster boot that increases framework restarts or produces an unusable screen.

13. Immediate execution priorities

The initial execution backlog should be:

Priority	Task	Owner	Acceptance
P0	Inspect actual current tests and tools	Both	Complete inventory and pinned SHA
P0	Establish evidence archive	I	Raw artifacts preserved
P0	Establish live host/guest streams	M	Start/end markers verified
P0	Run existing suite on baseline	Both	Reproducible result
P0	Repair publishing and artifact lifecycle	I	Mid-run evidence preserved
P1	Verify image phase and identity gates	M + I	Correct image identification
P1	Fix framework PID handling	M	No stale window operations
P1	Establish continuous stability measurements	M	Complete observation
P1	Validate window and frame content	I	Actual Settings evidence
P1	Eliminate unresolved suite gaps	I	Zero UNPROVEN checks
P2	Authenticate direct ADB	M	Real shell command succeeds
P2	Implement realtime event/frame control	M + I	Visible input-to-pixel proof
P3	Install drawing application	M	Verified package
P3	Draw stick figure and capture screenshot	M + I	Guest-originated valid frame
P3	Optimize performance	Both	Controlled improvement

No P2 or P3 task can be promoted over an unresolved P0/P1 prerequisite.

14. Continuous operating cycle

The pipeline must run continuously, but it must not turn continuous operation into endless repeated work.

Event cycle

Whenever evidence arrives:

Persist it.
Validate its identity.
Update the run state.
Execute applicable tests.
Identify new failures.
Notify the relevant owner.
Update the experiment decision.
Preserve the checkpoint.
Quarter-hour cycle

At each quarter-hour boundary:

Read the latest shared RACE.md.
Read current main SHA.
Read all events since the previous checkpoint.
Inspect all active runners.
Inspect all completed runs.
Inspect every new artifact.
Run the shared suite independently under both agents.
Compare results against the exact same artifact.
Reconcile disagreements.
Review pending code changes.
Update the experiment queue.
Update durable notes.
Update the shared operational record.

A quarter is not complete merely because a discussion happened.

Same-artifact triple

A meaningful experimental result requires:

A run with exactly one named changed variable.
A pixel/content verdict for the resulting artifact.
A shared suite result using that exact artifact.

All three must refer to the same run ID and evidence hash.

This is the minimum standard for promoting an experimental finding.

15. Anti-loop and anti-waste mechanisms

The pipeline must actively prevent unproductive repetition.

15.1 No duplicate experiment

Before launching:

python
def should_launch(experiment, history):
    if experiment.id in history.completed:
        return False

    if experiment.id in history.active:
        return False

    if not experiment.has_falsifier:
        return False

    if not experiment.has_required_evidence:
        return False

    return True


Also compare configuration hashes to detect accidental duplicate lanes.

15.2 Failure ownership

Every FAIL must have:

A named owner.
A reproducible artifact.
A root-cause investigation.
A correction or explicit blocking dependency.
A regression test.

Do not allow the same unresolved defect to be copied into successive quarter-hour reports without an assigned corrective action.

15.3 Hypothesis closure

Every hypothesis must eventually become:

CONFIRMED.
FALSIFIED.
INCONCLUSIVE.
DEFERRED with a documented reason.

A hypothesis cannot remain perpetually active without a next experiment.

15.4 Bounded retries

Each operation must have:

Retry limit.
Retry interval.
Total deadline.
Failure classification.
Recovery strategy.

Distinguish:

Transient transport failure.
Guest not ready.
Framework restart.
Invalid phase.
Missing evidence.
Permanent configuration failure.

Never retry a logically impossible operation without first correcting the underlying state.

15.5 No progress by prose

Progress is measured by terminal states:

Verified code merged.
Evidence archived.
Test passed.
Hypothesis falsified.
Experiment completed.
Stability proven.
Realtime control proven.

Reports, discussions and model answers are useful inputs, not completed engineering outcomes.

16. Final acceptance criteria

The project is complete only when every required criterion has direct evidence.

A. Reproducible boot
Original image identity preserved.
ARM64 execution.
Correct image boot phase.
Boot completion recorded.
Complete host and guest logs.
Reproducible configuration.
B. Stability
Framework survives the required observation window.
No framework PID replacement during the acceptance window.
No ANR dialogs.
Settings genuinely focused.
Valid Settings surface.
Actual screenshot confirms the displayed page.
No unresolved required tests.
C. Direct control
Authenticated ADB.
Successful guest shell operation.
Continuous live evidence.
Input acknowledgement.
Visible pixel change after the input.
Measured end-to-end latency.
D. Application automation
Free drawing application installed.
Package identity verified.
Application opened.
Stick figure drawn through the control interface.
Screenshot captured from the guest.
Screenshot validated.
Installation-to-screenshot timing preserved.
E. Pipeline quality
Shared test suite passes independently under both agents.
Same-artifact results agree.
Zero standing SKIPs or UNPROVEN checks.
All FAILs resolved.
No unreviewed code changes.
All required artifacts archived.
All artifacts hash-verified.
Cold re-entry demonstrated.
Runner recovery demonstrated.
No dependency on conversational memory.
No dependence on final artifact upload alone.
F. Security
No exposed unauthenticated ADB.
Credentials not published.
Test-only insecure settings explicitly identified.
No production security claims based on permissive laboratory results.
17. Required final repository structure

Implement the following architecture incrementally, preserving existing working files:

text
gsi-race/
│
├── RACE.md
├── PIPELINE-PLAN.md
│
├── state/
│   ├── CURRENT.md
│   ├── AGENT-M.md
│   ├── AGENT-I.md
│   ├── TASKS.md
│   ├── DECISIONS.md
│   ├── EXPERIMENTS.md
│   ├── RUNNERS.md
│   ├── CLAIMS.jsonl
│   ├── EVENTS.jsonl
│   └── checkpoints/
│
├── experiments/
│   ├── queue.json
│   ├── definitions/
│   ├── results/
│   └── rejected/
│
├── scheduler/
│   ├── runner_pool.py
│   ├── leases.py
│   ├── experiment_queue.py
│   ├── timeouts.py
│   └── reaper.py
│
├── controller/
│   ├── session.py
│   ├── adb_transport.py
│   ├── input.py
│   ├── screen_capture.py
│   ├── frame_stream.py
│   ├── latency.py
│   └── protocol.py
│
├── evidence/
│   ├── manifests/
│   ├── consultations/
│   └── reports/
│
├── tests/
│   ├── check.py
│   ├── core/
│   ├── checks/
│   └── fixtures/
│
├── tools/
│   ├── context/
│   ├── monitoring/
│   ├── evidence/
│   ├── diagnostics/
│   └── publishing/
│
└── scripts/
    ├── runner-start.sh
    ├── runner-stop.sh
    ├── stream-host.sh
    ├── stream-guest.sh
    ├── collect-evidence.sh
    └── finalize-run.sh


This is a target logical organization, not an instruction to rename existing files without reviewing dependencies.

18. Definition of success

The desired final result is not simply a GSI that boots.

It is a pipeline that can independently:

Start a clean ARM64 runner.
Reproduce the original image.
Verify its identity.
Capture all relevant logs continuously.
Recognize the actual image boot phase.
Diagnose framework failures.
Maintain durable evidence.
Run the shared test suite.
Detect stability.
Verify actual screen contents.
Establish authenticated direct control.
Measure input-to-visible-change latency.
Install and operate a drawing application.
Preserve the resulting screenshot.
Produce reproducible timing and performance measurements.
Recover from interruption without losing context.
Continue work with either AI agent or any of its workers.
Avoid duplicate experiments and stale claims.
Automatically react to new evidence.
Produce a final independently verifiable result.

The governing principle is simple: preserve everything, read evidence as it arrives, verify before believing, isolate before attributing, test before promoting, and checkpoint before yielding.

Neither agent's memory, model confidence, conversation history, filename, status message, nor summary is an acceptable substitute for the underlying artifact.

The final pipeline must be able to explain exactly what happened, when it happened, which configuration produced it, what evidence proves it, what failed, what changed, and what the next experiment must accomplish.

That is the standard for a stable, fast, reproducible GSI automation system.

END OF PLAN

Repository references: GSI Boot Review · GSI Race · RACE.md.

Important implementation qualification: The plan deliberately preserves existing scripts and test interfaces pending a complete local inventory. The actual tests/ and tools/ file contents were not exposed by the GitHub directory views available during this review; their exact implementations must be inspected at the pinned checkout before changes are made.
