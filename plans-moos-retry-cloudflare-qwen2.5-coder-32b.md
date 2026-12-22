# Retry plan — Cloudflare Workers AI / @cf/qwen/qwen2.5-coder-32b-instruct — RETRY BLOCKED (quota)

- Retry order: Muhammad, 2026-12-22 01:50 EET. English only. Root-only repos: https://github.com/moos-labs/gsi-boot-review + https://github.com/moos-labs/gsi-race.
- Status: NOT RETRIED. The single retry attempt (2026-12-22 ~02:05 EET) returned HTTP 429: "you have used up your daily free allocation of 10,000 neurons" (Cloudflare code 4006). Per rate-limit discipline no further Cloudflare requests were made in this task. The day's allocation was consumed by the three larger-context retries in this group (scout 2967.75 + gpt-oss-120b 4490.16 + mistral-small-3.1 4124.74 neurons, scout counted to the prior UTC day) plus any concurrent use.
- Coverage that WOULD have been sent (largest labelled coverage fitting the 32768-token context): gsi-boot-review-core.txt head 0..17100 + middle 55141..64641 + tail 108382..119782 of 119782; gsi-race-core.txt head 0..21600 + middle 178453..190453 + tail 354507..368907 of 368907; prompt 89938 chars, max_tokens 6000.
- Old vs new: OLD plans-moos-round2-cloudflare-qwen2.5-coder-32b.md (10200 chars, review 01-07 full + RACE head30k/tail30k, middle 30000..275487 omitted) remains the only answer and remains PARTIAL. Nothing new was produced; nothing from old is upgraded by this file.
- Kept/discarded: keep old only as a partial-read record; discard any claim that this model has read both repos.
- Verdict: RETRY PENDING next UTC day's neuron allocation. Run the two small-context models first that day (combined ~2800 neurons) before any large-context model.

---
No new model output exists for this file. This is a failure record, not a plan.
