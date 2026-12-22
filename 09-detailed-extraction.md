# 09 — Detailed extraction: LineageOS 23.2 GSI under QEMU TCG (curated synthesis)

Inputs (plain text only, deduped across all four): `/tmp/extract-a.md` (927 items, Moos round-3 + retry-browser), `/tmp/extract-b.md` (1301 items, **all `plans-ins-*`**), `/tmp/extract-c.md` (821 items, Moos API round1/round2/retry), `/tmp/extract-d.md` (ground truth: `01-conclusions.md`…`08-consolidated-plan.md` + `evidence-*`), plus `08-consolidated-plan.md` and `04-recipe.md`. Preference: proven (artifact/code locator) > convergent > named-omission/full-read > partial-disclosed > no-read-claim (convergent only, flagged) > single-source with exact value + falsifier. Every item: exact verbatim command/flag/prop/code/value, source file(s), coverage label, why, expected/falsifier. `INVALID` = wrong as written, do not run. `DISPROVEN` = run and failed. `UNPROVEN` = no lane artifact yet. Actionable steps (§13) use Ins schema `ID/RUN/DO/SOURCE/EXPECT/FALSIFY/RISK/VERIFY`; VERIFY rule: verbatim command checkable in repo or documented CLI/API at named version, else `unverified — needs one command on runner`.

## Ins edits incorporated explicitly (override older text)

1. **Phase-scoped doom:** boot `900 s` to `sys.boot_completed=1`; settle `+1800 s`; hard cap `2700 s`. Flat `1800 s` contradicted by recorded `689 s`/`733 s` boots. Corroboration: `600 s` killed `717 s` boot; TCG range `392–954 s`; matrix `900 s` boot-fail doom.
2. **Baseline = post-step-zero rebase commit, not `0259ddea`** (historical best-run head, run `50829786045`). Step zero: rebase onto main `scripts/lib.sh` `feed_size()` + main `harness-win.sh` `settings_resumed` line 369.
3. **`tests-check.py:458` 30,000-byte frame floor still present vs `RACE.md:86` replace order — unresolved.** Until removed, suite frame verdicts are size verdicts. Distinct from `5000` B crash guard.
4. **`12288` config under test; `8192` older** proven-boot recipe. Tier rule `12288` ≥15 GB / `6144` ≥7 GB / `4096` below, `QEMU_MEM` overrides. Pair still confounded until A/B on post-rebase baseline.
5. **Index covers no Ins-side plans; `plans-ins-*` included fully** via extract-b (1301 items), Appendix B inventory, B-tagged items throughout.

## Curated item counts per layer (this file)

| Layer | Items | Extract pool |
|---|---:|---|
| ground truth G | 28 | D |
| host / runner | 35 | A 72 + B 635 + C subset |
| QEMU | 35 | A 132 + B 87 + C subset |
| kernel / cmdline | 17 | A 56 + B 67 + C subset |
| init / props / vendor rc | 17 | A 118 + B 106 + C subset |
| framework / ANR / watchdog / dexopt | 20 | A 311 + B 180 + C subset |
| SurfaceFlinger / HWUI / display | 11 | A 29 + B 19 + C subset |
| input | 8 | A 51 + B 8 + C subset |
| capture / frame judgement | 12 | A 89 + B 120 + C subset |
| transport | 9 | A 69 + B 79 + C subset |
| workflow / ledger / check / probe code | 18 | inside host in A/B; separated here |
| tools / versions | 7 | C inventory 11 distinct |
| contradictions resolved | 32 | D §11 lists 20; A/B/C add more |
| actionable steps (Ins schema) | 12 | §13 STEP-00..STEP-11 |
| session-1 sequence | 10 | Ins §0, gates verbatim (§14.3) |
| **Total curated items** | **260** | **3049 extract items + D ground truth** |

Coverage labels: `full read`, `named omission`, `partial disclosed`, `no read claim` (stricter test: token arithmetic/file probes/header evidence); single authority `plans-README.md@857fdabf` — 0 `full read` rows remain after probe test, so no item below is labelled `full read`. Shorthand: `D` extract-d; `08`/`04` plan/recipe; `A:` Moos round3/retry-browser; `B:` Ins; `C:` Moos API.

## 0. Subject, goal order, proven core (extract-d)

| ID | Exact verbatim | Source + coverage | Why | Expected / falsifier |
|---|---|---|---|---|
| G-01 | `ins-labs/lineageos-23.2-gsi-libhwui-fix` `v2026.05.24`, LineageOS 23.2, Android 16, arm64, A-only vanilla, `SHA gate untouched` | D §1; 08 Subject; 04 Reported only (M) byte-identical | `/system` byte edit violates gate | Hash matches gate or lane proves nothing |
| G-02 | GitHub Actions arm64, QEMU TCG, no KVM, x86 forbidden, runner `4 cores/16GB`, no `/dev/kvm` | D §1; 08 | Emulation ceiling | `/dev/kvm` present never observed |
| G-03 | `insecure_adb=1` + SELinux permissive every success lane; `lab recipe, not shippable` | D §1; 01/03/04/08 §1 | No transfer to secure config | Enforcing boot never shown |
| G-04 | Goal: 1 Stable (responsive, no ANR dialog), 2 live control (see screen, act post-boot), 3 drawing last | D §1; 08 (Muhammad) | Prerequisites before demos | Execution stopped pending explicit go |
| G-05 | vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` statsd-only + `ro.vndk.version=34` | D §2 Proven; `boot-test.yml` branch `v53-arm64`, `moos-labs/gsi-boot-test` | Booting config; presence proven, causation not | Ablation pair W-03/STEP-05 |
| G-06 | Causation UNPROVEN: missing VNDK v36 APEX/linkerconfig; `odsign libstatspull` | D §2; 01 #2 | Mechanism unisolated | Removed vs restored lane |
| G-07 | Broader LD poisons vendor (keymint/vold loops), Reported only, no run id | D §2; 01 #13 | Bounds LD to statsd-only | Run id+log or clean broader lane |
| G-08 | Run `50829786045`: head `0259ddea`, `harness/win-capture-order-probe`, image `v53-arm64`, `stage=control`, `wincap=on`, wizard disabled, provisioned | D §2; 04 Proven (I) | Historical best run; baseline now post-rebase | Config-hash diff vs control |
| G-09 | Animations `0`, bootanim killed, wizard disabled, `device_provisioned=1`, `user_setup_complete=1`, Dev options + USB debugging on | D §2 | Booting config values | `settings get` readbacks F-14 |
| G-10 | `anim0+bootanim kill+pm disable phone` `boot-test.yml:900-911`; websockify/noVNC `1013-1021`; blob `e01c373c` `89,768 B`; harness `71586dc1`; `QEMU_MEM=8192` (older) | D §2 matrix header | Re-read locators before edits | Drift = new variable |
| G-11 | Boot `305.570238` vs `501.549596` (196 s); recent `~650–765 s`; `343-1066s`; boots `689 s`,`733 s`; range `392–954 s` | D §4; A | Single-lane A/B is noise; phase doom | Per-lane timed table |
| G-12 | Run 50829786045: `boot_completed` uptime `714`; `BOOTANIM-SVC state=stopped` `882`; `wizard_in_disabled_list=1` `890` | D §4; 04 | Proven markers | Absence = config drift |
| G-13 | Pid `5874→none→8857→none→11929` uptime `896–1392`; 17/18 attempts at replaced framework | D §6 Proven (I) | Rejects stability | One pid across window |
| G-14 | Gate: no pid change `15 min` post-boot + Settings focused `60 s` + pixels Settings + no ANR frame + suite line same artifacts + `2 s` census | D §6; 08 §5 | Never passed | All on one artifact set, twice |
| G-15 | Realtime: input → pixel change next frame + hash; `4.4s was poll interval, not latency` | D §5; 01 #8 | Poll ≠ latency | Post-boot command proof IN-02 |
| G-16 | Frame `350,725 B` `1280x800` sha256 `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771`; `HARNESS-WIN-KEPT attempt=3 bytes=350725` serial:24135; `window_state=missing` :24162; `PASS structural_only=yes`, `FAIL frame-dialog frame_exit=2` | D §6; 04 | Capture works, judgement broken | Settings pixels same hash |
| G-17 | Gear PNG `16,641 B` sha256 `727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d` run `50562770380`, NOT About | D §6 Proven | Filename misleading | Pixels decide |
| G-18 | lib.sh defect blob `eea2b9e7bec5` 50,009 B line 819 no `\|\| echo 0`; main fix `73e8649f` 55,760 B `feed_size()` 813-815, echo 915; PR15 `4c3a8cdd` superseded | D §7 Proven | Feed died mid-pass | Step zero STEP-01 |
| G-19 | check.py false-PASS `boot_completed 1→0` old PASS fixed FAIL; blob `1e29023f` 35,445 B; exit=fails+skips, exit 1 normal | D §7 Proven | Grader false milestone | Negative fixtures W-14 |
| G-20 | `settings_resumed()` main 306-309, regex 308 rejects `FallbackHome\|homepage.*`; probe 360-361 log 403; flag main 369-370/probe 439-441 pattern `*com.android.settings/.Settings$*`; `resumed_settings=no`; `DeepLinkHomepageActivity` | D §7 convergent | Acceptance logic rejected frame | Flag fix + pixel verdict |
| G-21 | Probe `dumpsys input \| grep -iE "focused" \| head -6`, `live-cmd-179..183`, raw never archived, unversioned | D §7; 02 M-5 | Truncated evidence | Versioned probe W-06 |
| G-22 | live-cmd-179 275 B sha256 `f5ba15c3fd43349c9a1d485fd642b8ed481d01a091f282f4ae7d216be60d60e8` | D §7 | Superseded probe shape | Do not reuse |
| G-23 | live-cmd-214 397 B sha256 `88883e97e4e9a8d52b88cebf5392efc2576b4f9e7d6732aea58f457a5086f051`; FocusedWindows -A4, topResumed, screencap /data/local/tmp, anr, phone pid, am_anr | D §7 | Basis W-06 | Raw archive |
| G-24 | DISPROVEN `screencap -d 0` invalid Display Id seq203 reverted 204; mCurrentFocus/mFocusedApp/mFocusedWindow absent, topResumed present | D §7 | Default display only | topResumed+FocusedWindows |
| G-25 | Storm load `20-28`, phone ANR ~27 s pids, `waited 22023ms`, `FocusEvent 5001ms`; settled load `0.5-2.3`, ANR flat `36-45m`, frame ~141KB, SF `243-265%`, Settings `2.3s` warm/`15-19s` cold, expiry `55-60m` | D §6 reported | Pool permanently young | Harvest before expiry |
| G-26 | Suite matrix `pass=8 skip=5` vs gemini `9/0/4` | D §7 | Different lanes | Triple rule W-12 |
| G-27 | Ids: `0259ddea`; RACE main `8320747a` 294182 B; boot-test blob `e01c373c`; pinned `71586dc1`; re-read `e5a7104`; bridge comment `7926279442`; PRs #15,#83-#90 | D §8 | Pin reads | Unpinned ≠ evidence |
| G-28 | Root causes: no variable isolated; carried labels; loop at replaced framework; probe/suite summaries; feed defect | D §9; 06/07/02 | Kill mechanically | Ledger+triple W-10/W-12 |


## 1. Host / runner

| ID | Exact verbatim | Source + coverage | Why | Expected / falsifier |
|---|---|---|---|---|
| H-01 | `runs-on: ubuntu-24.04-arm` | A:`plans-moos-retry-copilot-browser.md` partial disclosed; A:`plans-moos-round3-qwen-browser.md` partial disclosed | arm64 hosted runner label; starting label, not a fact — record `nproc`/memory | `uname -m` = `aarch64`; else lane invalid |
| H-02 | `runs-on: ubuntu-latest` (12 occurrences) | B:`plans-ins-plans-groq.md` round1 brief-only + C API files no-read-claim | INVALID for this subject if it resolves x86; x86 forbidden (G-02) | Reject lane unless arch probe proves arm64 |
| H-03 | `runs-on: [self-hosted, Linux, ARM64, X64]` / `runs-on: arm64` / `ubuntu-24.04-arm64` (diagram) | C round2/API named omission + no-read-claim | Label variants; none proven as the actual lane label | Record actual label + `nproc` in `host-env.txt` |
| H-04 | Free public-repo arm runner ceiling `4 vCPU / 16 GB`; long-lived `~6 h` lanes; `timeout-minutes: 360` platform job cap; pass budget `4200 s` (`harness.yml:337`) | A qwen partial; B round2/3; D §3 | Job cap not binding on healthy lane; 55–60 min expiry is the bug | Lane survives to phase cap `2700 s` (Ins edit 1) |
| H-05 | `timeout-minutes: 350` | A:`plans-moos-round3-qwen-browser.md` partial disclosed | Under 360 cap, over 2700 s phase cap + upload | Artifact upload completes after doom kill |
| H-06 | `timeout-minutes: 35` / `timeout-minutes: 20` / `timeout-minutes: 90` | A copilot partial; B groq round1 brief-only; C API | INVALID as lane timeout: boot alone `392–954 s` + settle `1800 s` exceeds 20/35 min | Lane killed before settle gate = no verdict |
| H-07 | `nproc` cap: `-smp 4` capped at `nproc`; values written to `qemu-resources.txt` and `qemu-cmdline.txt` | A/B convergent; RACE.md via extracts | Host truth recorded per lane | Files exist in artifact with exact values |
| H-08 | Memory tiers: `12288` on ≥15 GB host, `6144` on ≥7 GB, `4096` below; `QEMU_MEM` overrides | A/B convergent (Ins fix `9a21f23`) | `12288` config under test (Ins edit 4); `8192` older | `qemu-resources.txt` shows tier + override source |
| H-09 | `12 GiB guest + 1 GiB tb-size + ~0.3 GiB device/QMP = ~13.3 of 15.57 GiB, ~2.2 GiB for flash, python, artifact upload` | A named-omission/partial sources | Host RAM budget arithmetic for 12288+tb-size | OOM/swap on runner falsifies tier |
| H-10 | `free -k \| awk '/Mem:/{print $2}'` → `host-mem-kb.txt`; `nproc` → `host-nproc.txt`; `sha256sum "${GSI_IMG_PATH}"` → `image.sha256`; `IMG_SHA="a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0"` build.prop identity gate | A:`plans-moos-round3-kimi-browser.md` named omission | Identity gate before launch | Hash mismatch = stop, no lane |
| H-11 | `ps -o args= -p "${QEMU_PID}"` → `qemu-cmdline.txt`; `echo "${QEMU_PID}" > "${ROOT}/qemu.pid"`; `{ echo "smp=${SMPARG} mem=${QEMU_MEM:-8192}"; } > "${ROOT}/qemu-resources.txt"` | A kimi named omission | Exact launched argv archived, not intended argv | Diff vs ledger config = drift |
| H-12 | Stream gate: host stream proven before flash; guest stream within `600s` of reboot into image; grace `60s` tick `10s` (`e8c1ebb4`); `stream-gate host=live` milestone | A kimi named omission | Kills silent-dead-stream lanes | No guest stream in 600 s = FAIL with marker |
| H-13 | Stall kill: `<1 byte` growth in `180s` during boot (kimi lane_runner comment; code implements doom check) | A kimi named omission | Dead serial ≠ slow boot | Kill recorded with last serial line |
| H-14 | Phase doom (Ins edit 1): boot `900 s`, settle `+1800 s`, cap `2700 s`; kimi code: `if [ $(( $(date +%s) - T0 )) -gt 900 ]` → `doom uptime>900s no boot_completed`, `kill -9 "${QEMU_PID}"`, `exit 124` | Ins edit; A kimi named omission; A grok named omission (`900 s`; `600 s` killed `717 s` boot) | Flat 1800 contradicted by `689/733 s` boots | Boot marker after 900 s = DOOMED, not PASS |
| H-15 | `phase=image_no_marker_yet` / `last_boot_in_progress` grace rule matching `tests-check.py`; doom `900s` for Moos comparison parity | A partial/named-omission | Grace only while image boot in progress | Grace without marker = doom evasion, reject |
| H-16 | Dispatch-flag assertion: `test "${{ inputs.insecure_adb }}" = "on" \|\| { echo "LANE-FAIL dispatch insecure_adb=off"; exit 1; }`; `test "${{ inputs.selinux }}" = "permissive" \|\| { echo "LANE-FAIL dispatch selinux=enforcing"; exit 1; }` — four lanes died without this | A qwen partial disclosed | Lab flags must be explicit inputs | Lane fails fast before QEMU launch |
| H-17 | Variant input enum: `control\|nodisplay\|cpu76\|gic3\|blkunsafe\|hz30\|skiagl\|nodexopt\|nohostadb\|widedisable\|resAB\|pidrearm\|vndk-noLD\|vndk-nover`, default `control`; `live_minutes` pool A `360`, pool B `60`, default `"60"` | A qwen partial disclosed | One named variable per lane, mechanically | Unknown variant `exit 2` (kimi: `FAIL unknown variant ${VARIANT}`) |
| H-18 | Ins lane inputs: `run_id`, `image_sha`, `config_hash`, `mutable_var` all `required: true`; `bash run_lane.sh "$RUN_ID" "$IMAGE_SHA" "$CONFIG_HASH" "$MUTABLE_VAR"` | B:`plans-ins-plans-groq.md` round1 brief-only | Ins-side dispatch contract | Missing input = workflow refuses |
| H-19 | `permissions: contents: read` | A copilot partial disclosed | Least-privilege evidence job | Write attempt fails visibly |
| H-20 | Artifact always: `if: always()`, `actions/upload-artifact@v4`, `name: gsi-tcg-${{ github.run_id }}-${{ github.run_attempt }}`, `path: evidence/current/`, `if-no-files-found: warn`, `retention-days: 30` | A copilot partial disclosed | Failure evidence preserved | Empty artifact = lane produced nothing, FAIL |
| H-21 | `name: pass-control, path: out-control/, retention-days: 30` | A qwen partial disclosed | Raw artifact per lane | Suite fed from this exact dir |
| H-22 | `actions/checkout@v4` (10 occ.) vs `@v3` (6) vs `@v2` (3, C inventory); `actions/upload-artifact@v4` (6) vs `@v3` (4) vs `@v2`; `actions/download-artifact@v4` (3); `actions/setup-python@v4` (2); `peter-evans/workflow-dispatch@v2` (B groq) | A/B/C convergent counts | Version drift across plans; pin one | Workflow run shows pinned versions only |
| H-23 | Tool verify step: `uname -a`; `command -v qemu-system-aarch64`; `qemu-system-aarch64 --version`; `"$QEMU_BIN" --version > "$RUN_DIR/qemu-version.txt"`; `qemu=%s\n` with `$(qemu-system-aarch64 --version \| head -n 1)` | A copilot partial; A/B/C | QEMU version otherwise unpinned (only claim `7.2.0`, C round2-groq) | `qemu-version.txt` in every artifact |
| H-24 | `qemu-system-aarch64 -accel tcg,help`; `qemu-system-aarch64 --help \| grep -i tcg`; `qemu-system-aarch64 -cpu ?`; `qemu-system-aarch64 -drive help` | C API named omission/no-read-claim | Probe host QEMU capabilities before asserting flags | Flag absent in help = variant invalid on this runner |
| H-25 | Pin both repos to commit SHA, enumerate root files, record `SHA256, path, commit` in `sources/manifest.tsv`; include dotfiles + `.github/workflows/`; stop if either repo cannot be read | A copilot partial disclosed | Reading gate before implementation | Manifest complete or no plan claims |
| H-26 | Baseline discipline: control lane in every wave; exactly one named variable per other lane; config-hash diff enforced by ledger | `08` §4; A kimi named-omission / qwen partial / grok named omission convergent | Kills clone-lane failure (G-28 #1) | Clone config rejected mechanically (W-10) |
| H-27 | Wave order: Wave 1 guest stability, Wave 2 QEMU/host, Wave 3 combine winners + stability proof twice, Wave 4 realtime, drawing last | `08` §4 | Blocker is pid churn/ANR, not host flags | QEMU tuning before guest gate = out of order |
| H-28 | Abandon-TCG: Wave1+2 exhaust with pid churn unmoved across all single variables, or boot p90 `>2×` best observed with no variable improving; also `boot_completed` not reached within `900s` on 3 consecutive baseline lanes; pid churn `>1 per 15min` on 3 consecutive | `08` §7 (DeepSeek named-omission framing); A/B doom criteria | Pre-registered stop, anti-loop | Stop + report with ledger; no third identical run |
| H-29 | Variable failing gate twice discarded with artifact hashes; no third identical run; ledger rejects duplicate `config_sha` | `08` §7; A kimi/qwen/grok convergent | Anti-loop | Duplicate dispatch rejected |
| H-30 | Settled lanes harvested before window expiry; lane lifetime capped; replacement only for confirmed layer-settings problem | `08` §7; D §6 (expiry `55-60m`) | Settled evidence was discarded on schedule | Harvest artifact exists before expiry |
| H-31 | Instant reaction: watchers on serial stream / stream gate / artifact store; poll Loki `tools/loki_live.py --full --limit 2000` + Actions run list every `15 s`; Loki cap `5000 --full` | `08` §8; A gemini named omission / kimi named-omission | Reaction recorded in ledger, not next tick | Output read when it exists |
| H-32 | Heartbeat/state per lane: `STATE.json` + `EVENTS.jsonl` + `verdict.json`, `90 s` heartbeat writer; missing heartbeat = lane presumed dead | `08` §8 (Z.ai partial disclosed) | Silence is not evidence | Stale heartbeat recorded as dead |
| H-33 | Context carry N→N+1: next dispatch quotes ledger rows by hash, never paraphrased state | `08` §8 | Kills carried-label defect | Dispatch without hash = reject |
| H-34 | Dispatch contract: scope + allowed paths, forbidden areas, acceptance test, checkpoint `≤15 min`, result `≤1 h`; Ins reports blockers within `15 min`, never silence; merger ≠ author | `08` §2 | One owner per deliverable, named in ledger before work | Done = tests green + diff matches brief + artifact hash |
| H-35 | B host volume warning: Ins corpus `qemu-system` 7×, `-machine` 8×, `input tap` 3×, `SurfaceFlinger` 4×, `settings put` 0×, `init.rc` 1× across all Ins files | B counts note | Ins plans are host/pipeline-heavy, guest-sparse; absence ≠ unneeded | Guest specifics must come from A/C/D, flagged as such |

## 2. QEMU

### 2.1 Complete command lines (verbatim; pick by role, never merge silently)

Q-01 — **Pinned baseline shape** (`08` §3, assembled from `04` + plans; memory now `12288` under test per Ins edit 4, `8192` older; baseline commit post-rebase per Ins edit 2):

```text
-machine virt -cpu max -smp 4 -m 8192 -accel tcg,thread=multi
ramfb, virtio-blk-pci, virtio-net-pci hostfwd 5555/5554,
qemu-xhci + usb-tablet + usb-kbd, VNC 127.0.0.1:1
capture 1280x800; doom phase-scoped boot 900s / settle +1800s / cap 2700s (Ins edit 1, replaces flat 1800s)
```

Source: `08` §3 + `04-recipe.md`; coverage: evidence record. Why: control lane, change nothing silently. Falsifier: any deviation is one named variable vs this control.

Q-02 — **Kimi lane_runner launch** (A:`plans-moos-round3-kimi-browser.md`, named omission per plans-README@857fdabf):

```bash
qemu-system-aarch64 \
  -machine virt${GIC:+,gic-version=${GIC}} -cpu "${CPU}" -smp "${SMPARG}" -m "${QEMU_MEM:-8192}" \
  -accel tcg,thread=multi \
  -drive file="${GSI_IMG_PATH}",if=none,id=hd0,format=raw${BLK} \
  -device virtio-blk-pci,drive=hd0 \
  ${VGA} ${DISPLAY_VNC} \
  -netdev user,id=net0,hostfwd=tcp:127.0.0.1:5555-:5555,hostfwd=tcp:127.0.0.1:5554-:5554 \
  -device virtio-net-pci,netdev=net0 \
  -device qemu-xhci -device usb-tablet -device usb-kbd \
  -chardev socket,id=hvc1,path="${ROOT}/hvc1.sock",server=on,wait=off \
  -device virtio-serial-pci \
  -device virtserialport,chardev=hvc1,name=hvc1 \
  -serial file:"${ROOT}/serial.log" &
```

Variant switch verbatim: `cpu76) CPU="cortex-a76" ;; smp3) SMPARG=3 ;; nodisplay) DISPLAY_VNC="-display none" ;; noramfb) VGA="" ;; diskunsafe) BLK=",cache=unsafe,aio=io_uring" ;; nohostadb) HOSTADB_DELAY=1 ;; hz30) HZ30=1 ;; skiagl) SKIAGL=1 ;; nodexopt) DEXOPT="verify" ;; control) : ;;` with defaults `CPU="max"; VGA="-device ramfb"; DISPLAY_VNC="-vnc 127.0.0.1:1"; SMPARG="${SMPARG:-4}"`. Why: one named variable switches exactly one hunk. Falsifier: `smp3`/`noramfb` are DISPROVEN lanes (Q-20/Q-21) — keep in enum only as negative controls, never as candidates.

Q-03 — **Z.ai launch** (A:`plans-moos-round3-zai-browser.md`, partial disclosed, verified values):

```bash
qemu-system-aarch64 \
  -machine virt \
  -accel "tcg,thread=multi,tb-size=$TB_SIZE" \
  -cpu max \
  -smp "$SMP" \
  -m "$MEM" \
  -drive "if=pflash,format=raw,file=$PFLASH,readonly=on" \
  -drive "if=pflash,format=raw,file=$VARS_FD" \
  -drive "if=virtio,format=raw,file=$BASE_IMG,cache=$CACHE" \
  -drive "if=virtio,format=raw,file=$SYSTEM_IMG,readonly=on" \
  -device ramfb \
  -device virtio-tablet-pci \
  -device virtio-keyboard-pci \
  -netdev "user,id=net0,hostfwd=tcp:127.0.0.1:5555-:5555" \
  -device virtio-net-pci,netdev=net0 \
  -virtfs "local,path=$WORKSPACE/share,mount_tag=host,security_model=none" \
  -serial "file:$OUT/serial.log" \
  -chardev "socket,id=char_hvc1,path=$OUT/hvc1.sock,server=on,wait=off" \
  -device virtio-serial-pci \
  -device virtconsole,chardev=char_hvc1,name=hvc1 \
  -qmp "unix:$OUT/qmp.sock,server=on,wait=off" \
  $DISPLAY_ARGS
```

Why: pflash UEFI + 9p share + QMP + hvc1 in one argv. Falsifier: `tb-size=$TB_SIZE` units must be checked first (Q-14); `$DISPLAY_ARGS` must not drop ramfb.

Q-04 — **Gemini-3.8 launch** (A:`plans-moos-round3-gemini-3.8-flash.md`, **no read claim** — convergent parts only):

```bash
qemu-system-aarch64 \
  -machine virt,gic-version=3,virtualization=off \
  -cpu max,sve=off,pauth=off \
  -smp 4 \
  -m 12288M \
  -accel tcg,thread=multi,tb-size=1024 \
  -drive file=/usr/share/AAVMF/AAVMF_CODE.fd,if=pflash,format=raw,unit=0,readonly=on \
  -drive file=./out/vars.fd,if=pflash,format=raw,unit=1 \
  -drive file=./base.img,if=virtio,format=raw,cache=unsafe,aio=io_uring,discard=unmap \
  -drive file=./system.img,if=virtio,format=raw,cache=unsafe,aio=io_uring,readonly=on \
  -device ramfb \
  -device virtio-tablet-pci \
  -device virtio-keyboard-pci \
  -netdev user,id=net0,hostfwd=tcp:127.0.0.1:5555-:5555 \
  -device virtio-net-pci,netdev=net0 \
  -chardev stdio,id=char_con,signal=off \
  -serial chardev:char_con \
  -chardev socket,id=char_hvc0,path=./hvc0.sock,server=on,wait=off \
  -device virtio-serial-pci \
  -device virtconsole,chardev=char_hvc0,name=hvc0 \
  -chardev socket,id=char_hvc1,path=./hvc1.sock,server=on,wait=off \
  -device virtconsole,chardev=char_hvc1,name=hvc1 \
  -qmp unix:./qmp.sock,server=on,wait=off \
  -display none \
  -no-user-config \
  -nodefaults
```

Why: bundles five variables at once (`gic-version=3`, `sve=off`, `tb-size=1024`, `cache=unsafe,aio=io_uring`, virtio-tablet) — INVALID as a single lane under one-variable rule; split before use. Falsifier: any bundled run is unattributable.

Q-05 — **OpenRouter Nemotron launch** (A:`plans-moos-round3-openrouter-nemotron-3.5-super-vl-free.md`, **no read claim**):

```bash
qemu-system-aarch64 -machine virt,accel=tcg -cpu cortex-a76 -smp 4 -m 8192 \
  -drive if=none,file=lineage.img,id=disk -device virtio-blk-pci,drive=disk \
  -device ramfb -display none \
  -chardev socket,path=qmp.sock,server,nowait,id=qmp0 -mon chardev=qmp0,mode=control \
  -chardev socket,path=hvc.sock,server,nowait,id=hvc0 -device virtconsole,chardev=hvc0 \
  -netdev user,id=net0,hostfwd=tcp:127.0.0.1:5555-:5555 -device virtio-net-pci,netdev=net0 \
  -append "androidboot.insecure_adb=1 androidboot.selinux=permissive console=hvc0"
```

Why: compact QMP+hvc shape. Falsifier: `-append` without `-kernel` may be ignored under UEFI boot (K-08).

Q-06 — **Round2 Gemini launch, mislabelled** (C:`plans-moos-round2-gemini-3-flash-preview.md`, named omission): comment `# Proven config from run 50829786045` but argv has `-machine virt,gic-version=3 -cpu max -smp 4 -m 12288 -drive file=flash.img,format=raw,if=virtio -device virtio-tablet-pci -serial mon:stdio -display none -append "console=ttyAMA0 insecure_adb=1 androidboot.selinux=permissive"`. INVALID label: `12288`/`gic-version=3`/virtio-tablet were not the `50829786045` recipe (`8192`/ramfb/usb-tablet). Falsifier: argv diff vs `04`.

Q-07 — **Cohere round1 launch** (C:`plans-moos-cohere-command-a-03-2025.md`, no read claim): `qemu-system-aarch64 -nographic -ramfb -device virtio-blk-device,drive=hd0 -device virtio-net-device,netdev=net0 -usb -device usb-tablet -device usb-kbd -netdev user,id=net0,hostfwd=tcp::5555-:5555,hostfwd=tcp::5554-:5554 -vnc 127.0.0.1:1 -append "rootwait ro insecure_adb=1 selinux=0"`. INVALID parts: `-ramfb` is not a QEMU flag (correct `-device ramfb`); `selinux=0` contradicts proven permissive form; `-nographic` + `-vnc` conflict. Keep only as invalid-example.

Q-08 — **Grok round2 launch** (A retry-browser grok, named omission): `qemu-system-aarch64 -machine virt -cpu cortex-a72 -smp 4 -m 8192 -accel tcg,thread=multi -device ramfb -drive file=system.img,format=raw,if=virtio -netdev user,id=net0,hostfwd=tcp::5555-:5555 -device virtio-net-device,netdev=net0 -serial file:serial.log -display none`. Why: minimal shape. Falsifier: `cortex-a72` single-source, unproven; `virtio-net-device` (MMIO) vs proven `virtio-net-pci` is a variable.

### 2.2 QEMU items

| ID | Exact verbatim | Source + coverage | Why | Expected / falsifier |
|---|---|---|---|---|
| Q-09 | `-machine virt` (13 occ.) vs `-machine virt,gic-version=3` (19 occ.) vs `-machine virt,accel=tcg` (6) vs `-machine virt,gic-version=3,mem-merge=on` (6) vs `-M virt` | A/B/C frequency; C inventory | GICv3 is a Wave-2 variable, not baseline | One-key diff vs control; boot p90 + stability not worse |
| Q-10 | `-cpu max` (21 occ.; baseline) vs `-cpu cortex-a76` (36 occ.; C: 22 occ./12 files) vs `-cpu cortex-a57` (16) vs `-cpu cortex-a72` vs `-cpu max,pmu=off` (C: 6/3 files) vs `-cpu cortex-a76,+v8.2,+sve,+crypto,+asimd` (C: 4/1 file) vs `-cpu cortex-a76,+sve,+crypto` vs `-cpu max,sve=off,pauth=off` (no-read-claim) | A/B/C; `08` Wave 2 | CPU model never isolated; SVE on/off both proposed | A/B vs `-cpu max` control, same checks |
| Q-11 | `-smp 4` (63 occ.), capped at `nproc`; `-smp 4,sockets=1,cores=4,threads=1` (5 occ.); `-smp 2` (6 occ.) | A/B/C convergent | 4 host cores; SMP is cap | `-smp` > nproc = oversubscription, reject |
| Q-12 | `-m 8192` (42 occ., older proven) vs `-m 12288` (9 occ., config under test) vs `-m 4096` (17) vs `-m 8G`/`-m 4G` vs `-m "$MEM"`/`-m "${QEMU_MEM:-8192}"` | A/B/C; Ins edit 4; D §3 | Memory pair confounded until A/B on post-rebase baseline | Median boot + pid-churn vs control |
| Q-13 | `-accel tcg,thread=multi` (16 occ.; C: 8/5 files) | A/B/C convergent; `08` §3 | MTTCG baseline | Single-thread TCG lane would be a variable, expect slower |
| Q-14 | `tb-size` variants: `-accel tcg,thread=multi,tb-size=1024` (8 occ.; C 8/5 files) vs `tb-size=4096` (6; C 6/3) vs `tb-size=512` vs `tb-size 1M` vs `tb-size=256k`/`256` vs `1GiB` justification `12 GiB guest + 1 GiB tb-size` | A/B/C; D §11.12 | Units disagree (MB in modern QEMU per synthesis); syntax unverified | Check units first (`-accel tcg,help`), then isolate 512 vs 1024 vs default |
| Q-15 | `-device ramfb` (23 occ.; `ramfb` C: 70 occ./20 files) | A/B/C convergent; D §3 | Required; removal broke UEFI boot | No ramfb = DISPROVEN lane (Q-21) |
| Q-16 | Display: `-vnc 127.0.0.1:1` / `-vnc :1` (14 occ.) vs `-display none` (46 occ.) vs `-display none,fbdev=ramfb,width=1280,height=800` (4 occ.) vs `-nographic` (7) | A/B/C; D §3 (VNC always; websockify/noVNC `6080->5901`) | `-display none` keep ramfb is a variable; VNC for human only | Capture/pixel gate must not depend on VNC |
| Q-17 | GPU: `-device virtio-gpu-pci` (20 occ.; C 25/11 files) vs `virtio-gpu` (C 25/12) vs `virtio-gpu-gl` virgl vs `virtio-vga` (1) vs current `virtio-gpu-pci + ramfb`, ANGLE→Vulkan→SwiftShader, SF `243-265%` CPU | A/B/C; D §3 matrix header | ramfb vs virtio-gpu A/B unproven | Frame hash/content + SF restarts vs ramfb control |
| Q-18 | Block: `-device virtio-blk-pci,drive=hd0` (7) vs `-device virtio-blk-device,drive=hd0` (6; C 6/6 files) vs `-device virtio-blk,drive=hd` (3); drive `format=raw` (C 27/17 files) vs `format=qcow2` (C 2/1); qcow2 overlay only, image bytes never modified (`08` §3) | A/B/C; `08` | PCI vs MMIO device is a variable; overlay protects SHA gate | Guest enumerates disk; image hash unchanged after lane |
| Q-19 | Disk cache/aio: `cache=unsafe` (C 25/14 files) vs `cache=writeback` (C 5/1; proven default writeback, D §3) vs `cache=none` (C 3/2); `aio=native` (C 11/5) vs `aio=io_uring` (C 8/4) vs `aio=io-uring` (INVALID spelling, C 4/1) vs `aio=threads` (C 3/2); `cache=unsafe,aio=io_uring,num-queues=4`; `discard=unmap` | A/B/C; `08` Wave 2 | Wave-2 variable `blkunsafe` | Boot p90/stability vs control; data-loss risk accepted only on overlay |
| Q-20 | DISPROVEN: SMP3 never completed (`-smp 3`, kimi `smp3` variant) | D §3; `08` §3 `never SMP3` | Negative control only | Any SMP3 lane = wasted lane |
| Q-21 | DISPROVEN: removing ramfb broke UEFI boot (Moos-side; Ins-unverified) | D §3; `08` §3 `never remove ramfb` | Negative control only | `noramfb` lane fails UEFI, proves nothing new |
| Q-22 | INVALID: `-enable-kvm` (3 occ.; C round1/round2 blocks, e.g. `-m 8192 -smp 4 -enable-kvm -vnc :0 … -drive file=lineage-23.2-20260524-gsi-arm64.img,format=raw`) | C §0 warning; D §1 no KVM | No `/dev/kvm` on runner; flag fails or silently TCG | QEMU stderr/exit before kernel banner |
| Q-23 | Net: `-netdev user,id=net0,hostfwd=tcp::5555-:5555` (12 occ.; C 11/8 files) + `,hostfwd=tcp::5554-:5554` (10; C 10/7) vs bound form `hostfwd=tcp:127.0.0.1:5555-:5555` (+`127.0.0.1:5554` kimi) | A/B/C convergent; D §3 | 5555 adb, 5554 console/emulator port; bind localhost | `adb connect 127.0.0.1:5555` reaches guest adbd only when adbd up |
| Q-24 | Net device: `-device virtio-net-pci,netdev=net0` (17 occ.; C 13/9) vs `-device virtio-net-device,netdev=net0` (8; C 8/7) vs `-device virtio-net,netdev=net0` | A/B/C | PCI form in pinned baseline | Guest `ip link` shows virtio net |
| Q-25 | Input devices: `-device qemu-xhci` + `-device usb-tablet` (17 occ.) + `-device usb-kbd` (14) [baseline] vs `-device virtio-tablet-pci` (9; C 3/3) vs `-device virtio-keyboard-pci` (6; C 3/3) vs `virtio-tablet`/`virtio-keyboard`/`virtio-mouse-pci` | A/B/C; D §3 | virtio-tablet enables QMP absolute touch (IN-06), unproven | `getevent` shows device; QMP touch moves focus |
| Q-26 | Serial/console: `-serial file:serial.log` / `-serial file:"${ROOT}/serial.log"` vs `-serial mon:stdio` (19 occ.) vs `-serial stdio` (9) vs `-monitor stdio` (8) vs `-monitor none` (4) | A/B/C | Serial log is primary evidence; stdio mixes monitor | `serial.log` archived untruncated |
| Q-27 | hvc1: `-chardev socket,id=char_hvc1,path=$OUT/hvc1.sock,server=on,wait=off` + `-device virtio-serial-pci` (8 occ.) + `-device virtconsole,chardev=char_hvc1,name=hvc1` (kimi: `-device virtserialport,chardev=hvc1,name=hvc1`) | A zai partial / kimi named-omission convergent | Guest root shell transport (T-01) | Command echo + result over socket |
| Q-28 | QMP: `-qmp unix:$OUT/qmp.sock,server=on,wait=off` / `-qmp "unix:$OUT/qmp.sock,server=on,wait=off"` / `-chardev socket,path=qmp.sock,server,nowait,id=qmp0 -mon chardev=qmp0,mode=control` | A zai partial + no-read-claim convergent | Screendump proven; input-send-event unproven | QMP greeting + `qmp_capabilities` return |
| Q-29 | 9p share: `-virtfs "local,path=$WORKSPACE/share,mount_tag=host,security_model=none"`; guest `mount -t 9p -o trans=virtio,version=9p2000.L hostshare /mnt/host`; share `/mnt/host` | A zai partial / qwen partial; D §3 | Frame/dump export without adb | Write-probe `echo ok > /mnt/host/.wprobe` verified on share |
| Q-30 | INVALID binder-9p: `-fsdev local,security_model=none,id=binder -device virtio-9p-pci,fsdev=binder,mount_tag=binder` + guest `mount -t binder binder /dev/binder` | A single-source | 9p cannot provide binderfs semantics | Mount fails or binder ioctls fail; do not lane |
| Q-31 | Audio: `intel-hda` current; variants drop intel-hda / `-audio none` | D §3 variables | Load reduction candidate, unproven | Boot/ANR metrics vs control |
| Q-32 | Other variables, each alone: `gic-version=3`, `sve=off`, RAM `12288/6144`, `virtio-gpu-pci` A/B, `-display none` (keep ramfb), balloon/rng (gemini Q-A only), `icount` (`-icount 1` with `tb-size 1024 -thread multi`) | D §3; `08` Wave 2 | None proven; gate: boot p90 not worse, stability not worse, adopt only on measured improvement | Per-variable gate line in ledger |
| Q-33 | UEFI pflash: `-drive if=pflash,format=raw,file=$PFLASH,readonly=on` + `-drive if=pflash,format=raw,file=$VARS_FD`; AAVMF form `/usr/share/AAVMF/AAVMF_CODE.fd,unit=0,readonly=on` + `./out/vars.fd,unit=1` (no-read-claim) | A zai partial; A gemini no-read-claim | UEFI boot path; ramfb removal broke it | Firmware banner in serial log |
| Q-34 | `-no-user-config -nodefaults` (no-read-claim bundle) | A gemini-3.8 no read claim | Removes default devices — confound with ramfb/input | Device census diff vs control required |
| Q-35 | B QEMU sparsity: Ins QEMU items 87 (8 code blocks, 79 lines); Ins workflow example `ubuntu-latest` + `timeout-minutes: 20` INVALID for lane (H-06) | B counts | Ins contribution is pipeline, not QEMU tuning | Do not cite Ins plans for QEMU flags |


## 3. Kernel / cmdline

| ID | Exact verbatim | Source + coverage | Why | Expected / falsifier |
|---|---|---|---|---|
| K-01 | Best cmdline (convergent): `androidboot.insecure_adb=1 androidboot.selinux=permissive` | D §1 (55/38 occ. across extracts); A/B/C convergent | Required lab pair; every success lane carried it | `getprop ro.boot.selinux` / adbd starts; enforcing lane never shown |
| K-02 | Variant form: `insecure_adb=1 selinux=permissive` (29 occ. `selinux=permissive`) | D §1 gemini prompt; C API | Short form asserted equivalent, not separately proven | Compare `/proc/cmdline` + adbd state vs K-01 |
| K-03 | INVALID/contradictory: `selinux=0`, `selinux=enforcing`, `androidboot.selinux=p` (truncated) | C cohere no-read-claim; A/C scattered | Contradicts proven permissive | adbd never starts / boot stalls |
| K-04 | Console variants: `console=ttyAMA0` (6 occ.) / `console=ttyAMA0,115200` / `console=ttyS0` (3) / `androidboot.console=ttyS0` (2) / `console=hvc0` (2) | A/C; Q-05/Q-06 | virt machine UART is ttyAMA0; ttyS0 is x86-ism suspect | Kernel banner on serial.log; wrong console = silent log |
| K-05 | Root variants: `root=/dev/vda` (C 3/3 files) / `root=/dev/vda2` (C 3/2) / `root=/dev/vda1` (C 1/1) / `root=/dev/mmcblk0p2` (3 occ.) / `rootwait ro` | C inventory; A | GSI/UEFI boot may ignore root=; mmcblk is phone-ism | `/proc/cmdline` + mounted root device match |
| K-06 | `init=/init` (2 occ.) | A/C | Explicit init path | Init banner / `init.svc.*` props appear |
| K-07 | `androidboot.hardware=virtio` / `=qemu` / `=qcom` / `=virtio_arm64` / `=goldfish` (each 1 occ.) | C inventory; D §10 (goldfish HAL risk) | HAL selection risk; invented until verified | HAL services start; goldfish barred until existence verified |
| K-08 | `-append "…"` without `-kernel` under UEFI/pflash boot (Q-05, Q-06, Q-07) | A/C launches | UEFI firmware may ignore QEMU `-append`; cmdline must be proven in guest | Guest `/proc/cmdline` contains exact tokens, else cmdline claim false |
| K-09 | `-kernel boot-test/kernel/Image` (3 occ.); `-no-reboot -kernel …` (4 occ.) | A/C | Direct-kernel boot is a different boot path than UEFI GSI | Kernel banner + cmdline; not comparable to control |
| K-10 | Binder census (cheapest check #1): `mount \| grep -E 'binder\|ashmem'` + `zcat /proc/config.gz \| grep CONFIG_ANDROID_BINDERFS` (variant `grep BINDERFS`, `grep ANDROID_BINDERFS`) | `08` §4/§9; D §10; A qwen partial / grok named omission | Binderfs thesis falsified as frame-rejection cause, alive only for system_server restarts | Census output archived raw; settles thesis for restarts |
| K-11 | INVALID target: kernel `4.9`/Nokia binderfs+ashmem missing as root cause; Nokia 3.2 `<2GB RAM, 4.9 kernel` OOM/FallbackHome framing | D §11.14 (Groq/Cohere/Mistral model files) | Guest is 8–12 GB QEMU, not the phone | Any Nokia-kernel claim rejected for this subject |
| K-12 | `androidboot.binder_thread_pool=16` (2 occ.) | A/C | Binder thread pool sizing proposal, unverified prop | `getprop` readback + restart metrics |
| K-13 | `printk.devkmsg=on`; `oops=1`; `androidboot.panic=1` (2 occ.) | A/C single-source | Kernel log/panic visibility proposals | dmesg contains init/odsign lines |
| K-14 | Probe files: `/proc/cmdline`, `/proc/loadavg`, `/proc/uptime` (`cut -d' ' -f1 /proc/uptime`), `/proc/config.gz` | A kimi named-omission / qwen partial | Guest truth without framework | Values archived with uptime stamps |
| K-15 | Settle metric: `load1 < 2.0` sustained 3 probes (`cat /proc/loadavg`, 20 s apart in kimi code); matrix `t_settle (load1<2.0 sustained 3 probes)`; settled load `~1.3`, storm `20-28` | A kimi named-omission; D §6/§10 | Settle definition for phase doom settle budget | `metric t_settle=<s> settled=True/False` |
| K-16 | dmesg/init dumps on pid transition: `dmesg > ss-dump-$up-dmesg.txt`; `logcat -d -b kernel > ss-dump-$up-init.txt`; verified non-empty on share else `HARNESS-SS-DUMP-FAILED` | A qwen partial disclosed | Restart cause evidence, real dumps not placeholders | Files non-empty on 9p share |
| K-17 | B kernel items 67 (12 code blocks, 55 lines) — mostly census/cmdline restatements; no Ins kernel version pinned | B counts | Absence recorded | Kernel version must be read from guest `uname -a` per lane |

## 4. Init / props / vendor rc

### 4.1 Init rc snippet (best convergent; invalid lines flagged)

I-01 — Proven core (D §2, `04`, `08` §3), vendor rc:

```rc
export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64
# ro.vndk.version=34  (property, set where vendor props are set; NOT a shell export)
```

I-02 — Proposed rc form (A:`plans-moos-round3-gemini-3.8-flash.md`, **no read claim**; `setprop ro.*` in rc only works if init sets it before ro.* lock — verify):

```rc
on early-init
    export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64
    setprop ro.vndk.version 34
    setprop ro.product.first_api_level 34

on post-fs-data
    setprop pm.dexopt.downgrade_after_inactive true
    setprop dalvik.vm.dex2oat-threads 4
    setprop dalvik.vm.image-dex2oat-threads 4
```

I-03 — INVALID forms (C §0, recurrent): `export ro.vndk.version=34` (shell export of dotted name), bare `ro.vndk.version=34` as shell line, `export LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64` in rc (rc `export` takes space-separated value, proven form has no `=`), `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64:/system/lib64:/vendor/lib64` (broader LD, G-07 reported poisoning), `ro.vndk.version=35 # Match Android 15/16 transition` (C gemini no-read-claim; contradicts proven 34), `ro.vndk.version=36` (C round2 gemini named omission).

| ID | Exact verbatim | Source + coverage | Why | Expected / falsifier |
|---|---|---|---|---|
| I-04 | `ro.vndk.version=34` (146 occ.; C 51 occ./21 files) | D Proven; A/B/C convergent | VNDK version pin in booting config | `getprop ro.vndk.version` = `34`; ablation pair settles necessity |
| I-05 | INVALID post-boot: `setprop ro.vndk.version 34` (7 occ.; C 4/3 files), `setprop ro.config.low_ram true` (9; C 8/5), `setprop ro.hw_timeout_multiplier 10/20`, `setprop ro.radio.noril yes`, `setprop ro.surface_flinger.max_frame_buffer_acquired_buffers 2`, `setprop ro.config.max_starting_bg 0`, `setprop ro.adb.secure 0`, `setprop ro.debuggable 1`, `setprop ro.product.first_api_level 34` — all `setprop ro.*` after boot cannot change read-only props | C §0 warning; A/B/C frequency | ro.* locked at init; post-boot setprop is no-op/fails | `getprop` unchanged after setprop = falsified as runtime lever; must be baked pre-lock or dropped |
| I-06 | `sys.boot_completed=1` (171 occ.; C 20/6 files); gate read `getprop sys.boot_completed`; kimi serial grep `boot_completed=1` | D; A/B/C convergent | Boot phase end marker for 900 s doom | Value `1` with uptime; flip `1→0` = check.py false-PASS case (G-19) |
| I-07 | Bootanim: `init.svc.bootanim=stopped` gate; qwen loop `while [ "$(getprop init.svc.bootanim)" != "stopped" ] && [ $i -lt 84 ]; do sleep 5; i=$((i+1)); done` (420 s cap) → `HARNESS-WIN-BOOTANIM-SVC state=… waited=…s`; `service.bootanim.exit=1` (9 occ.) is exit flag, NOT service state; `debug.sf.nobootanimation=1` (2) | A qwen partial; D §4 (uptime 882); A/C | Gate on SERVICE property, not exit flag (RACE.md L46) | `state=stopped` before capture loop |
| I-08 | Wizard: `wizard_in_disabled_list=1` (uptime 890 proven); `pm disable-user org.lineageos.setupwizard`; `pm disable-user --user 0 org.lineageos.setupwizard \|\| true`; `pm disable-user --user 0 com.android.setupwizard \|\| true`; `ro.setupwizard.mode=DISABLED` (C 3/3 files); `persist.sys.setupwizard=COMPLETED` | D §4; A qwen partial; C inventory | Wizard suppression proven step | `wizard_in_disabled_list=1` + provisioned readbacks |
| I-09 | Provisioning props (invented-risk): `ro.device.provisioned=1`, `ro.user.setup.complete=1` (C 2/2 files each) vs settings form F-14 | C inventory (appendix extraction) | ro.* forms unverified; settings form is the readback path | `getprop` existence check before lane use |
| I-10 | adbd TCP: `setprop service.adb.tcp.port 5555; setprop ctl.start adbd` (7 occ.; C 5/4 files each part); host key into `/data/misc/adb/adb_keys` (`system:system 0640`; key `721 bytes` owner `1000:1000`); `service.adb.tcp.port=5555` (3 occ.) | A/B/C convergent; D §5 | Host adb route; live-lanes only, never written into image | `adb connect 127.0.0.1:5555` + `adb devices -l` = `device` |
| I-11 | USB config conflict: `persist.sys.usb.config=none` (11 occ.; C 3/2) / `sys.usb.config=none` (C 3/3) vs `persist.sys.usb.config=adb` (5; C 2/1); `persistent_usb=adb`/`=none` | A/C inventory | none = delayed/no host-adb variant; adb = host-adb variant; pick per lane variable | `getprop sys.usb.config` matches lane variable |
| I-12 | `ro.debuggable=1` (16 occ.; C 7/5) vs `ro.debuggable=0` (C 2/2); `ro.secure=0` (C 4/3) vs `ro.secure=1` (C 2/2); `ro.adb.secure=0` (6) vs `ro.adb.secure=1` (7); `ro.build.type=userdebug`; `ro.build.tags=test-keys` | A/C inventory | Lab identity props; ro.* pre-lock only (I-05) | `getprop` readback; post-boot setprop invalid |
| I-13 | Invented identity block (single file, C qwen round1 no-read-claim, 3-4 occ. each): `ro.product.name=sdk_gphone_arm64`, `ro.product.device=sdk_gphone_arm64`, `ro.product.board=goldfish`, `ro.build.hardware=ranchu`, `ro.build.fingerprint=google/sdk_gphone_arm64/sdk_gphone_arm64:16/TP1A.220623.011/10123456:userdebug/test-keys`, `ro.build.version.sdk=33` (contradicts Android 16), `ro.build.id=TP1A.220623.011` | C inventory | Emulator identity fabrication; barred (SHA gate G-01) | Any lane carrying these = modified image, reject |
| I-14 | `persist.sys.timezone UTC`; animation props `persist.sys.ui_animation_fade_scale 0`, `persist.sys.ui_animation_fade_duration_scale 0` (C 5/1 file), `persist.sys.ui_animator_scale 0`, `persist.sys.ui_animation_scale 0` etc. | C inventory (groq round1 no-read-claim) | Invented-risk animation props; settings form F-13 preferred | Existence + effect readback before use |
| I-15 | odsign/keystore loop: boot stall class; doom criteria `odsign/keystore LOCKED never boot`; `odsign libstatspull` mechanism claim UNPROVEN | D §2/§10; A/B | Named stall, cause unproven | Serial/logcat odsign lines archived on stall lane |
| I-16 | `persist.sys.dump.zygote=1` (C 2/2 files) | C inventory | Zygote dump on restart proposal | Dump file exists after pid transition |
| I-17 | B init items 106 (3 code blocks, 103 lines); Ins brief anchors: vendor rc statsd LD + `ro.vndk.version=34`, boot `~650-765s`, pid `5874->none->8857->none->11929` | B coverage head | Ins plans told not to re-derive anchors | Restatement ≠ new evidence |

## 5. Framework / ANR / watchdog / dexopt / packages

| ID | Exact verbatim | Source + coverage | Why | Expected / falsifier |
|---|---|---|---|---|
| F-01 | Pid census: `pidof system_server` every `2 s`, real dumps archived; qwen sampler writes `"$up $pids" >> ss-samples.txt`, transition → `HARNESS-SS-TRANSITION uptime=$up before=$last after=$pids` + logcat/dmesg/init dumps verified on share | A qwen partial; `08` §5/§9 | 15-min no-pid-change gate evidence | One pid 900 s; any transition FAILs stability |
| F-02 | Pid-keyed re-arm (first guest change): on pid change drop in-flight attempt, `am start -a android.settings.DEVICE_INFO_SETTINGS` into new framework (activity the only proven frame shows, `RACE.md:67` `com.android.settings/.Settings$MyDeviceInfoActivity`; plain `SETTINGS` variant rejected — different window), log old→new pid with uptime; `HARNESS-WIN-REARM reason=pid-change new=$pids` | `08` §4/§9 (DeepSeek named-omission + Grok named-omission converge); A qwen partial/kimi named-omission | Window loop aimed at replaced framework (G-13) | Intent re-fires into new pid; churn/ANR improve vs control, else discard after 2 gate failures |
| F-03 | Settings launch+timing: `am start -W -a android.settings.SETTINGS` grep `TotalTime`; cold `15-19s`, warm `2.3s`; R8 gate `TotalTime <20000ms` | D §6/§10; A kimi named-omission | Settings drawn metric | `settings_ms` recorded per lane |
| F-04 | Focus evidence raw: `dumpsys input; echo ----; dumpsys activity activities` archived full; focus lines untruncated: `dumpsys input \| grep -A4 FocusedWindows:` + `dumpsys activity activities \| grep topResumedActivity` (no `head` anywhere on focus path); bad focus set `Application Not Responding`, `NotificationShade`, `FallbackHome`, `UsbDebuggingActivity` | A qwen partial/kimi named-omission; D §6 | Settings focused 60 continuous s; no head-6 truncation | Raw files archived; streak ≥60 s |
| F-05 | ANR count: `logcat -d -b events \| grep -c am_anr`; delta over window must be `0`; matrix metrics `anr_0_10`, `anr_10_30`; pass `ANR 0-10 reduced ≥50% OR t_settle reduced ≥30%, t_boot not worse >10%` | A kimi/qwen; D §10 | ANR storm quantification | `anr_delta_15min=0` for stability PASS |
| F-06 | DISPROVEN alone: `pm disable com.android.phone` (22 occ.; C 17/9 files); baked `boot-test.yml:900-911` yet storm persisted; load collapse `26.37/21.70/14.98 → 0.50–0.89` (seq108) was config change, not proof, ANR counts unchanged | D §10/§11.20; A/B/C frequency | Phone-only disable insufficient | Never lane as sole fix; wider+earlier disabling is the variable |
| F-07 | Wider disabling set: `pm disable com.android.server.telecom` (C 3/2), `pm disable-user com.android.phone`, `pm disable-user --user 0 com.android.phone \|\| pm disable com.android.phone`, `pm disable-user com.android.bluetooth`, `pm disable-user com.android.nfc`, `pm disable-user com.android.printspooler`, `pm disable-user com.android.telephony`, `pm disable com.android.bluetooth`; INVALID `pm disable-user --user 0 com.android.systemui` (kills UI), `pm disable phone` (not a package) | A/C inventory; `08` Wave 1 `widedisable` | First-boot load reduction, one set vs control | Pid-churn/15 min, ANR-focus minutes, time to Settings-60 s vs control |
| F-08 | Telephony props (verify existence): `ro.radio.noril=yes` (C 1/1 + setprop form invalid post-boot I-05), `persist.dbg.volte_avail_ovr=0`, `persist.dbg.wfc_avail_ovr=0` (C 2/2 each), `persist.radio.disabled=true`, `persist.sys.disable_telephony 1`, `persist.sys.disable_bt 1`, `persist.sys.disable_nfc 1`, `config.disable_bluetooth true` | C inventory; D §10 invented list | Several barred until existence verified | `getprop` + service state readback; no readback = no lane |
| F-09 | Dexopt off variants: `settings put global disable_bg_dexopt 1`; matrix `nodexopt (disable_bg_dexopt 1)`; `setprop pm.dexopt.first-boot verify` (C 4/2), `pm.dexopt.boot verify`, `pm.dexopt.install verify`, `pm.dexopt.bg-dexopt speed-profile`, `pm.dexopt.bg-dexopt-limit 0`, `pm.dexopt.downgrade_after_inactive true` (13 occ.); INVALID `pm.dexopt.first-boot=0` (values are compiler filters, D §10) | A/C; D §10; `08` Wave 1 | First-boot load; apexd oneshot `630s` background noted | Boot/settle/ANR vs control; prop names verified on lane first |
| F-10 | Dex2oat tuning: `dalvik.vm.dex2oat-filter=verify` (C 3/3), `dalvik.vm.image-dex2oat-filter=verify`, `setprop dalvik.vm.dex2oat-threads 2` (C 6/3) vs `4`, `dalvik.vm.image-dex2oat-Xms 64m`, `dalvik.vm.image-dex2oat-Xmx 512m`, `dalvik.vm.gcmode concurrent`, `ro.art.dalvik.vm.dexopt-flags=m=y`, `ro.art.dalvik.vm.dexopt-first-boot-flags=m=y` | C inventory | Compile load vs runtime speed trade | Threads/filter readback + boot median |
| F-11 | Low-RAM conflict: `ro.config.low_ram=true` (14 occ.; C 9/8 files) vs `ro.config.low_ram=false` (C 2/2; 8 GB guest LMK unlikely); `ro.lmk.kill_heaviest_task=true` | A/C; D §11.10 | Untested either way; ro.* pre-lock only | A/B vs control on churn/ANR; post-boot setprop invalid |
| F-12 | Watchdog/hw_timeout conflict: `ro.hw_timeout_multiplier=10` (7 occ.) vs `=2` (C 2/2) vs `=20` vs `0` (suppression-shaped, rejected D §10); `persist.sys.hw_timeout_multiplier=2`; `hw_timeout=10`; `ro.sys.watchdog_thresh=30`; `setprop watchdog.timeout_ms 60000`; `settings put global watchdog_timeout_ms 60000` (C 3/1); `debug.sys.long_anr_timeout=30000` | A/C; D §11.11 | Prop name unverified (`persist.sys.` vs `ro.`); masking rejected for stability proof | Existence readback; ANR delta, not dialog absence |
| F-13 | Animation settings: `settings put global window_animation_scale 0` (C 5/5 files), `transition_animation_scale 0` (C 4/4), `animator_duration_scale 0` (C 4/4); `0.0` forms | C inventory; G-09 animations 0 | Proven-config component | `settings get` readback = 0 |
| F-14 | Provisioning settings: `settings put global device_provisioned 1; settings put secure user_setup_complete 1` + readbacks `settings get secure user_setup_complete`, `settings get global device_provisioned`; variants `settings put secure device_provisioned 1` (C 3/2), `settings put global user_setup_complete 1`, `settings put secure setup_wizard_has_run 1`, `settings put secure skip_first_usehints 1`, `settings put global development_settings_enabled 1` (C 4/4) | A qwen partial; C inventory; G-09 | Wizard/provisioning truth is settings namespace | Readback line `HARNESS-WIN-WIZARD setup_complete=1 provisioned=1` |
| F-15 | Invented/barred settings: `settings put global input_dispatch_timeout_millis 20000` (9 occ.; C 8/4 files), `settings put global hide_error_dialogs 1` (masking, rejected), `settings put global adb_prompt 0`, `settings put global adb_enabled 1` / `secure adb_enabled 1` (triggers UsbDebuggingActivity consent, D §5), `settings put secure always_finish_activities 1` | C inventory; D §5/§10 | Existence/effect unverified; hide_error_dialogs masks ANR | Barred from stability proof; existence check first |
| F-16 | Delayed host-adb: matrix `nohostadb (delay until WIN min>=10)`; kimi `HOSTADB_DELAY=1`; UsbDebuggingActivity modal on host adb connect to fresh userdata | D §5/§10; A kimi named-omission | Host adb connect itself perturbs first boot | ANR/focus metrics vs immediate-adb control |
| F-17 | `show_ime_with_hard_keyboard`: `settings put secure … 1` (C 3/1) vs `global … 0` vs `secure … 0` | C inventory | Keyboard focus confound | One value per lane, recorded |
| F-18 | B framework items 180 (8 code blocks, 172 lines); Ins stability definition restated: no pid change 15 min + Settings 60 s + pixels | B counts/coverage | Ins convergence on gate, guest specifics sparse | Gate identical to G-14 |
| F-19 | `dumpsys gfxinfo` (30 occ.), `dumpsys activity processes \| grep "ANR" \| wc -l`, `dumpsys meminfo \| grep -iE "framework"`, `dumpsys activity services \| grep -iE "system_server"` | A/B/C frequency | Framework health probes | Raw archived, counts in metrics |
| F-20 | Metrics set (matrix): `t_boot, anr_0_10, anr_10_30, t_settle, frame_ok, focus, settings_ms, pid_stable, suite line`; kimi emits `metric t_boot_done=1 framework_pid_start=… anr_start=…`, `metric t_settle=…s settled=…`, `metric anr_delta_15min=… pid_changes=… focus_good_s=…` | D §10; A kimi named-omission | Pre-registered pass numbers | Every lane emits full set or FAILs incomplete |


## 6. SurfaceFlinger / HWUI / display

| ID | Exact verbatim | Source + coverage | Why | Expected / falsifier |
|---|---|---|---|---|
| S-01 | Capture size pinned `1280x800` (pixel checker calibrated here); Moos lanes `800x500 density120` vs Ins frame `1280x800`, divergence never isolated; `800x500/density120` later separate variable needing own fixtures | `08` §3; `04`; D §11.3 | Fixtures calibrated at one size only | IHDR `w=1280 h=800` on gate frame |
| S-02 | `wm size 800x500; wm density 120`; `settings put system display_density 120` (C 2/1) | C retry-groq named omission; A | resAB variable | Frame IHDR matches declared size; checker fixtures for that size exist |
| S-03 | Renderer: `setprop debug.hwui.renderer skiagl` (9 occ.; C 7/4 files) / `debug.hwui.renderer=skiagl` (C 4/3) vs `skiavk` (C round2 gemini); matrix `skiagl (debug.hwui.renderer skiagl)` | A/C; D §10 | Wave-1/2 variable; readback `getprop debug.hwui.renderer` | SF CPU / frame metrics vs control |
| S-04 | `setprop debug.sf.latch_unsignaled 1` (C 4/3 files) / `debug.sf.latch_unsignaled=1` (C 3/3) | C inventory | SF latch proposal | Frame tearing/latency metric; existence readback |
| S-05 | `debug.sf.hw=0` (C 3/1) vs `setprop debug.sf.hw 1`; `setprop debug.composition.type gpu` | C inventory | Opposite values, single-source each | A/B only; bundled = unattributable |
| S-06 | Refresh cap: `settings put system peak_refresh_rate 30.0` (C 3/2) + `settings put system min_refresh_rate 30.0` (C 2/1); `30` forms; matrix `hz30 (peak_refresh_rate 30 + min 30)`; invented `debug.sf.refresh_rate_cap=30`, `setprop qemu.sf.refresh_rate 30`, `persist.sys.sf.native_mode=3` | C inventory; D §10 | 30 Hz load reduction variable | `settings get system peak_refresh_rate` readback; SF CPU vs control |
| S-07 | `ro.surface_flinger.max_frame_buffer_acquired_buffers=2` (C 2/2) — ro.* pre-lock only (I-05) | C inventory | Buffer count proposal | getprop readback pre-boot baked only |
| S-08 | `ro.hardware.egl=swiftshader` (C 1/1); graphics ANGLE→Vulkan→SwiftShader current; SF `243-265%` CPU | C inventory; D §3/§6 | Software GL is the SF load | SF CPU sampled per lane (`top`/dumpsys gfxinfo) |
| S-09 | Invented/barred: `debug.sf.hwui_renderer`, SF `service call 1008`, `debug.sf.refresh_rate_cap`, `persist.sys.sf.native_mode` | D §10 | Existence unverified | Barred until verified on lane |
| S-10 | Surface-binding before screencap (Cohere via `05`): bind capture to surface, not activity string | D §10; `08` Wave 1.3 | Independent of `settings_resumed` string bug (G-20) | Bound capture still rejected/wrong surface = falsified |
| S-11 | B SF items 19 (0 code blocks); `SurfaceFlinger` 4× in Ins corpus | B counts | Ins plans barely specify SF | SF specifics sourced A/C/D only |

## 7. Input

| ID | Exact verbatim | Source + coverage | Why | Expected / falsifier |
|---|---|---|---|---|
| IN-01 | Guest input: `input tap 640 400` (1280x800 centre), `input tap 400 250`, `input tap 100 100` (9 occ.), `input tap 400 300`, `input tap 500 500`; `input swipe x1 y1 x2 y2 duration`; `input keyevent 4` (BACK), `3` (HOME), `66` (ENTER), `61` (TAB), `KEYCODE_DPAD_DOWN`, `KEYCODE_BACK`, `KEYCODE_MOVE_HOME` | A/B/C frequency; D §5 | Needs live system_server + root shell/adb | Next-frame pixel change + hash (G-15) |
| IN-02 | Input→pixel proof (verbatim shapes): `date +%s.%N; screencap -p /data/local/tmp/b.png; sha256sum /data/local/tmp/b.png` then `input tap 400 250; sleep 2; screencap -p /data/local/tmp/a.png; sha256sum /data/local/tmp/a.png`; hash-compare form exits 1 `Realtime control failed: no pixel change` | A/C retry cohere named omission; D §5 (matrix: repeated 3x) | Only proof of realtime; command chosen after boot | `before_hash != after_hash` 3/3, timestamps recorded |
| IN-03 | `HARNESS-REALTIME before=<h> after=<h> changed=yes/no delta_t=…` emission; capture baseline, inject, spin-wait `25 × 100ms` (2.5 s) for hash change (no-read-claim realtime_agent) | A gemini no-read-claim; A convergent | Latency measured, not poll interval | delta_t from capture timestamps |
| IN-04 | hvc1 injection: `echo "input tap 400 400" > /dev/hvc1` (guest-side) / host writes command to hvc1 socket | A; D §5 (`input` via hvc1/adb) | No adb key needed | Result transcript + pixel change |
| IN-05 | QMP keyboard: `echo '{"execute":"send-key", "arguments": {"keys": ["KEY_HOME"]}}' \| socat - UNIX-CONNECT:/path/qmp.sock`; HMP `sendkey` via `human-monitor-command` | A/B | Below guest, no adbd | Focus/pixel change; `getevent` shows event |
| IN-06 | QMP touch (unproven): `qmp.py --sock out-control/qmp.sock touch 640 400`; `input-send-event` abs x/y + btn left down, `sleep 0.05`, btn up; requires `-device virtio-tablet-pci` (Q-25); scaling conflict: zai sends raw `int(x)`/`int(y)`, gemini no-read-claim scales `int(x * 0x7fff / 800)`, `int(y * 0x7fff / 500)` (800x500 basis) | A zai partial disclosed; A gemini no-read-claim | Injects when framework restarting; axis scaling must match device range + frame size | Touch lands at intended pixel (focus/pixel proof); wrong scaling = miss, recorded |
| IN-07 | `sendevent` / uinput claims: discarded/unverified (SurfaceControl/uinput) | A convergent discard list | No device node proof | `getevent -lp` device list first |
| IN-08 | B input items 8 (0 code blocks); `input tap` 3× Ins corpus | B counts | Ins input specifics sparse | Input proof sourced A/D |

## 8. Capture / frame judgement

| ID | Exact verbatim | Source + coverage | Why | Expected / falsifier |
|---|---|---|---|---|
| C-01 | Guest capture: `screencap -p /data/local/tmp/frame.png` (6 occ.) + `wc -c` + `sha256sum`; variant `/sdcard/frame.png` (7 occ.; `Transport endpoint is not connected` seen on /sdcard) | D §6/§7; A/B/C | /data/local/tmp preferred | PNG bytes + sha256 + uptime per attempt |
| C-02 | DISPROVEN: `screencap -d 0` (26 occ. as warning) invalid Display Id seq203; `screencap -d 0 /data/local/tmp/frame.png`; `screencap -d /data/settings.png` | D §7 | Default display only | No fresh frame = falsified, already live |
| C-03 | Host capture: `adb exec-out screencap -p > "$OUT/frame.png"`; `adb -s 127.0.0.1:5555 exec-out screencap -p` (stability_gate.py) | A grok named omission/qwen partial | Binary-safe host pull | PNG magic + IHDR check |
| C-04 | Keep-all attempts: 18 attempts loop, `screencap -p "$OUT/attempt-$n.png"`, bytes+hash+uptime line `HARNESS-WIN-SCREENCAP attempt=$n bytes=$b hash=$h uptime=…`, copy to share if `>5000`, repeat-hash line `HARNESS-WIN-FRAME-REPEAT`, empty line `HARNESS-WIN-FRAME-EMPTY attempt=$n bytes=$b min=5000` | A qwen partial disclosed | Every attempt kept; verdict per attempt; 5000B crash guard only | 18 PNGs + lines archived; no size-only verdict |
| C-05 | **30,000-byte floor conflict:** `tests-check.py:458` still gates `frame-pixel` on `png.stat().st_size > 30000` vs `RACE.md:86` replace order. Verified replacement (Ins R-06): delete size term, `frame_code, frame_reason, _ = load_frame_check().verdict(png)`, PASS iff `frame_code in (0,1)` (page drawn), FAIL `frame_code=2` (no page); `frame-dialog` still owns dialog verdict. Fixed `500` edge threshold REJECTED — see C-06 | `gsi-race/tests-check.py:458`; `tests-check-frame.py:201-205`; Ins R-06 | Suite frame verdict currently size-based | Gate: clean-page-f `PASS frame-pixel … page_exit=0`, anr-no-page `FAIL frame-pixel … page_exit=2` |
| C-06 | **Shipped frame checker** (`gsi-race/tests-check-frame.py`): bands `(0,h//4)` + `(3h//4,h)`; per-band floor `max(16,(w-1)*(y1-y0)//2000)` = `127/127` at 1280×800; luminance step `max(5,(p95-p5)//3)`; centred-card dialog detector; prints `verdict=<pass\|fail> reason=<reason>`, exit 0 clean / 1 dialog-over-page / 2 no-page. REJECTED proposal (Gemini 3.8-flash, `no read claim`, :295-312): bands 5-25%/75-95%, delta `>50000`, both edges `>=500` → clean — verified fatal: `dialog-over-page.png` `top_edges=1924 bottom_edges=1507` (both ≥500) would exit 0 clean-page; shipped checker executed 2026-12-22 on that fixture: `page top_edges=1924 bottom_edges=1507 min_edges=127/127 verdict=page`, `verdict=fail reason=dialog-over-page`, rc=1 | `tests-check-frame.py:109-124,193-229`; `tests-fixtures-README.md` | Pixel judgement replacing size floor; 500-rule passes the ANR frame the test exists to catch | Four fixtures exact: dialog-over-page 50338B `c5c8ed13…` exit1, clean-page-f 42072B `96d564ed…` exit0, clean-page-h 42921B `86a93fd9…` exit0, anr-no-page 16917B `6fbad468…` exit2 |
| C-07 | `check-frame.py` verdict on exact frame hash; size/sha alone never a verdict; `frame-pixel structural_only=yes` PASS + `frame-dialog frame_exit=2` FAIL (run 50829786045) | `08` §9; D §6/§11.18 | Structural ≠ Settings surface | Verdict line + hash in same-artifact triple |
| C-08 | QMP screendump proven: `qmp.py --sock out-control/qmp.sock dump out-control/qmp-frame.ppm`; `{"execute": "screendump", "arguments": {"filename": path}}`; six QMP screendumps opened by Ins | A zai partial; D/B | Below guest, no adb | PPM opened + judged; hash recorded |
| C-09 | Guest screencap loop every `5s` to `live.png` (`screencap /data/local/tmp/live.png`) | D §3 gemini prompt | Live view feed | Frame timestamps; stale frame = transport fail |
| C-10 | minicap `-P 800x500@120` proposal; minicap unmaintained for recent Android / Android 16 barred (D §10); scrcpy/scrcpy-server fallback unverified | D §10/§11.3; C inventory | Capture alternatives unproven | Binary runs on Android 16 guest or discarded |
| C-11 | Frame sizes: wallpaper `350725 B`, settled `~141KB`, range `10KB-143KB`, gear `16641 B`; example `w=1080 h=1920` invented (groq-code) conflicts 1280x800/800x500 | D §6/§11.3 | Size never verdict (C-05) | IHDR + pixels decide |
| C-12 | B capture items 120 (13 code blocks, 107 lines) — Ins capture volume is pipeline/artifact handling | B counts | Ins capture specifics included via B items in W section | — |

## 9. Transport

| ID | Exact verbatim | Source + coverage | Why | Expected / falsifier |
|---|---|---|---|---|
| T-01 | Primary: hvc1 root shell via virtio-serial socket (Q-27); bridge polls issue comments every `5s`, executes on guest hvc1, result truncated `4000 chars`, execute latency avg `4.4s` = poll interval lower bound | D §3/§5; A/B convergent | No adb key, works when adbd down | Command/result transcript with timestamps |
| T-02 | Bridge proof: LIVE-CMD sequence bridge issue #1, latest comment `7926279442`; comment→run-id mapping not listed → witnessed/scoped, not general proven | D §5/§11.2 | Grade discipline | Pair each comment with run id to upgrade |
| T-03 | Host adb: `adb connect 127.0.0.1:5555` / `adb connect localhost:5555`; `adb wait-for-device`; `adb shell getprop sys.boot_completed`; hostfwd `5555/5554` (Q-23); `HARNESS-ADB phase=monitor uptime=1039` | A grok/qwen; D §5 | Adb tcp logcat pull works (gemini prompt) | `adb devices -l` = `device`, shell output returns |
| T-04 | VNC/websockify: VNC `127.0.0.1:1` (5901), websockify/noVNC `6080->5901`, workflow lines `1013-1021`; mandatory VNC password/basic-auth if tunnelled (public issue = world-readable URL) | D §3; A/B convergent | Human view only; pixel gate independent | Auth gate present before any public URL |
| T-05 | Dead tunnels: localtunnel dead `8/8`; trycloudflare blocked; tunnelmole VNC websocket fails; pinggy/localhost.run reachable, WSS `101` via proxy; `ssh -p 443 -R0:127.0.0.1:6080 free.pinggy.io` (`60 min` cap fits `55 min` window) | D §5; A/C | Tunnel claims discarded/unverified unless measured | Egress probe non-200/timeout = dead, recorded |
| T-06 | Loki: streamer `10s` cycle, `2000-char` line truncation; `loki_live.py --run <run_id> --log serial --grep 'HARNESS-WIN-PNG'`; `--full --limit 5000` dump; honest layers: in-runner file events sub-second, bridge/Loki `~1–5 s`, end-of-run artifacts tens of seconds | D §3; `08` §6; A | No latency claim without capture/arrival/judgement timestamps | Three timestamps per frame |
| T-07 | 9p share transport (Q-29): frames/dumps copied via `/mnt/host`, write-probe verified; 9p dumps never written defect class | A qwen partial; B/A | Artifact export without adb | File verified on share, byte count matches |
| T-08 | Frame relay proposals: Loki frame relay `640px JPEG q60 base64, frame/10-15s`; branch-based control file; live_publish branch | A convergent proposals | Realtime view candidates, unproven | Measured frame arrival latency |
| T-09 | B transport items 79 (0 code blocks) | B counts | Ins transport = bridge/artifact process | — |


## 10. Workflow / ledger / check / probe code (verbatim essentials)

W-01 — Step zero (before any lane; `04`, `08` §4). Owner Ins executes, Moos verifies:

```text
1. Rebase harness branches onto main scripts/lib.sh (feed_size) and main
   harness-win.sh window test (settings_resumed, line 369).
2. Version the focus probe in-repo; raw output archived, no head truncation
   on evidence paths.
3. Re-run probe unchanged on control config; feed the raw artifact to
   check.py (recipe step 9, previously NOT DONE).
Gate: same-artifact triple exists for the control lane (run id + pixel
verdict line + suite line on one artifact hash).
Baseline thereafter = post-step-zero rebase commit (Ins edit 2), not 0259ddea.
```

W-02 — Workflow YAML essentials (A qwen partial disclosed; timeout/doom per Ins edit 1):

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

W-03 — Three cheapest checks in order (`05`, `08` §4), before any tuning:

```sh
# 1 binderfs census (Ins, live shell)
mount | grep -E 'binder|ashmem'; zcat /proc/config.gz | grep BINDERFS
# 2 vndk counterfactual pair (Moos lane + Ins lane, same checks):
#   one lane ro.vndk.version=34 removed, one restored. Settles necessity.
# 3 input->pixel (after stability work starts): one input event, next frame must differ.
while :; do echo "$(date +%s) $(pidof system_server)"; sleep 2; done
```

W-04 — Ledger guard (`08` §9.1; Qwen partial-disclosed §10.2; Grok named-omission `ledger.py`, self-test claimed `LEDGER_SELFTEST_OK` unverified):

```python
def admit(row, inflight):
    if any(r["config_sha"] == row["config_sha"] for r in inflight):
        raise Reject("clone config")
    diff = [k for k in row["config"] if row["config"][k] != row["parent"][k]]
    if row["variable"] != "control" and diff != [row["variable"]]:
        raise Reject(f"diff {diff} != [{row['variable']}]")
```

Ledger row (`08` §8): `ts, lane, run_id, config_sha, variable, parent_sha, commit_sha, artifact_sha256[], verdict, owner`; append-only JSONL, single writer Moos, Ins submits rows. Grok CLI verbatim: `python3 ledger.py plan --ledger state/attempts.jsonl --spec spec.json`; `python3 ledger.py show --ledger state/attempts.jsonl`; `python3 ledger.py update --ledger state/attempts.jsonl --attempt c1 --patch patch.json`. Ins ledger code (B:`plans-ins-round3-cohere-command-a-plus-05-2026.md`, RACE.md whole) essentials: `LEDGER_PATH = Path("ledger.jsonl")`, `append_entry` appends JSON line, `compact()` at `>1000 * 1024` bytes — note its `read_latest` does `json.load(f)` on a JSONL file (INVALID for multi-line ledger) and `compact` replaces then reads replaced file (bug); do not copy without fix + self-test.

W-05 — Suite feed (A grok named omission, verbatim essentials):

```sh
#!/bin/sh
# usage: suite_feed.sh moos|ins RUN_ID ARTIFACT_DIR
set -u
side=$1; run=$2; art=$3
test -d "$art" || { echo "no artifact dir $art"; exit 2; }
test -f "$art/serial.log" || { echo "no serial.log"; exit 2; }
# purpose=capture: a missing PNG must FAIL inside check.py, so do not substitute a placeholder
python3 tests-check.py --side "$side" --run "$run" \
  --artifact-dir "$art" --purpose capture --race RACE.md \
  >"$art/suite.txt" 2>&1
rc=$?
if test -f "$art/frame.png"; then
  python3 tests-check-frame.py "$art/frame.png" >"$art/frame.txt" 2>&1 || true
fi
# sha256+bytes printed for suite.txt serial.log frame.png frame.txt
echo "suite_exit=$rc"
# rc 1 is a real result (FAIL or SKIP). rc 2 is a bad invocation.
exit "$rc"
```

Variant invocation (A grok round2): `python3 tests-check.py --artifacts "$OUT" --purpose capture` — flag name conflict `--artifact-dir` vs `--artifacts`; verify against repo CLI before use (see step VERIFY rule).

W-06 — Versioned guest probe (A grok named omission, from `live-cmd-214` sha256 `88883e97…f051`):

```sh
#!/bin/sh
# Versioned guest probe. Source: evidence-probe-live-cmd-214.txt
# sha256 88883e97e4e9a8d52b88cebf5392efc2576b4f9e7d6732aea58f457a5086f051
# Do not replace with live-cmd-179 (grep focused | head -6).
set -u
out=${1:-/data/local/tmp/probe.txt}
feed_size() { wc -c <"$1" 2>/dev/null || echo 0; }
{
  echo "PROBE-START"
  uptime || echo 0
  dumpsys input 2>/dev/null | grep -A4 FocusedWindows: || echo 0
  dumpsys activity activities 2>/dev/null | grep topResumedActivity || echo 0
  screencap -p /data/local/tmp/frame.png || echo 0
  wc -c /data/local/tmp/frame.png || echo 0
  sha256sum /data/local/tmp/frame.png || echo 0
  ls -lt /data/anr/ 2>/dev/null | head -3 || echo 0
  pidof com.android.phone || echo 0
  pidof system_server || echo 0
  logcat -d -b events 2>/dev/null | grep -i am_anr | tail -3 || echo 0
  mount | grep -E 'binder|ashmem' || echo 0
  zcat /proc/config.gz 2>/dev/null | grep CONFIG_ANDROID_BINDERFS || echo 0
  echo "PROBE-END bytes=$(feed_size /data/local/tmp/frame.png)"
} >"$out" 2>&1
feed_size "$out"
```

W-07 — Raw-archiving guest stage essentials (A qwen partial disclosed): `archive()` writes `"$OUT/$n.cmd"` + `"$OUT/$n.txt"` and copies to 9p share or emits `HARNESS-EV-FAILED $n`; binder census archive; 2 s pid census with transition dumps + re-arm (F-01/F-02); wizard clear + readback (F-14); bootanim service gate (I-07); focus raw archive (F-04); capture keep-all 18 attempts (C-04). Full text in extract-a HOST guest-stage item.

W-08 — Stability gate code essentials (A qwen partial disclosed, `stability_gate.py`): `shell()` via `adb -s <addr> shell` timeout `20`, else `GATE-FAIL no transport`; `anr_count()` = `logcat -d -b events | grep -c am_anr`; `focused()` raw archived to `focus-window.txt`, bad set F-04; loop `while time.time() - t0 < 900`, pid change → `FAIL framework_pid_change`, focus streak `>=60` → `adb exec-out screencap -p`, `tests-check-frame.py gate-frame.png`, `anr_delta==0` required; emits `STABILITY-GATE {json}` + `gate.json`, exit 0 only PASS. Note: 900 s loop here is the 15-min stability window, not boot doom.

W-09 — Kimi stability protocol essentials (A kimi named omission): settle `load1 < 2.0` 3 probes 20 s apart within `1800 s`; 15-min window `deadline = time.time() + 900`, pid change → re-arm `am start -a android.settings.DEVICE_INFO_SETTINGS`; focus fields tried in order `topResumedActivity`, `FocusedWindows`, `window-displays`, `window-policy`, each archived raw; metrics F-20; `settings_ms` via `am start -W … | grep TotalTime`.

W-10 — Clone/one-variable enforcement: ledger guard W-04 + `config_sha` duplicate reject + variant diff exactly one key named `variable` (`08` §7).

W-11 — Check essentials: 13 checks; exit = fails+skips; standing SKIPs make `exit=1` normal; false-PASS kill fixture `boot_completed 1→0` must FAIL (G-19); `tests-check.py:458` `30000` floor still present vs `RACE.md:86` replace order (C-05, Ins edit 3); frame `w=/h=` match IHDR only on `pixel_check` line, window rect `w=720 h=1280` elsewhere must not fail valid PNG.

W-12 — Same-artifact triple = only progress unit: run with exactly one named variable differing + pixel verdict line for that artifact + suite line from feeding that same artifact to `check.py`; one owner per deliverable bound to hash; others contradict only with artifact (`07` quarters verdict, D §9).

W-13 — QMP code essentials (A zai partial disclosed): Unix socket, greeting read, `{"execute":"qmp_capabilities"}`, `input-send-event` touch (IN-06), `screendump` dump (C-08), `query-status` ping; CLI `qmp.py --sock out-control/qmp.sock touch 640 400|dump <path>|ping`.

W-14 — Negative fixtures required for every PASS path; grader work never counts unless paired with guest artifact same run (`08` §7; A gemini named omission layer diagram: `exit 0 only if 0 FAIL & 0 SKIP`).

W-15 — Ins workflow/ledger specifics (B): lane inputs H-18; `peter-evans/workflow-dispatch@v2` trigger verification `verify.yml` with `run_id`; Ins host items 635 include pipeline/ledger/suite process — the bulk of Ins contribution; Ins round4 bundles: `bundle_cf 414,532 bytes 34/109 files`, `bundle_nv 357,685 bytes 12/109 files`, both RACE.md whole, citation-checked grounded/clean per round4 README; round4 browser: no site accepted archives, zero answers.

W-16 — Model reachability exact (D §10, do not re-burn): OpenRouter `prime-intellect/intellect-4:free` 429, `recursive/flint-v1.1:free` timeout 180s, `scaledown/toolcall:free` 400; NVIDIA catalog 33 ids OK, inference 404/hang/null; Cohere `command-a-03-2025` 5128 chars, reasoning/r-plus timeout (helper 60s); Gemini `3.1-pro-preview` 429, flash-lite 4762 chars; Workers `gpt-oss-120b` reasoning dump no final; Groq `gpt-oss-120b` truncated 2048-token cap, `llama-3.3-70b-versatile` 404.

W-17 — Effect sizes barred as claims: boot `-60/-70s`, ANR `-70%`, `-60%` boot in model files are estimates, not measurements (D §10).

W-18 — Harvest rule: settled lanes harvested before `55-60m` expiry; replacement only for confirmed layer-settings problem (H-30).

## 11. Tools / versions

| ID | Exact verbatim | Source + coverage | Why | Expected / falsifier |
|---|---|---|---|---|
| V-01 | `qemu-system-aarch64` (C 24 occ./18 files); version unpinned except one claim `7.2.0` (C round2-groq named omission); capture `qemu-system-aarch64 --version` per lane (H-23) | C inventory; A/B | Version drift changes tb-size/device semantics | `qemu-version.txt` in artifact |
| V-02 | `actions/checkout@v4/@v3/@v2`, `actions/upload-artifact@v4/@v3/@v2`, `actions/download-artifact@v4`, `actions/setup-python@v4`, `peter-evans/workflow-dispatch@v2` | A/B/C counts H-22 | Pin one set | Workflow log shows pins |
| V-03 | Runner `ubuntu-24.04-arm`, `4 vCPU/16 GB`, job cap `360` min | A qwen partial; D | Host ceiling | host-env recorded |
| V-04 | `scrcpy` (C 4/2 files), `minicap` (C 3/2; Android 16 barred D §10), Pillow `PIL import Image, ImageChops` in verify.py proposals, stdlib-only checkers preferred (kimi/qwen/grok code) | C inventory; A | Capture/check tooling | Tool runs on runner/guest or discarded |
| V-05 | `websockify`+`noVNC` `6080->5901`; `socat` for QMP/monitor sockets; `ssh -p 443 -R0:127.0.0.1:6080 free.pinggy.io` | D §3; A/C | Transport tooling T-04/T-05 | Measured reachability |
| V-06 | Ins model versions file: `plans-ins-model-versions.md` 1378 B, 8 lines, no version specifics extracted; B inventory Appendix B | B | Absence recorded | — |
| V-07 | Helper caps shaping plans: Gemini/Groq/Cohere `2048` tokens round1; Groq `8000 TPM` HTTP 413 (RACE.md not supplied); Cohere helper `60s` timeout | B/C coverage | Explains truncated/no-read plans | Coverage label per file Appendix A/B |


## 12. Contradictions resolved (resolution = rule used in this file)

| ID | Contradiction (exact values) | Resolution |
|---|---|---|
| X-01 | Doom flat `1800 s` (`08`) vs matrix `900 s` boot-fail vs boots `689 s`/`733 s`, range `392–954 s`, `600 s` killed `717 s` boot | **Phase-scoped (Ins edit 1): boot 900 s / settle +1800 s / cap 2700 s.** Flat 1800 retired. |
| X-02 | Baseline `0259ddea` (`04`/`08` §3) vs step-zero rebase | **Baseline = post-step-zero rebase commit (Ins edit 2)**; `0259ddea` historical only. |
| X-03 | `tests-check.py:458` `30000` floor present vs `RACE.md:86` replace with edge-density threshold `500` | **Unresolved defect (Ins edit 3)**; frame PASS is size PASS until floor removed + fixtures land. `5000` guard is separate crash guard. |
| X-04 | RAM `8192` (recipe) vs `12288` (9a21f23 tier) vs `6144/4096` tiers | **`12288` config under test, `8192` older (Ins edit 4)**; neither labelled proven-current; A/B on post-rebase baseline. |
| X-05 | Index/plans-README covers Moos panel, no Ins-side plans | **Ins included fully via extract-b (Ins edit 5)**, Appendix B inventory; B-tagged items throughout. |
| X-06 | Causation: `01` Unproven vs workersai `PROVEN WRONG… does not boot without it` vs gemini prompt mechanism as fact | Presence proven, mechanism not; ablation pair W-03 owed. |
| X-07 | LIVE-CMD grade: `01` witnessed/scoped vs `03` Proven | Stricter `01` wins until comment→run-id mapping listed. |
| X-08 | Display `800x500 density120` vs `1280x800` vs invented `1080x1920` vs minicap `800x500@120` | Capture pinned `1280x800`; 800x500 separate variable with own fixtures. |
| X-09 | Boot times `305.570238/501.549596` vs `650-765` vs `343-1066/648-765` vs `689/733` | Different populations; per-lane table required; medians/p90 only. |
| X-10 | Stability gate `15 min` pid-stable vs matrix `30 min` settle+phone pid vs R8 `15 min load<4 TotalTime<20000ms` | Gate = G-14 (15/60/pixels + no ANR frame + suite line); stricter variants recorded, none passed. |
| X-11 | Matrix proposes `noramfb`+`smp3` vs `08` never either (UEFI break / never completed) | Later plan wins; negative controls only. |
| X-12 | Frame fix: keep placeholder exclusion fix flag (groq-code) vs remove `homepage.*` exclusion accept DeepLinkHomepageActivity (mistral-code) | Pixel verdict arbitrates; flag fix first (G-20). |
| X-13 | `settings_resumed` lines main `306-309/306-310`, flag `369-370`, probe `360-361/439-441/438-441` | Branch-dependent; cite branch+blob+line. |
| X-14 | `ro.config.low_ram=true` vs `=false` | Untested; A/B, pre-lock only. |
| X-15 | `hw_timeout_multiplier` `0/2/10/20`, prop name `persist.sys.` vs `ro.` | Existence readback first; `0` suppression rejected. |
| X-16 | `tb-size` `512/1024/4096/256k/1M/1GiB` units | Check `-accel tcg,help` units on runner, then isolate. |
| X-17 | SVE `+sve` vs `sve=off` | Both untested variables vs `-cpu max`. |
| X-18 | Binderfs Nokia 4.9 framing vs QEMU guest; falsified for frame rejection, alive for restarts | Census W-03; Nokia claims rejected. |
| X-19 | Suite `pass=8 skip=5` vs `9/0/4` | Different lanes; triple rule W-12. |
| X-20 | `PASS frame-pixel structural_only` vs judgement broken + `FAIL frame-dialog` | Structural ≠ Settings; pixel verdict required. |
| X-21 | Settled lanes ANR flat `36-45m` load `~1.3` vs pid-churn rejection run `50829786045` | Different lanes/windows; settled ≠ gate-passed; harvest before expiry. |
| X-22 | `pm disable com.android.phone` baked `900-911` yet storm persisted | Baked ≠ effective; phone-alone DISPROVEN. |
| X-23 | `export ro.*` / bare `ro.*=…` shell / `export LD_LIBRARY_PATH=…` rc / `setprop ro.*` post-boot (I-03/I-05) | INVALID as written; ro.* pre-lock only. |
| X-24 | `-enable-kvm` vs no-KVM runner | INVALID; TCG only. |
| X-25 | `ro.vndk.version=35/36` vs proven `34` | 34 pinned; 35/36 rejected. |
| X-26 | `-ramfb` flag, `aio=io-uring`, `selinux=0`, `pm disable phone`, `screencap -d 0` | INVALID/DISPROVEN spellings listed Q-07/Q-19/K-03/F-07/C-02. |
| X-27 | QMP touch axis raw `int(x)` vs scaled `x*0x7fff/800` | Unresolved; device range probe + pixel proof decides (IN-06). |
| X-28 | `check.py --artifact-dir` vs `--artifacts` | Verify CLI in repo before use (step VERIFY). |
| X-29 | Ins ledger `json.load` on JSONL + compact replace bug (W-04) | Do not copy; fix + self-test. |
| X-30 | No-read-claim bundles (Q-04 gemini, Q-05 nemotron) vs one-variable rule | Split variables; convergent parts only. |
| X-31 | `ubuntu-latest`/`timeout 20/35` Ins/API workflows vs arm64 + phase cap | INVALID lane shape H-02/H-06. |
| X-32 | Evidence README paths vs flattened filenames; probe hash table sizes blank vs `275/397 B` on disk | README stale; disk sizes/hashes G-22/G-23 win. |

## 13. Actionable steps (Ins step schema)

Schema per step: `ID / RUN / DO / SOURCE / EXPECT / FALSIFY / RISK / VERIFY`. **VERIFY rule: verbatim command checkable in repo or documented CLI/API at named version, else mark `unverified — needs one command on runner`.** Execution remains stopped pending Muhammad's explicit go (`08` header); steps are ready-to-run on his word, in order. RUN = lane/run identity to record in ledger (W-04 row fields).

### STEP-00 — Make the suite runnable (R-07, no lane, ~3 s)
- RUN: no lane; repo change in gsi-race, first step — nothing downstream admissible until suite imports its checker.
- DO: two one-line edits, nothing else, no symlink, no layout restore: `tests-check.py:31` `with_name("check-frame.py")` → `with_name("tests-check-frame.py")`; `tests-run-frame-fixtures.sh:10` `"$here/check-frame.py" "$here/fixtures/$name"` → `"$here/tests-check-frame.py" "$here/tests-fixtures-$name"`.
- SOURCE: Ins R-07 corrected file `ins-synth-002-6a2793f3.md` §0.1/§1.2; verified against gsi-race root listing (flat names only).
- EXPECT: `sh tests-run-frame-fixtures.sh` prints exactly 4 PASS lines, rc=0: `dialog-over-page.png exit=1 verdict=fail reason=dialog-over-page`, `clean-page-f.png exit=0 verdict=pass reason=clean-page`, `clean-page-h.png exit=0 verdict=pass reason=clean-page`, `anr-no-page.png exit=2 verdict=fail reason=no-page`.
- FALSIFY: any FAIL line or reason string differing from the four above.
- RISK: without `:31` edit `frame-dialog` cannot import verdict — every capture lane pixel check never ran.
- VERIFY: fixtures runner above PLUS suite-through-frame-dialog (stronger proof import works): clean fixture → `PASS frame-dialog frame_exit=0 reason=clean-page: page drawn, no centred card against its surround`; dialog fixture → `FAIL frame-dialog frame_exit=1 reason=dialog-over-page: a bright centred card sits on a drawn page` with `PASS frame-pixel bytes=50338 w=1280 h=800 structural_only=yes page_verdict=frame-dialog`. No `checks=2`/`11/11` gate — unattainable, struck. Self-test modules NOT in this gate (U-15, §14.4).

### STEP-01 — Step zero rebase + probe versioning
- RUN: no lane; repo change, commit recorded as new baseline.
- DO: rebase harness branches onto main `scripts/lib.sh` (`feed_size()` 813-815, blob `73e8649f`) + main `harness-win.sh` `settings_resumed` line 369; version probe W-06 in-repo.
- SOURCE: `04` step zero; `08` §4; D §7 G-18/G-21; Ins edit 2.
- EXPECT: post-rebase commit SHA; probe file hash recorded.
- FALSIFY: rebase conflicts change `feed_size`/window-test semantics.
- RISK: baseline drift if `0259ddea` still cited.
- VERIFY: `git log -1 --format=%H` + `sha256sum probes/probe.sh` — checkable in repo.

### STEP-02 — Remove 30,000-byte floor, land pixel fixtures
- RUN: no lane; checker change.
- DO: delete `tests-check.py:458` `30000` size term per `RACE.md:86`; PASS condition becomes `frame_code in (0,1)` from `load_frame_check().verdict(png)` (C-05/C-06). Do NOT land fixed `500` threshold (passes dialog fixture, verified). Fixtures are the shipped four: clean-page-f 42072B `96d564ed…`, clean-page-h 42921B `86a93fd9…`, dialog-over-page 50338B `c5c8ed13…`, anr-no-page 16917B `6fbad468…` (`tests-fixtures-README.md`). Wallpaper/gear are NOT fixtures.
- SOURCE: Ins edit 3; C-05/C-06; D §6.
- EXPECT: `PASS frame-pixel … page_exit=0` on clean-page-f, `FAIL frame-pixel … page_exit=2` on anr-no-page; size-only PASS impossible.
- FALSIFY: dialog-over-page classified clean-page, or any fixture exit ≠ README table.
- RISK: threshold calibrated on wrong size (1280x800 only, S-01).
- VERIFY: `sh tests-run-frame-fixtures.sh` (4 PASS exact reasons, rc=0) + `python3 tests-check-frame.py <fixture.png>; echo $?` per fixture — checkable in repo (flat root paths).

### STEP-03 — Control lane on post-rebase baseline, 8192 (historical comparability)
- RUN: `variant=control`, ledger row with `config_sha`, parent = STEP-01 commit.
- DO: ledger preflight first (STEP-11 DO pulled forward: admit guard + `config_sha` row before any lane, so enforcement precedes lanes it guards); launch Q-02/Q-03 shape, `-m 8192` control (12288 = STEP-08 wave-2 named variable only), ramfb, phase doom boot `900 s`/settle `+1800 s`/cap `2700 s`; archive `qemu-cmdline.txt`, `qemu-resources.txt`, `qemu-version.txt`, `serial.log`, probe raw, frames keep-all.
- SOURCE: Ins edits 1/2/4; Q-01..Q-03; H-14.
- EXPECT: `boot_completed=1` ≤900 s; milestones G-12 shape; same-artifact triple W-12.
- FALSIFY: doom kill, clone config, missing artifact file.
- RISK: tb-size host RAM budget H-09 (12288 variant in STEP-08).
- VERIFY: `grep -c boot_completed=1 serial.log` + suite feed W-05 — checkable in repo; `check.py` flag spelling X-28 `unverified — needs one command on runner` (`python3 tests-check.py --help`).

### STEP-04 — Binderfs census (cheapest check 1)
- RUN: inside STEP-03 lane live shell, no new lane.
- DO: `mount | grep -E 'binder|ashmem'; zcat /proc/config.gz | grep CONFIG_ANDROID_BINDERFS`
- SOURCE: `08` §4 check 1; K-10.
- EXPECT: raw census archived.
- FALSIFY: binderfs absent + restarts correlate.
- RISK: `/proc/config.gz` absent → `no-config-gz` recorded, not guessed.
- VERIFY: verbatim guest shell command above — checkable on runner guest.

### STEP-05 — VNDK ablation pair (cheapest check 2)
- RUN: two lanes, `variant=vndk-nover` + restored control, same checks, one-key diff.
- DO: remove `ro.vndk.version=34` only; keep statsd LD export; compare boot/settle/churn.
- SOURCE: `08` §4 check 2; G-05/G-06; W-03.
- EXPECT: necessity settled either way.
- FALSIFY: removed lane boots equally → necessity falsified.
- RISK: LD-export ablation is separate variable (`vndk-noLD`), do not bundle.
- VERIFY: ledger `admit()` diff = `["variable"]` W-04 — `unverified — needs the code landed first` (`admit()` is Qwen/Grok plan code, in neither repo).

### STEP-06 — Pid-keyed re-arm lane (Wave 1 lane 1)
- RUN: `variant=pidrearm` vs same-wave control.
- DO: F-01 census 2 s + F-02 re-arm `am start -a android.settings.DEVICE_INFO_SETTINGS` on pid change, dumps on transition.
- SOURCE: `08` §4 Wave 1.1; DeepSeek named-omission + Grok named-omission.
- EXPECT: intent re-fires into new pid; churn/ANR metrics improve vs control.
- FALSIFY: no re-fire, or churn unchanged → discard after 2 gate failures.
- RISK: re-arm loop amplifies load; bound attempts, log each.
- VERIFY: `grep HARNESS-WIN-REARM serial.log` + `ss-samples.txt` — checkable in artifact.

### STEP-07 — Wave 1 load-reduction singles
- RUN: one lane each: `nodexopt`, `widedisable`, low-RAM, `nohostadb`, `hz30`, `skiagl` vs control.
- DO: F-09 / F-07 / F-11 / F-16 / S-06 / S-03 exactly one per lane, readbacks recorded.
- SOURCE: `08` Wave 1.2; A qwen variant enum H-17.
- EXPECT: pid-churn/15 min, ANR-focus minutes, time to Settings-60 s vs control.
- FALSIFY: no improvement twice → discard (H-29).
- RISK: invented props F-08/F-15 — existence readback first.
- VERIFY: `settings get`/`getprop` readback lines in artifact — checkable on guest; prop existence for F-08 list `unverified — needs one command on runner` (`getprop <name>` per prop).

### STEP-08 — Wave 2 QEMU singles
- RUN: one lane each: `cpu76`, `sve=off`, `gic3`, tb-size, `blkunsafe`, `nodisplay` (keep ramfb), virtio-gpu A/B, RAM pair 12288 vs 8192.
- DO: Q-09..Q-19/Q-32 one-key diffs; tb-size units checked first.
- SOURCE: `08` Wave 2.
- EXPECT: boot p90 not worse, stability not worse; adopt only measured improvement.
- FALSIFY: gate worse twice → discard.
- RISK: `cache=unsafe` data loss on overlay only; `-display none` must keep ramfb.
- VERIFY: `qemu-system-aarch64 -accel tcg,help` for tb-size units — documented CLI at runner QEMU version (record `--version` first, H-23); exact tb-size semantics `unverified — needs one command on runner`.

### STEP-09 — Stability proof (Wave 3)
- RUN: combined winners only, twice consecutively.
- DO: G-14 gate: 15 min no pid change, Settings focused 60 s, pixels Settings, no ANR frame, suite line same artifacts.
- SOURCE: `08` §5; W-08/W-09.
- EXPECT: `STABILITY-GATE {"status":"PASS",…}` twice.
- FALSIFY: any pid change/ANR frame/non-Settings pixels.
- RISK: 30,000 floor (STEP-02) must land first or PASS is size PASS.
- VERIFY: `python3 stability_gate.py <serial> --adb 127.0.0.1:5555` — `unverified — needs the code landed first` (Qwen plan code, not in repo).

### STEP-10 — Realtime proof (Wave 4)
- RUN: stable lane only.
- DO: post-boot chosen command → IN-02 input→pixel 3/3 with hashes+timestamps; then QMP touch IN-06 as separate variable.
- SOURCE: `08` §6; G-15; IN-02/IN-06.
- EXPECT: next-frame pixel change, frame hash recorded, transport timestamps T-06.
- FALSIFY: no pixel change → realtime unproven stands.
- RISK: QMP axis scaling X-27; virtio-tablet device change is its own variable.
- VERIFY: IN-02 verbatim shell sequence — checkable on guest; QMP `input-send-event` documented QEMU QMP API, axis range `unverified — needs one command on runner` (`getevent -lp` in guest).

### STEP-11 — Ledger/heartbeat enforcement live
- RUN: preflight inside STEP-03, then every lane from STEP-03 on (not after lanes it guards).
- DO: W-04 admit guard, W-10 clone reject, H-32 heartbeat `STATE.json`/`EVENTS.jsonl`/`verdict.json` 90 s, H-33 hash-quoted dispatches.
- SOURCE: `08` §7/§8; A kimi/qwen/grok/zai convergent.
- EXPECT: duplicate `config_sha` rejected in self-test `LEDGER_SELFTEST_OK` reproduced, not claimed.
- FALSIFY: clone lane admitted.
- RISK: Ins ledger bugs X-29 if copied.
- VERIFY: `python3 ledger.py plan --ledger state/attempts.jsonl --spec spec.json` — `unverified — needs the code landed first` (Grok plan code, CLI only in plan file).


## Appendix A — Extract A sources + coverage (Moos round-3 + retry-browser, 927 items)

| Source file | Coverage | Items |
|---|---|---:|
| `plans-moos-retry-copilot-browser.md` | partial disclosed | 9 |
| `plans-moos-retry-deepseek-browser.md` | named omission | 104 |
| `plans-moos-retry-gemini-browser.md` | named omission | 26 |
| `plans-moos-retry-grok-browser.md` | named omission | 95 |
| `plans-moos-retry-poe-claude-browser.md` | no read claim (549 B failure, 0 items) | 0 |
| `plans-moos-round3-chatgpt-browser.md` | named omission | 1 |
| `plans-moos-round3-cloudflare-gpt-oss-120b.md` | no read claim | 29 |
| `plans-moos-round3-cloudflare-llama-4-scout.md` | no read claim | 10 |
| `plans-moos-round3-cohere-command-a-reasoning-08-2025.md` | no read claim | 1 |
| `plans-moos-round3-gemini-3.8-flash.md` | no read claim | 80 |
| `plans-moos-round3-groq-qwen3.8-27b.md` | no read claim | 63 |
| `plans-moos-round3-kimi-browser.md` | named omission | 84 |
| `plans-moos-round3-nvidia-nemotron-3.5-super-vl-120b.md` | no read claim | 63 |
| `plans-moos-round3-openrouter-glm-5.3-free.md` | no read claim | 84 |
| `plans-moos-round3-openrouter-nemotron-3.5-super-vl-free.md` | no read claim | 63 |
| `plans-moos-round3-qwen-browser.md` | partial disclosed | 66 |
| `plans-moos-round3-zai-browser.md` | partial disclosed | 153 |

Layer pool A: host 72, QEMU 132, kernel 56, init 118, framework 311, SurfaceFlinger 29, input 51, capture 89, transport 69. Fenced blocks whole: 92; non-fence lines: 835.

## Appendix B — Extract B sources + coverage (ALL plans-ins-*, 1301 items; Ins edit 5)

Layer pool B: host 635 (159 code/476 lines), QEMU 87 (8/79), kernel 67 (12/55), init 106 (3/103), framework 180 (8/172), SurfaceFlinger 19 (0/19), input 8 (0/8), capture 120 (13/107), transport 79 (0/79). Round coverage: r1 brief only 10,626 B sha256 `43e9a9b493aee8f2cd20fa115a990096f4be3c131618785f66f9ed23a8ab58cb`, no RACE.md; r2 brief+README+01-06, RACE.md whole Cohere/stronger, not Groq (8000 TPM 413), ChatGPT unverified/Grok checked; r3 RACE.md whole only Cohere command-a-plus, browser ChatGPT/Grok/Mistral fabricated structure flagged — do not follow their file references; r4 bundle_cf 414,532 B 34/109 + bundle_nv 357,685 B 12/109, RACE.md whole, citation-checked, browser zero answers.

| Source file | Bytes | Lines | Fences | Coverage |
|---|---:|---:|---:|---|
| `plans-ins-README.md` | 28634 | 325 | 1 | meta/brief round-1, brief-only, no RACE.md |
| `plans-ins-brief.md` | 10626 | 100 | 0 | meta/brief round-1 |
| `plans-ins-model-versions.md` | 1378 | 8 | 0 | meta/brief round-1 |
| `plans-ins-plan-deepseek-5420a399.md` | 29205 | 581 | 0 | round1 brief only, no repo text |
| `plans-ins-plan-gemini-75dfb1ab.md` | 19820 | 629 | 0 | round1 brief only |
| `plans-ins-plan-grok-a8773b29.md` | 16821 | 302 | 1 | round1 brief only |
| `plans-ins-plans-cerebras.md` | 510 | 11 | 0 | round1 failure record |
| `plans-ins-plans-cohere.md` | 8889 | 229 | 6 | round1 brief only |
| `plans-ins-plans-gemini.md` | 450 | 18 | 0 | round1 failure record |
| `plans-ins-plans-groq.md` | 28859 | 591 | 11 | round1 brief only |
| `plans-ins-plans-mistral.md` | 444 | 11 | 0 | round1 failure record |
| `plans-ins-plans-nvidia.md` | 232 | 10 | 0 | round1 failure record |
| `plans-ins-plans-openrouter.md` | 1002 | 11 | 0 | round1 failure record |
| `plans-ins-plans-zai.md` | 390 | 11 | 0 | round1 failure record |
| `plans-ins-round2-README.md` | 9733 | 88 | 0 | round2 meta |
| `plans-ins-round2-chatgpt.md` | 45456 | 1847 | 0 | round2 browser, claims read, unverified |
| `plans-ins-round2-cohere-command-a-plus-05-2026.md` | 29154 | 524 | 11 | round2 API, RACE.md whole |
| `plans-ins-round2-cohere.md` | 10013 | 194 | 7 | round2 API, RACE.md whole |
| `plans-ins-round2-deepseek.md` | 34617 | 391 | 0 | round2 browser (chat.deepseek.com); RACE.md not supplied, not read; answered from seven review files |
| `plans-ins-round2-gemini.md` | 22482 | 457 | 0 | round2 browser (gemini.google.com); RACE.md not supplied, not read; said it could not reach either repo |
| `plans-ins-round2-grok.md` | 17347 | 259 | 0 | round2 browser, checked/holds |
| `plans-ins-round2-groq.md` | 25910 | 541 | 7 | round2 API, RACE.md not supplied (8000 TPM) |
| `plans-ins-round2-nvidia-qwen4-35b-a3b.md` | 35885 | 336 | 6 | round2 API, RACE.md whole |
| `plans-ins-round3-README.md` | 11370 | 99 | 0 | round3 meta |
| `plans-ins-round3-chatgpt.md` | 55569 | 2154 | 0 | round3 browser, fabricated structure flagged |
| `plans-ins-round3-cloudflare-gpt-oss-120b.md` | 28136 | 490 | 8 | round3 API, RACE.md NOT supplied |
| `plans-ins-round3-cloudflare-llama-3.3-70b-instruct-fp8-fast.md` | 2175 | 25 | 0 | round3 API, RACE.md NOT supplied |
| `plans-ins-round3-cohere-command-a-plus-05-2026.md` | 22070 | 365 | 7 | round3 API, RACE.md whole 305701B |
| `plans-ins-round3-deepseek.md` | 16363 | 297 | 0 | round3 browser (chat.deepseek.com); skeleton only, states repos cannot be read |
| `plans-ins-round3-grok.md` | 16248 | 307 | 0 | round3 browser, fabricated flagged |
| `plans-ins-round3-groq-gpt-oss-120b.md` | 28242 | 535 | 7 | round3 API, RACE.md NOT supplied |
| `plans-ins-round3-mistral.md` | 14883 | 331 | 0 | round3 browser, fabricated flagged |
| `plans-ins-round3-perplexity.md` | 2154 | 27 | 0 | round3 browser anonymous; refused honestly, no plan |
| `plans-ins-round4-README.md` | 8060 | 58 | 0 | round4 meta |
| `plans-ins-round4-browser-outcomes.md` | 1289 | 15 | 0 | round4 meta, zero browser answers |
| `plans-ins-round4-cloudflare-gpt-oss-120b.md` | 12723 | 116 | 1 | round4 API bundle_cf 34/109 files 414532B RACE.md whole |
| `plans-ins-round4-nvidia-nemotron-3.5-lightning-30b-a3b.md` | 6676 | 45 | 0 | round4 API bundle_nv 12/109 files 357685B RACE.md whole |
| `plans-ins-round4-nvidia-qwen4-35b-a3b.md` | 19434 | 211 | 2 | round4 API bundle_nv RACE.md whole |

## Appendix C — Extract C sources + coverage (Moos API, 821 items)

26 files, 459,533 B: round1 API 7 (all no read claim, brief only, helper cap 2048 tokens; cloudflare-llama invented URLs), round2 API 7 (named omission: README+01..07 full, RACE head+tail, middle omitted; cohere head 0..90000), retry API 12 (named omission except llama-3.3-70b/qwen2.5-coder 429 failure records no-read-claim; groq-gpt-oss 128,720 B 100% extraction no synthesis; groq-qwen3.8 87% fed chunks 1-23/27; nvidia reasoning-only not a plan). Fenced blocks 107 (44,490 chars, 106 unique); prose lines 714. Dedupe inventory: props 92 distinct, setprop 46, settings put 23, pm 16, CPU models 11, TCG/tb-size 10, devices/cache/aio/hostfwd 29, tools/versions 11 — values woven into Q/I/F/S/V tables above with occurrence/file counts.

## Appendix D — Invalid / disproven index (never lane as written)

- `export ro.vndk.version=34` / bare `ro.vndk.version=34` shell / `export LD_LIBRARY_PATH=…` in rc (I-03)
- `setprop ro.*` post-boot: vndk, low_ram, hw_timeout, noril, SF buffers, max_starting_bg, adb.secure, debuggable, first_api_level (I-05)
- `-enable-kvm` (Q-22); `-ramfb` flag; `aio=io-uring`; `selinux=0/enforcing`; `androidboot.hardware=goldfish` unverified (K-07)
- `pm disable com.android.phone` alone DISPROVEN (F-06); `pm disable phone`; `pm disable-user com.android.systemui`
- `screencap -d 0` DISPROVEN live (C-02); SMP3 DISPROVEN (Q-20); noramfb DISPROVEN (Q-21)
- `hide_error_dialogs 1`, `hw_timeout=0` masking (F-12/F-15); invented props list (F-08/F-15/S-09)
- `runs-on: ubuntu-latest` x86 risk + `timeout-minutes: 20/35` lane shape (H-02/H-06)
- Bundled-variable launches Q-04/Q-06 mislabel; Ins ledger json.load/compact bugs X-29; Nokia-kernel framing K-11

## 14. Ins INS-SYNTH-002 merge (verified + decisions)

Source: Slack file `ins-synth-002-6a2793f3.md` 51,417 B, 30 blocks, corrected reissue superseding both earlier copies (downloaded via bot helper, byte-exact 51,417 B; Ins reports 795 lines, downloaded copy counts 797 newline-terminated lines — byte count is the authority). Best detailed items merged here; full Ins file remains block-level source.

### 14.1 Suite import claim — VERIFIED by Moos against gsi-race

- `tests-check.py:31`: `path = pathlib.Path(__file__).with_name("check-frame.py")` — but repo root contains `tests-check-frame.py`, no `check-frame.py`. Suite cannot import its frame checker as shipped. **True.**
- `tests-check.py:458`: `png.stat().st_size > 30000` frame floor still present vs `RACE.md:86` replace order. **True, unresolved.**
- Second break (Ins, applied+ran): `tests-run-frame-fixtures.sh:10` calls `check-frame.py` + `fixtures/$name`; actual: `tests-check-frame.py` + `tests-fixtures-$name` at root.
- **Decision: two one-line fixes, no symlink, no layout restore** (`tests-check.py:31` import → `tests-check-frame.py`; `tests-run-frame-fixtures.sh:10` checker+fixture paths → flat root names). Step-1 gate = fixtures runner 4/4 PASS exact reasons (`dialog-over-page exit=1`, `clean-page-f exit=0`, `clean-page-h exit=0`, `anr-no-page exit=2`, `rc=0`) PLUS suite-through-frame-dialog: clean `PASS frame-dialog frame_exit=0 reason=clean-page…`, dialog `FAIL frame-dialog frame_exit=1 reason=dialog-over-page…` + `PASS frame-pixel bytes=50338 w=1280 h=800 structural_only=yes page_verdict=frame-dialog`. No `checks=2`/`11/11` gate (unattainable, struck).
- Self-test modules (`tests-test_frame_pixel_dims.py`, `tests-test_require_frame.py`): expect `tests/` layout (`ROOT=parents[1]`, `tests/check.py`), `require_frame` caps 7/11, missing `serial.log` fixture → quarantined `unverified — needs the missing serial.log fixture`, NOT a gate.

### 14.2 Decisions (Moos lead)

| Decision | Value | Why |
|---|---|---|
| Control memory | `-m 8192` | older proven control; Ins D1 notes 12288 landed default (RACE.md:71) — 12288 becomes wave-2 named variable, not control |
| Doom | phase-scoped boot 900s / settle +1800s / cap 2700s | flat 1800 contradicted 689/733s boots |
| Baseline | post-step-zero rebase commit | `0259ddea` carries lib.sh feed defect, inadmissible |
| Suite fix | one-line edits over symlink | §14.1 |

### 14.3 Session-1 sequence (Ins §0, gates verbatim)

1. R-07 suite fix (STEP-00) → fixtures 4/4 PASS exact reasons rc=0 + suite-through-frame-dialog clean PASS `frame_exit=0` / dialog FAIL `frame_exit=1`, `page_verdict=frame-dialog` (§14.1)
2. R-06 30,000-byte floor → `clean-page-f PASS page_exit=0; anr-no-page FAIL page_exit=2`
3. B-02 rebase → grep `feed_size` lines 813/814/815, `settings_resumed` 369
4. S-02 raw focus probe → `topResumedActivity`+`FocusedWindows` naming `com.android.settings`, 30 consecutive 2s samples
5. T-01 control triple → `fail=0 skip=0 exit=0`, artifact sha256 equals lane dir
6. B-09 binderfs census → binder mount line + `CONFIG_ANDROID_BINDERFS=y`
7. B-11 vndk ablation → diff exactly one key + both `HARNESS-WIN-BOOTED`
8. S-04 2s pid census → `HARNESS-SS-DUMP verified=on-share`, three non-empty files
9. B-08 pid-keyed re-arm → `HARNESS-SS-TRANSITION` + `HARNESS-WIN-KEPT` after
10. R-03→I-02 capture+input → frame 1280x800 `verdict=pass reason=clean-page` + two different sha256

Everything outside: DO NOT RUN YET.

### 14.4 Quarantined values (Ins U-01..U-15, unverified — needs one command on runner)

`tb-size=1024` units; `-cpu cortex-a76/a57/max,sve=off`; `gic-version=3`; `cache=unsafe,aio=io_uring,num-queues=4`; `debug.hwui.renderer skiagl`, `peak_refresh_rate 30`, `pm.dexopt.first-boot verify`; `ro.config.low_ram true`; `androidboot.panic=1`; `ro.hw_timeout_multiplier 20`; `wm size 800x500 density 120`; `wm density 240`; host sysctls dirty_ratio/swappiness; 0.1s poll/inotifywait; Ins ledger code json.load-on-JSONL bug; QMP socat input tap. Each promoting command in Ins §2 table. **U-15:** self-test modules `tests-test_frame_pixel_dims.py`/`tests-test_require_frame.py` quarantined, NOT a gate — resolve `ROOT=parents[1]`, `CHECK=ROOT/"tests"/"check.py"`, cap 7/11, missing `serial.log` fixture. **Flat naming SETTLED deliberate:** Muhammad order 2026-12-22 01:42 EET, all files in both repos root-only, no subfolders — flat `tests-*.py`/`tests-fixtures-*.png` is the publishing convention, not packaging error; no layout restore, no symlink. Consequence: self-tests are dead code as shipped (path logic assumes `tests/`); reviving them requires rewriting their path logic + shipping `serial.log` fixture as a separate deliberate change, not session-1 work.

### 14.5 Split + anti-loop (Ins §4, adopted)

One writer per artifact; checkpoints C0 preflight→C7 verdict enum; merge gates G1 one variable/check per PR, G2 config_sha+artifact+suite line, G3 fixture that fails, G4 author≠merger, G5 lane at head, G6 locator per claim; anti-loop A1 config-diff dispatch refusal, A4 two identical failure signatures = dead, A5 no retry same config_sha, A7 serial <1B/180s SIGKILL; stop S1 two control failures in 900s, S2 three variants same uptime band = inherent TCG+image.

### 14.6 Ins review of 09 — disposition (4 edits + review file, each folded/rejected with evidence)

Review sources: Slack thread `1797902320.374249` four edits; file `review-09-eb9d0f79.md` 9,287 B downloaded byte-exact via bot helper (20 entries). C-06 verified first by Moos before folding: shipped checker executed on `dialog-over-page.png` → `top_edges=1924 bottom_edges=1507 min_edges=127/127`, `verdict=fail reason=dialog-over-page`, rc=1; 500-rule would exit 0 — **folded, blocking**.

| Finding | Disposition | Evidence |
|---|---|---|
| No STEP-00, suite fix appendix-only | Folded: STEP-00 inserted before STEP-01 | §13; R-07 §14.1 |
| STEP-03 control `-m 12288` contradicts decision | Folded: control 8192, 12288 STEP-08 variable | §14.2 decision table |
| STEP-02 VERIFY `tests/check-frame.py` non-existent | Folded: flat `tests-check-frame.py` + fixtures runner | gsi-race root listing |
| Two coverage label sets disagree | Folded: `plans-README.md@857fdabf` single authority, all `full read` shorthand → `named omission`, superseded annotations removed | probe test, 0 full-read rows |
| Appendix B routes round2 deepseek/gemini, round3 deepseek/perplexity | Folded: browser routes, RACE.md not supplied / refused | plans-ins-round2/3-README route tables |
| C-06 thresholds not in checker; 500-rule passes dialog | Folded: C-05/C-06/STEP-02 rewritten shipped constants, 500 rejected | executed checker rc=1, edges 1924/1507 |
| STEP-02 wrong four fixtures | Folded: shipped four with bytes/sha | tests-fixtures-README.md |
| W-05 `tests/check.py`+`tests/check-frame.py` copyable block | Folded: flat root names | gsi-race root |
| §14 header superseded file; U-01..U-14 | Folded: corrected file named, U-01..U-15 | §14 header/14.4 |
| F-02 vs STEP-06 intent mismatch | Folded: `DEVICE_INFO_SETTINGS` both | RACE.md:67 proven frame activity |
| W-06 head truncation vs F-04 | Folded: heads dropped W-06 + F-04 | 02-failures M-5 |
| C-05 vs STEP-02 two different fours | Folded: fixtures README four everywhere | C-05/C-06/STEP-02 |
| STEP-05/09/11 VERIFY repo-checkable plan code | Folded: `unverified — needs the code landed first` | admit/stability_gate/ledger in neither repo |
| STEP-02 missing verified replacement condition | Folded: `frame_code in (0,1)` condition + gate lines | tests-check.py:458, checker :201-205 |
| Counts table no session-1 row | Folded: row added | §14.3 |
| Ledger arrives after lanes | Folded: STEP-11 DO pulled into STEP-03 preflight | config_sha dependency |
| Corrected INS-SYNTH-002 (R-07 two diffs, step-1 gate, U-15) | Folded §14.1/14.3/14.4 + STEP-00 | file 51,417 B byte-exact |
| Flat naming deliberate? | Settled deliberate, root-only order 2026-12-22 01:42 EET; self-tests dead code as shipped, U-15 | §14.4 |
| `checks=2`/`11/11` suite gate | Rejected/struck: unattainable; gate is fixtures 4/4 + frame-dialog lines | STEP-00/§14.1 |

## 15. Live logs — every source, line-by-line, mandatory tests (Muhammad order 2026-12-22 03:53 EET)

**Rule: no attempt starts or continues unless every log source below is live, line-by-line, with a dedicated log-reading agent passing the countdown test (§15.3). Failure = attempt halted immediately, lane killed, cause recorded. No silence, no ignored source, no skipped test — ever.**

### 15.1 Sources, capture, destination, latency, instant reaction

All captures land in `logs/<run-id>/<source>.log`, every line prefixed by the forwarder (§15.2) with `ts=<ISO8601 UTC> mono=<seconds>` so line age is computable without trusting guest clocks. Destination mirrored to Loki (§15.1.8) and archived raw with the run artifact.

| # | Source | Exact capture command | Expected latency | Instant-reaction rule |
|---|---|---|---|---|
| 1 | Guest serial hvc1/console | QEMU: `-serial unix:logs/<run-id>/serial.sock,server,nowait` + `socat -u UNIX-CONNECT:logs/<run-id>/serial.sock STDOUT \| python3 logfwd.py serial-hvc1` (fallback proven: `-serial file:logs/<run-id>/serial.log` + `tail -F`) | <1 s/line | `Kernel panic`/`Oops` → kill lane, archive, stop. No line 180 s during boot → dead, SIGKILL (A7). `boot_completed` line → start settle clock |
| 2 | logcat (all buffers) | `adb -s <serial> logcat -b all -v threadtime \| python3 logfwd.py logcat` | 1–3 s | `am_anr`/`ANR in` → capture frame now, mark stability FAIL, do not wait for settle end. `FATAL EXCEPTION` in system_server → pid-churn event, restart 15-min clock |
| 3 | Kernel dmesg/kmsg | `adb -s <serial> shell 'dmesg -w' \| python3 logfwd.py dmesg` (fallback `adb shell cat /proc/kmsg`) | 1–3 s | `binder.*failed`/`lowmemorykiller` kill of system_server → record cause, restart stability clock. OOM kill → lane verdict FAIL |
| 4 | Tombstones + ANR traces | `while :; do adb -s <serial> shell 'ls -lt /data/tombstones /data/anr 2>/dev/null' ; sleep 5; done \| python3 logfwd.py tombstone-anr` + on new file `adb pull <file> logs/<run-id>/` | ≤5 s | New tombstone/ANR file → pull immediately, hash, attach to verdict; ANR trace = stability FAIL for that lane |
| 5 | QEMU log/trace + monitor | QEMU flags `-D logs/<run-id>/qemu.log -d guest_errors,cpu_reset -monitor unix:logs/<run-id>/monitor.sock,server,nowait -qmp unix:logs/<run-id>/qmp.sock,server,nowait`; `tail -F logs/<run-id>/qemu.log \| python3 logfwd.py qemu` | <1 s | `guest_errors`/reset loop → kill lane. QMP `query-status` not `running` → halt attempt |
| 6 | GitHub Actions step logs | Every workflow step: `set -o pipefail; <cmd> 2>&1 \| tee -a logs/<run-id>/actions-step.log \| python3 logfwd.py actions` (Actions UI log is post-hoc only; tee+Loki is the live path — stated limitation) | <2 s via Loki | Step non-zero → attempt halted, no retry same config_sha (A5) |
| 7 | Heartbeat/state | Lane writes `STATE.json` + appends `EVENTS.jsonl` every 30 s; `tail -F logs/<run-id>/EVENTS.jsonl \| python3 logfwd.py heartbeat` | ≤30 s | Heartbeat age >90 s → lane presumed dead, probe QMP, kill if unresponsive. State regression (phase backwards) → halt, record |
| 8 | Loki (mirror + query) | Push: forwarder POSTs each line to `$LOKI_PUSH_URL` with label `run=<run-id>,source=<source>` (scoped logs:write token from vault, never in repo). Query verify: `curl -s -G "$LOKI_QUERY_URL" --data-urlencode 'query={run="<run-id>"}' --data-urlencode 'limit=5'` | 1–5 s | Loki push failure 3× → attempt halted (unobserved = not running). Query tail must match local tail in §15.3 test |

Dedicated log agent: one named agent per attempt whose ONLY job is reading all 8 sources live, reacting per table above in the same pass, and answering §15.3 challenges. It does not run lanes, edit code, or grade. Moos and Ins each keep a reader on opposite lanes; neither grades own lane's logs.

### 15.2 Forwarder (verbatim, LLM-free, sequence-numbered, heartbeat)

Every line gets a per-source monotonic **sequence number** and byte **offset**; the log agent subscribes event-driven (push on new seq, e.g. `tail -F` / Loki live tail), never polls blindly. A seq gap = dropped lines = FAIL. If a source emits nothing for 10 s the forwarder itself writes a `HEARTBEAT` line (seq still advances) — **silence is therefore impossible unless capture is dead, and heartbeat age >15 s = FAIL, attempt halted**. Clock domains are separated: **host monotonic clock is the only latency clock**; guest/logcat/kernel timestamps are informational content, never subtracted from host time.

```python
#!/usr/bin/env python3
# logfwd.py <source> — seq+offset+host-mono prefix, append logs/<run>/<source>.log, push Loki, 10s heartbeat
import sys, os, time, datetime, urllib.request, json, threading
src = sys.argv[1]; run = os.environ["RUN_ID"]
path = f"logs/{run}/{src}.log"; os.makedirs(os.path.dirname(path), exist_ok=True)
push = os.environ.get("LOKI_PUSH_URL", ""); seq = 0; offset = 0; last = time.monotonic(); lock = threading.Lock()
f = open(path, "a", buffering=1)
def emit(line):
    global seq, offset, last
    with lock:
        seq += 1; now = datetime.datetime.now(datetime.timezone.utc)
        rec = f"seq={seq} off={offset} ts={now.isoformat()} mono={time.monotonic():.3f} src={src} {line.rstrip()}\n"
        f.write(rec); print(rec, end="", flush=True); offset += len(rec.encode()); last = time.monotonic()
        if push:
            body = json.dumps({"streams": [{"stream": {"run": run, "source": src},
                "values": [[str(int(now.timestamp() * 1e9)), rec.rstrip()]]}]}).encode()
            req = urllib.request.Request(push, data=body, headers={"Content-Type": "application/json",
                "Authorization": "Bearer " + os.environ["LOKI_TOKEN"]})
            urllib.request.urlopen(req, timeout=5)
def heartbeat():
    while True:
        time.sleep(1)
        if time.monotonic() - last >= 10: emit("HEARTBEAT capture-alive")
threading.Thread(target=heartbeat, daemon=True).start()
for line in sys.stdin: emit(line)
```

### 15.3 Mandatory countdown test (LLM-free verifier, no pass = no attempt)

Protocol (Muhammad, verbatim intent, Ins evaluation folded): random countdown continuously during every attempt. **First cycle = 1 s. Every later cycle = random 60–600 s.** At zero the verifier (a) writes a **random nonce canary per source** and (b) asks the dedicated log agent for the **last 5 lines of EVERY log**, ASAP. Failure of any check = verifier exits non-zero, harness kills lane, attempt halted, cause recorded. No skipped test, no silence, no ignored source — ever.

**Byte-for-byte, sequence/offset-bounded comparison (not tail-at-verify-time):** the agent reply carries, per source, the `seq` and byte `off` of its last reported line plus the 5 lines verbatim. The verifier reads the log **prefix up to the agent-reported offset** and compares its last 5 lines byte-for-byte with the reply. Lines arriving after the agent read do NOT cause mismatch; **source advancement** (actual seq − reported seq, and bytes) is measured and recorded separately as a freshness metric, never conflated with fabrication. Mismatch within the bounded prefix = fabricated/stale = FAIL.

**Nonce canary per source:** at zero, verifier generates `nonce=secrets.token_hex(8)` per source.
- In-band where safe (host-side sources: serial-hvc1 host echo, qemu, actions, heartbeat, loki, tombstone-anr watcher): canary line `CANARY <nonce>` is injected into that source's stream (echo into its logfwd stdin / watcher output) so it flows through seq/offset/Loki like any line; agent's reported prefix must contain it.
- Guest logcat/kernel (dmesg): in-band injection (`adb shell log -t CANARY <nonce>` / `echo CANARY <nonce> > /dev/kmsg`) only if proven harmless in preflight; otherwise **sidecar**: verifier records (offset, seq, sha256 of last line) at canary time in `challenge-<n>.json`, and agent must report seq/offset ≥ sidecar with matching hash chain — proves live read without touching guest.
- **15 s = canary-write → agent report** (host monotonic both ends), hard cap. This replaces last-line-age, which punished genuinely quiet sources and rewarded busy ones.

**Tiered latency, measured p50/p95 per layer, continuously improved:** host layer (qemu/actions/heartbeat/loki) target p95 ≤5 s; guest layer (serial/logcat/dmesg/tombstone) p95 ≤15 s; hard FAIL >15 s canary→report any source, or heartbeat age >15 s, or seq gap, or prefix mismatch, or no reply 60 s. Every cycle records per-source latency + advancement in ledger; p50/p95 trend per layer reviewed each session, regression = investigation before next attempt.

Interface: verifier writes `logs/<run>/challenge-<n>.json` `{cycle, zero_mono, canaries:{source:{nonce,mode,write_mono,sidecar_seq,sidecar_off,sidecar_sha256}}}`; agent replies `replies/<run>/reply-<n>.json` (separate writable dir, §15.3.2) `{sources:{source:{seq,off,lines:[5 exact],canary_seen:true}}}`. **No self-reported send time is trusted:** any `send_mono`/`send_ts` in reply is ignored; latency ends at verifier-observed first-stable-appearance of reply file (host monotonic, verifier clock).

```python
#!/usr/bin/env python3
# logtest.py — LLM-free countdown verifier. Usage: RUN_ID=<id> python3 logtest.py
import os, sys, time, json, random, secrets, hashlib, pathlib, statistics
RUN = os.environ["RUN_ID"]; BASE = pathlib.Path(f"logs/{RUN}")
SOURCES = ["serial-hvc1","logcat","dmesg","tombstone-anr","qemu","actions","heartbeat","loki"]
GUEST = {"logcat","dmesg"}; HOST_P95 = 5.0; HARD = 15.0; REPLY_TIMEOUT = 60.0
lat = {s: [] for s in SOURCES}
REPLY = pathlib.Path(os.environ.get("REPLY_DIR", f"replies/{RUN}")); REPLY.mkdir(parents=True, exist_ok=True)
def heartbeat_age(lines):
    if not lines: return 1e9
    try: return time.monotonic() - float(lines[-1].split("mono=")[1].split()[0])
    except Exception: return 1e9
def alive(src):  # heartbeat age <=15s, never mtime<900
    _, lines, _ = snapshot(src); return heartbeat_age(lines) <= 15.0
def snapshot(src):
    p = BASE / f"{src}.log"; data = p.read_bytes() if p.exists() else b""
    lines = data.decode(errors="replace").splitlines()
    seq = int(lines[-1].split("seq=")[1].split()[0]) if lines else 0
    return data, lines, seq
def fail(cycle, src, why): print(f"FAIL cycle={cycle} src={src} {why}", flush=True); sys.exit(1)
def _crash(exc_type, exc, tb):  # verifier crash = FAIL, never silent pass
    print(f"FAIL verifier crash {exc_type.__name__}: {exc}", flush=True); os._exit(2)
sys.excepthook = _crash
cycle = 0
while True:
    wait = 1 if cycle == 0 else random.randint(60, 600)  # Muhammad countdown
    time.sleep(wait); cycle += 1; zero = time.monotonic(); canaries = {}
    for src in SOURCES:  # cycle-start liveness gate: heartbeat age <=60s before challenge
        age = heartbeat_age(snapshot(src)[1])
        if age > 60.0: fail(cycle, src, f"cycle-start heartbeat age {age:.1f}s > 60s")
    for src in SOURCES:
        nonce = secrets.token_hex(8); data, lines, seq = snapshot(src)
        mode = "sidecar" if src in GUEST else "inband"
        if mode == "inband":  # inject via source FIFO written by harness; flows through logfwd seq/offset
            fifo = BASE / f"{src}.canary-in"
            if not fifo.exists(): fail(cycle, src, "canary FIFO missing — canary not injected")
            with open(fifo, "w") as fh: fh.write(f"CANARY {nonce}\n")
            deadline = time.monotonic() + 5  # canary must be present in actual log
            while nonce not in snapshot(src)[0].decode(errors="replace"):
                if time.monotonic() > deadline: fail(cycle, src, "canary nonce absent from actual log")
                time.sleep(0.1)
        canaries[src] = {"nonce": nonce, "mode": mode, "write_mono": time.monotonic(),
            "sidecar_seq": seq, "sidecar_off": len(data),
            "sidecar_sha256": hashlib.sha256(lines[-1].encode()).hexdigest() if lines else ""}
    (BASE / f"challenge-{cycle}.json").write_text(json.dumps(
        {"cycle": cycle, "zero_mono": zero, "canaries": canaries}))
    reply_p = REPLY / f"reply-{cycle}.json"; t0 = time.monotonic(); send = None
    while send is None:  # verifier-observed send time, never self-reported
        if reply_p.exists():
            size = reply_p.stat().st_size; time.sleep(0.05)
            if reply_p.exists() and reply_p.stat().st_size == size and size > 0:
                send = time.monotonic()
        if time.monotonic() - t0 > REPLY_TIMEOUT: fail(cycle, "-", "no reply")
        time.sleep(0.05)
    try: reply = json.loads(reply_p.read_text())
    except Exception as e: fail(cycle, "-", f"reply unparseable: {e}")
    for src in SOURCES:
        r = reply["sources"].get(src) or fail(cycle, src, "missing source")
        data, lines, seq = snapshot(src)
        prefix = data[:r["off"]].decode(errors="replace").splitlines()  # offset-bounded prefix
        if r["lines"] != prefix[-5:]: fail(cycle, src, "prefix byte mismatch (fabricated/stale)")
        if prefix and int(prefix[-1].split("seq=")[1].split()[0]) != r["seq"]:
            fail(cycle, src, "reported seq != prefix last seq")
        c = canaries[src]
        if c["mode"] == "inband" and not any(c["nonce"] in l for l in prefix):
            fail(cycle, src, "canary nonce not in reported prefix")
        if c["mode"] == "sidecar" and r["seq"] < c["sidecar_seq"]:
            fail(cycle, src, "reported seq behind sidecar snapshot")
        if not alive(src): fail(cycle, src, f"heartbeat age {heartbeat_age(lines):.1f}s > 15s")
        advance = seq - r["seq"]  # freshness metric, separate from fabrication check
        latency = send - c["write_mono"]; lat[src].append(latency)
        if latency > HARD: fail(cycle, src, f"canary->report {latency:.1f}s > {HARD}s")
        tier = HOST_P95 if src not in GUEST else HARD
        p95 = statistics.quantiles(lat[src], n=20)[18] if len(lat[src]) >= 20 else max(lat[src])
        print(f"OK cycle={cycle} src={src} latency={latency:.2f}s advance_seq={advance} "
              f"p50={statistics.median(lat[src]):.2f}s p95={p95:.2f}s tier_p95<={tier}s")
    print(f"PASS cycle={cycle} wait={wait}s", flush=True)
    (BASE / "verifier.alive").write_text(str(time.monotonic()))  # watchdog checks age
```

#### 15.3.1 Silence = failure (no silent-source exception anymore)

**Cycle-start liveness gate:** at the start of every cycle, before the canary challenge is issued, the verifier checks every source's heartbeat age (host `mono=` prefix) — age **>60 s = FAIL, attempt halted, no challenge issued** (a source already dead at cycle start must not be carried into another 60–600 s countdown). This 60 s gate is the cycle-entry bound only; the stricter in-cycle bound remains heartbeat age >15 s = FAIL (§15.3 tiered latency).

Heartbeat cadence must be ≤15 s per source (forwarder emits every 10 s, §15.2), so a heartbeat age >15 s can never be explained by cadence. The expected-source set is exactly the eight §15.1 sources; a missing `logs/<run>/<source>.log` file for any expected source = FAIL, attempt halted, never treated as a quiet source. Forwarder heartbeat (§15.2) guarantees a line at least every 10 s per source, so genuine silence no longer exists as a measurement problem: heartbeat age >15 s, missing heartbeat seq advancement between cycles, or seq gap = capture dead = FAIL, attempt halted. Quiet guest sources are measured by canary/sidecar latency exactly like busy ones. This supersedes the earlier silent-source exception.

#### 15.3.2 Permissions, verifier-crash = FAIL, watchdog

- **Log agent read-only on logs:** harness preflight, before lane: `install -d -m 0755 logs/<run> replies/<run>; chown -R logfwd:logfwd logs/<run>; chmod -R a-w logs/<run>; setfacl -m u:logagent:rX logs/<run>; setfacl -m u:logagent:rwX replies/<run>` (or read-only bind mount `mount --bind -o ro logs/<run> logs/<run>` in agent namespace). Verify: as logagent, `touch logs/<run>/probe` must fail, `touch replies/<run>/probe` must succeed; either wrong = preflight FAIL, lane must not start. Agent therefore cannot forge/edit log lines, canaries, challenges, or verifier state; only replies are writable.
- **Verifier crash = FAIL:** logtest.py installs excepthook exiting 2 with FAIL line; harness treats ANY verifier exit (0/1/2/signal) during attempt as FAIL/halt — verifier is expected to run whole attempt, clean exit only after lane end signal. External watchdog (LLM-free, separate process): every 5 s checks `logs/<run>/verifier.alive` monotonic age; age >20 s while lane alive, or verifier PID dead, = FAIL, kill lane, record. Same watchdog covers each logfwd PID.
- **Alive check:** heartbeat age from last line host `mono=` prefix ≤15 s (code `alive()`); file mtime is never used (mtime<900-style checks forbidden — too lax and forgeable by touch).

### 15.4 Steps (schema)

### LOG-01 — Wire all 8 captures before any lane
- ID: LOG-01 | RUN: harness preflight, before STEP-03 lane start
- DO: start §15.1 commands 1–8 + logfwd.py per source; dedicated log agent assigned by name in ledger
- SOURCE: Muhammad order 2026-12-22 03:53 EET; §15.1 table
- EXPECT: all 8 `logs/<run>/<source>.log` exist, lines arriving, Loki query returns run label
- FALSIFY: any source missing/silent at preflight → lane must not start
- RISK: capture overhead on TCG host — forwarder is line-buffered stdlib, measured in preflight
- VERIFY: `ls logs/<run>/*.log | wc -l` = 8 and each tail line ts age <30 s (heartbeat <90 s)

### LOG-02 — Countdown test live for whole attempt
- ID: LOG-02 | RUN: continuous, parallel to lane, first cycle 1 s then random 60–600 s
- DO: `RUN_ID=<run> python3 logtest.py` under harness; log agent answers each challenge ASAP with last 5 lines every source
- SOURCE: Muhammad order 2026-12-22 03:53 EET; §15.3
- EXPECT: every cycle PASS, canary→report ≤15 s, offset-bounded byte-exact prefix match, seq advancement recorded, gaps recorded in ledger trending down
- FALSIFY: prefix mismatch, canary missing, latency >15 s, heartbeat age >15 s, seq gap, or no reply 60 s → verifier exits 1, harness kills lane, attempt halted, cause recorded
- RISK: agent answering from memory instead of live tail — offset-bounded prefix + nonce canary catches it; advancement measured separately
- VERIFY: ledger contains PASS line per cycle with per-source latency p50/p95 + advancement; zero FAIL tolerated

### LOG-03 — Instant reactions enforced
- ID: LOG-03 | RUN: same pass as each log line, by dedicated log agent
- DO: apply §15.1 reaction column (panic/ANR/OOM/reset/heartbeat-age/Loki-failure rules) immediately, record action + line ts in ledger
- SOURCE: §15.1 table; anti-loop A7 (§14.5)
- EXPECT: reaction timestamp − triggering line ts ≤15 s, same measurement as LOG-02
- FALSIFY: triggering line present in log with no recorded reaction → attempt invalid, verdict void
- RISK: reaction rules firing on stale replayed lines — ts prefix + mono ordering prevents
- VERIFY: ledger reaction entries cross-checked against raw logs post-run, LLM-free grep

### 15.5 Action-announce coordination protocol (Moos/Ins → log agent)

Purpose: log agent is not watching aimlessly — it correlates every log effect with an announced cause, and alerts immediately on anything strange or unannounced. **Every Moos/Ins action that can affect guest/host/logs is announced BEFORE execution. Unannounced action detected = FAIL, attempt halted.**

Channel: append-only `announce/<run>/announce.jsonl`, writable by Moos/Ins harness wrapper only, read-only to log agent (same ACL pattern §15.3.2), shared live on branch `announce/<run-id>` (§15.7) — the log agent reads that branch directly, never via chat relay. One JSON object per line, verbatim format:

```json
{"action_id":"A-0042","actor":"moos","announce_utc":"2026-12-22T01:59:11Z","announce_mono":123456.789,"exact_command":"adb -s emulator-5554 shell am start -n com.android.settings/.Settings","expected_effect":{"source":"logcat","pattern":"Displayed com.android.settings","window_s":30},"reason":"STEP-06 settings focus gate"}
```

Rules:
1. **Announce, then execute — the ack is measured, never obeyed.** The wrapper appends the announce line, then runs the exact command unchanged. The log agent must ack within `5 s` in `ack.jsonl` on the same `announce/<run-id>` branch (§15.7) `{"action_id":"A-0042","ack_utc":...,"ack_mono":...}`; the verifier records `ack_latency_s` per action, and a missing or late ack fails that cycle — but it never blocks the command. The trade, stated once: a blocking ack in front of every action creates the incentive to run commands outside the wrapper, and commands outside the wrapper are the exact failure the wrapper exists to prevent. So the ack is measured and reported, and the bypass scan in rule 6 catches what the incentive produces.
2. **Announce-path liveness gate:** before appending any announce, wrapper stats every `logs/<run>/<source>.log` heartbeat (host `mono=` age); any source age >15 s or missing file = wrapper refuses with `NO_LOG <source> age=<s>`, command NOT executed, announce NOT appended — no action runs blind. All commands run through wrapper `announce-exec.sh <action_id> -- <cmd...>` which refuses unannounced/mismatched command (hash of exact_command), prefixes actions log lines with `action_id=`, and records start/end host monotonic+UTC. Direct shell/adb/QMP bypass = protocol violation = FAIL when detected.
3. Log agent correlates: expected pattern in named source within window_s → record `CORRELATED action_id latency`; window expiry without effect → immediate alert + FAIL gate for that step; effect before announce_mono → strange, immediate alert.
4. Strange/unexpected: any panic/ANR/OOM/reset/pid-churn/new tombstone/seq-gap/heartbeat-age>15s, or actions-log line without valid action_id, or guest-visible change with no matching announce in preceding window → log agent alerts Moos+Ins immediately (alert file `replies/<run>/alerts.jsonl` + Slack), lane paused/killed per §15.1 reaction, cause recorded. Unannounced action = FAIL regardless of outcome.
5. Verifier (LLM-free) cross-checks post-cycle: every actions line action_id exists in announce.jsonl, announce_mono < exec start, ack present, and **`ack_mono >= announce_mono`** for every action (an ack timestamped before its announce is forged/clock-domain-mixed = FAIL); mismatch = FAIL. Per action `ack_latency_s = ack_mono - announce_mono` (host monotonic both ends); late = `ack_latency_s > 5` or ack missing at cycle end.

6. **Bypass scan, LLM-free, after every cycle.** Any process under the lane's own cgroup, owned by an operator uid, with no `ACTION_ID` in `/proc/<pid>/environ` is `UNANNOUNCED` — recorded with pid, uid, comm and the first 200 bytes of cmdline, and a FAIL for that cycle. Exempt by comm and cmdline: `qemu-system-aarch64`, `logfwd`, the byte-counter watchdog of §15.3.3, and kernel threads. An unreadable cgroup yields `UNANNOUNCED-CANNOT-PROVE`, which fails the cycle: a check that cannot look must not report clean. The cgroup must be the lane's own — pointed at a wide root, the same scan produced two unrelated hits in testing.

   **Limitation, threat model `accidental`:** a post-cycle `/proc` scan only sees processes still alive at scan time — a short-lived unannounced process that exits before the scan is missed. `ACTION_ID` in `environ` is inheritable and forgeable by the operator, so this scan is detection of an accidental bypass (e.g. direct `adb` under time pressure), not proof against a deliberate one. Complete evidence against a dishonest operator would require kernel-side auditing (e.g. `auditd` execve rules), out of scope unless the threat model changes. **Scan throughput bound:** the scan is read-only `/proc` enumeration, never in the action path and never blocking announce/execute; each cycle records `bypass_scan:{scan_ms:float, procs_scanned:int}` beside the verdict, preflight measures it on the lane cgroup, and `scan_ms > 1000` or throughput `< 1000 procs/s` = `INFRA_FAIL` (scan too slow to trust at cycle cadence), never silently skipped or sampled to fit — a partial scan is `UNANNOUNCED-CANNOT-PROVE`.

   ```python
   # bypass scan: operator-uid process in the lane cgroup with no ACTION_ID
   OPERATOR_UIDS = {int(u) for u in os.environ.get("OPERATOR_UIDS","").split(",") if u}
   EXEMPT = {"qemu-system-aar","qemu-system-aarch64","logfwd.py","python3.11"}
   def unannounced(cg=pathlib.Path(os.environ["RUN_CGROUP"])):
       if not cg.exists(): return None, ["cgroup-unreadable"]   # None = cannot prove = FAIL
       bad = []
       for procs in cg.rglob("cgroup.procs"):
           for pid in procs.read_text().split():
               try:
                   uid = int([l for l in pathlib.Path(f"/proc/{pid}/status").read_text().splitlines()
                              if l.startswith("Uid:")][0].split()[1])
                   if uid not in OPERATOR_UIDS: continue
                   comm = pathlib.Path(f"/proc/{pid}/comm").read_text().strip()
                   cmd = pathlib.Path(f"/proc/{pid}/cmdline").read_bytes().replace(b"\0", b" ").decode()
                   if comm in EXEMPT or any(n in cmd for n in ("logfwd","qemu-system","loghb","logtest","actions.py")): continue
                   env = pathlib.Path(f"/proc/{pid}/environ").read_bytes().split(b"\0")
                   if not any(e.startswith(b"ACTION_ID=") for e in env):
                       bad.append({"pid": int(pid), "uid": uid, "comm": comm, "cmd": cmd[:200]})
               except (OSError, IndexError, ValueError): continue
       return bad, []
   ```

#### 15.3.3 STALLED_PIPE verdict, byte-counter watchdog, verdict file

Heartbeat alone is insufficient: a forwarder can heartbeat while its input pipe is stalled/dead. Independent LLM-free byte-counter watchdog per source: every 5 s record `(size, seq, sha256(last 4096 bytes))` of `logs/<run>/<source>.log` from a separate process/user than logfwd; expected advancement = at least heartbeat line every 10 s, so size+seq must advance within 15 s. No byte/seq advancement 15 s, or advancement consisting only of HEARTBEAT while capture PID/input fd dead (checked via `/proc/<logfwd-pid>/fd` + source process liveness), = verdict `STALLED_PIPE`, FAIL, lane killed. Distinguish in ledger: `CAPTURE_DEAD` (no heartbeat), `STALLED_PIPE` (heartbeat only / bytes frozen), `SOURCE_QUIET_OK` (canary/sidecar proves live read despite quiet guest).
- **Permission separation:** `logs/` write: logfwd only; read: log agent+verifier. `replies/` write: log agent only; read: verifier+Moos/Ins. `announce/` write: Moos/Ins wrapper only; read: log agent+verifier. Verifier writes only `verdict.json`+challenge files in its own dir. Any cross-write success in preflight probe = FAIL.
- **Verdict file mandatory:** verifier atomically writes `verdict/<run>/verdict.json` every cycle `{cycle, verdict:PASS|FAIL|STALLED_PIPE|INFRA_FAIL|LOG_BRANCH_STALLED, per_source:{latency_s,advance_seq,heartbeat_age_s,bytes}, ack_latency_s:{action_id:float}, late_ack_count:int, max_ack_latency_s:float|null, bypass_scan:{verdict:CLEAN|UNANNOUNCED|UNANNOUNCED-CANNOT-PROVE, threat_model:"accidental", scan_ms:float, procs_scanned:int, hits:[{pid,uid,comm,cmd}]}, log_liveness:{source:{heartbeat_age_s:float|null, alive:bool}}, mono, utc}` (write tmp+rename). `ack_latency_s` covers every action announced in the cycle window, `late_ack_count` counts acks >5 s or missing, `max_ack_latency_s` is their maximum (null only when no action was announced); `bypass_scan` is the rule-6 scan result for that cycle, `threat_model:"accidental"` recorded beside every verdict (detection, not proof against deliberate bypass) — absent `ack_latency_s`/`late_ack_count`/`max_ack_latency_s`/`bypass_scan`/`log_liveness` field = unparseable verdict = FAIL. `log_liveness` carries one entry per expected source (§15.1 eight sources), `heartbeat_age_s` from the last line host `mono=` prefix (null only when the file is missing) and `alive` = age ≤15 s; any `alive:false` = FAIL, attempt halted. Missing, stale >cycle window, unparseable, or verifier-error verdict = FAIL, attempt halted — absence is never pass. Harness reads verdict.json, not verifier stdout/exit alone.

### 15.6 Branch per log source per attempt (Muhammad order 2026-12-22)

**Rule: every log source of every attempt gets its own branch, live during the attempt — not only a local file, Loki mirror, and end-of-run artifact.** A reader anywhere can `git fetch` one source of one attempt and tail it; a dead runner does not take the only copy with it.

- **Naming:** branch `logs/<run-id>/<source>` in the repo hosting the attempt (the lane/workflow repo, never this plan repo), one branch per §15.1 source — exactly 8 per attempt: `logs/<run-id>/serial-hvc1`, `.../logcat`, `.../dmesg`, `.../tombstone-anr`, `.../qemu`, `.../actions`, `.../heartbeat`, `.../loki`. `<run-id>` is the same id used in `logs/<run-id>/<source>.log` and the Loki `run=` label, so branch, file, and Loki stream name each other. No other branch name is valid for a log; a log pushed to any other ref = FAIL.
- **Orphan, single file:** each branch is an orphan branch (`git switch --orphan logs/<run-id>/<source>`) whose tree contains exactly one file, `<source>.log`, byte-identical to the local `logs/<run-id>/<source>.log` at push time (same seq/offset/`ts=`/`mono=` prefixes, §15.2). No code, no other source, no shared history with `main` or sibling log branches — one source's rewrite or deletion can never touch another's, and fetching one log never drags the repo. First commit is the preflight heartbeat line, pushed **before** the lane starts (LOG-01 gate); a branch created after lane start is a late capture = FAIL. Branch creation (name, first tip sha, mono) is recorded in the ledger at creation; an unrecorded branch = FAIL.
- **Push cadence:** the per-source pusher (same single writer as logfwd for that source, no second writer ever) commits and pushes every **60 s or 64 KiB of new bytes, whichever first**; the 10 s heartbeat (§15.2) guarantees every push advances even for a quiet source. Before each push the pusher flushes the local append (`flush` + `fsync` on `logs/<run-id>/<source>.log`) and commits exactly that flushed snapshot — never a partially appended tail. Commit message: `log <run-id> <source> seq=<last-seq> bytes=<size> mono=<host-mono>`. Push failure is recorded as a distinct `INFRA_FAIL` verdict (host/network, not a lane/log verdict), retried once after 5 s, and does **not** halt the attempt on the first miss; a second consecutive missed push = FAIL, attempt halted (unobserved = not running, same rule as Loki §15.1.8).
- **Force rules:** fast-forward only, **force-push forbidden on every `logs/*` branch, no exception** — a non-fast-forward rejection means a second writer or a rewritten log = FAIL, attempt halted, branch left exactly as-is for inspection. History is append-only like the log itself; amending, rebasing, squashing, or truncating a log branch is log tampering, graded as forged evidence. Branch protection where the host supports it: `logs/*` no force-push, no deletion during attempt. Preflight checks the protection state for `logs/*` before lane start and records the result (protected / unsupported / unprotected) in the ledger and verdict; unrecorded protection state = preflight FAIL.
- **Retention:** branches live for the whole attempt plus until the verdict is archived with the run artifact; then PASS attempts' log branches are deleted after **14 days**, FAIL/halted attempts' after **90 days or when the recorded cause is closed, whichever later**. Deletion only by Moos, recorded in the ledger (creation and deletion both ledger entries) with branch name + final tip sha + byte count before deletion; never deleted during an attempt, never deleted while a dispute/verdict citing its lines is open. The archived artifact + Loki remain the long-term copy; the branch is the live, fetchable one.
- **Verifier checks (every §15.3 cycle, LLM-free):** `git ls-remote origin 'refs/heads/logs/<run-id>/*'` must return **exactly 8** branches, one per expected source — missing or extra branch = FAIL. Tip must **advance**: tip sha differs from previous cycle, or tip commit `mono=` age ≤120 s (60 s cadence + one missed push); same tip two consecutive cycles = FAIL (`LOG_BRANCH_STALLED`, distinguished from `STALLED_PIPE` §15.3.3 — pipe live but branch dead is still unobserved). Branch tail check: last `seq=` on the branch ≥ local last seq minus one cadence window of lines; branch ahead of local, or seq regression between cycles, = FAIL (second writer/forgery). Results recorded in `verdict.json` as `log_branches:{source:{tip, tip_mono_age_s, last_seq, advancing:bool}}`; absent field = unparseable verdict = FAIL, same as `log_liveness`.

### LOG-04 — Log branches live before lane, advancing whole attempt
- ID: LOG-04 | RUN: preflight (create+first push) then continuous with LOG-02 cycles
- DO: create 8 orphan branches `logs/<run-id>/<source>`, first heartbeat commit pushed pre-lane; per-source pusher flushes local append, commits/pushes every 60 s or 64 KiB, fast-forward only; branch-protection preflight recorded; creation/deletion ledger-recorded
- SOURCE: Muhammad order 2026-12-22; §15.6
- EXPECT: 8 branches exist before lane start, every tip advances each cycle, branch tail seq within one cadence window of local
- FALSIFY: branch count ≠8, tip unchanged two cycles, non-fast-forward, force-push, branch tail ahead of local, unrecorded creation/deletion/protection state → FAIL, attempt halted, cause recorded; single push failure = distinct INFRA_FAIL, halt only on second consecutive miss
- RISK: push load on host — 8 small pushes/60 s, measured in preflight; cadence is the bound, not per-line
- VERIFY: `git ls-remote origin 'refs/heads/logs/<run-id>/*' | wc -l` = 8 and verifier `log_branches` all `advancing:true` every cycle

### 15.7 Announce branch — direct actor↔log-agent channel, no chat relay (Muhammad order 2026-12-22)

**Problem this closes:** Moos↔Ins chat replies lag a minute or more, and internal subagents have no channel to each other at all — so neither party can relay an action announcement to the other's log agent in time for it to correlate the log effect. The announce channel is therefore a shared git branch both sides' *code* reads and writes directly; no chat message, no assistant relay, no internal-agent messaging is in the path.

- **Cross-party log agent, always:** every attempt's log agent belongs to the **other** party — a Moos attempt is watched by Ins's log agent, an Ins attempt by Moos's log agent; nobody watches or grades their own lane (§15.1). Moos distributes attempts and roles; the assignment (attempt owner, log-agent owner) is recorded in the ledger before lane start, and same-party assignment = preflight FAIL.
- **Branch:** `announce/<run-id>` in the repo hosting the attempt (same repo as the §15.6 log branches, never this plan repo), orphan, created and first-pushed **before** lane start. Exactly two files: `announce.jsonl` (sole writer: the attempt owner's action wrapper) and `ack.jsonl` (sole writer: the other party's log agent). One writer per file, so concurrent pushes touch disjoint files; a non-fast-forward rejection is retried once after `git fetch` + integrating the other file's commit, never force-pushed — force-push, a third file, or a line rewritten in either file = FAIL, attempt halted.
- **Wrapper pushes before execution — push is the precondition, ack is not:** `announce-exec.sh` sequence is fixed: (1) §15.5 rule-2 liveness gate; (2) append the announce line to local `announce/<run>/announce.jsonl`, `flush`+`fsync`; (3) commit and push `announce/<run-id>`; (4) **only after the push succeeds**, execute the exact command. Push failure (after one retry) = command NOT executed, recorded `INFRA_FAIL` — an action whose announcement the log agent cannot fetch does not run. The ack still never blocks (§15.5 rule 1): execution does not wait for the log agent, only for the announcement to be fetchable.
- **Log agent reads the branch directly:** it polls `git ls-remote origin refs/heads/announce/<run-id>` every **2 s**; on tip change it fetches and reads new `announce.jsonl` lines itself — no Slack, no chat, no Moos/Ins intermediary, and the actor's internal subagents need no channel to it: invoking the wrapper *is* the notification. On each new announce it records the expected effect (§15.5 rule 3) and appends its ack line to `ack.jsonl`, commits, and pushes — ack returns by the same branch, not by chat.
- **Ack timing across hosts:** actor and log agent are on different hosts, so monotonic clocks are not comparable across the branch. Ack latency = `ack_utc − announce_utc` (both wall-clock UTC, NTP-synced; preflight records each side's clock offset and offset >100 ms = preflight FAIL). `announce_mono`/`ack_mono` remain in the lines for local ordering only. Ack target ≤5 s from `announce_utc`; late or missing ack at cycle end fails that cycle (§15.5 rule 5, with `ack_utc >= announce_utc` replacing the same-host mono comparison for cross-party acks).
- **Verifier checks (every §15.3 cycle, LLM-free):** `announce/<run-id>` exists (missing = FAIL); every executed action's `action_id` is in the branch `announce.jsonl` with its containing commit pushed before exec start; every announce has exactly one ack or is counted late/missing; `action_id`s unique and append-only (line count never decreases, earlier lines byte-identical). Recorded in `verdict.json` as `announce_branch:{tip,last_action_id,acks:int,late_ack_count:int}`; absent field = unparseable verdict = FAIL, same as `log_branches`.
- **Retention:** same as §15.6 log branches (PASS 14 days, FAIL 90 days/cause closed), deletion only by Moos, ledger-recorded with final tip sha; never during the attempt or while a dispute citing its actions is open.

### LOG-05 — Announce branch live before lane, cross-party log agent reading it directly
- ID: LOG-05 | RUN: preflight (create+first push, role assignment) then continuous with LOG-02 cycles
- DO: create orphan branch `announce/<run-id>` with `announce.jsonl`+`ack.jsonl`; assign other party's log agent in ledger; wrapper pushes announce before executing; log agent polls tip every 2 s, fetches, acks on-branch
- SOURCE: Muhammad order 2026-12-22; §15.7
- EXPECT: every executed action fetchable on the branch before it ran; ack ≤5 s by UTC; zero announcements or acks carried by chat
- FALSIFY: branch missing/late, command executed before its announce push, same-party log agent, force-push, rewritten line, ack only in chat, clock offset >100 ms → FAIL, attempt halted, cause recorded
- RISK: push per action adds latency before execution — measured in preflight; the bound is one small push, and it replaces a minute-scale chat relay
- VERIFY: `git ls-remote origin refs/heads/announce/<run-id>` returns one tip and verifier `announce_branch` matches executed action_ids every cycle

### 15.8 Verdict branch — log agent → owners, mechanical halt, no chat (Muhammad order 2026-12-22)

**Problem this closes:** §15.7 gets announcements *to* the log agent without chat; the return path had the same defect — alerts and verdicts reached Moos/Ins only through chat relay, a minute or more late, and a FAIL that waits for a human to read it does not halt anything. The return path is therefore also a shared git branch that owners' *code* polls directly; no chat message is in the halt path.

- **Branch:** `verdict/<run-id>` in the repo hosting the attempt (same repo as §15.6 log branches and §15.7 announce branch, never this plan repo), orphan, created and first-pushed **before** lane start. Exactly two files: `alerts.jsonl` (append-only, one line per alert: `{utc,mono,source,seq,pattern,action_id|null,severity}`) and `verdict.json` (the §15.3.3 atomic verdict, rewritten whole each cycle). **Sole writer: the other party's log agent** (§15.7 cross-party rule) — the attempt owner never writes this branch; an owner-written alert/verdict line = FAIL, attempt halted.
- **Push cadence:** alert line committed and pushed **immediately** on detection (≤5 s from triggering log line, same bound as §15.5 ack); `verdict.json` committed and pushed every §15.3 cycle and on any verdict change. Local append/write `flush`+`fsync` before commit, commit exactly the flushed snapshot (§15.6 ordering rule); push failure retried once, second failure = `INFRA_FAIL` recorded locally and in ledger — a verdict that cannot be pushed is treated by owners as missing (below), never as PASS.
- **Owners poll mechanically:** attempt owner's harness wrapper and Moos's distribution code both poll `git ls-remote origin refs/heads/verdict/<run-id>` every **2 s** (same cadence as §15.7); on tip change they fetch `alerts.jsonl`+`verdict.json` themselves — no Slack, no chat, no assistant relay, internal subagents need no channel: reading the branch *is* receiving the alert.
- **FAIL halts automatically, no human in path:** on fetching a `verdict.json` with verdict `FAIL`/`STALLED_PIPE`/`LOG_BRANCH_STALLED`, or an alert with `severity:"halt"`, the owner's wrapper stops the lane in the same pass (kill QEMU, stop captures after final flush, record halt utc + verdict tip sha in ledger) **before** notifying anyone; chat notification, if any, happens after the halt and never gates it. `INFRA_FAIL` does not halt on first occurrence (§15.6); second consecutive missed push/verdict cycle halts the same way.
- **Missing/stale = FAIL:** branch missing at preflight, no verdict push within one cycle window + 30 s, unparseable `verdict.json`, or `alerts.jsonl` line count decreasing / earlier line rewritten = owners treat as FAIL and halt automatically — silence from the log agent is never read as health (§15.3.1).
- **Verifier checks (every §15.3 cycle, LLM-free):** `verdict/<run-id>` exists; tip advances each cycle; branch `verdict.json` byte-equals the log agent's local verdict; every halt-severity alert has a matching owner halt record with halt utc − alert utc ≤15 s. Recorded in the cycle verdict as `verdict_branch:{tip,last_alert_seq,halt_latency_s:float|null}`; absent field = unparseable verdict = FAIL, same as `log_branches`/`announce_branch`.
- **Retention:** same as §15.6/§15.7 (PASS 14 days, FAIL 90 days/cause closed), deletion only by Moos, ledger-recorded with final tip sha; never during the attempt or while a dispute citing its verdicts is open.

### LOG-06 — Verdict branch live before lane, owners polling, FAIL halts mechanically
- ID: LOG-06 | RUN: preflight (create+first push) then continuous with LOG-02 cycles
- DO: create orphan branch `verdict/<run-id>` with `alerts.jsonl`+`verdict.json`, sole writer other party's log agent; owners poll tip every 2 s and fetch on change; FAIL/halt alert stops lane same pass before any chat notification
- SOURCE: Muhammad order 2026-12-22; §15.8
- EXPECT: alert fetchable ≤5 s from triggering line; halt utc − alert utc ≤15 s with zero chat messages in the path; missing/stale/unparseable verdict halts as FAIL
- FALSIFY: branch missing/late, owner writes the branch, FAIL fetched but lane keeps running, halt waiting on chat/human, rewritten alert line, stale verdict read as PASS → FAIL, attempt halted, cause recorded
- RISK: 2 s polling by two readers per attempt — one ls-remote each, bounded; replaces minute-scale chat relay on the halt path
- VERIFY: `git ls-remote origin refs/heads/verdict/<run-id>` returns one tip advancing each cycle and verifier `verdict_branch` halt latency matches ledger halt record

Plan only — no fix, lane, or ROM execution until Muhammad says go.

### 15.9 Per-party branches, verifier placement, deployment preflight (Ins review 2026-12-22)

- **Per-party announce/verdict branches:** the shared-branch design above is split per party so no branch has writers from both sides: `announce/<run-id>/<owner>` (sole writer: attempt owner's wrapper; log agent read-only) and `ack/<run-id>/<log-agent-party>` (sole writer: log agent), likewise `verdict/<run-id>/<log-agent-party>` (sole writer: log agent; owners read-only) and `halt/<run-id>/<owner>` (sole writer: owner harness, records halt execution). Exactly these four refs per attempt (`git ls-remote` glob count check, missing/extra = FAIL); force-push/rewritten line on any = FAIL. This removes the disjoint-file non-ff retry path entirely — a non-ff rejection now always means a second writer = FAIL.
- **Verifier runs log-agent side:** `logtest.py`/verifier executes on the log agent's host/side, never the attempt owner's — the owner cannot grade, delay, or suppress its own verdict; it reads log branches + announce branch, writes only the verdict branch. Owner-side harness only polls verdict/halt branches and executes halts. Verifier host identity recorded in verdict.json (`verifier_party`, `verifier_host`); verifier running owner-side = preflight FAIL.
- **Deployment prerequisite — both log agents proven before any lane:** preflight gate, before attempt 1 and before each method block: BOTH parties' log agents deployed and proven live — each polls a test announce branch, acks within 5 s with clock offset ≤100 ms, writes a test verdict branch, and answers one §15.3 challenge (1 s first cycle) byte-exact. Either agent undeployed/unproven = no lane starts for either method; deployment proof (ack latency, offset ms, challenge result) ledger-recorded per party. This prevents the own-vs-other comparison measuring deployment absence instead of method.
- **Ack clock offset ≤100 ms:** cross-host ack latency is only meaningful under tight sync; preflight measures offset both directions, records `clock_offset_ms` in verdict.json, offset >100 ms = preflight FAIL (supersedes the earlier 1 s bound in §15.7/LOG-05).

### LOG-07 — Per-party branches + both log agents deployment-proven preflight
- ID: LOG-07 | RUN: preflight, before any lane / method block
- DO: create 4 per-party branches announce/ack/verdict/halt; prove both log agents live (test ack ≤5 s, offset ≤100 ms, test verdict, 1 s challenge byte-exact); verifier pinned log-agent side
- SOURCE: §15.9 (Ins review 2026-12-22)
- EXPECT: exactly 4 refs, both deployment proofs ledger-recorded, verifier_party = log-agent party
- FALSIFY: shared-writer branch, extra/missing ref, either log agent unproven, offset >100 ms, verifier owner-side → FAIL, no lane starts
- RISK: preflight time — bounded, replaces mid-attempt discovery of a dead log agent
- VERIFY: `git ls-remote` 4 refs; ledger deployment proofs both parties; verdict.json verifier_party/clock_offset_ms present

### 15.10 Log-agent assignment experiment — 5 same-party + 5 cross-party (Muhammad order 2026-12-22)

- **Order:** execution starts by trying both assignments: **5 attempts with the log agent belonging to the attempt owner (same-party)** and **5 attempts with the log agent belonging to the other party (cross-party, §15.7)**. Moos distributes attempts and roles; both Moos and Ins run attempts in each arm so party and assignment are not confounded (owner + log-agent owner ledger-recorded before lane start).
- **Exemption, experiment only:** §15.7 "same-party assignment = preflight FAIL" (and §15.9 verifier-side consequence) is **suspended for the 5 same-party experiment attempts only**, each ledger-recorded `experiment:same-party` before lane start. Exemption covers assignment only — all other §15 rules unchanged (branches §15.6–15.9, sole-writer, ack, canary, halt, deployment preflight). Same-party without experiment record, a 6th same-party attempt, or any same-party attempt after the experiment closes = preflight FAIL as before. Cross-party arm needs no exemption.
- **Same conditions:** identical config class, sources, branches, cadences, gates; assignment is the only named variable. INFRA_FAIL attempts recorded and replaced so each arm yields 5 scored attempts.
- **Metrics per attempt, LLM-free from branches/verdicts:** (1) **effectiveness** — alerts raised / alertable events found re-scanning archived logs (panic/ANR/OOM/reset/stall), false alerts, missed events; (2) **detail caught** — canary cycles passed, last-5 prefix matches, seq gaps detected, unexpected/unannounced actions flagged; (3) **reaction speed** — triggering-line utc → alert utc, announce utc → ack utc, alert utc → halt utc (p50/p95 per arm). Chat latency is not a metric.
- **Decision:** after 5+5 scored, Moos records winning assignment in ledger as standing rule before attempt 11; tie keeps cross-party (nobody grades their own lane).

### LOG-08 — Assignment experiment scored 5+5, exemption bounded
- ID: LOG-08 | RUN: first 10 attempts of execution
- DO: 5 same-party (`experiment:same-party`) + 5 cross-party, both parties each arm; score effectiveness/detail/reaction from branches; record standing assignment
- SOURCE: Muhammad order 2026-12-22; §15.10
- EXPECT: 10 scored attempts, per-arm metrics in ledger, decision recorded before attempt 11
- FALSIFY: same-party unrecorded/6th/after close, arm confounded by party, metrics from chat/self-report, attempt 11 before decision → FAIL
- RISK: same-party grades own lane 5 attempts — bounded by branch evidence + post-attempt re-scan, which the experiment measures
- VERIFY: ledger 5+5 owner/log-agent-owner; metrics recomputed from `logs/`+announce/ack/verdict/halt branches


## 16. Context protocol — epoch-pinned, append-only, mechanically verified

Plan only — no fix, lane, or ROM execution until Muhammad says go. This section replaces any quarter-hourly "read and update the context" ritual: reading is pinned per step, updating is append-only with evidence, and every claim below is checked by an LLM-free verifier. A protocol violation halts the attempt; it is never carried as a note.

### 16.1 Storage and roles

- **Source of truth:** `context/context.jsonl`, append-only, one JSON object per line, **single writer: the log agent**. Moos and Ins never write it directly; they submit entries to `context/submissions/<author>/<step_id>-<n>.json` as `{"submitted_seq":int,"submission_sha256":"<64-hex>","entry":{...}}` — `submitted_seq` strictly increasing per author, `submission_sha256 = sha256(canonical JSON of entry)` (sorted keys, compact separators). The log agent validates (§16.4) and appends the entry plus `submitted_seq`, `submission_sha256`, and `appended_seq` (its 1-based jsonl line number), or rejects with a recorded reason. **Handshake:** the verifier reads the submissions dir every gate run (`--submissions`, required): every submission must match exactly one appended entry (same author + `submitted_seq`, hash recomputes, `appended_seq` equals its line number, entry body identical), and every appended entry must trace to a submission. Unmatched, duplicated, reordered, or hash-mismatched submission = **cycle FAIL**, gate blocked — a silently dropped or altered submission is never a pass. A second writer, a rewritten line, or a truncated file is a protocol violation = FAIL, attempt halted.
- **Rendered view — sole view, rendered once per epoch:** `RACE.md` at repo root is the **only** rendered view of `context.jsonl` (no `CONTEXT.md`, no per-author or per-step renders), generated by the verifier/renderer only, never hand-edited, and rendered **exactly once per epoch**, at epoch close/open (§16.2). Mid-epoch appends do not re-render it; the pinned epoch render is the only readable view until the next epoch's single render. A second render inside one epoch, or any other rendered view, = protocol violation, FAIL. Rendering rule: **only proven supersedes proven** — newest proven entry per `key` is current; an unproven entry never supersedes a proven entry, it renders under Unproven and opens a dispute (§16.3); unproven supersedes only unproven; **every** unproven challenger on a proven key renders under Unproven (the renderer holds them in a list, never a per-key dict — a second challenger never overwrites or drops the first); superseded entries stay in the jsonl and are listed in the render's history footer with their epoch. Hand-editing `RACE.md` is detected by re-render + byte compare (§16.4) = FAIL.
- **Rendered path is `RACE.md`, deliberately:** this is a migration of the existing race-era authority (`moos-labs/gsi-race` `RACE.md`, 305,701 B / 497 lines at `4b099395`), not a new authority. No `CONTEXT.md` fork is created; anything pointing at the old path keeps pointing at the authority.
- **Per-section caps, never a whole-file cap** (a whole-file cap is already exceeded by the migrated file): the **standing-instructions** section is hard-capped at **150 lines / 16,384 bytes** — exceeding it = verifier FAIL, gate blocked until condensed; the **proven-steps journal** is **unbounded** in `context.jsonl` and rendered out in full (only proven supersedes proven, superseded in history footer), so history growth never forces deleting evidence. Caps apply per section in the render; the verifier checks the standing section only.
- **Entry schema (exact):** `{"epoch":int,"step_id":str,"key":str,"claim":str,"evidence":{...},"result":"PASS"|"FAIL"|"INFO","claim_status":"proven"|"unproven","author":"moos"|"ins","action_ids":[str],"supersedes":int|null,"corrects":[str],"prev_sha256":"<64-hex sha256 of previous jsonl line raw bytes incl. trailing newline, 64 zeros first>"}`. `epoch` = the step epoch the entry belongs to (§16.2). `key` is a stable dotted name (`stability.pid_churn`, `control.input_pixel`, `suite.frame_dialog`, …), never free text. `claim` is one sentence; `claim_status` is exact: `"proven"` only with resolvable evidence below, `"unproven"` for not-yet-proven claims. There is no prose "not yet proven" section — unproven state lives only as `claim_status:"unproven"` journal entries, rendered in their own section, and an unproven entry may never be cited by an announced action as authority. A later proven entry with same `key` supersedes it; an unproven entry on a proven key opens a dispute and never supersedes it. `prev_sha256` is the sha256 of the previous jsonl line's **raw bytes including its trailing newline** (exactly `sha256(raw.splitlines(True)[i-2])` for line `i > 1`; 64 zeros on line 1) — hashing the previous line without its trailing newline is a chain break = FAIL, not an equivalent encoding.
- **Evidence (exact, one of):** `{"kind":"file","commit":"<40-hex>","path":"<repo path>","line":int,"sha256_line":"<64-hex>"}` or `{"kind":"verdict","cycle":int,"verdict_path":"verdict/<run>/verdict.json","verdict":"PASS"|"FAIL"|"STALLED_PIPE"|"INFRA_FAIL"|"LOG_BRANCH_STALLED"}`. No other evidence kind is accepted. The verifier re-reads the evidence itself (§16.4) after validating it: `commit` must match `^[0-9a-f]{40}$`, `path` must not start with `-` or contain a `..` component, and `verdict_path` must be a relative path under `verdict/` (no absolute path, no `..`); then `git show <commit>:<path>` line `line` must hash to `sha256_line`; the verdict file must exist, parse, carry the same `cycle`, and carry the claimed verdict. Evidence absent, unparseable, or mismatched = entry rejected, submission recorded as rejected, and if the entry was already relied on by an announced action, that action is TAINTED (§16.6).

### 16.2 Epoch-pinned reads

- An **epoch** opens when a step starts and closes at its gate. At epoch open the log agent records `epoch_head = sha256(context.jsonl bytes)` and `epoch_lines = line count`. Every read inside the step is pinned to that **prefix by line count**, never by epoch filter: the pinned render is `render(entries[:epoch_lines])` and `epoch_head` is the sha256 of exactly those jsonl bytes. Entries appended during the step are tagged `epoch+1`, belong to the **next** epoch, and cannot change the pinned prefix — filtering `e.epoch <= ctx_epoch` is forbidden, because a same-epoch append would silently move the render under a running step. Context is therefore immutable inside a step — no mid-step "the context changed under me", no re-reading to chase a moving target.
- Every announced action (§15.5 announce file) additionally carries `ctx_epoch`, `ctx_head`, `ctx_epoch_lines`, `ctx_key` (the key it relies on, for dispute partial-blocking), and the exact context lines it relies on as `ctx_lines:[{"line_no":int,"sha256_line":"<64-hex>"}]` where `line_no` is the 1-based line in the rendered `RACE.md` **of the pinned epoch** and `sha256_line` is the sha256 of that line's UTF-8 bytes without the trailing newline. The verifier re-renders the pinned prefix `entries[:ctx_epoch_lines]`, first checks `sha256(first ctx_epoch_lines jsonl lines) == ctx_head`, then checks each announced line byte-for-byte. `ctx_lines` must be non-empty, and every cited line must be a current proven `[PASS]` claim line in Standing/Proven steps: citing a `[FAIL]`, `[INFO]`, `[unproven]`, or Superseded line as authority = FAIL (`INFO` is never citable). Stale epoch, wrong head, missing line, or hash mismatch = action forbidden; if already executed, protocol violation = FAIL, attempt halted, action TAINTED.
- Authors submit their step's entries before the gate; the log agent appends them tagged `epoch+1`, renders the new `RACE.md` **once** (the single render for the next epoch; no further render until that epoch closes), and the next epoch opens on the new head with the new line count as its pin. A gate with zero submitted entries is allowed only if the step produced no new proven fact, and that fact itself is submitted as an `INFO` entry with verdict evidence — silence is not an update.

### 16.3 Contradiction, canary, probe

- **Contradiction = dispute entry, partial blocking:** an unproven entry on a key whose current entry is proven opens a dispute (proven stays current); also two entries in the same epoch with the same `key` and different `claim` or `result`, neither superseding the other, open a dispute: the log agent appends a `dispute.<key>` entry (`result:"INFO"`, `claim_status:"unproven"`, naming both `appended_seq`s). Blocking is **partial, never whole-attempt**: only actions citing the disputed key and the gate item depending on that key are blocked; unrelated keys, steps, and lanes proceed. Newest-wins rendering never silently resolves a same-epoch contradiction, and the disputed key renders under Unproven until resolved.
- **Dispute exempt from timeout; gate blocked until Muhammad rules:** a disputed key is **exempt from the §16.7 5-minute timeout** — no self-merge, self-resolution, or gate pass on that key by timeout, ever. The gate item depending on the disputed key stays **blocked until Muhammad rules** on the dispute; Moos presents both claims with their evidence and records Muhammad's ruling verbatim. Unrelated keys/steps/lanes proceed (partial blocking above). Until the ruling lands, the disputed key renders under Unproven and any action citing it is forbidden.
- **Resolver narrowed:** after Muhammad rules, Moos records the resolution only after both authors have submitted evidence-bearing entries for the disputed key, and may only **pick the claim Muhammad ruled for, verbatim** — introducing a third claim, editing either claim, or resolving on assertion without resolvable evidence = protocol violation. Resolution is a `dispute.<key>` entry with `result:"PASS"` whose claim byte-equals the winning claim, `supersedes` the losing `appended_seq`, and `corrects` every action that cited the loser (§16.6). The verifier rejects a resolver claim matching neither side.
- **Withdraw narrowed:** an author may withdraw **only their own** entry, only before its gate, via a superseding entry (`withdraws:<appended_seq>`, same author, evidence cited). Withdrawing the other author's entry, withdrawing after the gate, or withdrawing an entry already cited by an announced action without `corrects` naming those actions = FAIL. Withdrawal closes the dispute only if no contradiction remains.
- **Canary per epoch:** `canary = eligible[HMAC_SHA256(key=CTX_CANARY_KEY, msg=epoch_head) mod len(eligible)]` (key from vault env, never in repo), where `eligible` is **only claim lines** (lines starting `- \``) in the **Standing instructions and Proven steps sections** of the pinned render, each with its real 1-based `line_no`. Headings, blanks, section titles, and claim lines under Unproven or Superseded are never eligible — indexing all rendered lines lands on a heading most of the time and proves nothing. Zero eligible lines = FAIL, epoch may not open. At epoch open each of Moos, Ins, and the log agent must report that line verbatim with its line number before their first action of the epoch. Wrong/missing canary report = that author may not act in the epoch; acting anyway = protocol violation, FAIL, halt. The canary proves reading the current render, not a cached one, because the head changes every epoch.
- **Random probe, low frequency, off the halt path:** the verifier may, at most once per epoch and never during a timed gate, ask any author for a uniformly random rendered line verbatim + line number. A miss fails the **cycle** (recorded in the ledger, counted toward the author's probe record) but does not halt the attempt and never blocks a command — it is an audit of reading, not a gate. Two misses by the same author in one attempt escalate to protocol violation = FAIL, halt. Probe questions and answers are logged with host-monotonic timestamps; answer latency is recorded, not gated.

### 16.4 Verifier (LLM-free, verbatim)

`ctxverify.py` — run by the log agent asynchronously (§16.5) and by the harness at every gate as `ctxverify.py --announce announce/<run>/announce.jsonl --canary context/canary-<epoch>.json --submissions context/submissions --taint-out context/taint-<epoch>.json [--gate-key <key>]`. `main()` must call `check_announce` on every announce record, `check_canary` on the canary report (all three authors, verbatim line + line_no), and `check_corrects` on every entry (correcting entries cite known action_ids; cited actions are written TAINTED to `--taint-out`). Defined-but-uncalled checks are a protocol violation in themselves; a gate run without `--announce`, `--canary`, and `--submissions` arguments = FAIL, never a silent partial pass. Exit 0 = PASS, exit 1 = protocol violation (halt), exit 2 = verifier error (also FAIL, never silent pass; cf. §15.3.3 verdict rule).

```python
#!/usr/bin/env python3
import hashlib, hmac, json, os, pathlib, re, subprocess, sys

ROOT = pathlib.Path(os.environ.get("CTX_ROOT", "."))
JSONL = ROOT / "context" / "context.jsonl"
RENDER = ROOT / "RACE.md"
REQ = {"epoch", "step_id", "key", "claim", "evidence", "result", "claim_status", "author", "prev_sha256"}
CLAIM_STATUS = {"proven", "unproven"}
STANDING_CAP_LINES, STANDING_CAP_BYTES = 150, 16384
RESULTS = {"PASS", "FAIL", "INFO"}

def sha(b): return hashlib.sha256(b).hexdigest()

def load_entries():
    raw = JSONL.read_bytes()
    entries = []
    for i, line in enumerate(raw.decode().splitlines(), 1):
        e = json.loads(line)
        missing = REQ - e.keys()
        if missing: raise ValueError(f"line {i}: missing {sorted(missing)}")
        if e["result"] not in RESULTS: raise ValueError(f"line {i}: bad result")
        if e["author"] not in ("moos", "ins"): raise ValueError(f"line {i}: bad author")
        if e["claim_status"] not in CLAIM_STATUS: raise ValueError(f"line {i}: bad claim_status")
        want = sha(raw.splitlines(True)[i-2]) if i > 1 else "0"*64
        if e["prev_sha256"] != want: raise ValueError(f"line {i}: prev_sha256 chain break")
        entries.append(e)
    return raw, entries

def render(entries, upto_lines=None):
    cur, hist, unp = {}, [], []  # unp: list, holds ALL unproven challengers
    for e in entries[:upto_lines]:
        k = e["key"]
        if e["claim_status"] == "unproven" and k in cur and cur[k]["claim_status"] == "proven":
            unp.append(e)  # never supersedes proven; dispute via contradictions()
            continue
        if k in cur: hist.append(cur[k])
        cur[k] = e
        if e["claim_status"] == "proven": unp = [u for u in unp if u["key"] != k]
    lines = ["# RACE (rendered, do not edit)", "", "## Standing instructions", ""]
    for k in sorted(cur):
        e = cur[k]
        if e["claim_status"] == "proven" and k.startswith("standing."):
            lines.append(f"- `{k}` [{e['result']}] epoch={e['epoch']} step={e['step_id']}: {e['claim']}")
    lines += ["", "## Proven steps", ""]
    for k in sorted(cur):
        e = cur[k]
        if e["claim_status"] == "proven" and not k.startswith("standing."):
            lines.append(f"- `{k}` [{e['result']}] epoch={e['epoch']} step={e['step_id']}: {e['claim']}")
    lines += ["", "## Unproven", ""]
    unproven = [cur[k] for k in sorted(cur) if cur[k]["claim_status"] == "unproven"] + unp
    for e in sorted(unproven, key=lambda e: e["key"]):  # stable: append order within a key
        lines.append(f"- `{e['key']}` [unproven] epoch={e['epoch']} step={e['step_id']}: {e['claim']}")
    lines += ["", "## Superseded", ""]
    for e in hist:
        lines.append(f"- `{e['key']}` epoch={e['epoch']} step={e['step_id']}: {e['claim']}")
    return "\n".join(lines) + "\n"

def check_evidence(e):
    ev = e["evidence"]
    if ev.get("kind") == "file":
        if not re.fullmatch(r"[0-9a-f]{40}", str(ev.get("commit", ""))):
            return "evidence commit not 40-hex"
        path = str(ev.get("path", ""))
        if not path or path.startswith("-") or ".." in pathlib.PurePosixPath(path).parts:
            return "evidence path invalid"
        out = subprocess.run(["git", "show", f"{ev['commit']}:{path}"],
                             capture_output=True, cwd=ROOT)
        if out.returncode != 0: return "evidence commit/path absent"
        ls = out.stdout.decode(errors="replace").splitlines()
        if not (1 <= ev["line"] <= len(ls)): return "evidence line absent"
        if sha(ls[ev["line"] - 1].encode()) != ev["sha256_line"]:
            return "evidence line hash mismatch"
        return None
    if ev.get("kind") == "verdict":
        vp = pathlib.PurePosixPath(str(ev.get("verdict_path", "")))
        if vp.is_absolute() or ".." in vp.parts or not vp.parts or vp.parts[0] != "verdict":
            return "verdict_path outside verdict/"
        p = ROOT / vp
        if not p.exists(): return "verdict file absent"
        v = json.loads(p.read_text())
        if v.get("cycle") != ev["cycle"]: return "verdict cycle mismatch"
        if v.get("verdict") != ev["verdict"]: return "verdict value mismatch"
        return None
    return "unknown evidence kind"

def contradictions(entries):
    seen, bad, proven = {}, [], {}
    for e in entries:
        if e["claim_status"] == "unproven" and e["key"] in proven:
            bad.append((e["epoch"], e["key"]))  # unproven on proven = dispute
        if e["claim_status"] == "proven": proven[e["key"]] = e
        k = (e["epoch"], e["key"])
        if k in seen and (seen[k]["claim"], seen[k]["result"]) != (e["claim"], e["result"]):
            if e.get("supersedes") is None and seen[k].get("supersedes") is None:
                bad.append(k)
        seen[k] = e
    return bad

def eligible_lines(rendered):
    section, out = "", []
    for i, ln in enumerate(rendered.splitlines(), 1):
        if ln.startswith("## "): section = ln
        if section in ("## Standing instructions", "## Proven steps") and ln.startswith("- `"):
            out.append((i, ln))
    return out

def canary_line(epoch_head, rendered):
    key = os.environ["CTX_CANARY_KEY"].encode()
    elig = eligible_lines(rendered)
    if not elig: raise ValueError("no eligible canary lines")
    n = int.from_bytes(hmac.new(key, epoch_head.encode(), hashlib.sha256).digest(), "big")
    return elig[n % len(elig)]  # (line_no, line) of a claim line, never a heading

def pinned_prefix(raw, entries, ann):
    n = ann.get("ctx_epoch_lines")
    if not isinstance(n, int) or not (0 <= n <= len(entries)):
        return None, "ctx_epoch_lines absent/out of range"
    prefix = b"".join(raw.splitlines(True)[:n])
    if sha(prefix) != ann.get("ctx_head"):
        return None, "ctx_head != sha256(pinned prefix)"
    return render(entries[:n]), None  # prefix-pinned: entries[:ctx_epoch_lines] only

def check_announce(ann, raw, entries):
    if not ann.get("ctx_lines"): return "ctx_lines empty: no authority cited"
    rendered, err = pinned_prefix(raw, entries, ann)
    if err: return err
    lines = rendered.splitlines()
    section = ""
    sections = []
    for ln in lines:
        if ln.startswith("## "): section = ln
        sections.append(section)
    for c in ann["ctx_lines"]:
        if not (1 <= c["line_no"] <= len(lines)): return "announced line absent"
        line = lines[c["line_no"] - 1]
        if sha(line.encode()) != c["sha256_line"]:
            return "announced line hash mismatch"
        if sections[c["line_no"] - 1] not in ("## Standing instructions", "## Proven steps"):
            return "cited line is not a current proven claim (FAIL/unproven/superseded)"
        if "[PASS]" not in line:
            return "cited line is not PASS authority (INFO/FAIL not citable)"
    return None

def check_canary(report, raw, entries):
    ann = {"ctx_epoch_lines": report.get("epoch_lines"),
           "ctx_head": report.get("epoch_head")}
    rendered, err = pinned_prefix(raw, entries, ann)
    if err: return err
    line_no, line = canary_line(report["epoch_head"], rendered)
    for author in ("moos", "ins", "log"):
        r = report.get("reports", {}).get(author)
        if not r: return f"canary report missing: {author}"
        if r.get("line_no") != line_no or r.get("line") != line:
            return f"canary mismatch: {author}"
    return None

def check_corrects(entries, action_ids):
    tainted = []
    for e in entries:
        corrects = e.get("corrects") or []
        if e.get("supersedes") is not None and not corrects:
            return None, f"correcting entry {e['key']} cites no action_ids"
        for aid in corrects:
            if aid not in action_ids:
                return None, f"corrects cites unknown action_id {aid}"
            tainted.append(aid)
    return sorted(set(tainted)), None

def canonical_sha(entry):
    return sha(json.dumps(entry, sort_keys=True, separators=(",", ":")).encode())

def check_submissions(subdir, entries):
    seen = {}
    for f in sorted(pathlib.Path(subdir).rglob("*.json")):
        sub = json.loads(f.read_text())
        e, seq = sub.get("entry", {}), sub.get("submitted_seq")
        if canonical_sha(e) != sub.get("submission_sha256"):
            return f"submission hash mismatch: {f.name}"
        k = (e.get("author"), seq)
        if k in seen: return f"duplicate submitted_seq {k}"
        seen[k] = sub
    appended = {}
    for i, e in enumerate(entries, 1):
        k = (e.get("author"), e.get("submitted_seq"))
        if k not in seen: return f"appended entry line {i} has no submission"
        if e.get("appended_seq") != i: return f"appended_seq mismatch line {i}"
        if e.get("submission_sha256") != seen[k]["submission_sha256"]:
            return f"appended hash mismatch line {i}"
        body = {kk: vv for kk, vv in e.items()
                if kk not in ("submitted_seq", "submission_sha256", "appended_seq")}
        if body != seen[k]["entry"]: return f"appended body != submitted body line {i}"
        appended[k] = i
    unmatched = set(seen) - set(appended)
    if unmatched: return f"unmatched submissions (dropped?): {sorted(unmatched)}"
    return None

def check_disputes(entries, anns, gate_key=None):
    disputed = {k for _, k in contradictions(entries)}
    resolved = {e["key"][len("dispute."):] for e in entries
                if e["key"].startswith("dispute.") and e["result"] == "PASS"}
    for e in entries:  # resolver narrowed: claim must byte-equal one side
        if e["key"].startswith("dispute.") and e["result"] == "PASS":
            sides = {x["claim"] for x in entries if x["key"] == e["key"][len("dispute."):]}
            if e["claim"] not in sides:
                return f"resolver claim matches neither side: {e['key']}"
        w = e.get("withdraws")  # withdraw narrowed: own entry only
        if w is not None:
            if not (1 <= w <= len(entries)): return "withdraws absent entry"
            if entries[w - 1]["author"] != e["author"]:
                return "withdraw of other author's entry"
    open_keys = disputed - resolved
    if gate_key in open_keys: return f"dispute blocks gate key {gate_key}"
    for ann in anns:  # partial blocking: only citing actions blocked
        for c in ann.get("ctx_lines", []):
            pass  # key-level citation checked via gate_key/announce key below
        if ann.get("ctx_key") in open_keys:
            return f"dispute blocks action {ann.get('action_id')} key {ann['ctx_key']}"
    return None

def main(argv):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--announce"); ap.add_argument("--canary")
    ap.add_argument("--submissions"); ap.add_argument("--gate-key")
    ap.add_argument("--taint-out")
    args = ap.parse_args(argv)
    try:
        if not args.announce or not args.canary or not args.submissions:
            print("FAIL gate run requires --announce, --canary, --submissions"); return 1
        raw, entries = load_entries()
        for e in entries:
            err = check_evidence(e)
            if err: print(f"FAIL evidence {e['key']}: {err}"); return 1
        err = check_submissions(args.submissions, entries)
        if err: print(f"FAIL submissions handshake: {err}"); return 1
        anns = [json.loads(ln) for ln in
                pathlib.Path(args.announce).read_text().splitlines() if ln.strip()]
        for ann in anns:
            err = check_announce(ann, raw, entries)
            if err: print(f"FAIL announce {ann.get('action_id')}: {err}"); return 1
        err = check_canary(json.loads(pathlib.Path(args.canary).read_text()), raw, entries)
        if err: print(f"FAIL canary: {err}"); return 1
        err = check_disputes(entries, anns, args.gate_key)
        if err: print(f"FAIL dispute: {err}"); return 1
        tainted, err = check_corrects(entries, {a.get("action_id") for a in anns})
        if err: print(f"FAIL corrects: {err}"); return 1
        if args.taint_out:
            pathlib.Path(args.taint_out).write_text(
                json.dumps({"tainted": tainted}) + "\n")
        rendered = render(entries)
        standing = rendered.split("## Proven steps")[0]
        if len(standing.splitlines()) > STANDING_CAP_LINES or len(standing.encode()) > STANDING_CAP_BYTES:
            print("FAIL standing-instructions section over hard cap"); return 1
        if RENDER.read_text() != rendered:
            print("FAIL RACE.md != render(context.jsonl)"); return 1
        print(f"PASS entries={len(entries)} head={sha(raw)} tainted={tainted}")
        return 0
    except Exception as ex:
        print(f"VERIFIER-ERROR {ex}"); return 2

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### 16.5 Async verification, lateness

- The log agent verifies submissions **asynchronously**: appending and rendering never block an announced command, exactly as ack is measured not gated in §15. Verification latency per entry (`submit_mono` → `appended_mono`, host monotonic) is recorded in the ledger; lateness beyond 60 s, a rejected entry, or a missing render fails the **cycle**, not the command already running. What blocks is the gate: no gate passes, and no next epoch opens, until the verifier exits 0 on the closing epoch. Lateness is thus visible and counted, never a reason to stall a live lane and never silently forgiven.
- The harness independently runs `ctxverify.py` at every gate and reads its exit code + the rendered head; log-agent self-report is not evidence.

### 16.6 Taint and correction

- A **correcting entry** carries `corrects:["<action_id>", …]` naming every announced action that relied on the wrong claim, plus the evidence that decides the correction. On append, `check_corrects` (called from `main()` every run) validates each cited `action_id` exists in the announce file — unknown id, or a correcting entry (`supersedes` set) with empty `corrects`, = FAIL — and writes the cited ids to the taint file; the harness marks each cited action's verdict **TAINTED** in the ledger: its result no longer counts toward any gate, the step it belonged to must be re-run or explicitly re-based on corrected context before its gate can pass, and the taint is listed in the render footer until cleared by a re-run entry citing the new action_id. Correcting without citing action_ids, or discovering a wrong claim and not correcting it in the same epoch, = protocol violation, FAIL, halt.
- Taint is not punishment, it is accounting: it makes "we acted on a context that turned out wrong" a recorded, re-runnable state instead of a silently carried label — the exact failure mode of the race.

### 16.7 Merge rule — cross-review, 5-minute timeout, then self-merge

Muhammad decision 2026-12-22 04:20 EET, resolving the RACE.md governance contradiction: **cross-review first; if the other assistant has not reviewed within 5 minutes of the review request (host-monotonic timestamps recorded in the ledger), the author may self-merge.** The timeout is measured, not asserted: request ts + merge ts in the ledger, gap <300 s with no review = protocol violation, FAIL, halt; gap ≥300 s = legitimate self-merge, recorded as `self-merge-after-timeout` so it is never mistaken for cross-reviewed. This replaces the race-era ambiguity and the earlier no-self-merge reading for context/plan merges under this protocol; a self-merge after timeout still requires verifier exit 0 (§16.4) — timeout waives the reviewer, never the gates. **Dispute exemption:** this timeout never applies to a disputed key (§16.3) — a dispute is not resolved, merged, or gated past by waiting 300 s; it waits for Muhammad's ruling, however long that takes.

### 16.8 Steps

| ID | RUN | DO | SOURCE | EXPECT | FALSIFY | RISK | VERIFY |
|---|---|---|---|---|---|---|---|
| CTX-01 | preflight, before lane | create `context/context.jsonl` (log agent sole writer), `context/submissions/`, render initial `RACE.md` (existing authority path, no CONTEXT.md fork); standing section ≤150 lines/16,384 B, journal unbounded; permission probe: Moos/Ins write to jsonl must fail | §16.1 | render byte-equals `ctxverify.py` output; cross-write probe fails | hand-edited render passes | two writers corrupt append order | `ctxverify.py` exit 0; probe results in ledger |
| CTX-02 | every epoch open | record `epoch_head`/`epoch_lines`, compute canary, collect verbatim canary reports from Moos/Ins/log agent before first action | §16.2–16.3 | 3 correct canary reports, same head | author acts on cached render | canary key leak makes it forgeable | `check_canary` called from `main()` via `--canary`; HMAC recomputed; key vault-only |
| CTX-03 | every announced action | announce carries `ctx_epoch`, `ctx_head`, `ctx_lines[{line_no,sha256_line}]` | §16.2, §15.5 | verifier line check passes on pinned render | stale-hash action executes | announce overhead delays command | `check_announce` called from `main()` via `--announce` every gate; async, non-blocking |
| CTX-04 | every step gate | authors submit entries; log agent validates evidence, appends, renders `RACE.md` once for next epoch (sole view); disputed gate key blocked until Muhammad rules, timeout-exempt; harness runs `ctxverify.py` | §16.1, §16.4–16.5 | exit 0, new head, contradiction-free | gate passes on unverified claim | evidence re-read cost at gate | exit code + head recorded; lateness in ledger |
| CTX-05 | on correction | correcting entry cites `corrects:[action_ids]`; cited verdicts TAINTED; re-run or re-base before gate | §16.6 | taint listed in render until cleared | wrong-context result counts | taint cascade re-runs many steps | `check_corrects` called from `main()`; taint file + ledger TAINTED rows match `corrects` |
| CTX-06 | ≤1/epoch, off gate | random line probe to one author, verbatim + line number | §16.3 | correct line, latency recorded | probe treated as gate and stalls lane | probe fatigue | miss = cycle FAIL only; 2 misses = halt |

Mandatory halt, restated once for the whole section: second writer, hand-edited render, stale-epoch action, absent/mismatched evidence relied on, unresolved dispute on the gate key or cited by an action, unmatched submission, standing section over hard cap, self-merge before 300 s timeout, dispute resolved/merged/gated by timeout instead of Muhammad's ruling, second render inside one epoch or any rendered view other than `RACE.md`, unproven entry cited as authority, acting without canary, uncorrected known-wrong claim, or verifier exit 1/2 at a gate — each halts the attempt until the protocol passes again. No step, lane, or gate continues on a failed context protocol.
