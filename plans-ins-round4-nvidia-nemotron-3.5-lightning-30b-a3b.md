<!-- provenance
round: 4
model: nvidia/nemotron-3.5-lightning-30b-a3b
model_source: the id returned in the response model field
provider_endpoint_host: integrate.api.nvidia.com
endpoint: https://integrate.api.nvidia.com/v1/chat/completions
route: NVIDIA NIM API, existing vault key
called_at: 2026-12-22T02:00-02:02 EET (Africa/Cairo)
http_status: 200
latency: 8.3 s
tokens: prompt 117,475 / completion 330
finish_reason: stop
answer_chars: 1309
prompt_bundle: bundle_nv, 357685 bytes, 12 of 109 repository files inlined
supplied: PARTIAL - the complete text of the record and the code, not all 109 files. Whole files, never summarised; nothing was excerpted or paraphrased.
race_md: WHOLE, 305,701 bytes, verbatim, inside the bundle.
repos_given_to_model: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race (links plus the text itself; the model cannot fetch them)
files_included: 01-conclusions.md, 02-failures.md, 03-successes.md, 04-recipe.md, 05-unproven.md, 06-root-causes.md, 07-quarters.md, LICENSE, README.md, RACE.md, README.md, tests-check.py
files_excluded_binary: evidence-run-50562770380-settings-about.png (16641 bytes), tests-fixtures-anr-no-page.png (16917 bytes), tests-fixtures-clean-page-f.png (42072 bytes), tests-fixtures-clean-page-h.png (42921 bytes), tests-fixtures-dialog-over-page.png (50338 bytes)
files_excluded_dropped: 92 files, the plan and round-answer files: evidence-README.md, evidence-artifacts.md, evidence-model-fanout-README.md, evidence-model-fanout-cohere-code.md, evidence-model-fanout-cohere.md, evidence-model-fanout-cohere.status, evidence-model-fanout-groq-code.md, evidence-model-fanout-groq.md, evidence-model-fanout-groq.status, evidence-model-fanout-mine-decisive-experiment-matrix-20261221.md, evidence-model-fanout-mine-model-consult-gemini-20261221.md, evidence-model-fanout-mine-model-consult-nvidia-cohere-20261221.md, evidence-model-fanout-mine-model-consult-openrouter-20261221.md, evidence-model-fanout-mine-model-consult-workersai-groq-20261221.md, evidence-model-fanout-mistral-code.md, evidence-model-fanout-mistral.md, evidence-model-fanout-mistral.status, evidence-probe-live-cmd-179.txt, evidence-probe-live-cmd-214.txt, plans-README.md, plans-ins-README.md, plans-ins-brief.md, plans-ins-model-versions.md, plans-ins-plan-deepseek-5420a399.md, plans-ins-plan-gemini-75dfb1ab.md, plans-ins-plan-grok-a8773b29.md, plans-ins-plans-cerebras.md, plans-ins-plans-cohere.md, plans-ins-plans-gemini.md, plans-ins-plans-groq.md, plans-ins-plans-mistral.md, plans-ins-plans-nvidia.md, plans-ins-plans-openrouter.md, plans-ins-plans-zai.md, plans-ins-round2-README.md, plans-ins-round2-chatgpt.md, plans-ins-round2-cohere-command-a-plus-05-2026.md, plans-ins-round2-cohere.md, plans-ins-round2-deepseek.md, plans-ins-round2-gemini.md, plans-ins-round2-grok.md, plans-ins-round2-groq.md, plans-ins-round2-nvidia-qwen4-35b-a3b.md, plans-ins-round3-README.md, plans-ins-round3-chatgpt.md, plans-ins-round3-cloudflare-gpt-oss-120b.md, plans-ins-round3-cloudflare-llama-3.3-70b-instruct-fp8-fast.md, plans-ins-round3-cohere-command-a-plus-05-2026.md, plans-ins-round3-deepseek.md, plans-ins-round3-grok.md, plans-ins-round3-groq-gpt-oss-120b.md, plans-ins-round3-mistral.md, plans-ins-round3-perplexity.md, plans-moos-brief.md, plans-moos-cloudflare-llama-3.3-70b-fp8-fast.md, plans-moos-cloudflare-mistral-small-3.1-24b-instruct.md, plans-moos-cloudflare-qwen2.5-coder-32b-instruct.md, plans-moos-cohere-command-a-03-2025.md, plans-moos-deepseek-browser.md, plans-moos-gemini-browser.md, plans-moos-gemini-gemini-3-flash-preview.md, plans-moos-gemini-gemini-3.1-flash-lite.md, plans-moos-grok-browser.md, plans-moos-groq-openai-gpt-oss-120b.md, plans-moos-round2-cloudflare-llama-3.3-70b.md, plans-moos-round2-cloudflare-mistral-small-3.1.md, plans-moos-round2-cloudflare-qwen2.5-coder-32b.md, plans-moos-round2-cohere-command-a-03-2025.md, plans-moos-round2-deepseek-browser.md, plans-moos-round2-gemini-3-flash-preview.md, plans-moos-round2-gemini-3.1-flash-lite.md, plans-moos-round2-gemini-browser.md, plans-moos-round2-grok-browser.md, plans-moos-round2-groq-gpt-oss-120b.md, plans-moos-round3-chatgpt-browser.md, plans-moos-round3-cloudflare-gpt-oss-120b.md, plans-moos-round3-cloudflare-llama-4-scout.md, plans-moos-round3-cohere-command-a-reasoning-08-2025.md, plans-moos-round3-gemini-3.8-flash.md, plans-moos-round3-groq-qwen3.8-27b.md, plans-moos-round3-kimi-browser.md, plans-moos-round3-nvidia-nemotron-3.5-super-vl-120b.md, plans-moos-round3-openrouter-glm-5.3-free.md, plans-moos-round3-openrouter-nemotron-3.5-super-vl-free.md, plans-moos-round3-qwen-browser.md, .gitignore, tests-check-frame.py, tests-fixtures-README.md, tests-run-frame-fixtures.sh, tests-test_frame_pixel_dims.py, tests-test_require_frame.py, tools-loki_live.py
why_dropped: these are earlier models' plan answers, not the record; they are the least load-bearing material and were removed to fit the context window.
supersedes: none. Round 3 produced no NVIDIA file: five attempts, one empty answer and four gateway 504s at 302.1 s. This is the first NVIDIA answer for this panel.
note: reasoning disabled through chat_template_kwargs so the whole budget goes to content; the model chose to stop at 330 tokens, so the answer is short by its own choice, not truncated.
-->

# Plan

## 5-line summary
- The review identifies that no variable was ever isolated across five identical lanes on either side, making any lane result unattributable to a cause (root cause #1).
- Both sides carried labels on source without re-reading live code, a meta-defect that hid root cause #1 (root cause #2).
- The guest window loop aimed at a replaced framework is inferred from pid-churn observation (root cause #3).
- Probe output was never archived and the probe was never versioned in public; summaries were graded instead of raw artifacts (root cause #4).
- Feed publishing died mid-pass on a non-fail-safe code path, fixed on main, live on harness branches (root cause #5).

## Files and values taken from the text
- `01-conclusions.md` — confirmed conclusions with grade + locator
- `02-failures.md` — both sides, numbered, with class
- `03-successes.md` — graded successes
- `04-recipe.md` — best-run recipe (proven steps only) + exclusions
- `05-unproven.md` — three cheapest next checks first, then proposals
- `06-root-causes.md` — ranked root causes
- `07-quarters.md` — process mechanism verdict
- `RACE.md` — shared instructions and proven steps
- `README.md` — lab recipe warning, evidence grades, file list
- `tests-check.py` — LLM-free GSI race checks: document rules + lane evidence
