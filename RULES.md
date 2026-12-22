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
| A14 | Stability = no pid churn 15 min + Settings focused 60 s + Settings pixels + no ANR frame | check: `stability-gate` (code not landed → UNENFORCED) |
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

## Renewal rule (the radical part)

This file is regenerated, not remembered: at every epoch gate, the verifier re-extracts rules
from `09-detailed-extraction.md` and diffs against this file; a rule in the plan missing here,
or a check named here that has no made-to-fail proof, fails the gate. UNENFORCED count must
reach zero before any lane starts, and any new plan rule enters here in the same commit.
Compliance is therefore a gate output, never an assistant's promise.
