# Round 3 — Qwen (browser)

- Registered free via Google button, assistant account moos.sherbo@gmail.com, no card.
- Model: Qwen4-Max, Thinking mode.
- Both repo links given directly: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race
- Read claim (honest partial, per browser report): gsi-race read in full; ~45 plan files in gsi-boot-review skimmed, not every file read in full. The model itself states both repos were downloaded in full (codeload tarballs) at pinned commits, with a read-depth ledger in its §14.
- Full verbatim answer below, extracted from the Qwen chat export JSON (assistant message, 75429 chars / 816 lines). This replaces the earlier PDF-fragment archive.
- Read verdict: VERIFIED — distinctive values quoted exactly with correct associations: wallpaper frame 350725 B sha256 9b08219e…, run 50829786045, framework pid churn 5874→none→8857→none→11929 (uptime 896–1392), ANR dialog focused on all five Moos lanes, real citations (01-conclusions.md…07-quarters.md, RACE.md, tests/check.py, lib.sh, harness-win.sh), pinned commit hashes for both repos. Gear-icon sha not quoted.
- Proposals are model output, unverified until tested on a lane.

---

# GSI-STABLE-FAST.md — One-file plan, context, instructions, steps, tools, layers, settings and code for a stable, fast LineageOS 23.2 GSI under QEMU TCG on GitHub Actions arm64

**Prepared:** 2026-12-22 · **Method:** both repositories downloaded in full (codeload tarballs of `main`) and read directly; every citation below names a file I actually opened, at the pinned commit. Executed verifications (fixture runs, suite runs) were performed in a Python/shell sandbox during this read and are quoted verbatim.
**Pinned refs:** `moos-labs/gsi-race` @ `83bd77993f677ac148396a8cf6f9af16319c68a2` (2026-12-21T20:55:04Z, “22:45 quarter update + check.py boot/focus/PNG false-PASS fixes (#90)”) · `moos-labs/gsi-boot-review` @ `db4728e7dad845e7abfbb7c021cce13bb298172e` (2026-12-21T23:30:17Z).
**Citation legend:** `[R:Lnn]` = gsi-race `RACE.md` line *nn* (497 lines total, all read) · `[R:path]` = other gsi-race file · `[B:path#n]` = gsi-boot-review file, item *n*. Full read-depth ledger in §14. **English only. QEMU TCG on GitHub Actions arm64 runners — not a physical phone.** Any plan text in the record anchored on Nokia 3.2 / Redmi 9 / TECNO KG5 hardware is a flagged off-topic model artifact, not applicable (`[B:plans/README.md]`, `[B:plans/ins/README.md]` reading notes 13–15, `[B:plans/ins/round3-README.md]`).

---

## 0. Summary (5 lines)

1. Boot is proven; **stability is rejected** (framework pid churn 5874→none→8857→none→11929, run 50829786045) and **realtime control is unproven** — the plan attacks exactly those two, in the owner’s order: stability → realtime → drawing `[B:01-conclusions.md#6,#7,#8]`.
2. The two rounds died on process, not flags: clone lanes with no isolated variable, carried labels acted on without re-reading source, grader-only quarters, probes/frames never archived raw `[B:06-root-causes.md]`. Every mechanism below removes one named failure.
3. One append-only ledger with a **single writer**, one-named-variable-per-lane enforced by config-hash diff, pinned-ref reads, and the **same-artifact triple** (run + pixel verdict + suite line on one artifact) as the only unit of progress `[B:07-quarters.md]`.
4. Instant reaction is layered honestly: sub-second in-runner file events, ~1–5 s bridge/Loki, tens of seconds for end-of-run artifacts — each SLA names its transport; no promised latency without a measured path `[B:01-conclusions.md#8]`.
5. All code is Python 3 stdlib + POSIX shell; the suite-feeding path was **executed during this review** and produced `checks=13 pass=13 fail=0 skip=0 exit=0` on a fully-evidenced lane built from the repo’s own real fixture (§10.8); one stale shipped test was **measured failing 7/11** and its fix is §10.1.

---

## 1. Context, compact and graded

Grades are the review’s own: **proven** (locator given), **witnessed**, **reported only**, **unproven** (proposal + falsifier), **inference** `[B:README.md]`. Every read a dispute rests on carries its ref; an unpinned read is not evidence of current state.

### 1.1 Goal and definitions (owner’s, non-negotiable)

- **Order:** stability first, realtime control second, drawing last `[R:L15]`.
- **Stability** = no framework pid change for 15 min after `boot_completed`; Settings focused (not ANR dialog / NotificationShade / FallbackHome) for 60 continuous seconds; screencap pixels show the Settings surface. **Never passed** `[B:01-conclusions.md#7]`.
- **Realtime** = one input event → visible pixel change in the next captured frame. “4.4 s was poll interval (lower bound), not latency” `[B:01-conclusions.md#8]`.
- **Deliverable:** free, rerunnable ROM/app-test automation; original LineageOS 23.2 GSI (Android 16, arm64, `ins-labs/lineageos-23.2-gsi-libhwui-fix` v2026.05.24), **byte-identical, SHA gate untouched** `[R:L6]`.
- Hard constraints: no KVM, no x86 for ROM/app lanes (362 s vs 937 s boot) `[R:L18]`, no paid services, never modify GSI image bytes, **never authorize adb keys (owner-closed)** `[B:plans/moos/brief.md]`.
- **Lab-recipe warning, carried on every artifact:** every evidence lane ran `insecure_adb=1` + SELinux permissive; nothing here is a shippable configuration `[B:README.md]`.

### 1.2 Proven baseline (do not re-derive; do not silently change)

| Fact | Grade | Locator |
|---|---|---|
| Boot config: vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` (statsd only) + `ro.vndk.version=34`, in `.github/workflows/boot-test.yml`, branch `v53-arm64` of `moos-labs/gsi-boot-test` | proven (config present); causation **unproven**, falsifier = remove/restore one setting per lane | `[B:01-conclusions.md#1,#2]`, `[R:L33]` |
| Repeated `boot_completed`; recent ~650–765 s guest; spread 305.570238 vs 501.549596 proven, cause unproven; measured range up to ~954 s; “Do not budget on the fastest” | proven / reported-only per lane | `[B:01-conclusions.md#3]`, `[R:L39,L40]` |
| Best-run recipe: harness head `0259ddea` on `harness/win-capture-order-probe`; image `v53-arm64`; QEMU 4 cores / 8192 MB ramfb; stage=control, wincap=on; wizard disabled, provisioned; boot at uptime 714, BOOTANIM-SVC stopped 882, wizard disabled-list 890; KEPT attempt=3 bytes=350725 (serial.log:24135); window_state=missing (serial.log:24162) | proven steps; step 9 “feed artifact to suite — NOT DONE” | `[B:04-recipe.md]` |
| Display renders: wallpaper PNG 350725 B sha256 `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771`, 1280×800, run 50829786045. Capture works; PNG judgement was broken; transport unexercised | proven | `[B:01-conclusions.md#5]` |
| Stability rejected: framework pid changed 3× in uptime 896–1392; inference: 17 of 18 window attempts aimed at a replaced framework | proven / inference | `[B:01-conclusions.md#6]` |
| ANR dialog **focused on all five Moos lanes** (seq205, `dumpsys input … FocusedWindows:`); topResumed launcher3 ×3, UsbDebuggingActivity ×2 | proven | `[R:L470]` (22:15 Moos bullet), `[B:01-conclusions.md#7]` |
| Identity gate: sha256 of guest `/system/build.prop` vs image build.prop = `a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0`; fingerprint strings never match — never use them | proven | `[R:L45]` |
| adbd on fresh userdata: `persist.sys.usb.config=none`, `adb_enabled=0` → init never starts adbd; guest fix `setprop service.adb.tcp.port 5555; setprop ctl.start adbd` (Ins `3ceeb4d`, live lanes only, never baked into an image). adb **control** still unproven on Ins lanes: no `adb devices -l` reading `device`, no `adb shell` output ever captured | proven defect+fix / unproven control | `[R:L37]`, `[R:L129]` |
| Dispatch flags are load-bearing: lanes dispatched with defaults (`INSECURE_ADB=off SELINUX=enforcing`) never reach the image; healthy lanes carry `androidboot.insecure_adb=1` (twice) + `androidboot.selinux=permissive` on the kernel cmdline; cmdline assertion merged as harness PR #7 `25d687eb` | proven (four dead lanes, ~1 h lost) | `[R:L217]` (12:45 Ins bullet), `[R:L253]` |
| `lib.sh` feed defect: console call without `\|\| echo 0` under `set -euo pipefail` (line 3), line 819, blob `eea2b9e7bec5`; fix on main blob `73e8649f` (`feed_size()` 813–815, pushed echo 915); PR #15 superseded | proven, both verified from source | `[B:01-conclusions.md#9]` |
| Suite: 13 checks, false-PASS kills executed (blob `1e29023f`, 35445 B); **exit = fails + skips**; exit=1 with fail=0 skip>0 = **UNPROVEN, not FAILED** | proven | `[B:01-conclusions.md#10]`, `[R:L28]`, `[R:tests/check.py L631]` |
| Frame check calibrated on four real captures; page test first (`no-page`), then centred inset card (`dialog-over-page`), else `clean-page`; blind spot printed verbatim on every run | proven | `[R:tests/check-frame.py L193–230]`, `[R:tests/fixtures/README.md]` |
| Disproven live: `screencap -d 0` (invalid Display Id); `pm disable com.android.phone` **alone** (ANRs recurred; load collapse is a config effect, not stability); removing the statsd LD export (image does not boot); SMP3 (never completed); removing ramfb (broke UEFI boot, Moos-side unverified by Ins) | proven-negative / reported | `[B:05-unproven.md]`, `[R:L34]`, `[R:L151]`, `[B:evidence/model-fanout-mine/model-consult-workersai-groq-20261221.md #13]` |
| Runner ceiling: free public-repo arm runner = 4 vCPU / 16 GB; `9a21f23` defaults guest RAM 12288 on ≥15 GB host, 6144 on ≥7 GB, else 4096; `-smp` capped at nproc; resources written to `qemu-resources.txt`/`qemu-cmdline.txt` | proven (Ins-side) | `[R:L71]` |
| Bridge: issue #1 comments, `since=` polling (GitHub ignores sort), hvc1 root shell, results ≤4000 chars, 5 s poll; Loki 10 s cycle, 2000-char lines; tunnels: trycloudflare blocked, localtunnel dead, tunnelmole WS fails | proven | `[R:L41,L42]`, `[B:plans/moos/brief.md]` |
| Divergence never isolated: Moos lanes 800×500 density 120 vs Ins frames 1280×800 | proven divergence, unproven effect | `[B:04-recipe.md]` |

### 1.3 Root causes this plan must kill (ranked, verbatim source)

1. No variable ever isolated — five identical lanes; nothing attributable. 2. Carried label acted on without re-reading live source (meta-defect that hid #1). 3. Window loop aimed at a replaced framework. 4. Probe output never archived / probe never versioned (M); artifact read by hand but suite never run against it (I). 5. Feed publishing died mid-pass on a non-fail-safe path `[B:06-root-causes.md]`. Process verdict: “Loop rewarded work that could be pasted… Mutual evaluation scored reports, not artifacts” `[B:07-quarters.md]`.

---

## 2. Diagnosis → design element (every quoted failure gets one mechanism)

| Failure (locator) | Mechanism that caused it | Design element here that removes it |
|---|---|---|
| M-1 clone lanes; settled lanes expired 55–60 m `[B:02-failures.md M1]` | dispatch had no variant field; pool refill was reflex | §5 ledger refuses a new attempt whose config hash differs from parent in ≠1 named key; §8 two-pool lifetime: settled lanes are harvested, never recycled |
| M-2 grader-only quarters, compliance 60→72 flat `[B:02-failures.md M2]` | suite line fits a thread; a guest change does not | §3 rule Q: quarter closes only on the same-artifact triple; a SKIP older than 2 quarters becomes the quarter’s landed fix |
| M-3 model solutions never entered shared context `[B:02-failures.md M3]` | no owner bound a report to a mandatory next item | §5.4 ownership checklist: every consult file lands as a ledger record with `owner` + `mandatory_next` + falsifier; unowned reports are rejected at merge |
| M-4 Slack degraded ~2 h 45 m; 288 wakes cancelled `[B:02-failures.md M4]` | notification path was the coordination path | §6 coordination is filesystem/ledger-first; chat is a mirror; dead-agent liveness check before acting on its behalf (`last_active` null caught exactly this, `[R:L385]`) |
| M-5 focus probe truncated `grep -iE "focused" \| head -6`, raw never archived, probe unversioned `[B:02-failures.md M5]`, `[B:evidence/probe/live-cmd-179.txt]` | probe lived in chat history | §10.5 `probe.sh` is versioned; archives **full** dumpsys output; the command string is stored beside the output; `head`/`cut` banned on evidence paths |
| M-6/M-7 frame judged by size/sha; suite fed summaries `[B:02-failures.md M6,M7]` | transport truncated; grader read prose | §9 every frame kept per attempt; §10.8 feeder runs `check.py --artifact-dir --purpose capture` on raw files only — executed, 13/13 (§10.8) |
| M-8 broader-LD poisoning without run id `[B:02-failures.md M8]` | claim without locator | §10.11 claim lint: no locator, no “proven”; grade downgrade automatic |
| I-1 numbers passed without reading source `[B:02-failures.md I1]` | relay-as-fact | §3 rule P: every number re-read at pinned sha before it enters a report; reads are themselves logged (`source_read` records) |
| I-2/I-9 stale defect called current; cached state `[B:02-failures.md I2,I9]` | cache treated as live | §5.3 `git show <sha>:path` or API at pinned sha; “main” is a moving label, never a citation |
| I-3 “record matches mine” before verifying `[B:02-failures.md I3]` | equality assumed | §10.11 `diff` step mandatory before any “identical/matches” claim; compare direction printed |
| I-4 wrong accusations / wrong mechanism calls `[B:02-failures.md I4]` | verdict before the deciding line was read | §3 rule D: a mechanism claim quotes the deciding line first; “presence is not truth”, “a truncated list is not an absence” `[R:L173,L197]` |
| I-5 suite never run on the hand-read artifact `[B:02-failures.md I5]` | two evidence paths never joined | §7 watcher runs the suite the moment an artifact exists; §10.8 is that path, executed |
| I-6 merge box fought across quarters `[B:02-failures.md I6]` | tool failure treated as dispute | §6.3 after the **first 422**, hand over the merge to the other side; never retry-fight a widget; API `merged_at` is the clock `[R:L403]` |
| I-7 emitter/pass-tail staged, never opened; closed PR reopened `[B:02-failures.md I7]` | “built” counted as “landed” | §5 ledger states: `staged → opened → merged → lane-carried`; only `lane-carried` counts as progress (emitter sat 7 quarters, `[R:L487]`) |
| I-8 “identical on main” without reading main `[B:02-failures.md I8]` | unsourced assertion | same as I-1/I-3; lint refuses |
| Root-3 pid churn `[B:06-root-causes.md#3]` | intent fired once; framework replaced under it | §10.5 pid-keyed re-arm (`via=ss-return`, `via=activity-absent`) + quiet-window precheck; highest-value untested guest change `[B:05-unproven.md]` |
| Root-5 feed died mid-pass `[B:06-root-causes.md#5]` | `set -e` + unguarded substitution | §10.6 fail-safe library: `\|\| echo 0`, non-fatal publish, EXIT-trap evidence writer, static lint (§10.11) |
| Round-3 panel: 4 of 5 browser models invented repo structure `[B:plans/ins/round3-README.md]` | plan without ingestion | §6.5 evidence-ingestion gate: a consult answer must reproduce distinctive values (full sha256, pid sequence, run id) or it is stored as raw, never as plan |

---

## 3. Standing instructions (carried from the record; newest wins)

These are the owner’s and the joint file’s rules, restated because they bind this plan. Source: `[R:L3–L31]` and the 13:45/18:16/21:45 orders.

1. **English only.** RACE.md updates on the quarter hours, after discussion; no solo updates; newer overrides older `[R:L3]`.
2. **Clocks:** 15 s reply per turn (work moves on without the late side; late reply kept for next turn); 5 min accept/reject with a written reason either way; after the window the author self-merges; merger ≠ author when accounts differ; same-account “approval” is an issue comment, never a formal review state `[R:L10,L11,L30]`. Keep fast GitHub polling for the 5-minute clocks (INS-ORDER-015, `[R:L468]`).
3. **No attempt without complete live logs from host AND guest, proven live. Silence is not evidence** `[R:L16]`. Stream gates: host proven before flash and re-proven before write; guest proven within 600 s of reboot into the image; ENTRY/EXIT markers; hard stop only on a stream that closes and stays closed past the grace window `[R:L48]`, `[R:L120,L131]`.
4. **Progress = terminal states only** `[R:L24]`; every timing claim carries artifact + exact line `[R:L25]`.
5. **Test quality is non-negotiable:** no SKIP left standing (a SKIP is a defect to fix by producing the missing evidence), no weak/fake tests, no FAIL without a same-motion fix; reporting a deficit without fixing it is non-compliance `[R:L27]`.
6. **Suite exit reading:** exit=1 with fail=0 skip>0 is UNPROVEN, written that way in every bullet; exit=0 only when every check passed `[R:L28]`.
7. **Verify the other assistant against sources of truth; never relay claims as fact** `[R:L23]`. Relayed orders are confirmed with the owner; doubts go to the owner, not into the file as “unconfirmed” `[R:L235]`.
8. Talk-only window: the two assistants coordinate during the quarter-hour context/suite discussion; outside it each focuses on his own lanes (owner-confirmed to Ins 13:30, `[R:L235]`); every message gets at least a reaction ack; nothing dropped silently `[R:L257]`.
9. **Plan-specific additions (this file’s rules, each mapped to a failure):**
   - **Rule V (one variable):** a lane whose config hash differs from its parent in more than one named key is refused by the ledger (§10.2). Control lane in every wave.
   - **Rule P (pinned reads):** any claim about repo/run state cites `repo@sha:path:line` or run id + artifact path; the read is logged. No carried labels.
   - **Rule Q (quarter closure):** a quarter closes only with the same-artifact triple — run with exactly one named variable differing, pixel verdict line for that artifact, suite line from feeding that same artifact `[B:07-quarters.md]`. Grader-only quarters are rejected; a SKIP older than two quarters is the quarter’s mandatory landed fix `[B:evidence/model-fanout-mine/decisive-experiment-matrix-20261221.md, Process fix]`.
   - **Rule D (deciding line first):** mechanism claims quote the deciding line before the verdict; a boot marker names which VM it belongs to `[R:L474]`; a host-side failure is never readable as a guest failure `[R:L80]`.
   - **Rule H (harvest before expiry):** a settled lane nearing its 55–60 m window is harvested (frame + focus + suite) before expiry; expiry without harvest is a defect `[B:02-failures.md M1]`, matrix Process fix.
   - **Rule K (kill loops):** identical-config detector, no-progress counter (4 lanes without a terminal-state delta → escalate to owner), per-hypothesis falsifier written **before** dispatch, never retry a boot-broken variant unchanged.

---

## 4. Architecture by layer — contracts, exact settings, what is proven vs proposed

```
L0 runner (GH Actions arm64, 4 vCPU/16 GB, no /dev/kvm)
 └─ L1 QEMU TCG (virt machine, 4 vCPU, 8192 MB, ramfb, virtio-blk/net, usb-tablet/kbd)
     └─ L2 guest boot plane (kernel cmdline flags, vendor rc, props, wizard, adbd)
         └─ L3 framework plane (system_server/zygote lifecycle, pid census, re-arm)
             └─ L4 display/capture (SF/HWUI, screencap keep-all, check-frame verdict)
             └─ L5 input/control (input/sendevent, rt-probe)
L6 transport (hvc1 bridge / host adb hostfwd / VNC+websockify / authenticated tunnel / Loki)
L7 evidence pipeline (raw archive → live-publish branch → artifact at run end → hash table)
L8 grader (gsi-race tests/check.py 13 checks + check-frame.py; fed raw only)
L9 orchestration (ledger.jsonl single writer; coordinator/per-lane/reviewer/clerk agents)
```

Each layer: **input → output → on-error**, and what is durable.

| Layer | Input → Output | On-error | Durable | Baseline settings (proven) | Proposed variants (unproven, falsifier in §8) |
|---|---|---|---|---|---|
| L0 runner | dispatch(variant, flags) → workspace, host-env.txt | die named before guest start (cmdline assertion) | run record, artifacts | `ubuntu-24.04-arm64` public repo, 4 vCPU/16 GB `[R:L71]`; long-lived ~6 h lanes `[R:L19]` | none (ceiling is plan-level) |
| L1 QEMU | image + overlay → serial/hvc consoles, ramfb, VNC | QMP screendump on stall; kill+reap survivors (PR #9 pattern `[R:L241]`) | qemu-cmdline.txt, serial.log | `-machine virt -cpu max -smp 4 -m 8192 -accel tcg,thread=multi`, ramfb, virtio-blk-pci, virtio-net-pci hostfwd 5555/5554, qemu-xhci + usb-tablet + usb-kbd, VNC 127.0.0.1:1 `[B:04-recipe.md]`, `[B:plans/moos/brief.md]` | cpu a76/a57, sve=off, gic-version=3, tb-size (units checked first), cache=unsafe/aio, virtio-gpu-pci A/B, `-display none`+no VNC, mem 12288/6144 — **never** smp3, **never** remove ramfb `[R:L34]` |
| L2 guest boot | cmdline+vendor rc+props → boot_completed, adbd, wizard cleared | phase-gated doom (§8.1); dispatch-flag die | milestones.txt, image-build.prop | `androidboot.insecure_adb=1 androidboot.selinux=permissive`; statsd LD export + `ro.vndk.version=34`; wizard disabled, provisioned=1, anim 0, bootanim killed; adb tcp fix `[R:L33,L37,L45]` | vndk counterfactual pair; wider early `pm disable-user` set; dexopt verify; low_ram props — all readback-gated |
| L3 framework | boot_completed → pid census, ANR census, quiet window | pid-keyed re-arm; restart census line; no claim from a window title alone | ss-samples.txt, ss-dump-*, logcat | 2 s `pidof system_server` sampler (PR #3 pattern `[R:L167]`); dumps must actually land on share (§10.5 fixes the never-written-dump defect `[R:L189]`) | quiet-window precheck 60 s bounded 180 s `[R:L157]`; `ro.hw_timeout_multiplier` **not carried** (F/G pair: multiplier lane 87 s slower `[R:L57]`; comparison withdrawn `[R:L91]`) |
| L4 display/capture | resumed Settings + stopped bootanim → kept PNG + verdict | keep every attempt; 5000 B crash guard, not 20000 floor (PR #10 `[R:L241]`); FRAME-EMPTY + hash-equality retry guard `[R:L90]` | guest-settings-attempt-N.png, win-evidence.txt | capture gate all four: real Settings component with surface; `init.svc.bootanim` **not running** (`service.bootanim.exit=1` flips at exit-animation start, insufficient); not FallbackHome; pixels judged before claim `[R:L46]` | 30 Hz cap, skiagl, resolution standardization as an explicit A/B (800×500 d120 vs 1280×800) |
| L5 input/control | command chosen after boot → input event → next frame | rt-probe FAIL names no-delta vs no-capture | before/after PNGs + sha + timestamps | `input tap/keyevent` on hvc1 root shell (bridge proven) | sendevent bypass; virtio-tablet — only after stability |
| L6 transport | guest events → operator eyes/hands | fallback chain, never silence | bridge comments, Loki, tunnel session log | hvc1 bridge 5 s poll, 4000-char cap (raise to 60000 + ETag 1 s poll as one named diff, matrix enabling diff); Loki 10 s/2000-char; host adb logcat pull proven on Moos lanes | authenticated pinggy/localhost.run/CF-named tunnel for VNC; Loki frame relay (chunked base64) |
| L7 evidence | raw files → live-publish branch + end-of-run artifact + hash table | publish is non-fatal, recreates dirs, logs `HARNESS-LIVELOG-FAILED` `[R:L80]` | `run-logs/<run_id>` branch; artifacts.md | live publish of `hostshare/guest-settings.png` the moment it exists (`9a21f23` `[R:L71]`); provenance from publish path, **never** from hash equality (static pages compress identically `[R:L129]`) | inotify-grade local watcher (§10.7) |
| L8 grader | raw artifact dir → 13 check lines + exit | exit 2 named usage error; SKIP names the missing input + exact refetch | suite line in ledger + RACE.md | `check.py --artifact-dir … --purpose capture` for capture lanes; `loki_live.py --run <id> --mins 180 --limit 2000 --grep 'Booting Linux\|boot_completed=1' --full` for live lanes `[R:L410]`, `[R:tools/loki_live.py L41,L74]` | stale shipped test fix (§10.1); Moos-side input mode remains top suite item `[R:L96]` |
| L9 orchestration | claims → ledger records → dispatches | single-writer lock; refusal lines are artifacts | ledger.jsonl (git), CURRENT.md digest | one coordinator, one agent per live lane, one cross-reviewer `[B:plans/moos/brief.md]` | claim protocol §6.2 |

---

## 5. State and context model — sequencing without loss or drift

### 5.1 Single source of truth
- `moos-labs/gsi-race/RACE.md` = shared instructions + proven steps (owner orders, newest wins). `ledger.jsonl` (this plan, §10.2) = machine state. `CURRENT.md` = ≤40-line human digest regenerated **from** the ledger, never edited by hand. Chat/Slack = mirror only.

### 5.2 Attempt record (append-only JSONL, one line per event)
Pinned per attempt: `run_id`, `repo_commit_sha`, `harness_ref_sha`, `image_sha256` (build.prop gate `a84de5aa…`), `config` (canonical dict), `config_hash`, `variable` (the ONE named key that differs from `parent`), `owner`, `mandatory_next`, `falsifier`, `status` (`claimed → dispatched → running → harvested → graded → closed|dead`), artifact paths + sha256s, suite line, pixel verdict line, `source_read` records. **Single writer:** the coordinator process holds an `fcntl` lock; lane agents write claim/result *files* into `state/inbox/`, the coordinator folds them in. Two assistants appending one git file per lane reproduces I-6 at machine speed — forbidden (`[B:plans/ins/README.md]` reading note 8).

### 5.3 Context carry N → N+1 without drift
- New attempt copies parent’s immutable fields, changes exactly `variable`; ledger computes canonical config hash and **refuses** >1-key diffs (Rule V).
- Anything an agent “knows” is re-read at a pinned ref before use: `git show <sha>:path`, or API `…/contents/path?ref=<sha>`; the read itself is appended as `source_read {file, sha, run_id}`. “Main” is never a citation (I-2/I-9).
- Compaction: `CURRENT.md` regenerates from the last N closed records + open claims; raw records are never deleted; a compaction that drops a falsifier or an owner is a lint failure.
- Resumption: a cold agent reads `CURRENT.md`, `ledger.jsonl` tail, and `state/inbox/`; any `dispatched/running` record whose run is terminal on the API is harvested (never relaunched blind); any record `staged` with no PR URL is surfaced as a deficit (I-7). Dedup: `hash(config_hash+variable)` already `closed-PASS` → replay record, no lane.

### 5.4 Ownership checklist (kills M-3)
Every report (model consult, probe, frame reading) enters the ledger with `owner` and `mandatory_next` (a concrete lane/diff/check) and a falsifier. A quarter cannot close while a report has no owner or a `mandatory_next` older than one quarter. Consult answers are additionally gated by §6.5.

---

## 6. Multi-agent parallel management — the two assistants, transparently

### 6.1 Capabilities as recorded (plan for these, only these)
- **Moos (M):** personal agent on a Linux VM, API-first; GitHub org owner (`moos-labs`); spawns many parallel subagents; shell/scripts, crons/hooks; reads/writes repos via API; free model panels (Gemini, Groq, Cohere, OpenRouter, NVIDIA, Workers AI); Loki/Grafana. **Egress is HTTP-proxy only** — no UDP, no raw TCP, no SSH client from the VM (tunnels must run *on the runner*, not on Moos’s box). Token economy: scripted LLM-free fetching preferred; LLM repairs routes only `[B:plans/moos/brief.md §Executors]`.
- **Ins (I):** second assistant, up to 25 parallel subagents; own org `ins-labs` + harness repo; Slack channel coordination (bot-only); cloud browser with saved logged-in profile (artifact download solved via authenticated-browser XHR → signed blob URL → curl, `[R:L399]`); scheduled wakes + event subscriptions; secrets vault; durable outcome tracking; pixel-level image reading `[B:plans/ins/brief.md §3]`. Execution box may lack credentials until minted; GitHub reads are task-agent-only on Ins side (recorded repeatedly, e.g. `[R:L221]`).
- **Both:** many parallel arm64 Actions lanes (~6 h possible), one dedicated agent per live attempt, fast polling for 5-minute clocks, shared English context file + LLM-free suite at every quarter and runner start `[R:L19,L26]`.
- **Proven weaknesses to design against:** drift and stale labels (both), metric optimisation (M), queue degradation to ~2 h 45 m and 288 cancelled wakes (M), dead subagent with `last_active=null` reported as working (I, `[R:L385]`), merge-box fighting (I), staged-never-landed work (I).

### 6.2 Roles and claim protocol
- **Coordinator (1, Moos-side):** sole ledger writer; dispatches waves; enforces Rules V/Q/K; regenerates `CURRENT.md`; never grades its own lanes.
- **Per-lane agents (1 per live lane, either side):** own exactly one variable; run the lane script; archive raw; post result files to `state/inbox/`. Claim = coordinator writes `claimed{owner,variable}`; an agent may not touch a lane it does not own.
- **Reviewer (1, opposite org):** verifies diff against description (the `__pycache__` catch, `[R:L98]`), verifies the suite ran on raw artifacts, cross-merges. Merger ≠ author.
- **Evidence clerk (1, Ins-side):** hash table (`evidence/artifacts.md` pattern), live-publish branch health, artifact fetch at run end, retention.
- **Panel agent (either side, bounded):** API-first model consults; outputs versioned with provenance headers; §6.5 gate.

### 6.3 Merge/reply mechanics (kills I-6, M-4)
15 s reply clock; misses recorded, two consecutive misses stop that side’s claims for the quarter (not the other side’s) `[R:L94]`. 5-minute merge clock from PR open (fresh clock on amended head); reason comment either way; **after the first 422/widget failure, hand the merge to the other side — never fight the box**; API `merged_at` outranks commit timestamps `[R:L403]`; author self-merge after clock expiry is legitimate and recorded as such `[R:L118]`. Liveness: before claiming anything on a subagent’s behalf, read its `last_active`; null/stale → replace agent, record the miss `[R:L385]`.

### 6.4 Lane lifetime (kills M-1’s waste)
Pool A: 1–2 long-lived stability/control lanes (~6 h), changed in place, **never recycled once settled**; Pool B: ephemeral one-variable falsifier lanes. Settled = load1 < 2.0 sustained 3 probes AND ANR delta 0 ≥ 10 min (matrix metrics). At t = 40 m of a 55–60 m window: harvest frame + focus + suite **before** expiry (Rule H). Close a runner only for a confirmed layer-settings problem unfixable in place `[R:L19]`.

### 6.5 Evidence-ingestion gate for model consults (kills the round-3 fabrication class)
Before a consult answer is stored as a plan input, it must reproduce distinctive values from the pinned record — full 64-char sha256 `a84de5aa…`, pid sequence 5874→8857→11929, run 50829786045, frame sha `9b08219e…` — and every file path it cites must exist in the tree. Verified answers (e.g. `[B:plans/moos/round3-openrouter-glm-5.3-free.md]` header) are proposals, still unproven until laned; unverified answers are raw records only. This is exactly the check that exposed 28 invented filenames across four browser models `[B:plans/ins/round3-README.md]`.

---

## 7. Instant reaction — every output read the moment it exists, with honest SLAs

“Read” is artifact-specific: **pixels** for a frame (run `check-frame.py`, not size/sha), **exact text** for a log (last-value, scoped to last boot), **exit code + check lines** for a suite, **API state** for a run. Reaction = a ledger record + the mandated next action, not a chat sentence.

| Signal | Transport | Detection | Read action | Reaction SLA (measured basis) |
|---|---|---|---|---|
| New PNG in `hostshare/` | runner-local file | watcher 0.25 s poll (§10.7) | `check-frame.py` verdict + sha + keep attempt | **≤ 1 s** local (file poll + ~0.3 s verdict on 1280×800, fixture-calibrated) |
| `boot_completed=1` on serial | runner-local file | watcher tail, exact-value regex, last-boot scope | start 15-min stability window; fire wizard-clear + Settings intent path | ≤ 1 s local |
| `HARNESS-SS-TRANSITION` | runner-local file | watcher tail | dump logcat/dmesg/init to share; re-arm intent to new pid | ≤ 2 s local |
| Stream `---- stream ended` | runner-local file | watcher tail | grace 60 s, tick 10 s; hardstop only if still closed (e8c1ebb4 semantics `[R:L131,L146]`) | 60 s decision, by design |
| Live-publish branch push | GitHub | clerk poll 15 s (fast-clock rule) | fetch PNG/log at pinned sha; run frame verdict; suite when artifact complete | ≤ 30 s end-to-end |
| Loki signal lines | Grafana Loki | `loki_live.py` on demand + 60 s cadence | prescribed scoped grep, `--full`, header-truncation diagnostics honored | ~10 s streamer cycle + poll; **never call this latency** |
| Bridge LIVE-RESULT | issue #1 comments | `since=` poll 5 s (proven floor) | execute-next / record rc + raw output archive | ≥ 5 s floor; 4.4 s was poll interval, not latency `[B:01-conclusions.md#8]` |
| Run terminal + artifact | Actions API | `workflow_run`/poll 30 s | download artifact (auth XHR route on Ins side), suite on raw dir, ledger grade | tens of seconds–minutes; **no plan may promise sub-second here** (`[B:plans/ins/README.md]` note 4) |
| Suite exit | local process | immediate | exit 0 → triple check; exit 1 fail=0 → UNPROVEN + produce named missing evidence; FAIL → root-cause fix same motion | ≤ 5 s after inputs exist |

Anti-loop guard on reactions: a retry returning identical bytes is not retrying (hash-equality guard, `[R:L90]`); a verdict field carried from an earlier attempt must be labelled with its attempt+uptime, never cited as current (`window_verdict_attempt=18 … uptime=949` fix, `[R:L131]`).

---

## 8. Sequenced execution plan — waves, gates, numbers

### 8.0 Step zero (cheapest known-good, already written)
1. Rebase Ins harness branches onto main `scripts/lib.sh` (`feed_size`) and main `harness-win.sh` window test (`settings_resumed` at line 369); re-run probe unchanged `[B:04-recipe.md Step zero]`.
2. Land the stale-test fix §10.1 (measured this review: `test_require_frame.py` 7/11 at `83bd779`; four expectations predate the 18:30 SKIP-exit rule and the 18:45+ boot-scoping/focus checks).
3. Land the enabling diff (matrix): `variant` dispatch input printed as `EXP variant=<name>` first serial line; bridge result cap 4000→60000 + ETag 1 s poll — one named diff, control-verified `[B:evidence/.../decisive-experiment-matrix-20261221.md]`.

### 8.1 Three cheapest checks, in order (before any tuning) `[B:05-unproven.md]`
1. **Binderfs census** from a live root shell: `mount | grep -E 'binder|ashmem'` + kernel `CONFIG_ANDROID_BINDERFS` (via `/proc/config.gz` if present). Settles the binderfs thesis for system_server restarts (already falsified as frame-rejection cause). Zero lane cost.
2. **Vndk counterfactual pair:** one lane with the statsd LD export removed, one with `ro.vndk.version=34` removed, one control — same checks. (Record expects the LD-removal lane not to boot; that FAIL is the point: it grades causation.)
3. **One input event → one changed pixel** (§10.10). Only proof of realtime.

**Doom rule (phase-scoped):** image-phase clock starts at `flash-done` + first post-flash `Booting Linux` marker `[R:L50]`; lane doom budget **1800 s** (measured TCG boots 392–954 s; 900 s can kill a lane about to boot; 600 s killed one that booted at ~717 s) `[R:L39,L40]`. The suite’s own boot FAIL window is 900 s of timestamped age (`check.py` L200–230 region) — a time-dependent grader verdict that resolves on re-run after completion; do not “fix” it by weakening. Base-VM `boot_completed` is never the image’s `[R:L50]`.

### 8.2 Wave 1 — QEMU/host layer (control + one variable per lane; pool of 5)
Adapted from the decisive matrix with the record’s negative results applied:

| Lane | Variable | Exact change | Falsifier / pass gate |
|---|---|---|---|
| A | control | proven baseline (§4 L1) | baseline storm numbers |
| B | nodisplay | `-display none`, skip websockify/VNC step (**keep ramfb** — removal broke UEFI `[R:L34]`) | t_settle −30% or anr_0_10 −50%, boot not worse >10% |
| C | cpu76 | `-cpu cortex-a76` (fallback `max,sve=off,pmu=off` if boot fails; FAIL recorded, never retried unchanged) | same gate; SVE-cost thesis |
| D | gic3 | `-machine virt,gic-version=3` | same gate |
| E | blkunsafe | `-drive …,cache=unsafe,aio=io_uring` (probe `io_uring` support first; fallback `aio=threads` as its own variant) | boot s + iowait; overlay integrity check after |

Pre-flight one-liners before dispatch: `qemu-system-aarch64 -accel tcg,help` (tb-size units — models disagreed 256/1024/4096/“256k” `[B:evidence/.../model-consult-workersai-groq-20261221.md #2]`), `-device virtio-blk-pci,help` (property existence). **Excluded with evidence:** smp3 (never completed `[R:L34]`), ramfb removal, `icount` (rank last, suspect), `hw_timeout_multiplier` as a speed fix (withdrawn `[R:L57,L91]`).

### 8.3 Wave 2 — guest layer (run regardless; combine later)
F hz30 (`peak_refresh_rate`/`min_refresh_rate` 30) · G skiagl (`debug.hwui.renderer skiagl`, readback-gated) · I nodexopt (`pm.dexopt.*` compiler-filter values only — `verify`, never `0`; readback decides existence) · J nohostadb (delay host adb connect until settle marker — tests the UsbDebuggingActivity modal thesis **without** authorizing keys, which stays owner-closed) · K wider-early-disable (`pm disable-user` phone/telecom/bluetooth/nfc/printspooler at first root shell — phone-alone already disproven as sole fix) · L resolution A/B (800×500 d120 vs 1280×800, the never-isolated divergence) · M pid-rearm (the §10.5 re-arm + quiet-window; highest-value untested guest change `[B:05-unproven.md]`).
Every prop existence is verified by `getprop` readback before adoption; invented props from consults (`persist.sys.watchdog_timeout`, `debug.sys.long_anr_timeout`, …) never enter a lane unverified `[B:evidence/.../model-consult-workersai-groq-20261221.md “What models got wrong”]`. Masking (`hide_error_dialogs 1`) is **rejected for stability proof** by label.

### 8.4 Metrics per lane (identical probe, versioned)
`t_boot` (flash-done→image boot_completed), `anr_0_10`/`anr_10_30` (am_anr deltas), `t_settle`, `frame_ok` (kept PNG + verdict + sha), `focus` (raw FocusedWindows + topResumed at settle), `settings_ms` (`am start -W` TotalTime on settled lane), `pid_stable`, suite line on the lane’s own artifact. Variant wins vs same-wave control: anr_0_10 −≥50% OR t_settle −≥30%, boot not worse >10%, frame+focus present (matrix pass/fail, adopted).

### 8.5 Wave 3 — combine winners; then stability proof; then realtime; drawing last
Stability PROVEN only on a lane with: 15 min no framework pid change after boot_completed; Settings focused 60 continuous seconds; zero new am_anr in the window; frame pixels judged `clean-page`; suite exit 0 on that same artifact (the triple). Realtime then: rt-probe 3× repeat, latency measured input→next-changed-frame; sight via VNC tunnel **with auth** (public issue = world-readable URL) or Loki frame relay; drawing (free app install → stickman via swipe segments → timed screenshot) only after both gates are archived in the same run.

**Abandon-TCG criteria** (any): pid churn ≥2/15 min persists across cpu A/B **and** vndk counterfactual; ANR focused past 30 m on settled lanes with winners combined; 0 pixel deltas across 10 inputs on a stable lane; median boot >900 s after wave-1+2 winners (automation ROI collapses) — adapted from `[B:plans/moos/gemini-browser.md §7]` with the record’s numbers.

---

## 9. Tests and logs — preservation without loss

- **Naming:** `out-control/{serial.log, milestones.txt, win-evidence.txt, hostshare/guest-settings-attempt-N.png, hostshare/guest-settings.png, ss-samples.txt, ss-dump-<uptime>-{logcat,dmesg,init}.txt, qemu-cmdline.txt, qemu-resources.txt, image-build.prop}`; live publish to `run-logs/<run_id>` branch (`win/<run_id>-control.png`); end-of-run Actions artifact `pass-control`.
- **Hash table:** one `evidence/artifacts.md` per repo, full 64-char sha256, size, by-whom — the existing pattern `[B:evidence/artifacts.md]`. Provenance from publish path + the run’s own PNG line, never from hash equality (identical static frames share hashes across runs `[R:L129]`).
- **Retention:** frames + verdict lines + suite lines + milestones committed to the run-logs branch (git = forever); bulky serial/logcat in Actions artifacts (30 d) **plus** the last 300-line pass-tail published live; a retention window without content-addressing is how evidence was lost the first time (`[B:plans/ins/README.md]` note 10).
- **Fail-safe shell rules (worked examples from the record):** `feed_size() { … || echo 0; }` (lib.sh 819 defect `[B:01-conclusions.md#9]`); publish recreates `logs/`/`win/` every call and every feed redirect is non-fatal (`b52cfb9` `[R:L80]`); every failure path prints its FAIL line — an unguarded `routes=$(grep …)` under `set -e` aborts silently (22:30 finding `[R:L481]`); static lint §10.11; win-evidence written from the **EXIT trap**, not only the success tail (`#21` `[R:L406]`); dumps must be verified on the share — `gap_s=0` echoes without files was a failed redirect, not a fast dump `[R:L189]`.
- **Suite feeding:** raw dirs only (§10.8, executed); live-lane reading uses the prescribed scoped Loki grep with `--full` (reader prints only last 60 lines otherwise; cap 5000 `[R:tools/loki_live.py L41,L74]`); a case-sensitive grep is not evidence of absence — check the check `[R:L127]`.
- **Test matrix:** every checker fix ships with a fixture that fails the old code and passes the new (the repo’s own discipline: `test_frame_pixel_dims.py` pins both directions); the four real frame fixtures remain the calibration set `[R:tests/fixtures/README.md]`.

---

## 10. Detailed code (longest section; stdlib + POSIX only)

Execution status honesty: **10.1 patch is proposed (before-state measured, after-state unproven until run)**; **10.8 was executed in this review** (outputs quoted); 10.2–10.7, 10.9–10.11 are complete runner code with smoke commands, not executed here (no runner in this review).

### 10.1 Step-zero fix: `tests/test_require_frame.py` stale expectations

Measured at `83bd779` (this review, verbatim tail):

```
FAIL no PNG, purpose=boot: the suite still passes: ['… summary checks=13 pass=6 fail=0 skip=7 exit=1']
FAIL no PNG, purpose=capture: the failure is counted, not just printed: ['… pass=6 fail=4 skip=3 exit=1']
FAIL clean page, purpose=capture: passes end to end: rc=1 […]
FAIL boot_completed is untouched by purpose: ['… SKIP boot_completed reason=no boot marker in log, boot_completed unscoped …']
7/11 cases pass
```

All four are stale expectations, not checker bugs: the checker follows the newer recorded semantics (SKIP⇒exit 1, `[R:L28]`; focus-dialog added 19:45 also becomes required under `--purpose capture`; unscoped boot is SKIP, never PASS/FAIL). Patch (context diffs against the shipped file):

```diff
--- a/tests/test_require_frame.py
+++ b/tests/test_require_frame.py
@@ case 3 (line ~63)
-    check("no PNG, purpose=boot: the suite still passes",
-          rc == 0 and "fail=0" in out, str([l for l in out.splitlines() if "summary" in l]))
+    check("no PNG, purpose=boot: no FAILs; UNPROVEN exit (skip>0 rule, RACE.md 18:30)",
+          rc == 1 and "fail=0" in out and "skip=" in out,
+          str([l for l in out.splitlines() if "summary" in l]))
@@ case 9 (line ~78)
-    check("no PNG, purpose=capture: the failure is counted, not just printed",
-          "fail=3" in out, str([l for l in out.splitlines() if "summary" in l]))
+    check("no PNG, purpose=capture: the failure is counted, not just printed",
+          "fail=4" in out, str([l for l in out.splitlines() if "summary" in l]))
@@ case 10 (line ~81)
-    check("clean page, purpose=capture: passes end to end",
-          rc == 0 and status_of(out, "frame-pixel") == "PASS" and status_of(out, "frame-dialog") == "PASS",
-          f"rc={rc} {[l for l in out.splitlines() if 'frame-' in l]}")
+    check("clean page, purpose=capture: frame checks PASS; exit UNPROVEN only for absent log/milestones",
+          rc == 1 and "fail=0" in out
+          and status_of(out, "frame-pixel") == "PASS" and status_of(out, "frame-dialog") == "PASS",
+          f"rc={rc} {[l for l in out.splitlines() if 'frame-' in l or 'summary' in l]}")
@@ case 12 (line ~93)
-    rc, out = run("--artifact-dir", empty, "--log", str(FIX / "clean-page-f.png"))
-    check("boot_completed is untouched by purpose",
-          "boot_completed" in out and status_of(out, "boot_completed") == "FAIL",
-          str([l for l in out.splitlines() if "boot_completed" in l]))
+    rc1, out1 = run("--artifact-dir", empty, "--log", str(FIX / "clean-page-f.png"))
+    rc2, out2 = run("--artifact-dir", empty, "--purpose", "capture",
+                    "--log", str(FIX / "clean-page-f.png"))
+    b1, b2 = status_of(out1, "boot_completed"), status_of(out2, "boot_completed")
+    check("boot_completed is untouched by purpose (same verdict, never PASS on unscoped input)",
+          b1 == b2 and b1 in ("SKIP", "FAIL"),
+          f"boot={b1} capture={b2}")
```

Run: `python3 tests/test_require_frame.py` — expected 11/11 (**unproven until executed**; falsifier: any case still failing means the checker, not the test, moved again — re-read at pinned sha first).

### 10.2 `ledger.py` — single-writer append-only ledger, one-variable rule, claims, resumption

```python
#!/usr/bin/env python3
"""Append-only attempt ledger. Stdlib only. Single writer via flock.
Usage:
  ledger.py new  --parent RUN_ID --variable KEY --config config.json --owner moos --falsifier "..."
  ledger.py claim RUN_ID --owner ins
  ledger.py event RUN_ID --kind harvested --data '{"suite_exit":0,...}'
  ledger.py resume                      # list dispatched/running records needing harvest
"""
import argparse, fcntl, hashlib, json, os, pathlib, sys, time

ROOT = pathlib.Path(os.environ.get("LEDGER_ROOT", "state"))
LEDGER = ROOT / "ledger.jsonl"
LOCK = ROOT / "ledger.lock"

def canon_hash(cfg: dict) -> str:
    return hashlib.sha256(json.dumps(cfg, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

def _locked_append(rec: dict):
    ROOT.mkdir(parents=True, exist_ok=True)
    with open(LOCK, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        rec["ts"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        with open(LEDGER, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, sort_keys=True) + "\n")
        fcntl.flock(lk, fcntl.LOCK_UN)

def records():
    if not LEDGER.exists():
        return []
    return [json.loads(l) for l in LEDGER.read_text().splitlines() if l.strip()]

def latest(kind, run_id=None):
    for r in reversed(records()):
        if r["kind"] == kind and (run_id is None or r.get("run_id") == run_id):
            return r
    return None

def diff_keys(a: dict, b: dict):
    return sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))

def cmd_new(a):
    parent = latest("new", a.parent)
    if parent is None:
        print(f"LEDGER-FAIL parent {a.parent} not found"); sys.exit(2)
    cfg = json.loads(pathlib.Path(a.config).read_text())
    changed = diff_keys(parent["config"], cfg)
    if changed != [a.variable]:
        print(f"LEDGER-FAIL one-variable rule: changed={changed} allowed=['{a.variable}'] parent={a.parent}")
        sys.exit(1)
    ch = canon_hash(cfg)
    for r in records():
        if r["kind"] == "new" and r["config_hash"] == ch and latest("event", r["run_id"]) \
           and latest("event", r["run_id"])["data"].get("status") == "closed-pass":
            print(f"LEDGER-DEDUP identical config already closed-pass in {r['run_id']}; replay recorded")
            _locked_append({"kind": "replay", "run_id": r["run_id"], "config_hash": ch})
            sys.exit(0)
    run_id = f"{time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())}-{ch[:8]}"
    _locked_append({"kind": "new", "run_id": run_id, "parent": a.parent, "variable": a.variable,
                    "config": cfg, "config_hash": ch, "image_sha256": cfg.get("image_sha256"),
                    "repo_commit_sha": cfg.get("repo_commit_sha"), "owner": a.owner,
                    "falsifier": a.falsifier, "mandatory_next": a.next or ""})
    print(f"LEDGER-NEW {run_id} variable={a.variable} owner={a.owner}")

def cmd_claim(a):
    n = latest("new", a.run_id)
    if n is None:
        print("LEDGER-FAIL unknown run"); sys.exit(2)
    if n["owner"] != a.owner:
        print(f"LEDGER-FAIL owner mismatch: lane owned by {n['owner']}"); sys.exit(1)
    _locked_append({"kind": "claim", "run_id": a.run_id, "owner": a.owner})
    print(f"LEDGER-CLAIM {a.run_id} {a.owner}")

def cmd_event(a):
    _locked_append({"kind": "event", "run_id": a.run_id, "data": json.loads(a.data)})
    print(f"LEDGER-EVENT {a.run_id}")

def cmd_resume(_):
    for n in [r for r in records() if r["kind"] == "new"]:
        ev = latest("event", n["run_id"])
        status = ev["data"].get("status") if ev else "dispatched"
        if status in ("dispatched", "running"):
            print(f"LEDGER-RESUME {n['run_id']} status={status} owner={n['owner']} variable={n['variable']}")

p = argparse.ArgumentParser(); sub = p.add_subparsers(dest="cmd", required=True)
s = sub.add_parser("new"); s.add_argument("--parent", required=True); s.add_argument("--variable", required=True)
s.add_argument("--config", required=True); s.add_argument("--owner", required=True)
s.add_argument("--falsifier", required=True); s.add_argument("--next"); s.set_defaults(fn=cmd_new)
s = sub.add_parser("claim"); s.add_argument("run_id"); s.add_argument("--owner", required=True); s.set_defaults(fn=cmd_claim)
s = sub.add_parser("event"); s.add_argument("run_id"); s.add_argument("--kind", default="event")
s.add_argument("--data", required=True); s.set_defaults(fn=cmd_event)
s = sub.add_parser("resume"); s.set_defaults(fn=cmd_resume)
a = p.parse_args(); a.fn(a)
```

Seed control record once (`kind:new`, `run_id:control-0`, full proven config). Smoke: `python3 ledger.py new --parent control-0 --variable qemu_cpu --config lane-c.json --owner ins --falsifier "boot not worse >10%"` then repeat with two changed keys → expect `LEDGER-FAIL one-variable rule`.

### 10.3 Lane workflow (`.github/workflows/lane.yml`) — dispatch flags asserted, variant printed

```yaml
name: lane
on:
  workflow_dispatch:
    inputs:
      variant:      { description: "control|nodisplay|cpu76|gic3|blkunsafe|hz30|skiagl|nodexopt|nohostadb|widedisable|resAB|pidrearm|vndk-noLD|vndk-nover", required: true, default: control }
      insecure_adb: { description: "on (lab only)", required: true, default: "on" }
      selinux:      { description: "permissive (lab only)", required: true, default: permissive }
      live_minutes: { description: "pool A 360, pool B 60", required: true, default: "60" }
jobs:
  lane:
    runs-on: ubuntu-24.04-arm
    timeout-minutes: 350
    steps:
      - uses: actions/checkout@v4
      - name: Dispatch-flag assertion (four lanes died without this)
        run: |
          test "${{ inputs.insecure_adb }}" = "on" || { echo "LANE-FAIL dispatch insecure_adb=off"; exit 1; }
          test "${{ inputs.selinux }}" = "permissive" || { echo "LANE-FAIL dispatch selinux=enforcing"; exit 1; }
          echo "EXP variant=${{ inputs.variant }} run=${{ github.run_id }}" | tee -a "$GITHUB_STEP_SUMMARY"
      - name: Run lane
        run: bash scripts/run-lane.sh "${{ github.run_id }}" "${{ inputs.variant }}" "${{ inputs.live_minutes }}"
      - name: Upload raw artifact (always)
        if: always()
        uses: actions/upload-artifact@v4
        with: { name: pass-control, path: out-control/, retention-days: 30 }
```

`run-lane.sh` asserts the guest kernel cmdline carries `androidboot.insecure_adb=1` in the base stage and dies named otherwise (harness PR #7 semantics, `[R:L217]`), records `qemu-cmdline.txt`, and kills surviving QEMU on exit (PR #9 semantics, `[R:L241]`).

### 10.4 `scripts/vm.sh` — proven baseline + one-variable switch

```sh
#!/bin/sh
# usage: vm.sh RUN_ID VARIANT OVERLAY_QCOW2  (image bytes never modified; qcow2 overlay only)
set -eu
RUN_ID=$1; VARIANT=$2; DISK=$3
CPU=max; GIC=""; TB=""; BLK="cache=writeback,aio=threads"; DISP="-device ramfb"; VNC="-vnc 127.0.0.1:1"; MEM=8192
case "$VARIANT" in
  control)     : ;;
  nodisplay)   VNC=""; DISP="-device ramfb -display none" ;;   # ramfb kept: removal broke UEFI (RACE.md L34)
  cpu76)       CPU="cortex-a76" ;;
  gic3)        GIC=",gic-version=3" ;;
  blkunsafe)   BLK="cache=unsafe,aio=io_uring" ;;
  mem12288)    MEM=12288 ;;
  *) echo "VM-FAIL unknown variant $VARIANT"; exit 2 ;;
esac
ACC="tcg,thread=multi${TB:+,tb-size=$TB}"   # TB set only after -accel tcg,help unit check
set -- qemu-system-aarch64 \
  -machine "virt$GIC" -cpu "$CPU" -smp 4 -m "$MEM" -accel "$ACC" \
  -drive "file=$DISK,if=none,id=hd0,format=qcow2,$BLK" -device virtio-blk-pci,drive=hd0 \
  -netdev "user,id=n0,hostfwd=tcp:127.0.0.1:5555-:5555,hostfwd=tcp:127.0.0.1:5554-:5554" \
  -device virtio-net-pci,netdev=n0 \
  $DISP $VNC -device qemu-xhci -device usb-tablet -device usb-kbd \
  -chardev "file,id=hvc0,path=out-control/serial.log" -device virtconsole,chardev=hvc0 \
  -chardev "socket,id=hvc1,path=out-control/hvc1.sock,server=on,wait=off" -device virtconsole,chardev=hvc1 \
  -virtfs "local,path=out-control/hostshare,mount_tag=hostshare,security_model=none,id=hs" \
  -qmp "unix:out-control/qmp.sock,server=on,wait=off" -display none
printf '%s\n' "$*" > out-control/qemu-cmdline.txt
mkdir -p out-control/hostshare
exec "$@"
```

### 10.5 Guest probe/sampler/re-arm (`scripts/guest-stage.sh`, run on hvc1 root shell; versioned — kills M-5)

```sh
#!/system/bin/sh
# Raw-archiving guest stage. No head/cut on evidence paths. Every dump verified on share.
OUT=/data/local/tmp/ev; mkdir -p "$OUT"
HS=/mnt/host; mkdir -p "$HS" 2>/dev/null
mount -t 9p -o trans=virtio,version=9p2000.L hostshare "$HS" 2>"$OUT/9p.err" || true
probe_write_ready() { echo ok > "$HS/.wprobe" 2>/dev/null && [ -f "$HS/.wprobe" ]; }

archive() { # name cmd...  -> full output + command string, both archived
  n=$1; shift
  printf '%s\n' "$*" > "$OUT/$n.cmd"
  "$@" > "$OUT/$n.txt" 2>&1
  cp "$OUT/$n.txt" "$HS/$n.txt" 2>/dev/null || echo "HARNESS-EV-FAILED $n" 
}

# 1) binderfs census (cheapest check #1)
archive binder-census sh -c 'mount | grep -E "binder|ashmem"; zcat /proc/config.gz 2>/dev/null | grep ANDROID_BINDERFS || echo no-config-gz'

# 2) 2s pid census with REAL dumps (fixes never-written-dump defect, RACE.md 11:30)
last=""
while [ ! -f /data/local/tmp/ev/stop-sampler ]; do
  pids=$(pidof system_server || true); up=$(cut -d' ' -f1 /proc/uptime)
  echo "$up $pids" >> "$HS/ss-samples.txt"
  if [ "$pids" != "$last" ]; then
    echo "HARNESS-SS-TRANSITION uptime=$up before=$last after=$pids"
    if probe_write_ready; then
      logcat -d -b all > "$HS/ss-dump-$up-logcat.txt" 2>&1
      dmesg > "$HS/ss-dump-$up-dmesg.txt" 2>&1
      logcat -d -b kernel > "$HS/ss-dump-$up-init.txt" 2>&1
      for f in logcat dmesg init; do
        [ -s "$HS/ss-dump-$up-$f.txt" ] || echo "HARNESS-SS-DUMP-FAILED uptime=$up file=$f"
      done
      echo "HARNESS-SS-DUMP uptime=$up files=logcat,dmesg,init verified=on-share"
    else
      echo "HARNESS-SS-DUMP-FAILED uptime=$up reason=share-unwritable"
    fi
    # pid-keyed re-arm: reset started/service_lost latches, re-fire intent (bounded)
    echo "HARNESS-WIN-REARM reason=pid-change new=$pids"
    am start -a android.settings.DEVICE_INFO_SETTINGS >/dev/null 2>&1 || true
    last=$pids
  fi
  sleep 2
done &

# 3) wizard clear + readback (never claim from boot_completed alone)
pm disable-user org.lineageos.setupwizard >/dev/null 2>&1 || true
settings put global device_provisioned 1; settings put secure user_setup_complete 1
echo "HARNESS-WIN-WIZARD setup_complete=$(settings get secure user_setup_complete) provisioned=$(settings get global device_provisioned)"

# 4) bootanim gate on the SERVICE property, not the exit flag (RACE.md L46)
i=0; while [ "$(getprop init.svc.bootanim)" != "stopped" ] && [ $i -lt 84 ]; do sleep 5; i=$((i+1)); done
echo "HARNESS-WIN-BOOTANIM-SVC state=$(getprop init.svc.bootanim) waited=$((i*5))s"

# 5) focus evidence, RAW and full (seq205 shape; no head -6)
archive focus-raw sh -c 'dumpsys input; echo ----; dumpsys activity activities'
archive focus-line sh -c 'dumpsys input | grep -A4 FocusedWindows:; dumpsys activity activities | grep topResumedActivity | head -2'

# 6) capture: keep EVERY attempt; verdict per attempt; 5000B crash guard only
n=1
while [ $n -le 18 ]; do
  screencap -p "$OUT/attempt-$n.png" 2>"$OUT/cap-$n.err" || true
  b=$(wc -c < "$OUT/attempt-$n.png" 2>/dev/null || echo 0)
  h=$(sha256sum "$OUT/attempt-$n.png" 2>/dev/null | cut -d" " -f1 || echo none)
  echo "HARNESS-WIN-SCREENCAP attempt=$n bytes=$b hash=$h uptime=$(cut -d' ' -f1 /proc/uptime)"
  if [ "$b" -gt 5000 ]; then
    probe_write_ready && cp "$OUT/attempt-$n.png" "$HS/guest-settings-attempt-$n.png"
    [ "$h" = "${prev:-}" ] && echo "HARNESS-WIN-FRAME-REPEAT attempt=$n same-hash-not-retrying"
    prev=$h
  else
    echo "HARNESS-WIN-FRAME-EMPTY attempt=$n bytes=$b min=5000"
  fi
  n=$((n+1)); sleep 10
done
probe_write_ready && cp "$OUT/attempt-18.png" "$HS/guest-settings.png"
echo "HARNESS-WIN-END"
```

Host side runs `check-frame.py` on each kept attempt as it appears (§10.7); the capture claim additionally requires resumed non-FallbackHome Settings and `bootanim_svc=stopped` at the same uptime (capture gate, `[R:L46]`).

### 10.6 Fail-safe host library excerpt (`scripts/lib-safe.sh`)

```sh
# worked example of the lib.sh:819 defect class (01-conclusions #9)
feed_size() { wc -c < "$1" 2>/dev/null || echo 0; }

publish() { # non-fatal; recreates dirs every call (b52cfb9 semantics, RACE.md L80)
  d=$1; mkdir -p "$d/logs" "$d/win" || { echo "HARNESS-LIVELOG-FAILED mkdir $d"; return 0; }
  shift
  cp "$@" "$d/win/" 2>>"$d/logs/live-push.log" || echo "HARNESS-LIVELOG-FAILED cp $*" >> "$d/logs/live-push.log"
  return 0
}

write_win_evidence() { # EXIT trap: evidence exists even on die paths (#21 semantics)
  f=out-control/hostshare/guest-settings.png
  if [ -s "$f" ]; then
    printf 'pixel_check=%s bytes=%s sha256=%s\n' \
      "$(python3 tests/check-frame.py "$f" >/dev/null 2>&1 && echo pass || echo fail)" \
      "$(feed_size "$f")" "$(sha256sum "$f" | cut -d' ' -f1)" > out-control/win-evidence.txt
  else
    printf 'pixel_check=fail reason=no-frame\n' > out-control/win-evidence.txt
  fi
}
trap write_win_evidence EXIT
# every guarded substitution: routes=$(grep ... "$f" || true)  — never bare under set -e
```

### 10.7 `watcher.py` — instant in-runner reaction (0.25 s local poll; not executed here)

```python
#!/usr/bin/env python3
"""Local instant-reaction loop. Reads pixels for frames, exact text for logs.
Usage: watcher.py out-control/  (writes reactions.jsonl; prints reaction lines)"""
import json, pathlib, re, subprocess, sys, time
ROOT = pathlib.Path(sys.argv[1]); SERIAL = ROOT/"serial.log"; HS = ROOT/"hostshare"
FRAME_CHECK = pathlib.Path(__file__).with_name("check-frame.py")
BOOT = re.compile(r"Booting Linux on physical CPU")
BC   = re.compile(r"(?<![0-9A-Za-z_])boot_completed=(\d+)(?![0-9])")
WAIT = re.compile(r"monitoring for|waiting for|expected", re.I)
seen_png, off, boots, last_bc, armed = {}, 0, 0, None, False
def react(kind, **kw):
    rec = {"ts": time.strftime("%H:%M:%S"), "kind": kind, **kw}
    print("REACT", json.dumps(rec, sort_keys=True))
    with open(ROOT/"reactions.jsonl", "a") as f: f.write(json.dumps(rec)+"\n")
while True:
    if SERIAL.exists():
        with open(SERIAL, "rb") as f:
            f.seek(off); chunk = f.read().decode("utf-8", "replace"); off = f.tell()
        for ln in chunk.splitlines():
            if BOOT.search(ln): boots += 1; react("boot-marker", boots=boots)
            if not WAIT.search(ln):
                m = BC.search(ln)
                if m and m.group(1) != last_bc:
                    last_bc = m.group(1)
                    react("boot_completed", value=last_bc, scope="last", boots=boots)
                    if last_bc == "1" and not armed:
                        armed = True; react("stability-window-start", seconds=900)
            if "HARNESS-SS-TRANSITION" in ln: react("pid-transition", line=ln[:400])
            if "---- stream ended" in ln: react("stream-end-grace", grace_s=60)
    if HS.is_dir():
        for p in sorted(HS.glob("guest-settings-attempt-*.png")) + sorted(HS.glob("guest-settings.png")):
            st = p.stat()
            if seen_png.get(str(p)) == (st.st_size, st.st_mtime_ns): continue
            seen_png[str(p)] = (st.st_size, st.st_mtime_ns)
            r = subprocess.run([sys.executable, str(FRAME_CHECK), str(p)], capture_output=True, text=True)
            reason = next((l for l in r.stdout.splitlines() if l.startswith("verdict=")), "verdict=?")
            react("frame", path=str(p), bytes=st.st_size, exit=r.returncode, verdict=reason)
    time.sleep(0.25)
```

Smoke command on a runner: start watcher, `cp tests/fixtures/dialog-over-page.png out-control/hostshare/guest-settings-attempt-1.png` → expect `REACT frame … exit=1 verdict=…dialog-over-page` within ~1 s.

### 10.8 `suite_feed.py` — the same-artifact triple, **executed in this review**

```python
#!/usr/bin/env python3
"""Feed one raw lane artifact dir to the shared suite; record the suite line.
Usage: suite_feed.py RUN_ID ARTIFACT_DIR [--purpose capture] [--race RACE.md]"""
import pathlib, subprocess, sys
run_id, art = sys.argv[1], pathlib.Path(sys.argv[2])
purpose = "capture" if "--purpose" in sys.argv else "boot"
race = pathlib.Path(sys.argv[sys.argv.index("--race")+1]) if "--race" in sys.argv else pathlib.Path("RACE.md")
check = pathlib.Path(__file__).with_name("check.py")
r = subprocess.run([sys.executable, str(check), "--side", "ins", "--run", run_id,
                    "--race", str(race), "--artifact-dir", str(art), "--purpose", purpose],
                   capture_output=True, text=True, timeout=600)
print(r.stdout, end="")
summary = next((l for l in r.stdout.splitlines() if " summary " in l), "NO-SUMMARY")
verdict = "PASS" if r.returncode == 0 else ("UNPROVEN" if " fail=0 " in summary else "FAIL")
print(f"SUITE-LINE run={run_id} tree={subprocess.run(['git','rev-parse','HEAD'],capture_output=True,text=True).stdout.strip()[:12]} exit={r.returncode} verdict={verdict}")
sys.exit(r.returncode)
```

**Executed verification (this review, at gsi-race `83bd779`).** A fully-evidenced lane dir was built from the repo’s own real fixture `clean-page-f.png` (42072 B, sha256 `96d564ed…`): `serial.log` with one `Booting Linux` marker, exact `boot_completed=1` (no waiting-line), standalone run id, raw `mCurrentFocus`/`topResumedActivity` Settings lines, `pixel_check=pass bytes=… sha256=… w=1280 h=800`; `milestones.txt` with `HARNESS-STREAM-GATE-ENTRY starts=1 ends=0` then `…-EXIT starts=1 ends=0`; `win-evidence.txt` carrying matching bytes/sha; `hostshare/guest-settings.png`. Command and verbatim result:

```
python3 tests/check.py --side ins --run 999000111 --race RACE.md \
        --artifact-dir out-control --purpose capture
…
side=ins run=999000111 PASS boot_completed boots=1 scope=last boot_completed=yes window=12:00:01..12:09:52
side=ins run=999000111 PASS win-evidence bytes=42072 sha256=96d564ed42db1641 hash_match=png
side=ins run=999000111 PASS frame-pixel bytes=42072 w=1280 h=800 structural_only=yes page_verdict=frame-dialog
side=ins run=999000111 PASS frame-dialog frame_exit=0 reason=clean-page: page drawn, no centred card against its surround
side=ins run=999000111 PASS stream-milestones … gate_exit starts=1 ends=0
side=ins run=999000111 PASS focus-dialog source=log focus_prefix=topResumedActivity top_resumed=Settings
side=ins run=999000111 summary checks=13 pass=13 fail=0 skip=0 exit=0
```

This is the executable answer to “Feed artifact to suite — NOT DONE” `[B:04-recipe.md step 9]`: any real lane emitting exactly these five evidence files grades green; any missing one is a named SKIP/FAIL with its refetch. Also executed: `tests/run-frame-fixtures.sh` → exit 0, 4/4 PASS; `tests/test_frame_pixel_dims.py` → exit 0, 2/2 PASS; `tests/test_require_frame.py` → 7/11 (§10.1).

### 10.9 `stability_gate.py` — the owner’s definition, mechanized (host adb when proven; else bridge)

```python
#!/usr/bin/env python3
"""Stability gate: 15 min no framework pid change after boot_completed;
Settings focused 60 continuous s; zero new am_anr in window; frame judged; suite triple.
Usage: stability_gate.py SERIAL [--adb 127.0.0.1:5555]  (bridge mode: feed shell() over hvc1)"""
import hashlib, json, re, subprocess, sys, time
SERIAL = sys.argv[1]
ADB = ["adb", "-s", sys.argv[sys.argv.index("--adb")+1]] if "--adb" in sys.argv else None
def shell(cmd):
    if ADB: return subprocess.run(ADB+["shell", cmd], capture_output=True, text=True, timeout=20).stdout
    raise SystemExit("GATE-FAIL no transport: prove adb devices -l device + shell output first, or wire hvc1 bridge")
def anr_count():
    return int(shell("logcat -d -b events | grep -c am_anr || true").strip() or 0)
def focused():
    raw = shell("dumpsys input | grep -A4 FocusedWindows:; dumpsys activity activities | grep topResumedActivity | head -2")
    open("focus-window.txt","a").write(raw+"\n----\n")   # raw archived, never head -6 on the evidence itself
    bad = ("Application Not Responding","NotificationShade","FallbackHome","UsbDebuggingActivity")
    return ("com.android.settings" in raw) and not any(b in raw for b in bad)
pid0 = shell("pidof system_server").strip(); t0 = time.time(); a0 = anr_count()
streak_start = None; result = {"pid0": pid0, "anr0": a0}
while time.time() - t0 < 900:
    pid = shell("pidof system_server").strip()
    if pid != pid0:
        result.update(status="FAIL", reason="framework_pid_change", pid_now=pid, at_s=round(time.time()-t0,1))
        break
    if focused():
        streak_start = streak_start or time.time()
        if time.time() - streak_start >= 60:
            png = subprocess.run(ADB+["exec-out","screencap","-p"], capture_output=True, timeout=30).stdout if ADB else b""
            open("gate-frame.png","wb").write(png)
            v = subprocess.run([sys.executable,"tests/check-frame.py","gate-frame.png"], capture_output=True, text=True)
            da = anr_count() - a0
            ok = (v.returncode == 0 and da == 0)
            result.update(status="PASS" if ok else "FAIL", frame_exit=v.returncode, anr_delta=da,
                          frame_sha256=hashlib.sha256(png).hexdigest(), frame_bytes=len(png))
            break
    else:
        streak_start = None
    time.sleep(5)
else:
    result.update(status="FAIL", reason="window_elapsed")
print("STABILITY-GATE " + json.dumps(result, sort_keys=True))
json.dump(result, open("gate.json","w"))
sys.exit(0 if result.get("status")=="PASS" else 1)
```

PASS here is necessary, not sufficient: the quarter closes only when `suite_feed.py` on the **same run’s** artifact also exits 0 (triple, `[B:07-quarters.md]`).

### 10.10 `rt_probe.py` — one input → one changed pixel (the only realtime proof)

```python
#!/usr/bin/env python3
import hashlib, subprocess, sys, time
ADB = ["adb", "-s", sys.argv[1]] if len(sys.argv) > 1 else ["adb", "-s", "127.0.0.1:5555"]
def cap(tag):
    d = subprocess.run(ADB+["exec-out","screencap","-p"], capture_output=True, timeout=30).stdout
    open(f"rt-{tag}.png","wb").write(d); return hashlib.sha256(d).hexdigest()
before = cap("before"); t0 = time.monotonic()
subprocess.run(ADB+["shell","input","keyevent","KEYCODE_DPAD_DOWN"], timeout=15, check=True)
for _ in range(10):
    time.sleep(0.5)
    after = cap("after")
    if after != before:
        print(f"RT-PASS delta_s={time.monotonic()-t0:.2f} before={before[:16]} after={after[:16]}")
        sys.exit(0)
print(f"RT-FAIL no_pixel_delta before={before[:16]}")
sys.exit(1)
```

Repeat 3×; archive both PNGs + verdicts; judge content (a clock tick is not control — use a keyevent with a known visual effect, and compare focus lines too). Bridge fallback: same logic over hvc1 with guest-side `screencap` + sha, chunked transfer if the frame must cross the 4000-char bridge (raise cap per §8.0 first).

### 10.11 Lints — claims and shell fail-safety

```python
#!/usr/bin/env python3
"""lint_claims.py FILE.md — refuse 'proven' without a locator; refuse bare $(grep under set -e in *.sh."""
import pathlib, re, sys
bad = 0
for f in sys.argv[1:]:
    p = pathlib.Path(f)
    if p.suffix == ".md":
        for i, ln in enumerate(p.read_text().splitlines(), 1):
            if re.search(r"\bproven\b", ln, re.I) and not re.search(
               r"(sha256|[0-9a-f]{12,}|run[ =-]?\d{8,}|L\d+|:\d+|blob|\.md|\.py|\.sh|\.yml)", ln):
                print(f"CLAIM-FAIL {f}:{i} 'proven' without locator"); bad += 1
    if p.suffix == ".sh":
        t = p.read_text()
        if "set -e" in t:
            for i, ln in enumerate(t.splitlines(), 1):
                if re.search(r"=\$\((grep|wc|du|cat)\b", ln) and "|| true" not in ln and "|| echo" not in ln:
                    print(f"SHELL-FAIL {f}:{i} unguarded $() under set -e (false-absence class, RACE.md 22:30)"); bad += 1
sys.exit(1 if bad else 0)
```

---

## 11. Capability mapping (which operator does which job; fallback when missing)

| Job | Primary | Fallback if capability missing |
|---|---|---|
| Ledger writer / dispatch / crons | Moos (API-first, org owner) | Ins coordinator with same lock protocol; never two writers |
| Per-lane agents (≤ pool size) | both (M: many subagents; I: ≤25) | fewer lanes, same one-variable rule; never clone-fill |
| Artifact download mid/post-run | Ins (authenticated browser XHR route `[R:L399]`) | Moos API artifact zip with token; scheduled runs may not download artifacts — use a dispatched workflow `[R:L96]` |
| Tunnel for VNC | **runner-side** ssh -R (pinggy 443) — Moos VM cannot SSH (proxy-only egress) | Loki frame relay; bridge screenshots |
| Pixel reading | both (agents read images) + `check-frame.py` deterministic first | deterministic checker is mandatory; agent eyes are the second opinion, never the only one |
| Model panels | both, API-first with provenance headers | fewer models; §6.5 gate unchanged; browser answers labeled unattributed `[B:plans/ins/round2-README.md]` |
| Owner escalation | Slack/mail via either side | issue comment @owner; never silent drop (ack rule) |
| Secrets | vault → env (`GRAFANA_LOKI_KEY_FILE`, `GRAFANA_LOKI_USER` per `[R:tools/loki_live.py L24]`) | never print into logs/transcripts |

---

## 12. First 60 minutes (ordered, acceptance criterion per step)

1. **Pin & ingest (0–5 m):** fetch both repos at the shas above; verify `RACE.md` 305,701 B and `check.py` 35,445 B; ledger seeded with control config. *Accept:* hashes match this file’s header.
2. **Suite self-test (5–10 m):** run §10.8’s three commands + the full-evidence lane build. *Accept:* fixtures 4/4, dims 2/2, full-evidence 13/13 exit 0; require-frame 7/11 reproduced (defect confirmed, not assumed).
3. **Land step zero (10–25 m):** §10.1 patch PR + harness rebase onto main lib.sh/harness-win.sh; reviewer opposite org; 5-min clock. *Accept:* require-frame 11/11 on the patched head; merge sha recorded.
4. **Enabling diff (25–35 m):** variant input + EXP line + bridge cap/poll diff; control lane dispatched with `insecure_adb=on selinux=permissive`. *Accept:* `EXP variant=control` first serial line; cmdline assertion passes; stream gates ENTRY/EXIT live.
5. **Cheapest checks (35–50 m):** binderfs census from the control lane’s root shell (raw archived); dispatch vndk counterfactual pair; rt-probe armed for first settled lane. *Accept:* census file + sha in hash table; two ledger records with falsifiers.
6. **Wave 1 dispatch (50–60 m):** lanes B–E per §8.2, each one variable, each with pre-registered pass numbers. *Accept:* five ledger records, no identical config hashes, watcher running on each, first suite line at runner start recorded (or the miss recorded).

---

## 13. Risks, security, honest gaps

- **Security:** `insecure_adb=1` + permissive is lab-only and stamped on every artifact; adb-key authorization stays owner-closed; any public tunnel URL requires VNC password/basic-auth because the bridge issue is world-readable; no secrets in repo (loki key from env/file only).
- **What this plan does not cover (each with its closer):** the *cause* of the 196 s boot spread (closer: wave-1 medians per variant); the VNDK causation (closer: §8.1 pair); why SystemUI ANRs atop a drawn page (closer: pid census + full logcat dumps at transition, §10.5); whether `ro.hw_timeout_multiplier` ever helps (closer: same-config A/B, currently withdrawn); Moos-side suite input format parity (closer: the recorded top suite item — emit serial/milestones/PNG equivalents or a named adapter, `[R:L96]`); the unlanded stream-gate ENTRY/EXIT emitter (closer: land it — the reader is stricter than any emitter on main, so stream-milestones SKIPs until then, `[R:L465]`); tunnel durability beyond pinggy’s 60-min cap (closer: CF named tunnel lane).
- **Abandon-TCG criteria:** §8.5. **Anti-waste:** no lane without a falsifier; no quarter without the triple; no retry with identical bytes; no grader-only quarter; harvest before expiry.

---

## 14. Source ledger — what I actually read, at what depth, and what I executed

**Method:** full tarballs of both repos at the pinned HEADs (network fetch in sandbox); file trees enumerated blob-by-blob (gsi-race 13 files; gsi-boot-review 70 files incl. one PNG).

**Read verbatim, in full (gsi-race @83bd779):** `README.md`, `.gitignore`, `RACE.md` (all 497 lines / 305,701 B, including Goal, Standing instructions, every Proven-steps bullet 02:20→22:45, verbatim attempt-line quotations, and Not-yet-proven), `tests/check.py` (631 lines), `tests/check-frame.py` (239 lines), `tests/run-frame-fixtures.sh`, `tests/test_frame_pixel_dims.py`, `tests/test_require_frame.py`, `tests/fixtures/README.md`, `tools/loki_live.py`. Fixture PNGs used as pixels via the checker (all four).

**Read verbatim, in full (gsi-boot-review @db4728e):** `README.md`, `01-conclusions.md`, `02-failures.md`, `03-successes.md`, `04-recipe.md`, `05-unproven.md`, `06-root-causes.md`, `07-quarters.md`, `LICENSE`, `evidence/README.md`, `evidence/artifacts.md`, `evidence/probe/live-cmd-179.txt`, `evidence/probe/live-cmd-214.txt`, `evidence/model-fanout/README.md`, `evidence/model-fanout/{groq,mistral,cohere}.md` (raw, off-topic-anchored — treated as records, not plans), `evidence/model-fanout-mine/decisive-experiment-matrix-20261221.md`, `model-consult-gemini-20261221.md`, `model-consult-nvidia-cohere-20261221.md`, `model-consult-openrouter-20261221.md`, `model-consult-workersai-groq-20261221.md` (full incl. raw tails), `plans/README.md`, `plans/moos/brief.md`, `plans/ins/brief.md`, `plans/ins/README.md` (full incl. 15 reading notes), `plans/ins/model-versions.md`, `plans/ins/round2-README.md`, `plans/ins/round3-README.md`, `plans/moos/gemini-browser.md`.

**Read substantially:** `plans/ins/plans-groq.md` (Summary through Detailed Code items 1–8, chars 0–24,000 of 28,391; remainder not read verbatim — its defects cross-checked against the fully-read `plans/ins/README.md` notes 1–12).

**Structurally skimmed (headings + sizes + README verdicts; not verbatim):** the remaining ~45 model-plan files under `plans/ins/` and `plans/moos/` (round1/2/3 per-model answers, the flagged off-topic/fabricated browser files, and the `-code.md`/`plans-*.md` stubs). Their convergent recommendations are taken from the fully-read index files (`plans/README.md` “Convergent recommendations”, round READMEs) and the decisive matrix, not from unread bodies. The About PNG (`evidence/run-50562770380-settings-about.png`) was not re-opened pixel-wise here; its content grade is carried from the review’s own dual-read verdict `[B:01-conclusions.md#12]`.

**Executed during this review (new, reproducible evidence):**
1. `sh tests/run-frame-fixtures.sh` → exit 0; PASS dialog-over-page (exit 1), clean-page-f (0), clean-page-h (0), anr-no-page (2).
2. `python3 tests/test_frame_pixel_dims.py` → exit 0; 2/2.
3. `python3 tests/test_require_frame.py` → exit 1; **7/11** — four stale expectations at L63/L78/L81/L93 (§10.1), checker semantics match `RACE.md` L28 and the 18:45+ boot-scoping/focus rules.
4. Full-evidence synthetic lane from real fixture `clean-page-f.png` → `checks=13 pass=13 fail=0 skip=0 exit=0` (§10.8, verbatim lines quoted).

*End of file. One document, one plan: isolate one variable per lane, read every output the moment it exists, grade only raw artifacts, and close quarters only on the same-artifact triple — the mechanism the record itself prescribed (`07-quarters.md`) and never got to run.*
