# Grok — browser route plan (2026-12-22)

Route: browser. Date: 2026-12-22. Source: grok.com
(https://grok.com/c/854ca636-226a-4991-aa85-8644f1ec36f1), free browser
route, assistant Google account. Brief: `brief.md` in this folder.
Answer verbatim below, not truncated (some code-fence labels stripped by
page extraction).

> **⚠ OFF-TOPIC — DO NOT TREAT AS APPLICABLE PLAN.** Grok invented a
> false premise (TECNO KG5 phone, voice agent, Magisk) unrelated to the
> brief (LineageOS 23.2 GSI under QEMU TCG on arm64 GitHub runners).
> Kept raw for the record only, as evidence of model failure on this
> brief. None of its steps apply to the actual task.

---

# Moos — Stable Fast Path Review & Execution Plan

**Date:** 2026-12-22
**Scope:** TECNO KG5 (MediaTek Helio G25, 2 GB RAM, Android 14 GSI, rooted)
**Goal:** Stable, fast, voice-controlled personal agent with zero bootloop tax, no context loss, and instant hand-off between the two assistants.

## 1. Executive Verdict (Read This First)

**Stop modifying /system. Stop building a ROM.**
The current architecture (custom framework app in /system/priv-app + platform key + Python brain on-device) is the root cause of 80 % of your pain. On a 2 GB GSI phone you cannot afford:

- 40-minute rebuilds
- Bootloops from framework changes
- Python + LLM orchestration resident in RAM
- Screenshot + vision as primary perception

**New rule:** The phone becomes a **thin actuator + sensor**. All intelligence, memory, planning, and tool generation live on the PC (or cloud gateway). The phone only does three things extremely well and fast:

1. Inject input
2. Dump accessibility tree + occasional screenshot
3. Capture/play audio + wake word

Everything else moves off-device. This single decision eliminates bootloops, cuts latency, and makes the two-assistant workflow trivial.

## 2. Target Architecture

┌─────────────────────┐ Wi-Fi / HTTPS ┌──────────────────────┐
│ Cloud LLM Gateway │◄──────────────────────►│ Owner’s PC (Edge) │
│ (Gemini 3 Flash) │ │ - Context DB │
└─────────────────────┘ │ - Tool runner │
│ - Health monitor │
│ - Build/flash scripts│
└──────────┬───────────┘
│ adb / scrcpy / ssh
┌─────
────────────────┐ │
│ Phone (Thin) │◄──────────────────────────────────┘
│ - moos-core (C++) │ root daemon (uinput + inject + screencap)
│ - MoosService │ AccessibilityService + MediaProjection
│ - Wake word │ tiny binary
│ - Mic/Speaker │
└─────────────────────┘

**What stays on phone**

- `moos-core` (C++ root daemon): inject events, capture screen, expose Unix socket / localhost TCP.
- One tiny AccessibilityService APK (user-installed, not system) for UI tree dumps.
- Wake-word binary (Porcupine / openWakeWord, < 15 MB RAM).
- No Python brain. No framework modifications.

**What moves to PC**

- All LLM calls, planning, tool selection.
- SQLite context + vector/keyword memory.
- Screenshot processing, OCR, vision calls.
- TTS/STT streaming orchestration (phone just streams audio).
- Logging, test harness, handoff files.

**Why this wins on 2 GB**

- Phone resident RAM for Moos: < 80 MB total.
- No Python interpreter + libraries competing with Android.
- PC has real CPU/RAM for image diffing, OCR, context assembly.
- Phone can reboot into a known-good state in < 60 s; PC state survives.

## 3. Boot Stability – Kill the Bootloop Tax Forever

### 3.1 The only acceptable mechanism: Magisk module (or KernelSU)

Never touch `/system` again. Package everything as a Magisk module:

/data/adb/modules/moos/
├── module.prop
├── service.sh # starts moos-core
├── system/bin/moos-core
├── system/etc/moos/...
└── sepolicy.rule # only the rules you need

- Module can be disabled by creating `/data/adb/modules/moos/disable` from recovery/adb.
- If boot fails twice, Magisk automatically disables modules (safe mode: hold volume-down during boot).
- No reflash needed. Ever. For normal changes.

### 3.2 Known-good baseline (do this once, lock it)

1. Flash clean LineageOS 21 GSI + Magisk (patched boot.img).
2. Install only: moos-core module + Accessibility APK + wake word.
3. Verify: inject works, accessibility dump works, screencap works, wake word triggers.
4. Image the boot + system partitions (or keep the exact flash files + module zip) on PC in `~/moos/baseline/`.
5. **Rule:** Any change that requires a full system image rebuild is forbidden after week 1. Only Magisk module updates or user-space APK updates.

### 3.3 Automated health check + rollback

In `service.sh`, after starting moos-core, write a heartbeat file every 10 s. PC-side monitor (or a tiny on-device watchdog) checks:

- If moos-core dies 3 times in 5 minutes → disable module, reboot once, notify owner.
- If Android doesn't reach `sys.boot_completed=1` within 120 s → next boot in safe mode (Magisk does this automatically if you hold vol-down; document it for owner).

This is your minimum viable safety net. A/B slots are nice but not required if you never modify system.

## 4. Screen Reading – Sub-Second Pipeline

**Priority order (strict):**

1. **Accessibility tree** (fastest, structured, ~50–150 ms dump)
   - Use `AccessibilityService.getRootInActiveWindow()` recursively.
   - Send JSON to PC: `{text, contentDescription, bounds, clickable, className}`.
   - PC caches last tree; diff against previous to detect change without new screenshot.

2. **Screenshot + downscale + hash** (only when accessibility is empty or insufficient)
   - Capture via `screencap` or MediaProjection, downscale to 360×820, JPEG quality 70.
   - Perceptual hash on PC; if hash unchanged from last frame, skip vision call.
   - Crop to region of interest when possible (e.g., centre 60 %).

3. **Vision LLM / OCR** (last resort)
   - Send cropped image + accessibility tree (if any) to Gemini vision.
   - Ask for coordinates in 0–1000 normalized space, then map to 720×1640.
   - Cache results by (app package + hash).

**Settings that matter**

- Disable animations: `settings put global window_animation_scale 0` etc.
- Keep display at 720×1640 @ 320 dpi (already optimal).
- Accessibility service: `android:accessibilityFlags="flagReportViewIds|flagRetrieveInteractiveWindows"`.

Target: accessibility path < 300 ms end-to-end on Wi-Fi. Vision path < 1.5 s.

## 5. Input Injection

**Primary:** `InputManager.injectInputEvent` from a privileged context (moos-core running as root can call via `input` command or directly through `IInputManager` binder if you keep a tiny system-signed helper — but prefer uinput to avoid framework dependency).

**Recommended stack:**

- **uinput virtual touchscreen + keyboard** created by moos-core (C++). Works everywhere, including secure windows (except FLAG_SECURE screenshots, but taps still land). No Accessibility gesture limitations. Latency < 20 ms.
- Fallback: `input tap x y` / `input swipe` via shell for debugging.
- Accessibility `dispatchGesture` only as last resort (slow, unreliable for rapid sequences).

Implement uinput once, test thoroughly, never touch again.

## 6. Voice Latency – Hit ≤ 3 s

Pipeline:

Wake word (on-device) → start streaming mic → cloud STT (partial results)
→ PC receives partial text → LLM decides action (even on incomplete sentence)
→ first tool call issued → phone executes → TTS streams back

- Wake word: Porcupine or openWakeWord (Arabic + English models, quantized).
- STT: streaming WebSocket to your gateway / Gemini / Whisper streaming. Act on partials for simple commands (“open WhatsApp” can trigger before sentence ends).
- TTS: streaming, start playing first chunk while rest synthesizes.
- Keep audio path on phone minimal: raw PCM over Wi-Fi to PC, PC handles codecs.

Measure each stage; the biggest win is acting on partial STT + keeping LLM context small (see §7).

## 7. Memory / Context / Logs – No More Drift

**Single source of truth lives on PC**, synced to phone only as read-only cache if needed.

~/moos/
├── state/
│   ├── context.sqlite # structured memory
│   ├── notes/ # human-readable markdown
│   ├── logs/YYYY-MM-DD.jsonl # every interaction
│   └── tests/ # test results + golden screenshots
├── artifacts/ # binaries, modules, APKs
├── prompts/ # system prompts, tool schemas
└── handoff/ # file
s the two assistants exchange

**SQLite schema (minimal)**

```sql
CREATE TABLE sessions (
  id TEXT PRIMARY KEY,
  started_at TEXT,
  summary TEXT
);
CREATE TABLE turns (
  id INTEGER PRIMARY KEY,
  session_id TEXT,
  role TEXT,
  content TEXT,
  tool_calls TEXT,
  created_at TEXT
);
CREATE TABLE facts (
  key TEXT PRIMARY KEY,
  value TEXT,
  updated_at TEXT
);
CREATE TABLE tests (
  id TEXT PRIMARY KEY,
  name TEXT,
  last_run TEXT,
  status TEXT,
  screenshot_path TEXT
);
```

**Context assembly rule (enforced by PC code)**

- Last 8 turns of conversation.
- Last 2 screen states.
- Relevant notes (vector search or simple keyword).
- Current test status.
- Never concatenate raw logs. Always summarize or select.

**Handoff files**

Every time the main assistant or terminal assistant finishes work, it writes a short markdown + JSON into `~/moos/handoff/`. The other side reads it first thing. No oral context.

## 8. Two-Assistant Protocol & Sequencing

### Roles

| Role | Assistant | Owns | Never does |
|---|---|---|---|
| Design & Code | Main (Muse Spark) | Architecture, Kotlin/C++/Python code, prompts, review, documentation | adb, flash, long builds |
| Execute & Report | Terminal (PC) | adb, fastboot, Magisk module install, logcat capture, binary builds | Long-horizon design decisions |
| Relay | Owner | Moves files, answers “does it boot?”, voice tests | Debugging logic |

### Immutable Rules

1. **Never start a full system rebuild** after the baseline is locked.
2. Every change is a Magisk module or a user-space binary.
3. **Every hand-off is a file** in `~/moos/handoff/YYYYMMDD-HHMM-<topic>.md` + optional `.json`.
4. Terminal assistant always starts by reading the latest handoff file.
5. Main assistant never asks “what was the last log?” — it reads the file.
6. **Test before flash.** If a change can be tested with `adb push` + restart of the daemon only, do that.
7. One change per flash cycle.

### Concrete Milestone Plan (4 weeks to stable v1)

**Week 0 – Freeze & Baseline (2–3 days)**

- Flash known-good LineageOS 21 + Magisk.
- Confirm injectInputEvent + AccessibilityService + screencap work.
- Create the Magisk module skeleton.
- Lock the baseline image on the PC.
- Write the first handoff file: “Baseline locked”.

**Week 1 – Thin Phone Layer**

- Strip on-device Python brain.
- Make `moos-core` expose a simple local API (Unix socket or 127.0.0.1 HTTP).
- Move all decision-making to the PC.
- Implement Accessibility dump + screenshot upload.
- Achieve reliable “tap this element” from PC.

**Week 2 – Voice + Latency**

- Integrate on-device wake word.
- Streaming STT → PC → LLM → action.
- Measure and tune until ≤ 3 s for simple “open X” commands.
- Arabic + English both working.

**Week 3 – Memory & Reliability**

- SQLite context on PC.
- Boot health check + automatic module disable on failure.
- Test suite: 10 golden tasks (open WhatsApp, reply, scroll, etc.) with screenshots.
- Logging that both assistants can read instantly.

**Week 4 – Self-extension & Polish**

- PC can generate and push new tools (small Python or shell scripts) to the phone.
- Vision fallback fully tuned.
- Documentation and final handoff protocol frozen.
- Stable v1 declared when 10 consecutive boot cycles + 20 voice tasks succeed without intervention.

## 9. Critical Code Sketches

### 9.1 moos-core (C++ root daemon – minimal)

```cpp
// moos-core.cpp (skeleton)
#include <android/input.h>
#include <gui/SurfaceComposerClient.h>
// ... standard uinput setup, socket server on /data/local/tmp/moos.sock
// Commands: TAP x y | SWIPE x1 y1 x2 y2 dur | KEY code | SCREENCAP path | A11Y_DUMP
int main() {
    // create uinput device, start socket listener, loop
}
```

Full implementation: ~400 lines. Main assistant should write it once, terminal assistant compiles with NDK and pushes as Magisk module binary. No framework dependency.

### 9.2 Magisk module service.sh

```shell
#!/system/bin/sh
MODDIR=${0%/*}
nohup $MODDIR/system/bin/moos-core > /data/local/tmp/moos.log 2>&1 &
```

### 9.3 PC-side context assembler (Python)

```python
import sqlite3, json
from pathlib import Path

DB = Path.home() / "moos/state/context.sqlite"

def get_context(max_turns=8):
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("SELECT role, content FROM turns ORDER BY id DESC LIMIT ?", (max_turns,))
    turns = list(reversed(cur.fetchall()))
    cur.execute("SELECT key, value FROM facts")
    facts = dict(cur.fetchall())
    return {"turns": turns, "facts": facts}
```

### 9.4 Handoff template

```markdown
# Handoff 2026-12-22-1430 – Thin daemon v0.3

## What changed
- moos-core now listens on Unix socket
- Accessibility dump returns JSON in <150 ms

## Test results
- Tap test: PASS (screenshot tests/tap-001.png)
- Boot test: 3/3 PASS

## Next action for terminal assistant
- Install module v0.3, reboot, run `adb shell /data/local/tmp/moos-test.sh`, paste log

## Blockers
- None
```

## 10. Settings & Tooling Checklist

**Android / SELinux**

- SELinux: permissive only during bring-up; switch to enforcing with a minimal sepolicy.rule as soon as uinput + socket work.
- `settings put global development_settings_enabled 1`
- Keep `adb root` and `adb remount` available via Magisk.

**Build**

- Use the existing Lineage/AOSP tree only for the very first baseline.
- After that: NDK for C++, Android Studio or command-line for any remaining Kotlin service.
- Magisk module zip created by a simple script on the PC.

**PC tools**

- `scrcpy` for visual monitoring.
- `adb logcat -s moos:*` always running into a dated file.
- Simple Python FastAPI or just a socket client that talks to the phone.

**Libraries (phone)**

- AccessibilityService (framework).
- InputManager (framework).
- For wake word: Porcupine or openWakeWord (C++ / JNI).

**Libraries (PC)**

- `google-generativeai` or raw HTTPS to the gateway.
- `sqlite3`, `pillow` for image handling, `imagehash` for perceptual hashing.

## 11. Anti-Loop / Anti-Drift Rules (Enforce
 Strictly)

1. Every session of either assistant **starts** by reading the latest file in `~/moos/handoff/`.
2. Every session **ends** by writing a new handoff file.
3. No “I think last time we…” — only files.
4. If a build/flash takes > 15 minutes, stop and ask whether a Magisk-only path exists.
5. Test results and screenshots are stored under `~/moos/state/tests/` and referenced by ID.
6. Context window on the LLM is deliberately limited; the PC is responsible for selecting the right slice.
7. If the same error appears three times, the main assistant must propose a design change, not another patch.

## 12. Success Criteria for “Stable Fast v1”

- 10 consecutive cold boots with Moos service healthy.
- Voice command “open WhatsApp and send ‘test’ to X” succeeds in ≤ 3.5 s end-to-end on good Wi-Fi.
- Accessibility path works in the top 15 apps the owner uses daily.
- Vision fallback triggers correctly and returns usable coordinates.
- Context from yesterday is available today without manual copy-paste.
- Either assistant can resume work in < 60 seconds by reading one handoff file.
- No full system reflash required for any normal feature addition.

## 13. Immediate Next Actions (Start Today)

1. Owner + Terminal assistant: flash the known-good baseline + Magisk if not already done.
2. Main assistant: produce the Magisk module skeleton + the Unix-socket protocol for `moos-core`.
3. Create the `~/moos/` directory structure and the first handoff file.
4. Confirm inject + Accessibility + screenshot still work after the module is installed.
5. Declare baseline locked and move to Week 1.

This plan prioritizes **stability first**, then latency, then features. Every decision is filtered through the 2 GB RAM limit and the two-assistant reality. Follow the handoff discipline and the “no more /system modifications” rule and the bootloop tax disappears.
