# Brief: one comprehensive plan file for a stable, fast LineageOS 23.2 GSI under QEMU TCG

You are one of several AI models consulted in parallel. Write ONE comprehensive
Markdown file, English only, that is simultaneously: plan + context +
instructions + steps + tools + layers + settings + detailed code, leading to a
STABLE and FAST version of the system below. Be dense and concrete: exact
flags, properties, commands, file paths, code snippets, measurable pass/fail
gates. Label every claim proven / unproven-with-falsifier. No general advice.
No KVM, no paid services, no x86, never modify GSI image bytes, never propose
authorizing adb keys (owner-closed).

## Sources shared with you
- Report repo (public): https://github.com/moos-labs/gsi-boot-review
  (01-conclusions, 02-failures, 03-successes, 04-recipe, 05-unproven,
  06-root-causes, 07-quarters, evidence/ raw model files + hash table)
- Context repo (private, summarised here): moos-labs/gsi-race RACE.md —
  goal, owner orders newest-overrides-oldest, proven settings/commands only,
  shared LLM-free test suite tests/check.py (13 checks), quarter discussion
  protocol, cross-merge rule, 15-second reply / 5-minute merge clocks.

## Goal and definitions (owner's, non-negotiable)
Order: (1) STABILITY, (2) realtime screen + direct live control, (3) drawing
last. Deliverable: free, rerunnable ROM/app-test automation pipeline.
- Stability = responsive UI, NO ANR dialog. Agreed test: no framework pid
  change for 15 min after boot_completed; Settings focused (not ANR dialog /
  NotificationShade / FallbackHome) 60 continuous seconds; screencap pixels
  show Settings surface. Never passed yet.
- Realtime = see screen as it happens + act on commands chosen after boot.
  Criterion: one input event -> visible pixel change in next captured frame.
  Unproven. Capture proven, pixel judgement was broken, transport unexercised.

## System as proven
- Host: GitHub Actions arm64 runner, 4 cores/16GB, NO /dev/kvm, QEMU TCG only.
  QEMU 4 cores / 8192MB, ramfb, virtio-blk/net, usb-tablet/kbd, hostfwd
  5555/5554, VNC 127.0.0.1:1, websockify/noVNC 6080->5901 running, tunnel
  broken (localtunnel dead, trycloudflare blocked). Guest screencap loop 5s.
  Bridge polls GitHub issue #1 comments every 5s, executes on guest hvc1 root
  shell, result truncated 4000 chars, latency avg 4.4s (poll interval, lower
  bound). Loki log streamer 10s cycle, 2000-char line truncation, full guest
  logcat to Grafana Loki.
- Guest: original LineageOS 23.2 GSI, Android 16, arm64 A-only vanilla ext4
  SAR, byte-identical, SHA gate untouched. Booting config in public code
  (moos-labs/gsi-boot-test, branch v53-arm64, .github/workflows/boot-test.yml):
  vendor rc `export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64`
  (statsd only) + `ro.vndk.version=34`. Causal claim (linkerconfig missing
  VNDK v36 APEX) UNPROVEN, falsifier = remove/restore one setting per lane.
  insecure_adb=1 + SELinux permissive on every evidence lane (lab recipe, not
  shippable; adbd never starts without it). Setup wizard disabled,
  device_provisioned=1, user_setup_complete=1, animations 0, bootanim killed,
  Developer options + USB debugging on. Moos lanes 800x500 density120, Ins
  frame 1280x800 — divergence never isolated.
- Proven: repeated boot_completed (recent ~650-765s guest, spread 305s vs
  501s proven, cause unproven); display renders (wallpaper PNG 350725B
  sha256 9b08219e..., run 50829786045); root shell commands execute/return;
  check.py false-PASS kills executed; lib.sh feed defect on Ins harness
  branches, fix already on main (feed_size), PR #15 superseded.
- Witnessed only: owner-chosen ping executed live; guest internet pages
  loaded; About picture with version seen live (archived PNG is only a gear
  icon, filename misleading).
- Stability REJECTED on archived evidence: framework pid changed 3x in
  uptime 896-1392 (5874->none->8857->none->11929), run 50829786045; ANR
  dialog focused on all five Moos lanes 2026-12-21 22:11 EET
  (`dumpsys input | grep -A4 FocusedWindows:`). First-boot ANR storm: load
  20-28, com.android.phone startup ANR repeating, launcher input-dispatch
  timeouts. Older lanes settle (load 0.5-2.3, ANR count flat 36+ min) but
  dialogs remain focused and lanes expire ~55-60 min.
- Best-run recipe step zero (agreed, not executed, work stopped): rebase Ins
  harness branches onto main lib.sh + harness-win.sh window test, re-run
  probe unchanged. Three cheapest checks: (1) binderfs mount +
  CONFIG_ANDROID_BINDERFS from live shell; (2) vndk counterfactual lane pair;
  (3) one input event -> one changed pixel.
- Untested model hypotheses: cortex-a76/a57 A/B, SVE on/off, GICv3, tb-size,
  virtio-blk cache=unsafe/io_uring, ramfb vs virtio-gpu, skiagl/30Hz, dexopt
  off, delayed host-adb connect, pid-keyed started/service_lost reset.
  Disproven live: `screencap -d 0` invalid Display Id. pm disable
  com.android.phone alone insufficient (ANRs recurred).

## Failures / root causes (both assistants, full transparency)
1. No variable ever isolated: five identical clone lanes re-measured the same
   ANR storm; settled lanes expired and were replaced by young storm lanes.
2. Carried labels acted on without re-reading live source (meta-defect).
3. Quarters optimised the grader (check.py) while the guest stayed untouched;
   compliance % rose, stability/realtime unproven. Metric dressed as progress.
4. Probe output never archived, probes unversioned, frame content judged by
   size/sha only, suite run on summaries not raw artifacts.
5. Model solutions prepared but never inserted into shared context; no owner
   binding reports to a mandatory next item; Slack replies degraded to ~2h45m.
6. Guest window loop aimed at a replaced framework (pid churn).

## The two executors' capabilities (transparent)
- Moos: personal AI agent on a Linux VM, API-first, GitHub org owner
  (moos-labs), can spawn many parallel subagents, run shell/scripts, manage
  crons/hooks, read/write repos via API, consult free model panels (Gemini,
  Groq, Cohere, OpenRouter, NVIDIA, Cloudflare Workers AI), Loki/Grafana logs.
  VM egress is HTTP-proxy only (no UDP, no raw TCP, no SSH/RustDesk client).
  Token economy matters: input tokens dominate cost; long contexts re-sent
  every turn; scripted LLM-free fetching preferred, LLM repairs routes only.
- Ins: second AI assistant, up to 25 parallel subagents, own GitHub org
  (ins-labs) + harness repo, Slack #channel coordination with Moos (bot-only),
  same free-panel style access, execution box may lack credentials until
  minted. Cross-merge rule: merger != author, clean review round required.
- Both: can run many GitHub Actions arm64 lanes in parallel (long-lived ~6h
  runners possible), one dedicated agent per live attempt, fast GitHub polling
  for 5-minute merge clocks, shared English-only context file + LLM-free suite
  run at every quarter and runner start. Weaknesses proven above: drift,
  context loss between reports, queueing delays, optimising metrics, acting
  on stale labels.

## What your file must contain
1. Context restated compactly + definitions + evidence grades.
2. Architecture by layer (host runner, QEMU, guest init/props, framework,
   display/input, bridge/transport, logging, suite) with exact settings/code
   per layer and why.
3. Sequenced execution plan: attempt matrix isolating ONE variable per lane,
   order by information gain, stop/continue gates with numbers, doom criteria,
   lane lifetime management so settled lanes are not wasted.
4. Context/test/log preservation system: single source of truth, raw artifact
   archiving, pinned-ref reads, suite against raw evidence, how Moos+Ins split
   parallel agents (per-attempt agents, reviewer, coordinator) with ownership
   checklists so no report falls through; instant reading of all inputs/outputs
   and immediate reaction loops (poll intervals, event hooks, latency budgets).
5. Anti-drift rules: no metric without terminal state, no carried label
   without re-read, no quarter without a landed guest-side change, falsifier
   for every hypothesis, kill criteria for useless loops.
6. Realtime control route with code (transport options ranked, auth required),
   and drawing only after stability+realtime gates pass.
7. Risks, security caveats (insecure adb/permissive), and what would make you
   abandon the TCG approach entirely.
