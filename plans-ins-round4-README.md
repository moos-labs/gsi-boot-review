# plans/ins - round 4 model panel

Ordered 2026-12-22 for round 4, deadline 02:50 EET. Rounds 1 to 3 are in this same flat directory.

**The finding of this round is that no browser model saw the record at all.** All five model sites put upload behind a hidden file input that the browser cannot address, so both repository archives were built and verified (`review.tar.gz`, 472,167 bytes, 95 files; `race.tar.gz`, 246,448 bytes, 14 files) and neither was ever handed to a site: ChatGPT demanded a login before any upload, Gemini, DeepSeek and Grok exposed hidden inputs with no accessible ref, and Mistral Le Chat took `review.tar.gz` into its input and then showed no filename, no preview and no confirmation. Zero of five submitted a prompt, so zero of five produced an answer. Poe and Claude were parked by Muhammad at 02:01 and were never attempted; there is no file for either and there will not be one. The per-site record is [`plans-ins-round4-browser-outcomes.md`](plans-ins-round4-browser-outcomes.md), committed unchanged as delivered by the browser lane.

That leaves the API routes as the only ones that received the record, and they received it as text in the request body, not as a link they had to fetch. Every file below carries a provenance header naming its model string, endpoint, latency, token counts, finish reason, character count, the exact bundle it was given, the files included and the files excluded with the reason.

## API answers

| model (as the provider reports it) | retried | route | what it received | read claim verified | answer chars | kept / discarded against the previous answer |
|---|---|---|---|---|---|---|
| `@cf/openai/gpt-oss-120b` (Cloudflare Workers AI) | yes | full text, 34 of 109 files, 414,532 bytes | RACE.md whole + all review files + the test code, plus both repo links | **verified: grounded, two unverifiable names.** 109 filenames cited; 107 resolve to real blobs or to files the record's own documents name. `ids.md` and `groq.txt` are not accounted for anywhere - flagged, not called fabricated. | 6,886, finish `stop` | **kept, replaces** `plans-ins-round3-cloudflare-gpt-oss-120b.md`. Nothing is kept from round 3: that answer came from a 6,054-token prompt with RACE.md absent and opened by disclaiming repository access. This one took 114,061 input tokens of the record and finished on its own. |
| `nvidia/nemotron-3.5-lightning-30b-a3b` (NVIDIA NIM) | yes | full text, 12 of 109 files, 357,685 bytes | RACE.md whole + all review files + the brief + `tests-check.py`, plus both links | **verified: clean.** 98 filenames cited, zero that cannot be accounted for against the 108 real blobs or the record's own text. | 1,309, finish `stop` | **kept, first NVIDIA answer in this panel.** Round 3 produced no NVIDIA file: five attempts, one answer with zero content and four gateway 504s at 302.1 s. |
| `qwen/qwen4-35b-a3b` (NVIDIA NIM) | yes | full text, 12 of 109 files, 357,685 bytes | same bundle as the line above | **verified: grounded, no fabrication.** 104 filenames cited, six that are not repo files (`boot-test.yml`, `run-all-pass.sh`-style scripts, `ss-samples.txt`, `win-evidence.txt`, bare `lib.sh` and `check.py`); every one of the six appears inside the record's own documents, so they are the record's vocabulary quoted, not invention. | 14,042, finish `length` at the 4,096-token output cap | **kept, replaces** `plans-ins-round2-nvidia-qwen4-35b-a3b.md`. Nothing is kept from round 2: that round gave the model the links only and it had no way to fetch them. |

## What the citation check found

This round produced the first answers in the panel whose citations survive checking, and the reason is the one the review predicted. Each of the three was handed the text of the record instead of being asked to fetch it, so every file it names could be checked against the 108 real blobs and against the record's own vocabulary: nemotron cited 98 filenames with none unaccounted for, qwen cited 104 with six that the record's own documents name (quoted vocabulary, not invention), and Cloudflare cited 109 with two names - `ids.md` and `groq.txt` - that cannot be accounted for anywhere and are flagged rather than called fabricated. The browser models, given links first and archives second, produced no answer at all and invented repository structure wherever they could not read; three API answers given the same record produced none of that.

## Routes retried and unchanged

| route | this round | what it means |
|---|---|---|
| Mistral API | **retried, still refused.** `mistral-large-latest` answered 403 `tier_not_allowed` code 1910; `mistral-medium-latest` and `ministral-14b-latest` each answered 429 `rate_limited` code 1300 in under half a second. Four attempts, all after the round-3 rate-limit window had moved. | An account-level rate limit plus a tier wall, not a transient window. No Mistral API answer exists in any round. |
| Groq | not retried. | Hard 8,000 tokens-per-minute ceiling; it cannot take the record at any bundle size. Unchanged from round 3. |
| Gemini API | not retried. | 403, free tier unavailable for that project without billing. Unchanged from round 3. |
| Cerebras | not retried. | 402 `payment_required_error`; the account's free tier is not active. Unchanged from round 3. |
| OpenRouter | not retried. | 402 insufficient credits, no purchase ever made. Unchanged from round 3. |
| Z.ai | not retried. | 429 insufficient balance. Unchanged from round 3. |
| GitHub Models | not retried. | The host is intercepted on this sandbox's egress: HTTP 200, `text/plain`, body `OK` to every request including one with no token. Route untestable from here. Unchanged from round 3. |

No fresh call was made on the five not-retried routes, so no fresh timestamp is claimed for them; their last recorded outcome is round 3's.

## What the bundle was

The full concatenation of both repositories is **1,677,477 bytes**: 104 text files, each preceded by `===== <filename> =====`, with the five PNGs listed by name and size only. That is roughly 470,000 to 560,000 tokens depending on the tokenizer, which exceeds the context window of every route available tonight, so it was never sent whole. Two honest tiers were built from it, and each file's header names the tier it received and every file that was left out:

- **bundle_cf** - 414,532 bytes, 34 of 109 files. The whole record (`RACE.md`, 305,701 bytes, verbatim), every review file, the brief, and every test and tool script. Dropped: the four largest earlier-model consultation transcripts in `evidence/`, and the 70 plan and round-answer files.
- **bundle_nv** - 357,685 bytes, 12 of 109 files. `RACE.md` verbatim, the review files, the brief and `tests-check.py`. Dropped: everything else, for the same reason - earlier models' plans are not the record, and they are the least load-bearing material in the tree.

Nothing was summarised, excerpted or paraphrased at any tier. What a model did not receive is named in its header, file by file.

## Files this round

| file | bytes |
|---|---|
| `plans-ins-round4-cloudflare-gpt-oss-120b.md` | 12,723 |
| `plans-ins-round4-nvidia-nemotron-3.5-lightning-30b-a3b.md` | 6,676 |
| `plans-ins-round4-nvidia-qwen4-35b-a3b.md` | 19,434 |
| `plans-ins-round4-browser-outcomes.md` | 1,289 |
| `plans-ins-round4-README.md` | this file |

## For the next round

- Do not spend a browser site on a repository again. A site that cannot take a file and cannot be pasted the record cannot answer from it, and four rounds of invented repository structure are the proof.
- The two NVIDIA models answered in 8.3 s and 74.5 s once reasoning was disabled through `chat_template_kwargs`. Leaving reasoning on burned the entire output budget on reasoning tokens and returned an empty content field twice.
- Workers AI needs its output cap kept near 4,096 tokens: 8,192 tokens of output did not return inside a 112 s client ceiling, while 4,096 returned in 59.7 s and 2,636 returned in 67.6 s. The input side is not the constraint - 114,061 input tokens went through.
