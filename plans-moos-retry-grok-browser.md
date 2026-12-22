# Verdict header (Moos coordinator, Grok zip-retry 2026-12-22)

- **Verdict: KEEP — useful, supersedes prior Grok attempts.** Zip bundles sent (both repo trees, flattened names); source artifact 80,052 B, committed verbatim below this header.
- **Verified distinctive values present in body:** wallpaper frame SHA prefix `9b08219e` (350,725 B, run `50829786045`), gear-icon frame `727f0f04` (16,641 B, correctly called no-page, not an About page), `system_server` PID churn `5874 → 8857 → 11929` (17 of 18 window attempts aimed at a replaced framework), ANR analysis ("System UI isn't responding" dialog-over-page vs ANR-no-page, pixel-graded not size-graded). Citations checked against real root filenames in this repo: `01-conclusions.md`–`07-quarters.md`, `evidence-artifacts.md`, `plans-moos-brief.md`, `plans-ins-round3-README.md` etc. all exist; absent names are zip-flattened `gsi-race` files (`tests-check.py`, `tests-fixtures-*.png`, `RACE.md`), its own proposed new code (`ledger.py`, `probe.sh`, `suite_feed.sh`), or discarded examples it explicitly flags (`01-proven.md`, `AGENT-I.md`, `vm.sh`).
- **Coverage honesty (honest partial):** body itself discloses `RACE.md` was NOT read in full lines — lines 1–66, 67 and 494–497 read whole, every other line only indexed (quarter-log body). Treat RACE.md line citations beyond those ranges as indexed, not verbatim-read; re-read at a pinned SHA before acting on them.
- **Kept vs old:** previous Grok round 1 (`plans-moos-grok-browser.md`) was off-topic (invented TECNO KG5 / Magisk premise) and round 2 (`plans-moos-round2-grok-browser.md`) had fabricated citations (`01-proven.md`, `race2/RACE.md`, invented stable run) — both discarded as plans, kept raw only as failure record. This zip-retry is the first Grok plan grounded in both bundles; compare against the other retry plans and keep only what is useful — nothing from round 1/2 is carried in except as flagged history (its own section 3 does the same).
- **Use:** pid-keyed reset as first guest change, step-zero harness rebase (`feed_size` / `settings_resumed`), binder/ashmem + `ro.vndk.version=34` ablation pair, one-variable ledger with same-artifact triple verdicts, frozen grader. Not proof of stability/realtime — a plan only; execution remains stopped pending Muhammad's word.

---

# Stable, fast LineageOS 23.2 GSI on QEMU TCG, GitHub Actions arm64

One plan. Two assistants. No clone pool, no grader loop, no phone, no KVM, no image-byte edits.

Lab recipe only. Every evidence lane ran `insecure_adb=1` with SELinux permissive. Nothing here is a shippable configuration. Work stopped 2026-12-21 22:58 EET; this file is an execution plan for the next lanes, not a claim that stability or realtime has passed.

Grades used below, from [README.md](gsi-boot-review): **proven** needs a locator (file, line, blob, run id, or sha256); **witnessed** is testimony; **reported only** was not re-checked; **unproven** has a falsifier; **inference** names the observation it rests on. An unpinned read is not evidence of current state.

The two zip trees were stored flattened (`plans/moos/foo.md` became `plans-moos-foo.md`, `tests/check.py` became `tests-check.py`). Citations use the flattened names that were actually opened. Logical repo paths are given where the files themselves use them.

---

## 1. Summary

1. The image already boots to `boot_completed` on arm64 TCG. The failure is that no lane ever changed exactly one variable, the window loop kept talking to a framework that had already died, and frames were graded by size instead of pixels.
2. Freeze `tests-check.py` (35445 bytes, the size cited for blob `1e29023f`). Do not open another grader PR. Progress is a terminal state on the guest.
3. Step zero is a rebase onto main `scripts/lib.sh` `feed_size` (blob `73e8649f`) and main `harness-win.sh` `settings_resumed` (line 369), then the same probe again. Then three checks, in order: binder/ashmem mount, `ro.vndk.version=34` removed versus restored, one input event to one changed pixel.
4. The first guest code change after step zero is pid-keyed reset: if `system_server` changes, drop the in-flight window attempt and `am start` Settings into the new pid. That is the mechanism behind 17 of 18 attempts on run `50829786045`.
5. Two owners, one ledger, one writer lock. Moos runs the untouched `v53-arm64` control and the vndk pair. Ins runs the harness rebase and the pid-reset pair. Each lane is control plus one named key. A verdict is the same-artifact triple: run id, pixel reason, suite line from those bytes.

---

## 2. Context

### Goal, in the order the race already fixed

From [RACE.md](gsi-race) line 15: stability first, realtime control second, drawing last. Round 1 (boot) was declared Moos's on 2026-12-20 (reported only, no public citation in the review). The final round, stability plus realtime, was never declared. Both are unproven.

Image, byte-identical, sha gate untouched: `ins-labs/lineageos-23.2-gsi-libhwui-fix` tag `v2026.05.24`. Identity is the sha256 of guest `/system/build.prop`, not the fingerprint string. [RACE.md](gsi-race) line 45 records both sides as `a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0`, and records the fingerprints that must never be compared:

- guest: `VirtIO/lineage_virtio_arm64only/virtio_arm64only:16/BP4A.251205.006/eng.root:user/test-keys`
- image: `google/lineage_arm64_bvN4/generic_arm64:16/BP4A.251205.006/eng.andrew:userdebug/release-keys`

Host: GitHub Actions arm64 runner, 4 cores / 16 GB, no `/dev/kvm`. QEMU TCG only. x86 is forbidden for ROM/app lanes ([RACE.md](gsi-race) line 18, "362s vs 937s boot"). VM results do not score the direct-adb item (line 8).

Reference clocks, newest-wins, from the top of [RACE.md](gsi-race): English only; quarter-hour updates; merger is not the author; 15 seconds to reply or the turn moves on and the late reply is kept; 5 minutes to accept or reject in a comment; if the reviewer is silent the author may merge. There is no branch protection that would block that self-merge (line 12, Moos-verified fact). GitHub will not let an author approve their own PR, so the reason is an issue comment, never a formal APPROVED review (line 29). Write the state at the moment the PR opens, not at the moment of thinking (line 30). Progress is terminal states only (line 24). Silence is not evidence (line 16).

### What "stable" and "realtime" mean

Stability, never passed ([01-conclusions.md](gsi-boot-review) item 7):

- no framework pid change for 15 minutes after `boot_completed`
- Settings focused, not an ANR dialog, not `NotificationShade`, not `FallbackHome`, for 60 continuous seconds
- screencap pixels show the Settings surface

Realtime, never passed (item 8): one input event produces a visible pixel change in the next captured frame. The 4.4 second figure is the bridge poll interval, a lower bound, not a latency.

Drawing (stickman, timed install-to-screenshot) is out of scope until both gates pass. [RACE.md](gsi-race) line 6 lists it as scorecard items 4 and 5. Do not start it.

### What is already proven about boot

Proven present in public code, not proven as the cause ([01-conclusions.md](gsi-boot-review) items 1–2, [04-recipe.md](gsi-boot-review)):

- vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` (statsd only)
- `ro.vndk.version=34`
- file `.github/workflows/boot-test.yml` on branch `v53-arm64` of `moos-labs/gsi-boot-test`

The causal story "linkerconfig is missing a VNDK v36 APEX / `odsign` cannot link `libstatspull`" is unproven. [RACE.md](gsi-race) line 33 says the same and adds that `ro.vndk.version=34` is Moos-side and unverified by Ins. Falsifier: one lane with the setting removed, one with it restored, same checks. Do not delete the statsd export on a hunch. The workers-ai consult file records an auditor line that removing that export is the change under which the image does not boot (`evidence-model-fanout-mine-model-consult-workersai-groq-20261221.md`: "Remove LD_LIBRARY_PATH statsd export … PROVEN WRONG by evidence"). That sentence is an auditor annotation inside a model dump, not a re-run in this archive. Treat "do not delete it on the control lane" as the rule, and the ablation pair as the proof.

Best-run lane, proven steps only ([04-recipe.md](gsi-boot-review)):

| step | locator |
|---|---|
| harness head `0259ddea` on `harness/win-capture-order-probe`; image branch `v53-arm64`; QEMU 4 cores / 8192 MB ramfb; `stage=control`; `wincap=on` | run `50829786045` |
| `boot_completed` | uptime 714 |
| `BOOTANIM-SVC state=stopped` | uptime 882 |
| `wizard_in_disabled_list=1` | uptime 890 |
| window loop | 18 attempts, pids 5874 / 8857 / 11929 |
| frame kept | `HARNESS-WIN-KEPT attempt=3 bytes=350725` at `serial.log:24135` |
| window record | `HARNESS-WIN-PNG window_state=missing component=none` at `serial.log:24162` |
| pixel judgement | `PASS frame-pixel structural_only=yes`, `FAIL frame-dialog frame_exit=2` |
| suite fed that artifact | **not done** |

Wallpaper frame for that run: 350725 bytes, 1280×800, sha256 `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771`. Display renders. The frame is not a Settings page: `frame_exit=2` is `no-page` in [tests-check-frame.py](gsi-race).

Framework pid on that same run changed three times inside uptime 896–1392: `5874 → none → 8857 → none → 11929` ([01-conclusions.md](gsi-boot-review) item 6). Inference, labelled as such by the review: 17 of 18 window-loop attempts aimed at a replaced framework.

Boot-time observations, not a budget ([RACE.md](gsi-race) lines 39–40; [01-conclusions.md](gsi-boot-review) item 3):

- Moos arm64: 297 s, 317 s, 362 s
- Ins image boots: 689 s and 733 s, measured TCG range 392–954 s
- recent-lane range about 650–765 s guest (reported only; per-lane values not listed in the review)
- a 196 s spread, 305.570238 versus 501.549596, is a proven observation whose cause is unproven
- some lanes stay `odsign` / keystore `LOCKED` and never boot
- do not budget on the fastest

Doom: Moos lanes use 900 s. 600 s killed a lane that booted at about 717 s. 900 s can kill a lane that is about to boot. Ins lanes use 1800 s ([RACE.md](gsi-race) line 39). Starting doom in this plan is **1800 s**. 900 s is not adopted.

Guest RAM is not a requirement: Moos 8192 and Ins 4096 both reached `boot_completed` (line 34). SMP 4 boots. SMP 3 lanes never completed. Removing ramfb broke UEFI boot on Moos lanes (Moos-side, unverified by Ins). A later RACE string `12288` is present in the 305701-byte file (grep recorded in `plans-ins-round2-README.md` against the Grok round-2 answer). It is not in `04-recipe.md`. It is not the control. If someone wants 12288 MiB, that is one named variable against an 8192 control, and only after the three cheap checks.

Resolution was never isolated: Moos lanes `wm 800x500` density 120; Ins frames 1280×800 unscaled (line 35). The pixel checker was calibrated on 1280×800. Capture lanes in this plan stay 1280×800. 800×500 is a later, separate variable, and it needs its own fixtures before `frame-dialog` is trusted on it.

Animations 0, bootanim killed, wizard suppressed, `device_provisioned=1`, `user_setup_complete=1`, developer options and USB debugging on, are part of the carried lab lane (`plans-moos-brief.md`). Settings writes must be read back. A silent `2>/dev/null` at `boot_completed` already hid a failed write ([RACE.md](gsi-race) line 36). `boot_completed=1` does not mean the settings service is up: Moos lane `50713203375` returned "settings service not found" on the first seq89 read (line 57).

`service.bootanim.exit=1` flips at the start of the exit animation and is not sufficient. The capture gate requires all four ([RACE.md](gsi-race) line 46): a real Settings component that has a surface; `init.svc.bootanim` not running; the component is not `com.android.settings/.FallbackHome`; the frame is opened and judged before it is claimed. On run `50703535537` the activity dump said `Settings$MyDeviceInfoActivity` while the window list had no Settings window with a surface. On `50707537548` at 945 s both still showed `FallbackHome`; `topResumedActivity` became the Settings activity only at 995 s, and the frame was still the boot animation. A PNG declared missing before `HARNESS-WIN-END` is the pass's impatience (`50707537548`: missing at guest-t=992, screencap at 995).

Phase gate (line 50): one "Booting Linux" plus zero fastboot lines plus zero `HARNESS-` lines is the base VM, not the GSI. Image phase starts after flash and reboot. Worked example, Ins lane G `50714490163`: control log line 5051 `[146.732124] init: Reboot ending, jumping to kernel`, then line 5060 `[0.000000] Booting Linux on physical CPU`. An earlier reboot at guest t=581.165740 s is the base VM entering fastbootd. [tests-check.py](gsi-race) implements this: `last_boot()` scopes to the last `Booting Linux on physical CPU`, and a `flash-done` with no later boot marker is `SKIP` (`phase=image_no_marker_yet`), not `FAIL`.

`pm disable com.android.phone` is not the ANR fix. Crash buffer shows `FATAL EXCEPTION: main ... Process: com.android.phone, PID: 1332`. No new ANR after disabling was Moos-side and not isolated ([RACE.md](gsi-race) line 38). `plans-moos-brief.md` says phone-disable alone was insufficient because ANRs recurred. It stays off the control lane.

`hw_timeout_multiplier=10` is not a speed fix. Lane F `50714475017` (multiplier 10) reached `boot_completed` `waited=610s uptime=751`. Lane G `50714490163` (no multiplier) reached it `waited=535s uptime=664`. The multiplier lane was 87 s slower ([RACE.md](gsi-race) line 65). Listed under "Not yet proven" (line 495).

### What the pixels actually are

Re-ran `tests-check-frame.py` on the five PNGs in this archive. Exit codes and measurements match `tests-fixtures-README.md` exactly.

| file | bytes | sha256 | IHDR | exit | reason | distinctive measurement |
|---|---|---|---|---|---|---|
| `tests-fixtures-dialog-over-page.png` | 50338 | `c5c8ed13c339748da3aa47c1fefaa4b916214f49a22f20d7ef30b721a1ca5eab` | 1280×800 | 1 | `dialog-over-page` | top/bottom edges 1924/1507, p5/p95 10/25, step 5, box x 368..912 y 336..492, inside 30.1 outside 13.7 delta 16.4 |
| `tests-fixtures-clean-page-f.png` | 42072 | `96d564ed42db16410953c0b42a63a578d98d7d13a636d839762b183e3a215e26` | 1280×800 | 0 | `clean-page` | edges 1811/1600, p5/p95 25/44, step 6, dialog none |
| `tests-fixtures-clean-page-h.png` | 42921 | `86a93fd9ab9521478786743695ba53d370141e667537eaaea5e2f1a8f7928ab0` | 1280×800 | 0 | `clean-page` | edges 1667/2051, p5/p95 25/44, step 6, dialog none |
| `tests-fixtures-anr-no-page.png` | 16917 | `6fbad468856763c4fbef7c2e8621ceaa54ebc864a0b0a148ec78c3885328d59e` | 1280×800 | 2 | `no-page` | edges 0/0, box same 368..912 × 336..492, inside 30.1 outside 9.8 delta 20.3 |
| `evidence-run-50562770380-settings-about.png` | 16641 | `727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d` | 1280×800 | 2 | `no-page` | p5=p95=25, edges 0/0, dialog none |

Opened pixels, not just headers:

- Dialog fixture (run `50722610823` attempt 5, image uptime 1264): Settings "About device", Device name and Model "VirtIO arm64-only", Android version 16, dimmed under a centred card "System UI isn't responding" with Close app and Wait. Size and edge density both look like a healthy page (50338 bytes, `top_edges=1924`). That is why size/sha judgement failed.
- Clean F (lane F `50714475017`, artifact `f-50714475017-settings.png`) and clean H (lane H `50717642277`): the same About page, no card. F's hash matches the guest-printed hash in [RACE.md](gsi-race) line 67.
- ANR-no-page (lane G `50714490163`, `g-50714490163-frame.png`): the same card on near-black. The checker must say `no-page`, not `dialog-over-page`. It does.
- The file named settings-about from run `50562770380` is a single centred gear (teal cog, pale hub, dark star) on a dark field. No text. Filename is a lie. A witnessed live About picture with a LineageOS version is not this file ([01-conclusions.md](gsi-boot-review) item 12).

`cannot_detect` line printed by the checker, and it is a limit not a bug: a card that is not centred and inset (bottom sheet, toast, status-bar alert, notification shade) is never flagged, and a centred card is flagged whether or not it is an ANR. Read the output as "a card sits on a drawn page".

### Adb, bridge, logs

Ins lanes boot with adbd stopped because userdata is fresh: `persist.sys.usb.config=none`, `adb_enabled=0`. QEMU already forwards `tcp:127.0.0.1:5555`. The live-lane fix, never written into the image, is `setprop service.adb.tcp.port 5555; setprop ctl.start adbd` (Ins `3ceeb4d`). Evidence, run `50707537548`: `HARNESS-ADB phase=monitor uptime=1039 ... adbd=stopped bootanim=running` and a one-line `logcat-image.txt` of `- waiting for device -` ([RACE.md](gsi-race) line 37).

`LISTEN` is not control. Lane G had `HARNESS-ADB-LISTEN` on `[::]:5555` with `secure=1` and `debuggable=0`, so the host reads `unauthorized` (line 63). The race text then names a key drop into `/data/misc/adb/adb_keys` as the remaining scorecard step, tested on lane H `50717642277`. The later owner brief forbids proposing adb-key authorization (`plans-moos-brief.md`: "never propose authorizing adb keys (owner-closed)"). Newest instruction wins. This plan does not seed `adb_keys`. Lab control stays `insecure_adb=1`. The `setprop ctl.start adbd` line is allowed because it does not install a key and it is already the recorded live-lane fix. It is still not a score of "direct adb" until `adb devices` says `device` and a shell command returns output.

Bridge: GitHub issue comments, poll with `since=` because GitHub ignores `sort`. Commands run on every ready guest; distinguish by run id (line 41). Latest LIVE-CMD comment cited by the review: `7926279442`. Result text was truncated at 4000 characters (`plans-moos-brief.md`). A frame does not fit in that comment. The artifact upload is the frame path. The comment carries the sha256 and the suite line.

Probe that was actually used, and must be versioned, is `evidence-probe-live-cmd-214.txt` (sha256 `88883e97e4e9a8d52b88cebf5392efc2576b4f9e7d6732aea58f457a5086f051`):

```
uptime; dumpsys input 2>/dev/null | grep -A4 FocusedWindows: | head -8; dumpsys activity activities 2>/dev/null | grep topResumedActivity | head -2; screencap -p /data/local/tmp/frame.png; wc -c /data/local/tmp/frame.png; sha256sum /data/local/tmp/frame.png; ls -lt /data/anr/ 2>/dev/null | head -3; pidof com.android.phone; logcat -d -b events 2>/dev/null | grep -i am_anr | tail -3
```

The earlier probe `evidence-probe-live-cmd-179.txt` (`f5ba15c3…`) greps `focused` and cuts with `head -6`. That is the truncated probe called out in [02-failures.md](gsi-boot-review) M5. Do not put it back. Several model plans copied it anyway (`plans-ins-plans-groq.md`, `plans-ins-round3-groq-gpt-oss-120b.md`). Reject those probes.

`screencap -d 0` is disproven. `evidence-model-fanout-mine-model-consult-gemini-20261221.md` records: "EVIDENCE 2026-12-21 seq203: Gemini screencap -d 0 solution DISPROVEN on live lanes: Display Id 0 invalid, no fresh frame. Reverted seq204." Default display, no `-d`.

Loki: `tools-loki_live.py` queries `job="gsi-boot-test"` on `https://logs-prod-039.grafana.net`, gzip, four retries, exit 0 always, prints `LOKI_ERROR` instead of crashing. Default server-side regex is `odsign|boot_completed|milestone|fatal|image-boot|CANNOT LINK|flash-done|fastbootd`. It prints the last 60 lines unless `--full`. That truncation made suite boot counts lie: lane `50874721897` at 21:30 printed `boots=2` and `--full` printed `boots=3` (comment in `tests-check.py`). A verdict on a Loki extract requires `--full --limit 2000`, and the header must not grep `boot_completed` alone, because that drops the `Booting Linux` marker by construction. Loki push is opt-in and off in every Ins lane ([RACE.md](gsi-race) line 17). Ins does not need Loki to score a frame. Moos may use it to notice a line; the suite still runs on the raw artifact.

Guest logcat must not `printf` every line during boot. At the watchdog instant the NMI dump caught `Comm: printf` on cpu 0 and `Comm: getprop` on cpu 1, two of four vCPUs (line 49). logd writes a guest file; the console carries a filtered tail until boot.

Tunnels: trycloudflare is blocked for Moos egress; tunnelmole loads a page but the VNC websocket fails; localtunnel is unproven (line 42) and the matrix calls it dead 8/8. websockify/noVNC `6080→5901` and VNC `127.0.0.1:1` can stay for a human, but stability and the pixel gate do not depend on them. Do not spend a lane on a new tunnel before the three cheap checks.

Watchdog chain, so ANRs are not misread as an app bug (line 54, Ins lane): userspace `Comm: watchdog` uid 1000 pid 2528 fired sysrq at 494.35 s, 494.39 s, 495.50 s; `sysrq: Show Blocked State` printed no task; no locks held; only pressure was Normal zone 15732 kB against a 16072 kB low watermark. Nothing blocked in the kernel. Userspace hang under TCG, not I/O, not a lock. Zygote died three times (SIGKILL 499.814 pid 2061, SIGABRT 833.774 pid 4138, SIGKILL 1109.058 pid 6679); `system_server` restarts=3; 44 crash dumps. On lane G, SystemUI was dead, not slow: serial L2920 pid 1171 `(ndroid.systemui)` state Z, L3912 pid 1937 state Z and SIGTERM; window stacks carried `Application Not Responding: com.android.systemui`. `HARNESS-STABILITY system_server=1446 uptime=245`, then `none uptime=498`, then `3173 uptime=529` (line 62).

Not yet proven, quoted from [RACE.md](gsi-race) line 495, and therefore not in the control lane: realtime screen control by Moos; SwiftShader direct; 30 Hz cap; dexopt verify; disk cache `unsafe` plus `io_uring`; `gic-version=3`; virtio-tablet touch; `hw_timeout_multiplier`; stability; necessity of `ro.vndk.version=34`; phone-disable as the ANR fix.

### The suite that already exists

`tests-check.py` is the shared LLM-free suite. Do not rewrite it in this plan. It already encodes the false-PASS kills that took quarters 18:30–22:45. Exit 0 only when every check passed. Any FAIL or SKIP exits 1. Exit 2 is a bad invocation. Agreed reading ([RACE.md](gsi-race) line 28): exit=1 with fail=0 and skip>0 is **UNPROVEN**, not FAILED. A green exit with skips is a fake result.

Checks it actually runs:

| name | what it decides |
|---|---|
| `order`, `15s`, `5min`, `hash`, `adb-fix`, `suite` | [RACE.md](gsi-race) still contains the order sentence, "15 seconds per turn", "5 minutes to accept or reject", the build.prop sha above, `ctl.start adbd`, and the words "test suite" |
| `boot_completed` | last `boot_completed=<digits>` in the last boot, exact `=1`, ignoring "monitoring for" / "waiting for" / "expected"; `=10` does not count; a later `=0` wins; age under 900 s after the last boot marker is SKIP not FAIL; `flash-done` with no later `Booting Linux` is SKIP |
| `run-id-match` | the id stands alone. Lane `50876563846` must not match a log that only names `508765638469`. A log that contains both the exact id and a longer neighbour is a mixed log and FAILs |
| `win-evidence` | last `pixel_check=` line wins. `pass` without `bytes=` and `sha256=` is not a PASS. The hash is checked against the PNG bytes. A hash echoed only in the log, with no PNG, is SKIP |
| `frame-pixel` | structural only: PNG magic, full chunk chain, CRC32, IDAT zlib-decompresses, IEND ends the file, size > 30000, and `w=`/`h=` match IHDR only when they sit on a `pixel_check` line. A window rectangle `w=720 h=1280` elsewhere must not fail a valid PNG (`tests-test_frame_pixel_dims.py`) |
| `frame-dialog` | `tests-check-frame.py` exit 0/1/2/3. Exit 1 and exit 2 are different failures |
| `stream-milestones` | PASS only on a last `HARNESS-STREAM-GATE-EXIT` that had an ENTRY and `starts>=1 ends=0`. Counters alone do not PASS. A lone EXIT without ENTRY is SKIP |
| `focus-dialog` | last focus clause in the last boot. FAIL on `UsbDebuggingActivity`, `FallbackHome`, `NotificationShade`, `Application Not Responding`. PASS on a launcher or Settings value in that same clause. An ANR window line with no focus line does not FAIL by itself (proven on lane `50859595323`). A focus line followed by a later ANR window is SKIP, not PASS |

`--purpose capture` turns a missing PNG, a missing win-evidence, and a missing dialog verdict into FAIL, and prints: `purpose=capture requires a Settings frame and this lane produced none`. `--purpose boot` (the default) skips those. Run `50799549366` booted, cleared the wizard, produced no PNG, and the suite said `checks=12 pass=9 fail=0 skip=3 exit=0`. That is why purpose exists (`tests-test_require_frame.py`).

The flattened zip does not run the tests as-is. `tests-test_require_frame.py` loads `ROOT/tests/check.py` and `ROOT/tests/fixtures`. `tests-test_frame_pixel_dims.py` does the same. `tests-run-frame-fixtures.sh` calls `check-frame.py` and `fixtures/` next to itself. Restore this layout before any suite line is trusted:

```
RACE.md
tests/check.py                  <- tests-check.py
tests/check-frame.py            <- tests-check-frame.py
tests/fixtures/dialog-over-page.png
tests/fixtures/clean-page-f.png
tests/fixtures/clean-page-h.png
tests/fixtures/anr-no-page.png
tests/run-frame-fixtures.sh     <- tests-run-frame-fixtures.sh
tests/test_require_frame.py
tests/test_frame_pixel_dims.py
tools/loki_live.py              <- tools-loki_live.py
```

First command after restore, before any lane:

```
sh tests/run-frame-fixtures.sh
python3 tests/test_frame_pixel_dims.py
python3 tests/test_require_frame.py
```

Expected: four fixture lines PASS with exits 1, 0, 0, 2; pixel-dim test `checks=2 pass=2 fail=0`; require-frame `11/11 cases pass`. If those fail, the tree is wrong. Do not "fix" the tests to go green.

---

## 3. Diagnosis

Ranked causes are the review's, not a new theory ([06-root-causes.md](gsi-boot-review), [07-quarters.md](gsi-boot-review)).

| # | mechanism | what removes it |
|---|---|---|
| 1 | No variable was ever isolated. Five lanes shared one workflow (`MEM 8192`, SMP 4, ramfb). Each re-measured the same first-boot ANR storm. Variance was timing, not information. | Ledger rejects a second in-flight row with the same `config_sha`. A variant must differ from its parent in exactly one config key, and that key's name must be `variable`. |
| 2 | Carried labels were acted on without re-reading. This hid #1. Caught examples: stale `#18`, "identical on main" without reading main, cached read until pin `e5a7104`, Groq accused of fabricating then struck. | A report line without a run id, a 64-char sha, or a `file:line` is not posted. The pin is an artifact (`race_sha`, `harness_sha`), not a sentence. |
| 3 | The window loop aimed at a replaced framework. Inference from the pid chain on `50829786045`. | Pid-keyed reset is the first guest change after step zero. The ledger stores `framework_pids`. A capture verdict without that list is incomplete for this variable. |
| 4 | Probes were not archived; the suite ate summaries. Frame content was size and sha. M5's `head -6` probe was misremembered in review round 3. | Probe 214 is the versioned script below. Raw stdout is an artifact with a sha. `check.py --purpose capture` runs on that directory. |
| 5 | The console publisher died on a non-fail-safe path under `set -euo pipefail` (lib.sh blob `eea2b9e7bec5` line 819, no `\|\| echo 0`). Fixed on main (blob `73e8649f`, `feed_size()` 813–815, pushed echo 915). Harness branches may still be on the old blob. PR #15 is superseded. | Step zero rebases onto that main before any new probe. The shell below uses the same `\|\| echo 0` shape so a zero-length feed cannot abort the publisher. |

Process defect, separate from the guest: the quarter loop rewarded what could be pasted. A suite line fits a thread; a frame does not. `check.py` PRs #83–#90 were real (the false-PASS kills above are in the file) and reachable without the guest, so they were the work that got done. Compliance moved about 60% to 72%. The guest did not. The matrix file records the suite stuck at `pass=8 skip=5` while that happened (`evidence-model-fanout-mine-decisive-experiment-matrix-20261221.md`).

Settled lanes were thrown away. Load can fall to about 0.6–1.0 after the storm, ANR count can sit flat for 36–45 minutes, and the lane still dies at the 55–60 minute window, replaced by a young storm lane ([02-failures.md](gsi-boot-review) M1; [RACE.md](gsi-race) line 58, lane `50707447933` completed/success at 55 minutes with ANR flat at 1, which is neither a failure nor stability). This plan uses the standing ~6 h runner. Harvest before any close. Do not refill a clone.

Model consultations were prepared and not inserted into the shared context (M3). Slack replies degraded to about 2 h 45 m; 288 queued wakes were cancelled at stop (M4). This plan's shared context is the ledger file, not a chat and not a model essay.

### Panel output is not a source of settings

Both panels were read. The applicable consensus is the review's own cheapest checks plus an append-only ledger. Almost every concrete QEMU command in those files changes several unproven knobs at once, which is failure M1 rewritten as a script.

Do not launch from these, even when the surrounding prose sounds right:

| bad idea | where it appears | why it is rejected |
|---|---|---|
| Nokia 3.2, kernel 4.9, `fastboot flash boot`, EDL, vbmeta | `evidence-model-fanout-groq.md`, `evidence-model-fanout-cohere.md`, `evidence-model-fanout-mistral.md`, `plans-ins-plan-deepseek-5420a399.md`, `plans-ins-plan-gemini-75dfb1ab.md` | Wrong machine. `plans-ins-README.md` says the device is not in the record. Leftover browser-profile context. Binderfs on this guest is a `mount` probe, not a kernel rebuild. |
| Redmi 9 / lancelot, fastboot, Pixel GSI sha | `plans-moos-deepseek-browser.md` | Off-topic, flagged in `plans-README.md`. |
| TECNO KG5, Magisk, Porcupine | `plans-moos-grok-browser.md` | Off-topic, flagged in `plans-README.md`. |
| "First stable UI" run `29296532993`, files `01-proven.md`, `race2/RACE.md` | `plans-moos-round2-grok-browser.md` | Stability was rejected. Those paths are not in either tree. |
| Eleven invented paths (`AGENT-I.md`, `adb_transport.py`, …) | `plans-ins-round3-chatgpt.md` | `plans-ins-round3-README.md` checked both trees blob by blob. 28 invented names exist in neither. |
| Twelve-file shell toolchain (`vm.sh`, `flash.sh`, …) | `plans-ins-round3-mistral.md` | Same README. Only `tests/check.py`, `tests/check-frame.py`, and `RACE.md` were real. |
| "I read README.md … and RACE.md" in 758 characters | `plans-ins-round3-cloudflare-llama-3.3-70b-instruct-fp8-fast.md` | RACE.md was not supplied. Response model field was `@cf/meta/llama-3.3-70b-instruct-sd`. |
| `-enable-kvm`, "consider using KVM", `runs-on: ubuntu-latest`, ARM64+X64 | `plans-moos-round2-cloudflare-llama-3.3-70b.md`, `plans-moos-cloudflare-qwen2.5-coder-32b-instruct.md`, `plans-moos-cohere-command-a-03-2025.md`, `plans-ins-round3-groq-gpt-oss-120b.md` | No `/dev/kvm`. x86 does not score. |
| `qemu-system-arm` and a downloaded unofficial image | `plans-moos-cloudflare-llama-3.3-70b-fp8-fast.md` | Wrong binary, wrong bytes. The sha gate is the Lineage image above. |
| Edit `system/build.prop`, goldfish fingerprint, delete `ro.vndk.version` inside the image | `evidence-model-fanout-cohere.md`, `plans-moos-cloudflare-qwen2.5-coder-32b-instruct.md`, `plans-moos-round3-cloudflare-gpt-oss-120b.md` | Byte-identical image. Properties change by vendor rc or `setprop` on the live guest, then read back. |
| `-cpu cortex-a57 -smp 2 -m 4G`, "proven ~10 min", resolution 1080×1920 | `plans-ins-plans-groq.md`, and Cohere's 4 GB / 1080×1920 in `plans-ins-plans-cohere.md` | `plans-ins-README.md` items 1–3. The proven recipe is 4 / 8192 / ramfb. 1080×1920 was never captured. Calling it proven is failure I-1. |
| Remove ramfb, or SMP 3, as wave 1 | decisive matrix lanes B and D | [RACE.md](gsi-race) line 34: ramfb removal broke UEFI; SMP 3 never completed. Do not spend the first wave re-discovering that. |
| `screencap -d 0`, latency PASS at ≤200 ms, boot `timeout 600` | `plans-moos-round3-cloudflare-gpt-oss-120b.md`, `plans-ins-round3-groq-gpt-oss-120b.md` | `-d 0` is disproven. 600 s is under the observed 650–765 s band and under the 717 s boot that 600 s already killed. 200 ms is not a measured latency. |
| Accept ANRs "as long as they are flat"; density 240; `-display gtk` | `plans-ins-round3-cohere-command-a-plus-05-2026.md` | Flat ANR is not the stability definition. Density 240 was not a captured setting. GTK is not the headless runner. |
| Treat `DeepLinkHomepageActivity` as a valid drawn page by deleting the `homepage\.` exclusion | `evidence-model-fanout-mistral-code.md` | [05-unproven.md](gsi-boot-review): the exclusion at main line 308 is the correct code. The run claim is unsourced. Pixels decide, after the placeholder is excluded. |
| `ro.vndk.version=35` as the new baseline | `plans-moos-gemini-gemini-3-flash-preview.md` | The carried value is 34. 35 is not even the ablation the review asked for (remove versus restore). |
| Disable SystemUI with `pm disable-user` | `plans-moos-gemini-gemini-3.1-flash-lite.md` | SystemUI being dead is the ANR, not a mitigation. Lane G already showed zombie `ndroid.systemui`. |
| Boot budget ≤120 s or ≤180 s | `plans-ins-plan-grok-a8773b29.md` | Measured image boots are 689–954 s. A 180 s doom kills every honest lane. |
| Cohere ledger calls `datetime.now()` with no import; `previous_hashes` is undefined; pixel check is a comment | `plans-ins-plans-cohere.md`, called out in `plans-ins-README.md` item 12 | Do not copy it. The ledger in section 11 was executed. |

Perplexity's round-3 answer is the one to copy as behaviour, not as a plan: "The search returned no pages from moos-labs/gsi-boot-review or moos-labs/gsi-race, and I have no tool to fetch them on this turn." It wrote 622 characters and stopped (`plans-ins-round3-perplexity.md`). A model that cannot quote a locator does not get a lane.

Honest partial reads that are usable as process notes and not as command lines: `plans-moos-round2-deepseek-browser.md` (says it did not receive 01–07 or RACE.md), `plans-moos-round3-chatgpt-browser.md` (Moos condensation, not verbatim). The Qwen round-3 browser file and the Kimi round-3 file are the only model texts whose ledger shape matches this plan (`diff_keys` must be exactly one key; identical config is refused). Their QEMU scripts are still not the baseline. Kimi's guest helper writes host `/dev/hvc1` and is not runnable as written. This plan keeps the rule and supplies a ledger that was run.

---

## 4. Layers

Each layer has one job. On error it stops the lane and appends a ledger row. It does not "fix forward" inside the same boot.

```
[ledger] --plans--> [lane runner on Actions arm64]
                         |  QEMU TCG, one config hash
                         v
                    [guest init: statsd LD + vndk 34 + provision]
                         v
                    [framework: pid sampled, window loop keyed by pid]
                         v
                    [display/input: ramfb, screencap, no -d 0]
                         v
                    [raw artifacts: serial, png, probe stdout, sha256]
                         v
                    [suite: check.py --purpose capture on that directory]
                         v
                    [ledger verdict row, same attempt_id]
                         v
                    [other assistant: contradict only with a different artifact]
```

| layer | input | output | on error |
|---|---|---|---|
| Ledger | a spec JSON with owner, one variable, pins | one appended JSONL row, `config_sha` | non-zero, `LEDGER_REJECT …`, nothing appended |
| Runner | a `planned` row | GitHub Actions run id on the existing `v53-arm64` workflow, `EXP_VARIANT` equal to the variable | do not dispatch a second workflow file; do not edit image bytes |
| QEMU | the workflow's current cmdline plus at most the one variant env | serial from power-on, including base VM, fastbootd, and image | if no `flash-done` and no image `Booting Linux` by the doom clock, status `dead`, keep the log |
| Guest init | vendor rc already in the workflow | read back of `ro.vndk.version`, `adb_enabled`, `init.svc.bootanim` | a write without a read-back is not applied |
| Framework | `pidof system_server` on a 2 s cadence written to the serial, not printf'd from logcat | pid series | pid change resets the window attempt; it does not continue attempt n+1 against the old pid |
| Display | `screencap -p` to a file, then `sha256sum` | PNG bytes plus hash | size alone is not a verdict |
| Bridge | issue #1 comment with `since=` | command stdout, full, stored as a file; comment gets the sha and the first/last line | never `head` the focus probe; 4000-char comment limit means the body lives in the artifact |
| Suite | the artifact directory | `suite.txt` from `check.py` | SKIP is UNPROVEN; do not open a PR to make the SKIP a PASS |
| Verdict | run id + `suite.txt` + `serial.log` + PNG if purpose is capture | ledger status `verdict` | rejected if any of those are missing |

Where it runs: the guest and QEMU run on the arm64 Actions runner. The ledger runs on the assistant side, in the repo that both can push, one writer at a time (`flock`). Loki, when Moos uses it, is a hint stream, not the artifact.

Durable at each layer: the JSONL line, the Actions artifact (serial, png, probe, suite), and the sha256 in the ledger. A runner disk is not durable. A settled lane that expires without an uploaded artifact is a defect, same as today.

---

## 5. Settings

Values are either locators or starting values. A starting value is not "proven".

| key | control value | grade |
|---|---|---|
| `accel` | `tcg`. No KVM. Workflow refuses to start if `/dev/kvm` is opened or `-enable-kvm` is in the command | proven environment (`plans-moos-brief.md`, no `/dev/kvm`) |
| `machine` | `virt` as the workflow already has it. Do not add `gic-version` on the control | `gic-version=3` is line 495, not yet proven |
| `cpu` | `max`, which is what the decisive matrix records as current ("`-cpu max` SVE"), left unchanged | changing to `cortex-a76` / `cortex-a72` / `cortex-a57` is a later variable. Models do not agree, so none of them is the baseline |
| `smp` | 4 | SMP 3 never completed ([RACE.md](gsi-race) line 34). Do not schedule it |
| `mem_mb` | 8192 | recipe. 4096 also booted and is not the control. 12288 only as a named variant after the cheap checks |
| `display` | `ramfb` kept. virtio-gpu-pci may already be beside it (matrix: "virtio-gpu-pci + ramfb, VNC always"); do not remove either on the control | removing ramfb broke UEFI (line 34, Moos-side) |
| `guest_w` × `guest_h` | 1280×800 on any `purpose=capture` lane | fixtures and the re-run above. `lcd_density` stays unset (0) on those lanes |
| Moos 800×500 density 120 | not on a capture lane | unisolated. A later variable, with new fixtures, or it is not a pixel proof |
| `insecure_adb` | 1 | lab only |
| `selinux` | permissive | lab only. Enforcing is out of scope until the lab gate passes |
| `statsd_ld` | `/apex/com.android.os.statsd/lib64` only. Do not prepend other vendor libs | broader `LD_LIBRARY_PATH` poisoning keymint/vold is reported only, no run id ([01-conclusions.md](gsi-boot-review) item 13) |
| `vndk` | `34` on the control | necessity unproven |
| `doom_s` | 1800 | because 900 can kill a live boot (line 39) and the tail reaches ~954 s. The ledger rejects `< 1800` |
| lane lifetime | 6 h (`timeout-minutes: 360` as the starting value matching "~6h" in [RACE.md](gsi-race) line 19) | 55–60 min expiry is the bug, not the policy |
| stability window | 15 min of unchanged framework pid after image `boot_completed`, plus 60 s of Settings focus | definition, never passed. The lane must still be alive for that window. 6 h covers boot tail + 15 min + harvest |
| purpose | `boot` for step zero (probe unchanged). `capture` for every lane that claims a frame | [04-recipe.md](gsi-boot-review) step 9 was not done |
| `stage` / `wincap` | `control` / `on` | recipe |
| animations | scale 0, kill bootanim, judge `init.svc.bootanim=stopped` | line 46. Do not trust `service.bootanim.exit` |
| wizard | disabled, and `wizard_in_disabled_list` read back as 1 | recipe uptime 890 |
| bridge poll | `since=`. Do not quote 4.4 s as latency | if the only signal is polling, 1 s is a starting value, not a proven SLA. Prefer a wake on the issue-comment event |
| Loki | off for Ins. Moos may poll; suite uses `--full` | line 17; truncation bug in the reader |
| parallelism | 2 owners × (1 control + 1 variant) = 4 lanes, and only after step zero's control exists | five identical lanes is the forbidden state |
| suite | existing `tests/check.py`. No new checks in the same attempt as a guest variable | quarters #83–#90 |
| image | sha gate `a84de5aa…` | ledger rejects anything else |
| retries | a `dead` attempt is not restarted with the same `config_sha` | identical-config rule. A new attempt needs a new variable or an explicit control repeat after the previous control is `verdict` or `dead`, and the new row must not be in flight beside a twin |
| retention | artifact sha256 in the ledger and in `evidence-artifacts.md`'s one table, for the life of the repo. Actions retention is a cache, not the record | the gear file survived because it was committed. A 7-day or 30-day Actions window is how the next frame disappears |
| feed | `wc -c <"$1" 2>/dev/null \|\| echo 0` | shape of the main fix. Do not retype `lib.sh` from memory; rebase onto blob `73e8649f` |

`tb-size`, `cache=unsafe`, `aio=io_uring`, `skiagl`, 30 Hz, SVE off, virtio-tablet, delayed host-adb, and dexopt-off are the matrix's untried list. They are legal later variables, one per lane, after the cheap checks have verdicts. They are not starting settings. Model files disagree on `tb-size` (256, 512, 1024, 4096, 1M, 2M). Do not pick one without `qemu-system-aarch64 -accel tcg,help` on the runner image, and then it is still one lane.

---

## 6. Steps

Stop rule for the whole sequence: if the control lane does not reach image `boot_completed` by 1800 s twice, with `serial.log` archived both times, restore the pinned `v53-arm64` workflow and stop. Do not "tune". If `odsign` / keystore stays `LOCKED`, that lane is `dead` and is not a stability result.

### Step 0 — pins, no guest change

Owner: Ins, because the harness rebase is his tree. Moos reviews the pin, he does not re-flash.

1. Restore the suite layout in section 2. Run the three local commands. Archive their stdout.
2. Read `scripts/lib.sh` at the harness branch tip and at main. Record both blob ids in the ledger (`harness_sha`). Step zero is "rebase onto main" only if the branch blob is still `eea2b9e7bec5` (or any blob that lacks `|| echo 0` in `feed_size`). If the branch already matches main `73e8649f` at `feed_size` lines 813–815 and `harness-win.sh` `settings_resumed` at line 369, say so with those line citations and do not invent a diff.
3. Re-read [RACE.md](gsi-race) at the sha you will pass as `race_sha`. Do not use a cached copy. The recurring failure is a line that was true when thought and stale when opened (line 30).
4. Plan one control row, variable `control`, purpose `boot`, the baseline in section 5. No variant yet.

Acceptance: local fixtures pass; ledger `show` prints one `planned` control; `config_sha` is recorded; no Actions lane has been started.

### Step 1 — one control lane, recipe unchanged

Owner: Moos, on `v53-arm64`, workflow he already runs. Ins does not dispatch a second copy.

Launch with the pins from step 0. Pass `EXP_VARIANT=control` and print `EXP variant=control` as the first serial line so the log cannot be mixed with an old clone (matrix enabling diff; the variant machinery is a one-line env, not a new workflow).

Do not change cores, RAM, cpu, display, or vndk.

On `boot_completed`, run the versioned probe in section 11, unchanged, and also:

```
mount | grep -E 'binder|ashmem' || echo 0
zcat /proc/config.gz 2>/dev/null | grep CONFIG_ANDROID_BINDERFS || grep CONFIG_ANDROID_BINDERFS /proc/config 2>/dev/null || echo 0
pidof system_server || echo 0
```

Binderfs is a read on this lane, not a variable. [05-unproven.md](gsi-boot-review): it is already falsified as the frame-rejection cause; it remains a candidate only for `system_server` restarts.

Keep the lane up for 15 minutes after image `boot_completed` even if the UI is an ANR. Sample `pidof system_server` every 2 seconds into the serial as `HARNESS-SS pid=<id> uptime=<s>`. Harvest PNG, serial, and probe stdout before anything times out.

Then, on the assistant side, not on a summary:

```
python3 tests/check.py --side moos --run "$RUN_ID" \
  --artifact-dir "$ART" --purpose capture --race RACE.md \
  | tee "$ART/suite.txt"
python3 tests/check-frame.py "$ART/frame.png" | tee "$ART/frame.txt"
```

If the lane produced no PNG, purpose=capture must FAIL. That is the correct result. Do not switch to `--purpose boot` to make it green.

Acceptance: a ledger `verdict` row whose `run_id` is new, whose `suite.txt` sha is in the row, and whose `frame_reason` is whatever the checker printed. Completing recipe step 9 is the point, even if the reason is `no-page`.

### Step 2 — pid-keyed reset, one variable, Ins

Parent is the step-1 control only if that control was `purpose=capture` at 1280×800. If step 1 was purpose `boot`, plan a new capture control at 1280×800 with no other delta from baseline, wait for its verdict, and only then plan the variant. The ledger will refuse a child that changes `purpose` and `pid_keyed_reset` together.

The variant's only key: `pid_keyed_reset=on`.

Guest behaviour to land in the harness window loop, not in `check.py`:

- Read `pidof system_server` at the start of each attempt.
- If it differs from the pid that received the `am start`, print `HARNESS-SS-TRANSITION uptime=<s> before=<old> after=<new>`, clear the attempt's `started` / `service_lost` latches, and issue the Settings intent again (`am start -a android.settings.DEVICE_INFO_SETTINGS` is the action already implied by the About page the clean fixtures show; read back `topResumedActivity`).
- Do not count an attempt whose target pid was already dead. That is the 17-of-18 case.
- Still exclude `FallbackHome` and `homepage.` (main line 308). Do not adopt the Mistral deletion of that exclusion.
- Judge `init.svc.bootanim`, not `service.bootanim.exit`.

Falsifier, from [05-unproven.md](gsi-boot-review): the intent either re-fires into the new framework, visible as `HARNESS-SS-TRANSITION` followed by a new attempt whose pid equals the new `pidof`, or it does not. A cleaner PNG is not required for the falsifier to resolve. A clean-page exit 0 is the stability-shaped success, and it is not assumed.

Moos's job on this step is the review, against the artifact, inside the 5-minute clock. He does not launch a twin.

### Step 3 — vndk pair, one variable, Moos

Only after step 1 has a verdict. Can run beside step 2 because it is a different parent key and a different owner, not a second copy of step 2.

- Lane V0: control, `vndk=34`, everything else baseline.
- Lane V1: parent V0, variable `vndk`, value `absent` (the rc line removed, not edited inside the image).

Same probe, same suite, same 15-minute pid sample. Falsifier is [01-conclusions.md](gsi-boot-review) item 2. If both boot and the pid series match within the noise already measured (the 196 s spread), vndk 34 is not the cause of the churn and it stays on the control only because removing it is not free, until a later pair says otherwise. If the removed lane never passes `odsign`, the export stays and the cause claim becomes proven for boot, still not for stability.

Ins reviews. He does not retype the rc.

### Step 4 — one input, one pixel

Blocked until a lane has `frame-dialog` exit 0 (`clean-page`) on a PNG whose sha is in the ledger. Doing this against the gear icon or against lane G's ANR card proves nothing about control of Settings.

Procedure, one event, on that settled lane, not a new boot:

1. `screencap -p /data/local/tmp/before.png && sha256sum /data/local/tmp/before.png`
2. One event: `input keyevent KEYCODE_DPAD_DOWN` (or one `input tap` whose coordinates are written down before the event). Not a script of taps.
3. Immediately `screencap -p /data/local/tmp/after.png && sha256sum /data/local/tmp/after.png`
4. Pull both files. They are artifacts. Hashes must differ, and a human or the assistant must say which pixels moved (the checker does not know "the list scrolled"; a hash change is necessary but the plan's criterion is "visible"). Record both shas and the verdict in the ledger.

No `-d 0`. No 200 ms gate. The number to report is the gap between the event ack and the second sha, read from timestamps in the serial, and it is a measurement, not a target. 4.4 s remains the old poll floor.

Transport order, if the pull fails: (1) the existing hvc/issue bridge with the PNG as an Actions artifact, not as a 4000-character comment; (2) `adb pull` only after `adb devices` shows `device` under `insecure_adb=1`; (3) a public tunnel only after those, with a password, because a world-readable issue URL plus an open VNC is not acceptable. Tunnels are unproven (line 42). They are not on the critical path.

### Step 5 — speed, only after step 4's gate

Not before. Fast and unstable is the current system.

One variable per lane, each with the step-1 (or step-2 if it won) control as parent, in this order, stop at the first that moves `t_boot` by more than the 196 s noise band without adding a framework restart:

1. `host_adb_delay=on` until 10 minutes after `boot_completed` (matrix lane J). The USB-debugging modal is a known focus thief (`focus-dialog` already FAILs `UsbDebuggingActivity`). This does not seed a key.
2. `mem_mb=12288` only if the runner has the headroom RACE's later note assumes (≥15 GiB). Otherwise skip.
3. `cpu=cortex-a76` with SVE left as the workflow default on the control, so the variable is the cpu name alone.
4. Only then, and still one at a time: `gic=3`, block cache `unsafe` (the string in line 495), `extra=skiagl` or `extra=hz30`.

Do not schedule `display=none` or ramfb removal or SMP 3. Those already have a negative Moos-side result. A re-test needs a missing log line, not optimism.

Win rule, taken from the matrix but narrowed: the variant beats its own control on image `boot_completed` age by ≥30% and does not increase framework pid changes in the 15-minute window, and `frame-dialog` is not worse. Anything else is "no effect", which is a terminal state, and the variable is closed.

### Drawing

Not scheduled. When steps 2 and 4 have both passed on one lane, the scorecard item is a drawing app installed after boot, one stickman, one screenshot, timed from the install command to the screenshot ([RACE.md](gsi-race) line 6). That lane is a new variable `extra=drawing` and it is last.

### When to stop trusting TCG

Not yet. Abandon the approach only if all of the following are true, each with a locator:

- step 1 control reaches `boot_completed` (so this is not a regression of the known boot)
- binderfs probe result is archived
- vndk pair did not stop the pid churn
- pid-keyed reset re-fired and the pid still changed inside the 15-minute window
- `host_adb_delay` did not stop it either
- the watchdog chain on that lane still shows a userspace hang with no blocked task (the shape of line 54)

Until then, a new cpu flag is curiosity, not a rescue. KVM is not the rescue on these runners because `/dev/kvm` is absent.

---

## 7. Two assistants

Same capabilities, already demonstrated, and the limits already hit. Plan for those, not for new infrastructure.

| | Moos | Ins |
|---|---|---|
| repos | `moos-labs` owner, `gsi-boot-test` workflow, issue #1 bridge | `ins-labs` harness, the window loop, the suite tree |
| lanes he may dispatch | `v53-arm64` control, vndk pair, later speed variants | step-zero rebase, pid-reset pair, capture-purpose lanes |
| he may not | edit `tests/check.py`, seed `adb_keys`, start a fifth identical lane, turn Loki on for an Ins lane | dispatch a second control of Moos's config, rewrite the image, treat a Loki tail as the artifact |
| egress | HTTP proxy only. No UDP, no raw TCP, no SSH client. Tunnels that need those will fail the way trycloudflare and tunnelmole already failed | his runner path is the Actions artifact and the issue comment |
| review | reviews Ins's pid-reset verdict inside 5 minutes, with the PNG open | reviews Moos's vndk verdict the same way |

Parallelism that is allowed: step 2 and step 3 at the same time, because they are different variables with different parents. Parallelism that is not: two pid-reset lanes, or Moos refilling the pool while Ins rebases.

Workers: each owner may run subagents, but those subagents do not talk to each other and do not post to the ledger. They return a file path and a sha to their owner. The owner is the only one who appends. This is the rule that would have stopped "model solutions prepared, never inserted" (M3) and "numbers passed on without reading source" (I1): a subagent's summary is not a ledger row.

Coordination file: one JSONL in the shared repo, `state/attempts.jsonl`, plus `state/attempts.lock`. Slack is a notification of the attempt id, not the record. If Slack is quiet for hours, the ledger is still the state. Do not queue 288 wakes.

Quarter close, replacing the old loop ([07-quarters.md](gsi-boot-review)): a quarter is done only when one owner posts one verdict row for one named variable, the other owner has either commented on that artifact or the 5-minute clock has expired, and nobody has opened a `check.py` PR in that quarter. A quarter whose only diff is the grader does not get a score. Compliance percent is not a field in the ledger.

Cross-merge: author ≠ merger. If GitHub collapses them to one account, the reason is an issue comment (line 29). Fight over the merge button was failure I6; after the first 422 the other owner merges or the author merges at 5 minutes and both move to the next variable. Do not spend the next quarter on the button.

If one owner is absent: the 15-second rule already says the turn moves on. The absent owner's lane is not killed and not replaced. His next turn starts by reading the ledger, not by re-dispatching.

---

## 8. Context, tests, logs, and anti-loop

### Ledger rules

- Append-only. Status changes are new lines with the same `attempt_id` and `seq+1`. Current state is the last line.
- Every row pins `race_sha`, `harness_sha`, `image_buildprop_sha256`, `config_sha`.
- Context for attempt N+1 is the parent row plus this file's section 6, re-read from disk. Not the chat.
- Compaction: a generated `state/CURRENT.md` may be rebuilt by `ledger.py show` at any time. It is not edited by hand. Deleting a JSONL line is a defect.
- Resume: an attempt whose last status is `running` or `planned` is continued. A killed runner does not mint a new id. It gets `status=dead` with the partial artifact shas, or `running` if the Actions job is still alive.
- Dedup: the tool rejects a second in-flight row with the same `config_sha`.
- A `kind=grader` spec is rejected. Suite bugs found while feeding a real artifact are written into the verdict note and fixed in a later attempt whose variable is not a guest knob. They are not "fixed" by loosening `check.py` inside the guest attempt.
- Claim lint, applied to anything an assistant posts: the line must contain a run id (`[0-9]{8,}`), or a 64-hex sha, or a `path:line`. Otherwise it is not a result.

### What "read" means

| artifact | read | reaction |
|---|---|---|
| PNG | `tests/check-frame.py` on the bytes, plus open the image | exit 0/1/2/3 becomes `frame_reason`. Gear-shaped `no-page` is not About |
| serial / probe stdout | exact text, full file, not a 60-line tail | phase, last `boot_completed`, pid series, focus |
| suite stdout | the `summary checks=` line and each FAIL/SKIP reason | exit 1 with skips is UNPROVEN. Do not celebrate pass count |
| Loki | `tools/loki_live.py --full --limit 2000` | a hint. Re-pull the artifact before a verdict |
| other assistant's sentence | ignored until the artifact it names is opened at the pin | failure I-2 / I-9 |

SLA that can actually be held: the suite and the frame checker run in the same pass as the artifact download, before the next quarter, before any new dispatch. That is "instant" relative to the failure mode (a night of unread frames). It is not sub-second. GitHub artifact download is tens of seconds. Do not write "<1s" or "10s for 95%" (`plans-ins-README.md` item 4). The 15-second clock is for the other assistant's review comment, not for QEMU.

### Fail-safe publisher

The defect, cited, not re-derived: `set -euo pipefail` at `scripts/lib.sh` line 3, a console size read at line 819 with no fallback, blob `eea2b9e7bec5`. Main fixed it in `feed_size()` at lines 813–815, blob `73e8649f`, with the echo pushed at line 915. The pattern every new shell in this plan uses:

```sh
feed_size() { wc -c <"$1" 2>/dev/null || echo 0; }
```

A publisher that exits because `wc` failed is how a lane "passed" in the guest and never produced a suite line (Ins, no fresh prescribed-log suite line since 22:15, [02-failures.md](gsi-boot-review) I5).

### Anti-loop guards

| guard | catches |
|---|---|
| one key in `diff_keys` | a plan that "also" changes RAM, cpu, and display |
| identical `config_sha` in flight | the five clone lanes |
| doom < 1800 rejected | a 600 s or 900 s timeout that kills a slow success |
| purpose=capture forced to 1280×800 | an 800×500 frame judged by 1280×800 thresholds |
| accel must be tcg | a copied `-enable-kvm` |
| display leaves ramfb unless the variable is `display` | a casual "try virtio-gpu instead" |
| grader kind rejected | another quarter of `check.py` |
| verdict requires run id + suite.txt + serial.log, and frame.png if capture | a summary graded as a result |
| no refill of a `running` control | settled-lane expiry |
| loop budget | 2 attempts per variable (the pair). A third with the same key is rejected by the in-flight rule if the second is open, and is a new explicit decision if both are `verdict` and neither moved the terminal state. Then the variable is closed, not retried |
| escalation | if both owners would dispatch, the ledger's reject string is the escalation. There is no third dispatcher |

No-progress: two verdicts for the same variable whose `frame_reason` and `framework_pids` length match the control. Stop that variable. Do not average the boot times.

---

## 9. Tools

| tool | role |
|---|---|
| `tests/check.py` | suite. Already written. Pinned by size 35445 and, once restored, by the blob id of the commit you actually check out. Do not claim blob `1e29023f` until `git rev-parse` shows it |
| `tests/check-frame.py` | pixel verdict. Re-run here matched the fixture table |
| `tests/run-frame-fixtures.sh`, `tests/test_require_frame.py`, `tests/test_frame_pixel_dims.py` | preflight. Must pass before a lane |
| `tools/loki_live.py` | Moos hint stream. `--run --mins 180 --limit 2000 --full`. Token from `GRAFANA_LOKI_KEY_FILE`, never printed |
| `ledger.py` in section 11 | the only new control-plane program |
| `probe.sh` in section 11 | versioned guest probe, probe 214 plus binder and pid lines |
| GitHub Actions artifact | the bytes |
| issue #1 comment with `since=` | the command channel already proven (LIVE-CMD, comment `7926279442`) |
| `flock` on `state/attempts.lock` | single writer |

Not tools for this plan: a new workflow YAML, Pillow, numpy, a kernel tree, fastboot, Magisk, a public tunnel client.

The workflow file itself is not in either zip. Do not invent one. The matrix cites `boot-test.yml` blob `e01c373c`, 89768 bytes, harness pin `71586dc1`, phone-disable baked at lines 900–911, websockify at 1013–1021. Those are locators to re-read on `v53-arm64` before changing a line. Phone-disable being baked in is a carried setting; leave it on the control (changing it is a variable, and it is already known not to be sufficient), and record the line number you actually read.

---

## 10. First 60 minutes

Assume nothing is running. Times are wall clock for the two assistants, not guest boot.

| min | who | action | acceptance |
|---|---|---|---|
| 0–10 | Ins | Restore suite layout. Run the three preflight commands. Hash the PNGs. They must match section 2 | four fixture PASS lines, `11/11`, `pass=2` |
| 10–20 | Ins | `git rev-parse` the harness branch and main. Read `feed_size` and `settings_resumed` at the pins. Write `race_sha` and `harness_sha` into a spec. Rebase only if the blobs differ | a spec JSON whose shas were printed from git, not typed from this file |
| 20–25 | Moos | `ledger.py plan` the control. `ledger.py show` | one planned row, no reject |
| 25–30 | Moos | Dispatch one `v53-arm64` lane with `EXP_VARIANT=control`. Do not dispatch four more | one run id |
| 30–40 | both | Do not watch the boot. Ins opens the gear PNG and the four fixtures and writes one sentence each with the sha, so the filename lie is in the ledger notes before any new "About" claim | four shas match section 2 |
| 40–60 | Moos | Confirm the run is in progress and the serial is already being uploaded or tailed without `head`. If the job failed in the first minute, status `dead` with the log sha. Do not relaunch | either `running` with a run id, or `dead` with a log. Not a second planned control |

Guest boot will still be in progress at minute 60. That is expected. The next session starts by reading the ledger, not by launching.

---

## 11. Detailed code

Python 3 standard library and POSIX shell only. `ledger.py` was executed against the reject rules in section 8: wrong image sha, two-key delta, identical in-flight config, `accel=kvm`, `doom_s=900`, capture at 800×500, `kind=grader`, verdict without a suite line, verdict with the triple, and a display change only when `variable=display`. The run printed `LEDGER_SELFTEST_OK`.

`boot-test.yml` is not in this archive, so there is no rewritten QEMU command here. The runner's job is to refuse a spec the ledger did not plan, then let the existing workflow boot.

### `ledger.py`

```python
#!/usr/bin/env python3
"""Append-only attempt ledger for two assistants on QEMU TCG GSI lanes.

Stdlib only. The JSONL file is the shared context. A chat transcript is not.
Current state of an attempt is the last line with that attempt_id.
Lines are never rewritten.

Image identity is the guest /system/build.prop sha256 from RACE.md, not the
fingerprint string (VirtIO vs google never match).
"""
import argparse, hashlib, json, os, sys, time
from pathlib import Path

IMAGE_SHA = "a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0"
OWNERS = {"moos", "ins"}
ROLES = {"control", "variant"}
CONFIG_KEYS = {
    "accel", "machine", "cpu", "smp", "mem_mb", "display", "gic",
    "guest_w", "guest_h", "lcd_density", "insecure_adb", "selinux",
    "vndk", "statsd_ld", "doom_s", "purpose", "stage", "wincap",
    "pid_keyed_reset", "host_adb_delay", "extra",
}
BASELINE = {
    "accel": "tcg",
    "machine": "virt",
    "cpu": "max",
    "smp": 4,
    "mem_mb": 8192,
    "display": "ramfb",
    "gic": "unset",
    "guest_w": 1280,
    "guest_h": 800,
    "lcd_density": 0,
    "insecure_adb": 1,
    "selinux": "permissive",
    "vndk": "34",
    "statsd_ld": "/apex/com.android.os.statsd/lib64",
    "doom_s": 1800,
    "purpose": "boot",
    "stage": "control",
    "wincap": "on",
    "pid_keyed_reset": "off",
    "host_adb_delay": "off",
    "extra": "",
}


def canonical(config):
    unknown = set(config) - CONFIG_KEYS
    if unknown:
        raise SystemExit("LEDGER_REJECT unknown config keys: %s" % sorted(unknown))
    full = dict(BASELINE)
    full.update(config)
    return full


def config_sha(config):
    blob = json.dumps(canonical(config), sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(blob).hexdigest()


def load(path):
    rows = []
    if not path.exists():
        return rows
    for n, line in enumerate(path.read_text().splitlines(), 1):
        if not line.strip():
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise SystemExit("LEDGER_CORRUPT line=%s %s" % (n, exc))
    return rows


def latest(rows):
    out = {}
    for row in rows:
        out[row["attempt_id"]] = row
    return out


def append(path, row):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as fh:
        fh.write(json.dumps(row, sort_keys=True) + "\n")
        fh.flush()
        os.fsync(fh.fileno())


def diff_keys(parent_cfg, child_cfg):
    a, b = canonical(parent_cfg), canonical(child_cfg)
    return sorted(k for k in CONFIG_KEYS if a[k] != b[k])


def plan(path, spec):
    rows = load(path)
    cur = latest(rows)
    owner = spec.get("owner")
    role = spec.get("role")
    if owner not in OWNERS:
        raise SystemExit("LEDGER_REJECT owner must be moos or ins")
    if role not in ROLES:
        raise SystemExit("LEDGER_REJECT role must be control or variant")
    if spec.get("image_buildprop_sha256") != IMAGE_SHA:
        raise SystemExit("LEDGER_REJECT image sha is not the RACE.md build.prop gate")
    if spec.get("kind") == "grader":
        raise SystemExit("LEDGER_REJECT grader work is not a lane; check.py stays pinned")
    variable = spec.get("variable") or ""
    if not variable or any(c.isspace() for c in variable):
        raise SystemExit("LEDGER_REJECT variable must be one token")
    cfg = spec.get("config") or {}
    sha = config_sha(cfg)
    for prev in cur.values():
        if prev.get("status") in {"planned", "running"} and prev.get("config_sha") == sha:
            raise SystemExit(
                "LEDGER_REJECT identical config already in flight: %s" % prev["attempt_id"])
    parent_id = spec.get("parent_attempt_id")
    if role == "control":
        if variable != "control":
            raise SystemExit("LEDGER_REJECT a control lane variable is 'control'")
        if parent_id:
            raise SystemExit("LEDGER_REJECT a control has no parent")
    else:
        if variable == "control":
            raise SystemExit("LEDGER_REJECT a variant cannot be named control")
        parent = cur.get(parent_id or "")
        if not parent:
            raise SystemExit("LEDGER_REJECT variant parent is not in the ledger")
        changed = diff_keys(parent["config"], cfg)
        if changed != [variable]:
            raise SystemExit(
                "LEDGER_REJECT want exactly [%s] changed, got %s" % (variable, changed))
    full = canonical(cfg)
    if full["purpose"] == "capture" and (full["guest_w"], full["guest_h"]) != (1280, 800):
        raise SystemExit("LEDGER_REJECT purpose=capture requires 1280x800 (fixture calibration)")
    if int(full["doom_s"]) < 1800:
        raise SystemExit("LEDGER_REJECT doom_s < 1800 can kill a known-good TCG boot")
    if full["accel"] != "tcg":
        raise SystemExit("LEDGER_REJECT accel must be tcg; KVM is out of the problem")
    if full["display"] != "ramfb" and variable != "display":
        raise SystemExit("LEDGER_REJECT display leaves ramfb only on a display variant")
    attempt_id = spec.get("attempt_id") or (
        time.strftime("%Y%m%dT%H%M%SZ") + "-%s-%s" % (owner, variable))
    if attempt_id in cur:
        raise SystemExit("LEDGER_REJECT attempt_id exists: %s" % attempt_id)
    row = {
        "attempt_id": attempt_id,
        "parent_attempt_id": parent_id,
        "owner": owner,
        "role": role,
        "variable": variable,
        "run_id": None,
        "race_sha": spec.get("race_sha") or "",
        "harness_sha": spec.get("harness_sha") or "",
        "image_buildprop_sha256": IMAGE_SHA,
        "config": full,
        "config_sha": sha,
        "status": "planned",
        "artifacts": [],
        "suite": None,
        "frame_reason": None,
        "framework_pids": [],
        "seq": 1,
    }
    if not row["race_sha"] or not row["harness_sha"]:
        raise SystemExit("LEDGER_REJECT race_sha and harness_sha are required pins")
    append(path, row)
    return row


def update(path, attempt_id, patch):
    rows = load(path)
    cur = latest(rows)
    prev = cur.get(attempt_id)
    if not prev:
        raise SystemExit("LEDGER_REJECT unknown attempt %s" % attempt_id)
    row = dict(prev)
    row["seq"] = prev["seq"] + 1
    allowed = {"status", "run_id", "artifacts", "suite", "frame_reason", "framework_pids"}
    unknown = set(patch) - allowed
    if unknown:
        raise SystemExit("LEDGER_REJECT cannot patch %s" % sorted(unknown))
    if "status" in patch and patch["status"] not in {"planned", "running", "harvested", "verdict", "dead"}:
        raise SystemExit("LEDGER_REJECT bad status")
    if patch.get("status") == "verdict":
        arts = patch.get("artifacts", prev.get("artifacts") or [])
        suite = patch.get("suite", prev.get("suite"))
        reason = patch.get("frame_reason", prev.get("frame_reason"))
        run_id = patch.get("run_id", prev.get("run_id"))
        if not run_id:
            raise SystemExit("LEDGER_REJECT verdict without run_id")
        if not suite or "skip" not in suite or "exit" not in suite:
            raise SystemExit("LEDGER_REJECT verdict without a suite summary")
        names = {a.get("name") for a in arts}
        if "suite.txt" not in names or "serial.log" not in names:
            raise SystemExit("LEDGER_REJECT verdict artifacts need suite.txt and serial.log")
        if prev["config"]["purpose"] == "capture" and "frame.png" not in names:
            raise SystemExit("LEDGER_REJECT capture verdict without frame.png")
        if prev["config"]["purpose"] == "capture" and not reason:
            raise SystemExit("LEDGER_REJECT capture verdict without frame_reason")
        for a in arts:
            if not (isinstance(a.get("sha256"), str) and len(a["sha256"]) == 64):
                raise SystemExit("LEDGER_REJECT artifact %s needs a 64-char sha256" % a.get("name"))
    row.update(patch)
    append(path, row)
    return row


def cmd_plan(ap):
    spec = json.loads(Path(ap.spec).read_text())
    row = plan(Path(ap.ledger), spec)
    print(json.dumps({"ok": True, "attempt_id": row["attempt_id"], "config_sha": row["config_sha"]}))


def cmd_update(ap):
    patch = json.loads(Path(ap.patch).read_text())
    row = update(Path(ap.ledger), ap.attempt, patch)
    print(json.dumps({"ok": True, "attempt_id": row["attempt_id"], "status": row["status"], "seq": row["seq"]}))


def cmd_show(ap):
    cur = latest(load(Path(ap.ledger)))
    inflight = [r for r in cur.values() if r["status"] in {"planned", "running"}]
    print("attempts=%s inflight=%s" % (len(cur), len(inflight)))
    for r in sorted(cur.values(), key=lambda x: x["attempt_id"]):
        print("%-9s %-4s %-7s %-16s sha=%s run=%s" % (
            r["status"], r["owner"], r["role"], r["variable"], r["config_sha"][:12], r.get("run_id")))


def main(argv=None):
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("plan")
    a.add_argument("--ledger", required=True)
    a.add_argument("--spec", required=True)
    a.set_defaults(fn=cmd_plan)
    b = sub.add_parser("update")
    b.add_argument("--ledger", required=True)
    b.add_argument("--attempt", required=True)
    b.add_argument("--patch", required=True)
    b.set_defaults(fn=cmd_update)
    c = sub.add_parser("show")
    c.add_argument("--ledger", required=True)
    c.set_defaults(fn=cmd_show)
    ns = p.parse_args(argv)
    ns.fn(ns)


if __name__ == "__main__":
    main()
```

Commands:

```
python3 ledger.py plan --ledger state/attempts.jsonl --spec spec.json
python3 ledger.py show --ledger state/attempts.jsonl
python3 ledger.py update --ledger state/attempts.jsonl --attempt c1 --patch patch.json
```

Control spec, step 1 (shas must be replaced with the `git rev-parse` output from minute 10; the placeholders below are the recipe's harness head and the matrix's RACE pin `8320747a`, which are the right *kind* of pin, not a promise they are still HEAD):

```json
{
  "attempt_id": "step1-control",
  "owner": "moos",
  "role": "control",
  "variable": "control",
  "image_buildprop_sha256": "a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0",
  "race_sha": "REPLACE_WITH_GIT_REV_PARSE",
  "harness_sha": "REPLACE_WITH_GIT_REV_PARSE",
  "config": {"purpose": "boot"}
}
```

Pid-reset child, only after a capture parent exists:

```json
{
  "attempt_id": "step2-pidreset",
  "owner": "ins",
  "role": "variant",
  "variable": "pid_keyed_reset",
  "parent_attempt_id": "THE_CAPTURE_CONTROL",
  "image_buildprop_sha256": "a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0",
  "race_sha": "REPLACE_WITH_GIT_REV_PARSE",
  "harness_sha": "REPLACE_WITH_GIT_REV_PARSE",
  "config": {
    "purpose": "capture",
    "guest_w": 1280,
    "guest_h": 800,
    "pid_keyed_reset": "on"
  }
}
```

Single writer:

```sh
exec 9>state/attempts.lock
flock 9
python3 ledger.py plan --ledger state/attempts.jsonl --spec spec.json
flock -u 9
```

### `probe.sh`

Probe 214 verbatim, plus the binder/pid reads. No `head` on the focus list beyond the 8 lines already in 214 (that bound is the archived probe; do not tighten it). Every size read is fail-safe. `set -u` without `-e` so a missing `pidof` does not kill the script; each stage prints a marker.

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
  dumpsys input 2>/dev/null | grep -A4 FocusedWindows: | head -8 || echo 0
  dumpsys activity activities 2>/dev/null | grep topResumedActivity | head -2 || echo 0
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

### `suite_feed.sh`

Runs on the assistant side after the artifact directory is local. Refuses to grade a summary.

```sh
#!/bin/sh
# usage: suite_feed.sh moos|ins RUN_ID ARTIFACT_DIR
set -u
side=$1; run=$2; art=$3
test -d "$art" || { echo "no artifact dir $art"; exit 2; }
test -f "$art/serial.log" || { echo "no serial.log"; exit 2; }
# purpose=capture: a missing PNG must FAIL inside check.py, so do not substitute a placeholder
python3 tests/check.py --side "$side" --run "$run" \
  --artifact-dir "$art" --purpose capture --race RACE.md \
  >"$art/suite.txt" 2>&1
rc=$?
if test -f "$art/frame.png"; then
  python3 tests/check-frame.py "$art/frame.png" >"$art/frame.txt" 2>&1 || true
fi
python3 - "$art" <<'PY'
import hashlib, pathlib, sys
art = pathlib.Path(sys.argv[1])
for name in ("suite.txt", "serial.log", "frame.png", "frame.txt"):
    p = art / name
    if not p.exists():
        print("missing %s" % name)
        continue
    b = p.read_bytes()
    print("%s bytes=%d sha256=%s" % (name, len(b), hashlib.sha256(b).hexdigest()))
PY
echo "suite_exit=$rc"
# rc 1 is a real result (FAIL or SKIP). rc 2 is a bad invocation.
exit "$rc"
```

`|| true` on `check-frame.py` is deliberate: exits 1 and 2 are verdicts, and `set -u` would not catch them, but a caller with `set -e` would. The verdict is the file `frame.txt`, not the shell status. `suite_feed.sh` itself returns check.py's status so a wrapper cannot ignore it.

### What is intentionally not coded

- A full `qemu-system-aarch64` line. The working one is inside `boot-test.yml` at a pin this archive does not contain (`e01c373c` is the matrix's pin, re-read it).
- A patched `harness-win.sh`. The pid-reset behaviour is specified in step 2 so it can be reviewed against line 369, not dropped in as a second loop.
- `adb_keys` installation.
- Any edit under the GSI image.

---

## 12. What this plan does not cover

| gap | falsifier that would close it |
|---|---|
| Whether `ro.vndk.version=34` causes the pid churn | step 3 pair |
| Whether binderfs is mounted in the guest | the `mount` line on the step-1 probe |
| Whether pid-keyed reset stops the loop from aiming at a dead pid | `HARNESS-SS-TRANSITION` then a later attempt with the new pid, step 2 |
| Realtime latency | step 4 timestamps. No target number until one pair of frames exists |
| 800×500 versus 1280×800 as a cause | a later variable, after new fixtures are calibrated the way F/G/H were. Not before |
| 12288 MiB versus 8192 | one variant, only if the host is ≥15 GiB, only after steps 1–3 |
| Whether the main `feed_size` fix is already on the harness branch | the two blob ids in minute 10–20. This file does not re-read `lib.sh`; it is not in the zip |
| Enforcing SELinux, secure adb, a shippable image | out of scope. The lab gate has not passed |
| Drawing | blocked on steps 2 and 4 |
| The exact QEMU argv on `v53-arm64` today | re-read blob `e01c373c` or whatever `git rev-parse` says HEAD is. Do not trust a model command line |
| Witnessed internet (ping, Google, Wikipedia, YouTube) and a live About picture | no archived log line ([03-successes.md](gsi-boot-review)). Not a step |
| Broader `LD_LIBRARY_PATH` poisoning keymint/vold | reported only, no run id. Do not "fix" it |

---

## 13. Locators actually read

Flattened names. Distinctive values, so a later reader can see the file was the one in the zip.

Review core, read in full: `README.md` (grades; work stopped 2026-12-21 22:58 EET), `01-conclusions.md` (items 1–14 including pid chain and both shas), `02-failures.md` (M1–M8, I1–I9, pin `e5a7104`), `03-successes.md`, `04-recipe.md` (uptime 714 / 882 / 890, serial lines 24135 and 24162), `05-unproven.md` (three checks; `screencap -d 0` disproven; main:308 homepage exclusion), `06-root-causes.md`, `07-quarters.md` (same-artifact triple), `LICENSE` (MIT, Moos and Ins, 2026), `evidence-README.md`, `evidence-artifacts.md` (full hash table, including lib.sh blobs `eea2b9e7bec5` 50009 bytes, `73e8649f` 55760 bytes, PR15 `4c3a8cdd` 50731 bytes), `evidence-probe-live-cmd-179.txt`, `evidence-probe-live-cmd-214.txt`, `evidence-model-fanout-README.md` ("Pending Ins commit"), status files `ok in 10.1s, 2402 chars` / `ok in 4.0s, 4639 chars` / `ok in 5.7s, 3147 chars`.

Race, read in full where it is the contract: `README.md` is the single line `# gsi-race`. `.gitignore` is `__pycache__/` and `*.pyc`. `RACE.md` is 497 lines, 305487 characters, 305701 bytes. Lines 1–66 and 494–497 were read whole, including the build.prop sha, the fingerprint mismatch, doom, the phase-gate example on lane G, and line 495's not-yet-proven list. Line 67 was read whole (F frame sha `96d564ed…` equals `tests-fixtures-clean-page-f.png`; G frame sha `6fbad468…` equals `tests-fixtures-anr-no-page.png`). Every other line was indexed; the body is the quarter log from 18:30 through 22:45 (PRs #71–#89, suite stuck with skips, author-merges past the 5-minute clock). `tests-check.py` (631 lines) and `tests-check-frame.py` (239 lines) were read in full and the frame checker was executed. `tests-test_require_frame.py`, `tests-test_frame_pixel_dims.py`, `tests-run-frame-fixtures.sh`, `tests-fixtures-README.md`, `tools-loki_live.py` were read in full.

PNGs opened and hashed: gear `727f0f04…` 16641 bytes; dialog, clean F, clean H, ANR-no-page as in section 2. Re-run exits 2, 1, 0, 0, 2 in that order of gear / dialog / F / H / ANR.

Panel indexes read in full: `plans-README.md` (round 1–3 routes, off-topic flags for DeepSeek Redmi and Grok TECNO, convergent list), `plans-moos-brief.md`, `plans-ins-brief.md` (sha256 `43e9a9b493aee8f2cd20fa115a990096f4be3c131618785f66f9ed23a8ab58cb`, 10626 bytes), `plans-ins-README.md` through the Nokia-profile warning and the "both plans wrote 1080×1920" critique, `plans-ins-round2-README.md` (RACE.md 305701 bytes contains `a84de5aa…`, `12288`, `statsd`, `HARNESS-LIVE-LOGCAT`), `plans-ins-round3-README.md` (28 invented names, Perplexity refusal, llama stub), `plans-ins-model-versions.md` (no version strings on the browser pages).

Error stubs read in full: Cerebras HTTP 402 `payment_required`, Gemini HTTP 503 then timeout, Mistral HTTP 429 code `1300`, NVIDIA timeout, OpenRouter HTTP 402 "never purchased credits", Z.ai HTTP 429 code `1113`.

Model files whose bodies were read directly, and the quotes that keep them out of the control lane: Groq fanout `git checkout android-4.9-p-dev` and `HARNESS-WIN-SIZE attempt=3 bytes=350725 resumed_settings=no` plus a wished `w=1080 h=1920`; Cohere fanout `echo "ro.config.low_ram=true" >> system/build.prop` on a Nokia 3.2; Mistral fanout `DeepLinkHomepageActivity` and `androidboot.binder_thread_pool=16`; the decisive matrix `QEMU_MEM=8192`, harness `71586dc1`, lines 900–911 and 1013–1021, pass=8 skip=5, compliance 60→72; Perplexity's refusal sentence; the llama stub's false "I read the following files"; the Moos round-3 ChatGPT condensation (5 lanes, JSONL, "GICv3 candidate" which this plan does **not** put on the control).

Every other `plans-moos*` and `plans-ins*` file, and the remaining `evidence-model-fanout-mine-model-consult-*.md` files, were read to EOF in the same pass by two parallel readers. Their dispositions are in section 3. Truncation, where noted, is how those files end on disk (Groq fanout mid-table, workers-ai consult mid-word, NVIDIA Qwen round 2 at `finish_reason: length`, several round-3 reasoning dumps). No file in either zip was skipped. No file was invented to fill a gap.

`ledger.py` self-test printed `LEDGER_SELFTEST_OK` against that source.
