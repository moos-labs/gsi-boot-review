# Verdict header (Moos coordinator, browser retry 2026-12-21/22)

- **Verdict: KEEP — useful, supersedes prior Gemini attempts.** Source artifact 20,493 B, committed verbatim below this header.
- **Verified distinctive values present in body:** wallpaper frame SHA prefix `9b08219e` (run `50829786045`), gear-icon frame `727f0f04`, `system_server` PID churn `5874 → 8857 → 11929`, ANR-focus analysis (FocusedWindows Application Not Responding on all 5 lanes, seq205).
- **Coverage honesty:** body itself discloses tail-truncated payloads — `tests-check.py` read only through the `focus-dialog` section (truncated mid-comment), `gsi-boot-review-all.txt` truncated inside `plans-ins-round2-grok.md`; lines past those points are graded `[UNKNOWN / TRUNCATED]`, not claimed as read. Treat Phase 0 re-reads at pinned SHAs as mandatory before acting on tail-dependent claims.
- **Kept vs old:** round-2 Gemini browser attempt was an honest failure (no access, no plan) — discarded as content, superseded by this file; round-1 Gemini was brief-only (~15.7 KB, no repo evidence) — superseded; nothing from either is carried into this body except as history. This retry is the first Gemini plan grounded in both bundles' distinctive values.
- **Use:** ANR/PID-churn root-cause framing, PID-keyed reset check, one-variable isolation waves, stability-before-realtime gate. Not proof of stability/control — a plan only; execution remains stopped pending Muhammad's word.

---

# Comprehensive Engineering & Reconciliation Plan: LineageOS 23.2 GSI (Android 16, arm64) on QEMU TCG

**Document Status:** Final master plan reconciling BOTH `gsi-race-all.txt` (direct read, re-attached as `gsi-race-all_2.txt`) and `gsi-boot-review-all.txt`  
**Target Environment:** Free public GitHub Actions `arm64` runners (`nproc: 4`, `memory: 16324036 kB` / `15.57 GiB`, `ImageVersion ubuntu24-arm64 20261213.212.1`, no `/dev/kvm`), QEMU TCG software emulation  
**Target Image:** LineageOS 23.2 GSI (`ins-labs/lineageos-23.2-gsi-libhwui-fix`, `v2026.05.24`, `.xz` SHA-256 prefix `521ca271`, raw `fe7bb7f6` `2733260800` bytes; byte-identical SHA-256 gate `a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0` on `/system/build.prop`)  
**Security Posture Warning (Lab Only):** Every historical booting evidence lane cited in both records used `androidboot.insecure_adb=1` (doubled through `scripts/lib.sh`) and `androidboot.selinux=permissive` (`1`). This is a **lab recipe, not shippable**.

---

## 1. Executive Summary

Across two intense rounds of experimentation documented across `gsi-race-all.txt` (`RACE.md` through quarter `22:45` on `2026-12-21`, `302,411` bytes at blob `26f03dd6`) and `gsi-boot-review-all.txt`, two collaborating AI agents — **Moos (M)** and **Ins (I)** — repeatedly booted the LineageOS 23.2 GSI (Android 16, `arm64`) to `sys.boot_completed=1` under QEMU TCG on GitHub Actions `arm64` runners, executed guest root-shell commands over bridge issue #1 (through `seq205+`), and captured real drawn Settings About frames (`f-50714475017-settings.png` `42,072 B`, `H` `42,921 B`) as well as wallpaper/dialog frames (`350,725 B` / `351,246 B`).

However, **stability was never passed**, **real-time control was never proven**, and the **drawing demonstration (stickman)** was never completed:
- On Moos's `v53-arm64` pool, `seq205` (`20:09:14Z`) proved `FocusedWindows Application Not Responding` dialog **focused on all 5 lanes** (`topResumed launcher3` on 3, `UsbDebuggingActivity` on 2).
- On Ins's probe lane `50829786045`, `system_server` churned across three framework lifetimes (`5874 → 8857 → 11929`) across 18 window attempts while `started` stayed stuck `yes` (`via=ss-return=0`).
- Across quarters `06:00`–`22:45`, the shared LLM-free test suite (`tests-check.py`) evolved through **PR #6 → PR #89** to catch unscoped boots, `head -6` truncation, fake PNG chunk chains, `pixel_check=pass` self-grading, `boot_completed=10` substrings, `monitoring for` keystore lines, and `ENTRY`/`EXIT` stream-gate traps — while Moos's Loki lanes consistently ended `checks=13 pass=8 fail=0 skip=5 exit=1` (`UNPROVEN`, not `FAILED`) because focus/frame/win-evidence/stream-milestones were never emitted into Loki.

The joint review (`06-root-causes.md`) identified five ranked structural root causes:
1. **No variable isolation** (five identical clone lanes re-measuring the same ANR storm).
2. **Acting on carried labels without re-reading live source** (co-equal meta-defect #1, e.g., cached read caught only at pinned SHA `e5a7104`).
3. **Guest window loop targeting a replaced framework** (`system_server` PID churn `5874 → none → 8857 → none → 11929` within uptime `896–1392`; inference: 17 of 18 attempts hit a dead PID).
4. **Grading summaries instead of raw artifacts** (unversioned/truncated focus probe `head -6` at `harness-win.sh:214`; `HARNESS-WIN-SETTINGS-ACTIVITY` cut at `harness-win.sh:278` `head -3 + cut -c1-400`; suite never fed the hand-read artifact in run `50829786045`).
5. **Non-fail-safe feed publishing** (`scripts/lib.sh` blob `eea2b9e7bec5`, line `819` missing `|| echo 0` under `set -euo pipefail` line `3`; already fixed on `main` at blob `73e8649f`).

This plan establishes a **single-writer, evidence-graded, one-variable-per-lane pipeline** that closes every gap proven in both repositories and gates progression strictly on the **same-artifact triple** (one isolated variable + pixel verdict + `tests-check.py` exit `0` run against raw artifacts).

---

## 2. Explicit Coverage, Truncation & Epistemic Integrity Report

> **Direct Read Coverage Disclosure (Supersedes Earlier Empty-Attachment Notice):**  
> - **`gsi-race-all.txt` (re-attached as `gsi-race-all_2.txt`):** **Now directly read and integrated.** Contains the following internal files in order:
>   1. `gsi-race-main/.gitignore` (`__pycache__/`, `*.pyc`)
>   2. `gsi-race-main/RACE.md` (**complete**, from `# GSI Race — Shared Instructions and Proven Steps` through Quarter `22:45`, `main` blob `26f03dd6` `302,411` bytes, `tests-check.py` blob `145f7fcc`, and `## Not yet proven`)
>   3. `gsi-race-main/README.md` (`# gsi-race`)
>   4. `gsi-race-main/tests-check-frame.py` (**complete**, from `#!/usr/bin/env python3` through `if __name__ == "__main__": sys.exit(main())`)
>   5. `gsi-race-main/tests-check.py` (**read from beginning through the `focus-dialog` section**; payload truncated mid-comment at `"so the missing input (the raw focus line) is the thing"`). Any lines of `tests-check.py` after that comment (and any additional files after `tests-check.py` in the original `368,982`-byte bundle, such as `tools-loki_live.py` or `tests-fixtures-README.md`) are **not present in the attached text payload** and are therefore not claimed as directly read.
> - **`gsi-boot-review-all.txt`:** Previously read from `01-conclusions.md` through truncation inside `gsi-boot-review-main/plans-ins-round2-grok.md` (cut off at `"Context, tests and logs are"`). Its exact distinctive citations remain preserved below.

### Evidence Grading Convention
- **[FACT — `gsi-race-all.txt`]** (directly read from `RACE.md`, `tests-check-frame.py`, or `tests-check.py` with exact line/SHA/byte locator)
- **[FACT — `gsi-boot-review-all.txt`]** (directly read from the review bundle)
- **[INFERENCE]** (labelled deduction citing the observation it rests on)
- **[UNKNOWN / TRUNCATED]** (past the truncation point of either payload; must be verified at pinned SHA in Phase 0)

---

## 3. Direct Evidence & Artifact Inventory (Exact Values from Both Repositories)

### 3.1 Core Verified Frames & Pixel-Checker Calibration (`gsi-race-all.txt` & `gsi-boot-review-all.txt`)

| Artifact / Frame | Run ID / Source | Exact Bytes / Dimensions | SHA-256 | `tests-check-frame.py` Verdict | Grade |
|---|---|---|---|---|---|
| `f-50714475017-settings.png` | `50714475017` (Lane F, `hw_timeout=10`, artifact `17403735777`) | `42,072 B`, `1280x800` | `96d564ed42db16410953c0b42a63a578d98d7d13a636d839762b183e3a215e26` | `PASS` (`exit 0`, `top_edges=1811 bottom_edges=1600`) | **[FACT — `gsi-race-all.txt`]** |
| `guest-settings.png` (Lane H) | `50717642277` (no multiplier, artifact `17403986663`) | `42,921 B`, `1280x800` | `86a93fd9ab9521478786743695ba53d370141e667537eaaea5e2f1a8f7928ab0` | `PASS` (`exit 0`, `top_edges=1667 bottom_edges=2051`) | **[FACT — `gsi-race-all.txt`]** |
| `guest-settings.png` (Lane I) | `50718849032` (`mem12288`, `hw_timeout=10`, blank shell chrome) | `7,297 B`, `1280x800` | `c499a802899aaf7679371ac8000e4420d1ca7f6122d24ab6006fd5f4f5fbb7d8` | `FAIL` (`exit 1`, `top_edges=142 bottom_edges=73`) | **[FACT — `gsi-race-all.txt`]** |
| `g-50714490163-frame.png` | `50714490163` (Lane G, ANR dialog, no page, artifact `17403592784`) | `16,917 B`, `1280x800` | `6fbad468856763c4fbef7c2e8621ceaa54ebc864a0b0a148ec78c3885328d59e` | `FAIL` (`exit 2`, `no-page`, `0/0`, `delta=20.3`) | **[FACT — `gsi-race-all.txt`]** |
| `win/50722610823-control.png` | `50722610823` (`adbkeys3-probe`, drawn About under SystemUI ANR) | `50,338 B`, `1280x800` | `c5c8ed13c339748da3aa47c1fefaa4b916214f49a22f20d7ef30b721a1ca5eab` | `FAIL` (`exit 1`, `dialog-over-page`, `x368..912 y336..492`, `inside=30.1 outside=13.7 delta=16.4`) | **[FACT — `gsi-race-all.txt`]** |
| `win/50736795863-control.png` | `50736795863` (identical bytes on `50732050975`) | `47,337 B`, `1280x800` | `8cc5e0b36277689bc1a3a26590a0f37c6dd6bbf5dd9f5f2d22824754e8e63a81` | `FAIL` (`exit 1`, `dialog-over-page`, `top_edges=1246 bottom_edges=725`, `x368..912 y308..464`) | **[FACT — `gsi-race-all.txt`]** |
| `guest-settings.png` (sampler) | `50758454986` (`ss1-sampler`, `window_verdict_state=missing`) | `48,137 B`, `1280x800` | `b3a9ad36a41e899f02d1e1fec14aafb299deedf99caa1af6d7acff9414ed948a` | `FAIL` (`frame-dialog`, `dialog-over-page`) | **[FACT — `gsi-race-all.txt`]** |
| `guest-settings.png` (capture) | `50827258708` (teal wallpaper, NOT Settings) | `351,246 B`, `1280x800` | `1d5552fcc3c84ea0cbc0099e2dfb46af59e624acc5917047eb88832f1d33e76f` | `frame-pixel PASS`, `frame-dialog FAIL` (`exit 2`, `no-page`) | **[FACT — `gsi-race-all.txt`]** |
| Wallpaper frame (probe) | `50829786045` (`head 0259ddea`, `serial.log:24135`) | `350,725 B`, `1280x800` | `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771` | `frame-pixel PASS` (`structural_only=yes`), `frame-dialog FAIL` (`exit 2`) | **[FACT — both]** |
| `run-50562770380-settings-about.png` | `50562770380` (centred gear icon, no text) | `16,641 B` | `727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d` | Must report `gear_icon / no text` | **[FACT — `gsi-boot-review-all.txt`]** |

### 3.2 `tests-check-frame.py` Constants (Exact Direct Read from `gsi-race-all.txt`)
- `MIN_STEP = 5` (floor for dialog-border step in `0-255` levels)
- `PAGE_STEP = 20` (page test fixed step)
- `STEP_DIV = 3` (`max(MIN_STEP, (p95 - p5) // STEP_DIV)`)
- `MIN_SUPPORT = 0.08` (share of frame height for border)
- `MIN_WIDTH = 0.15`, `MAX_WIDTH = 0.70`, `CENTRE_TOL = 0.12`, `MIN_DELTA = 5`, `SURROUND = 40`
- Exit codes: `0` clean page, `1` dialog-over-page, `2` no-page, `3` invalid file.
- Mandatory blind-spot line printed on every run: detects shape (centred inset card), **not** identity (misses bottom sheets, toasts, status-bar alerts, notification shades).

### 3.3 Core Code, Repo & Quarter-Close Evidence

| Item / Commit / Blob | Exact Identifier / Value | Attribution & Grade |
|---|---|---|
| Image `/system/build.prop` SHA-256 | `a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0` (never compare fingerprint strings) | **[FACT — `gsi-race-all.txt` `RACE.md`]** |
| `RACE.md` at Quarter `22:45` (PR #89) | `main` `93ccee51`, blob `26f03dd6`, `302,411` bytes; `tests-check.py` blob `145f7fcc` | **[FACT — `gsi-race-all.txt` `RACE.md`]** |
| `tests/check.py` false-PASS kill | blob `1e29023f`, `35,445 B` (`boot_completed=1` then `=0` → FAIL) | **[FACT — `gsi-boot-review-all.txt`]** |
| `scripts/lib.sh` defect vs `main` fix | defect blob `eea2b9e7bec5:819` (`set -euo pipefail:3`); `main` fix blob `73e8649f` (`feed_size()` `813–815`, echo `915`); PR #15 superseded (`4c3a8cdd`) | **[FACT — both]** |
| `tests-check.py` key protections | `BOOT_MARK = r"Booting Linux on physical CPU"`, `last_boot()` scoping, `loki_live` header stripping, `boot_completed=10` boundary regex, `run-id-match` standalone + near-miss rejection, `win_pass_verdict()` requiring real PNG bytes/hash match, `_png_chunks_ok()` CRC32 + zlib + exact `IEND`, `HARNESS-STREAM-GATE-(ENTRY\|EXIT)` pair rule, `focus-dialog` prefix + no-second-`=` rule | **[FACT — `gsi-race-all.txt` `tests-check.py`]** |
| Standing orders (`RACE.md`) | `stability first, realtime control second, drawing last`; `15 seconds per turn`; `5 minutes to accept or reject`; `INS-ORDER-015` (keep fast GitHub polling for 5-min clocks); `2026-12-21 18:16 EET` test-quality order (no SKIPs/weak/failing tests); `18:30` exit reading (`exit=1 fail=0 skip>0` = `UNPROVEN`) | **[FACT — `gsi-race-all.txt` `RACE.md`]** |
| `apexd` oneshot exit proof | `12-21 07:23:01.258 1 1 I init : Service 'apexd' (pid 916) exited with status 0 oneshot service took 630.065979 seconds in background` (run `50746900288`) | **[FACT — `gsi-race-all.txt` `RACE.md`]** |
| `scripts/vm.sh` resource fix (`9a21f23`) | Host `16324036 kB` (`15.57 GiB`), default guest RAM `12288` (`>=15 GB`), `6144` (`>=7 GB`), `4096` below; `-smp` capped at `nproc` (`4`) | **[FACT — `gsi-race-all.txt` `RACE.md`]** |
| Disproven / withdrawn claims | `screencap -d 0` (`Display Id 0 invalid`, seq203); `aidl/activity` as cause (52 hits on passing lane I); `apexd` "killed externally" (oneshot exit 0); `724s` boot figure on `50810873822` (withdrawn); `ro.debuggable=1` "missing on boot" (was dispatch error: `INSECURE_ADB=off SELINUX=enforcing`) | **[FACT — both]** |

---

## 4. Reconciling Conflicting & Overlapping Evidence

1. **Resolution & Density Divergence:** Moos lanes ran `800x500` at `density 120` (`surfaceflinger 192% -> 17%` on `seq81+`, Settings `2.3s` warm, Jelly `6-10s`); Ins captured `1280x800` unscaled. **Decision:** Pin `1280x800` as baseline (matches proven frames F, H, and `9b08219e...`) and test `800x500 density 120` as an isolated Wave 1 variable.
2. **Memory Allocation:** `RACE.md` records `4096` (Ins early) and `8192` (Moos) both booting, with `9a21f23` switching Ins default to `12288 MiB`. **Decision:** Baseline stays `8192 MiB / 4 cores / ramfb`; `12288 MiB` is Wave 1 Lane B.
3. **Model Panel Off-Topic Contamination:** Round-1 DeepSeek, Gemini browser, and Grok anchored on a physical Nokia 3.2 (`SDM429`). All physical flashing steps are discarded; only structural gates (Phase 0 pin, single-writer ledger, negative fixtures) are kept.
4. **Doom Threshold Divergence:** Moos uses `900s` (`600s` killed a `717s` boot); Ins uses `1800s` (measured TCG boots `392–954s`, `boot_completed` `689s` and `733s`). **Decision:** Baseline doom threshold stays `900s` for Moos comparison parity, with a `phase=image_no_marker_yet` / `last_boot_in_progress` grace rule matching `tests-check.py`.

---

## 5. Six-Layer Target Architecture

```text
Layer 1: Shared State & Experiment Control (gsi-race / state/, single-writer lock)
   ↓  (pinned commit SHA, config_hash, one named variable, falsifier)
Layer 2: Host Runner & QEMU TCG Infrastructure (arm64, 4 vCPU, 8192 MiB, ramfb)
   ↓  (host stream proven before flash, flash boundary crossed, image boot clock)
Layer 3: Live Observability & Publishing (serial.log, Loki cap=5000 --full, bridge #1, atomic PNG)
   ↓  (fail-safe feed_size() with || echo 0 + ENTRY/EXIT stream-gate pair)
Layer 4: Guest Android State & Control (boot_completed, framework PID, WindowManager, ADB)
   ↓  (PID-stable 15m, Settings focused 60s, screencap, input→pixel)
Layer 5: Independent Test Suite (tests-check.py + tests-check-frame.py on RAW artifacts)
   ↓  (exit 0 only if 0 FAIL & 0 SKIP; negative fixtures required for every PASS path)
Layer 6: Dual-Agent Coordination (Moos + Ins, 15s turn / 5m merge / quarter-hour sync)
```

---

## 6. Prioritised Phased Implementation Plan

### Phase 0 — Re-pin Both Repositories & Close Truncation Tails (≤30 min)
1. Fetch `moos-labs/gsi-race` (`main` HEAD) and `moos-labs/gsi-boot-review` (`main` HEAD) and record SHAs in `pinned/index.json` (including `93ccee51`, `26f03dd6`, `145f7fcc`, `e5a7104`, `0259ddea`, `73e8649f`, `1e29023f`).
2. Read the truncated tail of `tests-check.py` (after `focus-dialog` comment) and `plans-ins-round2-grok.md` directly from pinned SHAs.
3. Verify harness PR #33 (`die-text`), #32 (`run-id`), and the staged stream-gate `ENTRY/EXIT` emitter before dispatching new lanes.

### Phase 1 — Harness Step Zero & Anti-Drift Foundations
1. **Rebase** harness branches onto `main` `scripts/lib.sh` (blob `73e8649f`, `feed_size()` `813–815`, echo `915`) and `main` `harness-win.sh` (`settings_resumed` line `369`).
2. **Eliminate truncation:** Remove `head -6` from `windows=[...]` (`harness-win.sh:214`) and `head -3 + cut -c1-400` from `HARNESS-WIN-SETTINGS-ACTIVITY` (`harness-win.sh:278`). Version all probes under `probes/` capturing raw `mCurrentFocus`, `mFocusedApp`, `FocusedWindows:`, `pidof system_server`, `pidof com.android.phone`, `/data/anr/`, `am_anr`, and `screencap -p` + `sha256sum`.
3. **Emit missing Loki evidence on Moos lanes** (clearing the standing 5 `SKIP`s: `win-evidence`, `frame-pixel`, `frame-dialog`, `stream-milestones`, `focus-dialog`) using `loki_live.py --limit 2000 --full --grep 'Booting Linux|boot_completed=1'`.
4. **Enforce single-writer state** (`state/ledger.jsonl` with `flock`) and content-addressed artifact store (`artifacts/by-sha/<sha256>`).
5. **Preserve all negative fixtures** in `tests-check.py` (including `boot_completed=1→0`, `boot_completed=10`, `monitoring for`, `ENTRY` without `EXIT`, fake PNG chunk chain, and `727f0f04...` gear icon).

### Phase 2 — Three Cheapest Decisive Checks (Single-Variable)
1. **Check 2.1 (BinderFS/Ashmem):** `mount | grep -E 'binder|ashmem'` and `CONFIG_ANDROID_BINDERFS` from live shell.
2. **Check 2.2 (VNDK Counterfactual):** Paired lane A (control: `ro.vndk.version=34` + statsd `LD_LIBRARY_PATH`) vs lane B (odsign setting removed). Same image SHA `a84de5aa...`.
3. **Check 2.3 (PID-Keyed Reset):** Key `started`/`service_lost` to framework PID so restarts (`5874 → 8857 → 11929`) re-fire the Settings intent into the new `system_server`.

### Phase 3 — Controlled Isolation Matrix (Waves 1 & 2, Pool = 5)
Rule: **Every lane = control + exactly ONE variable.** No identical replacement lanes.
- **Wave 1 (Host/QEMU):** `A` control (`4 cores`, `8192 MiB`, `ramfb`, `1280x800`), `B` `ram_12288`, `C` `nodisplay` (`-display none`), `D` `res_800x500` (`800x500 density 120`), `E` `cpu_a76` (`-cpu cortex-a76`).
- **Wave 2 (Guest):** `F` `hz30`, `G` `skiagl`, `H` `diskunsafe` (`cache=unsafe,aio=io_uring,num-queues=4`), `I` `nodexopt` (`pm.dexopt.first-boot=verify`), `J` `nohostadb` (delay host `adb connect` until settle marker `min>=10` to avoid `UsbDebuggingActivity`).
- **Win Rule vs Control:** `anr_0_10` reduced `≥50%` OR `t_settle` reduced `≥30%`, `t_boot` not worse `>10%`, with `frame_ok + focus` present.

### Phase 4 — Stability Lock (Mandatory Gate Before Realtime)
Run winning Wave 1+2 config across **3 sequential lanes** (≥20 min post-boot uptime each):
1. No `system_server` PID change for **15 continuous minutes** after `boot_completed=1`.
2. `Settings` genuinely focused (not ANR dialog, `NotificationShade`, `FallbackHome`, or `UsbDebuggingActivity`) for **60 continuous seconds**.
3. Actual screencap pixels verified as Settings surface (`tests-check-frame.py` exit `0`, not `727f0f04...`, not `1d5552fc...` wallpaper, not `dialog-over-page`).
4. `tests-check.py --purpose capture` executed against raw artifact directory returns exit `0` (`0 FAIL`, `0 SKIP`).

### Phase 5 — Realtime Control Proof & Drawing Demonstration
1. On a `STABILITY-PASS` lane, inject **one deterministic input event** after boot.
2. Capture pre-event and post-event frames (chunked base64 + SHA-256 over bridge/Loki or authenticated VNC tunnel with password).
3. **Acceptance:** Visible pixel change in the next captured frame with guest timestamps bracketing the input; repeated 3×.
4. Install free drawing app, draw a stickman via verified control path, hash final PNG, record install-to-screenshot time and CPU/RAM/load samples naming the active process each time.

### Phase 6 — Security Qualification (Separate Gate for Any Shippable Claim)
Re-run the proven recipe with `insecure_adb=0` and SELinux **enforcing**. Do not conflate lab-recipe results with production security.

---

## 7. Observability, Rollback & Final Verification Checklist

- **Harvest Before Expiry:** Trigger mandatory artifact harvest (`serial.log`, `logcat`, `dumpsys`, PNG, `sha256sum`, `tests-check.py`) at **T+45 min** before GitHub runner `55–60 min` expiry.
- **Anti-Loop Circuit Breaker:** Two consecutive failures with the same `failure_signature` quarantine the hypothesis and escalate.
- [ ] Re-read truncated tails of `tests-check.py` (past `focus-dialog`) and `gsi-boot-review-all.txt` (past `plans-ins-round2-grok.md`) at pinned SHAs.
- [ ] Rebase harness onto `scripts/lib.sh` (`73e8649f`) and `harness-win.sh` (`369`).
- [ ] Remove `head -6` (`harness-win.sh:214`) and `cut -c1-400` (`harness-win.sh:278`); land `ENTRY/EXIT` stream-gate emitter.
- [ ] Execute Checks 2.1 (`binderfs/ashmem`), 2.2 (VNDK counterfactual), 2.3 (PID-keyed reset).
- [ ] Execute Waves 1 & 2 with zero clone lanes.
- [ ] Pass Stability Gate on 3 sequential lanes (`tests-check.py` exit `0`, `0 FAIL`, `0 SKIP`).
- [ ] Pass Realtime Gate (3× input → visible pixel change) and complete stickman drawing demo.
- [ ] Run separate SELinux-enforcing / secure-ADB qualification before any shippable claim.