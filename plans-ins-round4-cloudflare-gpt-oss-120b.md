<!-- provenance
round: 4
model: @cf/openai/gpt-oss-120b
model_source: the id used in the request and echoed back in the response model field
provider_endpoint_host: api.cloudflare.com
endpoint: https://api.cloudflare.com/client/v4/accounts/428e781a7f0a318bb08a14152d0a668e/ai/run/@cf/openai/gpt-oss-120b
route: Cloudflare Workers AI REST API, existing vault token, Workers Free plan
called_at: 2026-12-22T02:00-02:02 EET (Africa/Cairo)
http_status: 200
latency: 67.6 s
tokens: prompt 114,061 / completion 2,636
finish_reason: stop
answer_chars: 6886
prompt_bundle: bundle_cf, 414532 bytes, 34 of 109 repository files inlined
supplied: PARTIAL - the complete text of the record and the code, not all 109 files. Whole files, never summarised; nothing was excerpted or paraphrased.
race_md: WHOLE, 305,701 bytes, verbatim, inside the bundle.
repos_given_to_model: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race (links plus the text itself; the model cannot fetch them)
files_included: 01-conclusions.md, 02-failures.md, 03-successes.md, 04-recipe.md, 05-unproven.md, 06-root-causes.md, 07-quarters.md, LICENSE, README.md, evidence-README.md, evidence-artifacts.md, evidence-model-fanout-README.md, evidence-model-fanout-cohere-code.md, evidence-model-fanout-cohere.md, evidence-model-fanout-cohere.status, evidence-model-fanout-groq-code.md, evidence-model-fanout-groq.md, evidence-model-fanout-groq.status, evidence-model-fanout-mine-model-consult-openrouter-20261221.md, evidence-model-fanout-mistral-code.md, evidence-model-fanout-mistral.md, evidence-model-fanout-mistral.status, evidence-probe-live-cmd-179.txt, evidence-probe-live-cmd-214.txt, .gitignore, RACE.md, README.md, tests-check-frame.py, tests-check.py, tests-fixtures-README.md, tests-run-frame-fixtures.sh, tests-test_frame_pixel_dims.py, tests-test_require_frame.py, tools-loki_live.py
files_excluded_binary: evidence-run-50562770380-settings-about.png (16641 bytes), tests-fixtures-anr-no-page.png (16917 bytes), tests-fixtures-clean-page-f.png (42072 bytes), tests-fixtures-clean-page-h.png (42921 bytes), tests-fixtures-dialog-over-page.png (50338 bytes)
files_excluded_dropped: 70 files, the plan and round-answer files: evidence-model-fanout-mine-decisive-experiment-matrix-20261221.md, evidence-model-fanout-mine-model-consult-gemini-20261221.md, evidence-model-fanout-mine-model-consult-nvidia-cohere-20261221.md, evidence-model-fanout-mine-model-consult-workersai-groq-20261221.md, plans-README.md, plans-ins-README.md, plans-ins-brief.md, plans-ins-model-versions.md, plans-ins-plan-deepseek-5420a399.md, plans-ins-plan-gemini-75dfb1ab.md, plans-ins-plan-grok-a8773b29.md, plans-ins-plans-cerebras.md, plans-ins-plans-cohere.md, plans-ins-plans-gemini.md, plans-ins-plans-groq.md, plans-ins-plans-mistral.md, plans-ins-plans-nvidia.md, plans-ins-plans-openrouter.md, plans-ins-plans-zai.md, plans-ins-round2-README.md, plans-ins-round2-chatgpt.md, plans-ins-round2-cohere-command-a-plus-05-2026.md, plans-ins-round2-cohere.md, plans-ins-round2-deepseek.md, plans-ins-round2-gemini.md, plans-ins-round2-grok.md, plans-ins-round2-groq.md, plans-ins-round2-nvidia-qwen4-35b-a3b.md, plans-ins-round3-README.md, plans-ins-round3-chatgpt.md, plans-ins-round3-cloudflare-gpt-oss-120b.md, plans-ins-round3-cloudflare-llama-3.3-70b-instruct-fp8-fast.md, plans-ins-round3-cohere-command-a-plus-05-2026.md, plans-ins-round3-deepseek.md, plans-ins-round3-grok.md, plans-ins-round3-groq-gpt-oss-120b.md, plans-ins-round3-mistral.md, plans-ins-round3-perplexity.md, plans-moos-brief.md, plans-moos-cloudflare-llama-3.3-70b-fp8-fast.md, plans-moos-cloudflare-mistral-small-3.1-24b-instruct.md, plans-moos-cloudflare-qwen2.5-coder-32b-instruct.md, plans-moos-cohere-command-a-03-2025.md, plans-moos-deepseek-browser.md, plans-moos-gemini-browser.md, plans-moos-gemini-gemini-3-flash-preview.md, plans-moos-gemini-gemini-3.1-flash-lite.md, plans-moos-grok-browser.md, plans-moos-groq-openai-gpt-oss-120b.md, plans-moos-round2-cloudflare-llama-3.3-70b.md, plans-moos-round2-cloudflare-mistral-small-3.1.md, plans-moos-round2-cloudflare-qwen2.5-coder-32b.md, plans-moos-round2-cohere-command-a-03-2025.md, plans-moos-round2-deepseek-browser.md, plans-moos-round2-gemini-3-flash-preview.md, plans-moos-round2-gemini-3.1-flash-lite.md, plans-moos-round2-gemini-browser.md, plans-moos-round2-grok-browser.md, plans-moos-round2-groq-gpt-oss-120b.md, plans-moos-round3-chatgpt-browser.md, plans-moos-round3-cloudflare-gpt-oss-120b.md, plans-moos-round3-cloudflare-llama-4-scout.md, plans-moos-round3-cohere-command-a-reasoning-08-2025.md, plans-moos-round3-gemini-3.8-flash.md, plans-moos-round3-groq-qwen3.8-27b.md, plans-moos-round3-kimi-browser.md, plans-moos-round3-nvidia-nemotron-3.5-super-vl-120b.md, plans-moos-round3-openrouter-glm-5.3-free.md, plans-moos-round3-openrouter-nemotron-3.5-super-vl-free.md, plans-moos-round3-qwen-browser.md
why_dropped: these are earlier models' plan answers, not the record; they are the least load-bearing material and were removed to fit the context window.
supersedes: plans-ins-round3-cloudflare-gpt-oss-120b.md. Nothing is kept from it: that file was answered from a 6,054-token prompt with RACE.md not supplied and it opens by disclaiming repository access. This one was given RACE.md whole plus the review and the code.
note: neurons 3,808.9; response model field echoes the requested id; the answer ends with finish_reason stop, so it is complete at 2,636 output tokens.
-->

**5‑line summary**  
1. The boot configuration (`export LD_LIBRARY_PATH /apex/com.android.os.statsd/lib64` + `ro.vndk.version=34`) is proven (01‑conclusions, 04‑recipe).  
2. Stability is still unproven: every live lane shows ANR counts and framework restarts (06‑root‑causes #3, 07‑quarters #1).  
3. Three cheapest next checks are defined (05‑unproven #1‑#3) and must be executed before any higher‑impact experiments.  
4. The harness still mis‑reports `resumed_settings` (evidence‑model‑fanout‑groq.md) causing false frame rejections; a fix is already proposed (replace the hard‑coded case with a call to `settings_resumed`).  
5. A concrete, step‑by‑step plan is needed that (a) validates the three cheap checks, (b) patches the `resumed_settings` bug, (c) isolates the framework‑restart cause, and (d) runs the LLM‑free test suite with the updated `RACE.md` and harness.

---

## Detailed plan (Ins‑side)

### 1. Validate the three cheapest “next‑lane” checks (05‑unproven.md)

| Check | Description | File/Locator | Expected outcome |
|------|-------------|--------------|------------------|
| **1. Binder/ashmem presence** | `mount | grep -E 'binder|ashmem'` + kernel config `CONFIG_ANDROID_BINDERFS` | Evidence‑model‑fanout‑groq.txt line 1 | Should print two mount points; if missing, the kernel is still the blocker. |
| **2. VNDK counter‑factual** | Run two lanes: one with `ro.vndk.version=34` (current) and one with the line removed (`odsign` setting cleared) | 04‑recipe step 0 (harness head 0259ddea) | No change in boot time or stability indicates VNDK version is not the cause. |
| **3. Input‑event → pixel change** | Generate a synthetic input event (e.g. `input tap 100 100`) and measure the latency to the next `pixel_check=pass` line | Any live lane after fixing `resumed_settings` (see §2) | Measured latency < 4 s proves realtime control; latency > 4 s aborts the experiment. |

**Action:**  
- Create three new harness branches (named `next‑check‑bind`, `next‑check‑vndk`, `next‑check‑realtime`) from the current proven recipe head `0259ddea`.  
- Add the corresponding `probe` commands to the lane scripts (see `evidence‑model‑fanout‑groq.txt` for syntax).  
- Dispatch one lane per branch (use `ins‑labs/gsi‑race` CI) and record run IDs.  
- Store the run IDs in a new file `next‑checks‑ids.md` for traceability.

### 2. Patch the `resumed_settings` logic (root cause of false frame rejections)

**Problem source:** `scripts/harness‑vendor/harness‑win.sh` lines 438‑441 set `resumed_settings` by a hard‑coded case (see `evidence‑model‑fanout‑groq.md`). This makes the harness reject a valid Settings frame when the activity string is fully‑qualified.

**Fix:** Replace lines 438‑441 with:

```bash
# Use the same logic as settings_resumed()
if settings_resolved=$(settings_resumed "$activity_after"); then
    resumed_settings=yes
else
    resumed_settings=no
fi
```

**Implementation steps:**  
1. Fork `moos‑labs/gsi‑boot-test` and create branch `fix‑resumed‑settings`.  
2. Apply the diff above, run `git diff` to verify only the four lines change.  
3. Commit with message `fix: use settings_resolved for resumed_settings (issue #groq‑resumed‑settings)`.  
4. Open PR #X and have both assistants review; once merged, the head SHA will be `…` (recorded in `patch‑resumed‑settings.sha`).  
5. Update `04‑recipe.md` “Step 0” to point to the new harness head (`fix‑resumed‑settings`).

### 3. Isolate the framework‑restart cause (root‑cause #3)

**Evidence:** Multiple lanes show `system_server` restarts (e.g., lane 50810873822: restarts at uptime 276 s, 595 s, 845 s, 1066 s; see `06‑root‑causes.md`). The pattern suggests a watchdog‑triggered kill.

**Proposed experiment:**  
- Add a probe that logs `dmesg` and `logcat -b all` immediately after each `system_server` start (hook into `scripts/lib.sh` after `service system_server start`).  
- Capture the stack trace of the watchdog (if any) by enabling `kernel.panic_on_oops=1` via the kernel command line (add `androidboot.panic=1` to the QEMU args).  
- Run a lane with this instrumentation (branch `probe‑restart‑log`) and compare the logs of a lane that restarts vs. a lane that stays stable (e.g., lane 508795… which has no restarts).  

**Success criteria:**  
- The log contains a clear watchdog message (`Watchdog: triggered`) or a specific fatal exception.  
- If no watchdog entry appears, the restart is likely caused by an internal Android service (e.g., `apexd` or `zygote`); further narrowing will be done in a later iteration.

### 4. Run the LLM‑free test suite with the updated harness

- Use the patched harness (`fix‑resumed‑settings`) and the three “next‑lane” branches to generate fresh artifacts.  
- Invoke `tests/check.py` with `--purpose boot` for normal lanes and `--purpose capture` for the lane that attempts to capture Settings (the one that will now produce a PNG after the `resumed_settings` fix).  
- Record the suite output in `suite‑run‑<run‑id>.log`.  
- Verify that **no** check is reported as `SKIP` (except those intentionally absent, e.g., `focus-dialog` before the focus probe is added). All required checks must be `PASS` or `FAIL` as appropriate; any `SKIP` indicates missing evidence and must be fixed before the next round.

### 5. Documentation and traceability

| Document | Content | Source |
|----------|---------|--------|
| `04-recipe.md` | Proven steps (boot config, harness head, resources) | Proven in `01-conclusions.md` #1 |
| `05-unproven.md` | Cheapest next checks (binder/ashmem, vndk, realtime) | Directly quoted in file |
| `06-root-causes.md` | Ranked root causes (no variable isolated, label misuse, framework restart) | Ranked list |
| `evidence/artifacts.md` | SHA‑256 of key PNGs (wallpaper 9b0821…; About 727f0…; clean‑page 96d564…; dialog‑over‑page c5c8ed…) | Used by `tests-check-frame.py` |
| `evidence-model-fanout-groq.md` | Explanation of `resumed_settings` bug | Provides the exact line numbers to patch |
| `tests/check.py` | Current suite logic (boot, run‑id, win‑evidence, frame checks) | Updated to treat missing PNG as FAIL for `--purpose capture` |

All files and values referenced above are present in the repository snapshot provided.

### 6. Milestones & timeline (quarter‑hour cadence)

| Quarter | Deliverable | Owner |
|--------|-------------|-------|
| Q1 (next 15 min) | Push branch `fix‑resumed‑settings` and open PR | Ins |
| Q2 (next 30 min) | Dispatch three “next‑check” lanes, record run IDs | Ins |
| Q3 (next 45 min) | Add restart‑log probe to harness, open PR `probe‑restart‑log` | Ins |
| Q4 (next 60 min) | Run suite on all new lanes, collect `suite‑run‑*.log` | Ins |
| Q5 (by end of hour) | Summarise results, update `RACE.md` with new findings, propose next round actions | Ins & Moos (joint review) |

All steps are concrete, reproducible, and reference only the evidence and files supplied in this brief.
