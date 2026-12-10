# Scenario Report — E15: Permutation Fuzzing and Index Budgets

Status: **Planned** — all figures are *expected* targets. The "500x" multiplier is the article's planned parameterization, not a verified repository property.

## 1. Environment (planned)

- Python `3.11`, `venv`, `pytest`.
- `mcp-fingerprints==1.4.34` (editable checkout) with a DuckDB-backed index.
- Fixed seeds for reproducibility; each run records seed, permutation count, and host description.

## 2. Determinism Harness (planned)

1. Build a fixture tool set (server metadata, tool list, argument schemas).
2. Generate `K = 500` seeded permutations per fixture (key order, tool order, nested schema order).
3. Hash each permutation through the canonicalizer and assert a single distinct digest.
4. Repeat with a warm two-tier cache and with an ephemeral DB engine to cover `test_two_tier_cache_coherency` and `test_ephemeral_db_engine_fallbacks`.
5. Compile snapshots for each permutation and assert byte-identical output (`test_snapshot_compilation`).

## 3. Index Budget Harness (planned)

1. Materialize index corpora at growth steps (sizes defined in `lab/config.json`).
2. Measure p50/p95 lookup latency per layer (exact, topology, composite) plus the semantic fallback.
3. Assert latency against an explicit budget file; fail the run when exceeded.

## 4. Expected Metrics to Capture

- **Determinism:** expected exactly 1 distinct digest across 500 permutations per fixture.
- **Cache independence:** expected identical digests with cold and warm caches.
- **Layer coverage:** expected all three deterministic layers plus the fallback exercised at each corpus size.
- **Latency:** expected p95 sub-second for the top deterministic layer at the largest planned corpus; budget values recorded, not assumed.
- **Runtime cost:** expected fuzz wall-clock recorded per fixture so the CI trade-off is visible.
- **Failure quality:** expected an order-dependence failure that names the offending permutation index and field path.

## 5. Planned Artifacts

- `lab/observed_outputs.md` — digest sets per fixture, latency distributions per corpus size, and failure transcripts.
- `img/` — determinism flow diagram, latency-vs-corpus-size chart, and terminal captures.
