# Gemini — browser route plan (2026-12-22)

Route: browser. Date: 2026-12-22. Source: gemini.google.com
(https://gemini.google.com/app/546f7063bd96eba4), free browser route,
assistant Google account already signed in. Brief: `brief.md` in this
folder. Answer verbatim below, not truncated.

---

LineageOS 23.2 GSI under QEMU TCG — Execution & Stabilization Plan

Scope: Single-file operational plan for Moos (moos-labs) and Ins (ins-labs).

Hard Constraints: English only. No KVM. No paid services. No x86. Never modify GSI image bytes (SHA gate untouched). Never propose authorizing ADB keys (owner-closed). Every claim carries an explicit grade: proven or unproven-with-falsifier.

1. Context, Definitions & Evidence Grades
1.1 Owner Goals & Pass/Fail Definitions

Stability (Priority 1): Responsive UI, no ANR dialog. Gate: system_server/framework PID unchanged for 15 min after boot_completed; Settings focused (not ANR dialog, NotificationShade, or FallbackHome) for 60 continuous seconds; screencap pixels show Settings surface. Status: never passed.

Realtime Control (Priority 2): Screen visible as it updates + post-boot command execution. Gate: 1 input event -> visible pixel change in the next captured frame. Status: unproven.

Drawing (Priority 3): Deferred until Priorities 1 and 2 pass.

Deliverable: Free, rerunnable ROM/app-test automation pipeline.

1.2 Shared Repositories & Clocks

Report repo (public): https://github.com/moos-labs/gsi-boot-review (01-conclusions..07-quarters, evidence/ raw files + hash table).

Context repo (private, summarized): moos-labs/gsi-race (RACE.md, tests/check.py 13 checks, owner orders: newest-overrides-oldest).

Boot test workflow (public): moos-labs/gsi-boot-test, branch v53-arm64, .github/workflows/boot-test.yml.

Clocks & Rules: 15s reply clock, 5m merge clock, cross-merge (merger != author + clean review round).

1.3 Evidence Ledger
Item	Grade	Falsifier / Anchor
Host: GitHub Actions arm64, 4 vCPU / 16 GB, no /dev/kvm, QEMU TCG	proven	Runner capability check (/dev/kvm absent).
QEMU: 4 cores, 8192 MB, ramfb, virtio-blk/net, usb-tablet/kbd, hostfwd 5555/5554, VNC 127.0.0.1:1, websockify/noVNC 6080->5901	proven	Process/port table in workflow log.
Tunnel broken (localtunnel dead, trycloudflare blocked)	proven	Egress probe returns non-200/timeout.
Guest: unmodified LineageOS 23.2 GSI (Android 16, arm64 A-only vanilla ext4 SAR)	proven	SHA-256 equals baseline gate.
vendor rc LD_LIBRARY_PATH=/apex/com.android.os.statsd/lib64 + ro.vndk.version=34	proven	Active in v53-arm64 workflow.
Causal claim: linkerconfig missing VNDK v36 APEX causes boot/ANR	unproven-with-falsifier	Lane pair A/B toggling ro.vndk.version / LD_LIBRARY_PATH alone; falsified if PID churn & ANR counts match.
insecure_adb=1 + SELinux permissive required for adbd on lab lanes	proven	Enforcing/secure lane fails adbd startup.
Setup wizard disabled, device_provisioned=1, user_setup_complete=1, anim=0, bootanim killed, USB debugging on	proven	Props/settings dump in v53-arm64.
Screencap loop 5s; wallpaper PNG 350725B sha256 9b08219e... (run 50829786045)	proven	Artifact hash check.
GitHub Issue #1 bridge (5s poll, hvc1 root shell, 4000-char cap, 4.4s avg latency); Loki streamer (10s, 2000-char line cap)	proven	Bridge & Loki logs.
boot_completed repeats (~650-765s recent; 305s vs 501s spread cause unproven)	proven (spread unproven-with-falsifier)	Timestamp diff across lanes; falsified if QEMU TCG flags normalize spread.
check.py false-PASS kills executed; lib.sh feed_size fix on main supersedes PR #15	proven	Git history & prior kill logs.
Stability REJECTED: PID churn 5874->none->8857->none->11929 (uptime 896-1392s, run 50829786045); ANR focused on all 5 Moos lanes 2026-12-21 22:11 EET	proven	dumpsys input | grep -A4 FocusedWindows: & PID logs.
screencap -d 0 invalid Display Id; pm disable com.android.phone alone insufficient	proven	Live command outputs.
Untested TCG/guest hypotheses (CPU A/B, SVE, GICv3, tb-size, virtio-blk cache/io_uring, ramfb/virtio-gpu, skiagl/30Hz, dexopt off, delayed host-adb, PID-keyed reset)	unproven-with-falsifier	Single-variable lane matrix below.

2. Layer Architecture, Exact Settings & Code
2.1 Executor Capabilities & Constraints

Moos (moos-labs): Linux VM, HTTP-proxy-only egress (no UDP, raw TCP, SSH, RustDesk client). Spawn parallel subagents, shell/crons/hooks, GitHub API, free model panels, Loki/Grafana. Minimize re-sent context; prefer LLM-free scripts.

Ins (ins-labs): Up to 25 parallel subagents, ins-labs org + harness repo, bot-only Slack channel, free panels; execution box may lack creds until minted.

Shared Rule: 1 dedicated agent per live lane, 1 reviewer (merger != author), 1 coordinator. No metric-only quarters.

2.2 Layer Matrix
Layer	Target Config	Rationale	Grade
Host Runner	ubuntu-24.04-arm64 (4 vCPU, 16 GB), ~6h lane budget, rebase Ins onto main lib.sh + harness-win.sh	Eliminates feed_size defect & stale harness divergence.	proven (rebase); unproven-with-falsifier (6h stability)
QEMU TCG	-machine virt,gic-version=3 -cpu cortex-a76,sve=off -smp 4 -m 8192 -accel tcg,thread=multi,tb-size=256	Tests GICv3, A76, SVE off, tb-size against default TCG.	unproven-with-falsifier
Storage/Net	Read-only/overlay cow backing over unmodified GSI; virtio-blk-pci,cache=unsafe,aio=native; virtio-net-pci + hostfwd 5555/5554	Preserves GSI SHA; reduces TCG block overhead.	unproven-with-falsifier
Guest Init/Props	Keep v53-arm64 baseline; isolate ro.vndk.version & LD_LIBRARY_PATH in separate lanes	Lab-only insecure_adb=1 + permissive; proves VNDK causality.	unproven-with-falsifier
Framework	Log system_server PID; gate ANR storms before pm tweaks; PID-keyed reset on churn	Prevents stale-PID loops & silent restarts.	unproven-with-falsifier
Display/Input	Standardize 800x500 density 120 across Moos+Ins; usb-tablet + usb-kbd; ramfb (A) vs virtio-gpu-pci (B)	Removes resolution/device drift (800x500 vs 1280x800).	unproven-with-falsifier
Bridge/Transport	Issue #1 hvc1 bridge (5s poll) + authenticated loopback/SSH-over-HTTP-tunnel control plane (no dead localtunnel)	Fixes unexercised realtime transport.	unproven-with-falsifier
Logging	Raw artifacts + SHA manifest per lane; Loki (10s, 2000-char cap) + full logcat file archive	Stops truncation blindness & summary-only grading.	proven (Loki); unproven-with-falsifier (full archive)
Suite	tests/check.py (13 checks) reading raw artifacts + terminal-state gates	Prevents grader gaming.	proven (harness); unproven-with-falsifier (gate pass)

2.3 Exact Code Artifacts
A. Rebase & Window Probe (scripts/step0_probe.sh)
Bash
#!/usr/bin/env bash
set -euo pipefail
RUN_ID="${1:?run_id required}"
OUT="artifacts/${RUN_ID}/step0"
mkdir -p "$OUT"

git fetch origin main
git checkout -B "probe-${RUN_ID}" origin/main
sha256sum "${GSI_IMG_PATH}" | tee "${OUT}/gsi.sha256"
grep -E 'CONFIG_ANDROID_BINDERFS|CONFIG_PSI' /proc/config.gz 2>/dev/null || true > "${OUT}/host_kconfig.txt"
./harness-win.sh --run-id "${RUN_ID}" --out "${OUT}" 2>&1 | tee "${OUT}/harness-win.log"

B. Single-Variable QEMU Launch Wrapper (scripts/launch_qemu_lane.sh)
Bash
#!/usr/bin/env bash
set -euo pipefail
LANE_ID="${1:?lane_id}"
VARIANT="${2:-baseline}" # baseline | vndk_off | cpu_a57 | sve_on | gic_max | tb_1024 | blk_unsafe | gpu_virtio
GSI_BASE="${GSI_IMG_PATH:?}"
WORK="/tmp/lane-${LANE_ID}"
mkdir -p "$WORK"
qemu-img create -f qcow2 -F raw -b "$GSI_BASE" "$WORK/overlay.qcow2"

CPU="cortex-a76,sve=off"; GIC="3"; TB="256"; BLK_CACHE="writeback"; VGA="-device ramfb"
case "$VARIANT" in
  cpu_a57)    CPU="cortex-a57" ;;
  sve_on)     CPU="cortex-a76,sve=on" ;;
  gic_max)    GIC="max" ;;
  tb_1024)    TB="1024" ;;
  blk_unsafe) BLK_CACHE="unsafe" ;;
  gpu_virtio) VGA="-device virtio-gpu-pci" ;;
esac

exec qemu-system-aarch64 \
  -machine "virt,gic-version=${GIC}" -cpu "$CPU" -smp 4 -m 8192 \
  -accel "tcg,thread=multi,tb-size=${TB}" \
  -drive "file=${WORK}/overlay.qcow2,if=none,id=hd0,format=qcow2,cache=${BLK_CACHE}" \
  -device virtio-blk-pci,drive=hd0 \
  $VGA \
  -netdev "user,id=net0,hostfwd=tcp:127.0.0.1:5555-:5555,hostfwd=tcp:127.0.0.1:5554-:5554" \
  -device virtio-net-pci,netdev=net0 \
  -device qemu-xhci -device usb-tablet -device usb-kbd \
  -chardev "stdio,id=hvc1,signal=off" -device "virtio-serial-pci" -device "virtserialport,chardev=hvc1,name=hvc1" \
  -vnc "127.0.0.1:1" -display none

C. PID-Keyed Stability & Pixel Gate (scripts/stability_gate.py)
Python
import hashlib, json, subprocess, sys, time

def adb(cmd):
    return subprocess.check_output(["adb", "-s", "127.0.0.1:5555", "shell", cmd], text=True, timeout=15).strip()

def screencap_sha():
    raw = subprocess.check_output(["adb", "-s", "127.0.0.1:5555", "exec-out", "screencap -p"], timeout=20)
    return hashlib.sha256(raw).hexdigest(), len(raw)

def main():
    out_path = sys.argv[1]
    boot_ts = time.time()
    pids, focus_log, anr_count = [], 0, 0
    settings_streak = 0.0
    last_t = time.time()

    while time.time() - boot_ts < 1200:
        now = time.time(); dt = now - last_t; last_t = now
        try:
            pid = adb("pidof system_server")
            focus = adb("dumpsys input | grep -A4 FocusedWindows:")
            anr_txt = adb("ls /data/anr 2>/dev/null | wc -l")
            anr_count = int(anr_txt or "0")
        except Exception as e:
            pids.append((round(now - boot_ts, 1), f"ERR:{e}"))
            time.sleep(5); continue

        if not pids or pids[-1][1] != pid:
            pids.append((round(now - boot_ts, 1), pid))
            settings_streak = 0.0

        is_settings = ("com.android.settings" in focus) and ("Application Not Responding" not in focus)
        settings_streak = (settings_streak + dt) if is_settings else 0.0
        focus_log += 1

        if settings_streak >= 60.0 and len(pids) == 1 and anr_count == 0:
            sha, sz = screencap_sha()
            json.dump({"status": "PASS", "pids": pids, "anr": anr_count, "sha": sha, "bytes": sz}, open(out_path, "w"))
            return 0
        time.sleep(5)

    json.dump({"status": "FAIL", "pids": pids, "anr": anr_count, "samples": focus_log}, open(out_path, "w"))
    return 1

if __name__ == "__main__":
    sys.exit(main())

3. Sequenced Execution Plan & Lane Lifecycle
3.1 Attempt Matrix (One Variable per Lane)
Order	Lane ID	Isolated Variable	Pass Gate	Doom / Kill Criterion
0	L0-probe	Rebase Ins onto main + harness-win.sh (no guest edit)	binderfs state, kconfig, window output archived	Missing raw output -> hard stop.
1	L1-vndk-a	Remove ro.vndk.version=34 & statsd LD_LIBRARY_PATH	Lower PID churn or ANR count vs L1-vndk-b	Identical PID churn & ANRs after 20m -> falsifies VNDK claim.
2	L2-tcg-cpu	cortex-a57 vs cortex-a76,sve=off (tb-size=256)	boot_completed spread < 60s	Host hang / TCG abort.
3	L3-blk	virtio-blk cache=unsafe	Faster boot & lower iowait	Overlay corruption / fsck panic.
4	L4-gpu	virtio-gpu-pci vs ramfb (800x500 density 120)	Clean frame + input tap -> pixel delta	Black screen / zero frames for 3m.
5	L5-pid-reset	PID-keyed started/service_lost reset on churn	system_server PID stable 15m + Settings 60s	ANR focused at 20m -> abort lane.

3.2 Settled-Lane Preservation (Stop Wasting 55-60m Runners)

Freeze, don't recycle: When a lane settles (load < 2.5, ANR delta 0 for >= 10m), stop spawning replacement storm lanes against that lane.

Checkpoint & handoff: At t = 40m runner age, snapshot guest state via hvc1 + Issue #1 control commands; run stability_gate.py and realtime tap test before runner TTL (~55-60m).

Two-pool scheduling: Pool A (1-2 long-lived stability/control lanes) vs Pool B (ephemeral single-variable falsifier lanes).

4. Context, Test, Log Preservation & Agent Topology
4.1 Single Source of Truth & Raw Archiving

Canonical state: moos-labs/gsi-race/RACE.md (owner orders newest-overrides-oldest). Every quarter appends a pinned commit SHA and artifact bundle SHA-256; carried labels are forbidden without re-reading the live file at that SHA.

Raw bundle layout: artifacts/<run_id>/<lane_id>/{manifest.json,qemu.log,logcat.txt,dumpsys_input.txt,frames/*.png,gate.json}.

Suite rule: tests/check.py (13 checks) executes strictly against raw files in artifacts/, never against chat summaries or Slack prose.

4.2 Split Parallel Agents & Ownership Checklists

Coordinator (1): Enforces 15s reply / 5m merge clocks; updates RACE.md pointers; blocks any PR where merger == author.

Per-Attempt Agents (1/lane, Moos + Ins): Own 1 variable, archive raw logs, post terminal gate.json status.

Reviewer (1, opposite org): Verifies diff against v53-arm64, confirms check.py ran on raw artifacts, signs cross-merge.

4.3 Latency Budgets & Reaction Loops

Loki streamer: 10s poll; alert on ANR in or Fatal signal.

Issue #1 bridge: 5s poll (4.4s lower-bound latency); keep commands < 200 chars; write full outputs to file, return SHA + tail to comment.

Quarter hook: Mandatory runner-start check.py + end-of-quarter guest diff check.

5. Anti-Drift Rules

No metric without terminal state: Every check must emit PASS or FAIL with PIDs, ANR count, and frame SHA.

No carried label without re-read: Re-read target file/SHA before acting.

No quarter without a landed guest-side change: Harness/grader-only quarters are rejected as non-progress.

Falsifier per hypothesis: State the exact observation that kills the claim before launching.

Kill loops: Terminate any lane with >= 3 system_server PID changes in 10m, unchanged ANR focus after L0-probe rebase, or check.py mismatch.

6. Realtime Control Route (Drawing Last)
6.1 Transport Ranking (No Paid Services, No localtunnel/trycloudflare)

Authenticated SSH/SOCKS over HTTP-proxy-compatible WebSocket/TLS relay (or pre-bound runner-side reverse relay with short-lived HMAC token): supports ADB 5555 + VNC 5901 with auth.

GitHub Issue #1 hvc1 bridge (fallback): Proven proven command path; 5s polling floor; unsuitable for sub-second dragging.

Raw VNC/ADB exposure: Rejected (no auth / blocked by egress).

6.2 Realtime Input -> Pixel-Delta Probe (scripts/rt_probe.py)
Python
import hashlib, subprocess, sys, time

def cap():
    data = subprocess.check_output(["adb", "-s", "127.0.0.1:5555", "exec-out", "screencap -p"], timeout=15)
    return hashlib.sha256(data).hexdigest()

def main():
    before = cap()
    t0 = time.monotonic()
    subprocess.check_call(["adb", "-s", "127.0.0.1:5555", "shell", "input keyevent KEYCODE_DPAD_DOWN"], timeout=10)
    for _ in range(6):
        time.sleep(1.0)
        after = cap()
        if after != before:
            print(f"PASS delta_s={time.monotonic()-t0:.2f} before={before[:12]} after={after[:12]}")
            return 0
    print(f"FAIL no_pixel_delta before={before[:12]}")
    return 1

if __name__ == "__main__":
    sys.exit(main())


Drawing policy: Enable custom overlays/drawing only after both stability_gate.py (PASS) and rt_probe.py (PASS) are archived in the same run.

7. Risks, Security Caveats & TCG Abandonment Criteria

Security: insecure_adb=1 and SELinux permissive are lab-only (proven necessary for current adbd); never ship or merge into release branches; keep ADB key authorization closed.

Data integrity: Overlay qcow2 backing keeps the original GSI SHA untouched.

Abandon TCG approach if ANY occur after L0..L5:

system_server PID churn remains >= 2 per 15m across both cortex-a76,sve=off and cortex-a57 with ro.vndk.version toggled.

dumpsys input keeps ANR focused past 30m even after settling.

rt_probe.py shows 0 pixel deltas across 10 consecutive input events on 800x500 density 120.

Median boot_completed exceeds 900s on 4-core TCG (automation ROI collapses).

Next concrete steps for this plan:
Add raw-artifact checks to check.py
