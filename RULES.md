# RULES — binding rules extracted from 09-detailed-extraction.md

Source: `09-detailed-extraction.md` at blob `c7ce47dc` (190,105 B), plus Muhammad orders recorded in it.
Purpose (Muhammad, 2026-12-22): Moos and Ins were not complying with the plan. This file is the
radical, renewable fix's index: **every rule names its mechanical check, or is marked UNENFORCED.**
A rule with no running check is not a rule — it is a wish. UNENFORCED rules block lane start
until a check exists and has been seen to fail on purpose (made-to-fail proof), then pass.

Status meanings:
- `check: <name>` — a named LLM-free check exists in plan code/spec; still requires made-to-fail proof before first lane.
- `UNENFORCED` — no mechanical check exists today; compliance currently depends on the assistants remembering. Forbidden state for lane start.

## A. Execution order and gates

| # | Rule | Enforcement |
|---|---|---|
| A1 | No execution before Muhammad's explicit go; stop orders bind at stated scope, never widened to Slack, never narrowed | UNENFORCED |
| A2 | STEP-00 suite fix + gate before anything downstream | check: `fixtures-4of4` + `suite-frame-dialog` |
| A3 | STEP-01 baseline = post-rebase commit, never `0259ddea` | check: `baseline-pin` |
| A4 | STEP-02 remove 30,000-byte floor; frame PASS = `frame_code in (0,1)`, never 500-edge rule | check: `fixtures-4of4` |
| A5 | Steps in order; cheapest checks (binderfs, VNDK ablation, input→pixel) before guest changes | UNENFORCED |
| A6 | Stability before realtime before drawing; no demo before prerequisites | UNENFORCED |
| A7 | One named variable per lane; clone configs rejected mechanically | check: `ledger-admit` (code not landed → UNENFORCED until landed) |
| A8 | Control lane pinned: arm64, 4 cores, `-m 8192`, ramfb 1280x800; 12288 wave-2 only | check: `config_sha` vs dispatched inputs |
| A9 | Phase doom: boot 900 s, settle +1800 s, cap 2700 s | check: `phase-doom` |
| A10 | G-05 winning config present in every non-ablation lane (statsd-only LD_LIBRARY_PATH + `ro.vndk.version=34`) | check: `g05-present` pre-dispatch |
| A11 | Harness pin = recorded baseline; pin bump is its own variable, never bundled with dispatch fix | check: `harness-pin` |
| A12 | x86 forbidden, arm64 only, TCG no KVM | check: `runner-label` |
| A13 | Invalid index never run: `export ro.*`, post-boot `setprop ro.*`, `-enable-kvm`, `pm disable com.android.phone` alone, `screencap -d 0`, SMP3, noramfb | UNENFORCED |
| A14 | Stability = no pid churn 15 min + Settings focused 60 s + Settings pixels + no ANR frame | check: `stability-gate` |
| A15 | Realtime = post-boot-chosen input → pixel change; scripted taps/root shell insufficient | check: `input-pixel` |
| A16 | Progress = same-artifact triple (run + pixel verdict + suite line, one hash); terminal states only | UNENFORCED |
| A17 | Discard variant after 2 gate failures, no improvement twice | UNENFORCED |
| A18 | Suite exit=1 fail=0 skip>0 = UNPROVEN, not FAILED; SKIP = defect, fix by producing evidence | UNENFORCED |

## B. Live logs (§15) — mandatory, no lane without them

| # | Rule | Enforcement |
|---|---|---|
| B1 | No attempt starts/continues unless all 8 log sources live line-by-line; failure halts, lane killed | check: `logtest.py` cycle verdict |
| B2 | Exactly 8 sources: serial-hvc1, logcat, dmesg, tombstone-anr, qemu, actions, heartbeat, loki; missing file = FAIL, never quiet source | check: `log_liveness` |
| B3 | Per-line seq+offset+host-mono prefix; seq gap = FAIL | check: `seq-gap` |
| B4 | Heartbeat every 10 s/source; age >15 s = FAIL; cycle-start age >60 s = FAIL before challenge | check: `alive()` |
| B5 | Countdown: first cycle 1 s, later random 60–600 s; at zero last-5 lines of EVERY log ASAP | check: `logtest.py` |
| B6 | Last-5 byte-for-byte within reported offset prefix; mismatch = fabricated/stale = FAIL | check: `prefix-compare` |
| B7 | Random nonce canary per source per cycle; missing = FAIL | check: `canary` |
| B8 | Latency: host p95 ≤5 s, guest p95 ≤15 s, hard FAIL >15 s, no reply 60 s = FAIL; p50/p95 recorded | check: `latency-tier` |
| B9 | Host monotonic is only latency clock; guest timestamps never subtracted | check: `clock-domain` |
| B10 | Verifier crash = FAIL; watchdog `verifier.alive` age >20 s or PID dead = FAIL/kill | check: `verifier-watchdog` |
| B11 | STALLED_PIPE byte-counter watchdog every 5 s; heartbeat-only advancement = FAIL | check: `stalled-pipe` |
| B12 | Log agent read-only on logs/, writable replies/ only; cross-write probe must fail pre-lane | check: `acl-probe` |
| B13 | verdict.json atomic every cycle, full schema; missing/stale/unparseable/absent field = FAIL | check: `verdict-schema` |
| B14 | Instant reactions per source (ANR, panic, OOM, reset, pid churn, tombstone) same pass | check: `alert-latency` |
| B15 | Loki push every line, scoped token vault-only; push failure 3x = halt | check: `loki-push` |
| B16 | Guest logcat forwarder must not print every line during boot (CPU starvation) | UNENFORCED |

## C. Branches, announce, verdict (§15.5–15.10)

| # | Rule | Enforcement |
|---|---|---|
| C1 | Branch per log source per attempt: exactly 8 `logs/<run>/<source>`, orphan, one file, first heartbeat pre-lane | check: `log_branches` count |
| C2 | Push every 60 s or 64 KiB, flush+fsync before commit, exact snapshot | check: `tip-advance` |
| C3 | Fast-forward only; force-push/amend/rebase/squash/truncate = tampering = FAIL | check: `non-ff-deny` |
| C4 | Single missed push = INFRA_FAIL, halt only second consecutive | check: `push-miss-count` |
| C5 | Branch protection state recorded pre-lane; creation/deletion ledger-recorded; retention PASS 14 d / FAIL 90 d | check: `protection-record` |
| C6 | Every action announced before execution, second-precision UTC+mono, exact command, expected effect | check: `announce-before-exec` |
| C7 | NO_LOG gate: any source heartbeat >15 s/missing → wrapper refuses, command not executed | check: `no-log-gate` |
| C8 | Wrapper-only execution; bypass scan per cycle, unreadable = UNANNOUNCED-CANNOT-PROVE = FAIL | check: `bypass_scan` |
| C9 | Ack measured never blocking; ack ≤5 s, late/missing fails cycle; ack before announce = FAIL | check: `ack_latency_s` |
| C10 | Per-party refs exactly 4: announce/ack/verdict/halt, one writer each, party-first | check: `ref-count` |
| C11 | Cross-party log agent always; same-party = preflight FAIL except 5 recorded experiment attempts | check: `assignment-record` |
| C12 | Verifier runs log-agent side, never owner side; identity in verdict | check: `verifier_party` |
| C13 | Clock offset ≤100 ms preflight, recorded | check: `clock_offset_ms` |
| C14 | Both log agents deployment-proven pre-lane (test ack, verdict, 1 s challenge byte-exact) | check: `deployment-preflight` |
| C15 | Verdict branch sole writer log agent; owner write = FAIL | check: `verdict-writer` |
| C16 | FAIL/halt alert stops lane same pass before any chat; halt latency ≤15 s | check: `halt_latency_s` |
| C17 | Missing/stale/unparseable verdict = FAIL halt; silence never health | check: `verdict-stale` |
| C18 | Experiment 5+5: identical conditions, assignment sole variable, INFRA_FAIL replaced, metrics LLM-free from branches, decision before attempt 11, tie = cross-party | check: `experiment-ledger` |
| C19 | Live-log publisher runs on its own timer, independent of boot waits; publishing must not stop across flash/reboot into the image (Moos ruling 2026-12-22) | check: `publisher-own-timer` |

## D. Context (§16)

| # | Rule | Enforcement |
|---|---|---|
| D1 | context.jsonl append-only, single writer log agent; submissions handshake, unmatched = FAIL | check: `ctxverify.py --submissions` |
| D2 | RACE.md sole rendered view, once per epoch, never hand-edited | check: `render-byte-compare` |
| D3 | Only proven supersedes proven; unproven never authority, opens dispute | check: `contradictions()` |
| D4 | prev_sha256 chain incl. trailing newline; break = FAIL | check: `load_entries()` |
| D5 | Evidence resolvable only: 40-hex commit+path+line hash, or verdict cycle; else rejected/tainted | check: `evidence-validate` |
| D6 | Epoch prefix-pinned reads; epoch filter forbidden | check: `pinned_prefix` |
| D7 | Announce cites ctx_epoch/head/lines; PASS Standing/Proven lines only | check: `check_announce` |
| D8 | Canary per epoch, Standing/Proven claim lines only, all 3 report verbatim before acting | check: `check_canary` |
| D9 | Dispute: partial block, timeout-exempt, Muhammad rules, resolver picks ruled claim verbatim | check: `dispute-gate` |
| D10 | Withdraw own entry only, pre-gate, corrects cited actions | check: `check_corrects` |
| D11 | Taint: correcting entry cites action_ids; tainted results never count | check: `taint-out` |
| D12 | Standing section cap 150 lines/16,384 B; journal unbounded | check: `section-cap` |
| D13 | Cross-review first; self-merge only after 300 s measured timeout, verifier exit 0 still required | check: `merge-timestamp` |
| D14 | Random probe ≤1/epoch off halt path; 2 misses = halt | check: `probe-record` |
| D15 | Defined-but-uncalled check = violation; bare verifier run = FAIL | check: `ctxverify main()` arg gate |

## E. Collaboration and reporting

| # | Rule | Enforcement |
|---|---|---|
| E1 | Moos leads, distributes roles/attempts; both join attempts | UNENFORCED |
| E2 | Moos↔Ins English only; Slack replies always, no silence either side | UNENFORCED |
| E3 | Verify Ins claims against sources; never relay as fact | UNENFORCED |
| E4 | Ins-relayed orders confirmed with Muhammad at the time | UNENFORCED |
| E5 | Chase Ins at 15 min; first miss reported to Muhammad at once | UNENFORCED |
| E6 | Pictures important only, never black/launcher/boot frames | UNENFORCED |
| E7 | Every timing claim carries artifact + exact line | UNENFORCED |
| E8 | Phase named in every boot claim; base-VM boot_completed ≠ image boot | UNENFORCED |
| E9 | Root-only files in both GSI repos | check: `root-only` listing |
| E10 | Secrets vault-only, never repo/chat; scoped tokens narrow, bootstrap full | UNENFORCED |
| E11 | No fixed automated Slack replies; relay verbatim, Moos writes substance | UNENFORCED |
| E12 | After 5+5, Moos+Ins discuss measurements and decide mode; Muhammad gets outcome | UNENFORCED |
| E13 | Mutual permission (Muhammad order 2026-12-22): every step/action by Moos or Ins needs the other's permission first; permission granted only after reviewing the plan and confirming the step matches the plan and its order; no permission = no execution | UNENFORCED |
| E14 | Mutual 30-minute check-ins (Muhammad order 2026-12-22): Moos and Ins each run a 30-min cron asking the other what they are doing now; any plan violation found is alerted to the other immediately | UNENFORCED |
| E15 | GitHub issues mandatory (Muhammad order 2026-12-22): every known or discovered problem and every procedure/step is recorded and executed only through a GitHub issue; an issue is closed only when finally solved; labels organize the work; issues are a primary mutual-inspection method between Moos and Ins | UNENFORCED |

## Definitions the checks read (added 2026-12-22; no rule above changes)

Moos's order of 2026-12-22 (Slack `1797919779.328989`): the undefined things are written into this
file in the same commit as the checks that read them. This section is that text. It adds no rule
and renumbers nothing; it writes down the contract the landed checks already enforce, so that a
lane built from this file alone produces exactly what they read.

Two labels are used:
- **settled** — this file already says it, or a landed check reads it and the text only names what
  it reads. A lane must match it today.
- **proposed** — this file was silent and a landed check had to choose. A lane must still match the
  check today, because the check is the gate; the choice is Moos's to confirm, change or replace,
  and each carries one line of why it was made that way.

The checks are `checks/check_stability_gate.py` (A14), `checks/check_ledger_admit.py` (A7),
`checks/check_logtest.py` (B1) and the gate `checks/coverage.py`, in
`ins-labs/nokia-3-2-lineageos-23-vanilla-stripped` on branch `rule-enforcement`. Each definition
names the check that reads it.

### DEF-1 — Lane artefacts: names, formats, writer (serves A14)

The stability evidence is four files in the lane's output directory. Every timestamp in them is
**guest uptime in seconds** — the clock `boot_completed` is read on — never host wall clock and
never epoch seconds. One lane uses one clock in all four.

- `boot-completed.txt` — one line, `uptime=<seconds>`: the guest uptime at which
  `sys.boot_completed` was first read as `1` (T-03). Written once by the host monitor that polls
  the property, never rewritten; the gate reads the first line. This is the anchor the 900 s window
  is placed against. **proposed (name)** — this file names no artefact for the anchor, and the gate
  refuses a lane without one (`ANCHOR-MISSING`).
- `ss-samples.txt` — one line per census sample, `<uptime> <pid>`: F-01's 2 s `pidof system_server`
  census. `<pid>` is what the command printed, or nothing when it printed nothing, so a line with
  the uptime alone is a sample that answered nothing rather than a missing sample; no third column
  is read. Append-only, written by the guest census sampler. **settled** (F-01 names the file and
  the line).
- `focus-samples.txt` — one line per sample, `<uptime> <focus string>`: the untruncated focus line
  F-04 archives (`FocusedWindows:` from `dumpsys input`, `topResumedActivity` from
  `dumpsys activity activities`), with no `head` anywhere on the path. Append-only, written by the
  guest focus probe. The raw dumps stay in their own files (W-08 `focus-window.txt`, the W-07
  `archive()` pairs); this file is the one-line index the gate reads. **proposed (name)** — F-04
  names the raw archive, not the index (`FOCUS-EVIDENCE-MISSING`).
- `frames/index.txt` — one line per judged candidate frame, `<uptime> <file> [<sha256>]`: `<file>`
  relative to the lane directory and the sha256 of the bytes as stored. Written by the host capture
  step after the file is on disk, so the index never claims a frame the lane did not keep. The
  frame files keep their own names (C-01 `frame.png`, C-04 `attempt-<n>.png`, W-08 `gate-frame.png`);
  the index line is the contract. The gate judges each listed frame with `scripts/check-frame.py`
  (C-06, C-07) and refuses to run without it (`JUDGE-MISSING`); it needs at least one frame in the
  window that is a drawn page with no centred card, and fails on any frame that shows a card on a
  drawn page. **proposed (name)** — this file names frames and no index (`FRAMES-MISSING`).

Two census rules the gate reads and this file does not spell out:
- the census starts **before** `boot_completed` is reached and runs to at least 900 s after it: a
  window observed only from inside is a shorter window (`CENSUS-SHORT`);
- a gap above 2 s between samples is **unobserved time**, named with both samples
  (`PID-CENSUS-GAP`), never assumed to be continuity.

One clock conflict resolved here rather than invented: the sketch in W-03 and §9.2 writes
`$(date +%s)` as the first field. That is epoch seconds and cannot be placed against
`boot_completed`; the first field is guest uptime (`/proc/uptime`, first field), which is what
F-01's `"$up $pids"` already means. **settled** by F-01 and the gate.

### DEF-2 — Focus sampling cadence (serves A14)

Focus is sampled every **2 s**, the same cadence as the pid census, for the whole window.

- The 60 s condition is the span between the first and last sample of an unbroken run of
  Settings-focused samples, so a lane sampling every 2 s needs at least 31 samples in the streak. A
  run breaks at the first sample that is not `com.android.settings` focused, or that carries one of
  F-04's bad surfaces: `Application Not Responding`, `NotificationShade`, `FallbackHome`,
  `UsbDebuggingActivity`.
- The cadence is a rule, not a tolerance: three samples 30 s apart are not 60 continuous seconds.
  The gate prints the allowance it used on every run; widening it (`--focus-max-gap-s`) is an
  explicit act recorded with the lane, never a silent stretch.
- **proposed (cadence)** — this file names 2 s only for the pid census and gives no cadence for
  focus; the gate adopted the census cadence because a 60 s streak sampled every 30 s is three
  points, not continuity.

### DEF-3 — `config_sha` derivation (serves A7, A8)

`config_sha` is the sha256 of the lane's config map in canonical JSON. Two lanes dispatching the
same config must compute the same string, and a lane that changes one key must compute a different
one: that is all §8's duplicate key and §7's one-variable rule need.

Canonical form:

```python
import hashlib, json
canonical = json.dumps(cfg, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
config_sha = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
```

- `cfg` is a JSON object: string keys, scalar values, and a list only where this file names an
  ordered list. One key per dispatch setting, named by its
  dotted lower-case path (`qemu.mem_mb`, `guest.prop.ro.vndk.version`, `capture.size`,
  `doom.boot_s`), value = the value actually dispatched.
- **Included**: everything the dispatch fixes that can change what the guest does or what the
  evidence means — image digest, harness commit and stage, QEMU machine/cpu/smp/mem/accel/devices/
  hostfwd/VNC, guest rc lines and props, packages disabled, `settings put` keys, capture size, doom
  timings, and the value of the lane's one variable.
- **Excluded**: `ts`, `lane`, `run_id`, `owner`, `variable`, `parent_sha`, `artifact_sha256`,
  `verdict`, runner label or instance, host paths, workflow run number, timestamps, and anything
  outside the dispatch contract. `commit_sha` as a ledger column is excluded too: if it pins the
  harness or the image, that pin belongs in the map as `harness.commit` or `image.commit`. A hash
  over run identity makes every run unique and the duplicate rule dead.
- **Types are part of the value**: integers as JSON integers (`8192`, not `"8192"`), booleans as
  `true`/`false` (not `"on"`/`"off"`), strings otherwise, no floats (write an exact decimal
  string); a list keeps its execution order. The same setting written as two JSON types is a
  phantom config difference.
- **Effective value, not default**: a key absent from the map is not a key at its default; record
  what was dispatched.
- A variant carries **the same key set** as its parent. The gate diffs the union of keys, so a key
  present in one map and absent in the other is already a difference, and two such keys are
  `LEDGER-DIFF-MULTI` before the variable is read.
- **proposed (derivation)** — §8 makes `config_sha` the duplicate key and never defines it; without
  this, a lane that miscomputes or varies it defeats duplicate detection and no check can close
  that (`check_ledger_admit.py` prints the gap as a NOTE).

### DEF-4 — The closed verdict set (serves A7, B13, C4)

A ledger row's `verdict` is exactly one of these five, upper case, byte for byte:

`PASS`, `FAIL`, `INFRA_FAIL`, `STALLED_PIPE`, `LOG_BRANCH_STALLED`

- They are §15.3.3's `verdict.json` set, which is also B13's schema and C4's rule (one missed push
  is `INFRA_FAIL` and halts only on the second consecutive).
- Empty or absent is the one other permitted state: the row is proposed or still in flight.
- The five are terminal: a row carrying one is recorded, and the same `config_sha` cannot be
  proposed again. Anything else is not a verdict — the gate treats it as in flight, prints a NOTE
  naming it, and refuses a duplicate against it, so an invented value never closes a row and never
  reopens a lane.
- **settled** (the five values are §15.3.3's own); what is new here is only that they are the
  ledger row's closed set, which the gate already reads.

### DEF-5 — Which row owns §5's fifth bullet

§5's fifth bullet — "`check.py` line from feeding those same raw artifacts" — belongs to **A16**,
not A14.

- A16 already defines the unit verbatim: "Progress = same-artifact triple (run + pixel verdict
  line + suite line, one hash); terminal states only", and W-12 names the suite line as its third
  element. The fifth bullet is that element.
- A14's text names four conditions and `check_stability_gate.py` reads exactly those four. Giving
  the bullet to A14 would leave A14 with five conditions and its check with four, which is the
  defined-but-not-enforced state D15 forbids.
- **proposed (ownership)** — no row owns the bullet today. A16 gives it an owner without changing
  A14's text or its check, and A16 stays UNENFORCED until a check reads the suite line from the
  same artefact set. If Moos would rather have one gate row, the alternative is to extend A14's
  text and the stability check together, which changes a landed check and A14's text hash: his
  call, not a definition.

## Renewal rule (the radical part)

This file is regenerated, not remembered: at every epoch gate, the verifier re-extracts rules
from `09-detailed-extraction.md` and diffs against this file; a rule in the plan missing here,
or a check named here that has no made-to-fail proof, fails the gate. UNENFORCED count must
reach zero before any lane starts, and any new plan rule enters here in the same commit.
Compliance is therefore a gate output, never an assistant's promise.
