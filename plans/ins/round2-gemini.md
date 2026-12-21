Site: Gemini (gemini.google.com)
Route: browser
Model read repositories itself: No. It initially could not reach either repository; the revised answer used the seven supplied gsi-boot-review report files. RACE.md was not read.
Initial repository-access statement from the first answer: "Neither [https://github.com/moos-labs/gsi-boot-review](https://github.com/moos-labs/gsi-boot-review) (README.md, 01-conclusions.md–06-root-causes.md) nor [https://github.com/moos-labs/gsi-race](https://github.com/moos-labs/gsi-race) (RACE.md, tests/, tools/) is publicly indexed or reachable from this environment, and no local checkout is mounted."
Timestamp: 2026-12-22 00:44 EET
Character count: 21770
---
Dual-Agent Pipeline Hardening Plan: LineageOS 23.2 GSI Boot, Stability & Control

Provenance & Epistemic Boundary

Grounded in supplied review record (gsi-boot-review): All facts about the LineageOS 23.2 GSI (Android 16, arm64) GitHub Actions QEMU TCG (no-KVM) lab runs, evidence grades, run 50829786045, run-50562770380-settings-about.png, scripts/lib.sh feed_size(), check.py, boot-test.yml (v53-arm64), harness 0259ddea, and the failures/root causes of Moos (M) and Ins (I).

Unknown (not supplied): RACE.md and tests//tools/ from moos-labs/gsi-race, 07-quarters.md, evidence/model-fanout-mine/decisive-experiment-matrix-20261221.md, raw serial.log lines beyond those cited, exact LIVE-CMD comment-to-run mappings, and any shippable (enforcing SELinux + non-insecure-adb) configuration. No contents of RACE.md are assumed or implied.

Proposed implementation choices: The .agent-state/ layout, lease protocol, fingerprint circuit breaker, cache-keyed reuse rules, browser/API worker wrappers, and tools/pipeline_ctl.py below.

Lab Recipe Warning (Grounded): Every success in the supplied record used insecure_adb=1 and permissive SELinux on QEMU TCG. This plan hardens execution determinism, observability, and cold-start recovery for the lab pipeline; it does not claim a shippable/enforcing-SELinux production release.

1. Context & Grounded Findings
1.1 System Under Review (Grounded)

Target: LineageOS 23.2 GSI (Android 16, arm64; reported-only v2026.05.24 SHA gate) on GitHub Actions arm64 runners under QEMU TCG (4 cores, 8192MB ramfb, no KVM).

Known configuration in booting lanes: Vendor rc export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64 + ro.vndk.version=34 (.github/workflows/boot-test.yml on v53-arm64).

Observed milestones in run 50829786045: boot_completed (uptime 714), BOOTANIM-SVC state=stopped (uptime 882), wizard_in_disabled_list=1 (uptime 890), 18 window-loop attempts across framework PID churn 5874 -> none -> 8857 -> none -> 11929, kept frame HARNESS-WIN-KEPT attempt=3 bytes=350725 (1280x800, sha256 9b08219e...), window_state=missing component=none.

Known defects & root causes (ranked 06-root-causes.md):

Unisolated variables (e.g., identical clone lanes, 800x500 density120 vs 1280x800 divergence).

Acting on carried labels/cached reads without re-reading pinned source (e5a7104 discipline).

Guest window loop targeting a replaced framework PID.

Unarchived/unversioned probe outputs; suites grading summaries instead of raw artifacts (and vice versa).

Non-fail-safe scripts/lib.sh feed defect on harness branches (eea2b9e7bec5 line 819; fix on main 73e8649f feed_size()).

Standing falsifiers / next checks (05-unproven.md): (1) mount | grep -E 'binder|ashmem' + CONFIG_ANDROID_BINDERFS; (2) VNDK/odsign counterfactual (one lane removed, one restored); (3) one input event -> one changed pixel in the next captured frame.

1.2 Unknowns Due to Missing RACE.md (Explicitly Unresolved)

Exact race/ordering invariants, state machines, and CLI contracts defined in moos-labs/gsi-race/RACE.md, tests/, and tools/.

Exact 07-quarters.md verdicts and evidence/ artifact hashes.

Exact LIVE-CMD comment-to-run-id bindings and full serial.log / dumpsys input raw captures.

2. Dual-Agent Architecture & Layers

Two collaborating agents share one workspace and never rely on chat memory as the source of truth:

Agent A (Fixer / Isolation Lane — maps to M implementation & A/B work): Owns single-variable hypotheses, harness/main rebases, config diffs, and RACE.md-derived code patches (once ingested).

Agent B (Verifier / Adversarial Lane — maps to I verification & evidence work): Owns pinned-SHA source checks, raw artifact/pixel/trace inspection, check.py / lib.sh feed validation, browser-driven dashboard/bridge verification, and falsifier execution.

Each agent can spawn bounded parallel workers for:

Shell/Test workers: pytest, node --test, ADB/QEMU probes, check.py against raw artifacts.

Browser workers: Headless Playwright/Chromium driving bridge issues, log viewers, or artifact galleries (capturing console.log, net.har, trace.zip, PNGs).

Model API workers: Bounded fan-out calls with strict concurrency/RPM caps and response caching.

Scheduled workers: Delayed retries, TTL lease sweeps, and cross-agent handoffs.

Workspace Layers
Directory tree
3. Settings & Anti-Drift Controls
JSON
How Context, Tests, and Logs Are Preserved & Reused Without Drift

Cold Re-Entry (reenter_cold): Every agent starts by reading manifest.json, the tail of attempts.jsonl, due items in schedule/queue.jsonl, its own notes/<agent>.md, and the peer's latest handoff. No reliance on prior chat turns.

Pinned Reuse Keys: A prior PASS is reused only if (suite_id, git_sha, config_hash, fixtures_hash, schema_version) match and its referenced artifact directory still exists with matching SHA-256.

Zero-Drift Source Rule: Any assertion about lib.sh, check.py, or harness-win.sh must carry a pinned commit/blob SHA; stale cached reads are rejected at ingestion.

Fingerprint Circuit Breaker: Worker failures are normalized (stripping timestamps, hex pointers, line/col jitter) into a 16-char SHA-256 fingerprint. Hitting max_attempts_per_fingerprint opens the circuit, blocks blind retries, and schedules a cross-agent escalation task.

Instant Batch Reaction: run_batch() collects all futures via as_completed, immediately reads stdout.log, stderr.log, exit.code, test reports, and browser *.log files in one pass, updates the ledger, and emits summary.json—no polling loops or arbitrary sleeps.

4. Ordered Execution Steps

Ingest & Pin (Gate 0): Mirror gsi-boot-review and gsi-race (including RACE.md, tests/, tools/) into .agent-state/ingest/. Record INGEST_PARTIAL if RACE.md is absent; forbid code claims against unread files.

Cold Re-Entry (Gate 1): Both agents execute reenter_cold, inspect due schedule/queue.jsonl entries, and verify locks/ TTLs.

Rebase / Isolation Setup (Gate 2 — Agent A): Apply Step Zero from 04-recipe.md (rebase harness onto main scripts/lib.sh feed_size and harness-win.sh settings_resumed), holding lease:harness-core. Define one isolated variable per lane (e.g., VNDK/odsign toggle, resolution lock, or PID-keyed reset).

Parallel Verification Dispatch (Gate 3 — Agent A + Agent B): Run bounded workers in parallel: unit/suite checks against raw artifacts, QEMU/ADB probes (archiving full un-truncated dumpsys and serial.log), browser trace checks, and cached/rate-limited model API consultations.

Instant Batch Triage & Falsifier Check (Gate 4 — Agent B): Ingest all worker outputs in one pass. Compute fingerprints, enforce circuit breakers, verify PNG/SHA pairs (preventing gear-icon/misleading-filename false passes), and execute the three 05-unproven.md checks in order.

Handoff & Schedule Flush (Gate 5): Append delta to .agent-state/notes/<agent>.md, release owned leases, enqueue any deferred follow-ups in schedule/queue.jsonl, and archive summary.json.

5. Reference Implementation (tools/pipeline_ctl.py)
Python
#!/usr/bin/env python3
"""Deterministic dual-agent orchestrator for GSI boot & race verification."""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class WorkerSpec:
    worker_id: str
    agent: str
    suite_id: str
    cmd: list[str]
    timeout_sec: int = 180
    browser_case: str | None = None
    artifact_paths: tuple[str, ...] = ()


class TokenBucketLimiter:
    """Thread-safe RPM limiter for model API workers."""

    def __init__(self, rpm: int) -> None:
        self.capacity = max(1, rpm)
        self.tokens = float(self.capacity)
        self.rate = self.capacity / 60.0
        self.last = time.monotonic()
        self._lock = threading.Lock()

    def acquire(self) -> None:
        while True:
            with self._lock:
                now = time.monotonic()
                self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.rate)
                self.last = now
                if self.tokens >= 1.0:
                    self.tokens -= 1.0
                    return
                wait_for = (1.0 - self.tokens) / self.rate
            time.sleep(min(wait_for, 0.25))


class DualAgentController:
    def __init__(self, root: Path, run_id: str | None = None, api_rpm: int = 30) -> None:
        self.root = root.resolve()
        self.state_dir = self.root / ".agent-state"
        self.locks_dir = self.state_dir / "locks"
        self.notes_dir = self.state_dir / "notes"
        self.ledger_path = self.state_dir / "ledger" / "attempts.jsonl"
        self.api_cache_path = self.state_dir / "cache" / "api_responses.jsonl"
        self.schedule_path = self.state_dir / "schedule" / "queue.jsonl"
        self.manifest_path = self.state_dir / "manifest.json"
        self.run_id = run_id or time.strftime("run-%Y%m%dT%H%M%SZ", time.gmtime())
        self.run_dir = self.root / "artifacts" / "runs" / self.run_id
        self.limiter = TokenBucketLimiter(api_rpm)

        for directory in (
            self.locks_dir,
            self.notes_dir,
            self.ledger_path.parent,
            self.api_cache_path.parent,
            self.schedule_path.parent,
            self.run_dir / "workers",
            self.run_dir / "browser",
            self.run_dir / "tests",
        ):
            directory.mkdir(parents=True, exist_ok=True)

    # --- Cold re-entry & atomic leases ---

    def acquire_lease(self, resource: str, owner: str, ttl_sec: int = 300) -> None:
        lock_dir = self.locks_dir / f"{resource}.lock"
        now = time.time()
        meta_file = lock_dir / "owner.json"
        if lock_dir.exists() and meta_file.exists():
            meta = json.loads(meta_file.read_text(encoding="utf-8"))
            if now - meta.get("acquired_at", 0) < meta.get("ttl_sec", ttl_sec):
                raise RuntimeError(f"Lease '{resource}' held by {meta.get('owner')}")
            shutil.rmtree(lock_dir, ignore_errors=True)
        lock_dir.mkdir(parents=True, exist_ok=False)
        meta_file.write_text(
            json.dumps({"owner": owner, "acquired_at": now, "ttl_sec": ttl_sec}, sort_keys=True),
            encoding="utf-8",
        )

    def release_lease(self, resource: str, owner: str) -> None:
        lock_dir = self.locks_dir / f"{resource}.lock"
        meta_file = lock_dir / "owner.json"
        if meta_file.exists():
            meta = json.loads(meta_file.read_text(encoding="utf-8"))
            if meta.get("owner") == owner:
                shutil.rmtree(lock_dir, ignore_errors=True)

    def reenter_cold(self, agent: str) -> dict[str, Any]:
        peer = "agent-b" if agent == "agent-a" else "agent-a"
        ledger = self._read_jsonl(self.ledger_path)
        now = time.time()
        due = [
            row for row in self._read_jsonl(self.schedule_path)
            if row.get("status") == "pending" and row.get("run_after", 0) <= now
        ]
        fp_counts: dict[str, int] = {}
        for row in ledger:
            if row.get("status") == "FAIL" and row.get("fingerprint"):
                key = f"{row['fingerprint']}::{row.get('config_hash', '')}"
                fp_counts[key] = fp_counts.get(key, 0) + 1

        return {
            "agent": agent,
            "run_id": self.run_id,
            "manifest": self._read_json(self.manifest_path, {"status": "uninitialized"}),
            "failed_fingerprint_counts": fp_counts,
            "due_scheduled_tasks": due,
            "own_notes_tail": self._read_text(self.notes_dir / f"{agent}.md")[-4000:],
            "peer_notes_tail": self._read_text(self.notes_dir / f"{peer}.md")[-4000:],
            "recent_attempts": ledger[-20:],
        }

    # --- Reuse keys & instant batch execution ---

    def compute_keys(self, config_path: Path, fixtures: list[Path]) -> tuple[str, str, str]:
        git_sha = self._git_sha()
        config_hash = self._sha256_file(config_path) if config_path.is_file() else "missing"
        h = hashlib.sha256()
        for p in sorted(fixtures):
            if p.is_file():
                h.update(str(p.relative_to(self.root) if p.is_relative_to(self.root) else p).encode())
                h.update(self._sha256_file(p).encode())
        return git_sha, config_hash, h.hexdigest()[:16]

    def find_reusable_pass(
        self, suite_id: str, git_sha: str, config_hash: str, fixtures_hash: str
    ) -> dict[str, Any] | None:
        for row in reversed(self._read_jsonl(self.ledger_path)):
            if (
                row.get("suite_id") == suite_id
                and row.get("status") == "PASS"
                and row.get("git_sha") == git_sha
                and row.get("config_hash") == config_hash
                and row.get("fixtures_hash") == fixtures_hash
            ):
                artifacts = row.get("artifact_hashes", {})
                if all(
                    (self.root / rel).is_file() and self._sha256_file(self.root / rel) == digest
                    for rel, digest in artifacts.items()
                ):
                    return row
        return None

    def run_batch(
        self,
        specs: list[WorkerSpec],
        git_sha: str,
        config_hash: str,
        fixtures_hash: str,
        max_workers: int = 6,
        max_attempts_per_fp: int = 2,
    ) -> dict[str, Any]:
        ledger = self._read_jsonl(self.ledger_path)
        fp_counts: dict[str, int] = {}
        for row in ledger:
            if row.get("status") == "FAIL" and row.get("fingerprint"):
                k = f"{row['fingerprint']}::{row.get('config_hash', '')}"
                fp_counts[k] = fp_counts.get(k, 0) + 1

        results: list[dict[str, Any]] = []
        pending: list[WorkerSpec] = []
        for spec in specs:
            reused = self.find_reusable_pass(spec.suite_id, git_sha, config_hash, fixtures_hash)
            if reused:
                results.append({**reused, "reused": True})
            else:
                pending.append(spec)

        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            futures = {pool.submit(self._execute_worker, s): s for s in pending}
            for fut in as_completed(futures):
                spec = futures[fut]
                rec = fut.result()
                fp = rec.get("fingerprint")
                key = f"{fp}::{config_hash}" if fp else ""
                circuit_open = bool(fp and fp_counts.get(key, 0) >= max_attempts_per_fp)

                entry = {
                    "run_id": self.run_id,
                    "ts": time.time(),
                    "worker_id": spec.worker_id,
                    "agent": spec.agent,
                    "suite_id": spec.suite_id,
                    "git_sha": git_sha,
                    "config_hash": config_hash,
                    "fixtures_hash": fixtures_hash,
                    "circuit_open": circuit_open,
                    **rec,
                }
                self._append_jsonl(self.ledger_path, entry)
                if entry["status"] == "FAIL" and fp:
                    fp_counts[key] = fp_counts.get(key, 0) + 1
                    if circuit_open:
                        peer = "agent-b" if spec.agent == "agent-a" else "agent-a"
                        self.schedule_task(
                            task_type="circuit_open_handoff",
                            owner=peer,
                            delay_sec=0.0,
                            payload={"suite_id": spec.suite_id, "fingerprint": fp, "worker_id": spec.worker_id},
                        )
                results.append({**entry, "reused": False})

        summary = {
            "run_id": self.run_id,
            "git_sha": git_sha,
            "config_hash": config_hash,
            "fixtures_hash": fixtures_hash,
            "total": len(results),
            "passed": sum(1 for r in results if r["status"] == "PASS"),
            "failed": sum(1 for r in results if r["status"] == "FAIL"),
            "reused": sum(1 for r in results if r.get("reused")),
            "results": results,
        }
        (self.run_dir / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")
        return summary

    def _execute_worker(self, spec: WorkerSpec) -> dict[str, Any]:
        wdir = self.run_dir / "workers" / spec.worker_id
        wdir.mkdir(parents=True, exist_ok=True)
        t0 = time.monotonic()
        try:
            proc = subprocess.run(
                spec.cmd,
                cwd=self.root,
                capture_output=True,
                text=True,
                timeout=spec.timeout_sec,
                check=False,
            )
            rc, out, err = proc.returncode, proc.stdout, proc.stderr
        except subprocess.TimeoutExpired as exc:
            rc = 124
            out = exc.stdout.decode(errors="replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
            err = f"TIMEOUT after {spec.timeout_sec}s"

        elapsed = round(time.monotonic() - t0, 3)
        (wdir / "stdout.log").write_text(out, encoding="utf-8")
        (wdir / "stderr.log").write_text(err, encoding="utf-8")
        (wdir / "exit.code").write_text(f"{rc}\n", encoding="utf-8")

        extra_logs = []
        if spec.browser_case:
            bdir = self.run_dir / "browser" / spec.browser_case
            if bdir.exists():
                for log_file in sorted(bdir.glob("*.log")):
                    extra_logs.append(log_file.read_text(encoding="utf-8", errors="replace")[-4000:])

        artifact_hashes: dict[str, str] = {}
        for rel in spec.artifact_paths:
            p = self.root / rel
            if p.is_file():
                artifact_hashes[rel] = self._sha256_file(p)

        status = "PASS" if rc == 0 else "FAIL"
        fp = None if status == "PASS" else self._fingerprint(rc, "\n".join([out, err, *extra_logs]))
        return {
            "status": status,
            "exit_code": rc,
            "elapsed_sec": elapsed,
            "fingerprint": fp,
            "artifact_hashes": artifact_hashes,
            "worker_dir": str(wdir.relative_to(self.root)),
        }

    # --- Cached, rate-limited model API & durable notes ---

    def call_model_cached(self, model: str, prompt: str, invoker: Any) -> dict[str, Any]:
        key = hashlib.sha256(f"{model}\n{prompt}".encode()).hexdigest()
        for row in self._read_jsonl(self.api_cache_path):
            if row.get("key") == key:
                return {**row, "cached": True}
        self.limiter.acquire()
        response_text = invoker(model, prompt)
        record = {"key": key, "model": model, "ts": time.time(), "response": response_text}
        self._append_jsonl(self.api_cache_path, record)
        return {**record, "cached": False}

    def schedule_task(self, task_type: str, owner: str, delay_sec: float, payload: dict[str, Any]) -> None:
        item = {
            "id": hashlib.sha256(f"{task_type}:{time.time_ns()}:{owner}".encode()).hexdigest()[:12],
            "task_type": task_type,
            "owner": owner,
            "run_after": time.time() + max(0.0, delay_sec),
            "status": "pending",
            "payload": payload,
        }
        self._append_jsonl(self.schedule_path, item)

    def append_note(self, agent: str, heading: str, body: str) -> None:
        stamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        with (self.notes_dir / f"{agent}.md").open("a", encoding="utf-8") as fh:
            fh.write(f"\n## [{stamp}] {heading}\n{body.strip()}\n")

    @staticmethod
    def _fingerprint(rc: int, text: str) -> str:
        norm = re.sub(r"\b0x[0-9a-fA-F]+\b", "<PTR>", text)
        norm = re.sub(r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}[^\s]*", "<TS>", norm)
        norm = re.sub(r":\d+:\d+", ":<L>:<C>", norm)
        tail = "\n".join(ln.strip() for ln in norm.splitlines() if ln.strip())[-25:]
        return hashlib.sha256(f"rc={rc}\n{tail}".encode()).hexdigest()[:16]

    def _git_sha(self) -> str:
        try:
            return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=self.root, text=True).strip()
        except Exception:
            return "nogit"

    @staticmethod
    def _sha256_file(path: Path) -> str:
        return hashlib.sha256(path.read_bytes()).hexdigest()

    @staticmethod
    def _read_json(path: Path, default: dict[str, Any]) -> dict[str, Any]:
        return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default

    @staticmethod
    def _read_jsonl(path: Path) -> list[dict[str, Any]]:
        if not path.is_file():
            return []
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

    @staticmethod
    def _append_jsonl(path: Path, row: dict[str, Any]) -> None:
        with path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(row, sort_keys=True) + "\n")

    @staticmethod
    def _read_text(path: Path) -> str:
        return path.read_text(encoding="utf-8") if path.is_file() else ""

6. Durable Note & Handoff Contract

Each agent's .agent-state/notes/<agent>.md entry must contain exactly four fields so cold re-entry stays compact and unambiguous:

Evidence Grade: proven | witnessed | reported only | unproven | inference (with pinned SHA/blob/run ID).

Isolated Variable: The single delta tested (or none — audit only).

Raw Artifact Read: Exact path + SHA-256 of inspected log/PNG/trace (never a summary alone).

Next Scheduled Action: Exact suite_id or schedule/queue.jsonl task ID, or circuit_open escalation to peer.