# Lab — E15: Permutation Fuzzing and Index Budgets

Planned laboratory. No scripts or observed outputs exist yet.

## Reproduction Commands (planned)

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -e /path/to/mcp-fingerprints==1.4.34 pytest duckdb

python lab/permutation_fuzz.py --fixtures lab/fixtures --permutations 500 --seed 1337
python lab/index_budget.py --config lab/config.json --out lab/out/latency.json
pytest -q tests/test_live_canonicalizer_snapshot_invariants.py \
         tests/test_live_matcher_search_invariants.py
```

## Script Plan

- `lab/fixtures/` — tool-set fixtures with deliberately reorderable keys, tool lists, and nested schemas.
- `lab/permutation_fuzz.py` — generates seeded permutations, hashes each through the canonicalizer, asserts a single distinct digest, and repeats with cold/warm caches and an ephemeral engine.
- `lab/index_budget.py` — builds corpora at configured sizes, measures p50/p95 per layer plus the semantic fallback, and compares against `lab/budget.json`.
- `lab/config.json` / `lab/budget.json` — corpus sizes, seeds, and the explicit latency budget.
- `lab/observed_outputs.md` — digest sets, latency distributions, and any order-dependence failure transcripts with permutation indices.

## Ground Rules

- Every run records seed, permutation count, corpus size, and an `as of 2026-12-10` timestamp.
- Budgets are declared before measurement; results are reported as-is, including misses.
