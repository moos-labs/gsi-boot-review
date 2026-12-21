# Model plans — Moos panel (2026-12-22)

Order: Muhammad 2026-12-22 00:09 EET (+ addenda 00:12: English only; API and
browser models, all of them; all agents in parallel). Each model received the
same brief (`brief.md` in this folder): report repo
https://github.com/moos-labs/gsi-boot-review conclusions + context repo
moos-labs/gsi-race RACE.md essentials, proven boot config, stability rejected,
realtime unproven, best-run recipe + step zero, failures/root causes, and
Moos+Ins capabilities transparently. Each was asked for ONE comprehensive
English file: plan + context + instructions + steps + tools + layers +
settings + detailed code to a stable, fast version, with context/test/log
preservation and sequencing without drift or wasted time.

Route note: Moos API files below, plus browser route: Gemini answered
(`moos/gemini-browser.md`). DeepSeek browser initially hit a sign-in wall
with no working Google button (no password requested per owner rule);
sign-in was later completed by user takeover and DeepSeek answered, but
invented a false premise (Pixel GSI on a physical Redmi 9 / lancelot)
unrelated to the brief — kept raw with an off-topic flag, not an
applicable plan. Grok browser likewise answered but invented a false
premise (TECNO KG5 phone, voice agent, Magisk) unrelated to the brief —
kept raw with an off-topic flag, not an applicable plan. Ins browser
answers in `plans/ins/`.

## Answered (browser)
| File | Model | Size | One-line verdict |
|---|---|---|---|
| gemini-browser.md | Gemini (gemini.google.com) | ~15.7KB | evidence-graded ledger, single-variable matrix L0-L5, PID/pixel gates, TCG abandonment criteria |
| grok-browser.md | Grok (grok.com) | ~16.7KB | ⚠ OFF-TOPIC: invented TECNO KG5 phone / voice agent / Magisk premise, unrelated to QEMU TCG GSI brief; raw record only, do not treat as applicable plan |
| deepseek-browser.md | DeepSeek (chat.deepseek.com) | ~43.0KB | ⚠ OFF-TOPIC: invented Redmi 9 (lancelot) physical-device premise, unrelated to QEMU TCG GSI brief; sign-in completed by user takeover after earlier sign-in wall; raw record only, do not treat as applicable plan |

## Answered (API)
| File | Model | Size | One-line verdict |
|---|---|---|---|
| gemini-gemini-3.1-flash-lite.md | Gemini 3.1 Flash Lite | 3.7KB | cortex-a72 + virtio-gpu, low-RAM props, input-to-pixel <5s gate |
| gemini-gemini-3-flash-preview.md | Gemini 3 Flash Preview | 3.1KB | dense gate-driven plan |
| groq-openai-gpt-oss-120b.md | Groq gpt-oss-120b | 4.4KB | copy-ready commands, boot target ≤650s median |
| cohere-command-a-03-2025.md | Cohere command-a-03-2025 | 6.4KB | layered architecture, evidence-graded |
| cloudflare-llama-3.3-70b-fp8-fast.md | Workers AI Llama 3.3 70B | 4.8KB | workflow-first plan (some invented URLs, unverified) |
| cloudflare-qwen2.5-coder-32b-instruct.md | Workers AI Qwen2.5-Coder 32B | 15.5KB | longest, most code-complete |
| cloudflare-mistral-small-3.1-24b-instruct.md | Workers AI Mistral Small 3.1 24B | 8.2KB | full structured plan |

Helper cap note: Gemini/Groq/Cohere helpers cap output at 2048 tokens, so
those files are truncated by the helper, not by the model. Cloudflare/OpenRouter
helpers accepted max_tokens 6000.

## Failed / unreachable (recorded honestly, retried once with smaller prompt)
- Gemini 2.5 Flash, Gemini 2.0 Flash: HTTP 404 (model unavailable on key).
- Groq qwen3-32b, llama-3.1-8b-instant: HTTP 404. Groq gpt-oss-20b: empty
  content (reasoning consumed 2048-token cap).
- Cohere command-r-08-2024: error. command-r-plus-08-2024: read timeout (60s
  helper). command-a-reasoning-08-2025: helper parse KeyError + timeout.
- OpenRouter llama-3.3-70b:free, deepseek-r1:free, prime-intellect/intellect-4:free:
  HTTP 429. scaledown/toolcall-fast:free: HTTP 400. recursive/flint-v1.1:free:
  null content.
- NVIDIA llama-3.3-70b, llama-3.1-70b, mixtral-8x7b: HTTP 410 Gone (retired).
- Cloudflare deepseek-r1-distill-qwen-32b, gemma-3-12b-it: HTTP 410 Gone.
- HuggingFace: connector token is dataset-scoped only, no inference route.
- DeepSeek (browser, Moos side): initially sign-in wall, no working
  Google button, stopped without password entry per owner rule;
  superseded — sign-in later completed by user takeover and DeepSeek
  answered off-topic (see `moos/deepseek-browser.md`, answered table
  above). Ins also obtained a DeepSeek browser answer on his side
  (`plans/ins/`).

## Convergent recommendations across answering models
1. One variable per lane, control lane in every wave; kill clone pools.
2. Step zero first (rebase onto main lib.sh), then binderfs + vndk
   counterfactual + input-to-pixel checks before any tuning.
3. QEMU: cortex-a72/a76 A/B, GICv3, multi-thread TCG, tb-size, virtio-blk
   cache/aio variants, ramfb vs virtio-gpu — each as isolated lane pair with
   boot/ANR gates.
4. Guest: reduce first-boot load (dexopt, package disabling wider+earlier,
   low-RAM props) — all labelled unproven, phone-disable alone disproven.
5. Raw artifact archiving + pinned-ref reads + suite on raw evidence; single
   owner checklist binding every report to a mandatory next item; instant
   log/frame reaction loops with latency budgets; terminal-state accounting.


## Round 2 — API-full-text redo (2026-12-22)

Round 1 error: models received only the Moos brief. Muhammad 2026-12-22 00:37 EET
approved making moos-labs/gsi-race public and redoing the consultations with direct
links https://github.com/moos-labs/gsi-boot-review +
https://github.com/moos-labs/gsi-race. API models cannot browse, so actual repo text
was pasted verbatim into each prompt: gsi-boot-review README + 01-conclusions..
07-quarters in full for every model, plus the RACE.md portion stated per file
(full for Gemini; head+latest-tail verbatim, middle omitted, for the rest).
Each file header records route (API-full-text), date, links, and exact portion.
Prompt (English only): ONE comprehensive file — plan + context + instructions +
steps + tools + layers + settings + detailed code to a stable, fast version;
Moos+Ins capabilities incl. parallel agents; context/test/log preservation;
no drift/loops/waste; instant reading / immediate reactions.

| File | Model | Size | Blob | RACE.md portion received |
|---|---|---|---|---|
| moos/round2-gemini-3.1-flash-lite.md | gemini-3.1-flash-lite | 5887 B | blob 68c87aee0d1f | RACE.md FULL text, all 305487 chars, no truncation |
| moos/round2-gemini-3-flash-preview.md | gemini-3-flash-preview | 9099 B | blob 7404ec10dd2c | RACE.md FULL text, all 305487 chars, no truncation |
| moos/round2-cohere-command-a-03-2025.md | command-a-03-2025 | 8579 B | blob 114aefb4d744 | RACE.md verbatim head chars 0..90000 + verbatim latest tail chars 215487..305487 of 305487 total; middle chars 90000..215487 omitted for context limits |
| moos/round2-cloudflare-llama-3.3-70b.md | @cf/meta/llama-3.3-70b-instruct-fp8-fast | 7105 B | blob 6daea55f77b1 | RACE.md verbatim head chars 0..30000 + verbatim latest tail chars 275487..305487 of 305487 total; middle chars 30000..275487 omitted for context limits |
| moos/round2-cloudflare-qwen2.5-coder-32b.md | @cf/qwen/qwen2.5-coder-32b-instruct | 10204 B | blob fac837ecedb2 | RACE.md verbatim head chars 0..30000 + verbatim latest tail chars 275487..305487 of 305487 total; middle chars 30000..275487 omitted for context limits |
| moos/round2-cloudflare-mistral-small-3.1.md | @cf/mistralai/mistral-small-3.1-24b-instruct | 11974 B | blob cf5f3ef69066 | RACE.md verbatim head chars 0..30000 + verbatim latest tail chars 275487..305487 of 305487 total; middle chars 30000..275487 omitted for context limits |
| moos/round2-groq-gpt-oss-120b.md | openai/gpt-oss-120b | 5476 B | blob 0aacaf284130 | RACE.md verbatim head chars 0..2500 + verbatim latest tail chars 302987..305487 of 305487 total; middle omitted — Groq free-tier TPM limit 8000 tokens/request (first attempt HTTP 413: requested 42600) forced this truncation |

Failures recorded honestly: Groq openai/gpt-oss-120b first attempt HTTP 413
(free-tier TPM limit 8000 tokens/request; requested 42600) — retried once with a
TPM-sized portion (review repo still full; RACE.md head+tail 2500 chars each),
answered. No other failures in round 2; all seven models answered.
Note: Gemini answers are shorter than the 16384-token cap allowed — the models
stopped, not truncated by the helper. Claims in every file are model proposals,
unverified until tested on a lane.

### Round 2 — browser

| File | Model | Route | Result |
|---|---|---|---|
| moos/round2-gemini-browser.md | Gemini | browser | ⚠ HONEST FAILURE, no plan: model could NOT access/read either repo (unindexed, no direct GitHub access), refused to invent. Not signed in; no password entered per owner rule. |
| moos/round2-grok-browser.md | Grok | browser | ⚠ FABRICATED CITATIONS, ungrounded: claims read both repos in full but cites non-existent files (01-proven.md, 02-root-causes.md, 03-evidence.md, 04-failures.md, race2/RACE.md) and invents 'first stable UI run 29296532993' contradicting report (stability rejected). Kept raw for record. |
| moos/round2-deepseek-browser.md | DeepSeek | browser | ⚠ PARTIAL READ: model states only README contents + top-level directory listings fetched, internal files (01-07, RACE.md, tests/, tools/) NOT read; plan grounded only in that, honestly labelled by the model. Kept verbatim. |
