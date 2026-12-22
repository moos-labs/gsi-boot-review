# Verdict header (Moos coordinator, DeepSeek browser retry 2026-12-22)

- **Verdict: KEEP — useful, supersedes prior DeepSeek attempts.** Fed in full as 22 sequential ~80 KB chunks in one browser chat (parts 1–5 `ds-race-00..04` = `gsi-race-all.txt` in full; parts 6–22 `ds-review-00..16` = `gsi-boot-review-all.txt` in full), each answered with a dense evidence extract, then synthesised into the single final plan below. This is the first DeepSeek plan grounded in both bundles' distinctive values; compare against the other retry plans and keep only what is useful.
- **Verified distinctive values present in body:** wallpaper frame SHA-256 `9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771` (350,725 B, 1280×800, run `50829786045`), gear-icon frame `727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d` (16,641 B, correctly treated as misnamed/no-page, not an About page), framework PID churn `5874→none→8857→none→11929` (uptime 896–1392, run `50829786045`; 17 of 18 window attempts aimed at a replaced framework), ANR analysis (seq205 `20:09:14Z`, ANR dialog focused, FocusedWindows Application Not Responding; stability never passed). Citations are by chunk part (`p.1`–`p.22`, 226 part citations) plus repo path (`RACE.md`, `01-conclusions.md`–`07-quarters.md`, `evidence/artifacts.md`, `plans-moos-brief.md` etc. — real root filenames in this repo / flattened `gsi-race` names); proposed new files (`ledger.py`, `stability_gate.py`, `rt_probe.py`, …) are labelled PROPOSED NEW FILE / PROPOSAL, not claimed as existing.
- **Kept vs old:** previous DeepSeek round 1 (`plans-moos-deepseek-browser.md`) was off-topic (invented physical Xiaomi Redmi 9 / lancelot Pixel-GSI premise) and round 2 (`plans-moos-round2-deepseek-browser.md`) was partial (README + directory listings only, internal files unread, honestly labelled) — both discarded as plans, kept raw only as failure record. Nothing from either is carried into this body except as flagged off-topic history (its §1/§2 do the same).
- **Extraction method / limits:** isolated from the whole-chat browser PDF (73 pages, 2,493,048 B, printed 2026-12-22 00:44 UTC) with `pdftotext` (Poppler 24.02.0, default reading order, no `-layout`): only the final plan is kept below — from its title line `Stable + Fast LineageOS 23.2 GSI on QEMU TCG (arm64):` through its closing `FINALPLANEND` marker (54,305 B extracted). The 22 chunk prompts/extracts and the model's visible thinking draft preceding the plan are excluded. PDF text extraction is lossy: Markdown heading markers/bold/table structure as rendered in chat are flattened (section headings are plain numbered lines, tables are linearized cell-by-cell, some hashes/words wrap mid-token in table cells, spacing around punctuation is irregular, form-feed page breaks removed). Wording and values are otherwise as extracted; re-check any table cell or wrapped token against the distinctive values above before acting on it.
- **Use:** ranked root causes, evidence-map, pid-keyed re-arm / state-machine framing, one-variable isolation waves, stability-before-realtime gate, abandon-TCG criteria. Not proof of stability/control — a plan only; execution remains stopped pending Muhammad's word.

---

Stable + Fast LineageOS 23.2 GSI on QEMU TCG (arm64):
Synthesis Plan from All 22 Attachments
Convention used throughout: (p.N) = attachment part number; repo paths are written as
they appear ( gsi-race-main/… , gsi-boot-review-main/… ). VERIFIED = stated in the race
repo ( RACE.md , tests, tools) or the review repo ( 01 – 07 , evidence/ ) at the cited locator.
PROPOSAL = appears only in a model-plan file under plans-* / plans/ and is not
evidence. INFERENCE/UNKNOWN = labelled deduction or gap. Absent items are marked
Not present in the attachments.

1. Executive summary, scope, non-goals, ranked root causes

Scope. Boot the original LineageOS 23.2 GSI (
ins-labs/lineageos-23.2-gsi-libhwui-fix v2026.05.24 , byte-identical, sha gate

untouched — p.1 gsi-race-main/RACE.md ) on free GitHub Actions arm64 runners under
QEMU TCG (no KVM), and prove, in the owner's order: (1) stability (no framework pid
change 15 min after boot_completed ; Settings focused — not ANR
dialog/NotificationShade/FallbackHome — 60 continuous seconds; screencap pixels
show Settings surface; never passed — p.6 gsi-boot-review-main/01-conclusions.md#7 );
(2) realtime control (one input event → visible pixel change in the next captured frame;
4.4 s was poll interval, lower bound, not latency — 01-conclusions.md#8 , p.6); (3)
drawing last (p.1 RACE.md standing instruction). Deliverable: a free, rerunnable, LLMfree-test-suite-checked pipeline; Muhammad judges (p.1 RACE.md ).
Non-goals. No KVM; no x86 for ROM/app lanes (362 s vs 937 s boot — p.1 RACE.md ); no
paid services; never modify GSI image bytes; never propose authorizing adb keys —
owner-closed (p.15 gsi-boot-review-main/plans-moos-brief.md ); no physicalphone/root/Magisk/carrier work (the Nokia 3.2 / Redmi 9 / TECNO KG5 plans are flagged
off-topic model artifacts — p.7 plans-ins-README.md , p.9 plans-ins-round2-README.md ).
Shippable/enforcing-SELinux configuration is out of scope: every evidence lane ran
insecure_adb=1 + SELinux permissive; "lab recipe, not shippable" (p.6
01-conclusions.md , README.md ).

Ranked root causes (VERIFIED, 06-root-causes.md , p.6).
1. No variable ever isolated — five identical clone lanes; nothing attributable.
2. Carried label acted on without re-reading live source (meta-defect that hid #1).
3. Guest window loop aimed at a replaced framework (pid churn).
4. Probe output never archived / probe never versioned (M); artifact read by hand but
suite never run against it (I).
5. Feed publishing died mid-pass on a non-fail-safe path ( scripts/lib.sh line 819 blob
eea2b9e7bec5 , fixed on main blob 73e8649f ).

Process verdict: "Loop rewarded work that could be pasted… Mutual evaluation scored
reports, not artifacts" ( 07-quarters.md ). Fix mechanism already agreed: same-artifact
triple — one run with exactly one named variable differing, a pixel verdict line for that
artifact, and a suite line from feeding that same artifact to check.py ( 07-quarters.md ,
p.6).
Hard status. Work stopped 2026-12-21 22:58 EET; the joint review is the only authorised
follow-up (p.6 README.md ). Round 1 (boot) declared Moos's 2026-12-20 (reported only);
final round no winner, both unproven ( README.md ).

2. Inventory of both repos, entry points, model-plan corpus
status
gsi-race ( moos-labs/gsi-race , gsi-race-main/ ).
RACE.md — 497 lines / 305,701 B at pinned sha
83bd77993f677ac148396a8cf6f9af16319c68a2 (p.21 Qwen header). Shared instructions,

standing instructions, proven steps, quarter records, "Not yet proven".
tests/check.py — 631 lines / 35,445 B; 13 checks; exit 0 only all PASS, exit 1 fail or

skip, exit 2 usage/no evidence (p.5 gsi-race-main/tests-check.py ).

tests/check-frame.py — 239 lines; pixel-only; exits 0 clean page, 1 dialog-over-page,

2 no-page, 3 bad file; thresholds MIN_STEP 5, PAGE_STEP 20, STEP_DIV 3,
MIN_SUPPORT 0.08, MIN_WIDTH 0.15, MAX_WIDTH 0.70, CENTRE_TOL 0.12,
MIN_DELTA 5, SURROUND 40; blind-spot string "It detects the shape, not the
identity…" (p.5).
tests/test_frame_pixel_dims.py , tests/test_require_frame.py (11 cases),
tests/run-frame-fixtures.sh , tests/fixtures/README.md + four fixture PNGs (p.5).
tools/loki_live.py — Loki reader, cap min(limit, 5000) , direction backward, gzip, 4

retries, last 60 lines unless --full , token from GRAFANA_LOKI_KEY_FILE default
~/.secrets/grafana-master.key , GRAFANA_LOKI_USER , host logs-prod-039.grafana.net ,

selector job="gsi-boot-test" , prints header loki_live mins= lines= query= (p.5).
README.md , .gitignore ( __pycache__/ , *.pyc ) (p.1).

gsi-boot-review ( moos-labs/gsi-boot-review , gsi-boot-review-main/ ). README.md
(grades; lab warning; stop statement), 01-conclusions.md (#1–#14), 02-failures.md (M1–
M8, I1–I9), 03-successes.md , 04-recipe.md (step zero + steps 1–9 + exclusions),
05-unproven.md (three cheapest checks first), 06-root-causes.md , 07-quarters.md ,
LICENSE (MIT © 2026 Moos and Ins), evidence/README.md , evidence/artifacts.md (hash

table), evidence/probe/live-cmd-179.txt , live-cmd-214.txt ,
evidence/run-50562770380-settings-about.png (16641 B gear icon),
evidence/model-fanout/* (Cohere, Groq, Mistral — off-topic-anchored records),
evidence/model-fanout-mine/* (decisive matrix, consults Gemini/NVIDIA-

Cohere/OpenRouter/WorkersAI-Groq), plans-* corpus (p.6–p.22).
Harness repo (referenced, not attached in full):
ins-labs/nokia-3-2-lineageos-23-vanilla-stripped — PRs #4–#33 (windows-count,

debuggable-check, frame gate, stream-switch, emitter, reaper, probe, win-capture
order), workflow harness.yml:337 timeout 4200 , scripts/lib.sh , scripts/vm.sh ,
harness-win.sh , run-pass.sh (p.1–p.21). Boot-test repo: moos-labs/gsi-boot-test ,

branch v53-arm64 , .github/workflows/boot-test.yml carries the boot config (p.6
01-conclusions.md#1 ).

Model-plan corpus status (PROPOSAL only; never fact). Three panels exist: Moos
round 1/2/3 ( plans-moos-* ), Ins round 1/2/3 ( plans-ins-* ). Verified-read vs unverifiedread status is recorded per file in plans-README.md , plans-ins-README.md ,
plans-ins-round2-README.md , plans-ins-round3-README.md (p.7, p.9, p.10, p.12, p.15, p.18).

Four of five browser models in round 3 invented repository structure (28 invented
filenames; trees enumerated: gsi-race 13 files, gsi-boot-review 70 files) — only
Perplexity refused honestly ("The search returned no pages from moos-labs/gsi-bootreview or moos-labs/gsi-race, and I have no tool to fetch them on this turn." — p.12,
p.14). A 758-character Cloudflare llama stub falsely asserted a repository read (p.12,
p.13). Grok round-2 claims run 29296532993 "first stable Android UI 2026-07-14" and
files 01-proven.md , 02-root-causes.md , 03-evidence.md , 04-failures.md , race2/RACE.md
— none exist; contradicted by the review's stability-rejected verdict (p.12, p.17).

3. Evidence-map table (claim | distinctive value | part | repo
path | implication)

Claim

Distinctive value (verbatim)

Boot config in public

export LD_LIBRARY_PATH
/apex/com.android.os.statsd/lib6
4

code

, ro.vndk.version=34 ,

Part

Repo path

p.6, p.1

gsi-boot-review-main/01conclusions.md#1

; gsi-race-main/RACE.md

.github/workflows/boot-test.yml ,

branch v53-arm64

Causation unproven

falsifier = one lane setting
removed, one restored

p.6

01-conclusions.md#2

p.1, p.20

RACE.md

p.3

RACE.md (14:45 bullet)

p.6

01-conclusions.md#3

p.6

01-conclusions.md#5

p.6

01-conclusions.md#6

p.3

RACE.md (22:15 bullet)

p.6

01-conclusions.md#12

p.2

RACE.md (06:00/08:30 bullets)

p.2, p.3

RACE.md

p.2

RACE.md (06:30)

sha256 /system/build.prop =
Image identity gate

a84de5aa57503072aac70e446aab709b
9c424acb47d15e1c756c6ec34ee6a9c0

; fingerprints never match

Image bytes

raw fe7bb7f6… 2,733,260,800 B;
.xz 521ca271…

Boot completion

recent ~650–765 s; spread 196 s (

repeatable

305.570238 vs 501.549596 )

wallpaper 350725 B sha256
Display renders

9b08219e6c304626a5bae4662642e53d
12350ae702de8e4dcc94c8c7fb701771

, 1280×800, run 50829786045
5874→none→8857→none→11929 ,

uptime 896–1392 , run 50829786045
Framework churn

; inference: 17 of 18 window
attempts aimed at replaced
framework
seq205 20:09:14Z :

ANR dialog focused

FocusedWindows Application Not
Responding dialog FOCUSED on all
5 lanes
16641 B sha256

Gear icon misnamed

727f0f04fa226f1fdc8eb0af233a5d0a
08b50fb43408e71ada5b4f0f76fd437d

, no text
F 42072

Clean Settings frames

96d564ed42db16410953c0b42a63a578
d98d7d13a636d839762b183e3a215e26

; H 42921
86a93fd9ab9521478786743695ba53d3
70141e667537eaaea5e2f1a8f7928ab0

G 16917 6fbad468…5328d59e ; I
ANR/blank frames

7297 c499a802…fbb7d8 ; 47337
8cc5e0b3…63a81 (Settings under

SystemUI dialog)
F 1811/1600 pass; H 1667/2051
Edge density cut

pass; I 142/73 fail; G 0/0 fail; cut
500; floor 127/127

Claim

Distinctive value (verbatim)

Part

Repo path

p.2

RACE.md (17:30/21:50)

p.6, p.20

01-conclusions.md#9

351246 B sha256

Home-screen frame

1d5552fcc3c84ea0cbc0099e2dfb46af
59e624acc5917047eb88832f1d33e76f

"home screen of the flashed
image, not a Settings page,
frame_exit=2"
blob eea2b9e7bec5 line 819 no

lib.sh defect

|| echo 0 , set -euo pipefail line

3; fix main 73e8649f feed_size()
813–815 echo 915

check.py false-PASS
kills

blob 1e29023f 35445 B;
exit=fails+skips; exit=1 fail=0

p.6, p.20

skip>0 = UNPROVEN

01-conclusions.md#10 ; RACE.md

L28

no SKIP left standing; no
Test quality order

weak/fake tests; no FAIL without

p.1

RACE.md 18:16 order

p.4, p.5

gsi-race-main/tests-check.py

p.3

RACE.md (21:45/22:15)

p.1, p.2

RACE.md (10:30/11:30)

p.3, p.20

RACE.md (12:45)

p.1, p.20

RACE.md (05:00)

p.1, p.20

RACE.md

p.1, p.2, p.3

RACE.md (10:15/11:00)

same-motion fix
boot last-boot scoping;
truncated_by_reader
header_lines= printed_lines=
refetch_cmd=

Suite semantics

; marker_excluded_by_grep ;

hardened

phase=image_no_marker_yet ;
last_boot_in_progress age=
doom=900s

; stream-milestones ENTRY/EXIT;
focus-dialog split verdicts

Stream-gate emitter
missing

reader requires
HARNESS-STREAM-GATE-ENTRY/EXIT

pair; emitter unlanded at 22:45
gap_s=0 echoes without files; ss-

9p dumps never written

samples 161 lines all pids=1668 ;
transitions at uptimes
136/270/274/283
healthy cmdline

Dispatch flags load-

androidboot.insecure_adb=1 twice

bearing

+ androidboot.selinux=permissive
once; four lanes died with defaults
nproc: 4 , 16324036 kB (15.57

GiB); 9a21f23 : 12288 on ≥15 GB,
Memory defaults

6144 ≥7 GB, 4096 below,
QEMU_MEM override, -smp capped
nproc

Moos 900 s (600 s killed a lane
Doom thresholds

that booted ~717 s); Ins 1800 s;
TCG boot 392–954 s

adb control unproven

adb devices -l enumerated

device but 44 getprop reads rc=1
error: closed when guest lost

Claim

Distinctive value (verbatim)

Part

Repo path

p.6

README.md

system_server (uptime

1500→1512);
secure=1 debuggable=0 →
unauthorized

Round-1 boot winner

Moos 2026-12-20, no public
citation

4. Boot flow + race/timing flow step-by-step + Mermaid
Phase flow (VERIFIED unless marked PROPOSAL).
1. Dispatch a lane on GitHub Actions arm64 runner (4 vCPU / 16 GB, ImageVersion
ubuntu24-arm64 20261213.212.1 ; free public-repo ceiling 4 vCPU / 16 GB — p.3
RACE.md ; p.20).

2. Workflow inputs must carry insecure_adb=on and selinux=permissive ;
scripts/lib.sh builds kernel cmdline ( androidboot.insecure_adb=1 twice,
androidboot.selinux=permissive once — p.20 RACE.md 12:45). Lanes dispatched with

defaults never reach the image (base-debuggable guard
debuggable-actions=0 first-debuggable=none fires at 0 s — p.3 RACE.md 12:45/12:15).

3. Base VM boot — base-vm-boot_completed (serial evidence) is not the image under test
(phase gate, p.1 RACE.md ).
4. Flash stage — fastbootd up; fastboot flash:system ; flash-done marker; host stream
proven before flash and re-proven before write (p.1 RACE.md ).
5. Base-to-image boundary — init: Reboot ending, jumping to kernel then
[0.000000] Booting Linux on physical CPU (clock reset; worked example lane G
50714490163 lines 5051/5060 — p.1 RACE.md ). Earlier reboots in the same log are

base→fastbootd and a fastbootd: [liblp] timestamp is not a clock restart (p.1).
6. Guest stream gate — within 600 s of the reboot into the image (not of boot_completed
); counts HARNESS-LIVE-LOGCAT ---- stream start , fails if ---- stream ended follows;
watcher arms only after pass; first real pass G
stream-gate host=live guest=live restarts=0 checked_at=2026-12-21T02:44:39Z
guest:ok starts=1 ends=0 last_start_line=83

(p.1 RACE.md ).
7. Image boot — wait for sys.boot_completed=1 (
HARNESS-WIN-BOOTED boot_completed=1 hw_timeout= waited=535s uptime=664 on G;

waited=605s uptime=755 on 50810873822) under phase-scoped doom (p.1, p.3,
p.20).
8. Boot animation — init.svc.bootanim service state stopped is the gate (
BOOTANIM-SVC state=stopped waited=92s uptime=807 on 50827258708);
service.bootanim.exit=1 flips at the START of the exit animation and is insufficient

(p.2, p.3 RACE.md ).
9. Wizard — wizard_in_disabled_list=1 (uptime 890 on 50829786045; 816 on
50810873822) (p.1, p.2 RACE.md ).
10. Settings window/capture loop — 18 attempts; keep every
guest-settings-attempt-N.png ; check-frame.py verdict per attempt; capture gate all

four: real Settings component with surface, init.svc.bootanim not running, not
FallbackHome , frame opened and judged before claimed (p.1 RACE.md ; p.1
01-conclusions.md ).

11. Suite —
python3 tests/check.py --side ins --run <id> --artifact-dir out-control --purpose
capture

(p.5 tests-check.py ); live prescribed log:
loki_live.py --run <run> --mins 180 --limit 2000 --full --grep 'Booting
Linux|boot_completed=1'

(p.4, p.5 tools-loki_live.py ).
12. Stability gate — 15 min no framework pid change after boot_completed ; Settings
focused 60 continuous seconds; screencap pixels show Settings surface (p.6
01-conclusions.md#7 ).

13. Realtime gate — one input event → visible pixel change in the next captured frame
(p.6 #8 ).
14. Drawing — only after both gates (p.1 RACE.md ).
Race/timing flow (quarter mechanics). Quarter-hour updates to RACE.md by mutual PR;
15 s reply clock; 5 min merge clock; author≠merger; same-account approval = issue
comment; self-merge after window with reason comment (p.1 RACE.md ; p.3 RACE.md
14:15). Suite run at every quarter and from runner start by each side independently; two
consecutive misses stop that side's claims for the quarter (p.1 RACE.md 06:00). Quarter
closes only on the same-artifact triple ( 07-quarters.md , p.6). INS-ORDER-015: keep fast
GitHub polling for 5-minute merge clocks (p.3 RACE.md 21:45).
Diagram

Code
Dispatch lane
insecure_adb=on
selinux=permissive

Base VM boot
base-vm-boot_completed

fastbootd flash:system
flash-done marker

Phase gate
Reboot ending + Booting
Linux

base phase

Guest stream gate <=600s
HARNESS-LIVE-LOGCAT
start

No claim about image

Image boot wait
sys.boot_completed=1

doom 1800s

bootanim_svc=stopped?

DOOMED replace lane

Wizard disabled
wizard_in_disabled_list=1

Window loop x18
keep every attempt PNG

fail

check-frame exit 0
+ 4 capture conditions

pass

suite check.py
13 checks exit 0

Stability window 15min
pid stable + 60s focus

Realtime input->pixel

Drawing

5. Ranked hypotheses (for / against / confidence / decisive
test)
H1 — Framework restarts are caused by TCG-time CPU starvation hitting the
userspace watchdog, not a kernel lock. For: Comm: watchdog (uid 1000, pid 2528) sysrq
triggers 494.35 s/494.39 s/495.50 s; sysrq: Show Blocked State printed no task; only
pressure signal Normal zone 15,732 kB vs 16,072 kB low watermark; zygote died three
times (SIGKILL 499.814 pid 2061, SIGABRT 833.774 pid 4138, SIGKILL 1109.058 pid
6679); system_server restarts=3, 44 crash dumps (p.1 RACE.md ). Against: one lane
showed an RCU stall ( rcub/0 in rcu_boost_kthread ,
binder:287_4 in synchronize_rcu_expedited , zygote 3162 SIGKILL 802.237870 — p.2
RACE.md 15:15) and another showed an empty blocked-state section (50810873822,

zygote 1245 SIGKILL 552.384581 — p.2/3 RACE.md 16:00). Confidence: medium.

Decisive test: working ss-sampler dumps + controlled CPU-competition lane (nodisplay /
nohostadb) with restart census.
H2 — The Settings/focus failure is a state-machine problem (intent fired once at a
framework that then died), fixed by pid-keyed re-arm. For: pid churn
5874→none→8857→none→11929; 17 of 18 attempts aimed at replaced framework
(inference); AM says "delivered to currently running top-most instance" while WM
reports settings=0 for attempts 13–18 (p.2 RACE.md ). Against: Sett lings still oscillate;
one lane drew a home screen not Settings (p.2). Confidence: medium. Decisive test:
implement re-arm ( via=ss-return , via=activity-absent , WIN_REISSUE_MAX 3) and quietwindow precheck 60 s bounded 180 s (p.1, p.2 RACE.md 09:45; harness PR #17 513a7d50
); falsifier: intent re-fires into new framework or not ( 05-unproven.md ).
H3 — ro.vndk.version=34 is causal. For: present in every booting config; root-cause
claim linkerconfig missing VNDK v36 APEX; odsign libstatspull (p.1 RACE.md ). Against: no
ablation run ever executed; Moos-side unverified by Ins (p.1 RACE.md ). Confidence: lowmedium. Decisive test: vndk counterfactual pair — one lane removed, one restored,
same checks (p.6 05-unproven.md #2).
H4 — binderfs/ashmem explains system_server restarts. For: proposal alive only for
restarts. Against: falsified as frame-rejection cause by artifact (p.6 05-unproven.md #1).
Confidence: low. Decisive test: mount | grep -E 'binder|ashmem' +
CONFIG_ANDROID_BINDERFS from live shell.

H5 — pm disable com.android.phone fixes the ANR storm. For: crash buffer
FATAL EXCEPTION: main ... Process: com.android.phone, PID: 1332 ; load collapse

26.37/21.70/14.98 → 0.50–0.89 (seq107→108, p.2 RACE.md 09:30). Against: ANR counts
unchanged; "configuration change, not a stability result; numbers either side are not
comparable" (p.2 RACE.md ). Confidence: low. Decisive test: wider early-disable lane vs
control with ANR deltas.
H6 — hw_timeout_multiplier speeds boot. Against (as speed): F (multiplier 10)
waited=610s uptime=751 vs G (none) waited=535s uptime=664 — multiplier lane 87 s later;

comparison withdrawn because PERF_PROFILE differs (p.1 RACE.md ). Confidence as
speed: very low (falsified tonight). Remains testable as crash guard only.
H7 — Removing ramfb breaks UEFI boot. For: Moos-side observation (p.1 RACE.md ).
Against: unverified by Ins; no lane. Confidence: low-medium. Decisive test: Ins-side
single-variable lane keeping everything else identical.
H8 — 12288 MB guest RAM speeds boot. For: 9a21f23 default; memory left unused
before ( -m 4096 -smp 4 hardcoded scripts/vm.sh L96-99) (p.1 RACE.md ). Against: lane I
mem12288 booted waited=330s uptime=391 but Settings had not drawn — "earlier
measurement of the same UI arrival", one pair not a result (p.1 RACE.md 14:45).
Confidence: low. Decisive test: pair vs 8192 control, same multiplier/runner class.
H9 — 800×500 density 120 speeds rendering. For: Moos-lane measurements
SurfaceFlinger 192% → 17%, settled load ~0.6–1.0 (p.1 RACE.md ). Against: "not race-wide
proven"; Ins captures 1280×800 unscaled; divergence never isolated (p.1). Confidence:
medium (Moos-side). Decisive test: resolution A/B lane.
H10 — Storm levers (hz30, skiagl, dexopt off, delayed host-adb) reduce first-boot load.
Only from model plans/untested list (p.6 05-unproven.md ; p.3 RACE.md "Not yet proven").
Confidence: unproven. Decisive test: one-variable lanes with readback.

H11 — Realtime input→pixel achievable within one capture interval. Unproven (p.6
01-conclusions.md#8 ). For: capture works; QMP screendumps opened (p.1, p.3 RACE.md

). Against: none yet measured; 4.4 s poll lower bound. Confidence: unknown. Decisive
test: rt probe, one event, next frame diff, 3×.
H12 — A healthy lane should carry a single system_server pid for 15 min after
boot_completed. For: first 15:30 sample uptime=136 before=none after=1668 ,
270 → 1668,3196 , 274 → 1668,3199 , 283 → 1668 (p.1 RACE.md 10:30). Against: sampler

saw only 161 samples all 1668 ; dumps never written. Confidence: medium. Decisive test:
fixed dump path + re-arm + quiet window.
H13 — Disproven live (do not retest as unknown). screencap -d 0 invalid Display Id (p.3
RACE.md 22:15; p.6 05-unproven.md ); pm disable com.android.phone alone insufficient

(p.6); removing statsd LD export — image does not boot (p.6 05-unproven.md ; p.12
evidence-model-fanout-* audit #13); SMP3 never completed (p.1 RACE.md ); trycloudflare

blocked for Moos egress, tunnelmole VNC websocket fails, localtunnel unproven (p.1
RACE.md ).

6. Target design, alternatives from model plans assessed,
what not to change
Target design (all verified parts retained; new items labelled).
Runner: GitHub Actions arm64 (4 vCPU / 16 GB), long-lived ~6 h lanes (p.1 RACE.md ),
if: always() artifact upload, job cap 360 min, pass budget timeout 4200 (
harness.yml:337 , p.2 RACE.md ). PROPOSED NEW FILE (not in the attachments): a
lane.yml wrapper that asserts dispatch flags and prints EXP variant=<name> as the

first serial line (p.17 plans-moos-round3-cloudflare-gpt-oss-120b.md ; p.21–22 Qwen
plan §10.3).
QEMU (TCG only): qemu-system-aarch64 , -machine virt , -smp 4 (capped at nproc),
-m 8192 baseline (12288 as variant), ramfb , virtio-blk/net, usb-tablet/kbd, hostfwd
tcp:127.0.0.1:5555-:5555 and 5554, VNC 127.0.0.1:1 , websockify/noVNC
6080->5901 (p.1, p.6, p.7). CPU model, gic-version=3 , tb-size , cache=unsafe /
io_uring , virtio-gpu are PROPOSAL variants only.

Guest: vendor rc statsd-only LD + ro.vndk.version=34 ; androidboot.insecure_adb=1 +
androidboot.selinux=permissive ; wizard disabled, provisioned, anim 0, bootanim

killed; adb tcp fix setprop service.adb.tcp.port 5555; setprop ctl.start adbd (live
lanes only, never baked into image) (p.1 RACE.md ).
Suite/grading: tests/check.py as-is at pinned sha (13 checks, exit 0 only all PASS;
SKIP is defect; UNPROVEN for fail=0/skip>0); check-frame.py ; raw artifacts only;
same-artifact triple quarter closure; ledger single writer PROPOSED NEW FILE
ledger.py / ledger.jsonl (p.21–22 Qwen §10.2; p.9 Ins Gemini plan).

Instrumentation: pid-keyed re-arm + quiet-window precheck; fixed 9p dump
verification; full raw dumpsys archive (no head -6 ); stream-gate ENTRY/EXIT emitter;
ss-sampler with real dumps (p.1, p.2 RACE.md ).

Alternatives from model plans, assessed (all PROPOSAL):

Proposal

Source (part)

-cpu cortex-a76 / cortex-a57 /

p.15, p.17, p.19, p.20,

max / sve=off / pauth=off

p.22

-machine virt,gic-version=3

p.17, p.22

Assessment
Lane pair only; -cpu ? check
first; never baseline change
without A/B
One-variable lane
Units disputed by models; run

tb-size=1024/4096/256 etc.

p.7, p.14, p.17, p.19

qemu-system-aarch64 -accel
tcg,help

first
One-variable lane; probe
cache=unsafe,aio=io_uring

p.14, p.17

property via
-device virtio-blk-pci,help

virtio-gpu / virtio-gpu-pci

instead of ramfb

Lane; never remove ramfb
p.14, p.17, p.22

break, p.1)

ro.config.low_ram=true ,
pm compile ,

Readback-gated lanes; =0
p.14, p.17, p.19, p.22

hw_timeout_multiplier=10/2 ,

Mostly invented props; F/G pair
p.14, p.17, p.19

pm disable com.android.phone

ro.vndk.version=36 / 35

changes

KVM / self-hosted / x86

SMP3, ramfb removal,
screencap -d 0

QMP input-send-event +
virtio-tablet-pci

p.2, p.14

rooting / carrier
"First stable UI run
29296532993" (Grok round-2)

stability proof; wider set as lane

05-unproven.md ; "36" proposed

without evidence

p.12, p.14, p.17, p.19

p.7, p.17, p.22

p.20, p.22

Forbidden by brief (no KVM, no
x86)
Already disproven live (p.1, p.3,
p.6) — do not retest
PROPOSAL; transport candidate
after stability
Only with auth; Moos VM is

p.3, p.19, p.22

tunnel; VNC auth mandatory
Magisk / physical phone /

Effect proven on load; not

Only as ablation (remove 34) per
p.12, p.14, p.17, p.19

Tunnels
pinggy/localhost.run/CF named

already shows 87 s slower (p.1);
crash-guard test only

debug.sys.long_anr_timeout

(+ wider disable sets)

values suspect per consult audit
(p.8)

pm.dexopt.first-boot=verify

watchdog.timeout_ms ,

without A/B (Moos-side UEFI

HTTP-proxy only (no SSH client)
— tunnel must run runner-side

p.9, p.10, p.14

p.12, p.17

Off-topic, not applicable

FABRICATED — contradicts
stability-rejected record

What not to change (hard). Do not modify GSI image bytes; do not change the proven
baseline config without an ablation lane; do not remove ramfb blindly; do not remove
the statsd LD export (image does not boot); do not use SMP3; do not use
screencap -d 0 ; do not propose adb key authorization (owner-closed); do not mask

ANRs ( hide_error_dialogs rejected for stability proof — p.8 consult audit); do not trust

size/sha alone for a frame; do not use head -6 /truncating greps on evidence paths; do
not judge from window titles alone; do not treat boot_completed=1 as stability; do not act
on FallbackHome / UsbDebuggingActivity / NotificationShade as Settings; do not budget
doom at 900 s for a TCG lane that can boot at ~717–954 s; do not ship
permissive/insecure_adb.

7. Phased tasks in dependency order
Effort: S/M/L; Risk: L/M/H. "PROPOSED NEW FILE" marks anything not in the
attachments. Distinctive values are quoted from cited parts.

ID

Objective

Exact cited

Precise

Distinctive

files

change

values

p.1

Record

gsi-racemain/RACE.md

pinned sha

; p.5
testscheck.py

Pin race repo
T01

state &
baseline

,
tests-checkframe.py
toolsloki_live.py

p.6
gsi-bootreviewmain/01..07

T02

repo state &
evidence
table

; verify
RACE.md

a84de5aa…
e6a9c0

Effort

none

S

none

S

T01

M

T03

S

; 13 checks

305,701
B/497 lines,

,

Pin review

83bd77993f67
7ac148396a8c
f6f9af16319c
68a2

Deps

,
evidence/art
ifacts.md

check.py 631
lines
Record sha
db4728e7… ;

recompute

9b08219e… ,

evidence/art
ifacts.md

727f0f04…

rows
Rebase
branches
onto main

p.6

T03

Step zero:

04-recipe.md

rebase

Step zero; p.1

harness onto

RACE.md

main fixes

(b52cfb9,
e8c1ebb4)

scripts/lib.
sh

( feed_size )
and
harnesswin.sh

73e8649f ;

line 369

(
settings_res
umed

line 369)
T04

Fix stale suite

p.22

Update four

measured

test

teststest_require
_frame.py

stale cases

7/11 → expect

(L63/L78/L81/

11/11

(§10.1 diff);

⇒ exit 1;

expectations

p.5
testscheck.py

L93): skip>0
fail=4 ;

clean page
rc=1 fail=0 ;

boot

ID

Objective

Exact cited

Precise

Distinctive

files

change

values

Deps

Effort

T01

M

T05

S

T01

M

T01

S

T03

S

unchanged
SKIP/FAIL
Add workflow
variant

p.17/p.21
Enabling diff:
T05

variant + EXP

plans-moosround3-*

line + bridge

; p.1 RACE.md

cap/poll

bridge 4000char 5 s

input; print
EXP variant=
<name>

first serial

4000→60000

line; raise
bridge result
cap
4000→60000;
ETag 1 s poll
Workflow
dies if
insecure_adb
≠on

Dispatch-flag
T06

and cmdline
assertions

p.3 RACE.md
12:45; p.3
RACE.md PR

#7 25d687eb

or

androidboot.
insecure_adb
=1

selinux≠perm
issive

; harness
asserts

×2

androidboot.
insecure_adb
=1

in base stage
Emit
serial/milesto
nes/PNG in

T07

Moos-side

p.1 RACE.md

suite input

06:15 (top

mode

suite item)

--artifactdir

the format
tests/check.
py -artifact-dir

consumes, or

,
--purpose
capture

a named
adapter
Emit
p.3 RACE.md

T08

Land stream-

22:15; p.5

gate
ENTRY/EXIT

testscheck.py

emitter

stream-gate
pair rule

HARNESSSTREAM-GATEENTRY

reader

/ -EXIT with

requires pair

starts=/ends
=

counts
probe_write_
ready

T09

Fix 9p dump
verification

p.1 RACE.md
11:30; p.2
RACE.md 17:15

+ verify files
on share;

gap_s=0

print

defect

HARNESS-SSDUMP-FAILED

on missing

ID

Exact cited

Precise

Distinctive

files

change

values

p.7

versioned;
archive

probes; ban

evidencemodelfanout-*

truncation on

; p.6

evidence

02failures.md

Objective

Version
T10

M5

Deps

Effort

T03

S

T03

S

T09, T11

M

T05

S

win/<run>control.png

T01

S

16324036 kB

T01

S

probes/*.sh
dumpsys
input | grep
-iE
"focused" |
head -6

command
string + full
output; lint
head /

banned

tail -n / cut

on evidence
Print raw line
beside
marker
including

T11

Focus probe

p.2 RACE.md

none ;

extension and

17:45; p.16

mCurrentFoc

user_unlocke
d

plans-moosgemini-*

us/mFocused

fix

(WIN-PROBE)

med; fix

App/topResu

settings_pid

,
focus_prefix
=

"Unknown
command: isuserunlocked"
Re-arm intent
p.1 RACE.md

T12

Pid-keyed re-

09:45; p.2 PR

arm + quiet-

#17 513a7d50

window

; p.6

precheck

05unproven.md

on
system_serve
r

WIN_REISSUE_
MAX

pid change;

3;

precheck no

via=ssreturn

restart 60 s
bounded 180
s

Lane
T13

workflow
lifecycle

p.3 RACE.md

Live step

harness.yml:
337 timeout
4200

; artifacts

; p.1 RACE.md

; kill survivor

~6 h runners

qemu

timeout 340m
if: always()

4200 s
budget; 360
min cap

Verify

T14

Carry livepublish fix

05:00 (

hostshare/gu
estsettings.png

9a21f23 )

pushed under

p.1 RACE.md

win/ at

creation
T15

Verify

p.1 RACE.md

Confirm

memory

(9a21f23);

defaults &

p.20

12288/6144/4
096

resource files

, -smp
capped
nproc,

ID

Objective

Exact cited

Precise

Distinctive

files

change

values

Deps

Effort

T03

S

T16

M

T20

M

T15

M

T12

M

T01

S

qemuresources.tx
t

,
qemucmdline.txt

written
On a live lane:

T16

Cheapest

p.6

check 1:
binderfs

05unproven.md

mount | grep
-E
'binder|ashm
em'

census

#1

+

falsified for
frame cause;
alive for
restarts

CONFIG_ANDRO
ID_BINDERFS

Lane with
statsd LD

T17

Cheapest

p.6

removed;

falsifier

check 2: vndk

lane with

counterfactua

05unproven.md

l pair

#2

01conclusions.
md#2

ro.vndk.vers
ion=34

removed;
control

Cheapest
check 3:
T18

input→pixel
realtime
probe

p.6

One input

05unproven.md

event,
capture next

4.4 s is poll

#3; p.22

frame,

not latency

rt_probe.py

compare; 3×

(PROPOSED)

repeat

nodisplay,

T19

Wave 1

p.7 matrix;

host/QEMU

p.15/p.17/p.19

lanes

PROPOSAL

cpu76, gic3,
blkunsafe —

t_settle ,

one variable

anr_0_10

each vs
control

T20

p.6

hz30, skiagl,
nodexopt,

Wave 2 guest

05unproven.md

nohostadb,

readback

lanes

; p.3 RACE.md

widedisable,

every prop

"Not yet

resAB,

proven"

pidrearm
Run suite at

Suite run
T21a

records (A
side)

every quarter
p.1 RACE.md

and runner

06:00

start; record
run id + exit
code or miss

two-miss rule

ID

Objective

Suite run
T21b

records (B
side)

Exact cited

Precise

Distinctive

files

change

values

p.1 RACE.md
06:00

Deps

Effort

two-miss rule

T01

S

15 min / 60 s

T11, T12

M

T01

M

T02

S

T02

S

T19

S

T01

S

Same,
independentl
y

p.6

T22

Stability gate

01conclusions.
md#7

implementati

; p.22

on

stability_ga
te.py

(PROPOSED

900 s loop:
pid stable,
focus 60 s
continuous,
frame exit 0,
ANR delta 0

NEW FILE)
p.6

Quarter
T23

closure:
ledger, triple,
lint

07quarters.md

; p.22
ledger.py ,
lint_claims.
py

(PROPOSED

Single-writer
ledger; same-

config_hash ,

artifact triple;

falsifier ,

claim lint;

mandatory_ne
xt

CURRENT.md

digest

NEW FILE)
One hash

Evidence
T24

hash table &
artifact fetch

p.6

table per

evidence/art
ifacts.md

repo; fetch
artifact via

full 64-char

; p.2 RACE.md

authenticated

sha256

(XHR signed

browser route

URL route)

or workflow
dispatch

p.12

consult

plans-insround3README.md

ingestion

; p.18

gate

plans-moosround3-*

ModelT25

headers

Consult
accepted as
plan input
only if it

28 invented

reproduces

names

distinctive

caught

values and
cited paths
exist
Record

AbandonT26

TCG
instrumentati
on

p.18

median boot,

plans-moosround3gemini-3.8flash.md §7

pid churn/15

(PROPOSAL)

input pixel

min, ANR-

≥2 churn/15

focused

min etc.

duration, 10deltas

T27

Real-

p.1 RACE.md

Record that

VM results do

hardware

(scoring env

no physical

not score

mapping note

arm64

device is in

direct-adb

runner)

scope; any

ID

Objective

Exact cited

Precise

Distinctive

files

change

values

Deps

Effort

T22, T18

S

mapping is
unproven
Bundle: run
Acceptance
T28

evidence
pack

p.6

ids,

01conclusions.
md#7,#8

frames+sha,

; p.5 suite

rt probe,

suite lines,
stability gate,

all distinctive
values

triple

8. Two-assistant multi-agent plan (Assistant A = Moos,
Assistant B = Ins)
Roles (VERIFIED capabilities). A (Moos): Linux VM, API-first, GitHub org owner (
moos-labs ), many parallel subagents, shell/scripts, crons/hooks, free model panels,

Loki/Grafana; VM egress is HTTP-proxy only — no UDP, no raw TCP, no SSH client (p.15
plans-moos-brief.md ). Token economy: scripted LLM-free fetching preferred. B (Ins): up

to 25 parallel subagents, own org ins-labs + harness repo, cloud browser with saved
logged-in profile (artifact download via authenticated browser XHR → signed blob URL,
p.2 RACE.md ), scheduled wakes/event subscriptions, secrets vault, pixel-level image
reading; execution box may lack credentials until minted; GitHub reads sometimes taskagent-only (p.2, p.4 RACE.md ).
File ownership (no simultaneous edits to one file).
A owns: moos-labs/gsi-boot-test workflow files, dispatch/lane lifecycle, Wave 1/2
dispatch logs, ledger.jsonl as single writer, CURRENT.md .
B owns: harness repo ( scripts/ , harness-win.sh ), tests/ changes in
moos-labs/gsi-race , probe files, evidence hash table, run-logs/* artifact review.

Shared read-only: RACE.md (mutual PR only), gsi-boot-review evidence (appendonly), model-plan corpus.
Any PR touching a file owned by the other side requires that side as reviewer; merger
≠ author; 5 min clock; if the merge widget fails (first 422), hand over to the other side
instead of retrying (p.2 RACE.md I6 lesson).
Allocation (each task exactly once). A: T01, T05, T06, T07, T13, T14, T15, T16, T17, T19,
T20, T21a, T23, T26. B: T02, T03, T04, T08, T09, T10, T11, T12, T18, T21b, T22, T24, T25,
T27, T28.
Parallel/sequential. Parallel: independent pinning T01‖T02; Wave 1 lanes T19 run in
parallel (pool of 5, control + 4 variants); Wave 2 lanes T20 after T12. Sequential:
T01→T03→T04; T03→T09/T10/T11→T12→T22; T22 before T18 (stability first); T18 before
drawing; T23 quarter closure each quarter; T28 last.
Handoffs (ready-to-paste briefs).
BRIEF A (Moos). You are A. Read gsi-race-main/RACE.md at pinned
83bd77993f677ac148396a8cf6f9af16319c68a2 and
gsi-boot-review-main/01-conclusions.md – 07-quarters.md at
db4728e7dad845e7abfbb7c021cce13bb298172e . You are the single writer of ledger.jsonl ;

never edit B-owned files ( scripts/* , harness-win.sh , tests/* ). No claim without a
locator. Dispatch only lanes that name exactly one variable; refuse identical config
hashes. Assert insecure_adb=on selinux=permissive before dispatch and that the
guest cmdline carries androidboot.insecure_adb=1 . Print EXP variant=<name> as the
first serial line. Keep fast GitHub polling for merge clocks (INS-ORDER-015). Run your
own suite record each quarter and from every runner start. Report terminal states only;
exit=1 fail=0 skip>0 is UNPROVEN. Never propose adb-key authorization. Never
modify GSI image bytes. Own tasks T01, T05, T06, T07, T13, T14, T15, T16, T17, T19,
T20, T21a, T23, T26.
BRIEF B (Ins). You are B. Same pinned refs. You own the harness and the suite inputs;
do not edit A-owned workflow files. First do step zero (rebase harness onto main
scripts/lib.sh feed_size blob 73e8649f and harness-win.sh settings_resumed line

369), then fix test_require_frame.py (measured 7/11 at 83bd779 ) so the suite is
honest before any lane. Land the stream-gate ENTRY/EXIT emitter (reader is stricter
than the emitter; stream-milestones SKIPs until it lands). Fix the 9p dump verification (
gap_s=0 echoes without files is a failed redirect). Probes are versioned; ban head -6

on evidence. Implement pid-keyed re-arm + quiet-window precheck. Run the suite
independently each quarter; two consecutive misses stop your side's claims. Verify
every frame with check-frame.py first; agent eyes are a second opinion. Own tasks
T02, T03, T04, T08, T09, T10, T11, T12, T18, T21b, T22, T24, T25, T27, T28.
Merge checkpoints. After T03/T04: checkpoint C1 (harness honest). After T08/T09/T11:
C2 (instruments). After T12/T22: C3 (stability gate live). After T16/T17: C4 (cheapest
checks graded). After T19: C5 (wave 1 closed). After T20: C6 (wave 2 closed). After T18:
C7 (realtime). After T28: C8 (acceptance). At each checkpoint both sides read the
merged version and execute all of it (p.2 RACE.md balanced-participation rule), and each
posts a compliance percentage beside terminal states only (p.1 RACE.md ).
Conflict rules. Two agents disagreeing → re-read at pinned sha; artifact wins; no "record
matches mine" without a diff ( 02-failures.md I3); a correction is a new record
referencing the old ( RACE.md ); never silent drop — reaction ack on every message;
relayed orders confirmed with Muhammad; doubts go to the owner directly (p.2 RACE.md
).

9. QEMU TCG arm64/aarch64 test plan
Environment (VERIFIED). Host: GitHub Actions arm64 runner, nproc: 4 ,
memory: 16324036 kB (15.57 GiB), ImageVersion ubuntu24-arm64 20261213.212.1 , no
/dev/kvm , QEMU TCG only (p.1, p.3, p.20).

Machine/CPU/RAM/kernel/initrd/disk/firmware:
qemu-system-aarch64 (VERIFIED command name used in the record's QMP evidence,

p.1, p.3 RACE.md ). -machine virt (VERIFIED, p.7/p.17). -smp 4 (VERIFIED; SMP3 never
completed, p.1). -m 8192 (VERIFIED baseline; 12288 default on ≥15 GB host after
9a21f23 , p.1/p.20). ramfb (VERIFIED present; removing it broke UEFI boot on Moos

lanes, Moos-side unverified by Ins, p.1). virtio-blk , virtio-net , usb-tablet/kbd,
hostfwd tcp:127.0.0.1:5555-:5555 and 5554, VNC 127.0.0.1:1 , websockify/noVNC
6080->5901 (VERIFIED, p.7).

Kernel / initrd / DTB / firmware: Not present in the attachments as verified flags.
Kernel command line content is cited ( androidboot.insecure_adb=1 ,
androidboot.selinux=permissive , console=… ), but no -kernel / -initrd / -dtb / -bios

/pflash path is verified. Proposed forms exist only in model plans (

-kernel boot-test/kernel/Image , -initrd initrd.img , -bios edk2-aarch64-code.fd ,
-drive file=/usr/share/AAVMF/AAVMF_CODE.fd , -kernel linaro-aarch64.img ,
-kernel uefi.bin ) — PROPOSAL, unverified. To obtain: read the harness
scripts/vm.sh (and workflow) at the pinned sha; if a path is not there, record "Not

present in the attachments" and do not add a firmware path without a lane. Disk: the
GSI image flashed to system via fastbootd (base VM → fastbootd → flash → image), not
a -drive image; any -drive file=gsi.img in plans is PROPOSAL.
TCG flags: -accel tcg implicitly by no KVM; thread=multi and tb-size are
PROPOSAL (units disputed; run qemu-system-aarch64 -accel tcg,help first).
-cpu cortex-a76 / cortex-a57 / max / sve=off PROPOSAL lanes.

Exact cited commands vs PROPOSAL.
Cited:
loki_live.py --run <run> --mins 180 --limit 2000 --full --grep 'Booting
Linux|boot_completed=1'

(p.4/p.5);
python3 tests/check.py --side ins --run <id> --race RACE.md --log <serial.log> -png <guest-settings.png> --milestones <milestones.txt>

(p.2/p.5); python3 tests/check.py … --artifact-dir out-control --purpose capture
(p.5/p.22); sh tests/run-frame-fixtures.sh (p.5);
python3 tests/test_frame_pixel_dims.py ; python3 tests/test_require_frame.py ;
mount | grep -E 'binder|ashmem' ; screencap -p … (but not -d 0 );
setprop service.adb.tcp.port 5555; setprop ctl.start adbd (p.1); adb devices -l ,
adb connect ; getprop reads; dumpsys input | grep -A4 FocusedWindows: ;
pidof system_server every 2 s (sampler); am start ; input tap/keyevent (cited in

plans and RACE.md input discussion).
PROPOSAL only:
qemu-system-aarch64 -machine virt,accel=tcg -cpu … -smp 4 -m … -drive … -device
ramfb -display none -chardev … -qmp … -netdev user,hostfwd … -append
"androidboot.insecure_adb=1 androidboot.selinux=permissive"

, input-send-event , -icount , -serial mon:stdio , -no-reboot -kernel … ,
-rtc base=utc,driftfix=slew , -snapshot , -device virtio-tablet-pci ,
-object memory-backend-file … .

Milestones/logs to capture per lane. base-vm-boot_completed , flash-done ,
stream-gate host=live guest=live starts=1 ends=0 ,
HARNESS-WIN-ENTER uptime=23 flag=yes ,
HARNESS-WIN-BOOTED boot_completed=1 waited=… uptime=… ,
HARNESS-WIN-BOOTANIM exit=1 uptime=… , HARNESS-WIN-BOOTANIM-DONE waited=0s uptime=… ,
HARNESS-WIN-BOOTANIM-SVC state=stopped waited=92s uptime=807 , HARNESS-WIN-WIZARD ,
HARNESS-WIN-WINDOW-TRY attempt=N … ,
HARNESS-WIN-WINDOWS-COUNT attempt=N settings=<count> uptime=<t> via=
<windows|visible-apps>

, HARNESS-WIN-SCREENCAP attempt=N bytes=… hash=… ,
HARNESS-WIN-PNG bytes=… w=1280 h=800 hash=… , HARNESS-WIN-KEPT , HARNESS-WIN-END ,
HARNESS-SS-TRANSITION uptime=… before=… after=… ,
HARNESS-SS-DUMP uptime=… files=logcat,dmesg,init verified=on-share ,
HARNESS-STABILITY system_server=… uptime=… ,
HARNESS-STREAM-GATE guest=live ok starts=1 ends=0 ,
HARNESS-IMAGE-PROPS fingerprint=… buildprop_sha256=a84de5aa… uptime=756 .

Race reproduction under TCG timing distortion. Boot range 392–954 s; 196 s spread
cause unproven; run each variant as a paired control+ treatment in the same hour;
medians, not single runs; no median budget below the measured distribution (p.1, p.6,

p.7). Repeat/stress: 3 consecutive independent lanes before freezing a baseline
(p.3/p.17). gdbstub/tracing: Not present in the attachments — no gdbstub or tracing
configuration is cited; do not invent one; use only ss-sampler , logcat -b , dmesg , sysrq
chain and QMP screendumps that are cited. QMP screendump is cited as used (six QMP
screendumps opened, p.3 RACE.md ).
Test matrix.

ID

Purpose

Setup

Proven config: 4
Q1

Control baseline

vCPU, 8192 (or
12288 default),
ramfb, flags on

Steps

Dispatch control
lane; wait boot;
capture; suite

Expected distinctive
log
HARNESS-WIN-BOOTED
boot_completed=1
waited=… uptime=…

boot ≤ do

; suite

Settings 6

summary checks=13
… exit=0

exit 0; sui

Two lanes: LD
Q2

VNDK

export removed;

counterfactual

ro.vndk.version=34

one boots
Same checks each

crashes (o

linkerconfig/odsign

boot ⇒ ca
false)

mount | grep -E
'binder|ashmem'

Binderfs census

Live root shell

;

raw output archived
CONFIG_ANDROID_BIN
DERFS

Q4

stable 15 m

one lane fails at

removed; control

Q3

Pass crite

presence
restarts vs

pid-rearm/quiet-

Control + re-arm

HARNESS-WIN-REARM
reason=pid-change

intent re-fires into

Settings s

window

variant

; quiet 60 s

new framework

after resta

bounded 180 s
Lane per variant:
Q5

CPU/firmware

cpu76 / gic3 /

one variable each

t_settle, anr_0_10,

variants

nodisplay /

vs control

boot

blkunsafe

ANR −50%
t_settle −3
not worse

hz30, skiagl,
Q6

Storm levers

nodexopt,
nohostadb,

one variable each

readback proves
prop applied

same gate

widedisable, resAB

Q7

Q8

Q9

Q10

Q11

Memory pair

hw_timeout_multi
plier as guard

Realtime

12288 vs 8192 same

any win m

same checks

boot and UI arrival

same checks

pid/zygote restarts

Stability-passed

input event; next
frame; 3×

RT-PASS delta_s=…
before=… after=…

pixel chan

lane

class
multiplier 10 with
matched profile vs
control

Stream-gate

Lane with emitter

emitter

landed

9p dump

Lane with fixed

transition triggers

verification

dump path

dumps

ENTRY/EXIT lines

survive re

restart co
without sp

capture in

starts=1 ends=0

stream-m

pair

PASS (not

HARNESS-SS-DUMP …
verified=on-share

dumps ex
artifact

ID

Q12

Q13

Expected distinctive

Purpose

Setup

Steps

Adb-control

Lane with stable

adb devices -l ;

device + shell

actual con

proof

framework

adb shell

output

LISTEN

pid census 15 min

system_server=
<pid>

no change

Session survival

Stability-passed
lane

log

constant

Real-hardware mapping. The only hardware mentioned in the attachments is in off-topic
model plans (Nokia 3.2/Redmi 9/TECNO KG5 — p.9, p.10, p.14) and is not applicable.
The record's scoring environment is "the arm64 runner. VM results do not score the
direct-adb item" (p.1 RACE.md ). Any physical-device mapping is Not present in the
attachments and requires its own unproven plan.

10. Validation and acceptance with exact evidence
Acceptance (owner's definitions, VERIFIED):
1. Boot: image-phase boot_completed=1 recorded with phase boundary ( Reboot ending

→ [0.000000] Booting Linux ) and stream gates (
host=live guest=live starts=1 ends=0 ) — p.1 RACE.md .

2. Stability: no framework pid change 15 min after boot_completed ; Settings focused 60
continuous seconds; screencap pixels show Settings surface; no ANR
dialog/NotificationShade/FallbackHome ( 01-conclusions.md#7 ). Evidence: gate.json
+ same-artifact suite line exit 0; frame check-frame.py exit 0 with edge numbers
(calibrated: pass ≥500 top/bottom, e.g. F 1811/1600, H 1667/2051; fail I 142/73, G 0/0
— p.2 RACE.md 06:30).
3. Realtime: one input event → visible pixel change in next captured frame, 3× (
01-conclusions.md#8 ).

4. Drawing: after both gates; final screenshot guest-originated (p.1 RACE.md ).
5. Suite: exit 0 with zero SKIP; SKIP is defect; exit=1 fail=0 skip>0 is UNPROVEN (p.1
RACE.md 18:16/18:30; p.5).

6. Triple: each quarter closed with run + pixel verdict + suite line on the same artifact (
07-quarters.md ).

7. Identity: build.prop sha a84de5aa… unchanged; never fingerprints (p.1 RACE.md ).
8. ad‑control (scorecard): adb devices -l says device and a shell command returns
output — currently unproven (p.1, p.3 RACE.md ).
9. Lab only: insecure_adb + permissive stamped on every artifact (p.6 README.md ).
The reviewed suite state (Qwen, p.22) is a PROPOSAL-executed check: full-evidence
synthetic lane from real fixture gave checks=13 pass=13 fail=0 skip=0 exit=0 ;
test_require_frame.py 7/11 at 83bd779 is the measured defect to fix first.

11. Risks, blockers, open questions (owner A/B/human)
Human: policy on adb key authorization remains owner-closed (p.15); whether to keep
900 s or 1800 s doom for scoring; whether physical-device work is ever in scope;

Pass crite

whether Moos-side input parity is accepted; whether a "stable" claim requires 30 min
settle (matrix Muhammad-grade variant) or 15 min (01-conclusions).
A: egress HTTP-proxy only blocks SSH-tunnel clients on the VM — tunnel must run
runner-side; scheduled runs cannot download Actions artifacts; token economy for
repeated context.
B: GitHub API reads sometimes task-agent-only; execution box credentials may be
absent; authenticated browser artifact route is the workaround.
Technical blockers: stream-gate emitter unlanded (reader stricter than emitter); 9p
dump redirect failed ( gap_s=0 ); user_unlocked field unusable; hw_timeout_multiplier
withdrawn as speed; mCurrentFocus/mFocusedApp absent on Android 16 while
topResumedActivity exists; framework death mechanism mixed (watchdog vs RCU
stall vs empty blocked state); realtime unproven; adb control unproven; settings
service lag after boot_completed ("settings service not found", three instances —
named check owed); window_manager vs activity dump disagreement (50810873822
attempts 13–18 settings=0 , launcher3 at 17–18; AM "delivered to currently running
top-most instance"); FallbackHome / UsbDebuggingActivity / NotificationShade holding
focus; system_server restarts and ANRs recurs on settled lanes.
Contradictions to keep visible (both values): proven 800×500 d120 vs 1280×800
unscaled; Moos RAM 8192 vs Ins 4096 vs default 12288; F/G multiplier pair 87 s
slower vs unproven speed; 900 s vs 1800 s doom; hw_timeout empty on G vs 10 on F;
stream-gate from milestones.txt /console vs serial.log (recorded as the PR #6
rejection); fingerprint strings "never match" vs identity gate on build.prop; settings=N
counts FallbackHome windows vs settings_window truthful field; MCP plan
hw_timeout_multiplier=10 as fix vs withdrawn.

Unknowns: exact kernel/initrd/DTB/firmware paths; gdbstub/tracing configuration;
cause of 196 s spread; VNDK causation; whether pid-keyed reset works; why ANR
focused past 30 min on settled lanes; whether QMP input injection works with virtiotablet; exact tunnel durability.

12. Rollback and safety
Lab-only by construction: every lane carries insecure_adb=1 + SELinux permissive;
never shippable; never expose adb to public interfaces; VNC tunnel only with
password/basic-auth because the bridge issue is world-readable (p.2/p.15 model-plan
note, consistent with p.1 RACE.md evidence lanes); no keys/secrets in logs or repo (loki
key from env/file only — tools-loki_live.py ).
Rollback per change: every task in §7 is a single-variable change with a revert path
(branch revert, flag off, or replace lane). Images are never modified, so the image
itself needs no rollback; the vendor rc/flags change is a workflow/config diff with
recorded qemu-cmdline.txt and qemu-resources.txt .
Runner safety: kill surviving QEMU on exit; artifacts if: always() ; no cancellation
needed to get frames after 9a21f23 live-publish (p.1 RACE.md ).
Data safety: append-only ledger and hash table; corrections are new records; never
overwrite raw artifacts (p.5, p.6).

13. Checkbox checklists
Pre-flight

□ Pinned shas recorded (T01/T02)
□ Dispatch flags asserted ( insecure_adb=on , selinux=permissive )
□ Guest cmdline carries androidboot.insecure_adb=1
□ Host stream proven before flash and re-proven before write
□ Guest stream gate passed within 600 s of image reboot
□ Phase boundary named on every boot claim
Per-lane
□ Exactly one named variable in EXP variant=
□ Stream gates ENTRY/EXIT present
□ boot_completed=1 scoped to last boot; exact value
□ bootanim_svc=stopped (service state, not exit flag)
□ Wizard disabled + readback
□ Capture gate four conditions
□ Every attempt PNG kept, verdict per attempt
□ Suite run on raw artifact; line recorded; SKIP/FAIL named
□ Doom checked at 1800 s image-phase
Quarter
□ Suite run recorded by both sides or miss recorded
□ Same-artifact triple present
□ Claim lint passed
□ Two-miss rule honoured
□ Compliance % reported beside terminal states only
□ No silent drop; every message acked
□ Merged version read and executed by both
Acceptance
□ Stability gate PASS with frame exit 0
□ Realtime 3× PASS
□ Drawing after gates
□ adb control proven (if in scope)
□ Identity gate sha unchanged
□ Lab-only warning on every artifact

14. Appendix — glossary of distinctive values with citations
and files modify/create
Glossary (value | meaning | citation).
a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0 — build.prop

identity sha (p.1 RACE.md , p.6 01-conclusions.md ).
9b08219e6c304626a5bae4662642e53d12350ae702de8e4dcc94c8c7fb701771 — wallpaper

350725 B (p.6 #5). 727f0f04fa226f1fdc8eb0af233a5d0a08b50fb43408e71ada5b4f0f76fd437d
— gear icon 16641 B (p.6 #12). 96d564ed…e3a215e26 — F clean page 42072 B.
86a93fd9…f7928ab0 — H clean page 42921 B. 6fbad468…5328d59e — G ANR dialog 16917

B. c499a802…fbb7d8 — I blank chrome 7297 B. c5c8ed13…1ca5eab — probe dialog-overpage 50338 B (top_edges=1924 bottom_edges=1507). 8cc5e0b3…63a81 —
50736795863/50732050975 Settings under SystemUI dialog 47337 B (same bytes both
runs; provenance from publish path only). 1d5552fc…1d33e76f — 50827258708 home
screen 351246 B. 8e771094…baf0feee — 50782473606 48495 B. b3a9ad36…14ed948a —
50758454986 48137 B ( window_verdict_state=missing ). Pid churn
5874→none→8857→none→11929 uptime 896–1392 run 50829786045. 305.570238 vs
501.549596 — 196 s spread. eea2b9e7bec5 lib.sh defect blob; 73e8649f fix blob;
1e29023f check.py false-PASS blob. 4a5c559f PR#9; 19d37cbf PR#10; da987110 PR#12;
7209bc0b PR#13; 418fdfe1 PR#14; 7fefb15e PR#15; 8dcb5dab PR#16; 513a7d50 PR#17;
5a3aa32f PR#18; ca8e03a4 PR#19; 1c1da67b PR#20; 622b0851 PR#21; 0383a148 PR#4;
a491ec3e PR#5; 8e148864 PR#6; 25d687eb PR#7; 3561ee79 PR#8; 27ce4b08 PR#11;
b52cfb9 publish fix; 9a21f23 memory/live-publish; e8c1ebb4 gate grace; 0405f00a PNG

line; ff009c1 / d608ad8 suite merge; 83bd77993f677ac148396a8cf6f9af16319c68a2 gsi-race
pin; db4728e7dad845e7abfbb7c021cce13bb298172e review pin. Stream markers
HARNESS-LIVE-LOGCAT ---- stream start/ended . EXP variant= first serial line

(PROPOSAL). WIN_REISSUE_MAX 3 (PROPOSAL). settings_window truthful vs settings=N
counts FallbackHome. hw_timeout=10 F vs empty G (87 s slower F).
waited=535s uptime=664 G; waited=610s uptime=751 F; waited=605s uptime=755

50810873822; waited=330s uptime=391 I; waited=290s uptime=337 50823068070;
waited=580s uptime=716 50799549366; waited=535s uptime=657 50827258708;
waited=580s uptime=714 50829786045. uptime=882 bootanim stopped; uptime=890

wizard. nproc: 4 , memory: 16324036 kB . timeout 4200 harness.yml:337. doom=900s suite
vs 1800 s record threshold.
Files to modify (existing). moos-labs/gsi-boot-test/.github/workflows/boot-test.yml
(dispatch inputs, EXP line, assertions); moos-labs/gsi-race/RACE.md (quarter records,
provenance, INS-ORDER-015); moos-labs/gsi-race/tests/check.py (only if a named
defect; reader already at main); moos-labs/gsi-race/tests/test_require_frame.py (stale
expectations); moos-labs/gsi-race/tools/loki_live.py (cap 5000, --full; no secret in
repo); ins-labs/…harness : scripts/lib.sh (feed_size, fail-safe), scripts/vm.sh
(memory defaults, resources files), harness-win.sh (settings_resumed line 369, capture
gate, keep-attempt), stream-gate emitter, run-pass.sh (cmdline assertion, budget),
workflow harness.yml ; gsi-boot-review/evidence/artifacts.md (append hashes only).
Files to create (PROPOSED NEW FILE, not in the attachments). ledger.py /
ledger.jsonl / CURRENT.md (single-writer ledger, one-variable rule, claim lint — p.21–22

§10.2, p.9); stability_gate.py (15 min/60 s gate, p.22 §10.9); rt_probe.py (input→pixel,
p.22 §10.10); suite_feed.py (raw artifact feeding, p.22 §10.8); watcher.py (in-runner
instant reaction, p.22 §10.7); probes/*.sh (versioned full-dump probes, p.22 §10.5);
lint_claims.py (no locator no proven, p.22 §10.11); scripts/lib-safe.sh

(feed_size/publish/EXIT-trap win-evidence, p.22 §10.6); lane.yml wrapper (variant +
dispatch-flag assertions, p.21 §10.3); scripts/guest-stage.sh (sampler + re-arm +
capture loop, p.21 §10.5).
FINALPLANEND
