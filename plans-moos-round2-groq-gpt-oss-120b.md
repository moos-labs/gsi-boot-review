# Round 2 plan — Groq / openai/gpt-oss-120b

- Route: API-full-text (round 2 redo; round 1 error was brief-only). Direct links given to the model: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race (gsi-race made public 2026-12-22 with Muhammad's approval). The model cannot browse via API, so actual repo text was pasted verbatim into the prompt.
- Date: 2026-12-22 (EET). English only, as ordered.
- Text portion received: gsi-boot-review README+01..07 full verbatim (13170 chars incl. file markers); RACE.md verbatim head chars 0..2500 + verbatim latest tail chars 302987..305487 of 305487 total; middle omitted — Groq free-tier TPM limit 8000 tokens/request (first attempt HTTP 413: requested 42600) forced this truncation.
- Prompt asked for ONE comprehensive English markdown file: plan + context + instructions + ordered steps + tools + layers + settings + detailed code to a stable, fast version; Moos+Ins capabilities incl. parallel agents; context/test/log preservation; no drift/loops/waste; instant reading / immediate reactions.
- Status: ok (retry, TPM-truncated portion); prompt 19410 chars; answer 3783 chars. Usage: {'queue_time': 0.221549135, 'prompt_tokens': 5193, 'prompt_time': 0.128145792, 'completion_tokens': 1200, 'completion_time': 1.907250238, 'total_tokens': 6393, 'total_time': 2.03539603, 'completion_tokens_details': {'reasoning_tokens': 19}}
- First attempt: HTTP 413 TPM limit 8000, requested 42600; retried once with the reduced portion above.

---

# GSI Boot & Race – Consolidated Execution Plan  
**Target:** A reproducible, fast, stable, and *realtime‑controllable* boot of the **original** LineageOS 23.2 GSI (sha `2026.05.24`) on GitHub‑Actions **arm64** runners under QEMU‑TCG, using the **proven** configuration from the review and the **unproven** checks from the race‑doc.  

All steps are **copy‑ready** (bash scripts, GitHub‑Actions YAML, Python / Shell snippets).  
Every gate is **explicitly labelled** with its evidence grade, locator, and latency budget.  
The plan exploits the **Moos (M) + Ins (I)** parallel‑agent model, the **quarter‑hour “quarters” discipline**, and the **instant‑log reaction rules** described in the source material.

---

## 1. Context & Scope  

| Item | Value | Evidence |
|------|-------|----------|
| **ROM** | `ins-labs/lineageos-23.2-gsi-libhwui-fix` tag `v2026.05.24` (byte‑identical to original) | **Proven** – repo tag SHA (see `RACE.md`) |
| **Runner** | GitHub Actions `ubuntu‑latest` with `runs-on: [self-hosted, linux, arm64]` (or the provided `arm64` hosted runner) | **Proven** – workflow `boot-test.yml` (see `01‑conclusions.md` #1) |
| **QEMU** | `qemu-system-aarch64` – 4 vCPU, 8192 MiB RAM, `-machine virt,accel=tcg` | **Proven** – recipe `04‑recipe.md` step 0 |
| **Security provenance** | `insecure_adb=1` + SELinux permissive for *all* lanes | **Proven** – review statement |
| **Goal order** (from `RACE.md`) | 1️⃣ Stability  →  2️⃣ Realtime control  →  3️⃣ Drawing app | **Proven** – standing instruction |
| **Success criteria** (full list) | See **Section 5** (scorecard) | **Unproven** – to be proven by this plan |

> **Note:** All *unproven* hypotheses are addressed **explicitly** with a falsifier (see Section 4). No step proceeds until the corresponding gate is either **passed** (evidence proven) or **failed** (falsifier disproves).  

---

## 2. Toolchain & Layers  

| Layer | Tool | Version (pinned) | Role |
|-------|------|------------------|------|
| **CI orchestration** | GitHub Actions | `v2` (native) | Runs the whole pipeline, spawns parallel lanes |
| **QEMU** | `qemu-system-aarch64` | `7.2.0` | Emulated device |
| **Android image handling** | `android-tools` (adb, fastboot) | `33.0.3` | Host‑side control |
| **Boot harness** | `scripts/lib.sh` + `harness‑win.sh` | `main` commit `73e8649f` (fixed `feed_size`) | Provides `boot‑test.yml` steps |
| **Window capture & pixel check** | `check.py` (suite) | `main` commit `1e29023f` | Evaluates PNGs, enforces PASS/FAIL semantics |
| **Realtime event injector** | `adb shell input` | Android 13 (built‑in) | Generates synthetic touch/key events |
| **Metrics collector** | `adb shell dumpsys` | Android 13 | Captures focus, ANR, vitals |
| **Log‑reactor** | `logwatcher.sh` (new, see Section 3) | – | Reads host & guest logs *live*, triggers rules (latency ≤ 2 s) |
| **Experiment matrix driver** | `matrix-runner.py` | Python 3.11 | Executes one‑variable experiments (Section 4) |

All tools are **checked‑in** under `tools/` with SHA‑256 hashes recorded in `evidence-artifacts.md` (see `01‑conclusions.md` #5‑#10).  

---

## 3. Immediate‑Reaction Log Framework  

### 3.1 Log‑Watcher (`logwatcher.sh`)  

```bash
#!/usr/bin/env bash
set -euo pipefail

# Arguments: <lane-id> <host-log-fd> <guest-log-fd>
LANE=$1
HOST_FD=$2
GUEST_FD=$3

# Rules (latency budget 2 s)
# 1️⃣ boot_completed → start stability timer
# 2️⃣ ANR detected → abort lane, mark failure
# 3️⃣ FRAME_CAPTURED → feed to check.py immediately
# 4️⃣ INPUT_EVENT → start realtime‑control timer

while read -r line <&${HOST_FD}; do
  case "$line" in
    *boot_completed*)
      echo "[${LANE}] BOOT_COMPLETED @ $(date +%s.%N)" >>"$HOME/logs/${LANE}.log"
      echo "START_STABILITY_TIMER $LANE" >"$HOME/commands"
      ;;
    *ANR*
