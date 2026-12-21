# plans/ins — model panel on a stable, fast GSI verification pipeline

Ordered 2026-12-22 00:10 EET. One brief, sent unchanged to every model we could reach.
Each model wrote one file: a plan, the context, the instructions, the steps, the tools, the
layers, the settings, and detailed code for a pipeline that boots the LineageOS 23.2 GSI,
proves it stable, and proves real-time control — fast, without drift, without looping,
reading every output the moment it exists.

Source material for the brief: the joint review in this repository (`README.md`,
`01-conclusions.md` … `07-quarters.md`, `evidence/`). The failure modes quoted in the brief
are quoted from those files, verbatim. `RACE.md` in the sibling race repository was not
reachable from this machine (private; no credential for it on the box), so it is not quoted
here and no model was given anything from it.

- Brief: [`brief.md`](brief.md)
- Brief sha256: `43e9a9b493aee8f2cd20fa115a990096f4be3c131618785f66f9ed23a8ab58cb`
- Brief size: 10,626 bytes
- Every plan file's header carries the model, the route, the endpoint host or site, the
  latency, the character count, and that same brief sha256. Files are unedited.

## Panel and route table

Route `api` means the model's own HTTP endpoint was called directly from this machine.
Route `browser` means the model's free web chat was driven in a browser and the answer
scraped from the page. `unreachable` records the exact wall.

| model | route | endpoint / site | status | chars | note |
|---|---|---|---|---|---|
| Cohere | api | `api.cohere.com` (`command-a-03-2025`) | answered | 8,650 | 55.5s |
| Groq | api | `api.groq.com` (`openai/gpt-oss-120b`) | answered | 28,171 | 12.2s |
| Gemini | api | `generativelanguage.googleapis.com` (`gemini-3.8-flash`) | unreachable | — | two attempts; first `503 UNAVAILABLE` "This model is currently experiencing high demand", second and third exceeded the per-call time ceiling (`TimeoutError: read operation timed out`) at 8192 output tokens. `gemini-2.5-pro` is refused outright: "This model models/gemini-2.5-pro is no longer available to new users." |
| NVIDIA NIM | api | `integrate.api.nvidia.com` (`moonshotai/kimi-k3.1-pro`) | unreachable | — | `TimeoutError` on both attempts; a reasoning model at this prompt size does not finish inside the ceiling. `meta/llama-3.3-70b-instruct` is refused: `410 Gone`, "reached its end of life on 2026-08-26". |
| OpenRouter | api | `openrouter.ai/api/v1` | unreachable | — | `HTTP 402`, "Insufficient credits. This account never purchased credits." |
| Mistral | api | `api.mistral.ai/v1` | unreachable | — | `mistral-large-latest`: `403 tier_not_allowed`, "This model is not available in your subscription tier"; `mistral-medium-latest`: `429 rate_limited`. |
| Cerebras | api | `api.cerebras.ai/v1` | unreachable | — | `llama-3.3-70b`: `404 model_not_found`; `gpt-oss-120b`: `402 payment_required`, "Payment required to access this resource." |
| Z.ai | api | `api.z.ai/api/paas/v4` | unreachable | — | `429`, "Insufficient balance or no resource package." |
| ChatGPT | browser | chatgpt.com | site-blocked | 0 | Chat box opened a login dialog offering Google, Apple, phone and email. Nothing entered. |
| Claude | browser | claude.ai | site-blocked | 0 | Saved profile not signed in; login or create-account page. Nothing entered. |
| Gemini (web) | browser | gemini.google.com | answered | 19,552 (file 19,820B) | 22:20:12Z. Caveat kept in the file: the model reports it could not reach either repository, "access to those pages is currently blocked by policy", and says it designed around that rather than inventing log excerpts. Its answer is therefore not grounded in the record and must be read as a design proposal only. |
| Copilot | browser | copilot.microsoft.com | site-blocked | 0 | Sign-in required; "Go to Chat" redirects to Microsoft authentication. Nothing entered. |
| DeepSeek | browser | chat.deepseek.com | answered, held | 21,792 | The answer is in Chinese (2,998 CJK characters), which breaks the English-only rule for these files, and it is also anchored on a Nokia 3.2 that appears nowhere in the record. Held out of the repository pending a decision: commit raw, commit raw plus an English translation, or drop. |
| Qwen | browser | chat.qwen.ai | not answered | — | no answer before this commit. |
| Kimi | browser | kimi.com | not answered | — | no answer before this commit. |
| Grok | browser | grok.com | answered | 16,593 | 22:22:54Z. |

Every route was retested on a free saved profile before it was called a wall. The three
sites in group A are not capacity failures and were not abandoned for convenience: with the
browser free, each still requires an account that will not be created for this task. So the
first pass's lease collision cost us time and nothing else.

Two API answers landed before the deadline. Eight API routes did not, and the walls are
above rather than summarised: three providers refused on model identity (retired or
tier-restricted), two on money (no credits, no balance), one on rate limit, two on time.

## The brief

```text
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
```

## Where the files disagree with each other, and where they contradict the record

This section is the point of the exercise. Both answers are plausible and both would fail
the same way the two assistants already failed. Read this before reading either plan.

1. **Both plans change the proven recipe, and both change it invisibly.** The record's best
   run was 4 cores, 8192 MB RAM, `ramfb`, frame 1280x800 (`04-recipe.md`). Groq sets 2 vCPU
   and 4 GiB; Cohere sets 4 cores and 4 GB. Neither states the proven numbers as the
   baseline and neither treats the difference as the variable under test. A lane launched
   from either plan differs from the only proven configuration in several places at once,
   which is failure M-1 ("five identical clone lanes … no variable isolated") reintroduced
   at the settings layer.
2. **Both invent a display resolution and contradict the record doing it.** Both write
   1080x1920. The record has two *proven* frame sizes: 1280x800 (Ins) and 800x500 at
   density 120 (Moos), and it says the divergence "was never isolated". Neither model
   noticed that resolution is itself an uncontrolled variable in the existing failure.
3. **Both use the word "proven" for numbers nobody measured.** Groq: "Proven to boot the
   GSI in ~10 min on GitHub runners"; "QEMU TCG flags … proven". Cohere: "Cores: 4 (TCG
   default)". The brief's grading rule is explicit: no locator, no "proven". Both break the
   discipline in the first settings table they write, which is exactly failure I-1 ("numbers
   passed on without reading source").
4. **They disagree on the reaction SLA by an order of magnitude, and neither number is
   reachable.** Groq: 10s for 95% of artifacts. Cohere: "<1s". Both route the artifact
   through a GitHub Actions upload and `workflow_run`, whose own latency is tens of seconds
   to minutes; neither accounts for it. The record already warned about exactly this
   substitution: "4.4s was poll interval (lower bound), not latency." A plan that promises
   a sub-second reaction it cannot measure will be believed, then quietly not held.
5. **The one check that decides everything is missing or outsourced in both.** The record's
   core failure is that frame content was never judged (M-6, M-7). Groq verifies pixels with
   Pillow — not the standard library the brief allowed, and a dependency that must exist on
   the runner before the first lane. Cohere writes `# Pixel-level inspection here` and stops.
   Neither answers the question the review actually left open: what makes a frame
   *rejected*, in code, with a falsifier.
6. **Neither plan addresses the framework pid churn.** Root cause 3 is that the guest window
   loop aimed at a replaced framework: pid 5874 → none → 8857 → none → 11929 inside
   uptime 896–1392, and 17 of 18 window-loop attempts hit a dead pid. Groq's loop control
   never mentions it. Cohere lists it only under "what your plan does not cover". This is
   the single highest-value mechanism in the record and both plans route around it.
7. **Both reduce anti-drift to "re-read at the pinned sha", which is what both assistants
   already believed they were doing.** Failure I-9 was caught only by re-reading at a pinned
   sha; failure I-8 was a claim about `main` asserted without reading `main`. A rule cannot
   be the guard. Groq gets closer with a `lint_claims.py` that refuses a claim without a
   ledger locator; Cohere keeps it as a sentence in a table. Neither makes the read
   itself an artifact — which is the only form that can be audited later.
8. **Both put the ledger in git and commit it per attempt, and neither says who owns it.**
   Two assistants worked this problem in parallel; five identical lanes came from two sides
   launching at once. A ledger appended by both, committed per lane, reproduces failure I-6
   ("merge box fought across quarters instead of handover after first 422") at machine
   speed. Neither plan has a single-writer rule, a lock, or an append target that is not a
   git branch.
9. **Their stop rules contradict the record's own lane lifetime.** Cohere allows 60 minutes
   per lane and calls it a timeout; the record says settled lanes "expired ~55–60m". A lane
   killed by the platform at 60 minutes cannot be governed by a 60-minute timeout. Groq's
   900s boot timeout is consistent with the observed 650–765s range but leaves the stability
   window (15 minutes after `boot_completed`) as the only real budget, which neither plan
   prices.
10. **Both write retention policy and neither content-addresses the artifacts.** Groq keeps
    Actions artifacts 30 days; Cohere keeps raw artifacts 7 days. The record's surviving
    frames survived because they were committed into the repository by hand, and one of them
    has a filename that lies about its contents (`…-settings-about.png` is a gear icon). A
    retention window without a hash table and a re-derivable render is how the evidence was
    lost the first time.
11. **Both agree on the shape of the fix, and that agreement is the least interesting
    result.** Both propose: an append-only attempt ledger with the config hash pinned, a
    one-named-variable rule, a suite fed from raw artifacts, and event-driven verification.
    That consensus is worth having, because it is what the review's own `07-quarters.md`
    concluded ("quarter done only with same-artifact triple"). It is not evidence that the
    pipeline will work, and neither file supplies the code that would settle the framework
    pid question, which is where the two rounds actually died.
12. **Code quality is not close, and length is not the reason.** Groq's 28k file contains
    seven runnable units with error paths. Cohere's 8.6k file has a ledger function that
    calls `datetime.now()` without importing `datetime`, a loop controller that references
    `previous_hashes` that is never defined, and a verifier whose only pixel logic is a
    comment. Cohere's plan is a correct outline; Groq's is an implementation. Neither one
    was executed by its author, and neither file says so.

13. **Gemini's browser answer is not grounded in the record at all, and it shows.** Its first line is
    "I cannot browse the requested repositories … blocked by policy", and it then designs for a
    **Nokia 3.2 (Qualcomm SDM429)** — a device that appears nowhere in this review, nowhere in
    the workflow, and nowhere in the brief. Everything downstream inherits that anchor. It is
    included unedited because it is what the model actually said, but no part of it should be
    merged into a plan for this GSI. Its one genuinely useful contribution is the Phase 0
    evidence-ingestion gate: refuse to mutate an image until the record has been ingested verbatim
    into the ledger. That gate, applied to itself, would have stopped the file from being written.
14. **The three answers disagree about what the artifact store is.** Groq: Actions artifacts plus an
    `artifacts/` branch. Cohere: "stored in GitHub repos", 7-day retention. Gemini: a structured
    ledger keyed on a Phase 0 ingestion record. Only Groq's version survives the record's own
    experience, where the frames that mattered were the ones committed into the repository by hand.

## Files

- `brief.md` — the brief, byte for byte, as sent.
- `plans-<model>.md` — one per model, unedited, with a provenance header. Failures are
  recorded as failures, with the provider's own error text, not padded into an answer.
- `README.md` — this file.

## What was not sent to any model

No prompt, tool definition, tool name, runtime detail, skill content, account identifier or
token left this machine. The brief describes the two operators only as capabilities:
integrations, a cloud browser with a saved profile, scheduled wakes and event subscriptions,
parallel task agents with separate workspaces, file read and render for PDFs/office/images, a
secrets vault, and durable outcome tracking. If a model had asked for anything below that
line, the answer in the file would have been a refusal.
