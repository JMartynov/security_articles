# Plan — Article E16: Staggered Cross-Repo Workflows Gated by Substantive Security Delta Hashes

- **Article ID:** `E16`
- **Track & Directory:** `engineering-approaches/16-staggered-cross-repo-delta-workflows/`
- **Target Audience:** `P4: DevSecOps / CI-CD Pipeline Architect` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Target Length:** `~2,000 words`
- **Target Platforms:** `Substack` (primary), `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `JMartynov/mcp-fingerprints` `v1.4.34` (`.github/workflows/daily_sync.yml`); `JMartynov/mcp-vulnerabilities` `v1.7.79` (`.github/workflows/cross_repo_sync.yml`, `.github/workflows/daily_sync.yml`, `src/mcp_vulnerabilities/delta_detector.py`)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P4: DevSecOps / CI-CD Pipeline Architect` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Kind of People & Stack:** Platform/release engineers who own GitHub Actions workflows across several repos plus the tag-and-release policy for internal security tooling. Their hands are on `on.schedule` cron matrices, `workflow_dispatch`, `repository_dispatch`, artifact promotion, and `gh release create`.
- **Working Scenario:** A fingerprint dataset repo refreshes nightly. A downstream vulnerability repo must consume that dataset, enrich it, and publish its own artifacts. Each repo runs its own cron. Nobody owns the ordering between the two schedules.
- **Active Task / Goal:** Ship the downstream dataset rebuild this week without publishing a release for every upstream timestamp change, and without the two schedules interleaving.
- **Current Workflow & Day-to-Day Progress:** Both repos run nightly at fixed hours. The downstream job occasionally reads a half-written upstream artifact. The release feed accumulates no-op versions that downstream consumers must diff by hand before trusting them.
- **Pain Points & Core Blind Spot:** Cron ordering is treated as a contract (`04:00` happens before `05:00`, so we are safe), and "a new run happened" is treated as "new content exists". Neither holds: retries reorder runs, and most runs produce semantically identical payloads.
- **How This Article Resolves It:** A staggered schedule plus an explicit hand-off event (`upstream_fingerprints_updated`), and a `DeltaDetector` that hashes only substantive fields (`_hash_affected_ranges`, `_hash_severities`, `evaluate_deltas`) so publication is gated on a real security delta instead of on a wall-clock tick.
- **Concrete Before → After:**
  - **Before:** Downstream release cadence is dictated by an upstream cron expression; no-op releases pollute the feed; retries can read partial upstream state.
  - **After:** Downstream rebuilds are event-driven from a *completed* upstream run, and a release exists only when a substantive delta hash changes.

---

## 1. Core Idea & Value for Readers
Two transferable patterns: replace implied cron ordering with an explicit hand-off event, and gate publication on a hash of substantive semantics rather than on run identity. Any multi-repo pipeline that publishes derived artifacts — SBOMs, vulnerability feeds, model cards, threat-intel bundles — inherits the same two failure modes.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)
> "Consider a platform team that wires two nightly jobs together and calls it a pipeline: the fingerprint repo syncs at 04:00, the vulnerability repo at 05:00. It works for eleven months. Then one retry pushes the first job past 05:00, and the second job cheerfully enriches yesterday's data."
- **Framing Check:** Written as an explicit hypothetical ("Consider a platform team…"). Must NOT be rewritten into invented first-person history ("I once saw…"). Every concrete number in the article must be traceable to a verified anchor in `technical_background.md` or to output captured in `lab/`.

## 3. Section-by-Section Outline
1. The failure mode: cron expressions used as an implicit cross-repo contract.
2. Why "new run" is not "new content" — timestamp churn, retries, and release fatigue.
3. The fix, part 1: staggered schedule plus explicit hand-off event.
4. The fix, part 2: semantic delta hashing over affected ranges and severities.
5. Trade-offs: hash stability vs. sensitivity, intentional reprocessing, suppressed no-op releases.
6. Verification: proving the gate fires when it should — and stays shut when it should.
7. Takeaways / Monday-morning checklist.

## 4. Multi-Platform Formatting Pre-Check
- **Substack (primary):** Subtitle `<= 255` chars; no GFM pipe tables (use bullets or fenced blocks); avoid nested `<a><code>…</code></a>`; re-check code-block indentation after paste.
- **Medium:** no pipe tables, no nested `<ul>`/`<ol>`, run `scripts/publish/render_medium.py` before pasting.
- **Dev.to:** title `<= 128` chars; max 4 lowercase alphanumeric tags (`^[a-z0-9]+$`).
- **HN / Reddit:** HN title `<= 80` chars; Reddit supports GFM tables and fenced code.
- **Social:** LinkedIn `<= 3,000` chars; X `<= 280` chars per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference
- **Source / Promoted Repos (`<= 3` mentions max):** `JMartynov/mcp-fingerprints`, `JMartynov/mcp-vulnerabilities`
- **External References:** GitHub Actions `schedule`, `workflow_dispatch`, and `repository_dispatch` event documentation; `jq`/`yq` for workflow inspection.

## 6. Local Files in This Article Folder
- `plan.md` — This editorial plan.
- `technical_background.md` — Verified dossier: workflow triggers, delta-hash symbols.
- `scenario_report.md` — Capture procedure and raw outputs for the two-repo race.
- `lab/` — Trigger-inspection and delta-gate verification scripts.
- `img/` — Sequence and decision diagrams (`.png` + `.svg`).
- `publishing.md` — Substack-primary metadata and pre-publication checklist.
