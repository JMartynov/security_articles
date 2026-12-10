# Lab — Article #E08

**Status:** `Planned` — scripts are specified but not yet written.
**Goal:** Prove hash stability under serialisation permutation, measure index selectivity, and characterise the three-layer cascade's cost and layer distribution.

No network access is required; all experiments run against a local catalog snapshot or directory.

---

## 1. Layout

```text
lab/
├── README.md                       # this file
├── fixtures/
│   ├── toolset_variants.json       # same toolset, 6–8 serialisation permutations (A1–A8)
│   └── query_workload.json         # 300 labelled queries: exact / near / unknown
├── run_canonicalization_checks.py  # Experiment A
├── run_index_selectivity.py        # Experiment B
├── run_cascade_benchmark.py        # Experiment C
└── observed_outputs.md             # raw command output + timings (append-only)
```

---

## 2. Prerequisites

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e /path/to/mcp-fingerprints
git -C /path/to/mcp-fingerprints rev-parse --short HEAD   # record this in observed_outputs.md
```

---

## 3. Reproduction Commands

```bash
# Report catalog size from the accessors — never estimate it
python - <<'PY'
from mcp_fingerprints.matcher import FingerprintMatcher
m = FingerprintMatcher()
m.load_from_directory("/tmp/e08/catalog")
print("packages", m.total_packages)
print("signatures", m.total_version_signatures)
PY

# Experiment A — permutation equivalence + negative control
python lab/run_canonicalization_checks.py --variants lab/fixtures/toolset_variants.json

# Experiment B — index selectivity, swept by query breadth
python lab/run_index_selectivity.py --catalog /tmp/e08/catalog --tools-per-query 1 3 10

# Experiment C — cascade layer distribution and latency
python lab/run_cascade_benchmark.py --workload lab/fixtures/query_workload.json --repeat 5
```

---

## 4. Experiment `A` — Canonicalisation

For each variant in `toolset_variants.json`:

1. `canonicalize_json(variant)` → canonical string
2. `compute_sha256(...)` → digest
3. `compute_toolset_canonical_hash(...)` → toolset digest

Assert `A1`–`A6` digests are byte-identical. Record `A7` (numeric) and `A8` (Unicode escape) outcomes as observations — divergence is a documented limitation to publish, not a bug to hide.

**Negative control (mandatory):** mutate one tool's `description` and one tool's `name`; each mutation must change the digest. Without this, permutation invariance is meaningless.

Also exercise `extract_tool_signature` directly to record which fields survive the reduction, and `build_version_fingerprint` to show the package/version binding shape.

---

## 5. Experiment `B` — Selectivity

For each query: call `get_candidate_packages_for_tools(...)` and record `len(...)`, whether the ground-truth package is present, and the same for `lookup` (hit path) and a random digest (miss path).

Sweep `tools-per-query ∈ {1, 3, 10}`. Report median / p95 / max candidates and `selectivity = candidates / total_packages`. Report `lookup` miss latency so the fast-path claim is grounded.

Also exercise `find_package_by_hint_or_alias` with a package name, an alias, and a non-existent hint, and record the precedence behaviour observed.

---

## 6. Experiment `C` — Cascade

Workload: 100 exact / 100 near-miss (one tool renamed) / 100 unknown synthetic.

Record per query: resolution layer (`1`–`3` or none), candidates scored, latency in ns via `perf_counter_ns`, and correctness against the label. Aggregate to layer distribution and median/p95 latency over `5` repetitions.

**Do not** report a speedup versus a full scan unless the scan is implemented and measured in the same harness.

---

## 7. Output & Pass Criteria

Append runs to `observed_outputs.md` in the format from `scenario_report.md` §7, including host, date, and commit.

| Check | Pass condition |
|---|---|
| `A1`–`A6` identical digests | `True` |
| `A7`/`A8` | Recorded, whatever the outcome |
| Negative control (rename / re-describe) | Digest changes for both |
| `contains_truth` across all queries | `100%` |
| `selectivity` | Reported; small relative to catalog |
| `lookup` hit latency | Reported median/p95 |
| Layer distribution | Reported; sum equals 300 |
| Latency | Reported median/p95, `>= 5` repetitions |
| Speedup claim | Only if baseline measured |
