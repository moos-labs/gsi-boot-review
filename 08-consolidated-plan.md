# 08 — Consolidated execution plan (Moos leads, Ins executes)

**Status: PLAN ONLY.** Execution (lanes, runners, guest changes) remains stopped
pending Muhammad's explicit go (2026-12-22 02:58 EET: race over, goal
unachieved, Moos leads, Ins executes under Moos; synthesis authorised,
execution still awaits his word).

**Goal, in Muhammad's order:**
1. **Stable** — responsive UI, **no ANR dialog**, no framework pid churn for
   15 min after `boot_completed`, Settings focused 60 continuous seconds,
   screencap pixels show the Settings surface.
2. **Absolute direct live control** — see the screen as it happens and act on
   commands chosen *after* boot; proof = one input event → visible pixel
   change in the next captured frame.
3. Drawing last, only after 1 and 2 pass.

**Subject:** original LineageOS 23.2 GSI (Android 16, arm64, A-only vanilla,
`ins-labs/lineageos-23.2-gsi-libhwui-fix` v2026.05.24, SHA gate untouched)
under QEMU TCG (no KVM) on GitHub Actions arm64. x86 forbidden.

## Sources used, with coverage (plans-README.md labels)

| Source | Coverage | What was taken |
|---|---|---|
| `01-conclusions.md` … `07-quarters.md`, `04-recipe.md` | evidence record | ground truth, recipe, falsifiers |
| `plans-moos-round3-kimi-browser.md` (81,340 B) | full read, verified | baseline discipline, ledger, gates, anti-loop |
| `plans-moos-retry-deepseek-browser.md` (57,574 B) | full read (22 chunks), verified | pid-keyed re-arm framing, abandon-TCG criteria |
| `plans-moos-round3-qwen-browser.md` (77,318 B) | partial disclosed, verified values | same-artifact triple, config-hash diff, wave order |
| `plans-moos-round3-zai-browser.md` (175,262 B) | partial disclosed, verified values | state/artifact tree, heartbeat, layer contracts |
| `plans-moos-retry-grok-browser.md` (82,381 B) | named omission (RACE.md indexed), verified values | doom 1800 s, 1280×800 capture, ledger.py sketch |
| `plans-moos-round3-openrouter-glm-5.3-free.md`, `…-nemotron-3.5-super-vl-free.md`, `plans-moos-round3-gemini-3.8-flash.md` | no read claim (stricter test; portion+verification columns stand) | convergent recommendations only, where they agree with verified sources |
| `plans-moos-retry-gemini-browser.md` | named omission, tail-truncated disclosed | nothing load-bearing |

Material labelled `no read claim` in the index was **not** used as evidence;
where a recommendation appears below it is either in the evidence record or
convergent across verified-coverage plans. Every proposal is **unproven until
a lane produces the named artifact**.

## 1. Ground truth

### Proven (artifact/code locator exists)
- Boot config in public code: vendor rc
  `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` (statsd only) +
  `ro.vndk.version=34`, `.github/workflows/boot-test.yml` branch `v53-arm64`
  of `moos-labs/gsi-boot-test`. All successes under `insecure_adb=1` +
  SELinux permissive — lab recipe, not shippable.
- Repeated `boot_completed` (bridge issue #1 LIVE-READY). Boot spread proven
  as observation: 305.570238 vs 501.549596 (196 s); recent lanes ~650–765 s
  guest (reported).
- Display renders: wallpaper frame 350,725 B, 1280×800, sha256
  `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771`,
  run `50829786045`. Capture works; pixel judgement was broken; frame
  transport unexercised.
- **Stability rejected:** framework pid changed 3× in uptime 896–1392
  (5874→none→8857→none→11929, run `50829786045`); inference: 17 of 18
  window-loop attempts aimed at a replaced framework. ANR dialog focused on
  all five Moos lanes 2026-12-21 22:11 EET.
- `scripts/lib.sh` feed defect on harness branches (blob `eea2b9e7bec5`,
  line 819); fix on main (`feed_size()` 813–815, blob `73e8649f`).
- `check.py` false-PASS kills executed (blob `1e29023f`); suite exit =
  fails+skips, exit=1 normal with standing SKIPs.
- Gear-icon PNG 16,641 B sha256 `727f0f04…` is **not** an About page.

### Witnessed only
- Muhammad-chosen ping executed live; guest internet; About picture with
  LineageOS version seen live. No archived log lines published.

### Unproven (each with falsifier in §7)
- Causal claim: statsd-LD + vndk34 works *because* of missing VNDK v36 APEX /
  linkerconfig crash. Falsifier: ablation pair (§4, check 2).
- Realtime screen+control. Criterion: input → pixel change.
- Settings page drawn+captured; pid-keyed reset; binderfs thesis (falsified
  as frame-rejection cause, alive only for system_server restarts);
  broader-LD vendor poisoning (reported only, no run id).
- All QEMU/guest tuning: cortex-a76/a57, SVE off, GICv3, tb-size,
  virtio-blk cache/aio, ramfb vs virtio-gpu, skiagl/30 Hz, dexopt off,
  delayed host-adb, low-RAM props, wider package disabling.
- Disproven: `screencap -d 0`; `pm disable com.android.phone` alone;
  SMP3 (never completed); removing ramfb (broke UEFI boot, Moos-side).

### Root causes the process must kill (06-root-causes.md, 07-quarters.md)
1. No variable ever isolated — five clone lanes re-measured one ANR storm.
2. Carried labels acted on without re-reading live source (meta-defect).
3. Window loop aimed at a replaced framework.
4. Probe output never archived/versioned; suite fed summaries, not raw
   artifacts; frames judged by size/sha, never opened.
5. Quarters rewarded pasteable grader work over guest artifacts.

## 2. Command structure

- **Moos leads:** owns this plan, lane queue, config registry, verdicts,
  merges of Ins's PRs, reporting to Muhammad. Moos's context window is the
  larger one; Moos holds the ledger and the decision log.
- **Ins executes:** implements assigned steps on per-task branches, runs
  assigned lanes/checks, returns raw artifacts + one-line verdicts. Ins does
  not self-merge; Moos reviews and merges at a clean round (merger ≠ author
  stands). Ins reports blockers within 15 min, never silence.
- **One owner per deliverable**, named in the ledger before work starts.
  Only the owner posts the result; contradiction requires an artifact.
- Every dispatch states: scope + allowed paths, forbidden areas, acceptance
  test, checkpoint ≤15 min, result ≤1 h. "Done" = tests green + diff matches
  brief + artifact hash recorded — never a report alone.

## 3. Pinned baseline (control lane — change nothing silently)

From `04-recipe.md` (proven run `50829786045`):

```
image      ins-labs/lineageos-23.2-gsi-libhwui-fix v2026.05.24 (SHA gate)
harness    head 0259ddea, branch harness/win-capture-order-probe, stage=control, wincap=on
QEMU       -machine virt -cpu max -smp 4 -m 8192 -accel tcg,thread=multi
           ramfb, virtio-blk-pci, virtio-net-pci hostfwd 5555/5554,
           qemu-xhci + usb-tablet + usb-kbd, VNC 127.0.0.1:1
guest      vendor rc: export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64
           ro.vndk.version=34; wizard disabled, provisioned settings
           insecure_adb=1 + SELinux permissive (lab only)
capture    1280x800 (pixel checker calibrated here; 800x500/density120 is a
           later separate variable needing its own fixtures)
doom       1800 s guest (900 s killed near-boot lanes; Grok retry, named
           omission — adopted as process setting, not a guest claim)
```

Rules: qcow2 overlay only, image bytes never modified; never SMP3; never
remove ramfb; RAM 12288/6144, GICv3, cortex-a76, sve=off, tb-size,
cache=unsafe/aio, virtio-gpu, `-display none` are **variables**, each alone
against this control.

## 4. Ordered execution

### Step zero (before any lane; cheapest known-good, already written)
Owner: Ins executes, Moos verifies.
1. Rebase harness branches onto main `scripts/lib.sh` (`feed_size`) and main
   `harness-win.sh` window test (`settings_resumed`, line 369).
2. Version the focus probe in-repo; raw output archived, no `head` truncation
   on evidence paths (kills failure M-5).
3. Re-run probe unchanged on control config; feed the raw artifact to
   `check.py` (recipe step 9, previously NOT DONE).
Gate: same-artifact triple exists for the control lane (run id + pixel
verdict line + suite line on one artifact hash).

### Three cheapest checks, in order (05-unproven.md) — before any tuning
1. **binderfs census** (Ins): in live shell,
   `mount | grep -E 'binder|ashmem'` + kernel `CONFIG_ANDROID_BINDERFS`.
   Settles binderfs thesis for system_server restarts.
2. **vndk counterfactual pair** (Moos lane + Ins lane, same checks):
   one lane `ro.vndk.version=34` removed, one restored. Settles necessity.
3. **Input→pixel** (after stability work starts, §6): one input event, next
   frame must differ. Only proof of realtime.

### Wave 1 — guest stability (the actual blocker)
Control lane in every wave; exactly one named variable per other lane;
config-hash diff enforced by ledger (rejects clone configs mechanically).
Order by information gain:
1. **pid-keyed re-arm** (first guest change; DeepSeek full-read + Grok
   named-omission converge): if system_server pid changes, drop the
   in-flight window attempt, re-`am start` Settings into the new pid.
   Falsifier: intent does not re-fire into new framework, or pid churn
   continues unchanged.
2. **First-boot load reduction, one at a time:** dexopt off; wider+earlier
   package disabling (phone-only already disproven); low-RAM props;
   delayed host-adb. Each vs control on: pid-churn count/15 min, ANR-focus
   minutes, time to Settings-focused-60 s.
3. **Surface-binding before screencap** (Cohere proposal via 05-unproven):
   bind capture to surface, not activity string.

### Wave 2 — QEMU/host (only variables that survive Wave 1 gates)
One per lane vs control: cortex-a76; sve=off; `gic-version=3`; tb-size
(units checked first); virtio-blk `cache=unsafe` / aio=io_uring;
`-display none` (keep ramfb); virtio-gpu-pci A/B; RAM 12288.
Gate per variable: boot p90 not worse than control, stability metrics not
worse; adopt only on measured improvement, else discard and record.

### Wave 3 — combine winners, prove stability
Combine only variables that individually passed. Then the stability proof
run: §5 gate, twice consecutively, raw artifacts archived, suite fed the
same artifacts.

### Wave 4 — realtime control (§6), then drawing last.

## 5. Stability gate (all must hold, one artifact set)
- No framework pid change for 15 min after `boot_completed`
  (2 s pid census, real dumps archived).
- Settings focused (not ANR dialog / NotificationShade / FallbackHome)
  60 continuous seconds.
- Screencap pixels show Settings surface (frame opened and judged;
  `check-frame.py` verdict line on that exact frame hash).
- No ANR dialog in any frame of the window.
- `check.py` line from feeding those same raw artifacts.
Progress unit = same-artifact triple only. Anything else is activity.

## 6. Realtime control gate
- Transport first: frame path runner→assistant measured with timestamps
  (capture time, arrival time, judgement time) — no latency claim without a
  measured path. Honest layers: in-runner file events sub-second;
  bridge/Loki ~1–5 s; end-of-run artifacts tens of seconds (Qwen partial).
- Proof: command chosen after boot (by Muhammad or Moos, not scripted in
  advance) → input injected (usb-tablet/kbd or `input` via hvc1/adb) →
  pixel change in next frame, frame hash recorded.
- Only then: interactive session (open Settings, navigate, type), each step
  frame-verified. Drawing only after this passes.

## 7. Falsifiers / stop rules (anti-loop)
- A variable that fails its gate twice is discarded, recorded with artifact
  hashes; no third identical run (ledger rejects duplicate config_sha).
- Clone lanes forbidden: ledger rejects a second in-flight row with the
  same config hash; variant must differ from parent in exactly one key,
  named `variable`.
- No carried labels: every state claim cites run id + artifact hash + the
  ref read at; summaries never substitute for raw artifacts.
- Grader work never counts as a landed step unless paired with a guest
  artifact from the same run.
- Settled lanes harvested before window expiry; lane lifetime capped,
  replacement only for a confirmed layer-settings problem.
- **Abandon-TCG criteria** (DeepSeek full-read framing, Moos decides):
  if Wave 1+2 exhaust with pid churn unmoved across all single variables,
  or boot p90 stays >2× the best observed with no variable improving it,
  stop and report to Muhammad with the ledger — do not loop.

## 8. Ledger, logs, context preservation
- Append-only JSONL ledger, **single writer (Moos)**; Ins submits rows,
  Moos appends. Row: `ts, lane, run_id, config_sha, variable, parent_sha,
  commit_sha, artifact_sha256[], verdict, owner`.
- Every attempt pins config hash, commit sha, artifact sha256; frames,
  serial.log, probe raw output archived untruncated; suite fed raw only.
- Heartbeat/state file per lane (Z.ai partial): `STATE.json` +
  `EVENTS.jsonl` + `verdict.json`, 90 s heartbeat writer; silence is not
  evidence — missing heartbeat = lane presumed dead, recorded as such.
- Context carry N→N+1: next dispatch quotes ledger rows by hash, never
  paraphrased state. Compaction-safe: this file + ledger + index are the
  resume point.
- Instant reaction: watchers on serial stream / stream gate / artifact
  store; each output read when it exists, reaction recorded in ledger.

## 9. Code to land first (labelled source + coverage)
All snippets are proposals to implement under §2 dispatch rules, not proven
code, except where marked proven.

1. **Ledger guard** (Qwen partial-disclosed §10.2; Grok named-omission
   `ledger.py`, self-test claimed `LEDGER_SELFTEST_OK` — unverified here):
   reject duplicate `config_sha` in flight; variant diff must be one key.
   ```python
   def admit(row, inflight):
       if any(r["config_sha"] == row["config_sha"] for r in inflight):
           raise Reject("clone config")
       diff = [k for k in row["config"] if row["config"][k] != row["parent"][k]]
       if row["variable"] != "control" and diff != [row["variable"]]:
           raise Reject(f"diff {diff} != [{row['variable']}]")
   ```
2. **Guest probe** (Qwen §10.5, partial-disclosed): binderfs census + 2 s
   pid census with real dumps, no truncation on evidence paths.
   ```sh
   mount | grep -E 'binder|ashmem'; zcat /proc/config.gz | grep BINDERFS
   while :; do echo "$(date +%s) $(pidof system_server)"; sleep 2; done
   ```
3. **Pid-keyed re-arm** (DeepSeek full-read; Grok named-omission):
   on pid change, drop attempt, `am start -a android.settings.SETTINGS`
   into the new framework; log old→new pid with uptime.
4. **Step-zero rebase** (proven fix exists on main, 01-conclusions #9):
   harness branches onto main `lib.sh` + `harness-win.sh:369`.
5. **Frame verdict** (proven tooling): `check-frame.py` on the exact frame
   hash; size/sha alone never a verdict.

## 10. Decision log (top decisions of this synthesis)
1. Stability before speed/realtime/drawing; Wave 1 guest-first, QEMU tuning
   second — the blocker is pid churn/ANR, not host flags.
2. Control lane pinned to 04-recipe exactly (4c/8192/ramfb/1280×800,
   doom 1800 s); every deviation is one named variable, ledger-enforced.
3. pid-keyed re-arm is the first guest change after step zero.
4. Same-artifact triple is the only progress unit; grader-only work and
   clone lanes are mechanically rejected.
5. Moos single-writer ledger + verdicts; Ins executes assigned steps,
   merger ≠ author; abandon-TCG criteria defined before starting.

*Next action on Muhammad's go: Ins executes step zero (§4) under dispatch;
Moos verifies the control-lane triple, then Wave 1 lane 1 (pid-keyed
re-arm) vs control.*
