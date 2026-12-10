# Technical Background — Article E16

- **Article ID:** `E16`
- **Baseline:** `mcp-fingerprints==1.4.34`, `mcp-vulnerabilities==1.7.79`
- **Verified:** `as of 2026-12-10`
- **Rule:** every claim below is anchored to a path + symbol. Anything not listed here must be re-verified before it appears in prose.

---

## 1. Verified Source Anchors

| Repo | Version | Path | Symbol / Trigger | What it proves |
|:---|:---|:---|:---|:---|
| `JMartynov/mcp-fingerprints` | `1.4.34` | `.github/workflows/daily_sync.yml` | `on.schedule.cron: '0 4 * * *'`, `on.workflow_dispatch` | Upstream refresh runs nightly at 04:00 UTC and supports manual dispatch |
| `JMartynov/mcp-vulnerabilities` | `1.7.79` | `.github/workflows/cross_repo_sync.yml` | `on.schedule.cron: "0 5 * * *"`, `on.repository_dispatch.types: [upstream_fingerprints_updated]`, `on.workflow_dispatch` | Downstream sync both polls (05:00 UTC) and subscribes to an explicit hand-off event |
| `JMartynov/mcp-vulnerabilities` | `1.7.79` | `.github/workflows/daily_sync.yml` | scheduled dataset refresh | A second, independent downstream cadence exists alongside the cross-repo sync |
| `JMartynov/mcp-vulnerabilities` | `1.7.79` | `src/mcp_vulnerabilities/delta_detector.py` | `DeltaDetector._hash_affected_ranges`, `DeltaDetector._hash_severities`, `DeltaDetector.evaluate_deltas` | Delta decisions are made by hashing *substantive* fields, not run timestamps |

## 2. The Scheduling Shape

Two distinct coordination mechanisms are present, and the article's argument depends on distinguishing them:

1. **Polling** — the `0 4 * * *` upstream cron and the `0 5 * * *` downstream cron. A one-hour stagger reduces but does not remove the overlap window, because workflow duration is not bounded by the expression.
2. **Hand-off** — `repository_dispatch` with `types: [upstream_fingerprints_updated]`. This is the part that makes ordering explicit: the downstream job can be triggered by *completion of the upstream job*, not by a clock.
3. **Manual** — `workflow_dispatch` on both sides, which is where retries and ad-hoc reruns enter the picture and reorder history.

## 3. Delta Hashing Mechanics (as documented in source)

`DeltaDetector` separates two questions that are usually conflated:

- `_hash_affected_ranges` — a stable digest over the set of affected version ranges. Range text/format churn that does not change the affected set should not move this hash.
- `_hash_severities` — a stable digest over severity assignments.
- `evaluate_deltas` — the decision surface that compares prior vs. current digests and yields whether a substantive change exists.

Consequence for the article: a nightly run that only refreshes timestamps or ordering is a *no-op* from the consumer's perspective, and a release gated on such a run is noise.

## 4. Metrics To Capture (do not publish until measured)

| Metric | How to obtain | Status |
|:---|:---|:---|
| Number of workflows and their cron expressions | `yq '.on'` over `.github/workflows/*.yml` | `pending capture` |
| Overlap window between upstream end and downstream start | Compare run durations from `gh run list --json` | `pending capture` |
| Fraction of runs with unchanged delta digest | Repeat `evaluate_deltas` over consecutive captured snapshots | `pending capture` |
| Time-to-release after a substantive change, event vs. cron path | `gh run list --json createdAt,conclusion` | `pending capture` |

## 5. Explicitly Not Claimed
- That the stagger alone eliminates races. It does not; the hand-off event is what does.
- That `evaluate_deltas` covers every field a consumer might care about. Its scope is affected ranges and severities; consumers depending on other fields need their own gate.
- Any absolute runtime, cost, or run-count figure prior to capture in `lab/`.

## 6. Re-Verification Checklist (before drafting)
1. `git -C mcp-fingerprints show v1.4.34:.github/workflows/daily_sync.yml`
2. `git -C mcp-vulnerabilities show v1.7.79:.github/workflows/cross_repo_sync.yml`
3. `git -C mcp-vulnerabilities show v1.7.79:src/mcp_vulnerabilities/delta_detector.py`
4. Confirm `DeltaDetector` method names still match this document (they are the load-bearing detail).
