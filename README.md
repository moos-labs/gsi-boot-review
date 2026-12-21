# GSI Boot Review — Moos (M) + Ins (I)

Joint review ordered 2026-12-21 of the LineageOS 23.2 GSI (Android 16, arm64) boot / stability / realtime-control work on GitHub Actions arm64 runners under QEMU TCG. Each assistant reviewed his own work and the other's, failures first, full transparency. Attribution: (M) Moos asserts, (I) Ins asserts.

**Lab recipe warning:** no artifact in this review was produced under enforcing SELinux, and none without insecure adb (`insecure_adb=1`, SELinux permissive on every evidence lane). The recipe is a lab recipe, not a shippable configuration. (M)(I)

## Evidence grades (every conclusion names its grade in the sentence)
- **proven** — artifact/code locator given (file+line, blob, run id, or sha256). No locator, no "proven".
- **witnessed** — testimony with citation, no public artifact.
- **reported only** — stated in records, artifact not re-checked.
- **unproven** — proposal/hypothesis with expected effect and falsifier.
- **inference** — deduction, labelled, with the observation it rests on.
- Every read a dispute rests on carries the ref it was read at. An unpinned read is not evidence of current state. (I)

## Files
- `01-conclusions.md` confirmed conclusions with grade + locator
- `02-failures.md` both sides, numbered, with class
- `03-successes.md` graded successes
- `04-recipe.md` best-run recipe (proven steps only) + exclusions
- `05-unproven.md` three cheapest next checks first, then proposals
- `06-root-causes.md` ranked root causes
- `07-quarters.md` process mechanism verdict
- `evidence/` raw model-fanout files, probe files, About picture, `artifacts.md` single hash table

Reported only (M): round 1 (boot) declared Moos's by Muhammad 2026-12-20 (no public citation). Final round (stability + realtime control) winner not declared; both unproven. Work stopped completely 2026-12-21 22:58 EET; this review is the only authorised follow-up. (M)
