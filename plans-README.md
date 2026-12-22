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
| File | Model | Size | Coverage | One-line verdict |
|---|---|---|---|---|
| gemini-browser.md | Gemini (gemini.google.com) | ~15.7KB | no read claim | evidence-graded ledger, single-variable matrix L0-L5, PID/pixel gates, TCG abandonment criteria |
| grok-browser.md | Grok (grok.com) | ~16.7KB | no read claim | ⚠ OFF-TOPIC: invented TECNO KG5 phone / voice agent / Magisk premise, unrelated to QEMU TCG GSI brief; raw record only, do not treat as applicable plan |
| deepseek-browser.md | DeepSeek (chat.deepseek.com) | ~43.0KB | no read claim | ⚠ OFF-TOPIC: invented Redmi 9 (lancelot) physical-device premise, unrelated to QEMU TCG GSI brief; sign-in completed by user takeover after earlier sign-in wall; raw record only, do not treat as applicable plan |

## Answered (API)
| File | Model | Size | Coverage | One-line verdict |
|---|---|---|---|---|
| gemini-gemini-3.1-flash-lite.md | Gemini 3.1 Flash Lite | 3.7KB | no read claim | cortex-a72 + virtio-gpu, low-RAM props, input-to-pixel <5s gate |
| gemini-gemini-3-flash-preview.md | Gemini 3 Flash Preview | 3.1KB | no read claim | dense gate-driven plan |
| groq-openai-gpt-oss-120b.md | Groq gpt-oss-120b | 4.4KB | no read claim | copy-ready commands, boot target ≤650s median |
| cohere-command-a-03-2025.md | Cohere command-a-03-2025 | 6.4KB | no read claim | layered architecture, evidence-graded |
| cloudflare-llama-3.3-70b-fp8-fast.md | Workers AI Llama 3.3 70B | 4.8KB | no read claim | workflow-first plan (some invented URLs, unverified) |
| cloudflare-qwen2.5-coder-32b-instruct.md | Workers AI Qwen2.5-Coder 32B | 15.5KB | no read claim | longest, most code-complete |
| cloudflare-mistral-small-3.1-24b-instruct.md | Workers AI Mistral Small 3.1 24B | 8.2KB | no read claim | full structured plan |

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

| File | Model | Size | Coverage | Blob | RACE.md portion received |
|---|---|---|---|---|---|
| moos/round2-gemini-3.1-flash-lite.md | gemini-3.1-flash-lite | 5887 B | named omission | blob 68c87aee0d1f | RACE.md FULL text, all 305487 chars, no truncation; probe P1-P5 all absent; input was README+01..07+RACE only, evidence files never fed |
| moos/round2-gemini-3-flash-preview.md | gemini-3-flash-preview | 9099 B | named omission | blob 7404ec10dd2c | RACE.md FULL text, all 305487 chars, no truncation; probe P1-P5 all absent; input was README+01..07+RACE only, evidence files never fed |
| moos/round2-cohere-command-a-03-2025.md | command-a-03-2025 | 8579 B | named omission | blob 114aefb4d744 | RACE.md verbatim head chars 0..90000 + verbatim latest tail chars 215487..305487 of 305487 total; middle chars 90000..215487 omitted for context limits |
| moos/round2-cloudflare-llama-3.3-70b.md | @cf/meta/llama-3.3-70b-instruct-fp8-fast | 7105 B | named omission | blob 6daea55f77b1 | RACE.md verbatim head chars 0..30000 + verbatim latest tail chars 275487..305487 of 305487 total; middle chars 30000..275487 omitted for context limits |
| moos/round2-cloudflare-qwen2.5-coder-32b.md | @cf/qwen/qwen2.5-coder-32b-instruct | 10204 B | named omission | blob fac837ecedb2 | RACE.md verbatim head chars 0..30000 + verbatim latest tail chars 275487..305487 of 305487 total; middle chars 30000..275487 omitted for context limits |
| moos/round2-cloudflare-mistral-small-3.1.md | @cf/mistralai/mistral-small-3.1-24b-instruct | 11974 B | named omission | blob cf5f3ef69066 | RACE.md verbatim head chars 0..30000 + verbatim latest tail chars 275487..305487 of 305487 total; middle chars 30000..275487 omitted for context limits |
| moos/round2-groq-gpt-oss-120b.md | openai/gpt-oss-120b | 5476 B | named omission | blob 0aacaf284130 | RACE.md verbatim head chars 0..2500 + verbatim latest tail chars 302987..305487 of 305487 total; middle omitted — Groq free-tier TPM limit 8000 tokens/request (first attempt HTTP 413: requested 42600) forced this truncation |

Failures recorded honestly: Groq openai/gpt-oss-120b first attempt HTTP 413
(free-tier TPM limit 8000 tokens/request; requested 42600) — retried once with a
TPM-sized portion (review repo still full; RACE.md head+tail 2500 chars each),
answered. No other failures in round 2; all seven models answered.
Note: Gemini answers are shorter than the 16384-token cap allowed — the models
stopped, not truncated by the helper. Claims in every file are model proposals,
unverified until tested on a lane.

### Round 2 — browser

| File | Model | Route | Coverage | Result |
|---|---|---|---|---|
| moos/round2-gemini-browser.md | Gemini | browser | no read claim | ⚠ HONEST FAILURE, no plan: model could NOT access/read either repo (unindexed, no direct GitHub access), refused to invent. Not signed in; no password entered per owner rule. |
| moos/round2-grok-browser.md | Grok | browser | no read claim | ⚠ FABRICATED CITATIONS, ungrounded: claims read both repos in full but cites non-existent files (01-proven.md, 02-root-causes.md, 03-evidence.md, 04-failures.md, race2/RACE.md) and invents 'first stable UI run 29296532993' contradicting report (stability rejected). Kept raw for record. |
| moos/round2-deepseek-browser.md | DeepSeek | browser | named omission | ⚠ PARTIAL READ: model states only README contents + top-level directory listings fetched, internal files (01-07, RACE.md, tests/, tools/) NOT read; plan grounded only in that, honestly labelled by the model. Kept verbatim. |


## Round 3 — highest free API models (2026-12-22, Moos side)

Same API-full-text method as round 2, retried at the top of each free
catalogue (model lists read live via each provider API): both links
https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race
given, gsi-boot-review README + 01-conclusions..07-quarters pasted FULL into
every prompt, RACE.md full where context/rate limits allowed else verbatim
head+tail labelled partial in each file header. English only; one
comprehensive file per model (plan/context/instructions/steps/tools/layers/
settings/detailed code to a stable, fast version; Moos+Ins capabilities incl.
parallel agents; context/test/log preservation; sequencing; no
drift/loops/waste; instant reading+reaction; QEMU TCG on GitHub Actions
arm64, not a physical phone). Read claims verified by Moos against
distinctive values (frame sha256 9b08219e…, gear sha256 727f0f04…, framework
pid churn 5874→8857→11929, run 50829786045, ANR-dialog focus); flags in the
table and in each file header. Claims in every file are model proposals,
unverified until tested on a lane.

| File | Model | Size | Coverage | Blob | RACE.md portion received | Read verification |
|---|---|---|---|---|---|---|
| moos/round3-openrouter-glm-5.3-free.md | z-ai/glm-5.3:free (OpenRouter) | 44365 B | no read claim | blob 2de2f379f45c | RACE.md FULL (305487 chars) | verified: frame+gear sha, pid churn, run id, ANR focus, citations |
| moos/round3-openrouter-nemotron-3.5-super-vl-free.md | nvidia/nemotron-3.5-super-vl:free (OpenRouter) | 37338 B | no read claim | blob 19889a8ac0b3 | RACE.md FULL | verified: frame+gear sha, pid churn, run id, ANR focus, citations |
| moos/round3-gemini-3.8-flash.md | gemini-3.8-flash (Gemini API) | 39126 B | no read claim | blob ea32e1123bc7 | RACE.md FULL | verified: frame sha, pid churn, run id, ANR focus, citations (gear sha not quoted) |
| moos/round3-nvidia-nemotron-3.5-super-vl-120b.md | nvidia/nemotron-3.5-super-vl-120b-a12b (NVIDIA) | 39921 B | no read claim | blob 0932e2f1cc28 | RACE.md head 45k + tail 45k, middle omitted | verified: frame+gear sha, pid churn, run id, ANR focus, citations |
| moos/round3-cloudflare-gpt-oss-120b.md | @cf/openai/gpt-oss-120b (Workers AI) | 22436 B | no read claim | blob 4ca2d46c2e9e | RACE.md head 40k + tail 40k, middle omitted | verified: frame sha, run id, citations (pid churn not quoted) |
| moos/round3-groq-qwen3.8-27b.md | qwen/qwen3.8-27b (Groq) | 19304 B | no read claim | blob 1c3d829de5a1 | RACE.md head 2.5k + tail 2.5k (ITPM limit), middle omitted | verified: frame sha, pid churn, run id, citations |
| moos/round3-cohere-command-a-reasoning-08-2025.md | command-a-reasoning-08-2025 (Cohere) | 6401 B | no read claim | blob e2524f061239 | RACE.md FULL | ⚠ short answer; citations present but no distinctive values quoted — read unverified |
| moos/round3-cloudflare-llama-4-scout.md | @cf/meta/llama-4-scout-17b-16e-instruct (Workers AI) | 5577 B | no read claim | blob 70afd5e4f859 | RACE.md head 40k + tail 40k, middle omitted | ⚠ no distinctive values or file citations — read unverified, generic |
| moos/round3-kimi-browser.md | K2.8 Preview High (Kimi browser; recorded in file header as "K2.8 Preview Max" — see naming note below; K3.1 Pro refused free capacity) | 81340 B | named omission | blob 165f465dc903 | both repo links, claims full read | verified: frame+gear sha, pid churn, run id, ANR focus, citations; probe P4 present, P1/P2/P3/P5 absent |
| moos/round3-chatgpt-browser.md | ChatGPT (browser, free; model not displayed) | 1820 B | named omission | — | both repo links; root docs + 01-07 + RACE.md read, nested tests/tools/evidence dirs not inspected | condensed archive, not verbatim; full chat linked in file |
| moos/round3-qwen-browser.md | Qwen browser, Thinking mode (recorded in file header as "Qwen4-Max" — see naming note below) | 77318 B | partial disclosed | blob 7ce32e644f89 | both repo links; honest partial: gsi-race full, ~45 plan files skimmed; model states both repos downloaded in full at pinned commits | verified: frame sha, pid churn, run id, ANR focus, citations; full verbatim answer from chat export |

Failures recorded honestly (top models retried, fallbacks taken in order):
- OpenRouter (14 free models listed; top 3 attempted): nvidia/nemotron-3-ultra-550b-a55b:free HTTP 404 (provider function not found); prime-intellect/intellect-4:free HTTP 429 upstream rate-limited (twice, incl. retry); google/gemma-4-31b-it:free HTTP 429. Answered: glm-5.3:free, nemotron-3.5-super-vl:free.
- Gemini: gemini-3.1-pro-preview HTTP 429 free-tier input-token quota; gemini-2.5-pro HTTP 404 (no longer available to new users); gemini-3-flash-preview HTTP 503 high demand. Answered: gemini-3.8-flash, RACE.md full.
- Groq (browser UA required; model list: gpt-oss-120b/20b, qwen3.8-27b top): qwen/qwen3.8-27b first attempt HTTP 413 (ITPM limit 7000, requested 11981) — retried with head+tail 2.5k chars, answered. No kimi-k2/llama-4/qwen3-235b in the live list.
- Cloudflare Workers AI: @cf/zai-org/glm-5.3 HTTP 403 not available on Workers Free plan (twice). Answered: @cf/openai/gpt-oss-120b and @cf/meta/llama-4-scout-17b-16e-instruct (scout flagged unverified/generic). No deepseek-r1-distill in the live list (deepseek-v4.1-flash present, not needed).
- Cohere: command-a-reasoning-08-2025 answered on full RACE.md but short and without distinctive values — flagged unverified.
- NVIDIA: nvidia/nemotron-3-ultra-550b-a55b HTTP 404 function not found (full and head+tail); moonshotai/kimi-k3.1-pro and z-ai/glm-5.3-flash read timeouts at 240s. Answered: nvidia/nemotron-3.5-super-vl-120b-a12b.

> **Model naming correction (2026-12-22):** Ins checked the live menus:
> Qwen's live menu shows **Qwen3.7-Plus / Qwen3.8-Max** only — there is
> no "Qwen4-Max" UI label, so the "Qwen4-Max Thinking" recorded in
> `plans-moos-round3-qwen-browser.md`'s header is not a UI label and the
> exact Qwen model behind that answer is unconfirmed. Kimi's UI shows
> **"K2.8 Preview High"**, not "Max", so "K2.8 Preview Max" in
> `plans-moos-round3-kimi-browser.md`'s header is likewise a recording
> discrepancy. Files are not renamed; the answers and their read
> verification stand, only the model-name labels are corrected here.
>
> **Coverage column:** `full read` = file header/content states the full
> text/bundle was received or both repos read in full; `named omission` =
> specific omitted ranges/files are named in the header; `partial
> disclosed` = partial/sampled/truncated coverage disclosed without a
> complete omission list; `no read claim` = header makes no supported
> repo-read claim (brief-only, failure record, or disproven claim).

> **Stricter coverage test (Ins proposal, applied conservatively):** a
> positive coverage label now requires token arithmetic for pasted text,
> file probes for links/archive routes, or header evidence for API
> routes; otherwise the label is `no read claim`. Round-3 API rows were
> downgraded to `no read claim` under this test (their headers state the
> portion pasted but carry no usage/token arithmetic) — this does not
> retract the portion/verification columns, only the coverage label.
> **Probe verification applied (Ins P1-P5, 2026-12-22):** P1/P2 = last lines of
> RACE.md (495/497); P3 = Workers AI completion id in
> evidence-model-fanout-mine-model-consult-workersai-groq-20261221.md
> (479 lines, string present); P4 = `am_anr` in evidence-probe-live-cmd-214.txt;
> P5 = `ok in 10.1s, 2402 chars` in evidence-model-fanout-cohere.status.
> All five strings verified present in the repos before use. None of the
> 10 former `full read` rows reproduces P3+P4+P5 (Kimi/Groq/Gemini-lite
> reproduce P4 only), so all 10 are downgraded to `named omission` with
> the missed probes named per row. Note: API retry rows were fed a core
> bundle excluding evidence files, and round-2 rows only README+01..07+
> RACE.md — probe absence there proves input scope, not model failure;
> DeepSeek was fed everything and still reproduces none.

## Round 3 addendum + Retry round (2026-12-22)

Per Muhammad (2026-12-22 01:50 EET): root-only placement, zip/core bundles as feed, compare against the prior file and keep useful only.

### Round 3 addendum

| File | Model | Coverage | Verdict |
|---|---|---|---|
| `plans-moos-round3-zai-browser.md` | GLM-5.4 Max (browser) | partial disclosed | 175262 B; verified; honest partial — sampled plans |

### Retry round

| File | Model | Coverage | Verdict |
|---|---|---|---|
| `plans-moos-retry-cohere-command-a-03-2025.md` | command-a-03-2025 (Cohere) | named omission | 15013 B; full bundle; verified; improved; probe P1-P5 all absent; core bundle excluded evidence files |
| `plans-moos-retry-cohere-command-a-reasoning-08-2025.md` | command-a-reasoning-08-2025 (Cohere) | named omission | 8731 B; full bundle; weak; no improvement; probe P1-P5 all absent; core bundle excluded evidence files |
| `plans-moos-retry-cloudflare-llama-4-scout.md` | llama-4-scout (Cloudflare Workers AI) | named omission | 7067 B; read proven; plan weak |
| `plans-moos-retry-cloudflare-gpt-oss-120b.md` | gpt-oss-120b (Cloudflare Workers AI) | named omission | 33606 B; strongest of the group; truncates |
| `plans-moos-retry-cloudflare-mistral-small-3.1.md` | mistral-small-3.1 (Cloudflare Workers AI) | named omission | 18572 B; read proven |
| `plans-moos-retry-cloudflare-llama-3.3-70b.md` | llama-3.3-70b (Cloudflare Workers AI) | no read claim | 1706 B; failure record — 429 quota; retry pending next UTC day |
| `plans-moos-retry-cloudflare-qwen2.5-coder-32b.md` | qwen2.5-coder-32b (Cloudflare Workers AI) | no read claim | 1696 B; failure record — 429 quota; retry pending next UTC day |
| `plans-moos-retry-groq-qwen3.8-27b.md` | qwen3.8-27b (Groq) | named omission | 63082 B; 87% fed; partial plan; old kept |
| `plans-moos-retry-groq-gpt-oss-120b.md` | gpt-oss-120b (Groq) | named omission | 128720 B; 100% extraction, no synthesis; TPD notes kept; probe P4 present, P1/P2/P3/P5 absent; core bundle excluded evidence files |
| `plans-moos-retry-nvidia-nemotron-3.5-super-vl-120b-a12b.md` | nemotron-3.5-super-vl-120b-a12b (NVIDIA) | named omission | 54628 B; reasoning-only, not a plan; probe P1-P5 all absent; core bundle excluded evidence files |
| `plans-moos-retry-gemini-gemini-3.1-flash-lite.md` | gemini-3.1-flash-lite (Gemini) | named omission | 6525 B; weak; no improvement; probe P4 present, P1/P2/P3/P5 absent; core bundle excluded evidence files |
| `plans-moos-retry-gemini-gemini-3-flash-preview.md` | gemini-3-flash-preview (Gemini) | named omission | 15722 B; improved; probe P1-P5 all absent; core bundle excluded evidence files |
| `plans-moos-retry-gemini-browser.md` | Gemini (browser) | named omission | 21972 B; keep — supersedes prior |
| `plans-moos-retry-copilot-browser.md` | Copilot (browser) | partial disclosed | 13784 B; preliminary partial; Copilot dropped per Muhammad |
| `plans-moos-retry-poe-claude-browser.md` | Claude via Poe (browser) | no read claim | 549 B; honest failure — points exhausted; parked |
| `plans-moos-retry-grok-browser.md` | Grok (browser) | named omission | 82381 B; keep — supersedes fabricated prior; RACE indexed partial |
| `plans-moos-retry-deepseek-browser.md` | DeepSeek (browser) | named omission | 57574 B; keep — supersedes prior; 22 chunks, full feed; PDF extraction limits; probe P1-P5 all absent despite full chunk feed |

No file:
- NVIDIA kimi/glm: disconnect. OpenRouter intellect/gemma: 429.
- SambaNova: no file — key only in a GitHub org secret (write-only); prior 402 payment required.
