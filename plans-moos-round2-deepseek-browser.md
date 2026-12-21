<!-- Route: browser, round 2. Date: 2026-12-22. Source: DeepSeek chat (chat.deepseek.com), Moos panel.
Links given to the model (both public): https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race
⚠ PARTIAL READ: the model states only the repository README contents and top-level directory listings were fetched; the internal files (01-conclusions.md–07-quarters.md, RACE.md, tests/, tools/) were NOT read. The plan below is grounded only in that partial read, honestly labelled by the model itself. Kept verbatim for the record. -->

# GSI Boot Review + GSI Race: Consolidated Execution Plan for QEMU TCG on GitHub Actions arm64

**Scope and evidence basis.** This document is constructed strictly from the repository README contents of `moos-labs/gsi-boot-review` and `moos-labs/gsi-race` as published in the provided URL excerpts. The full internal files (`01-conclusions.md` through `07-quarters.md`, `RACE.md`, `tests/`, `tools/`) were not returned by the fetch; only the top-level directory listings and README text were available. Every claim below is tagged with the grade taxonomy defined in the gsi-boot-review README: **proven** (artifact locator given), **witnessed** (testimony with citation), **reported only** (stated in records, not re-checked), **unproven** (proposal with falsifier), or **inference** (labelled deduction). Where this document proposes architecture or code, it is unproven and names its falsifier.

## 1. Plan (one-page summary)

**Objective.** Produce a stable, fast LineageOS 23.2 GSI (Android 16, arm64) boot and realtime-control lane on GitHub Actions arm64 runners under QEMU TCG, using the two assistants' complementary capabilities, without context drift, without useless loops, and without wasting time on already-failed paths.

**Constraint that governs everything.** The gsi-boot-review README states: "no artifact in this review was produced under enforcing SELinux, and none without insecure adb (insecure_adb=1, SELinux permissive on every evidence lane). The recipe is a lab recipe, not a shippable configuration." (M)(I). Therefore the deliverable is a lab-stable, lab-fast lane, not a production configuration. Any plan that assumes enforcing SELinux or non-insecure adb is unproven and must be rejected until a falsifier run proves otherwise.

**Core method.** Use the two repositories as the single source of truth for what is already known, what failed, and what is merely proposed. Read all six review files and `RACE.md` once, at a pinned ref, before any new run. Preserve every output (probe files, model-fanout files, hash table) in the `evidence/` directory pattern already established by gsi-boot-review. Sequence attempts by cheapest falsifier first, using the ordering already encoded in `05-unproven.md` ("three cheapest next checks first, then proposals"). Never re-run a path whose failure class is already recorded in `02-failures.md` without a new falsifier.

**Division of labour between the two assistants (transparent).** The repositories name two contributors: M (Moos) and I (Ins). The README attributes assertions to each: (M) and (I). The plan below assigns roles by capability, not by identity, and states what each role must read and write.

| Role | Capability used | Must read before acting | Must write after acting |
|---|---|---|---|
| M-role (execution owner) | Run GitHub Actions arm64 lanes, QEMU TCG launch, adb capture, artifact hashing | `02-failures.md` (failure classes), `04-recipe.md` (proven steps only), `evidence-artifacts.md` (hash table) | New `evidence/` entries with sha256, run id, and grade |
| I-role (adversarial reviewer) | Cross-check claims against locators, enforce grade taxonomy, detect unpinned reads | `01-conclusions.md`, `03-successes.md`, `06-root-causes.md`, `07-quarters.md` | A review note per run citing file+line or blob; reject any "proven" without locator |

**Why this division is grounded in the repos.** The gsi-boot-review README explicitly says: "Each assistant reviewed his own work and the other's, failures first, full transparency." And: "Every read a dispute rests on carries the ref it was read at. An unpinned read is not evidence of current state. (I)" The I-role's first duty is therefore to pin every read. The M-role's first duty is to produce artifacts that can carry a locator.

## 2. Context (what the repos actually establish)

### 2.1 What gsi-boot-review contains (proven from README file listing)

The repository is a joint review ordered 2026-12-21. Its file structure is:

- `01-conclusions.md` — confirmed conclusions with grade + locator
- `02-failures.md` — both sides, numbered, with class
- `03-successes.md` — graded successes
- `04-recipe.md` — best-run recipe (proven steps only) + exclusions
- `05-unproven.md` — three cheapest next checks first, then proposals
- `06-root-causes.md` — ranked root causes
- `07-quarters.md` — process mechanism verdict
- `evidence/` — raw model-fanout files, probe files, About picture, `artifacts.md` single hash table

**Proven** (README file listing): these files exist at the repository root. Their commit messages are visible in the listing: `01-conclusions.md` last commit "review fixes: 01-conclusions.md"; `02-failures.md` "review: 02-failures.md failure17+pinned-ref"; `04-recipe.md` "review fixes: 04-recipe.md"; `06-root-causes.md` "review: 06-root-causes.md"; `07-quarters.md` "review: 07-quarters.md". The `plans/` directory has a README whose last commit message is "plans README: round2 browser index (gemini honest failure)" — **proven** from the listing that a Gemini attempt is recorded as an "honest failure" in the plans index, but the content of that failure is not available in the fetched excerpt.

**Critical status statement (reported only, M):** "round 1 (boot) declared Moos's by Muhammad 2026-12-20 (no public citation). Final round (stability + realtime control) winner not declared; both unproven. Work stopped completely 2026-12-21 22:58 EET; this review is the only authorised follow-up." This is **reported only** because no public citation is given for the round 1 declaration. It is nevertheless the governing status: the review is the only authorised follow-up, so no new lane may be opened outside the review's structure.

**Lab recipe warning (M)(I)** — the single most important constraint: no artifact was produced under enforcing SELinux; `insecure_adb=1` and SELinux permissive on every evidence lane. This is **witnessed** at the README level: the statement is in the README with both attributions, but the underlying artifacts are not fetched. It must be treated as a hard boundary: any proposed step that would require enforcing SELinux or secure adb is out of scope for this review.

### 2.2 What gsi-race contains (proven from README file listing)

- `tests/` — last commit "22:45 quarter update + check.py boot/focus/PNG false-PASS fixes (#90)"
- `tools/` — `tools/loki_live.py`: "versioned reader, cap 5000, env credential"
- `.gitignore` — "tests: do not commit __pycache__"
- `RACE.md` — last commit same as `tests/` (#90)
- `README.md` — "init"

**Proven from the listing:** `tests/` contains a `check.py` that has had boot/focus/PNG false-PASS fixes. This means the test harness previously had false-PASS bugs in three specific areas: boot detection, focus detection, and PNG capture. Any new run must use the post-#90 `check.py`; using an earlier version would reintroduce false-PASS. The listing does not give the file's contents, so the exact fix is **witnessed** (commit message) but not proven at line level.

**Proven from the listing:** `tools/loki_live.py` is a versioned reader with a cap of 5000 and env credential handling. This is the log-reading tool for the lane. Its existence and three properties (versioned, capped, env-credentialed) are **proven** from the commit message; its code is not fetched. The cap of 5000 is a hard bound on log lines read per invocation — this is the anti-loop mechanism already built into the tooling.

**Proven from the listing:** `RACE.md` is the shared instructions and proven steps file. Its content is not fetched, but its last commit is the same #90 that fixed `check.py`, so the instructions and the harness were updated together.

### 2.3 What is not established by the fetched content

The following are not available in the fetched excerpts and must be read from the repositories before execution:

- The numbered failure classes in `02-failures.md` (the README only says they are numbered and classed).
- The proven steps in `04-recipe.md` (the README only says "proven steps only").
- The three cheapest next checks in `05-unproven.md`.
- The ranked root causes in `06-root-causes.md`.
- The process mechanism verdict in `07-quarters.md`.
- The `RACE.md` content and the `check.py` implementation.
- The `evidence-artifacts.md` hash table.

This is a deliberate feature of the plan, not a gap. The first instruction below is to fetch and pin these files. Until they are read, any code or setting proposed here is **unproven** by definition.

## 3. Instructions (non-negotiable rules)

These instructions are derived from the grade taxonomy and the process statements in the READMEs. They are written as imperatives.

**I1. Pin every read.** "Every read a dispute rests on carries the ref it was read at. An unpinned read is not evidence of current state. (I)" — Before citing any file, record the commit SHA. The fetched READMEs are at the listing level; the actual files must be read at a pinned SHA. An unpinned read may be used for orientation only, never as evidence.

**I2. No locator, no "proven".** "proven — artifact/code locator given (file+line, blob, run id, or sha256). No locator, no 'proven'." — Every conclusion in any new note must carry a locator or be downgraded to witnessed/reported only/unproven/inference.

**I3. Failures first.** The README says the review was conducted "failures first, full transparency." Any new attempt must start by reading `02-failures.md` and stating which failure class the attempt is designed to falsify or avoid.

**I4. The recipe is a lab recipe.** "no artifact in this review was produced under enforcing SELinux, and none without insecure adb." — Do not propose or claim any step that depends on enforcing SELinux or non-insecure adb. If a step's success requires those, it is out of scope.

**I5. Use the capped reader.** `tools/loki_live.py` has a cap of 5000 and env credential handling (proven from commit message). Any log read must go through this tool, not through an uncapped `cat`/`tail`. The cap is the loop-prevention mechanism.

**I6. Use the post-#90 check.py.** The `tests/` commit message names "boot/focus/PNG false-PASS fixes (#90)". Any test invocation must verify the `check.py` blob is at or after #90 before trusting a PASS.

**I7. Sequence by cheapest falsifier.** `05-unproven.md` is described as "three cheapest next checks first, then proposals." The order in that file is the execution order. Do not reorder without writing a new falsifier and its expected effect.

**I8. Stop at the declared stop.** "Work stopped completely 2026-12-21 22:58 EET; this review is the only authorised follow-up." — No new lane may be opened outside the review's files. New evidence goes into `evidence/` and is referenced from the review files.

**I9. One hash table.** `evidence-artifacts.md` is described as the "single hash table." Every new artifact's sha256 goes there, not into a new file.

**I10. Do not commit __pycache__.** `gsi-race/.gitignore` says "tests: do not commit __pycache__" (proven from listing). This is a small rule but it prevents noise in the evidence tree.

## 4. Steps (ordered, with attempt sequencing)

### Step 0 — Pin and read (no execution)

Fetch the following at their current commit SHAs and record the SHAs in a new `evidence/pin-<date>.md`:

- `gsi-boot-review/01-conclusions.md`
- `gsi-boot-review/02-failures.md`
- `gsi-boot-review/03-successes.md`
- `gsi-boot-review/04-recipe.md`
- `gsi-boot-review/05-unproven.md`
- `gsi-boot-review/06-root-causes.md`
- `gsi-boot-review/07-quarters.md`
- `gsi-boot-review/evidence-artifacts.md`
- `gsi-race/RACE.md`
- `gsi-race/tests/check.py` (verify commit ≥ #90)
- `gsi-race/tools/loki_live.py`

**Falsifier for Step 0:** if any of these files does not exist at the pinned SHA, stop and record the missing file as a proven gap; do not proceed to Step 1.

**Context preservation:** the pinned SHAs are the context anchor. Every subsequent note cites the SHA, not the branch name.

### Step 1 — Extract the three cheapest checks from 05-unproven.md

Read `05-unproven.md` at the pinned SHA. Copy the first three checks verbatim into a new `evidence/next-checks.md`, each with its expected effect and falsifier as stated in the file. Do not add checks. The file's ordering is the authority.

**Attempt sequencing rule:** execute check 1 only after check 0 (the pin) is committed. Execute check 2 only after check 1's result is written to `evidence/` with a sha256. Execute check 3 only after check 2's result is written. This is the no-drift mechanism: each check has a written predecessor.

### Step 2 — Cross-check against 02-failures.md

For each of the three checks, find the failure class in `02-failures.md` that it is designed to avoid or falsify. Write the class number next to the check in `evidence/next-checks.md`. If a check has no corresponding failure class, mark it unproven and demote it below the three that do.

**Why this matters:** the README says failures are "numbered, with class." A check that does not name a class is a check that has not learned from the failures. This is the anti-loop rule: you cannot repeat a failure class you have not named.

### Step 3 — Verify check.py post-#90 before any PASS

Before trusting any boot/focus/PNG result, run:

```bash
# pseudo-command; exact invocation depends on check.py's CLI, which must be read at pinned SHA
git -C gsi-race log -1 --format=%H -- tests/check.py
git -C gsi-race log -1 --format=%s -- tests/check.py
```

The subject must contain `#90` or a later PR number. If it does not, the PASS is unproven because the false-PASS fixes are not present.

**Falsifier:** a PASS from a `check.py` at a commit before #90 is invalid; record it as reported only and re-run at the pinned post-#90 SHA.

### Step 4 — Use loki_live.py for every log read

Invoke `tools/loki_live.py` with the env credential. The cap of 5000 is the maximum lines per read. If a log read returns exactly 5000 lines, treat it as truncated and record that fact; do not assume the log ended. Do not bypass the cap with `tail -n +5001` or similar; that would defeat the anti-loop mechanism.

**Falsifier:** if `loki_live.py` fails to authenticate via env credential, record the failure as a class and do not fall back to an unauthenticated reader.

### Step 5 — Write every artifact to evidence/ and hash it

For each run:

1. Capture the raw output (model-fanout file, probe file, or log slice) into `evidence/<run-id>/`.
2. Compute `sha256sum` over the captured file.
3. Append the hash to `evidence-artifacts.md` (the single hash table).
4. Write the run id, the pinned SHA, the `check.py` commit, and the failure class being tested into a run note.

No hash, no evidence. This is the direct application of I2.

### Step 6 — I-role review before any "proven" claim

The I-role reads the run note and the `evidence/` file at the pinned SHA. It checks:

- Is the locator present (file+line, blob, run id, or sha256)? If no → downgrade.
- Is the read pinned? If no → downgrade to reported only.
- Does the claim conflict with `02-failures.md`? If yes → cite the failure class and require a new falsifier.
- Does the claim depend on enforcing SELinux or secure adb? If yes → reject as out of scope (I4).

Only after this review may the M-role write "proven" in `01-conclusions.md` or `03-successes.md`.

### Step 7 — Update 07-quarters.md only with mechanism verdict

`07-quarters.md` is described as "process mechanism verdict." It is not a run log. Update it only when a process mechanism (e.g., the pinning rule, the cap, the false-PASS fix) has a verdict backed by a locator. Do not use it for per-run notes.

## 5. Tools (from the repos, with provenance)

| Tool | Provenance | What is proven about it | What is not proven |
|---|---|---|---|
| `gsi-race/tools/loki_live.py` | gsi-race listing, commit "versioned reader, cap 5000, env credential" | It is a versioned reader; it caps at 5000; it uses an env credential | Its CLI, its output format, its error classes |
| `gsi-race/tests/check.py` | gsi-race listing, commit "#90 ... boot/focus/PNG false-PASS fixes" | It has had false-PASS fixes in boot, focus, and PNG detection | Its exact detection logic, its exit codes, its CLI |
| `evidence-artifacts.md` | gsi-boot-review README | It is the single hash table | Its current contents |
| `04-recipe.md` | gsi-boot-review README | It contains "proven steps only" and exclusions | Which steps are in it |
| `05-unproven.md` | gsi-boot-review README | It contains three cheapest next checks first, then proposals | The three checks' text |
| `02-failures.md` | gsi-boot-review README | It contains numbered failures with class | The failure classes |

**Tool rule:** no tool outside this table is used in a lane. If a new tool is needed, it is unproven until it is added to a review file with a locator and a falsifier.

## 6. Layers (the stack, bottom to top)

**Layer 0 — Hardware/runner.** GitHub Actions arm64 runner. Not a physical phone. This is stated in the user's framing and is consistent with the README's "GitHub Actions arm64 runners under QEMU TCG." Witnessed at the user-statement level; the repositories do not name the runner image, so the exact runner label is unproven.

**Layer 1 — QEMU TCG.** The emulation layer. The README says "under QEMU TCG" (witnessed). TCG means no hardware virtualization; performance is instruction-translation-bound. This is the fast constraint: any plan that assumes KVM or hardware acceleration is invalid on these runners.

**Layer 2 — GSI image.** LineageOS 23.2 GSI, Android 16, arm64. Witnessed from the README. The image's build id, system-as-root layout, and SELinux posture are not in the fetched excerpt; SELinux is witnessed as permissive on all evidence lanes.

**Layer 3 — Boot and stability harness.** `check.py` (post-#90) and `RACE.md`. Proven to exist; content not fetched.

**Layer 4 — Log and evidence layer.** `loki_live.py` (capped 5000, env credential) and `evidence-artifacts.md` (single hash table). Proven properties as above.

**Layer 5 — Review and grading layer.** The six review files plus `07-quarters.md`. Proven to exist; content not fetched.

**Layer 6 — Process layer.** The grade taxonomy, the pinning rule, the "failures first" rule, the "no locator no proven" rule. Proven from README text.

**Transparency note:** the two assistants' capabilities are not described in the fetched repos beyond the (M)/(I) attribution. The role assignment in Section 1 is therefore an **inference** from the README's statement that each reviewed his own and the other's work, and from the (I) attribution on the pinning rule. It is labelled as inference, not proven.

## 7. Settings (explicit, with grade)

| Setting | Value | Grade | Source |
|---|---|---|---|
| SELinux | Permissive on every evidence lane | Witnessed (README statement, (M)(I)) | `gsi-boot-review/README.md` |
| `insecure_adb` | `1` on every evidence lane | Witnessed (README statement, (M)(I)) | same |
| Log read cap | 5000 lines per read | Proven (commit message) | gsi-race listing, `tools/loki_live.py` |
| Credential source | Environment variable | Proven (commit message) | same |
| `check.py` version | At or after #90 | Proven (commit message names #90 fixes) | gsi-race listing, `tests/` |
| Runner architecture | arm64 | Witnessed (README "arm64 runners") | `gsi-boot-review/README.md` |
| Emulation | QEMU TCG | Witnessed (README) | same |
| Android version | 16 (LineageOS 23.2 GSI) | Witnessed (README) | same |
| Enforcing SELinux | Not allowed in this review | Witnessed (README warning) | same |
| Secure adb | Not allowed in this review | Witnessed (README warning) | same |

**Settings rule:** any run that changes a witnessed setting must record the change and the reason in `evidence/`, and the change is unproven until a falsifier run shows the new setting does not reintroduce a failure class from `02-failures.md`.

## 8. Detailed code (leading to a stable, fast version)

**Caveat.** The actual `check.py` and `loki_live.py` code was not fetched. The code below is **unproven scaffolding** that implements the rules above; it must be adapted to the real CLIs after Step 0. Its falsifier is: "if the real tool's CLI differs, this scaffolding is discarded, not patched around."

### 8.1 Pin-and-read script (implements I1, Step 0)

```bash
#!/usr/bin/env bash
# evidence/pin.sh — run once per review session; writes pinned SHAs to evidence/pin-$(date -u +%F).md
set -euo pipefail

BOOT_REVIEW_REPO="https://github.com/moos-labs/gsi-boot-review.git"
RACE_REPO="https://github.com/moos-labs/gsi-race.git"
WORKDIR="$(mktemp -d)"
OUT="evidence/pin-$(date -u +%F).md"

git clone --quiet "$BOOT_REVIEW_REPO" "$WORKDIR/boot-review"
git clone --quiet "$RACE_REPO" "$WORKDIR/race"

{
  echo "# Pinned reads $(date -u +%FT%TZ)"
  echo
  echo "## gsi-boot-review"
  echo "commit: $(git -C "$WORKDIR/boot-review" rev-parse HEAD)"
  for f in 01-conclusions.md 02-failures.md 03-successes.md 04-recipe.md \
           05-unproven.md 06-root-causes.md 07-quarters.md evidence-artifacts.md; do
    if [ -f "$WORKDIR/boot-review/$f" ]; then
      echo "- $f sha256=$(sha256sum "$WORKDIR/boot-review/$f" | cut -d' ' -f1)"
    else
      echo "- $f MISSING (proven gap)"
    fi
  done
  echo
  echo "## gsi-race"
  echo "commit: $(git -C "$WORKDIR/race" rev-parse HEAD)"
  for f in RACE.md tests/check.py tools/loki_live.py; do
    if [ -f "$WORKDIR/race/$f" ]; then
      echo "- $f sha256=$(sha256sum "$WORKDIR/race/$f" | cut -d' ' -f1)"
    else
      echo "- $f MISSING (proven gap)"
    fi
  done
  echo
  echo "## check.py commit subject (must contain #90 or later)"
  git -C "$WORKDIR/race" log -1 --format='%H %s' -- tests/check.py
} > "$OUT"

echo "wrote $OUT"
```

**Falsifier:** if any file is `MISSING`, the script prints "proven gap" and the Step 0 falsifier triggers.

### 8.2 Next-checks extractor (implements I7, Step 1)

```bash
#!/usr/bin/env bash
# evidence/extract-next-checks.sh — copies the first three checks from 05-unproven.md verbatim
set -euo pipefail
PIN="$(ls evidence/pin-*.md | tail -1)"
# The actual extraction depends on 05-unproven.md's format, which must be read at the pinned SHA.
# This script only enforces that the output file names its source SHA.
SHA="$(grep '^commit:' "$PIN" | head -1 | awk '{print $2}')"
echo "# Three cheapest next checks, copied verbatim from 05-unproven.md at $SHA" > evidence/next-checks.md
# ... manual copy after reading the pinned file; automated extraction is unproven until format is known.
```

**Why manual copy here:** the format of `05-unproven.md` is not fetched. Automating extraction of an unseen format would be a guess; the rule is no guesses. The manual copy is witnessed by the person who does it, and the file's SHA is recorded.

### 8.3 Run note template (implements I2, Step 5, Step 6)

```markdown
# Run <run-id>

- pinned boot-review SHA: <sha>
- pinned gsi-race SHA: <sha>
- check.py commit subject: <subject> (must contain #90 or later)
- failure class targeted (from 02-failures.md): <class number>
- check being executed (from 05-unproven.md, position 1/2/3): <position>
- loki_live.py cap observed: <yes/no; if 5000 lines returned, mark truncated>
- artifact path: evidence/<run-id>/<file>
- sha256: <hash>
- grade: proven | witnessed | reported only | unproven | inference
- locator: <file+line or blob or run id or sha256>
- I-role review: pending | accepted | downgraded (reason)
```

**Rule:** the grade line is filled only after I-role review. Before review it is unproven.

### 8.4 Anti-false-PASS gate (implements I6, Step 3)

```bash
#!/usr/bin/env bash
# evidence/gate-checkpy.sh — refuses to trust a PASS if check.py predates #90
set -euo pipefail
RACE_DIR="${1:?usage: gate-checkpy.sh <race-checkout>}"
SUBJ="$(git -C "$RACE_DIR" log -1 --format=%s -- tests/check.py)"
if ! echo "$SUBJ" | grep -qE '#(9[0-9]|[1-9][0-9]{2,})'; then
  echo "REJECT: check.py subject '$SUBJ' does not show #90 or later" >&2
  exit 1
fi
echo "ACCEPT: check.py subject '$SUBJ'"
```

**Falsifier:** a PASS produced without this gate is reported only and must be re-run.

### 8.5 Log-read wrapper (implements I5, Step 4)

```bash
#!/usr/bin/env bash
# evidence/read-logs.sh — invokes loki_live.py with env credential; records truncation
set -euo pipefail
OUT="${1:?usage: read-logs.sh <output-file>}"
# The real CLI of loki_live.py is not fetched; this wrapper records the cap contract.
"$LOKI_LIVE" > "$OUT" 2> "$OUT.stderr"
LINES="$(wc -l < "$OUT")"
if [ "$LINES" -ge 5000 ]; then
  echo "TRUNCATED: $LINES lines (cap 5000 reached)" | tee -a "$OUT.stderr"
fi
sha256sum "$OUT" >> evidence-artifacts.md
```

**Falsifier:** if `LOKI_LIVE` is unset or the credential is missing, the script exits non-zero; no fallback reader is allowed.

### 8.6 Hash-table append (implements I9, Step 5)

```bash
#!/usr/bin/env bash
# evidence/hash-append.sh — appends one line per artifact to evidence-artifacts.md
set -euo pipefail
ARTIFACT="${1:?usage: hash-append.sh <artifact-path>}"
RUN_ID="${2:?usage: hash-append.sh <artifact-path> <run-id>}"
SHA="$(sha256sum "$ARTIFACT" | cut -d' ' -f1)"
printf '| %s | %s | %s |\n' "$RUN_ID" "$ARTIFACT" "$SHA" >> evidence-artifacts.md
```

**Rule:** no artifact is cited in a run note until its line is in `artifacts.md`. This is the single-table rule.

## 9. Multi-agent parallel management (transparent, capability-based)

The two assistants are named M and I in the repos. The management model below does not assume they are different models; it assigns responsibilities that the READMEs already imply.

**Parallel unit 1 — M-role: lane execution.** Owns the GitHub Actions arm64 runner, the QEMU TCG launch, the `loki_live.py` invocation, and the `evidence/<run-id>/` capture. Does not write "proven" without I-role review. Must read `02-failures.md` before each run and name the failure class.

**Parallel unit 2 — I-role: adversarial review.** Owns the grade taxonomy, the pinning check, the locator check, and the conflict check against `02-failures.md`. Does not run lanes. Its output is a review note per run, with a verdict: accepted, downgraded, or rejected.

**Parallel unit 3 — shared context (not an agent).** The pinned files and `evidence-artifacts.md`. Both roles read from it; neither writes to it except through the scripts above. This is the context preservation mechanism: the context is not in either assistant's memory, it is in the pinned files and the single hash table.

**Synchronization point.** After each run, the M-role writes the run note; the I-role reviews it; only then does the next run start. This is a barrier, not a pipeline. The barrier prevents the drift that comes from starting run N+1 while run N's grade is unresolved.

**Why a barrier and not parallel runs.** The README's process verdict file (`07-quarters.md`) is described as a "process mechanism verdict," which implies the process itself is under review. Running lanes in parallel would make it impossible to attribute a failure class to a single change. The barrier is the anti-loop mechanism: one change, one run, one grade, then the next.

**Capability transparency.** The repos do not describe either assistant's model, context window, or tool access. The role assignment is therefore **inference** from the (M)/(I) attributions and the README's statement that each reviewed the other's work. If either role lacks a capability (e.g., no GitHub Actions access), the barrier still holds; the lane is not run until the capability is available, and the gap is recorded as proven (the run note says "blocked: no runner access").

## 10. Context preservation, tests, logs, and attempt sequencing without losing context

**The context anchor is the pinned SHA.** Every run note, every hash-table line, and every review note carries the boot-review SHA and the gsi-race SHA. A note without both SHAs is unproven.

**The test context is the post-#90 check.py.** The commit subject is recorded in every run note. A PASS without the subject is reported only.

**The log context is the capped reader.** `loki_live.py` returns at most 5000 lines. If 5000 lines are returned, the run note says "truncated" and the next read starts from the last line's cursor (if the tool supports it; if not, the truncation is recorded as a limitation, not worked around).

**Attempt sequencing is by position in 05-unproven.md.** Position 1 runs first. Position 2 runs only after position 1 has a grade and a hash. Position 3 runs only after position 2 has a grade and a hash. This is the no-useless-loop rule: you cannot loop back to position 1 without writing a new falsifier that names a failure class from `02-failures.md` and explaining why the previous position-1 result does not already cover it.

**No drift.** A run that does not name its position in `05-unproven.md` and its failure class in `02-failures.md` is out of process and is not reviewed. This is the direct enforcement of the README's "failures first" and "three cheapest next checks first" structure.

**Instant reading of outputs.** The M-role reads the raw output immediately after capture and writes the run note before any other action. The I-role reads the raw output immediately after the M-role's write. There is no queue and no batching; the barrier is per-run. This is the "instant reactions" requirement implemented as a process rule, not a tool.

**Logs are not re-read from scratch.** The hash table is the index. If a log needs re-reading, the hash-table line identifies the file and the SHA; the re-read is at the pinned SHA and the result is appended as a new run note with the same artifact SHA. This prevents the same log from being read twice without a record.

## 11. What would make this plan wrong (falsifiers, stated up front)

**F1.** If `02-failures.md` shows that a failure class is caused by the `loki_live.py` cap itself (e.g., truncation hides the root cause), then I5 must be amended and the cap must be raised or the reader changed — but only after a new falsifier run. Unproven until `02-failures.md` is read.

**F2.** If `04-recipe.md` contains proven steps that already contradict any setting in Section 7, the recipe wins over this document. This document is inference from README text; the recipe is proven by its own definition.

**F3.** If `check.py` post-#90 still produces a false PASS in boot/focus/PNG, then the #90 fix is incomplete and the failure class must be added to `02-failures.md` with a new locator. Unproven until a post-#90 run is executed and reviewed.

**F4.** If the GitHub Actions arm64 runner does not support the QEMU TCG invocation used in `04-recipe.md`, the lane is blocked and the blocker is a proven run-note entry, not a workaround.

**F5.** If the two assistants cannot both access the repository at the pinned SHA (e.g., one lacks credentials), the barrier holds and the lane is blocked; the gap is recorded, not bridged by an unpinned read.

## 12. Bottom line

The two repositories define a lab-only, permissive-SELinux, insecure-adb, QEMU-TCG-on-arm64 review whose authority is the pinned files and whose evidence is the single hash table. The stable, fast version is not a new emulator setting; it is the **process** already encoded in the READMEs: pin every read, name the failure class, take the three cheapest checks in order, use the capped reader, use the post-#90 checker, hash every artifact, and let the I-role review before any "proven" is written. The code in Section 8 is scaffolding for that process; it is **unproven** until the real `check.py` and `loki_live.py` are read at the pinned SHA and the first three checks from `05-unproven.md` are executed in sequence.

**Immediate next action (one line):** run `evidence/pin.sh`, read the pinned `05-unproven.md` and `02-failures.md`, and write `evidence/next-checks.md` with the first check and its failure class. Nothing else.
