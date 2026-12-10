# Scenario Report — Article #E08

**Status:** `Planned` — no measurements have been taken yet.
**Purpose:** Define a reproducible harness proving (a) hash stability across serialisation permutations, (b) the index's selectivity, and (c) the cascade's layer-by-layer cost, so every number in `article.md` traces to an observed output.

---

## 1. Scenario Summary

Three independent experiments, each with a clean pass condition:

- **Equivalence** — the same toolset, serialised N different ways, must produce one digest.
- **Selectivity** — a query must return a small candidate set out of the whole catalog.
- **Cascade economics** — measure latency and resolution layer for a mixed workload of exact hits, near misses, and unknowns.

**Third-person framing:** the article presents these as a controlled experiment (*"Consider a catalog of N packages…"*), never as production telemetry.

---

## 2. Environment

| Component | Value |
|---|---|
| OS | macOS (arm64) or Linux x86_64 |
| Python | 3.11+ |
| Package under test | `mcp_fingerprints` (editable install) |
| Catalog | Local snapshot loaded via `load_from_snapshot` / `load_from_directory` |
| Network | Not required |

Catalog size must be reported from `total_packages` and `total_version_signatures` at a pinned commit — never estimated.

---

## 3. Experiment A — Permutation Equivalence

**Input:** one toolset with `k` tools; each tool has an `inputSchema` with nested objects and `required` arrays.

**Permutations applied (all semantically equivalent):**

| ID | Mutation |
|---|---|
| `A1` | Reverse top-level key order of each tool object |
| `A2` | Reverse nested `inputSchema.properties` order |
| `A3` | Reorder `required` array |
| `A4` | Reorder the tools list itself |
| `A5` | Insert whitespace via `indent=2` before canonicalisation |
| `A6` | Round-trip through `dict` in a different insertion order |
| `A7` | Compare `1` vs `1.0` in a numeric default **[expected to matter — RE-VERIFY]** |
| `A8` | Compare `"café"` literal vs `"caf\u00e9"` escaped **[expected to matter — RE-VERIFY]** |

**Assertion:** `A1`–`A6` produce identical digests from `compute_toolset_canonical_hash`. `A7` and `A8` are recorded as observations regardless of outcome — if they diverge, that is a documented limitation, not a test failure, and must appear in the article.

**Negative control:** adding, renaming, or re-describing a tool must change the digest. A canonicaliser that never changes its output is trivially permutation-invariant and useless.

---

## 4. Experiment B — Index Selectivity

For a query toolset drawn from the catalog:

| Metric | Definition |
|---|---|

| `candidates_returned` | `len(get_candidate_packages_for_tools(...))` |
| `catalog_size` | `total_packages` |
| `selectivity` | `candidates_returned / catalog_size` |
| `contains_truth` | whether the true package is in the candidate set (recall guard) |

**Assertion:** `contains_truth = True` for every sampled query, and `candidates_returned` is small relative to `catalog_size`. Report the distribution (median, p95, max), not a single sample — selectivity is the entire argument for replacing a scan.

Sweep: 1-tool, 3-tool, and 10-tool queries, since selectivity depends on query breadth. Also sweep `lookup` miss behaviour (random digests) to confirm misses are cheap.

---

## 5. Experiment C — Cascade Economics

Workload of 300 queries: 100 exact (hash present in catalog), 100 near (one tool renamed), 100 unknown (synthetic).

| Metric | Unit | How measured |
|---|---|---|
| Resolution layer | `1`/`2`/`3`/`none` | Instrumented cascade |
| Latency per query | µs | `time.perf_counter_ns()` around the matcher call |
| Candidates scored | count | Index instrumentation |
| Correctness | bool | Ground-truth label per query |

Report per-layer counts (the distribution across layers is the tunable the article recommends logging in production), and latency as median + p95 over ≥ 5 repetitions of the whole workload.

**Explicit non-goal:** do not benchmark against a full `O(N)` scan unless the scan is actually implemented in the harness; a claimed speedup with no measured baseline is not publishable.

---

## 6. Metrics Summary Table

| Metric | Experiment | Citable in article? |
|---|---|---|
| Digests equal across `A1`–`A6` | A | Yes, if observed |
| `A7`/`A8` divergence behaviour | A | Yes, as documented limitation |
| Digest changes on real mutation | A | Yes |
| `candidates_returned` median/p95/max | B | Yes |
| `selectivity` | B | Yes |
| `contains_truth` = 100% | B | Yes |
| Layer distribution | C | Yes |
| Latency median/p95 | C | Yes |
| Speedup vs. full scan | C | **Only if the scan was measured** |

---

## 7. Raw Output Format

```text
$ python lab/run_canonicalization_checks.py --catalog /tmp/e08/snapshot.jsonl
[meta] commit=HEAD packages=total_packages signatures=total_version_signatures
[A] A1..A6 identical=True digest=sha256:… A7_numeric_diverges=… A8_unicode_diverges=… negative_control_changed=True
[B] queries=30 candidates median=… p95=… max=… selectivity=… contains_truth=30/30 lookup_miss_us_median=…
[C] workload=300 layer1=… layer2=… layer3=… none=… latency_us_median=… p95=… candidates_scored_median=…
```

Every block records host, date, and the `mcp-fingerprints` commit.

---

## 8. What Must NOT Be Claimed

- No catalog-size figure not read from `total_packages` / `total_version_signatures` at a stated commit.
- No speedup ratio without a measured baseline in the same run.
- No claim of RFC 8785 conformance.
- No array-ordering guarantee until `canonicalize_json` has been read.
