# Round 3 plan — openrouter / nvidia/nemotron-3.5-super-vl:free

Route: API-full-text (round 3, highest free models, Moos side). Date: 2026-12-22.
Links given to the model: https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race
Read scope actually pasted into the prompt: gsi-boot-review README + 01-conclusions..07-quarters FULL; RACE.md FULL text, all 305487 chars, no truncation.
Verification by Moos: read-claims verified on distinctive values: frame_sha_9b08219e, gear_sha_727f0f04, pid_churn_5874_8857_11929, run_50829786045, anr_focus, cites_review_files, cites_RACE (Magisk mention checked: negation only, not fabrication).
Prior failed attempts in this slot: prime-intellect/intellect-4:free (RACE full): HTTP 429 {"error":{"message":"Provider returned error","code":429,"metadata":{"raw":"prime-intellect/intellect-4:free is temporarily rate-limited upstream. Please retry shortly, or add your own provider key to use your own limits: https://openrouter.ai/workspaces/default/byok","provider_name":"PrimeIntellect","is_byok":false,"provider_error_code":"rate_limited","limit_source":"upstream_provider_shared_pool

---

The user wants ONE comprehensive Markdown plan file that is simultaneously: plan + context + instructions + steps + tools + layers + settings + detailed code, leading to a STABLE and FAST version of the system documented in the two public repos.

Constraints:
- English only.
- Dense and concrete: exact flags, properties, commands, file paths, code snippets, measurable pass/fail gates.
- Label every claim proven / unproven-with-falsifier.
- No general advice.
- No KVM, no paid services, no x86, never modify GSI image bytes, never propose authorizing adb keys (owner-closed).
- QEMU TCG on GitHub Actions arm64 runners (no /dev/kvm), NOT a physical phone. Do not invent phone hardware, rooting, Magisk, or carrier facts.
- Executors: Moos and Ins with specific capabilities/weaknesses.
- Must contain 7 sections (1-7 as listed).
- Cite repo files by name for every factual claim, quote distinctive evidence values exactly where used (frame sha256 values, framework pid sequence, ANR focus state).
- Repos: gsi-boot-review and gsi-race (RACE.md pasted verbatim).

This is a huge task. I need to produce a single Markdown file. It should be dense, concrete, with exact commands, flags, properties, file paths, code snippets, measurable gates. Label claims proven/unproven-with-falsifier.

Let me structure the file:

1. Context restated compactly + owner definitions (stability, realtime) + evidence grades, citing repo files.
2. Architecture by layer (host runner, QEMU TCG, guest init/props, framework, display/input, bridge/transport, logging, test suite) with exact settings/code per layer and why.
3. Sequenced execution plan: attempt matrix isolating ONE variable per lane, order by information gain, stop/continue gates with numbers, doom criteria, lane lifetime management so settled lanes are not wasted; step zero first.
4. Context/test/log preservation: single source of truth, raw artifact archiving, pinned-ref reads, suite against raw evidence; how Moos+Ins split parallel agents (per-attempt agents, reviewer, coordinator) with ownership checklists so no report falls through; instant reading of all inputs/outputs and immediate reaction loops (poll intervals, event hooks, latency budgets).
5. Anti-drift rules: no metric without terminal state, no carried label without re-read, no quarter without a landed guest-side change, falsifier for every hypothesis, kill criteria for useless loops/waste.
6. Realtime control route with code (transport options ranked, auth required); drawing only after stability+realtime gates pass.
7. Risks, security caveats (insecure adb / SELinux permissive), and what would make you abandon the TCG approach entirely.

I need to cite repo files: gsi-boot-review/README.md, 01-conclusions.md, 02-failures.md, 03-successes.md, 04-recipe.md, 05-unproven.md, 06-root-causes.md, 07-quarters.md, and gsi-race/RACE.md. Quote distinctive evidence values exactly: frame sha256 values (9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771 wallpaper, 727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d gear icon, 96d564ed42db16410953c0b42a63a578d98d7d13a636d839762b183e3a215e26 F frame, 6fbad468856763c4fbef7c2e8621ceaa54ebc864a0b0a148ec78c3885328d59e G frame, 86a93fd9ab9521478786743695ba53d370141e667537eaaea5e2f1a8f7928ab0 H frame, c499a802899aaf7679371ac8000e4420d1ca7f6122d24ab6006fd5f4f5fbb7d8 I frame, c5c8ed13c339748da3aa47c1fefaa4b916214f49a22f20d7ef30b721a1ca5eab probe dialog frame, 8cc5e0b36277689bc1a3a26590a0f37c6dd6bbf5dd9f5f2d22824754e8e63a81 50736795863/50732050975 frame, b3a9ad36a41e899f02d1e1fec14aafb299deedf99caa1af6d7acff9414ed948a sampler frame, 1d5552fcc3c84ea0cbc0099e2dfb46af59e624acc5917047eb88832f1d33e76f 50827258708 home screen frame, 8e7710942b403bb4e8371ad0d06ad9c3f6b8fe2a13e749827bce6993baf0feee 50782473606 frame, a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0 build.prop sha, framework pid sequence 5874→none→8857→none→11929 run 50829786045, ANR focus state etc.)

Also exact flags: insecure_adb=1, SELinux permissive, ro.vndk.version=34, LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64, QEMU 4 cores / 8192MB ramfb (Moos), -m 4096 -smp 4 (Ins old), 12288 default, doom thresholds 900s/1800s/3600s, boot times, etc.

Code snippets: I should include concrete shell snippets, Python test snippets, QEMU command line, harness-win.sh excerpts, check.py logic, stream-gate.sh, etc. But I must be careful not to invent too much that contradicts the repos. I can reference existing files: scripts/lib.sh, scripts/vm.sh, scripts/run-pass.sh, harness-win.sh, tests/check.py, tests/check-frame.py, tests/ss-sampler/test_ss_sampler.py, tools/loki_live.py, etc.

The plan should lead to STABLE and FAST version. Stable = no framework pid change 15min after boot_completed; Settings focused 60 continuous seconds; screencap pixels show Settings surface (from 01-conclusions.md conclusion 7). Fast = boot_completed quickly, minimize TCG overhead.

Key variables to isolate (one per lane):
- ro.vndk.version=34 vs removed (ablation) — unproven cause (01-conclusions #2).
- LD_LIBRARY_PATH statsd-only vs broader (poisoning claim reported only).
- QEMU memory 4096 vs 8192 vs 12288.
- SMP 4 vs capped at nproc.
- ramfb vs virtio-gpu (removing ramfb broke UEFI boot on Moos lanes — unverified).
- disable com.android.phone (Moos-side, unverified).
- hw_timeout_multiplier (unproven as speed fix).
- insecure_adb=1 + selinux=permissive flags (root cause found by Ins: defaults off/enforcing caused adbd never starts).
- Setup wizard disabled vs enabled.
- Display: 800x500 density120 vs 1280x800.
- Stream-gate fix (e8c1ebb4 / 0405f00a).
- live_publish fix (c9e8abea).
- win-count / windows-count instrument.
- ss-sampler (pidof system_server every 2s).
- Focus probe (dumpsys window windows mCurrentFocus).
- check.py fixes (boot scoping, stream-gate last line, frame-pixel chunk chain, etc.)

Attempt matrix: I'll design lanes A1..An each changing one variable. Order by information gain:
1. Baseline lane: proven config (statsd LD + vndk34, insecure_adb=1, selinux=permissive, 8192MB, SMP4, ramfb, 800x500/d120, wizard disabled) — measure boot_completed, ANR count, framework pid stability, Settings frame.
2. vndk ablation: remove ro.vndk.version=34 (falsifier for conclusion #2).
3. LD_LIBRARY_PATH removal/broader.
4. Memory 12288 (Ins fix 9a21f23).
5. disable com.android.phone.
6. hw_timeout_multiplier off vs on.
7. ramfb removal (careful: broke UEFI on Moos — test on Ins lane only, or skip).
8. virtio-gpu vs ramfb.
9. Stream-gate fixed version (e8c1ebb4) vs old.
10. live_publish sourced fix.

Stop/continue gates with numbers: e.g., if boot_completed not reached within 900s (doom threshold) → kill lane; if ANR count > 0 in first 15min after boot_completed → stability fail; if framework pid changes → fail; if Settings not focused 60s → fail; if no pixel change within next captured frame after input → realtime fail.

Lane lifetime management: settled lanes (reached boot_completed, stable metrics) should be kept for soak, not replaced by young storm lanes. Expire only after soak or confirmed layer-settings problem.

Step zero first: rebase harness branches onto main scripts/lib.sh (feed_size) and main harness-win.sh window test (settings_resumed at line 369), re-run probe unchanged (04-recipe step zero).

Context/test/log preservation: single source of truth = shared context file (this plan) + RACE.md + gsi-boot-review evidence. Raw artifact archiving: upload all artifacts, pin refs (blobs, run ids, sha256). Suite against raw evidence: check.py reads artifacts, not summaries. Moos+Ins split: per-attempt agents, reviewer (merger != author), coordinator. Ownership checklists. Poll intervals: RACE.md says 15 seconds per turn, merge deadline 5 minutes. Quarter hours. Latency budgets: input event → visible pixel change in next captured frame (realtime criterion, unproven).

Anti-drift rules: no metric without terminal state, no carried label without re-read, no quarter without a landed guest-side change, falsifier for every hypothesis, kill criteria.

Realtime control route with code: transport options ranked: (1) adb over TCP 127.0.0.1:5555 via QEMU hostfwd (guest adbd, host key authorized — but owner-closed: never propose authorizing adb keys; so adb control is unproven and blocked by owner-closed; alternative: bridge via GitHub issue comments (LIVE-CMD), QMP, hvc console, 9p hostshare). Rank: QMP/hvc console for host→guest commands (no auth needed, QEMU controls), adb only if guest enables and key present (but never propose authorizing keys — so note as blocked). Drawing only after stability+realtime gates pass.

Risks/security: insecure_adb=1 + SELinux permissive lab only, not shippable; adb unauthorized with secure=1/debuggable=0; TCG slow (no KVM); arm64 runner ceiling 4 vCPU/16GB; drift; context loss; queueing delays; settled lanes expiring; abandon TCG if: boot_completed not repeatable within doom threshold across N lanes, framework pid churn persists, ANR storm unfixable without image modification (forbidden), or realtime control impossible via available transports.

Now, the file must be ONE comprehensive Markdown plan. It will be long. I need to be dense and concrete.

Let me draft section by section with exact citations.

Section 1: Context restated compactly + owner definitions + evidence grades, citing repo files.

- System: LineageOS 23.2 GSI (Android 16, arm64) boot/stability/realtime-control on GitHub Actions arm64 runners under QEMU TCG (no /dev/kvm). Repos: moos-labs/gsi-boot-review (review record) and moos-labs/gsi-race / ins-labs/nokia-3-2-lineageos-23-vanilla-stripped (harness, RACE.md). Image: ins-labs/lineageos-23.2-gsi-libhwui-fix v2026.05.24 byte-identical, build.prop sha256 a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0 (RACE.md identity gate). Never modify GSI image bytes.
- Owner definitions: stability = no framework pid change 15 min after boot_completed; Settings focused (not ANR dialog/NotificationShade/FallbackHome) 60 continuous seconds; screencap pixels show Settings surface (01-conclusions.md #7, proven rejected). Realtime = one input event → visible pixel change in next captured frame (01-conclusions #8, unproven; 4.4s was poll interval not latency).
- Evidence grades: proven/witnessed/reported only/unproven/inference (README.md). Every claim names grade + locator (file+line, blob, run id, sha256). Unpinned read is not evidence.
- Security provenance: insecure_adb=1 + SELinux permissive on every evidence lane; lab recipe, not shippable (README.md, 01-07).
- Key proven facts with quotes: boot config vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` + `ro.vndk.version=34` in .github/workflows/boot-test.yml branch v53-arm64 (01-conclusions #1). Repeated boot_completed, bridge issue #1 LIVE-READY (03-successes). Wallpaper frame 350725B sha256 9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771 1280x800 run 50829786045 (01-conclusions #5). Framework pid 5874→none→8857→none→11929 uptime 896–1392 run 50829786045 (01-conclusions #6). Gear PNG 16641B sha256 727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d shows single centred gear icon, no text (01-conclusions #12). check.py false-PASS kills blob 1e29023f (01-conclusions #10). lib.sh defect blob eea2b9e7bec5 line 819; fix blob 73e8649f feed_size() 813–815 (01-conclusions #9). 196s boot spread 305.570238 vs 501.549596 proven observation, cause unproven (01-conclusions #3).
- Root causes ranked (06-root-causes.md): #1 no variable isolated; #2 carried label without re-read; #3 window loop aimed at replaced framework; #4 probe output never archived/versioned; #5 feed publishing died mid-pass on non-fail-safe path.
- Quarters fix (07-quarters.md): quarter done only with same-artifact triple — one named variable, pixel verdict line for that artifact, suite line from feeding same artifact to check.py. One owner per quarter bound to deliverable hash.

Section 2: Architecture by layer.

Layers: host runner, QEMU TCG, guest init/props, framework, display/input, bridge/transport, logging, test suite. For each: exact settings/code, why, proven/unproven.

Host runner: GitHub Actions arm64, 4 vCPU / 16 GB (free public-repo ceiling, RACE.md runner resources), long-lived ~6h runners, one dedicated agent per live attempt, fast GitHub polling. No KVM → TCG only. QEMU_MEM overrides. qemu-resources.txt and qemu-cmdline.txt written into run (9a21f23). Host egress HTTP-proxy only (Moos), no UDP/raw TCP/SSH client.

QEMU TCG: qemu-system-aarch64 -machine virt -cpu cortex-a76 (model hypotheses unproven: cortex-a76/a57 A/B, SVE on/off, GICv3, tb-size — 05-unproven), -smp 4 capped at nproc, -m 8192 (Moos proven boot) / 12288 default on >=15GB host (Ins fix), ramfb (removing broke UEFI boot on Moos lanes — unverified by Ins), virtio-blk cache=unsafe/io_uring unproven, hostfwd=tcp:127.0.0.1:5555-:5555, -append androidboot.insecure_adb=1 androidboot.selinux=permissive (flags built by scripts/lib.sh from workflow inputs; defaults off/enforcing caused adbd never starts — Ins root cause, runs 50692441729/50693280783). QMP for host→guest commands (no adb key auth needed). 9p hostshare for artifacts (mkdir -p needed; path=none defect fixed).

Guest init/props: init.rc, vendor rc statsd-only LD_LIBRARY_PATH + ro.vndk.version=34 (unproven necessity — ablation lane). setup wizard disabled, provisioned settings. sys.boot_completed gate. odsign/keystore LOCKED lanes never boot (RACE.md). persist.sys.usb.config=none/adb_enabled=0 on fresh userdata (Ins defect); fix setprop service.adb.tcp.port 5555; ctl.start adbd (live lanes only, never written into image). adb key 721 bytes owner 1000:1000 mode 0640 installed (H lane) but secure=1/debuggable=0 → unauthorized; never propose authorizing keys (owner-closed).

Framework: system_server pid stability is the stability metric. system_server restarts=3, 44 crash dumps (RACE.md watchdog chain). Zygote SIGKILLs. aidl/activity missing-interface lines (symptom not cause). bootanim ctl.start markers. Proposed: count ctl.start for bootanim at stage start, quiet-window precheck 60s bounded 180s (unproven proposal).

Display/input: wm 800x500 density 120 (Moos) vs 1280x800 unscaled (Ins) — divergence never isolated. animation scales 0, kill bootanimation. screencap -d 0 invalid Display Id (disproven live). Capture gate: window belongs to real Settings component with surface; init.svc.bootanim not running; not FallbackHome; frame opened and judged before claimed (RACE.md capture gate). check-settings-png.py edge density: top_edges/bottom_edges, floor 127/127, threshold 500 separates (F 1811/1600 pass, H 1667/2051 pass, I 142/73 fail, G 0/0 fail). check-frame.py exit 0 clean page, 1 card on page, 2 no page, 3 unreadable; dialog box x368..912 y336..492 etc. Frame sha values quoted.

Bridge/transport: GitHub issue comments (LIVE-CMD/LIVE-RESULT), poll with since= (GitHub ignores sort), distinguish by run ID. Commands execute in every ready guest. trycloudflare blocked; tunnelmole page loads but VNC websocket fails; localtunnel unproven. adb LISTEN is not direct adb control (secure=1/debuggable=0 → unauthorized). adb devices -l enumerated both transports as device but all 44 getprop reads failed rc=1 error: closed (50746900288) — adbd shell closes because guest loses system_server. Realtime control route: QMP + hvc console + issue-comment bridge; adb blocked by owner-closed (never propose authorizing keys).

Logging: guest logcat forwarder must not print every line during boot (NMI dump caught Comm: printf/getprop on vCPUs). logd writes to guest file, console carries filtered tail until boot. Streams carry start/end markers; hard stop if proven stream ends after boot. stream-gate.sh guest counts HARNESS-LIVE-LOGCAT ---- stream start marker, fails if stream ended follows; sys.boot_completed is not the gate. Loki/Grafana logs (Moos). loki_live.py --run --mins --grep; cap raised to min(limit,5000); --full prints all lines. Serial.log, control.log, milestones.txt, stream-gate.state, hostshare/guest-settings.png.

Test suite: tests/check.py in moos-labs/gsi-race (shared LLM-free suite). Exit semantics: exit=1 with fail=0 skip>0 = UNPROVEN not FAILED; exit=0 only when every check passed. No skipped tests may stand; SKIP is defect to fix. Checks assert real evidence (logs, artifacts, run id), never prose substrings; --log mandatory; artifact checks required; boot_completed matched only in real form; stream-gate only as starts=<n> ends=<n> ends==0 from milestones.txt or HARNESS-STREAM-GATE line; system_server distinct-pid check fails on none gap; run-id mismatch fails; missing file is named error not traceback; frame hash/size prove identity not content → PNG check refuses to score and prints frame=human unless deterministic content check separates Settings from ANR dialog; suite must reach opposite verdicts on F (pass) and G (fail) artifacts; each check names artifact it reads; when cannot decide says so and exits non-zero. check-frame.py pixel-only. tests/check-frame.py, tests/check-settings-png.py, tests/ss-sampler, tests/win-probe, tests/live-feed-size, tests/windows-count, tests/gate-live, tests/png-line, tests/ss-sampler. New fixes landed: SKIP-exit (exit 1 when fail>0 or skip>0), boot scoping (Booting Linux|boot_completed=1, --full, truncated_by_reader), stream-gate last line decides, frame-pixel chunk chain CRC32/IDAT/IEND, focus-dialog split verdicts (modal_dialog_holds_screen, placeholder_home_holds_screen, notification_shade_holds_screen, anr_dialog_holds_screen), win-evidence last verdict requires bytes= and sha256= matching PNG, run-id standalone number, boot_completed exact-value regex, monitoring lines excluded, flash-done without image marker SKIP phase=image_no_marker_yet, boot FAIL needs timestamped evidence age>=900s after last post-flash-done boot marker.

Section 3: Sequenced execution plan.

Step zero: rebase harness branches onto main scripts/lib.sh (feed_size) and main harness-win.sh (settings_resumed line 369), re-run probe unchanged (04-recipe). Pin refs: main blob, run id.

Attempt matrix (one variable per lane), order by information gain:

Lane A (baseline): proven config. Variables: insecure_adb=1, selinux=permissive, ro.vndk.version=34, statsd-only LD_LIBRARY_PATH, -m 8192, -smp 4, ramfb, wm 800x500 density120, animation scales 0, kill bootanimation, wizard disabled, stream-gate fixed (e8c1ebb4), live_publish sourced (c9e8abea), check.py current main. Gates: boot_completed within 900s (doom 900s Moos / 1800s Ins / 3600s image-window), ANR=0 first 15min, framework pid stable 15min, Settings focused 60s, Settings frame captured (check-frame exit 0). Measurable: uptime at boot_completed, ANR count, pid sequence, frame sha256, top_edges/bottom_edges.

Lane B (vndk ablation): same as A minus ro.vndk.version=34. Falsifier for 01-conclusions #2: if boot still completes and stable, vndk34 is not the cause; if boot fails/linkerconfig crash, it is. One lane removed, one restored, same checks.

Lane C (LD_LIBRARY_PATH): statsd-only vs removed vs broader. Broader poisoning claimed reported only (02-failures M #8) — falsify with run id/line.

Lane D (memory): -m 12288 (Ins default on >=15GB) vs -m 8192. Measure boot_completed time, ANR, OOM signals (Normal zone 15,732kB vs 16,072kB low watermark from RACE.md watchdog chain).

Lane E (disable com.android.phone): setprop/disable; measure ANR phone startup, load collapse (Moos: load 26.37/21.70/14.98 → 0.50-0.89). Configuration change, not stability result (RACE.md 09:30 bullet).

Lane F (hw_timeout_multiplier): off vs on (10). F vs G: multiplier lane reached boot_completed 87s slower (RACE.md). Do not carry as speed fix.

Lane G (stream-gate): fixed gate e8c1ebb4 vs old hardstop. Target case: stream close and resume; gate must not hardstop on marker-stop after capture stage.

Lane H (live_publish): sourced vs not; artifact upload reliability.

Lane I (focus probe): dumpsys window windows mCurrentFocus/mFocusedApp per attempt; topResolvedActivity vs window list disagreement (50810873822 AM/WM disagreement unresolved). Probe: print raw dumpsys line beside marker including "none".

Lane J (ss-sampler): pidof system_server every 2s, ss-samples.txt, HARNESS-SS-TRANSITION lines, dumps on pid-set change. Measure restarts per hour.

Stop/continue gates with numbers:
- Boot gate: sys.boot_completed=1 within 900s guest (Moos doom) else kill lane (doom criteria). Image-window expiry 3600s is not a boot failure (RACE.md).
- Stability gate: ANR count must be 0 in first 15 min after boot_completed; framework pid single value for 15 min; Settings focused 60 continuous seconds; else stability fail, lane becomes soak-only or killed.
- Realtime gate: inject one input event via bridge/QMP; next captured frame must show pixel change (diff against baseline frame) within one capture interval; else realtime unproven.
- Suite gate: check.py exit 0 on the lane's raw artifact; any SKIP = defect to fix same quarter; exit=2 = no evidence input (fix input mode).
- Lane lifetime: settled lane (boot_completed + stability gate pass) kept for 6h runner life as soak; do not replace with young storm lanes (02-failures M #1). Close runner only for confirmed layer-settings problem unfixable in place (RACE.md).

Doom criteria: odsign/keystore LOCKED never boot; boot_completed not reached within 900s on 3 consecutive baseline lanes; framework pid churn >1 per 15min on 3 consecutive lanes; ANR >0 in first 15min on 3 consecutive lanes; stream-gate hardstop fires on target case twice.

Section 4: Context/test/log preservation.

- Single source of truth: this plan file + RACE.md (merged head) + gsi-boot-review evidence/artifacts.md hash table. Pinned-ref reads: every read carries ref (blob/run id/sha). Unpinned read not evidence.
- Raw artifact archiving: upload all artifacts (pass-control, serial.log, control.log, milestones.txt, hostshare/guest-settings.png, ss-samples.txt, device-props.txt, adb-image-transport.log). Never run suite against summarised evidence (02-failures M #6, I #5). Suite against raw evidence: check.py reads the actual artifact files.
- Moos+Ins split: per-attempt agents (one dedicated agent per live attempt), reviewer (merger != author, clean review round), coordinator (quarter-hour context update + test-suite discussion). Ownership checklists: each quarter record names run id + exit code + artifact read, or names the miss. Two consecutive misses on one side stop that side's claims for the quarter (RACE.md two-miss rule). No report falls through: 15-second turn reply, 5-minute merge deadline, merger != author, cross-merge rule.
- Instant reading/reaction loops: poll interval 15s per turn (RACE.md), event hooks on GitHub Actions status + issue comments, latency budget: react same pass not on schedule (RACE.md standing instructions). Quarter-hour suite run at :00/:15/:30/:45 and from start of every runner. loki_live.py poll --mins 180 --limit 2000 --full --grep 'Booting Linux|boot_completed=1'.

Section 5: Anti-drift rules.

- No metric without terminal state (boot_completed with phase gate; base-VM boot_completed is not image under test — RACE.md phase gate).
- No carried label without re-read (06-root-causes #2; re-read at pinned sha e5a7104 example).
- No quarter without a landed guest-side change (07-quarters fix; this plan: each quarter must land one change: config, harness, or suite).
- Falsifier for every hypothesis (05-unproven format: expected effect + falsifier).
- Kill criteria: useless loops (five identical clone lanes — 02-failures M #1), optimising metrics instead of guest (07-quarters verdict), acting on stale labels, clone lanes, settled lanes expiring. Metric without terminal state = not progress (RACE.md: Progress = terminal states only).

Section 6: Realtime control route with code.

Transport options ranked:
1. QMP (qemu-system-aarch64 -qmp unix:.../qmp.sock,server,nowait) — host controls guest directly, no guest auth, no adb keys. Commands: sendkey, input events via QMP? QMP has input events? QEMU QMP supports `input` events? There's `qmp` commands like `send-key` (for keyboards). For touchscreen, virtio-input? Might not be available. Rank QMP for host→guest control (reboot, powerctl, send-key).
2. hvc console (hvc-console.log) — host writes to guest console via QEMU serial/chardev; guest reads via shell. No auth.
3. GitHub issue-comment bridge (LIVE-CMD) — proven commands executed on guest root shell (03-successes). Slow (poll interval), but proven.
4. adb over TCP 127.0.0.1:5555 via hostfwd — requires guest adbd + authorized key. Owner-closed: never propose authorizing adb keys. adb_enabled=0 on fresh image; setprop ctl.start adbd live-only. Unproven control (RACE.md: adb remains unproven). Rank last / blocked.
5. trycloudflare blocked; tunnelmole VNC websocket fails; localtunnel unproven — not for control.

Code: QMP command example: `echo '{"execute":"send-key", "arguments": {"keys": ["KEY_HOME"]}}' | socat - UNIX-CONNECT:/path/qmp.sock`. hvc console write via QEMU chardev stdio/pipe. Bridge: `gh issue comment <repo> <issue> --body "LIVE-CMD seqNNN <cmd>"`; poll `gh issue comment list --since`.

Auth required: none for QMP/console/bridge (QEMU host controls). adb requires host public key in /data/misc/adb/adb_keys (never propose — owner-closed). SELinux permissive + insecure_adb=1 lab only.

Drawing only after stability+realtime gates pass: drawing app install + stickman draw via control + screenshot timed (RACE.md goal) — last in order (stability first, realtime second, drawing last). Do not draw before gates pass.

Section 7: Risks, security caveats, abandon criteria.

- insecure_adb=1 + SELinux permissive: lab recipe, not shippable (README.md). adb unauthorized with secure=1/debuggable=0. Never modify GSI image bytes. No KVM/paid/x86/phone hardware/rooting/Magisk/carrier.
- TCG performance: boot 297–954s arm64 measured; 900s doom can kill lane about to boot; 3600s image-window expiry not failure.
- Drift/context loss: documented weaknesses. Mitigations: pinned refs, quarter records, two-miss rule, merger != author.
- Abandon TCG entirely if: (1) boot_completed not repeatable within doom threshold across 5 consecutive baseline lanes; (2) framework pid churn persists (>1 change per 15min) after framework-restart quiet-window precheck implemented and tested; (3) ANR storm at startup unfixable without modifying GSI image bytes (forbidden) or disabling core services (changes test conditions); (4) realtime control impossible via QMP/console/bridge within one capture interval after 10 lanes; (5) runner ceiling (4 vCPU/16GB) makes TCG too slow for any stable sub-900s boot and no free alternative exists.

Now I need to write this as one Markdown file. It will be very long. I should include code blocks with exact commands.

I must be careful: "Label every claim proven / unproven-with-falsifier." So every factual claim should have a grade tag like [proven: 01-conclusions.md #1] or [unproven: falsifier = ...]. I'll use a consistent notation: [GRADE: source]. For unproven, include falsifier.

Also "cite repo files by name for every factual claim" — so I must reference file names like gsi-boot-review/01-conclusions.md, gsi-race/RACE.md, scripts/lib.sh, etc.

Let me now write the file. I'll aim for density. Use tables where helpful. Include exact code snippets.

Given the enormous size of the source material, my plan will be long but structured. Let me write it.

I'll structure with H1 title, then sections 1-7 as H2s, with subsections.

Let me draft carefully, quoting exact evidence values:

- Wallpaper: sha256 9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771, 350725B, 1280x800, run 50829786045 [proven: gsi-boot-review/01-conclusions.md #5].
- Gear: sha256 727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d, 16641B, single centred gear icon, no text [proven: #12].
- F frame: sha256 96d564ed42db16410953c0b42a63a578d98d7d13a636d839762b183e3a215e26, 42072 bytes, 1280x800, About device page [proven: RACE.md F/G pair].
- G frame: sha256 6fbad468856763c4fbef7c2e8621ceaa54ebc864a0b0a148ec78c3885328d59e, 16917 bytes, ANR dialog [proven: RACE.md].
- H frame: sha256 86a93fd9ab9521478786743695ba53d370141e667537eaaea5e2f1a8f7928ab0, 42921 bytes [proven: RACE.md].
- I frame: sha256 c499a802899aaf7679371ac8000e4420d1ca7f6122d24ab6006fd5f4f5fbb7d8, 7297 bytes, blank [proven: RACE.md].
- Probe dialog frame: sha256 c5c8ed13c339748da3aa47c1fefaa4b916214f49a22f20d7ef30b721a1ca5eab, 50338 bytes, page under dialog [proven: RACE.md].
- 50736795863/50732050975 frame: sha256 8cc5e0b36277689bc1a3a26590a0f37c6dd6bbf5dd9f5f2d22824754e8e63a81, 47337 bytes, Settings About under System UI dialog [proven: RACE.md].
- Sampler frame: sha256 b3a9ad36a41e899f02d1e1fec14aafb299deedf99caa1af6d7acff9414ed948a, 48137 bytes, window_verdict_state=missing [proven: RACE.md].
- 50827258708 frame: sha256 1d5552fcc3c84ea0cbc0099e2dfb46af59e624acc5917047eb88832f1d33e76f, 351246 bytes, home screen teal gradient, not Settings [proven: RACE.md correction 21:50].
- 50782473606 frame: sha256 8e7710942b403bb4e8371ad0d06ad9c3f6b8fe2a13e749827bce6993baf0feee, 48495 bytes, accepted by size floor, pixels not opened [proven: RACE.md 13:30].
- build.prop sha256 a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0 [proven: RACE.md identity gate].
- Framework pid sequence 5874→none→8857→none→11929, uptime 896–1392, run 50829786045 [proven: 01-conclusions #6].
- Boot spread 305.570238 vs 501.549596 (196s) [proven: 01-conclusions #3].
- Watchdog chain: sysrq triggers 494.35s/494.39s/495.50s; zygote SIGKILL 499.814 pid 2061, SIGABRT 833.774 pid 4138, SIGKILL 1109.058 pid 6679; system_server restarts=3, 44 crash dumps; Normal zone 15,732kB vs 16,072kB low watermark [proven: RACE.md].
- system_server restarts on 50714490163: 1446 uptime=245, none uptime=498, 3173 uptime=529 [proven: RACE.md].
- 50746900288: adb devices -l enumerated both transports as device, 44 getprop reads failed rc=1 error: closed; system_server lost between uptime 1500 and 1512 [proven: RACE.md].
- 50810873822: boot_completed=1 waited=605s uptime=755 (line 17441) vs guest kernel 745.424570 (line 17143); attempt 8-18 window lines quoted verbatim [proven: RACE.md].
- 50827258708: boot_completed=1 waited=535s uptime=657, BOOTANIM-SVC state=stopped waited=92s uptime=807, frame 351246 bytes sha256 1d5552fcc3c84ea0cbc0099e2dfb46af59e624acc5917047eb88832f1d33e76f at uptime=1145, home screen not Settings [proven: RACE.md].
- 50799549366: two system_server deaths (514.911653, 802.237870), RCU stall sysrq 791.985980, zygote 3162 SIGKILL 802.237870, zygote 5559 starts 804.980232 [proven: RACE.md 15:15].
- 50829786045: 18 window attempts across three framework lifetimes pids 5874, 8857, 11929; wallpaper frame 350725B sha256 9b08219e... [proven: RACE.md 22:45 + 01-conclusions].

QEMU flags exact:
- Moos: QEMU 4 cores / 8192MB ramfb [proven: 04-recipe configuration].
- Ins old: -m 4096 -smp 4 hardcoded scripts/vm.sh L96-99 [proven: RACE.md runner resources].
- Ins fix 9a21f23: guest memory default 12288 on >=15 GB host, 6144 on >=7 GB, 4096 below, QEMU_MEM overrides, -smp capped at nproc, qemu-resources.txt/qemu-cmdline.txt written [proven: RACE.md].
- Hostfwd: tcp:127.0.0.1:5555-:5555 [proven: RACE.md adb section].
- Flags: androidboot.insecure_adb=1 androidboot.selinux=permissive built by scripts/lib.sh from workflow inputs; defaults off/enforcing [proven: RACE.md 12:45 Ins root cause].

Suite commands exact:
- python3 tests/check.py --side ins --run <id> --race RACE.md --log <serial.log> --png <guest-settings.png> --milestones <milestones.txt> [proven: RACE.md 06:00 suite record].
- New: tests/check.py --side moos --run <id> --race <merged RACE> --log <log> with loki_live.py --run <run> --mins 180 --limit 2000 --full --grep 'Booting Linux|boot_completed=1' [proven: RACE.md 18:30/19:15/19:45/20:00/20:30/20:45/21:00/21:15/21:30/21:45/22:15/22:30/22:45 suite records].

loki_live.py: tools/loki_live.py (added in PR #74), cap min(limit,5000), credential from env/key file, no secret in repo [proven: RACE.md 19:15].

Now write the plan. I'll include a "claim grade" convention line early.

Given length constraints of the response, I need to be comprehensive but the response can be long. Let me write it now.

I'll write it as a single markdown file content. Use code fences. Use tables for attempt matrix.

Let me make sure I don't violate: "never propose authorizing adb keys (owner-closed)" — I will explicitly state adb key authorization is prohibited and adb control remains unproven/blocked. "No KVM" — TCG only. "no x86" — arm64 only. "never modify GSI image bytes" — state explicitly.

Also "No general advice" — every section must be concrete.

Let me write.

I'll include:

- Title: STABLE+FAST GSI TCG Control Plan — moos-labs/gsi-race + gsi-boot-review
- Convention: [proven: file#n], [unproven: falsifier=...], etc.

Section 1: Context & owners & evidence grades.
Section 2: Architecture by layer (8 layers) with settings/code/why table + code snippets.
Section 3: Sequenced execution plan (step zero, attempt matrix table, gates with numbers, doom criteria, lane lifetime).
Section 4: Preservation & Moos/Ins split (SSOT, archiving, pinned reads, agent split, checklists, poll intervals/hooks/latency).
Section 5: Anti-drift rules (numbered, with kill criteria).
Section 6: Realtime control route (ranked transports, code, auth, drawing gate).
Section 7: Risks/security/abandon criteria.

Let me now write the actual content. I'll be dense.

For code snippets, include:

QEMU launch (example):
```
qemu-system-aarch64 -machine virt,accel=tcg -cpu cortex-a76 -smp 4 -m 8192 \
  -drive if=none,file=lineage.img,id=disk -device virtio-blk-pci,drive=disk \
  -device ramfb -display none \
  -chardev socket,path=qmp.sock,server,nowait,id=qmp0 -mon chardev=qmp0,mode=control \
  -chardev socket,path=hvc.sock,server,nowait,id=hvc0 -device virtconsole,chardev=hvc0 \
  -netdev user,id=net0,hostfwd=tcp:127.0.0.1:5555-:5555 -device virtio-net-pci,netdev=net0 \
  -append "androidboot.insecure_adb=1 androidboot.selinux=permissive console=hvc0"
```
Note: accel=tcg explicitly (no KVM). This is an example; actual harness scripts/vm.sh owns it. I'll mark as [unproven: example command, must be validated against scripts/vm.sh L96-99].

Guest init vendor rc snippet:
```
export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64
setprop ro.vndk.version 34
```
[proven: 04-recipe configuration; unproven necessity — ablation Lane B].

check.py gate pseudocode:
```
if fail > 0 or skip > 0: exit 1  # UNPROVEN, not FAILED
exit 0 only when every check passed
```
[proven: RACE.md suite exit reading 18:30; SKIP-exit fix PR #70 blob 8a53987f].

stream-gate.sh:
```
# guest: count HARNESS-LIVE-LOGCAT ---- stream start markers in hvc-console.log
# fail if a ---- stream ended follows the last start
# sys.boot_completed is NOT the gate
```
[proven: RACE.md stream-gate gate mechanism; fix e8c1ebb4 / 0405f00a].

Focus probe:
```
dumpsys window windows | grep -E 'mCurrentFocus|mFocusedApp|topResumedActivity'
```
print raw line beside marker including "none" [unproven: probe lane 50829786045; <id-redacted> prints "Unknown command: is-user-unlocked" — field unusable until fixed].

ss-sampler:
```
while true; do pidof system_server >> ss-samples.txt; ...; sleep 2; done
```
[proven: RACE.md sampler lane 50758454986; tests/ss-sampler/test_ss_sampler.py 6/6].

Now the attempt matrix table:

| Lane | Variable (one only) | Base config | Falsifier / gate | Priority |
| A | none (baseline) | proven config | boot≤900s, ANR=0 15m, pid stable, Settings frame exit 0 | 1 |
| B | remove ro.vndk.version=34 | A | boot fails/linkerconfig crash → vndk34 causal; else not | 2 |
| C | LD_LIBRARY_PATH removed/broader | A | broader poisons keymint/vold loops → revert; else keep statsd-only | 3 |
| D | -m 12288 | A (-m 8192) | OOM/
