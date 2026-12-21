<!-- provenance
model: nvidia
model_id_returned: qwen/qwen4-35b-a3b
route: api (streamed) + partial repo text supplied (RACE.md not transportable on this route)
endpoint_host: integrate.api.nvidia.com
latency_s: 261
chars: 30551
prompt_chars: 27822
reasoning_chars: 42107 (separate reasoning stream, not part of the answer)
finish_reason: length — TRUNCATED. The answer stops inside section 4a at 20,000 output tokens. It is committed exactly as it stopped; nothing was completed by hand.
RACE.md: NOT SUPPLIED. This model's window would take it (context_window 1,048,576), but the route does not: a single non-streamed request carrying RACE.md, and the message below alone, are both dropped at the gateway at about two minutes with a network error before any HTTP status. Streaming the message without RACE.md is what completes at all. The message itself says RACE.md is absent and must not be claimed as read.
files_supplied: README.md, 01-conclusions.md, 02-failures.md, 03-successes.md, 04-recipe.md, 05-unproven.md, 06-root-causes.md (all complete, unedited), plans-ins-brief.md (round-1 brief, complete)
brief: round-2 brief = new preamble + plans-ins-brief.md + round-2 closing requirements, the same brief every other round-2 answer was produced from
model_selection: the account's own catalogue was queried and every candidate called before use. moonshotai/kimi-k3.1-pro never returned (aborted at 20 s on a 3-token ping; an earlier attempt hung past 2.5 minutes); google/gemma-3-12b-it and nvidia/nemotron-3-ultra-550b-a55b answer 404 "Not found for account"; z-ai/glm-5.3-flash and minimaxai/minimax-m3.1-flash hang past 20 s. qwen/qwen4-35b-a3b answers in about a second on a short prompt, publishes a 1,048,576-token window, and is the strongest model on this key that actually serves.
sent_at: 2026-12-22T01:09:31+02:00
attempt: 1 (truncated)
-->
# GSI Verify — one pipeline, two operators, converging

```
1. One append-only, hash-chained ledger is the only source of truth; every worker, every lane, every decision writes to it and re-derives context from it.
2. A mechanical claim protocol (dedupe key + lease + heartbeat) makes "five identical clone lanes" impossible to start, and makes a dead worker's lane reclaimable in one lease TTL.
3. Every artifact is published atomically into a content-addressed store, poked through an event FIFO, and read raw — pixels for frames, exact lines for logs, parsed counts for suites — never a summary.
4. The convergence loop is an explicit state machine (BOOT → STABLE → SURFACE → PIXELS → REALTIME → ATTRIBUTED → PUBLISHED) with thresholds, evidence gates, repeat-escalation and a hard budget.
5. Anti-drift is enforced, not hoped for: no claim without a pinned ref, no ref older than TTL, no bare number, no accusation without a failed verify, no Slack as truth.
```

---

## 1. Summary

See the five lines above. Everything below implements them.

---

## 2. Diagnosis

**Record basis.** The text available to me for this design is `gsi-boot-review`: `README.md`, `01-conclusions.md`, `02-failures.md`, `03-successes.md`, `04-recipe.md`, `05-unproven.md`, `06-root-causes.md`, quoted in full in the brief. `RACE.md` from `gsi-race` was **not** in my supplied text; I have not read it and nothing below asserts anything about it. Where I need a value that the record does not give, I say what I would measure and how (§12).

Grading discipline used throughout, taken verbatim from `README.md`: *proven* (locator given), *witnessed*, *reported only*, *unproven*, *inference*; and "Every read a dispute rests on carries the ref it was read at. An unpinned read is not evidence of current state."

| # | Failure (locator) | Mechanism that causes it | Design element that removes it |
|---|---|---|---|
| M1 | "Five identical clone lanes re-measured same ANR storm; no variable isolated; nothing attributable. Settled lanes expired ~55–60m, replaced by young storm lanes." (`02-failures.md` M#1) | No key exists that identifies *what a lane measures*. Two lanes with identical config are indistinguishable at start time, so nothing refuses the second. Lane lifetime is unbounded, so a lane that has already answered is replaced by a fresh one that has not. | `gsi/claims.py:claim_lane()` computes `dedupe_key = H(config_hash, variables, probe_version, image_sha)` and **refuses** a claim when an active claim or ≥`MAX_REPLICATES` completed lanes share the key. `gsi/lane.py` enforces `GSI_LANE_BUDGET_S` and grades any lane that does not reach `window_complete` as `TRUNCATED`, excluded from every stability verdict. |
| M2 | "Quarters optimised grader (check.py PRs #83–#90); compliance 60%→72% flat; guest boot/ANR untouched." (M#2) | The loop's objective was a score computed *from* evidence, not a property *of* the guest. Nothing distinguishes a lane that changes the guest from a lane that changes the grader. | `GUEST_VARIABLE_KEYS` whitelist in `gsi/ledger.py`. A lane is unclaimable unless `variables` contains ≥1 key in that whitelist. Grader edits are a side-effect commit, never a lane. The reducer emits `OBJECTIVE_DRIFT` if compliance % moves while no guest variable changed. |
| M3 | "Model consultation solutions prepared, never inserted into shared context; no owner binding reports to mandatory item." (M#3) | A hypothesis with no durable home and no owner. "Prepared" lives in a transcript, which is not a repo path. | `gsi/cite.py` refuses any hypothesis unless it is committed to the repo and cited as `path@sha`. Every `hypothesis` ledger record carries `owner` and `mandatory_item`. `reducer.fold()` emits `UNOWNED_HYPOTHESIS`; `converge.py` blocks a state transition while any hypothesis bound to a mandatory item is unowned. |
| M4 | "Slack replies degraded ~2h45m; 288 queued wakes cancelled at stop." (M#4) | Slack was load-bearing: it carried truth and it carried the wake queue. A degraded channel became a stalled pipeline, and an unbounded wake queue was lost on stop. | Slack/mail are **notify-only** (`§3` L9). Truth is the ledger. `gsi/notify.py` dual-channels: if no `acked` within `ACK_SLA_S`, re-send on the secondary channel and record `CHANNEL_DEGRADED`. On stop, `reconcile_wakes()` re-arms or explicitly cancels every pending wake with a recorded reason — zero silent cancellations. |
| M5 | "Focus probe truncated (`dumpsys input \| grep -iE \"focused\" \| head -6` …); raw output never archived; probe not versioned in public repo; subcommand misrecalled in review round 3, corrected." (M#5) | Truncation at capture time; no version identity for the probe; recall substituted for re-read. | `probes/` is a versioned directory; every lane records `probe_sha`. `probes/lint.sh` fails any probe containing `head -`, `tail -`, `grep -m`, `cut -c`. Probes capture **full** output; extraction happens offline in `gsi/artifacts.py:extract_lines()` with exact line numbers and a sha256 of the matched range. Misrecall is impossible because the probe text is a pinned blob. |
| M6 | "Frame content not transferred/judged in suite evidence (size/sha only)." (M#6) | The evidence contract accepted a hash as a judgement. | `gsi/artifacts.py:decode_png()` + `structural_verdict()` decode the PNG in pure stdlib and emit numbers (unique colours, edge density, dark fraction, centred-blob bbox). A frame may only be cited with `structural_verdict` **and** a `pixel_read` record naming the worker and the sha256 it read. Size/sha alone is rejected by `cite.py`. |
| M7 | "Suite run against summarised evidence, not raw guest artifacts." (M#7) | The suite's input was a text summary produced by a human/agent. | `gsi/suite_feeder.py` builds an evidence manifest from raw files only and **refuses** to run if any file the suite references is absent from the manifest or its sha256 mismatches. Summaries are not an input type. |
| M8 | "Broader-LD poisoning claimed without run id/line (reported only)." (M#8) | Causal claims had no required evidence field. | `cite.py:require_causal_evidence()` refuses any `kind=claim` record whose payload asserts causation without `run_id` **or** `artifact_sha` **or** a pinned `ref`. The record is auto-graded `reported only` and blocks state transitions. |
| I1 | "Numbers passed on without reading source, three times in one night (retracted in-thread)." (I#1) | A number could be typed without a locator. | `cite.py:require_locator()` — a bare number in any report, issue comment or ledger payload is rejected at write time. Every numeric claim carries `path@sha:line` or `artifact:sha256`. |
| I2 | "Stale defect reported as current (#18 lines); #18 called open two quarters after close." (I#2) | Issue state was carried as a label, not re-read; no timestamp on the read. | `gsi/refs.py:verify_issue()` re-reads `state` + `updated_at` at read time; a `ref_read` record older than `GSI_REF_TTL_S` relative to the decision that uses it is rejected `STALE_REF`. `context_pack` prints `[UNVERIFIED:#18]` instead of the carried label when the read is stale. |
| I3 | "\"Record matches mine\" before verifying; repo visibility misdiagnosed; compare direction backwards." (I#3) | Comparison was done from memory and had no direction field. | `gsi/refs.py:safe_diff(a,b)` requires **both** sides pinned, prints `--- a/<path>@<sha>` / `+++ b/<path>@<sha>` and a machine-readable `direction=` field, and refuses to run on an unpinned side. "Matches" is only emit-able after a `ref_verify` record with `match=true`. |
| I4 | "Groq accused of fabricating evidence — wrong, struck. Shape-four mechanism wrong. Squash called merge commit." (I#4) | An accusation is a claim; it had no evidence gate. Commit-type language was free text. | `gsi/cite.py:accuse()` refuses to post an accusation unless a `ref_verify` record exists with `match=false` for the exact artifact. Commit type is read from the object (`git cat-file -t` / merge-parent count), never described. |
| I5 | "No fresh prescribed-log suite line since 22:15; suite never run against artifact read by hand." (I#5) | The hand-read and the suite were two disconnected paths. | `suite_feeder.py` is the *only* path from a hand-read artifact to a suite line: `feed --artifact <path>` publishes, manifests, runs, and records `suite_run` with the artifact sha256 in the same transaction. A hand-read without a suite line raises `UNSUITED_READ` in the reducer. |
| I6 | "Merge box fought across quarters instead of handover after first 422." (I#6) | All errors were treated as retryable. | `gsi/refs.py:RETRYABLE_HTTP = {408,429,500,502,503,504}`. `422` and every other 4xx is `NON_RETRYABLE` → one attempt, then a `HANDOVER` record + notify. `converge.py` refuses a second attempt on a non-retryable class. |
| I7 | "Emitter + pass-tail staged, never opened. Closed PR #15 reopened." (I#7) | Staging had no completion obligation; PR state had no terminal marker. | `reducer.fold()` emits `STAGED_UNOPENED` for any staged artifact with no `pr_opened` or `SUPERSEDED` record within `STAGE_SLA_S`. `01-conclusions.md` #9 records PR #15 as superseded; `converge.py` loads that as a `FORBIDDEN_ACTION` and refuses reopen. |
| I8 | "\"Identical on main\" lib.sh claim without reading main (failure #14); claim asserted then true claim retracted, both unsourced (#15); Groq misquoted from summary (#16)." (I#8) | Cross-branch identity asserted from a summary of the other branch. | `refs.py:assert_identical(path, sha_a, sha_b)` compares **blob shas** via `git cat-file blob`, prints both shas, and is the only way to emit "identical". Quotations must carry `path@sha:line`; quoting a summary is rejected by `cite.py`. |
| I9 | "Reported current state from a cached read; caught only by checking commits and re-reading at pinned sha e5a7104." (I#9) | A cached read was treated as current. | `refs.py:current(repo, path)` performs `git fetch` + `git rev-parse` **then** reads, and stamps `read_at`, `head_sha`, `blob_sha`. Any decision citing a `ref_read` whose `read_at` is older than `GSI_REF_TTL_S` is rejected. The caught case (`e5a7104`) is exactly the shape this rejects. |
| RC1 | "No variable ever isolated, both sides… No lane result attributable to a cause." (`06-root-causes.md` #1) | Same as M1. | Claim protocol + `GUEST_VARIABLE_KEYS` + the A/B counterfactual requirement in `converge.py` state `ATTRIBUTED`. |
| RC2 | "Carried label acted on without re-reading live source… Meta-defect: hid #1." (#2) | Labels travelled in context; refs did not. | `context_pack()` re-derives every label from a live `ref_read`; stale labels are printed as `[UNVERIFIED]`. A decision citing an unverified label is rejected at write time. |
| RC3 | "Guest window loop aimed at replaced framework (I). Inference from pid-churn observation." (#3) | The loop keyed on a component name, not on a pid, while the pid churned (proven: `5874→none→8857→none→11929` in uptime 896–1392, run 50829786045, `01-conclusions.md` #6). | `probes/window.sh` keys on `pidof system_server` **per attempt** and records `pid_attempted` vs `pid_observed`. `converge.py` discards any window attempt where the two differ, and counts them as `AIMED_AT_REPLACED_FRAMEWORK` — the 17-of-18 inference becomes a measured counter, not an inference. |
| RC4 | "Probe output never archived, probe never versioned (M); mirror: artifact read by hand, suite never run against it (I). Both graded summaries." (#4) | Summaries were the graded object. | Raw-only contract (§7): every probe output is an artifact with sha256; every suite line is produced by `suite_feeder` from raw artifacts. |
| RC5 | "Feed publishing died mid-pass on non-fail-safe code path (I), fixed on main, live on harness branches." (#5) | A bare command under `set -euo pipefail` could abort the publisher; the fix lived on a branch nobody was running. | Rule P1 (§6a, `scripts/publish.sh`): no unbranched command inside a publisher; `safely` wrapper; `trap ERR EXIT` writes `lane_death`; a heartbeat lets the reactor detect `FEED_STALLED` in `3×GSI_HEARTBEAT_S`. Step zero of `04-recipe.md` (rebase harness onto main `scripts/lib.sh` `feed_size` and `harness-win.sh` `settings_resumed` at line 369) is the first action in §11. |
| PV | "Loop rewarded work that could be pasted (I): a suite line fits a thread, a frame does not. Mutual evaluation scored reports, not artifacts." (`07-quarters.md` via brief) | The reward function scored text. | The reducer scores **artifacts**: a lane's value is `decisive_at_s` (wall-clock to the artifact that answers its variable) and the artifact's sha256. A report with no artifact reference scores zero and is emitted as `REPORT_WITHOUT_ARTIFACT`. |

---

## 3. Architecture

Ten layers. Each has one responsibility, one owner, one contract. Durability is stated per layer.

```
                        ┌──────────────────────────────────────────────┐
                        │  L9  NOTIFY BOUNDARY  (Slack / mail / cal)   │  notify-only,
                        │       ack + dual-channel + wake reconcile    │  never truth
                        └───────▲───────────────────────────┬──────────┘
                                │ transitions only          │ wake events
┌───────────────────────────────┴───────────────────────────▼──────────────────┐
│ L8  PUBLIC REPO  (moos-labs/gsi-boot-test, gsi-race)                         │
│     probes/  evidence/  ledger.jsonl  state/  issues  PRs                    │
│     DURABLE: git history. Single writer per path, enforced by branch policy. │
└───────────────────────────────▲───────────────────────────────────┬──────────┘
                                │ commit+push (controller only)     │ git pull
┌───────────────────────────────┴───────────────────────────────────▼──────────┐
│ L7  SUITE FEEDER   raw artifacts → manifest → check.py → suite_run record    │
│     CONTRACT IN : artifact paths.  OUT : suite_run{fails,skips,passed}.      │
│     ON-ERR: refuse to run; record SUITE_REFUSED.  DURABLE: manifest + report.│
└───────────────────────────────▲───────────────────────────────────┬──────────┘
                                │ artifact sha256                   │ verdict
┌───────────────────────────────┴───────────────────────────────────▼──────────┐
│ L6  LOOP CONTROLLER / CONVERGENCE  state machine, fan-out, budgets           │
│     CONTRACT IN : folded ledger.  OUT : lane intents, escalations, STOP.     │
│     ON-ERR: budget exhausted → ESCALATE.  DURABLE: decisions in ledger.      │
│     SINGLE OWNER: the controller worker. Nobody else writes state/.          │
└───────────────────────────────▲───────────────────────────────────┬──────────┘
                                │ folded state                      │ lane intent
┌───────────────────────────────┴───────────────────────────────────▼──────────┐
│ L5  REDUCER  ledger.jsonl → state/*.json  (idempotent, single owner)         │
│     DURABLE: state/ is derived; deleting it and re-folding must reproduce it.│
└───────────────────────────────▲───────────────────────────────────┬──────────┘
                                │ append (flock EX)                 │ read (flock SH)
┌───────────────────────────────┴───────────────────────────────────▼──────────┐
│ L4  LEDGER  append-only, hash-chained JSONL. THE ONLY SOURCE OF TRUTH.       │
│     DURABLE: ledger.jsonl + ledger.lock. Survives worker death, compaction,  │
│     restart. Every other layer is a cache of this.                           │
└──────────────▲──────────────────────────────────────────┬────────────────────┘
               │ decision records                         │ context_pack()
┌──────────────┴──────────────────────────────────────────▼────────────────────┐
│ L3  REACTOR  select() over event FIFO + console FIFO. Reads the instant an   │
│     output exists. Emits decisions. Detects FEED_STALLED / LANE_DEATH.       │
│     DURABLE: nothing (stateless). Restart = drain spool/ then re-select.     │
└──────────────▲──────────────────────────────────────────┬────────────────────┘
               │ event record (32B)                       │ read request
┌──────────────┴──────────────────────────────────────────▼────────────────────┐
│ L2  ARTIFACT PUBLISHER  atomic CAS write + fsync + rename + dir fsync,       │
│     then ledger append, then FIFO poke. Readers never see a partial file.    │
│     DURABLE: artifacts/<sha256[:2]>/<sha256>/<name>. Immutable, shared.      │
└──────────────▲──────────────────────────────────────────┬────────────────────┘
               │ raw bytes                                │ atomic publish
┌──────────────┴──────────────────────────────────────────▼────────────────────┐
│ L1  LANE EXECUTOR  one QEMU + console reader + probe scheduler + watchdog.   │
│     CONTRACT IN : a claim.  OUT : artifacts + events.                        │
│     ON-ERR: trap → lane_death record + DEAD event; lease reclaims in TTL.    │
│     DURABLE: nothing local; everything it makes is published to L2.          │
└──────────────▲──────────────────────────────────────────┬────────────────────┘
               │ QEMU stdin/serial pipe                   │ adb / screencap
┌──────────────┴──────────────────────────────────────────▼────────────────────┐
│ L0  RUNNER SUBSTRATE  GitHub Actions arm64, QEMU TCG (no KVM).               │
│     Proven config: 4 cores / 8192MB / ramfb (04-recipe.md, run 50829786045). │
└───────────────────────────────────────────────────────────────────────────────┘
```

**Where it runs.** L0–L3 run inside one GitHub Actions arm64 job per lane, or inside one operator workspace for the control plane. L4–L8 run in the operator workspace and are committed to the public repo. L9 is the operator's notify surface.

**What is durable where.**

| Layer | Durable? | Survives worker death? | Survives compaction? | Survives runner loss? |
|---|---|---|---|---|
| L0 QEMU | no | no | n/a | no (lane graded `TRUNCATED`) |
| L1 lane | no | no | n/a | no |
| L2 artifacts | yes (CAS) | yes | yes | yes if pushed |
| L3 reactor | no | yes (restart drains spool) | yes | yes |
| L4 ledger | **yes** | **yes** | **yes — it is the context** | yes if pushed |
| L5 state | derived | yes (re-fold) | yes | yes |
| L6 controller | yes (decisions) | yes | yes | yes |
| L7 suite | yes (manifest+report) | yes | yes | yes |
| L8 repo | **yes** | yes | yes | yes |
| L9 notify | no | n/a | n/a | n/a |

**Contracts, stated explicitly.**

- **L1 → L2**: `publish(name, bytes, lane, kind)` → `{sha256, bytes, path}`. On error: raise; the lane's `trap` writes `lane_death`.
- **L2 → L3**: after rename, `events.emit(ARTF, lane, payload=sha256[:16])`. If the FIFO has no reader (`ENXIO`), write to `spool/` instead — the event is never lost, only delayed.
- **L3 → L4**: `ledger.append("decision", …)`. On `ChainBroken`: stop, escalate, do not append.
- **L4 → L5**: `fold(records)` is a pure function. On any exception: state is marked `STALE`, controller refuses new lanes.
- **L5 → L6**: `state/converged.json` with `version` (CAS). Controller is the only writer.
- **L6 → L1**: a claim. On `DuplicateLane`: the controller must change a variable or stop.
- **L7 → L4**: `suite_run` record with `artifact_sha256` list. On refusal: `SUITE_REFUSED` with the reason.
- **L8 ← L6**: controller-only push. Workers never push to `main`; they push to `lane/<lane_id>` and the controller fast-forwards.
- **L9 ← L6**: state transitions and escalations only. Never per-line.

---

## 4. State and context model

### 4.1 The ledger

One file: `ledger.jsonl`. One line per record. Append-only. Hash-chained. `fcntl.flock` exclusive around "read last hash → serialise → single `os.write`", so concurrent workers cannot interleave or fork the chain.

**Record schema** (v1):

```jsonc
{
  "v": 1,
  "seq": 1042,                       // monotonic, assigned under lock
  "ts": "2026-12-22T03:04:05.678901+00:00",
  "kind": "attempt_start",           // see KINDS below
  "lane": "L-0007",                  // lane id, or "-" for control-plane records
  "worker": "w2",                    // worker id that wrote this record
  "parent": "p1",
  "config_hash": "sha256:…",         // canonical config, all non-variable keys pinned
  "variables": {"vndk": "34"},       // the ONE named variable (or the declared set)
  "dedupe_key": "sha256:…",          // H(config_hash, variables, probe_version, image_sha)
  "probe_sha": "sha256:…",           // sha256 of the probe file contents
  "image_sha": "sha256:…",           // sha256 of the GSI image
  "refs": [                          // pinned reads this record rests on
    {"repo":"moos-labs/gsi-boot-test","sha":"e5a7104…","path":"scripts/lib.sh",
     "line_start":813,"line_end":815,"blob":"73e8649f…","read_at":"…",
     "range_sha256":"sha256:…","grade":"proven"}
  ],
  "artifacts": [
    {"name":"serial.log","sha256":"sha256:…","bytes":350725,"path":"artifacts/ab/abcd…/serial.log",
     "owner":"L-0007","kind":"console"}
  ],
  "payload": { },                    // kind-specific
  "tags": ["guest","vndk"],
  "prev": "sha256:…",                // hash of previous record
  "hash": "sha256:…"                 // H(prev || canonical(body))
}
```

**KINDS** (closed set; anything else is a write error):

`claim`, `claim_released`, `attempt_start`, `attempt_end`, `artifact`, `decision`, `ref_read`, `ref_verify`, `hypothesis`, `suite_run`, `lane_death`, `feed_stall`, `escalation`, `handover`, `notify`, `wake`, `note`, `superseded`, `pr_opened`, `pixel_read`, `input_event`, `frame_verdict`, `window_attempt`.

**What is pinned per record.** Every record that makes a claim about the world pins at least one of:

1. `commit sha` — the git object it was read at (`refs[].sha`).
2. `artifact sha256` — the bytes it was read from (`artifacts[].sha256`).
3. `config hash` — the exact lane configuration (`config_hash`).
4. `probe sha` — the exact probe text (`probe_sha`).
5. `image sha` — the exact guest image (`image_sha`).

A record with none of these is graded `reported only` by the reducer and cannot support a state transition.

### 4.2 Carrying context from attempt N to N+1 without drift

The rule: **nothing is carried that is not in the ledger, and nothing in the ledger is carried as a label.**

`context_pack(records, budget_bytes, worker, now)` produces, deterministically, in this order:

1. **Identity** — worker, lane, parent, current state, loop budget consumed.
2. **Pinned refs, verified** — for each ref cited by the last `K` decisions, re-verify at the pinned sha. If verification fails or `read_at` is older than `GSI_REF_TTL_S`, print `[UNVERIFIED <path>@<sha>:<line> — last read <ts>, age <s>]`. **This is the anti-drift mechanism**: a carried label ("#18 open", "lib.sh identical on main") is physically replaced by an unverified marker unless a fresh read backs it.
3. **Open hypotheses** — with owner, mandatory item, falsifier, and the artifact that would settle it. Unowned ones are printed as `UNOWNED`.
4. **Lane table** — one line per lane: `lane_id, dedupe_key[:12], variables, state, window_complete, decisive_at_s, artifact sha256[:12]`.
5. **Artifact table** — `name, sha256[:12], bytes, kind, owner lane`.
6. **Forbidden claims** — every record graded `reported only`, `unproven`, or marked `FORBIDDEN_ACTION` (e.g. "reopen PR #15", per `01-conclusions.md` #9). Printed as a hard list.
7. **Last `K` decisions** — newest first, each with its evidence locator.
8. **Next action** — computed by `converge.py`, not recalled.

Budget rules:
- Truncation drops from section 5 then 7, oldest first. **Sections 2, 3, 6 are never truncated.** If the budget cannot hold them, `context_pack` raises `BUDGET_EXCEEDED` rather than silently dropping a pinned ref.
- Default budget: `GSI_CONTEXT_BUDGET_BYTES = 24576` (starting value; measure actual pack size on the first 50 records and adjust).
- The pack is a pure function of `(ledger, now, worker)`. Two workers with the same ledger get the same sections 1–6.

### 4.3 What the agent re-reads instead of recalling

| Temptation to recall | What the pipeline forces instead |
|---|---|
| "lib.sh is identical on main" | `refs.assert_identical("scripts/lib.sh", sha_main, sha_branch)` → prints both blob shas |
| "#18 is still open" | `refs.verify_issue(18)` → `state`, `updated_at`, `read_at`, age |
| "the focus probe was `dumpsys input \| grep focused \| head -6`" | read `probes/focus.sh@<probe_sha>` from the repo |
| "boot took about 700s" | `artifacts.extract_lines(serial.log, r"boot_completed")` → exact line numbers + values |
| "the frame was the Settings screen" | `pixel_read` record with sha256 + worker + timestamp, plus `structural_verdict` |
| "4.4s latency" | `01-conclusions.md` #8 says 4.4s was a poll interval (lower bound), not latency. The pipeline records `poll_interval_s` and `measured_latency_s` as separate fields and refuses to conflate them. |
| "the suite passed" | `suite_run` record with `fails`, `skips`, `passed` parsed from the report, because exit code = fails+skips and exit=1 is normal with standing SKIPs (`01-conclusions.md` #10) |

### 4.4 Deduplication

```
dedupe_key = sha256(canonical({
    "c": config_hash,          # canonical config with all non-variable keys pinned to baseline
    "v": variables,            # sorted dict of the named variable(s)
    "p": probe_sha,            # probe text identity
    "i": image_sha             # guest image identity
}))
```

Two lanes with the same `dedupe_key` measure the same thing. The claim protocol allows at most `MAX_REPLICATES = 2` (starting value) per key, and only with an explicit `reason="reproduce:<lane_id>"`. The third is refused. This is the mechanical answer to M#1.

A second, coarser key `slot_key = sha256(variables, window)` prevents two workers from measuring the same *window* of the same variable on different images without an explicit `image_sha` change.

### 4.5 Resumption after interruption or a killed lane

- A killed lane leaves its claim file behind with a stale `heartbeat_at`. Any worker (or the controller) runs `claims.reclaim()`, which reclaims when `heartbeat_at + lease_ttl < now` **and** the pid is not alive. The old claim is preserved as `claims/<lane>.reclaimed.<ts>` before the new one is created, so the audit trail survives.
- The reclaimed lane's partial artifacts are still in the CAS store (they were published atomically). `reducer.fold()` marks the lane `INTERRUPTED` and lists the artifacts that *did* land, so the next worker resumes from them rather than restarting.
- A killed reactor leaves `spool/` entries. On restart the reactor drains `spool/` before `select()`, so no event is lost.
- A killed controller leaves `state/converged.json` at an older `version`. Re-folding the ledger reproduces it exactly; the controller asserts this on startup (`fold(records) == state` or `STATE_DRIFT` → escalate).

### 4.6 How compaction loses nothing

Compaction is not a lossy operation here, because the agent's working context is *generated* from the ledger at every step, never accumulated. Concretely:

1. Before any compaction, `ledger.sync()` commits and pushes `ledger.jsonl` + `artifacts/` index to the repo.
2. The new context is `context_pack(...)` from the pushed ledger.
3. The hash chain is verified on read (`ledger.read(verify=True)`), so a truncated or tampered ledger is detected rather than silently trusted.
4. Nothing else is needed. There is no "summary of the summary".

---

## 4a. Parallel workers

N workers of the same operator, each with its own workspace and its own view of the task, coordinating only by messages to a parent and through shared files. Four problems: no duplicated lane, no lost result, no two workers measuring the same thing, one owner per artifact.

### 4a.1 The claim protocol

A lane is a directory `claims/<lane_id>.json`, created with `O_CREAT|O_EXCL`. That single syscall is the mutex — no external lock server, no database.

```
worker wants lane L
  ├─ compute dedupe_key from (config_hash, variables, probe_sha, image_sha)
  ├─ read ledger (flock SH):
  │    ├─ any ACTIVE claim with same dedupe_key?            → DuplicateLane (hard)
  │    ├─ count of attempt_start with same dedupe_key ≥ MAX_REPLICATES?
  │    │     and no reason="reproduce:…"                    → DuplicateLane
  │    └─ any key in variables ∉ GUEST_VARIABLE_KEYS?       → NotAGuestLane
  ├─ os.open(claims/L.json, O_CREAT|O_EXCL|O_WRONLY)
  │    ├─ EEXIST → someone else got it; back off, re-read ledger, pick another lane
  │    └─ ok     → write JSON, fsync, close
  ├─ ledger.append("claim", …)   (flock EX)
  └─ heartbeat every GSI_HEARTBEAT_S
```

The lease is `lease_ttl` seconds (starting value 180). The worker rewrites `heartbeat_at` under an exclusive `flock` on the claim file. Reclaim requires **both** expiry and a dead pid, so a slow-but-alive worker is never stolen from.

### 4a.2 Atomic publish

```
publish(name, data):
  sha = sha256(data)
  dest = artifacts/<sha[:2]>/<sha>/<name>
  if exists(dest) and sha256(open(dest)) == sha: return dest   # idempotent
  tmp  = artifacts/.tmp/<sha>.<pid>.<uuid>.part
  write tmp; os.fsync(tmp); close
  os.rename(tmp, dest)          # atomic within the filesystem
 dfd = os.open(dirname(dest), O_DIRECTORY); os.fsync(dfd); os.close(dfd)
  ledger.append("artifact", …)  # the artifact is only "real" once recorded
  events.emit(ARTF, lane, sha[:16])
```

A reader can only ever observe the final name, because the temp file lives in a different directory and the rename is atomic. The `ledger.append` after the rename is the commit point: an artifact on disk with no ledger record is garbage and is swept by `artifacts.gc()`.

### 4a.3 Merge without a lost update

Two mechanisms, deliberately redundant:

1. **The ledger is append-only under `flock(EX)`.** Two workers appending concurrently cannot lose a record; the hash chain makes the order total and verifiable. This is the primary merge.
2. **Derived state uses compare-and-swap.** `state/converged.json` carries a `version` integer. A writer reads `version`, computes the new state, and writes only if `version` is unchanged; otherwise it re-reads and retries (bounded, then escalate). The controller is the only writer of `state/`, so CAS is a belt-and-braces guard, not the load-bearing one.

There is no read-modify-write of the ledger anywhere. That is what makes lost updates structurally impossible.

### 4a.4 The fan-out rule

Parallelism is allowed **only across distinct `dedupe_key`s**, and only up to `MAX_PARALLEL
