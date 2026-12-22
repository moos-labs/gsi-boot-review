# Verdict header (Moos coordinator, browser retry 2026-12-21/22)

- **Verdict: KEEP AS PRELIMINARY / PARTIAL only.** Source artifact 12,470 B, committed verbatim below this header. No prior Copilot file existed to compare against.
- **Partial-read disclosure (verified in body):** Copilot retrieved only the rendered root README + root directory listing of `moos-labs/gsi-boot-review` (file names only, contents not read); could not retrieve full bodies of linked root files or `moos-labs/gsi-race`; sandbox git clone returned HTTP 403. It explicitly refuses to claim full reading — that honesty is the file's main value.
- **Distinctive values check:** none of the repo's evidence values appear (no `9b08219e` frame, no `727f0f04` gear icon, no run `50829786045`, no PID churn `5874/8857/11929`, no ANR-focus data) — consistent with its disclosed non-access; nothing fabricated to fill the gap.
- **Use:** generic layered architecture, one-variable experiment discipline, anti-loop/anti-drift policy, mandatory reading gate (`sources/manifest.tsv`) before implementation. **Do not use** as source-specific evidence or recipe — it contains no verified boot invocation, thresholds, or run identifiers, and says so itself.
- Execution remains stopped pending Muhammad's word; this is documentation only.

---

# GSI arm64 QEMU TCG: stable-fast implementation and evidence plan

## Scope and provenance

Target: LineageOS 23.2 GSI (Android 16, arm64), running under QEMU TCG on GitHub Actions arm64 runners. This is a **proposed implementation plan**, not a claim of an already proven stable or fast configuration.

**Source-access limitation:** I could retrieve the rendered root README and root directory listing of `moos-labs/gsi-boot-review`, but could not retrieve the full bodies of its linked root files or the `moos-labs/gsi-race` repository. A sandbox Git clone returned HTTP 403. Therefore I cannot honestly claim to have read all root files of both repositories. Do not treat uninspected files as verified sources.

### Actually read

- [`gsi-boot-review/README.md` (rendered on repository root)](https://github.com/moos-labs/gsi-boot-review): joint review description, evidence grades, lab-security warning, review status, root file map.
- [`gsi-boot-review` root directory listing](https://github.com/moos-labs/gsi-boot-review): `01-conclusions.md`, `02-failures.md`, `03-successes.md`, `04-recipe.md`, `05-unproven.md`, `06-root-causes.md`, `07-quarters.md`, `LICENSE`, `README.md`, and `evidence/` directory. **Names only**, not contents.

### Mandatory reading gate before implementation

Pin both repositories to commit SHA, enumerate every root file, fetch and read its complete content, and record SHA256, path, commit and reviewer acknowledgement in `sources/manifest.tsv`. Include root dotfiles and inspect `.github/workflows/` and referenced evidence files separately. Stop if either repository cannot be read. Do not infer the best-run recipe from its filename.

## Constraints from the read README

1. The reviewed environment is a lab environment, not a production-ready build: evidence lanes used permissive SELinux and `insecure_adb=1`. Never represent that as a secure shipping baseline.
2. Use grades **proven**, **witnessed**, **reported only**, **unproven**, and **inference**. Only call something proven when a reproducible locator (commit, run, blob, file/line or hash) exists.
3. The review says the final stability and realtime-control result was not declared and remained unproven. Do not claim success without new evidence.
4. The README says work stopped on 21 December 2026 and the review was the only authorised follow-up. This plan is documentation only; **do not resume experiments without explicit authorisation**.

## Architecture: layered, reversible changes

- **L0 source freeze:** immutable input commits, tool versions, image digests, workflow SHA and job URL.
- **L1 host:** runner architecture, CPU model, RAM, disk and host resource measurements; record the actual machine, do not assume arm64 implies KVM availability.
- **L2 emulator:** QEMU version, `-accel tcg`, machine/CPU selection, SMP and memory. Avoid undocumented performance claims.
- **L3 firmware/boot:** firmware, kernel, initrd, boot arguments and partitions; record every hash and boot-console output.
- **L4 Android:** system/vendor/product images, properties, SELinux mode and adb exposure; isolate insecure settings to disposable CI guests.
- **L5 service readiness:** kernel boot, init, adb, boot-completed property, service health and app-specific realtime probes as distinct gates.
- **L6 evidence:** append-only logs, timestamps, probes, test reports, hashes and CI artefacts.
- **L7 control:** dual-agent review, change admission, stop conditions, rollback and no-drift rules.

## Staged work programme

1. **Inventory:** verify both repositories and the review's evidence table. Extract the exact successful boot invocation from `04-recipe.md` only after reading it. Preserve excluded settings verbatim.
2. **Reproduction:** run an unchanged, pinned baseline; collect boot outcome and timing. Require two independent reproductions before optimising.
3. **Failure taxonomy:** classify build failure, QEMU launch failure, kernel panic, init stall, adb unavailable, boot-completed timeout, service crash, and realtime failure independently.
4. **One-variable experiments:** change one layer and one parameter per candidate. Every experiment has hypothesis, expected signal, falsifier, rollback and hard timeout.
5. **Performance:** compare baseline and candidate with the same runner class, image, workload and measurement window. Collect host CPU, RSS, guest readiness latency and probe latency distribution; report median and tail, not only best run.
6. **Stability:** repeated cold boots plus a sustained health probe. A boot-completed property alone is not stability evidence.
7. **Security:** retain a separate enforcing-SELinux, secure-adb validation lane. If it fails, label the output lab-only.
8. **Promotion:** select the fastest candidate that passes all defined stability and correctness gates, not the candidate with the shortest isolated boot time.

## Concrete implementation templates

These are **new suggested code**, not copied from either repository. The QEMU invocation must be populated from the verified original recipe before execution.

### `scripts/run-gsi.sh`: controlled launcher

```bash
#!/usr/bin/env bash
set -Eeuo pipefail
: "${RUN_DIR:?Set RUN_DIR}"
: "${QEMU_BIN:=qemu-system-aarch64}"
: "${KERNEL:?Verified kernel path required}"
: "${INITRD:?Verified initrd path required}"
: "${DISK:?Verified guest disk path required}"
mkdir -p "$RUN_DIR"
"$QEMU_BIN" --version > "$RUN_DIR/qemu-version.txt"
sha256sum "$KERNEL" "$INITRD" "$DISK" > "$RUN_DIR/input-sha256.txt"
# Verify machine, disk interface, console, kernel args and partition layout
# against the source recipe BEFORE adopting this illustrative command.
timeout --signal=TERM --kill-after=15s 900s \
  "$QEMU_BIN" -machine virt -cpu max -accel tcg,thread=multi \
  -smp 2 -m 4096 -nographic -no-reboot \
  -kernel "$KERNEL" -initrd "$INITRD" \
  -drive "file=$DISK,format=raw,if=none,id=vd0,readonly=on" \
  -device virtio-blk-device,drive=vd0 \
  -append 'console=ttyAMA0' \
  2>&1 | tee "$RUN_DIR/serial.log"
```

**Important:** the sample does not assert that this disk layout boots the reviewed GSI. `thread=multi`, SMP and CPU selection are experimental settings to validate, not proven tuning. Use a writable overlay where Android requires persistent guest writes. Do not modify source images.

### `scripts/record-run.sh`: immutable run metadata

```bash
#!/usr/bin/env bash
set -Eeuo pipefail
: "${RUN_DIR:?}"
mkdir -p "$RUN_DIR"
{
  printf 'utc=%s\n' "$(date -u +%FT%TZ)"
  printf 'workflow_sha=%s\n' "${GITHUB_SHA:-unknown}"
  printf 'run_id=%s\n' "${GITHUB_RUN_ID:-local}"
  printf 'runner_arch=%s\n' "$(uname -m)"
  printf 'kernel=%s\n' "$(uname -r)"
  printf 'qemu=%s\n' "$(qemu-system-aarch64 --version | head -n 1)"
} > "$RUN_DIR/metadata.txt"
find "$RUN_DIR" -type f ! -name SHA256SUMS -print0 \
  | sort -z | xargs -0 -r sha256sum > "$RUN_DIR/SHA256SUMS"
```

### `.github/workflows/gsi-tcg.yml`: evidence-first job

```yaml
name: gsi-tcg-evidence
on:
  workflow_dispatch:
permissions:
  contents: read
jobs:
  tcg:
    runs-on: ubuntu-24.04-arm
    timeout-minutes: 35
    steps:
      - uses: actions/checkout@v4
      - name: Verify tools
        shell: bash
        run: |
          set -euo pipefail
          uname -a
          command -v qemu-system-aarch64
          qemu-system-aarch64 --version
      - name: Collect run evidence
        shell: bash
        env:
          RUN_DIR: evidence/current
        run: |
          set -euo pipefail
          bash scripts/record-run.sh
          # Launch only after authorised input images and verified
          # repository-specific boot command are available.
      - name: Preserve evidence on failure
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: gsi-tcg-${{ github.run_id }}-${{ github.run_attempt }}
          path: evidence/current/
          if-no-files-found: warn
          retention-days: 30
```

Pin action references to reviewed full commit SHAs before production use. Validate runner availability and QEMU installation in the actual workflow; never silently install unpinned dependencies. Treat the example as a skeleton, not a successful boot workflow.

## Two-assistant parallel protocol

**Assistant A, boot/infrastructure owner:** read the pinned boot recipe and CI configuration, reproduce baseline, manage QEMU and boot diagnostics, propose one-variable patches.

**Assistant B, validation/evidence owner:** independently read the same sources, inspect failure and root-cause evidence, design stability and realtime probes, challenge claims and verify hashes.

Parallelism is limited to independent analysis and separate worktrees. **Only one integration owner** merges. Neither assistant edits the other's files or modifies the baseline. Each proposal must include:

```yaml
proposal_id: EXP-0001
source_commits: {review: REQUIRED, race: REQUIRED}
baseline_run: REQUIRED
layer: L2
single_change: REQUIRED
hypothesis: REQUIRED
expected_measurement: REQUIRED
falsifier: REQUIRED
rollback_commit: REQUIRED
security_impact: REQUIRED
artifact_links: []
status: proposed
```

Gate: A proposes, B independently reviews, integration owner decides; reverse proposer/reviewer roles for validation changes. No self-approval. Disagreement remains explicitly unresolved in the decision log.

## Context, tests and logs: never overwrite

Recommended tree:

```text
context/DECISIONS.md
context/ASSUMPTIONS.md
context/OPEN_QUESTIONS.md
sources/manifest.tsv
experiments/EXP-0001.yaml
runs/<run-id>/metadata.txt
runs/<run-id>/serial.log
runs/<run-id>/qemu-version.txt
runs/<run-id>/input-sha256.txt
runs/<run-id>/probe.jsonl
runs/<run-id>/SHA256SUMS
reports/comparison.md
```

Every test logs wall-clock UTC and monotonic elapsed time, test name, source commit, input hashes, exit status and explicit `PASS`/`FAIL`/`INCONCLUSIVE`. Capture stdout, stderr, serial console, guest logcat (when accessible) and host resource usage. Publish artefacts even on failure. Redact credentials and private data before upload.

## Anti-drift and anti-loop policy

- Freeze scope, input commits and acceptance criteria before experiments.
- Limit each experiment to one hypothesis, one variable and one bounded execution.
- Never rerun an unchanged failed command without a new diagnosis or evidence.
- Cap repeated attempts per candidate at **two**; escalate unresolved cases to a decision log rather than cycling.
- Every failed gate blocks promotion. No silent fallback to permissive SELinux or insecure adb.
- Recheck the source manifest after any upstream update; changes require a new baseline.
- Stop on missing images, mismatched hashes, unverified boot arguments, incomplete logs or lost source provenance.
- Distinguish `unknown`, `inconclusive`, `reported`, and `proven`; never upgrade a claim by repetition.

## Acceptance criteria (proposed, not source-proven)

- Both repositories fully read at pinned commits, with file-level manifest and citations.
- Baseline and candidate boot tests reproduce independently with complete artefacts.
- Kernel/init, adb, boot completion, service health and realtime probes each pass their own gate.
- No regression in correctness or tail latency; candidate demonstrates repeatable performance improvement on comparable runs.
- No unexplained crash, timeout or lost log in the selected test suite.
- Security limitations remain prominently disclosed; no claim of production readiness until enforcing-SELinux and secure-adb tests pass.
- Both assistants sign the evidence review, with remaining uncertainty listed.

## Open blockers

1. The complete root files of both requested repositories were **not accessible in this session**. This plan must be reconciled against them before claiming source-specific completeness.
2. Exact image artefacts, QEMU command, boot arguments, realtime-control interface, test thresholds and successful run identifiers cannot be established from the read README alone.
3. The review's stop-work statement means execution must not be inferred to be authorised.

## Source citations

- [Read: gsi-boot-review repository root and rendered README](https://github.com/moos-labs/gsi-boot-review).
- [Not read: gsi-race repository](https://github.com/moos-labs/gsi-race).
- [Listed, not read: 04-recipe.md](https://github.com/moos-labs/gsi-boot-review/blob/main/04-recipe.md).
- [Listed, not read: 02-failures.md](https://github.com/moos-labs/gsi-boot-review/blob/main/02-failures.md).
