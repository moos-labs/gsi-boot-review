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
