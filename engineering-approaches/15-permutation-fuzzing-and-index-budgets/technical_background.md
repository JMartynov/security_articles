# Technical Background — E15: Permutation Fuzzing and Index Budgets

Verified anchors `as of 2026-12-10`. The "500x" in the working title is a *planned* permutation count for the lab; it is not a verified property of the repository and must be labelled as the article's own parameterization.

## 1. Package Versions

- `mcp-fingerprints==1.4.34` — canonicalizer and matcher invariant suites.

## 2. Canonicalizer Invariants — `tests/test_live_canonicalizer_snapshot_invariants.py`

- `test_canonical_hash_determinism` — same logical input yields the same canonical hash.
- `test_pure_structural_domain_isolation` — structural domain separated from other domains in the hash.
- `test_two_tier_cache_coherency` — two-tier cache returns coherent results across tiers.
- `test_ephemeral_db_engine_fallbacks` — engine fallback behaviour under ephemeral databases.
- `test_snapshot_compilation` — snapshot compilation output stability.

## 3. Matcher / Search Invariants — `tests/test_live_matcher_search_invariants.py`

- `test_layer_1_exact_cryptographic_matching` — exact hash layer.
- `test_layer_2_topology_jaccard_distance` — topology similarity layer.
- `test_layer_3_composite_capability_matching` — composite capability layer.
- `test_semantic_search_fallback` — fallback path when deterministic layers miss.
- `test_index_scalability` — the only verified anchor for index-performance behaviour.

## 4. Design Points Supported by the Anchors

- The suite is layered (`layer_1` through `layer_3`): determinism must hold at each layer, not only at the top.
- Cache assertions (`test_two_tier_cache_coherency`) mean permutation runs must account for warm vs cold caches when timing.
- `test_index_scalability` is the natural home for a latency budget, but its current thresholds are **not** part of the verified anchor set.

## 5. Gaps to Verify Before Drafting

- Current runtime of `test_live_canonicalizer_snapshot_invariants.py` and `test_live_matcher_search_invariants.py` (`as of 2026-12-10`).
- Whether existing tests already permute inputs, and at what cardinality.
- Corpus size and thresholds used by `test_index_scalability`.
- Whether `test_semantic_search_fallback` depends on embeddings or a deterministic fallback.
- The correct, measured basis for any latency budget; no budget number may be asserted without a lab run.
