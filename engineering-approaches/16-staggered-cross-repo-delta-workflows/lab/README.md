# Lab — Article E16: Staggered Cross-Repo Delta Workflows

Reproduction scripts for the two-repo race and the delta gate. Nothing here publishes or mutates remote state except where explicitly marked.

- **Baseline:** `mcp-fingerprints==1.4.34`, `mcp-vulnerabilities==1.7.79` (`as of 2026-12-10`)
- **Output contract:** every script writes raw stdout to `lab/out/<step>.txt`; those files feed `scenario_report.md` §4 verbatim.

---

## Scripts

### `01-inventory-triggers.sh`
Prints the `on:` block of every workflow in both repos using `yq`. Read-only.
- Reads: `mcp-fingerprints/.github/workflows/daily_sync.yml`, `mcp-vulnerabilities/.github/workflows/cross_repo_sync.yml`, `mcp-vulnerabilities/.github/workflows/daily_sync.yml`
- Proves: the literal cron strings and the presence of `repository_dispatch` / `workflow_dispatch`.

### `02-grep-handoff.sh`
Locates the publisher and listener of `upstream_fingerprints_updated`. Read-only.
- Fails loudly if either side is missing — that absence invalidates the article's mechanism claim.

### `03-verify-delta-gate.py`
Exercises `DeltaDetector` offline.
- Builds four payloads: (a) reordered keys only, (b) timestamp-only change, (c) one affected range changed, (d) one severity changed.
- Prints `_hash_affected_ranges`, `_hash_severities`, and the `evaluate_deltas` verdict for each.
- Confirms the method signatures first via `inspect.signature`, then aborts if they drifted from `technical_background.md`.

### `04-run-latency-sample.sh`
Pulls historical runs via `gh run list --json` for `schedule` and `repository_dispatch` events. Read-only against the API.
- Requires an authenticated `gh`; does not trigger workflows.
- Normalizes `createdAt`/`updatedAt` to seconds and prints a two-column sample — never a computed average, so the raw data survives review.

### `05-optional-dispatch-dryrun.sh` (manual, opt-in)
Triggers `workflow_dispatch` on a fork to observe end-to-end hand-off. Explicitly requires the operator to set `CONFIRM_DISPATCH=yes`; refuses to run against the upstream org.

## Conventions

- All scripts are idempotent and safe to re-run.
- No script writes outside `lab/out/`.
- Timings are captured raw; any arithmetic belongs in the article text with the source block cited.
