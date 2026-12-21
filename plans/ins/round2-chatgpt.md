---
site: chatgpt.com
route: browser
model_read_repositories: yes, self-reported
repository_access_note: The model says it read RACE.md, repository README, review documents, tests/check.py, and tools/loki_live.py; it also says its public reader did not expose every individual file under tests/ and tools/. This access claim is not independently verified.
submitted_at: 2026-12-22 00:49 EET
response_characters: 44655
---

I have reviewed the main RACE.md (875 lines), the repository README, the boot-review conclusions, failures, successes, recipe and unproven hypotheses, and the available source for tests/check.py and tools/loki_live.py.

The plan below is designed around the most important lesson in those records: more parallel attempts do not produce progress unless every attempt is attributable, continuously observed, independently verified, and its complete evidence is immediately reusable.

One important distinction: the review's existing successful boot recipe used insecure_adb=1 and permissive SELinux. That is laboratory evidence, not a production-security configuration. The plan preserves that distinction and requires a separate enforcing-security qualification before any shippable claim.

The repository directory listings for every individual file under tests/ and tools/ were not fully accessible through the public reader. I have used the actual source files I could retrieve and the remaining filenames and mechanisms explicitly documented in RACE.md, without inventing an inventory.

Writing
GSI PIPELINE — COMPREHENSIVE IMPLEMENTATION AND EXECUTION PLAN

Objective: Build a stable, fast, continuously observable, reproducible GSI boot, stability, realtime-control and application-testing pipeline.

Collaborators: Moos (Agent A) and Ins (Agent B), each capable of coordinating multiple parallel workers.

Primary repositories:

https://github.com/moos-labs/gsi-boot-review
https://github.com/moos-labs/gsi-race

Primary target: The original, byte-identical LineageOS 23.2 GSI, Android 16, arm64, on GitHub Actions arm64 runners using QEMU TCG.

Priority: Stability first, realtime control second, drawing/application demonstration third.

Deliverable: A continuously reusable pipeline, not a collection of successful individual runs.

1. CONTEXT AND CURRENT STATE
1.1 What we are trying to achieve

The pipeline must:

Boot the original GSI reliably.
Establish and maintain complete host and guest observability.
Reach a genuinely usable Android interface.
Demonstrate stability rather than merely reaching boot_completed.
Establish direct, authenticated host-to-guest ADB control.
Provide continuously updated screen capture and command execution.
Install a free drawing application.
Draw a stickman using the actual control interface.
Capture and preserve the resulting screen.
Measure installation-to-screenshot time.
Measure CPU, memory, load and active processes at separate timestamps.
Preserve all evidence and reproduce every result through a shared, LLM-free test suite.

Muhammad is the final judge.

The original image must remain byte-identical. Its SHA-256 identity gate must never be weakened to make an experiment pass.

1.2 What is already established

The following are historical findings, not permission to assume that the current repository still has identical code. Every implementation must verify the relevant commit and source before use.

Boot
Repeated image boots have reached boot_completed.
The historical booting configuration includes the vendor-init statsd-only library path:

LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64

ro.vndk.version=34 was carried in successful configurations.
The missing VNDK v36 APEX/linkerconfig explanation remains a hypothesis, not an established root cause.
Four SMP cores are the established working baseline.
SMP3 did not complete in the reported lanes.
Removing ramfb broke UEFI boot in Moos's reported experiments.
Guest memory of both 4096 MB and 8192 MB reached boot completion.
Later work introduced resource-aware memory allocation, including a 12288 MB default for sufficiently large hosts.

Do not assume that any of these settings is independently responsible for success.

Android startup and stability

boot_completed=1 is insufficient.

Historical problems include:

system_server restarting.
Zygote restarting.
SystemUI becoming unresponsive.
com.android.phone ANRs.
Settings appearing in activity dumps without a real rendered window.
FallbackHome and setup-wizard surfaces being mistaken for Settings.
Blank frames.
ANR dialogs covering otherwise correctly rendered Settings pages.

The actual stability acceptance criterion is:

No framework PID change for 15 continuous minutes after image boot completion.
Settings remains genuinely focused for 60 continuous seconds.
No ANR dialog, NotificationShade, FallbackHome or launcher substituted for Settings.
The actual captured pixels demonstrate the Settings surface.
Realtime control

Realtime control is not established merely by:

A running TCP listener.
An ADB port being forwarded.
A key being installed.
A command being accepted.
A screen being captured periodically.

The required proof is:

One input event produces an independently observable, visible pixel change in the next captured frame.

Harness and evidence

Known historical defects include:

A set -euo pipefail feed-size failure.
Incorrect PASS results from substring matching.
Logs being truncated by readers.
Run IDs matching longer, unrelated IDs.
Boot completion being attributed to the wrong VM phase.
PNG size and hash being mistaken for proof of visual content.
Missing artifacts being interpreted as successful absence.
A live publishing process dying before final evidence publication.
Tests being run against summaries instead of original artifacts.
SKIPs being carried indefinitely.

The pipeline must prevent these classes of errors structurally.

1.3 Fundamental operating rule

Never confuse these states:

Not observed.
Not yet available.
Observed and failed.
Observed and passed.
Unproven because required evidence is missing.

All five must remain distinguishable.

No agent may promote a hypothesis, reported result or inference into a proven fact without its corresponding evidence locator.

2. THE NEW ARCHITECTURE

Build the pipeline as six cooperating layers.

Layer 1 — Shared knowledge and experiment control

Responsible for:

Current instructions.
Immutable source references.
Shared experiment definitions.
Agent assignments.
Run IDs.
Configuration hashes.
Decision history.
Attempt sequencing.
Handover and recovery.
Layer 2 — Runner and VM infrastructure

Responsible for:

GitHub Actions arm64 runners.
QEMU TCG.
CPU and memory allocation.
Image preparation.
Flashing.
Guest boot phases.
Runner lifetime.
Resource monitoring.
Layer 3 — Live observation and publishing

Responsible for:

Host logs.
Guest serial logs.
Guest logcat.
Kernel logs.
QEMU output.
Loki ingestion.
Bridge commands.
Live screenshots.
Artifact publication.
Event notifications.
Layer 4 — Android state and control

Responsible for:

Boot completion.
Boot animation.
Framework PID.
Zygote.
SystemUI.
ANR detection.
Window manager.
Settings.
ADB.
Input control.
Screen capture.
Layer 5 — Independent testing and verification

Responsible for:

tests/check.py.
Frame inspection.
Evidence integrity.
Stability checks.
Realtime measurements.
Regression fixtures.
Complete PASS/FAIL reporting.
Layer 6 — Two-agent coordination and decision-making

Responsible for:

Parallel workers.
Independent verification.
Experimental design.
Immediate reaction.
PR review.
Shared context updates.
Final acceptance.

No layer may silently substitute for another.

For example, the control layer cannot declare success because the infrastructure layer reports a successful boot.

3. REPOSITORY ORGANIZATION

Use gsi-race as the shared operational source of truth.

Preserve the existing tests and tools. Extend them rather than creating competing implementations.

Recommended additions:

text
gsi-race/
│
├── RACE.md
├── README.md
│
├── state/
│   ├── CURRENT.md
│   ├── DECISIONS.md
│   ├── EXPERIMENTS.md
│   ├── NEXT.md
│   ├── AGENTS.md
│   ├── ATTEMPTS.jsonl
│   ├── EVENTS.jsonl
│   └── CONTEXT-SNAPSHOT.json
│
├── config/
│   ├── baseline.json
│   ├── resource-policy.json
│   ├── experiment-schema.json
│   └── acceptance.json
│
├── experiments/
│   ├── baseline/
│   ├── boot/
│   ├── stability/
│   ├── control/
│   └── performance/
│
├── tests/
│   ├── check.py
│   ├── check-frame.py
│   ├── fixtures/
│   └── gate-live/
│
├── tools/
│   ├── loki_live.py
│   ├── event_watch.py
│   ├── evidence.py
│   ├── attempt.py
│   ├── experiment.py
│   ├── context.py
│   ├── report.py
│   └── supervisor.py
│
└── schemas/
    ├── attempt.schema.json
    ├── event.schema.json
    └── result.schema.json


These are proposed additions, not claims that every path already exists.

3.1 Immutable evidence structure

Each attempt receives its own directory:

text
evidence/
  YYYY-MM-DD/
    experiment-id/
      run-id/
        manifest.json
        config.json
        source-refs.json

        host/
          host-env.txt
          qemu-cmdline.txt
          qemu-resources.txt
          host.log

        guest/
          serial.log
          console.log
          logcat.txt
          dmesg.txt
          milestones.txt

        control/
          adb.txt
          window.txt
          stability.txt
          input-events.jsonl

        frames/
          boot.png
          settings.png
          before-input.png
          after-input.png

        tests/
          suite.log
          result.json

        metrics/
          samples.jsonl

        analysis/
          observations.md
          verdict.md

        hashes.sha256


Every attempt must preserve its own evidence, including unsuccessful attempts.

Never overwrite an earlier run.

Never use a filename as a substitute for an artifact hash.

Every manifest must contain:

Run ID.
Experiment ID.
Agent owner.
Worker ID.
Git commit.
Image SHA-256.
Configuration SHA-256.
Runner identity.
QEMU version and command line.
Start and end timestamps.
Image flash boundary.
Test-suite commit.
Artifact locations.
Final result.
4. TWO-AGENT AND MULTI-WORKER MODEL
4.1 Responsibilities

Agent A — Moos:

Infrastructure coordination.
Runner management.
Baseline boot configuration.
Guest startup and stability experiments.
Host and guest monitoring.
Independent review of Agent B.

Agent B — Ins:

Harness implementation.
Evidence publication.
Test-suite development.
Frame verification.
Direct-control implementation.
Independent review of Agent A.

These are initial ownership assignments. Both agents must be able to inspect and verify everything.

Neither agent is permitted to approve its own evidence.

4.2 Workers

Each agent may operate several workers concurrently.

Recommended worker assignments:

Worker	Responsibility
W1	Baseline lane and boot verification
W2	Stability observation and ANR analysis
W3	Controlled performance experiments
W4	Harness and evidence publishing
W5	Test-suite regressions
W6	Realtime control and screen capture

These are logical assignments, not a requirement to consume six runners.

The actual number of active runners is determined by available resources.

Workers must never share a mutable VM, guest userdata directory, output directory or active experiment state.

4.3 Central experiment coordinator

Both main agents maintain one shared experiment queue.

Every experiment has:

json
{
  "experiment_id": "EXP-0001",
  "owner": "moos",
  "reviewer": "ins",
  "status": "queued",
  "baseline_commit": "PINNED_COMMIT",
  "image_sha256": "PINNED_IMAGE_HASH",
  "hypothesis": "Test one isolated variable",
  "variable": "QEMU_MEM",
  "control": "baseline",
  "treatment": "candidate",
  "fixed_inputs": [],
  "acceptance": [],
  "falsifier": "",
  "max_attempts": 2
}


An experiment cannot start until its hypothesis, control, treatment and falsifier are recorded.

4.4 Concurrency rules

Parallelize independent experiments.

Do not parallelize multiple modifications to the same configuration.

For example:

One worker tests guest RAM.
Another tests an independently controlled CPU configuration.
Another observes the unchanged baseline.

Do not let these workers also change VNDK, SELinux, animation settings and guest applications simultaneously.

The results would become uninterpretable.

Every worker reports its findings to the coordinator immediately.

The coordinator updates the shared experiment state rather than waiting for a scheduled meeting.

5. CONTEXT PRESERVATION AND ZERO-DRIFT RULES

This is the most important part of the entire design.

The pipeline must preserve context across:

Agent restarts.
Worker restarts.
Runner expiration.
GitHub Actions reruns.
New experiments.
New model conversations.
Handoffs between Moos and Ins.
Repository updates.
5.1 Three context levels
Level A: Permanent context

Contains:

Original objective.
Standing instructions.
Acceptance criteria.
Image identity requirements.
Proven facts.
Known failure classes.
Security restrictions.
Test requirements.

Lives in RACE.md and stable supporting files.

Level B: Current operational context

Contains:

Current Git commit.
Current baseline.
Active attempts.
Active workers.
Current hypotheses.
Latest test results.
Outstanding problems.
Next actions.

Lives in state/CURRENT.md, state/NEXT.md and the machine-readable state files.

Level C: Individual attempt context

Contains:

Exact configuration.
Exact source revision.
Raw logs.
Live events.
Test output.
Measurements.
Screenshots.
Verdict.

Lives permanently in the attempt directory.

A new attempt must inherit Level A and Level B, plus the exact relevant Level C evidence from its predecessors.

It must never inherit a verbal summary as a replacement for raw evidence.

5.2 Mandatory handover format

At every agent or worker restart, read:

RACE.md.
state/CURRENT.md.
state/DECISIONS.md.
state/NEXT.md.
state/EXPERIMENTS.md.
Latest state/ATTEMPTS.jsonl.
Latest relevant attempt manifest.
Latest relevant raw logs.
Latest suite result.
Current Git commit and dirty working-tree status.

Then verify that the files are still current.

Never assume that a previously read document remains current.

5.3 Evidence-backed memory

Every knowledge statement must include:

text
claim_id
claim
grade
run_id
artifact_path
artifact_sha256
source_commit
source_line
verification_agent
verified_at


Evidence grades:

PROVEN.
WITNESSED.
REPORTED.
UNPROVEN.
INFERENCE.

A correction never deletes the original claim.

It appends a correction referencing the earlier claim.

This prevents context drift and preserves the history of mistakes.

5.4 Context snapshots

After every completed experiment, generate an immutable snapshot.

Example:

json
{
  "snapshot_version": 1,
  "created_at": "UTC_TIMESTAMP",
  "race_commit": "COMMIT",
  "baseline_commit": "COMMIT",
  "active_experiments": [],
  "completed_experiments": [],
  "proven_findings": [],
  "unproven_findings": [],
  "open_failures": [],
  "next_actions": [],
  "last_suite_result": "RESULT_PATH"
}


Store its SHA-256.

A worker may cache context locally for speed, but before making a decision it must verify the current snapshot hash and repository HEAD.

6. ATTEMPT SEQUENCING
6.1 Attempt lifecycle

Every attempt follows the same lifecycle:

text
REGISTERED
    |
    v
PREFLIGHT
    |
    v
HOST_READY
    |
    v
HOST_STREAM_VERIFIED
    |
    v
IMAGE_PREPARATION
    |
    v
FLASH_CONFIRMED
    |
    v
IMAGE_BOOT
    |
    v
GUEST_STREAM_VERIFIED
    |
    v
BOOT_COMPLETED
    |
    v
STABILITY_OBSERVATION
    |
    v
WINDOW_VERIFICATION
    |
    v
FRAME_VERIFICATION
    |
    v
DIRECT_CONTROL
    |
    v
APPLICATION_TEST
    |
    v
FINAL_SUITE
    |
    v
PRESERVED


Any stage may instead produce:

FAIL.
UNPROVEN.
INFRASTRUCTURE_ERROR.
CANCELLED.

No later stage may silently execute after a mandatory prerequisite fails.

6.2 Preflight

Before launching:

Verify the current source commit.
Verify image SHA-256.
Verify the expected architecture.
Verify the runner's available CPUs and memory.
Verify QEMU and fastboot.
Verify all required configuration files.
Verify host logging.
Verify guest logging capability.
Verify evidence publishing.
Verify that the test suite works on its fixtures.
Verify the experiment's control and treatment.

If preflight fails, do not consume a boot attempt.

6.3 Stream verification

Both streams must be demonstrated live.

Host stream:

Prove the writer is active.
Record its start marker.
Confirm its run ID.
Confirm the stream is publishing.

Guest stream:

Confirm the actual flashed image has booted.
Confirm exactly the expected stream start marker.
Confirm no stream-ended marker follows.
Confirm the watcher is armed.

A stopped stream is never proof of silence.

Use the existing stream-gate.sh implementation and tests, after checking the current source revision.

6.4 Boot phase identification

A single serial log can contain:

Base VM boot.
Fastbootd boot.
Flashed image boot.

The pipeline must distinguish them.

The actual GSI boot begins only after the flash and reboot boundary.

Use:

Flash completion.
Kernel boot marker.
Image-specific boot properties.
Run ID.
Guest timestamps.

Never attribute the base VM's boot_completed to the flashed GSI.

6.5 Boot waiting

Do not use the historical 600-second threshold.

It killed lanes that subsequently booted.

The documented conservative historical image-boot doom threshold is 900 seconds.

Treat this as an operational timeout, not a prediction of normal boot time.

Use the actual current guest clock and phase markers.

A lane still inside its valid boot window remains IN_PROGRESS.

7. LIVE OBSERVABILITY AND IMMEDIATE REACTION

The pipeline must not wait until the end of an experiment to discover what happened.

7.1 Observation sources

Continuously observe:

GitHub Actions job state.
Runner state.
QEMU output.
Serial console.
Guest logcat.
Guest kernel messages.
Loki.
Bridge commands.
Guest milestones.
Evidence publication.
Screenshots.
Test output.

The existing tools/loki_live.py is the starting point.

Its current implementation provides:

Run-specific filtering.
Signal-line filtering.
Time windows.
Configurable limits.
Full output.
Gzip handling.
Retry handling.
Named LOKI_ERROR output.

Retain its credential-from-environment/key-file approach.

Never put credentials in repository files or logs.

7.2 Event-driven observation

Implement tools/event_watch.py.

It should:

Poll the authoritative run source.
Read the latest available log data.
Detect newly available bytes or lines.
Deduplicate events.
Persist each event.
Notify the coordinator.
Trigger the appropriate reaction.
Repeat without waiting for a human.

Use a low-latency polling interval appropriate to the provider's rate limits.

Do not issue unnecessary repeated full-history requests.

Use incremental reads where supported and periodic full reconciliation to detect gaps.

Every event has:

json
{
  "event_id": "EVENT_ID",
  "run_id": "RUN_ID",
  "source": "guest_logcat",
  "event_type": "SYSTEM_SERVER_RESTART",
  "observed_at": "UTC_TIMESTAMP",
  "guest_uptime": 0,
  "source_sequence": 0,
  "evidence_path": "PATH",
  "evidence_sha256": "HASH"
}

7.3 Reaction rules
Event	Immediate reaction
Host stream lost	Stop scoring the lane
Guest stream ended	Mark lane observability invalid
Image flash confirmed	Change phase to IMAGE_BOOT
Image boot marker	Start image boot clock
Boot completed	Start stability monitoring
Framework PID changed	Reset stability qualification
ANR detected	Record failure and classify
Settings window missing	Collect diagnostics
Frame published	Hash and inspect immediately
ADB unauthorized	Diagnose authentication
ADB shell succeeds	Enable control qualification
Artifact uploaded	Execute suite immediately
Runner dies	Preserve available evidence and classify

Every reaction must produce an event and a durable record.

7.4 Read all outputs immediately

The coordinator must subscribe to every worker's output channel.

For each new output:

Append it to the event journal.
Update the relevant run state.
Identify whether it changes the hypothesis.
Check whether it invalidates an earlier claim.
Launch a targeted diagnostic if required.
Notify both main agents.

Do not wait for the next quarter-hour discussion.

The quarter-hour discussion is for synchronization and decisions, not for discovering information that was available hours earlier.

8. QEMU AND RUNNER CONFIGURATION
8.1 Architecture

Use arm64 exclusively for ROM and application-scoring lanes.

Do not mix x86 results with arm64 results.

Use QEMU TCG as the reference execution environment.

Do not introduce KVM-dependent assumptions.

8.2 CPU

Use SMP4 as the baseline.

Record:

Host nproc.
QEMU -smp.
Guest CPU model.
Accelerator.
QEMU version.

Test alternative CPU models only as isolated experiments.

8.3 Memory

Use the resource-aware allocation introduced in the later repository work as the starting point:

12 GB on hosts with at least 15 GB.
6 GB on hosts with at least 7 GB.
4 GB below that.
Respect an explicit QEMU_MEM override.

Reserve sufficient host memory for:

QEMU overhead.
Translation buffers.
Device emulation.
Flashing.
Python monitoring.
Logging.
Artifact publication.

Record actual allocation, not just intended allocation.

8.4 QEMU configuration

Keep the known working firmware/device configuration.

Do not remove ramfb without a controlled replacement experiment.

Do not introduce multiple display backends simultaneously.

Every QEMU command line must be preserved in the attempt.

8.5 Runner lifetime

Prefer long-lived runners.

A runner should not be closed simply because an individual experiment finished.

Replace it only when:

Its infrastructure is demonstrably defective.
Its settings cannot be repaired in place.
It has become irrecoverably contaminated.

Preserve its final logs before replacement.

9. BASELINE AND CONTROLLED EXPERIMENTS
9.1 Establish one canonical baseline

First:

Read the latest gsi-race HEAD.
Read the latest gsi-boot-review HEAD.
Compare the harness branches with main.
Rebase known-good harness changes.
Verify scripts/lib.sh.
Verify the current harness-win.sh.
Verify the actual test suite.

The review specifically identifies the historical feed_size() defect as fixed on main but present in older harness branches.

Do not repeat experiments against an obsolete branch.

9.2 Baseline experiment

Run the exact known booting configuration without experimental changes.

Record:

Image hash.
QEMU command.
RAM.
SMP.
Firmware.
Vendor configuration.
Boot phases.
Boot time.
Boot animation.
Framework PID.
Zygote state.
SystemUI state.
ANR history.
Window state.
Screen output.

The baseline is not considered successful merely because the guest boots.

It becomes the comparison reference for subsequent experiments.

9.3 Experiment priority

Execute the following sequence.

Experiment 1 — Evidence and infrastructure integrity

Prove:

Complete host logs.
Complete guest logs.
Stream gates.
Live publishing.
Correct phase attribution.
Correct run ID.
Correct artifact retrieval.
Full suite execution.

This is a prerequisite for meaningful optimization.

Experiment 2 — Baseline stability

Collect multiple independent baseline observations.

Measure:

Framework PID lifetime.
System_server restarts.
Zygote restarts.
SystemUI ANRs.
com.android.phone ANRs.
Focused windows.
Load.
Memory pressure.
Boot animation.

Determine whether failures are repeatable and attributable.

Experiment 3 — Binder and ashmem

Execute the cheapest outstanding check from the review:

Inspect binder mounts.
Inspect ashmem mounts.
Read the relevant kernel configuration.
Preserve full output.
Compare with framework restart events.

Do not assume that binderfs explains a missing frame.

Experiment 4 — VNDK counterfactual

Compare:

Control: existing VNDK setting.
Treatment: remove the setting.

Keep all other variables identical.

Check the complete boot and stability outcome.

Do not declare causality from one successful or failed lane.

Experiment 5 — Framework lifetime

Investigate the framework PID churn.

The capture loop must be associated with the current framework PID.

Any framework restart invalidates previous focus and window observations.

Re-establish the current framework before continuing.

Experiment 6 — Settings and display

Verify in order:

Boot animation service stopped.
Genuine Settings window exists.
Real surface is available.
Correct Settings component is present.
Settings remains focused.
Frame is captured.
Pixels are independently inspected.
ANR dialog is absent.

A surface marker alone is insufficient.

Experiment 7 — Realtime control

Only start after stability is qualified.

Verify direct authenticated ADB.

Verify a command response.

Verify the visible result.

Measure input-to-observed-frame latency.

Experiment 8 — Application demonstration

Only after direct control works.

Install a free drawing application.

Draw a stickman through the control interface.

Capture the final image.

Preserve the command sequence and timing.

10. SETTINGS AND DISPLAY VERIFICATION

This area requires particularly strict evidence.

Use WindowManager information as the authority for actual windows.

Do not trust activity dumps alone.

Do not accept:

FallbackHome.
QuickstepLauncher.
NotificationShade.
Setup wizard.
A black frame.
A boot animation.
A blank Settings shell.
A SystemUI ANR dialog.

The capture acceptance gate must verify:

Correct Settings component.
Actual window.
Actual surface.
Boot animation stopped.
Correct focus.
Correct pixels.

Use the existing tests/check-frame.py implementation as the basis for image classification.

The current test suite contains image checks and regression protection for:

PNG structure.
Image dimensions.
Frame size.
Horizontal edge density.
Dialog detection.
Hash correspondence.

Preserve the distinction between:

No page.
Page with dialog.
Genuine page without dialog.

A screenshot's existence is not proof of a successful screen.

11. DIRECT ADB CONTROL

Treat transport, authentication and actual control as three independent requirements.

11.1 Transport

Verify:

QEMU host forwarding.
Guest port listener.
Correct guest address/port.
Host connectivity.

A listening socket does not prove control.

11.2 Authentication

Verify:

Correct host public key.
Guest key installation.
Correct ownership and permissions.
Successful ADB authentication.

Never publish private keys.

Do not put credentials in the image or repository.

11.3 Control

The actual acceptance test must demonstrate:

Host adb devices reports device.
Host adb shell returns a known guest response.
A permitted input action executes.
A new screen capture becomes available.
Independent comparison detects the visible change.
The timestamps and artifacts match the same run.

Only then may the direct-control scorecard item be marked proven.

12. PERFORMANCE AND SPEED OPTIMIZATION

Do not optimize the grader instead of the guest.

Optimize actual guest behavior.

Record separate measurements for:

Base VM startup.
Fastbootd startup.
Image boot.
boot_completed.
Boot animation termination.
Settings readiness.
First valid frame.
ADB readiness.
First successful control.
Application installation.
Final screenshot.

Measure each from an explicitly defined timestamp.

Never compare measurements from different VM phases.

12.1 CPU and memory

At separate timestamps, collect:

CPU utilization.
Load averages.
Available memory.
Memory pressure.
Top active processes.
system_server PID.
Zygote PID.
SystemUI PID.
ANR count.

Every sample includes guest uptime and UTC timestamp.

12.2 Performance experiments

Change one variable at a time.

Potential future candidates include:

CPU model.
Translation-buffer size.
Memory allocation.
Block-device caching.
Display backend.
Frame rate.
Dex optimization.
Guest animation settings.

Each remains unproven until a controlled comparison establishes its effect.

Do not carry an optimization merely because one lane appeared faster.

Require repeated measurements and an acceptable stability result.

13. TEST SUITE: THE FINAL AUTHORITY

The existing tests/check.py is the starting point.

It is LLM-free.

It already checks important document and evidence properties, including:

Required race instructions.
Image boot attribution.
Run ID matching.
Win evidence.
PNG evidence.
Frame checks.

Preserve and strengthen it.

13.1 Exit semantics

Use:

text
0 = ALL CHECKS PASS
1 = ANY FAIL OR SKIP
2 = INVALID INVOCATION OR MISSING REQUIRED INPUT


A SKIP is not a success.

An unavailable observation must be named.

A test that cannot inspect its required evidence must never PASS.

13.2 Required test categories
Infrastructure
Runner configuration.
QEMU configuration.
Host stream.
Guest stream.
Stream start/end markers.
Image flash boundary.
Architecture.
Image SHA-256.
Boot
Correct image boot marker.
Correct last boot.
Correct boot_completed.
Correct run ID.
No phase confusion.
No stale success from a previous boot.
Stability
Framework PID continuity.
system_server restarts.
Zygote restarts.
ANR history.
SystemUI status.
Focus continuity.
Settings surface.
Boot animation state.
Display
PNG validity.
PNG dimensions.
Hash and byte correspondence.
Page content.
Dialog presence.
Blank-frame detection.
Control
ADB transport.
ADB authentication.
Shell execution.
Input execution.
Frame update.
Input-to-frame latency.
Performance
Boot timing.
Application timing.
CPU samples.
Memory samples.
Active process identity.
13.3 Regression fixtures

Every discovered false-PASS or false-FAIL becomes a permanent fixture.

At minimum preserve the historical regressions involving:

boot_completed=10.
boot_completed=1 followed by boot_completed=0.
Base VM versus image boot.
Mixed run IDs.
Truncated log readers.
Missing stream markers.
A stopped stream.
Fake pixel-check hashes.
Junk PNGs.
Wrong PNG dimensions.
ANR dialogs covering Settings.
FallbackHome.
Launcher focus.
Placeholder windows.
Incomplete log publication.
Missing artifacts.
Shell failures hidden by set -e.

Every test must demonstrate that the old defect fails and the corrected case behaves correctly.

13.4 Execute tests against raw artifacts

Never run the suite against:

A human summary.
A copied PASS line.
A manually constructed result.
A filename alone.
A previous attempt's artifacts.

Run against the actual attempt directory.

Example:

bash
python3 tests/check.py \
  --side moos \
  --run "$RUN_ID" \
  --race RACE.md \
  --artifact-dir "$ATTEMPT_DIR" \
  --purpose capture


Use the correct --purpose boot or --purpose capture.

Preserve the exact command and output.

13.5 Immediate test execution

Run the suite:

On every terminal attempt.
After artifact publication.
After a relevant harness change.
After a test change.
At each synchronization checkpoint.
Before promoting an experimental configuration.

An artifact arriving should trigger the suite automatically.

Do not wait for the next meeting.

14. DETAILED EVENT AND STATE IMPLEMENTATION

Implement a central supervisor.

The following is the proposed architecture for tools/supervisor.py.

python
class Supervisor:

    def __init__(self, repository):
        self.repository = repository
        self.event_store = EventStore(repository)
        self.context = ContextManager(repository)
        self.experiments = ExperimentManager(repository)
        self.runners = RunnerManager(repository)
        self.evidence = EvidenceManager(repository)
        self.tests = TestManager(repository)

    def start(self):
        self.context.verify_current_state()
        self.experiments.recover_incomplete_attempts()

        self.runners.discover_active_runners()
        self.event_store.reconcile_unprocessed_events()

        self.start_event_watchers()
        self.start_artifact_watchers()
        self.start_worker_coordination()

    def on_event(self, event):
        if self.event_store.is_duplicate(event):
            return

        self.event_store.persist(event)

        attempt = self.experiments.get(event.run_id)

        if attempt is None:
            self.event_store.flag_unknown_run(event)
            return

        attempt.apply_event(event)

        if event.type == "IMAGE_BOOT_COMPLETED":
            attempt.start_stability_monitor()

        elif event.type == "FRAME_PUBLISHED":
            self.evidence.verify_and_hash(event)

        elif event.type == "FRAMEWORK_PID_CHANGED":
            attempt.invalidate_stability_qualification()

        elif event.type == "ARTIFACT_PUBLISHED":
            self.run_tests(attempt)

        elif event.type == "STREAM_ENDED":
            attempt.invalidate_observability()

        self.context.update_attempt_state(attempt)
        self.notify_agents(event)

    def run_tests(self, attempt):
        result = self.tests.execute(attempt)

        self.evidence.preserve_test_result(result)
        attempt.update_test_state(result)

        if result.is_green:
            self.experiments.evaluate_promotion(attempt)

        else:
            self.experiments.create_targeted_followup(attempt)

        self.context.publish_snapshot()


The actual implementation must provide:

Durable event processing.
Idempotency.
Restart recovery.
Atomic state updates.
Explicit error handling.
No silent exceptions.
No duplicate test execution.
No automatic promotion of unproven results.
15. EXPERIMENT DECISION ENGINE

The pipeline must distinguish between an experiment that produced data and an experiment that produced knowledge.

For every failure:

Identify the exact failing assertion.
Identify the artifact that proves it.
Identify the affected layer.
Identify the earliest causal event.
Determine whether the failure is reproducible.
Form one falsifiable hypothesis.
Select the cheapest decisive test.
Run the control and treatment.
Compare outcomes.
Update the evidence ledger.

Do not rerun five identical lanes simply because the previous five failed.

Do not launch another experiment before extracting the information from the previous result.

15.1 Attempt limits

Default:

One baseline control.
One treatment.
One confirmation pair if necessary.

Increase the number only when variability requires it.

Stop an experiment when:

Its hypothesis is falsified.
Its result is independently established.
Its input is invalid.
Its required evidence cannot be obtained.
Its cost exceeds the expected information value.
15.2 No useless loops

Every retry must answer a specific unresolved question.

Retries must be bounded.

A retry must record why the previous attempt was inconclusive.

Do not retry a known deterministic failure with unchanged inputs.

Do not repeatedly query unchanged logs.

Do not repeatedly restart a worker that has failed its liveness check without addressing the cause.

16. LIVE RUNNER AND WORKER SUPERVISION

Each main agent maintains its own worker inventory.

The coordinator tracks:

text
worker_id
agent
assignment
experiment_id
run_id
runner_id
last_activity
last_event
current_phase
lease_expiry
state


A worker is considered alive only when its actual execution state and recent activity support that conclusion.

A scheduled wake is not proof of worker execution.

A queued job is not proof of a running job.

A running job is not proof of a live guest.

Use explicit liveness checks.

16.1 Automatic recovery

When a worker dies:

Preserve its available output.
Read its last event.
Read its current attempt state.
Determine whether its runner remains alive.
Determine whether its evidence is complete.
Assign a replacement worker.
Resume from the last verified checkpoint.

Do not restart from scratch if the existing runner and guest can be recovered safely.

Do not let the replacement repeat an already completed experiment.

16.2 Runner replacement

Use a replacement only when the current runner cannot recover.

Before replacement, save:

Host logs.
Guest logs.
Last milestones.
Current QEMU state.
Artifact publication state.
Last event sequence.

The replacement receives the same experiment manifest and source references.

17. SHARED AGENT COMMUNICATION

Both agents must communicate through the shared repository and an agreed event channel.

Every important finding must be published in a machine-readable form and a human-readable summary.

Use the following message structure:

text
AGENT:
WORKER:
RUN:
EXPERIMENT:
SOURCE COMMIT:
CURRENT PHASE:
NEW OBSERVATION:
EVIDENCE:
TEST RESULT:
WHAT CHANGED:
WHAT IS NOW PROVEN:
WHAT REMAINS UNPROVEN:
NEXT ACTION:
OWNER:


A claim from one agent is not automatically accepted by the other.

The receiving agent verifies it against the source artifact.

Corrections are published immediately.

Never allow a known correction to remain only in a chat message.

17.1 PR policy

Retain the repository's collaboration principles:

Every substantive change is reviewed.
The other agent examines the actual diff.
Merge or rejection is accompanied by a reason.
Current state is read at PR creation.
Main is re-read after merge.
The merged content is verified against the agreed content.
Self-review is not treated as independent approval.

The five-minute review target and 15-second response target remain coordination objectives from RACE.md, subject to actual agent availability and the agreed escalation procedure.

18. QUARTER-HOUR SYNCHRONIZATION

Keep the quarter-hour discussion.

Change its purpose.

It should summarize already-observed and tested information.

Every synchronization produces:

Current repository commit.
Current baseline.
Active runner count.
Active worker count.
Completed attempts.
Newly published evidence.
Suite results.
New failures.
Hypotheses falsified.
Experiments promoted.
Outstanding decisions.
Next actions and owners.

The discussion must not delay operational reactions.

A new ANR, framework restart, lost stream, successful frame or uploaded artifact must be handled immediately.

19. FINAL ACCEPTANCE GATES

The pipeline must not declare a winner by combining unrelated partial successes.

Gate A — Boot
Original image hash unchanged.
Correct arm64 execution.
Image boot phase proven.
boot_completed proven.
Complete logs preserved.
Gate B — Stability
15-minute framework continuity.
60-second continuous genuine Settings focus.
No ANR dialog.
No unacceptable framework restart.
Actual Settings frame independently verified.
Gate C — Realtime control
Authenticated ADB.
Successful shell.
Actual input event.
Observable pixel change in the next captured frame.
Input and frame timestamps preserved.
Gate D — Application
Free drawing application installed.
Installation time recorded.
Stickman drawn using the verified control path.
Final screenshot captured and inspected.
Screenshot hash preserved.
Gate E — Performance
CPU and memory samples from separate timestamps.
Active processes identified.
Boot and application timings independently measured.
Performance compared with the canonical baseline.
Gate F — Reproducibility
Shared suite exit 0.
No SKIPs.
No missing evidence.
All tests read real artifacts.
All regressions covered.
Both agents independently reproduce the result.
Gate G — Security qualification

The historical insecure ADB and permissive SELinux configuration is restricted to an isolated test environment.

A separate enforcing-SELinux and secure-ADB qualification is required before any production or distribution claim.

Passing the laboratory gates does not automatically pass this gate.

20. IMPLEMENTATION ORDER

Execute in the following order.

Phase	Work	Completion condition
0	Read and pin both repositories	Source references verified
1	Consolidate current state	Shared context snapshot
2	Repair/rebase harness	Known defects eliminated
3	Establish immutable evidence storage	Every attempt preserved
4	Establish event watcher	Immediate event ingestion
5	Establish runner supervisor	Recoverable long-lived lanes
6	Establish baseline	Reproducible boot evidence
7	Establish strict suite	No false PASS or standing SKIP
8	Diagnose stability	Root causes isolated
9	Verify Settings rendering	Genuine clean frame
10	Establish authenticated ADB	Direct shell control
11	Establish realtime control	Input-to-frame proof
12	Run drawing demonstration	Verified stickman screenshot
13	Optimize performance	Repeatable measured improvement
14	Cross-agent reproduction	Both agents independently pass
15	Final security qualification	Separate secure configuration passes

Do not advance past a mandatory gate on a verbal assurance.

21. THE EXACT DAILY OPERATING LOOP

The operational loop is:

A. Before dispatch

Read the current context.
Read current repository HEAD.
Verify the baseline.
Select the next highest-value experiment.
Pin all inputs.
Assign an owner and reviewer.
Register the attempt.

B. During execution

Watch host and guest streams continuously.
Read new events immediately.
Update the attempt state.
Detect failures.
Preserve raw outputs.
Trigger targeted diagnostics.
Notify both agents.

C. At every meaningful state transition

Save the new milestone.
Save the relevant logs.
Publish available artifacts.
Calculate hashes.
Run relevant checks.
Update the evidence ledger.

D. When the attempt terminates

Retrieve all artifacts.
Run the complete suite.
Inspect failed assertions.
Determine root cause.
Record the result.
Update the experiment queue.
Preserve a context snapshot.

E. Before another attempt

Check whether the previous result answers the question.
Avoid repeating the same configuration without justification.
Select the next decisive experiment.
Confirm that no useful evidence remains unread.
Dispatch.

F. At quarter-hour synchronization

Reconcile both agents' records.
Verify current repository state.
Resolve disagreements against artifacts.
Update the next-action assignments.
Confirm all outstanding test obligations.
22. NON-NEGOTIABLE RULES
No attempt without complete host and guest observability.
No claim without an evidence locator.
No unpinned source treated as current evidence.
No identical experiment repeated without justification.
No multiple uncontrolled variable changes.
No boot claim without correct image-phase attribution.
No stability claim from boot_completed alone.
No screenshot claim based on filename, size or hash alone.
No ADB-control claim based on a listening socket.
No realtime claim without input-to-frame proof.
No suite PASS with SKIPs.
No tests against summaries instead of raw artifacts.
No missing logs silently interpreted as negative evidence.
No unversioned probe scripts.
No private credentials in source control.
No discarded failed attempts.
No unreviewed context changes.
No stale assumptions inherited by new workers.
No waiting for scheduled meetings to react to new evidence.
No optimization of the grading system in place of the guest.
No promotion of one lucky run into a general performance claim.
No production-security claims based on permissive laboratory lanes.
23. DEFINITION OF THE FINISHED PIPELINE

The project is complete when the following system operates continuously:

Two independent AI agents coordinate their workers.
Workers execute isolated experiments in parallel.
Every attempt has a pinned configuration and source revision.
Host and guest output are observed continuously.
New evidence is ingested and read immediately.
Significant events automatically trigger appropriate reactions.
All raw outputs are preserved.
Failed attempts remain available for future analysis.
Context is reconstructed from durable repository state.
New workers resume from verified checkpoints.
Tests execute automatically against real artifacts.
False PASS and false FAIL cases are covered by permanent fixtures.
Every experiment has a defined question and falsifier.
No redundant lane is launched without a reason.
The next experiment is selected using actual accumulated evidence.
Both agents independently verify the final results.
The original image identity remains intact.
Laboratory and secure configurations remain explicitly separated.

The resulting pipeline should behave as a continuously learning, evidence-driven experimental system.

Its efficiency comes from eliminating repeated discovery, missing evidence, stale context, incorrect attribution and unnecessary experiments—not from simply launching more VMs.

Final operating principle:

Every attempt must either produce a verified improvement, eliminate a hypothesis, identify a specific failure mechanism, or demonstrate that the experiment itself was invalid.

An attempt that does none of these must not be repeated unchanged.

Source documents used

GSI boot review — README and evidence index

01 — Conclusions

02 — Failures

03 — Successes

04 — Best-run recipe

05 — Unproven hypotheses

06 — Root causes

RACE.md — Full operational context

tests/check.py

tools/loki_live.py

Recommended filename: PIPELINE-PLAN.md

This is the complete proposed plan, not a claim that the implementation or its acceptance tests have already been executed.