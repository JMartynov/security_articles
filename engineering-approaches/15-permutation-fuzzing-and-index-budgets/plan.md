# Plan — Article E15: 500x Permutation Fuzzing and Sub-Second Index Budgets for Deterministic Code

- **Article ID:** `E15`
- **Track & Directory:** `engineering-approaches/15-permutation-fuzzing-and-index-budgets/`
- **Target Audience:** `P1: AI Platform / Agent Engineer` *(Secondary: `P4: DevSecOps / CI-CD Pipeline Architect`)*
- **Target Length:** `~2,100 words`
- **Target Platforms:** `Substack` (primary), `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `mcp-fingerprints` `1.4.34` -> `tests/test_live_canonicalizer_snapshot_invariants.py`, `tests/test_live_matcher_search_invariants.py`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1: AI Platform / Agent Engineer`
- **Kind of People & Stack:** Staff engineers building MCP registries and agent frameworks — canonical hashing, snapshot compilation, DuckDB-backed indexes, Jaccard topology matching, pytest invariant suites in CI.
- **Working Scenario:** Consider a platform team whose canonical hash passes a single golden-file test, then produces different digests when tool metadata arrives in a different order during a registry re-ingest.
- **Active Task / Goal:** Ship a matcher/index change this week without introducing a nondeterministic hash or blowing the lookup budget as the registry grows.
- **Current Workflow & Day-to-Day Progress:** Golden files and unit tests cover happy paths; progress stalls because ordering bugs surface intermittently in production rather than in CI.
- **Pain Points & Core Blind Spot:** Determinism is asserted, not proven — and index latency is discovered by users rather than measured against a budget.
- **How This Article Resolves It:** Permutation-based fuzzing over input orderings across all four layers (`test_canonical_hash_determinism`, `test_pure_structural_domain_isolation`, `test_two_tier_cache_coherency`, `test_ephemeral_db_engine_fallbacks`, `test_snapshot_compilation`) paired with explicit index-latency assertions (`test_index_scalability`).
- **Concrete Before -> After:**
  - **Before:** Order-dependent digests and unbudgeted search latency shipped behind a green suite.
  - **After:** A permutation fuzz run fails fast on ordering assumptions, and a scaled index benchmark fails the build when latency exceeds its budget.

## 1. Core Idea & Value for Readers

Determinism is a property, not a test case. Fuzzing permutations turns accidental order dependence into a reproducible failure, and pairing it with a latency budget prevents the fix from being "sort everything and cache forever".

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "A hash or index that passes one test case can still depend on accidental input order or slow down quietly as data grows."

- **Framing Check:** Hypothetical/third-person only; no fabricated first-person debugging narratives. Any cited regression must be linked to a real commit or issue with a verified URL.

## 3. Section-by-Section Outline

1. **The failure mode:** single-input tests and their blind spot.
2. **Why naive fixes fail:** golden files encode one ordering; sorting without invariance tests just moves the assumption.
3. **Core mechanism:** permutation harness around `test_canonical_hash_determinism`, structural domain isolation (`test_pure_structural_domain_isolation`), cache coherency (`test_two_tier_cache_coherency`), engine fallbacks (`test_ephemeral_db_engine_fallbacks`), snapshot compilation (`test_snapshot_compilation`), plus layer 1–3 matcher assertions and `test_index_scalability`.
4. **Trade-offs and edge cases:** fuzz runtime cost, seed reproducibility, cache effects skewing latency, and choosing a budget that survives CI variance.
5. **Takeaways:** a determinism + budget test template for any canonicalizer.

## 4. Multi-Platform Formatting Pre-Check

- **Substack (primary):** subtitle `<= 255` chars; no Markdown pipe tables — permutation results are bullet lists; no `<a><code>...</code></a>` links; no `language-text` fenced blocks — tag fences (`python`, `bash`).
- **Medium:** no pipe tables, no nested lists; convert via `scripts/publish/render_medium.py`.
- **Dev.to:** title `<= 128` chars; max 4 lowercase alphanumeric tags.
- **HN / Reddit:** HN title `<= 80` chars; Reddit supports fenced code.
- **LinkedIn / X:** LinkedIn `<= 3,000` chars; X `<= 280` chars per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference

- **Promoted repos (max 3 mentions each):** `JMartynov/mcp-fingerprints`, `JMartynov/mcp-vulnerabilities`
- **External:** Jaccard similarity, DuckDB, pytest parametrization, RFC 8785 (JSON Canonicalization Scheme) as a comparison point.

## 6. Local Files in This Article Folder

- `plan.md`, `technical_background.md`, `scenario_report.md`, `publishing.md`
- `lab/` — Permutation fuzz harness and index-budget benchmark plan.
- `img/` — Determinism/budget diagrams and screenshot specs.
