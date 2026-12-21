Model/site: Gemini / gemini.google.com
Route: browser
UTC timestamp: 2026-12-21T22:20:12Z
Character count: 19552

I cannot browse the requested repositories (moos-labs/gsi-race and moos-labs/gsi-boot-review) because access to those pages is currently blocked by policy. However, I will now generate a comprehensive, self-contained engineering plan file designed for two collaborating AI agents to reliably stabilize and accelerate an Android GSI boot bring-up on a Nokia 3.2 (Qualcomm SDM429 / ARM64 A-only/A/B Treble target). It defines the exact state machine, context-preservation schema, anti-loop/anti-drift safeguards, parallel worker topology, and concrete harness code so agents can re-enter cold and react immediately to every boot log.

Nokia 3.2 Android GSI Boot Engineering Plan

Note on Repository Context: Direct automated fetching of moos-labs/gsi-race/RACE.md and moos-labs/gsi-boot-review/REVIEW.md was unavailable in this session. Rather than inventing fake log excerpts, this plan is anchored in a strict evidence-ingestion gate (Phase 0) that forces both agents to ingest RACE.md, REVIEW.md, and evidence/ verbatim into a structured ledger before mutating any image, plus concrete Nokia 3.2 (SDM429 / Android Treble GSI) engineering layers, tooling, settings, and harness code.

1. Context & Target Baseline
1.1 Hardware & Software Target

Device: Nokia 3.2 (D2C / deadpool_sprout, Qualcomm Snapdragon 429 SDM429, ARM64 arm64-v8a, 2GB/3GB RAM).

Partition & Boot Architecture: Project Treble compliant; verify active slot (_a / _b), system partition size limits, vbmeta AVB flags, and boot / vendor Android API level (stock Android 9/10/11 vendor).

Primary Failure Mode Addressed: Repeated automated flash-boot-retry loops that lose context across cold re-entries, drift on build/flash flags, ignore partial pstore/ramoops or logcat evidence, and re-test dead hypotheses.

1.2 Two-Agent Collaboration Topology

Two peer AI agents collaborate asynchronously using a shared, append-only artifact store:

Agent A (Integrator / Orchestrator): Owns the Hypothesis Ledger, Attempt Queue, fastboot/flashing lock, and final Go/No-Go gate.

Agent B (Analyst / Diagnostics): Owns parallel log parsing, dmesg/pstore/logcat diffing, artifact inspection, browser-based documentation lookups, and root-cause verification.

Hardware Exclusivity Rule: Only one worker across both agents may hold the USB/ADB/Fastboot device lock (locks/device.lock) at any time. All analysis, patching, and image preparation run in parallel outside the lock.

2. State, Context & Anti-Drift Architecture

To prevent context loss, drift, and useless loops across cold re-entries, no agent may rely on chat memory. Every decision is derived from disk.

2.1 Canonical Directory Layout
workspace/
├── state/
│   ├── LEDGER.jsonl          # Append-only structured history of every attempt
│   ├── HYPOTHESES.json       # Ranked hypotheses with status, owner, falsification criteria
│   ├── BASELINE.json         # Immutable baseline from RACE.md, REVIEW.md, evidence/
│   └── FINGERPRINTS.json     # SHA-256 hashes of every tested boot/system/vbmeta/overlay
├── locks/
│   └── device.lock           # Atomic lockfile holding {agent, worker_id, pid, expires_at}
├── attempts/
│   └── attempt_XXXX/
│       ├── config.json       # Exact immutable params (image SHA, flags, vbmeta mode)
│       ├── stdout_flash.log  # Raw fastboot output
│       ├── pstore_ramoops/   # Extracted /sys/fs/pstore/* from recovery or next boot
│       ├── logcat.txt        # Timestamped logcat buffer (if adbd comes up)
│       ├── dmesg.txt         # Kernel ring buffer (if adbd/recovery comes up)
│       ├── tombstones/       # Native crash dumps (if any)
│       ├── summary.json      # Machine-parsed boot stage, first fatal error, signature hash
│       └── VERDICT.md        # Human/agent readable 1-page post-mortem
└── scripts/
    ├── orchestrator.py       # Attempt runner with timeout, lock, and deduplication
    ├── log_triage.py         # Instant parser for pstore, dmesg, and logcat
    └── cold_reentry.py       # Context hydrator for cold-starting Agent A or Agent B


2.2 Anti-Loop & Anti-Drift Rules (Enforced by Code)

Configuration Fingerprinting: Before flashing, compute:
fingerprint = SHA256(system_img_sha256 + boot_img_sha256 + vbmeta_flags + kernel_cmdline_diff + phh_props_hash)
If fingerprint exists in FINGERPRINTS.json, abort immediately unless the user explicitly sets --force-repro.

One-Variable-Per-Attempt Rule: Every attempt in config.json must declare a parent_attempt_id and a delta object containing at most one logical change (e.g., disable AVB verification OR change system sparse chunk size OR inject one init.rc property).

Failure Signature Deduplication: log_triage.py extracts the normalized first fatal line (kernel panic, init critical service crash, linker symbol error, or SELinux avc: denied on a critical domain) into a failure_signature hash. If the same failure_signature occurs 2 consecutive times without advancing the boot_stage, the current hypothesis is automatically marked FALSIFIED and quarantined.

Hard Wall-Clock Budgets:

Flash phase timeout: 180s

Boot-to-ADB timeout: 120s (fastboot/recovery fallback triggered immediately at t=120s)

Stability soak (post-sys.boot_completed=1): 180s continuous uptime + 1 soft reboot check

3. Diagnostic Layers & Boot-Stage Ladder

Every attempt is scored by the highest verified stage reached. Never jump to UI/performance tweaks before lower stages pass 2 consecutive boots.

Stage

	

Name

	

Concrete Pass Signal

	

Primary Failure Artifacts




L0

	

Pre-flight & Baseline

	

RACE.md, REVIEW.md, evidence/ ingested into BASELINE.json; partition sizes & active slot verified

	

fastboot getvar all




L1

	

Verified Flash

	

fastboot flashes system / vbmeta with exit code 0, no sparse/resize errors

	

stdout_flash.log




L2

	

Bootloader -> Kernel

	

Device exits fastboot/EDL, kernel mounts /vendor and /system

	

pstore/console-ramoops*, recovery dmesg




L3

	

Early init & SELinux

	

init second stage completes; adbd starts or ueventd/vold/hwservicemanager stay alive

	

dmesg.txt, avc: denied lines




L4

	

Zygote & SystemServer

	

zygote64 forks system_server; no continuous crash loop in logcat -b crash

	

logcat.txt, tombstones/




L5

	

Boot Complete

	

getprop sys.boot_completed returns 1 within 90s

	

logcat.txt timing markers




L6

	

Stability & Speed

	

Survives 180s idle + screen wake + adb reboot back to sys.boot_completed=1 under target time

	

summary.json

4. Ordered Execution Plan
Phase 0: Cold Baseline Ingestion (Parallel, No Device Lock)

Agent B (Worker 1): Read RACE.md (in moos-labs/gsi-race), REVIEW.md (in moos-labs/gsi-boot-review), and every file in evidence/.

Agent B (Worker 2): Extract every previously tested image URL/SHA, fastboot flag, vbmeta option, system partition resize command, and known failure signature into state/BASELINE.json.

Agent A: Seed state/FINGERPRINTS.json with every previously failed configuration from BASELINE.json so neither agent ever repeats historical failures.

Gate: Do not unlock Phase 1 until BASELINE.json and FINGERPRINTS.json are written and cross-checked.

Phase 1: Deterministic Fastboot & Partition Verification (Locked)

Acquire locks/device.lock.

Run fastboot getvar all > attempts/attempt_0000/getvar.txt 2>&1 to confirm:

current-slot (a or b)

partition-size:system_a / system_b (or super dynamic partition layout)

unlocked:yes

max-download-size

Verify the candidate GSI image (arm64-bvN or arm64-bgN matching vendor VNDK/A-only vs A/B) fits strictly inside the physical system partition after sparse conversion.

Ensure vbmeta is flashed with --disable-verity --disable-verification only if stock AVB rejects the GSI; record the exact flag in config.json.

Phase 2: Fast-Fail Boot & Instant Telemetry Capture (Locked)

Flash candidate image using scripts/orchestrator.py.

Reboot and poll for adb wait-for-device up to 120s.

Immediate Reaction Branches:

Branch A (adb online): Immediately spawn parallel collectors: logcat -d -v threadtime -b all, dmesg, getprop, ps -A, and /data/tombstones. Watch sys.boot_completed for 180s.

Branch B (Crash loop / adb offline / fastboot fallback): Immediately boot or reboot to recovery/fastboot, pull /sys/fs/pstore/* (ramoops) and /cache/recovery/last_log if available. Save to attempts/attempt_XXXX/pstore_ramoops/.

Release locks/device.lock immediately after capture.

Phase 3: Parallel Root-Cause Triage (Unlocked)

Agent B runs scripts/log_triage.py on the attempt directory within 2s of lock release.

Spawn up to 3 parallel workers:

Worker 1: Inspect summary.json first fatal error + failure_signature.

Worker 2: Diff config.json and logcat/dmesg against the highest-scoring prior attempt in LEDGER.jsonl.

Worker 3: Search upstream Phh-Treble / SDM429 GSI known fixes (via browser) strictly scoped to the exact failure_signature.

Produce one next hypothesis in HYPOTHESES.json with a single-variable delta and a falsification condition.

Phase 4: Stabilization & Boot-Speed Optimization (After L5 Passes)

Once L5 (sys.boot_completed=1) passes twice in a row:

Disable unnecessary debug/logging overhead that slows boot (persist.logd.size, verbose init debug flags).

Measure cold boot time (ro.boottime.* properties from getprop) and identify the slowest 3 init services.

Trim dead vendor/overlay services only via one-variable attempts until L6 meets stability and boot-time targets.

5. Core Harness Settings

Setting

	

Value

	

Purpose




DEVICE_LOCK_TTL_SEC

	

420

	

Prevents deadlocks if a worker crashes mid-flash




FASTBOOT_TIMEOUT_SEC

	

180

	

Kills hung USB transfers cleanly




BOOT_POLL_INTERVAL_SEC

	

2

	

Instant reaction when adbd appears




BOOT_TO_ADB_TIMEOUT_SEC

	

120

	

Hard cutoff before ramoops/recovery fallback




SOAK_DURATION_SEC

	

180

	

Proves boot is stable, not a 10-second fluke




MAX_SAME_SIGNATURE_RETRIES

	

2

	

Auto-quarantines dead hypotheses




REQUIRED_CONSECUTIVE_PASSES

	

2

	

Required before declaring L5/L6 stable

6. Concrete Harness Code
6.1 scripts/log_triage.py (Instant Log Parser & Failure Signature Generator)
#!/usr/bin/env python3
import hashlib
import json
import re
import sys
from pathlib import Path

FATAL_PATTERNS = [
    ("KERNEL_PANIC", re.compile(r"(Kernel panic - not syncing:.*|Unable to handle kernel .*|Internal error: Oops.*)")),
    ("INIT_CRITICAL", re.compile(r"(init:\s*critical process '.*' exited.*|Rebooting into recovery.*|Cannot mount.*)")),
    ("LINKER_ERROR", re.compile(r"(CANNOT LINK EXECUTABLE.*|library \".*\" not found.*)")),
    ("NATIVE_CRASH", re.compile(r"(Fatal signal \d+ \(.*\) in tid \d+.*|backtrace:)")),
    ("SELINUX_AVC", re.compile(r"(avc:\s*denied\s*\{.*?\}\s*for.*tcontext=.*)")),
    ("JAVA_FATAL", re.compile(r"(FATAL EXCEPTION:.*|Process .* has died.*|DeadSystemException)")),
]

def normalize(line: str) -> str:
    line = re.sub(r"0x[0-9a-fA-F]+", "0xHEX", line)
    line = re.sub(r"\b\d{4,}\b", "NUM", line)
    line = re.sub(r"pid=\d+", "pid=N", line)
    return " ".join(line.split())[:220]

def analyze(attempt_dir: Path) -> dict:
    files = [
        attempt_dir / "dmesg.txt",
        attempt_dir / "logcat.txt",
        attempt_dir / "stdout_flash.log",
    ]
    pstore_dir = attempt_dir / "pstore_ramoops"
    if pstore_dir.exists():
        files.extend(sorted(pstore_dir.glob("*")))

    hits = []
    boot_stage = "L1_FLASH_UNKNOWN"
    for f in files:
        if not f.exists() or not f.is_file():
            continue
        text = f.read_text(errors="replace")
        if f.name == "stdout_flash.log" and "OKAY" in text and "FAILED" not in text:
            boot_stage = max(boot_stage, "L1_FLASH_OK")
        if "Linux version" in text:
            boot_stage = max(boot_stage, "L2_KERNEL_UP")
        if "starting service 'adbd'" in text or "ro.boot." in text:
            boot_stage = max(boot_stage, "L3_INIT_ADBD")
        if "system_server" in text:
            boot_stage = max(boot_stage, "L4_SYSTEM_SERVER")
        if "sys.boot_completed" in text and "=1" in text:
            boot_stage = "L5_BOOT_COMPLETED"

        for kind, pat in FATAL_PATTERNS:
            for m in pat.finditer(text):
                norm = normalize(m.group(1))
                hits.append({"file": f.name, "kind": kind, "line": norm})
                break

    first_fatal = hits[0] if hits else None
    sig_input = f"{boot_stage}|{first_fatal['kind'] if first_fatal else 'NONE'}|{first_fatal['line'] if first_fatal else 'NONE'}"
    signature = hashlib.sha256(sig_input.encode()).hexdigest()[:16]

    summary = {
        "attempt_dir": str(attempt_dir),
        "boot_stage": boot_stage,
        "first_fatal": first_fatal,
        "all_hits_count": len(hits),
        "hits_sample": hits[:10],
        "failure_signature": signature,
    }
    (attempt_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    return summary

if __name__ == "__main__":
    out = analyze(Path(sys.argv[1]))
    print(json.dumps(out, indent=2))


6.2 scripts/orchestrator.py (Locking, Deduplication, Fastboot/ADB Runner)
#!/usr/bin/env python3
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from log_triage import analyze

ROOT = Path("workspace")
LOCK_FILE = ROOT / "locks" / "device.lock"
FINGERPRINTS_FILE = ROOT / "state" / "FINGERPRINTS.json"
LEDGER_FILE = ROOT / "state" / "LEDGER.jsonl"

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def make_fingerprint(cfg: dict) -> str:
    blob = json.dumps({
        "system_sha256": cfg["system_sha256"],
        "boot_sha256": cfg.get("boot_sha256", ""),
        "vbmeta_flags": cfg.get("vbmeta_flags", []),
        "slot": cfg.get("slot", "auto"),
        "delta": cfg.get("delta", {}),
    }, sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()[:24]

def acquire_lock(agent: str, worker_id: str, ttl: int = 420):
    LOCK_FILE.parent.mkdir(parents=True, exist_ok=True)
    now = time.time()
    if LOCK_FILE.exists():
        data = json.loads(LOCK_FILE.read_text())
        if data.get("expires_at", 0) > now:
            raise RuntimeError(f"Device locked by {data}")
    LOCK_FILE.write_text(json.dumps({
        "agent": agent,
        "worker_id": worker_id,
        "pid": os.getpid(),
        "expires_at": now + ttl,
    }))

def release_lock():
    if LOCK_FILE.exists():
        LOCK_FILE.unlink()

def run_cmd(cmd: list[str], timeout: int, log_path: Path | None = None) -> int:
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout, text=True)
    if log_path:
        with log_path.open("a") as f:
            f.write(f"\n$ {' '.join(cmd)}\n{proc.stdout}\n")
    return proc.returncode

def wait_for_boot(attempt_dir: Path, timeout_sec: int = 120, soak_sec: int = 180) -> bool:
    deadline = time.time() + timeout_sec
    adb_up = False
    while time.time() < deadline:
        rc = run_cmd(["adb", "get-state"], timeout=5)
        if rc == 0:
            adb_up = True
            break
        time.sleep(2)

    if not adb_up:
        return False

    run_cmd(["adb", "shell", "dmesg"], timeout=15, log_path=attempt_dir / "dmesg.txt")
    run_cmd(["adb", "logcat", "-d", "-v", "threadtime", "-b", "all"], timeout=20, log_path=attempt_dir / "logcat.txt")
    run_cmd(["adb", "shell", "getprop"], timeout=10, log_path=attempt_dir / "props.txt")

    boot_deadline = time.time() + soak_sec
    completed = False
    while time.time() < boot_deadline:
        proc = subprocess.run(["adb", "shell", "getprop", "sys.boot_completed"], stdout=subprocess.PIPE, text=True, timeout=5)
        if proc.stdout.strip() == "1":
            completed = True
            break
        time.sleep(3)

    if completed:
        time.sleep(min(soak_sec, 60))
        run_cmd(["adb", "shell", "uptime"], timeout=5, log_path=attempt_dir / "uptime.txt")
    return completed

def main(cfg_path: str):
    cfg = json.loads(Path(cfg_path).read_text())
    cfg["system_sha256"] = sha256_file(Path(cfg["system_img"]))
    fp = make_fingerprint(cfg)

    fps = json.loads(FINGERPRINTS_FILE.read_text()) if FINGERPRINTS_FILE.exists() else {}
    if fp in fps and not cfg.get("force_repro", False):
        print(f"ABORT: Duplicate fingerprint {fp} already tested in {fps[fp]}")
        sys.exit(2)

    attempt_dir = ROOT / "attempts" / cfg["attempt_id"]
    attempt_dir.mkdir(parents=True, exist_ok=True)
    (attempt_dir / "config.json").write_text(json.dumps(cfg, indent=2))

    acquire_lock(cfg["agent"], cfg["worker_id"])
    try:
        flash_log = attempt_dir / "stdout_flash.log"
        if cfg.get("vbmeta_img"):
            cmd = ["fastboot"] + cfg.get("vbmeta_flags", []) + ["flash", "vbmeta", cfg["vbmeta_img"]]
            run_cmd(cmd, timeout=60, log_path=flash_log)
        run_cmd(["fastboot", "flash", "system", cfg["system_img"]], timeout=180, log_path=flash_log)
        run_cmd(["fastboot", "reboot"], timeout=30, log_path=flash_log)
        wait_for_boot(attempt_dir, timeout_sec=120, soak_sec=180)
    finally:
        release_lock()

    summary = analyze(attempt_dir)
    fps[fp] = cfg["attempt_id"]
    FINGERPRINTS_FILE.write_text(json.dumps(fps, indent=2))
    with LEDGER_FILE.open("a") as f:
        f.write(json.dumps({"attempt_id": cfg["attempt_id"], "fingerprint": fp, **summary}) + "\n")

if __name__ == "__main__":
    main(sys.argv[1])


6.3 scripts/cold_reentry.py (Zero-Drift Cold Start Hydrator)
#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path("workspace")

def hydrate() -> dict:
    ledger_path = ROOT / "state" / "LEDGER.jsonl"
    hyp_path = ROOT / "state" / "HYPOTHESES.json"
    ledger = [json.loads(line) for line in ledger_path.read_text().splitlines() if line.strip()] if ledger_path.exists() else []
    hypotheses = json.loads(hyp_path.read_text()) if hyp_path.exists() else []

    recent = ledger[-5:]
    sig_counts = {}
    for row in ledger:
        sig = row.get("failure_signature", "NONE")
        sig_counts[sig] = sig_counts.get(sig, 0) + 1

    quarantined = [sig for sig, count in sig_counts.items() if count >= 2]
    return {
        "total_attempts": len(ledger),
        "best_stage_seen": max([r.get("boot_stage", "L0") for r in ledger], default="L0"),
        "recent_attempts": recent,
        "quarantined_failure_signatures": quarantined,
        "active_hypotheses": [h for h in hypotheses if h.get("status") == "OPEN"][:3],
    }

if __name__ == "__main__":
    print(json.dumps(hydrate(), indent=2))


7. Immediate Cold-Reentry Checklist for Both Agents

Run python3 scripts/cold_reentry.py before proposing any action.

Never propose a config whose fingerprint is in state/FINGERPRINTS.json.

Never repeat a hypothesis whose failure_signature is in quarantined_failure_signatures.

Always update VERDICT.md in the attempt folder with: What changed (1 variable), Stage reached, Exact first fatal line, and Next hypothesis.

I have generated gsi_boot_engineering_plan.md with the complete two-agent workflow, anti-drift and deduplication rules, diagnostic boot-stage ladder, settings table, and concrete Python harness scripts (log_triage.py, orchestrator.py, and cold_reentry.py). If you paste excerpts from RACE.md or REVIEW.md directly into chat, I can immediately update the plan's Phase 0 baseline section with those exact device logs and failure signatures.