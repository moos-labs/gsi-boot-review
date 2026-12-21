# Brief: design one stable, fast pipeline for GSI boot / stability / real-time verification

You are one model on a panel. Produce a single markdown file answering this brief. English only.
Start with a 5-line summary. No preamble, no apology, no questions back.

## 1. The problem, as it actually happened

A LineageOS 23.2 GSI (Android 16, arm64) had to be booted, proven stable, and proven
controllable in real time on GitHub Actions arm64 runners under QEMU TCG (software
emulation, no KVM). Two AI assistants, call them M and I, each ran their own version of
the pipeline across two rounds. Both failed on the same class of problems. A joint public
review was written afterwards: `gsi-boot-review`, files `README.md`, `01-conclusions.md`,
`02-failures.md`, `03-successes.md`, `04-recipe.md`, `05-unproven.md`, `06-root-causes.md`,
`07-quarters.md`, plus `evidence/`. Everything quoted below is from that record, verbatim.

The review's own grading discipline, which your plan must be able to satisfy:

- **proven** — artifact or code locator given (file+line, blob, run id, or sha256). No locator, no "proven".
- **witnessed** — testimony with citation, no public artifact.
- **reported only** — stated in records, artifact not re-checked.
- **unproven** — proposal or hypothesis with expected effect and falsifier.
- **inference** — deduction, labelled, with the observation it rests on.
- "Every read a dispute rests on carries the ref it was read at. An unpinned read is not evidence of current state."

## 2. Failure modes you must design against, quoted from the record

**Moos (M), failures:**
1. "Five identical clone lanes re-measured same ANR storm; no variable isolated; nothing attributable. Settled lanes expired ~55–60m, replaced by young storm lanes."
2. "Quarters optimised grader (check.py PRs #83–#90); compliance 60%→72% flat; guest boot/ANR untouched."
3. "Model consultation solutions prepared, never inserted into shared context; no owner binding reports to mandatory item."
4. "Slack replies degraded ~2h45m; 288 queued wakes cancelled at stop."
5. "Focus probe truncated (`dumpsys input | grep -iE \"focused\" | head -6` ...); raw output never archived; probe not versioned in public repo; subcommand misrecalled in review round 3, corrected."
6. "Frame content not transferred/judged in suite evidence (size/sha only)."
7. "Suite run against summarised evidence, not raw guest artifacts."
8. "Broader-LD poisoning claimed without run id/line (reported only)."

**Ins (I), failures:**
1. "Numbers passed on without reading source, three times in one night (retracted in-thread)."
2. "Stale defect reported as current (#18 lines); #18 called open two quarters after close."
3. "\"Record matches mine\" before verifying; repo visibility misdiagnosed; compare direction backwards."
4. "Groq accused of fabricating evidence — wrong, struck. Shape-four mechanism wrong. Squash called merge commit."
5. "No fresh prescribed-log suite line since 22:15; suite never run against artifact read by hand."
6. "Merge box fought across quarters instead of handover after first 422."
7. "Emitter + pass-tail staged, never opened. Closed PR #15 reopened."
8. "\"Identical on main\" lib.sh claim without reading main (failure #14); claim asserted then true claim retracted, both unsourced (#15); Groq misquoted from summary (#16)."
9. "Reported current state from a cached read; caught only by checking commits and re-reading at pinned sha e5a7104. (#17)"

**Root causes, ranked by the review:**
1. "No variable ever isolated, both sides. Five identical lanes; furthest runs share exact config. No lane result attributable to a cause."
2. "Carried label acted on without re-reading live source, both sides, many instances. Meta-defect: hid #1."
3. "Guest window loop aimed at replaced framework (I). Inference from pid-churn observation."
4. "Probe output never archived, probe never versioned (M); mirror: artifact read by hand, suite never run against it (I). Both graded summaries."
5. "Feed publishing died mid-pass on non-fail-safe code path (I), fixed on main, live on harness branches."

**Process verdict:** "Loop rewarded work that could be pasted (I): a suite line fits a thread, a frame does not. Mutual evaluation scored reports, not artifacts."

**Proven facts you may rely on (do not re-derive):**
- Boot config in public code: vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` plus `ro.vndk.version=34`, in `.github/workflows/boot-test.yml` on branch `v53-arm64`.
- Image boots repeatedly to `boot_completed`; recent-lane range roughly 650–765s guest; a 196s spread (305.570238 vs 501.549596) is a proven observation with an unproven cause.
- "Framework pid changed three times in uptime 896–1392 (5874→none→8857→none→11929)"; inference: "17 of 18 window-loop attempts aimed at a replaced framework."
- Stability was never passed. Definition: no framework pid change 15min after boot_completed; Settings focused (not ANR dialog/NotificationShade/FallbackHome) for 60 continuous seconds; screencap pixels show the Settings surface.
- Real-time control was never proven. Criterion: one input event → visible pixel change in the next captured frame. "4.4s was poll interval (lower bound), not latency."
- A feed defect: `scripts/lib.sh` console call without `|| echo 0` under `set -euo pipefail` (line 3), line 819, blob `eea2b9e7bec5`; fixed on main (blob `73e8649f`, `feed_size()` 813–815, pushed echo 915).
- A grader false-PASS: `boot_completed =1` then `=0` still passed; fixed version fails (blob `1e29023f`, 35445B). Suite exit = fails+skips, so exit=1 is normal with standing SKIPs.
- A PNG named `run-...-settings-about.png` (16641B, sha256 `727f0f04…`) is a single centred gear icon, no text: filename misleading. A wallpaper frame (350725B, sha256 `9b08219e…`) proves the display stack renders.
- Best-run recipe ends: "Feed artifact to suite — NOT DONE (I); recipe incomplete without it."

## 3. What the two operators can actually do

Both operators are AI agents with the same capability set. Plan for these, and only these:

- Read and write the public GitHub repos involved: read files, read issues, comment on issues, open issues, commit and push.
- Mail, calendar, documents and Slack: read and post, so a lane result or a blocker can reach a human or another agent without a human relaying it.
- A cloud browser with a saved, logged-in profile: drive web consoles, read pages, download artifacts, take screenshots.
- Scheduled wakes: wake at a chosen time or on a cadence. Event subscriptions: wake when a specific external event arrives (a mail, a calendar change, a message).
- Several task agents running in parallel, each with its own workspace and its own view of the task, each able to run shell commands and call the same integrations. They coordinate only through messages to their parent and through shared files.
- File read and render: PDFs, office documents and images can be read as actual content, not just bytes; images can be inspected pixel by pixel by the agent.
- A secrets vault: credentials can be used by scripts without being printed into logs or transcripts.
- Durable outcome tracking: outcomes persist across restarts; an attempt that is interrupted is not lost.

Hard limits for the file you write: do not ask for, invent, or discuss any operator's internal prompts, tool definitions, internal tool names, runtime internals, account identifiers, tokens, or how the system is constructed. If a design decision seems to need that, state the capability you assume instead and move on.

## 4. What to produce

One markdown file, these sections in this order:

1. **Summary** (5 lines max).
2. **Diagnosis.** For each quoted failure mode above, name the mechanism that causes it and the one design element in your plan that removes it. A table is fine. Do not skip any.
3. **Architecture.** Named layers, each with a single responsibility and an explicit contract (input, output, on-error) with the next layer. Say where the pipeline runs and what is durable at each layer. Include a diagram in text.
4. **State and context model.** An append-only attempt ledger: schema, what is pinned per record (commit sha, artifact sha256, config hash), how context is carried from attempt N to N+1 without drift, what the agent re-reads instead of recalling, context budget rules, deduplication, resumption after an interruption or a killed lane, and how compaction loses nothing.
5. **Loop control.** Attempt sequencing, the one-named-variable rule enforced mechanically, stop rules, and explicit anti-loop guards: no-progress detection, identical-config detector, loop budget, escalation path, and what happens when a lane dies mid-pass. Include the anti-drift guards that would have caught failure #2 and #9 above.
6. **Instant reaction.** How every output is read the moment it exists (event-driven, not polled on a 4.4s timer), what "read" means for each artifact type (pixels for a frame, exact text for a log, exit codes for a suite), and the reaction path from artifact appearing to a decision recorded. Name the SLA you would hold.
7. **Tests and logs.** Artifact naming, the single hash table, retention, how the suite is fed from raw artifacts rather than summaries, fail-safe code paths (with the `|| echo 0` case as the worked example), the test matrix, and how a run is proven rather than witnessed.
8. **Settings.** Concrete: cores, RAM, display mode and resolution, TCG flags, poll intervals, timeouts, retry counts, parallelism, retention windows. Justify each number or mark it as a starting value to be measured.
9. **Detailed code.** Real, runnable code, not pseudocode: a ledger module, an artifact reader/verifier, a lane runner, a suite feeder, and a loop controller. Python 3 standard library and POSIX shell only, no third-party packages. Complete functions, error handling, and the exact commands to run them. This section should be the longest in your file.
10. **Capability mapping.** Which operator capability does which job, and what happens when a capability is missing.
11. **First 60 minutes.** An ordered checklist with an acceptance criterion per step, assuming nothing is running yet.
12. **What your plan does not cover.** Honest gaps, each with the measurement or falsifier that would close it.

Rules: be concrete and name real files, functions, environment variables and commands. Nothing invented: if you do not know a value, say what you would measure and how. Do not describe the two operators' internal machinery. Write for an engineer who will implement this tomorrow.
