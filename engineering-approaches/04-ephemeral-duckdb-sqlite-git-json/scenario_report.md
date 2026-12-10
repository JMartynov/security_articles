# Scenario Report — Article #E04

**Scenario name:** `git-json-ephemeral-facade`
**Status:** `Planned` — outline only; no metrics captured yet.
**Target repo:** `JMartynov/mcp-fingerprints`
**Environment:** macOS `arm64`, Python 3.12+, git clone of the corpus at a pinned commit SHA.

---

## 1. Reproducible Lab Outline

### Step 1 — Clone and pin

```bash
git clone https://github.com/JMartynov/mcp-fingerprints
cd mcp-fingerprints
git rev-parse HEAD > /tmp/e04_pinned_sha.txt
```

Record the pinned SHA in `lab/observed_outputs.md`. Every subsequent measurement is tied to that SHA.

### Step 2 — Count the corpus *before* building anything

```bash
find . -path '*/ecosystem/*' -name '*.json' | wc -l
```

**[PLANNED — capture actual count]**. The article must never assert a corpus size it did not measure.

### Step 3 — Storage-side sanity: partition paths

Use `partition_path_for_package` directly in a Python REPL to print the path for a handful of representative packages, then `git status --porcelain` to confirm the operation is read-only.

**[PLANNED — capture representative outputs for 3 package names]**

### Step 4 — Query-side: DuckDB rung

```python
from mcp_fingerprints.db_engine import EphemeralDBEngine
```

**[RE-VERIFY the constructor signature and the exact import path before running.]**

Then invoke `search_packages` with a known package name and `find_by_hash` with a known SHA-256 taken from a record in the corpus. Confirm the result set is non-empty and that no files were written to the working tree (`git status --porcelain` must be empty).

### Step 5 — Force the SQLite rung

Force `_fallback_init` / `_build_sqlite_tables` by running in an interpreter where DuckDB is not importable (e.g. a `python -S`-style isolated venv, or a monkeypatched import failure). Repeat the identical `search_packages` / `find_by_hash` calls and confirm the call site is unchanged.

**[PLANNED — record whether results match the DuckDB rung exactly; if they do not, that is itself a finding]**

### Step 6 — Force the dict rung

Force `_build_dict_index` and repeat the same two calls. Record `search_packages` and `find_by_hash` behavior at the degraded rung.

### Step 7 — Benchmark

Run `benchmark_query_performance` and capture its raw stdout verbatim into `lab/observed_outputs.md`.

---

## 2. Expected Metrics to Capture

| Metric | How to capture | Status |
|:---|:---|:---:|
| Corpus record count | `find … \| wc -l` | `[PLANNED]` |
| Number of partition files | `find … \| wc -l` scoped to the partition tree | `[PLANNED]` |
| DuckDB cold build time | `benchmark_query_performance` output | `[PLANNED]` |
| DuckDB warm query time (search) | `benchmark_query_performance` output | `[PLANNED]` |
| DuckDB warm query time (hash lookup) | `benchmark_query_performance` output | `[PLANNED]` |
| SQLite rung query time (search) | wall clock around the same call | `[PLANNED]` |
| Dict rung query time (search) | wall clock around the same call | `[PLANNED]` |
| Result parity across rungs | diff of returned records | `[PLANNED]` |
| Working-tree cleanliness after run | `git status --porcelain` | `[PLANNED]` |
| Machine spec | `uname -a`, CPU model, RAM | `[PLANNED]` |

Every number in the table must be filled in `lab/observed_outputs.md` before the article is drafted. Numbers that cannot be reproduced are omitted, not estimated.

---

## 3. Raw Output Capture

`lab/observed_outputs.md` must contain, verbatim:

- The pinned commit SHA.
- The exact commands run, in order.
- The exact stdout/stderr of `benchmark_query_performance`.
- The package names and SHA-256 values used for the smoke queries.
- The result of `git status --porcelain` after each rung.

---

## 4. Failure Modes the Scenario Must Probe

1. **Missing field in one partition file** — does view/table construction fail loudly, or silently drop the record?
2. **Empty partition** — an ecosystem directory with zero records.
3. **Duplicate record** — the same package appearing in two files; what does `search_packages` return?
4. **Corrupt JSON** — a single malformed file in an otherwise clean tree; the failure must be attributable to that file, not to the whole run.
