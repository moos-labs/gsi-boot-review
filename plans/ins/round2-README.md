# plans/ins — round 2 model panel

Ordered 2026-12-22 for round 2, deadline 01:07 EET. Round 1 is in this same directory
(`plans-<model>.md`, indexed in `README.md`); round 2 exists because the round-1 answers were
short and skimmed the record.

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
| Grok | browser | `grok.com` | — | **claims to have read both repositories; the claim was checked and it holds for this file** | answered | 16,605 | Checked, not repeated: `RACE.md` was fetched (305,701 bytes) and grepped for the distinctive values this plan asserts, the full 64-character image sha256 `a84de5aa57503072aac70e446aab709b9c424acb47d15e1c756c6ec34ee6a9c0`, `v2026.05.24`, `12288`, `statsd` and the `HARNESS-LIVE-LOGCAT` marker, and all are present; a fabricated citation does not reproduce a full hash. I repeated the grep on the same 305,701-byte file and the full hash matches character for character. This is **not** the same artifact as the other lane's Grok answer (`plans/moos/round2-grok-browser.md`), which that lane records as fabricated citations. The two must not be conflated. |
| Claude | browser | `claude.ai` | — | — | no file: quota-stopped mid-work | — | Not a sign-in wall. A fresh incognito session on the logged-in profile opened both repositories and began working, then the free account's usage quota paused it; the page said use returns at 05:40, past the deadline. Nothing bypassed, no account created. |
| Copilot | browser | `copilot.microsoft.com` | — | — | no file: site wall | — | Sign-in required on two configs, no composer reachable; "Go to Chat" redirects to Microsoft account sign-in. |

The Moos-side round-2 files are in `plans/moos/round2-*.md` and are indexed in `plans/README.md`, not here.

Two corrections to the round-1 picture are worth keeping: ChatGPT is not a sign-in wall (it answers
on config-b without an account), and Claude is not a sign-in wall either (its free quota, not its
login, is what stopped it).
