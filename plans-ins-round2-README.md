# plans/ins — round 2 model panel

Ordered 2026-12-22 for round 2, deadline 01:07 EET. Round 1 is in this same directory
(`plans-<model>.md`, indexed in `README.md`); round 2 exists because the round-1 answers were
short and skimmed the record.

> **Read this before comparing any two files here.** Five of the seven round-2 answers came from a
> browser chat, and **none of those sites exposes a model version**: Gemini showed `Auto` and task
> modes, Grok showed `Fast` and a list of modes, DeepSeek showed no version at all, Claude and
> Copilot never got past sign-in, and ChatGPT's conversation was unreachable on the retry because
> config-b was logged out. Those five files are therefore answers from an unnamed model behind a
> brand, and they can be compared across rounds only with that caveat attached. The two API answers
> (Cohere, Groq) carry the exact model string the provider returned. The labels and the page each
> was read on are in [`model-versions.md`](plans-ins-model-versions.md). **A future round that wants
> version-level attribution has to use APIs only.**

The round-2 brief is the round-1 brief (`brief.md`) with a new preamble and new closing
requirements: both repositories are public and their URLs are given to every model; a model that
cannot browse is told so plainly and is given the record text instead, and is told not to claim it
read the repos; the plan must account for both operators' capabilities including several worker
agents running in parallel, must show how context, tests and logs survive attempt sequencing
without drift or loops, and must show how every output is read the instant it exists.

Every file here is the model's own answer, unedited. Provenance is in the file's own header.

| model | route | endpoint / site | what the model actually received | RACE.md | status | answer chars | note |
|---|---|---|---|---|---|---|---|
| Cohere | api | `api.cohere.com` (`command-a-03-2025`) | brief + `README.md` + `01`–`06` complete + RACE.md | whole, one part | answered | 8,822 | attempt 2. Attempt 1 (8,298 chars, no code section) is preserved in commit `fcbaa7f`. 111.6k input tokens, 51.5s. |
| Groq | api | `api.groq.com` (`openai/gpt-oss-120b`) | brief + `README.md` + `01`–`06` complete | **not supplied** | answered | 24,478 | The complete record was refused: HTTP 413, `Limit 8000` tokens per minute, `Requested 92144`. 8,000 TPM cannot carry the file or halves of it, so attempt 2 dropped RACE.md and said so in the prompt. |
| Gemini | browser | `gemini.google.com` | the seven review report files | not supplied, not read | answered | 21,770 | Said verbatim it could not reach either repository; answered from the pasted reports. |
| DeepSeek | browser | `chat.deepseek.com` | the seven review report files | not supplied, not read | answered | 33,689 | English this time; round 1's DeepSeek file was Chinese. Said it could not open GitHub repository pages. |
| ChatGPT | browser | `chatgpt.com`, config-b, no sign-in | — | **claims to have read; unverified** | answered | 44,655 | Self-reported: says it read RACE.md (875 lines), the review docs, `tests/check.py` and `tools/loki_live.py`, and also says its public reader did not expose every file under `tests/` and `tools/`. Nothing here confirms that. Round 1 recorded ChatGPT as a sign-in wall; that was wrong — it works on config-b without an account. |
| Grok | browser | `grok.com` | — | **claims to have read both repositories; the claim was checked and it holds for this file** | answered | 16,605 | Checked, not repeated: `RACE.md` was fetched (305,701 bytes) and grepped for the distinctive values this plan asserts, the full 64-character image sha256 `a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0`, `v2026.05.24`, `12288`, `statsd` and the `HARNESS-LIVE-LOGCAT` marker, and all are present; a fabricated citation does not reproduce a full hash. I repeated the grep on the same 305,701-byte file and the full hash matches character for character. This is **not** the same artifact as the other lane's Grok answer (`plans-moos-round2-grok-browser.md`), which that lane records as fabricated citations. The two must not be conflated. |
| Claude | browser | `claude.ai` | — | — | no file: quota-stopped mid-work | — | Not a sign-in wall. A fresh incognito session on the logged-in profile opened both repositories and began working, then the free account's usage quota paused it; the page said use returns at 05:40, past the deadline. Nothing bypassed, no account created. |
| Copilot | browser | `copilot.microsoft.com` | — | — | no file: site wall | — | Sign-in required on two configs, no composer reachable; "Go to Chat" redirects to Microsoft account sign-in. |

The Moos-side round-2 files are in `plans/moos/round2-*.md` and are indexed in `plans-README.md`, not here.

Two corrections to the round-1 picture are worth keeping: ChatGPT is not a sign-in wall (it answers
on config-b without an account), and Claude is not a sign-in wall either (its free quota, not its
login, is what stopped it).

## Follow-up pass, 2026-12-22 00:56–01:06 EET: stronger free models, and the dead providers re-probed

Done after the two API answers above had landed, on the same two keys. Each provider's own models
endpoint was queried with the key from the vault, and every candidate model was called once before
it was trusted. Model strings below are the provider's own `id` values, not display names.

| provider | model in round 2 | strongest this account offers now | file | outcome |
|---|---|---|---|---|
| Cohere | `command-a-03-2025` | `command-a-plus-05-2026` — newest A-series flagship, 436,000-token context, HTTP 200 on this trial key | [`round2-cohere-command-a-plus-05-2026.md`](plans-ins-round2-cohere-command-a-plus-05-2026.md) | answered, 27,453 chars, 53.3 s, 89,266 input / 10,728 output tokens, RACE.md supplied whole |
| NVIDIA | `meta/llama-3.3-70b-instruct` (retired) | `qwen/qwen4-35b-a3b` — 1,048,576-token window, the strongest model on this key that actually serves | [`round2-nvidia-qwen4-35b-a3b.md`](plans-ins-round2-nvidia-qwen4-35b-a3b.md) | answered but **truncated**: streamed, 261 s, 30,551 chars, stopped at `finish_reason: length` inside section 4a; RACE.md not transportable on this route (see its header) |
| Groq | `openai/gpt-oss-120b` | `qwen/qwen3.8-27b` — the only non-gpt-oss text model on the account | none | refused: HTTP 413 at 27,717 prompt characters, 8,000 tokens per minute. The reduced round-2 prompt (brief + the seven review files, RACE.md already impossible) does not fit this model's tokenizer, so nothing was committed for Groq. |

Cohere's model list was read from `GET https://api.cohere.com/v1/models` (39 models) and Groq's from
`GET https://api.groq.com/openai/v1/models` (11 models: `openai/gpt-oss-120b`, `openai/gpt-oss-20b`,
`openai/gpt-oss-safeguard-20b`, `qwen/qwen3.8-27b`, `allam-2-7b`, plus speech and guard models).
`qwen/qwen3.8-27b` is rated above `gpt-oss-120b` on published benchmark aggregates (47.5 vs 37.4 on
the Noometry index, verified 2026-12-18), which is why it was tried rather than assumed equal.

### The providers that failed in round 2, re-probed once each

Fresh errors, 2026-12-22 00:59–01:01 EET. Nothing was topped up, no credits bought, no account created.

| provider | wall in round 2 | fresh probe | changed? |
|---|---|---|---|
| OpenRouter | `402` insufficient credits | key is valid (`GET /api/v1/key` → 200, key limit $100, spend $0), inference still `402` "Insufficient credits. This account never purchased credits." | no |
| Cerebras | `404 model_not_found` / `402 payment_required` | `401` `{"message":"Wrong API Key","type":"invalid_request_error","code":"wrong_api_key"}` — the stored key itself is now rejected | different error, same outcome |
| NVIDIA | model retired (`410 Gone` on `meta/llama-3.3-70b-instruct`) | key works: `GET /v1/models` → 200 with a live catalogue (`moonshotai/kimi-k3.1-pro`, `google/gemma-3-12b-it`, …); the round-2 model is still `410` "reached its end of life on 2026-08-26" | not an account wall — a model-identity wall |
| Mistral | `403 tier_not_allowed` / `429` | models list 200; `mistral-large-latest` still `403` `tier_not_allowed` | no |
| Z.ai | `429` insufficient balance | `429` code `1113` "Insufficient balance or no resource package. Please recharge." | no |
| Gemini API | `410` model end-of-life | `403 PERMISSION_DENIED`: "The Gemini API free tier is not available for this project. To use the Gemini API, please set up billing to upgrade to the paid tier" | different error, same outcome |

NVIDIA is the one worth acting on later: the credential is good and the catalogue is current, so a
panel run there needs only a current model string, not an account.

### Two corrections the follow-up pass turned up

**NVIDIA was written off in round 2 as an account wall, and that was a diagnosis error.** The
credential was never the problem: `GET https://integrate.api.nvidia.com/v1/models` returns 200 with
a live catalogue on this key. What failed was a model identifier — `meta/llama-3.3-70b-instruct`
reached end of life on 2026-08-26 and answers `410 Gone` — and the round-2 record read that as the
account being shut. A retired model string and a dead account look the same from one call and are
not the same thing; the fix is a current identifier, not a new account.

**Cerebras changed fault class.** Round 2 saw `404 model_not_found` and `402 payment_required`. The
same stored key is now rejected outright: `401 {"message":"Wrong API Key","type":"invalid_request_error","code":"wrong_api_key"}`.
That is a credential to replace, not credit to wait for, and it will not clear on its own.
