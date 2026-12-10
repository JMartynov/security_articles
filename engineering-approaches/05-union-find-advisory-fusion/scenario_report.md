# Scenario Report — Article #E05

**Scenario name:** `advisory-fusion-component-resolution`
**Status:** `Planned` — outline only; no metrics captured yet.
**Target repo:** `JMartynov/mcp-vulnerabilities`
**Environment:** macOS `arm64`, Python 3.12+, pinned commit SHA recorded in `lab/observed_outputs.md`.

---

## 1. Reproducible Lab Outline

### Step 1 — Clone and pin

```bash
git clone https://github.com/JMartynov/mcp-vulnerabilities
cd mcp-vulnerabilities
git rev-parse HEAD > /tmp/e05_pinned_sha.txt
```

### Step 2 — Locate a multi-feed cluster in the fixtures

Identify two or more source records that share an alias but differ in `id`, severity label, and range representation. If the repository ships fixtures for this, cite the fixture path in `observed_outputs.md`. If it does not, construct a **synthetic** input set of two to three `AdvisoryRecord`-shaped dicts and label them as synthetic in the article.

**[RE-VERIFY whether `AdvisoryRecord` is the actual type name before using it in a fixture file.]**

### Step 3 — Identity resolution

```python
from mcp_vulnerabilities.graph.alias_graph import CanonicalAliasGraph
```

**[RE-VERIFY the constructor signature and import path before running.]**

Add aliases in two different orders (A→B→C, then C→B→A) and assert that `get_all_clusters` returns the same partition for both. This is the order-independence demonstration.

### Step 4 — Order-independence assertion

Print the cluster partition for both insertion orders, sort the partitions canonically, and diff. The diff must be empty.

### Step 5 — Fusion

```python
from mcp_vulnerabilities.dedup.fusion import AdvisoryFusionEngine
```

Run `fuse_cluster` over the resolved cluster. Print:

- the selected canonical ID,
- the selected severity,
- the merged affected-package list from `_merge_affected_packages`,
- the unioned range set from `_union_ranges`.

### Step 6 — Range union correctness

Take two deliberately overlapping `RangeSpec`s and one disjoint `RangeSpec`. Assert that `_union_ranges` produces the minimal non-overlapping set and does not merge the disjoint interval.

### Step 7 — Reference deduplication

Take the same advisory URL with three different tracking-parameter suffixes. Run `normalize_url` on each, then `deduplicate_references` on the list. Assert exactly one reference survives.

### Step 8 — Batch composition

Run `fuse_all` over the full input list. Print the input row count and the output record count.

---

## 2. Expected Metrics to Capture

| Metric | How to capture | Status |
|:---|:---|:---:|
| Input row count | counter over the fixture / synthetic set | `[PLANNED]` |
| Output fused record count | `len(fuse_all(...))` | `[PLANNED]` |
| Number of resolved clusters | `len(get_all_clusters())` | `[PLANNED]` |
| Canonical ID selected | `fuse_cluster` output | `[PLANNED]` |
| Severity label selected | `fuse_cluster` output | `[PLANNED]` |
| Range intervals before / after union | print both lists | `[PLANNED]` |
| Reference count before / after dedup | print both counts | `[PLANNED]` |
| Order-independence diff | diff of sorted partitions | `[PLANNED]` |
| Wall-clock for `fuse_all` | `time.perf_counter()` around the call | `[PLANNED]` |
| Machine spec | `uname -a`, CPU, RAM | `[PLANNED]` |

---

## 3. Raw Output Capture

`lab/observed_outputs.md` must contain, verbatim:

- Pinned commit SHA.
- Exact commands run, in order.
- The full input fixture (or a pointer to the committed synthetic fixture file).
- The printed canonical ID, severity, package list, and range list.
- The order-independence diff (empty = pass).
- The reference count before/after.
- The `fuse_all` wall-clock number with machine spec.

---

## 4. Failure Modes the Scenario Must Probe

1. **Alias arrives after merge** — add an alias that connects two already-fused clusters; rerun `fuse_cluster` on the merged component and confirm the result is deterministic.
2. **Unlinked near-duplicates** — two records that *look* like the same bug but share no alias; confirm the engine correctly leaves them apart rather than over-merging.
3. **Malformed version string** — feed a non-SemVer version into `_is_valid_version` and observe the handling path.
4. **Empty reference list** — confirm `deduplicate_references` handles the empty case.
5. **Conflicting severity with missing CVSS metadata** — one feed has a numeric score, the other only a categorical label; observe the arbitration.
