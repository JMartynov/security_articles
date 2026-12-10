# Technical Background — Article #E04

**Topic:** Querying Git-Backed JSON with Ephemeral DuckDB, SQLite, and In-Memory Fallbacks
**Source repository:** `JMartynov/mcp-fingerprints`
**Dossier compiled:** `2026-12-10`
**Verification policy:** Every symbol named below is quoted from the listed source file. Any timing, size, or count that is not read verbatim from a committed test, benchmark, or docstring is explicitly marked **[PLANNED — measure during lab run]**.

---

## 1. Problem Statement

A canonical fingerprint corpus must live in Git so that every record is reviewed, diffed, and attributable. Git is excellent at that and terrible at predicates. A binary database committed alongside the corpus destroys reviewability: the diff is opaque, the file cannot be merged, and the working tree stops being a faithful projection of the reviewed state. The engineering question this article answers is: *how do you keep Git as the system of record while still letting a responder run real SQL against it, on a machine that may or may not have DuckDB installed?*

---

## 2. Storage Side — Partitioning the Corpus

Verified symbols in `src/mcp_fingerprints/partitioner.py`:

- `partition_path_for_package` — maps a package (ecosystem + name) to its on-disk partition file path. The article's stated layout is a per-ecosystem directory keyed by the first character of the package name, i.e. records landing in files of the shape `<ecosystem>/<first_char>/*.json` **[RE-VERIFY the exact path template against the source file before drafting — do not paraphrase the literal separator or nesting depth]**.
- `migrate_to_partitioned_layout` — one-shot migration from the legacy flat layout to the partitioned layout.
- `scan_partitioned_fingerprints` — the read side: walks the partitioned tree and yields records, which is what the ephemeral engine consumes when it has no filesystem-level globbing of its own.

**Why partitioning matters editorially:** the payoff is *diff size*, not query speed. Each Git commit touches one small file, reviewers see a legible hunk, and `git blame` remains meaningful. The article should say that plainly and should not overclaim a performance win from partitioning alone.

---

## 3. Query Side — `EphemeralDBEngine`

Verified symbols in `src/mcp_fingerprints/db_engine.py`. All members of `EphemeralDBEngine`:

| Symbol | Role (as documented by name) |
|:---|:---|
| `_initialize_db` | Entry point of the capability ladder; decides which rung is available. |
| `_build_duckdb_views` | Registers `read_json_auto` views over the partitioned JSON files (DuckDB rung). |
| `_fallback_init` | Bridges to the next rung when DuckDB is unavailable. |
| `_build_sqlite_tables` | Builds an in-memory SQLite representation queried via `json_extract` (SQLite rung). |
| `_build_dict_index` | Last rung: a plain in-memory dict index (no SQL engine at all). |
| `search_packages` | Public query surface: package-name search. |
| `find_by_hash` | Public query surface: reverse lookup from SHA-256 to the owning record. |
| `benchmark_query_performance` | Measurement harness used to keep the ladder honest. |

**The ladder, stated as a claim the article can defend:**

1. **DuckDB rung.** `_initialize_db` → `_build_duckdb_views`; `read_json_auto` gives predicate pushdown and columnar scans over the partitioned tree, with a `:memory:` database so nothing is persisted to disk.
2. **SQLite rung.** If the DuckDB driver is absent, `_fallback_init` → `_build_sqlite_tables`; the same logical query is expressed against SQLite's JSON1 `json_extract`, still in `:memory:`.
3. **Dict rung.** If neither engine is present, `_build_dict_index` gives a degraded but functional surface for `search_packages` / `find_by_hash`.

**Editorial guardrail:** do not claim that all three rungs return identical result sets without checking the tests — state instead that the *call site is unchanged* across rungs, which is the actual guarantee the abstraction provides.

---

## 4. What the Article Must Not Claim

- **No invented query latencies.** Any "under N ms" figure must come from a live run of `benchmark_query_performance` on the lab machine and be published with the corpus size, machine spec, and `as of YYYY-MM-DD`. Until then: **[PLANNED — measure during lab run]**.
- **No invented corpus size.** The number of records in the live corpus must be counted at draft time, not asserted.
- **No invented DuckDB version.** State the version observed in the lab environment; do not pin a specific release in prose from memory.

---

## 5. Facts to Re-Verify Before Publication

1. The literal path template produced by `partition_path_for_package` (ecosystem key, first-char bucketing, filename suffix).
2. Whether `_build_duckdb_views` globs the tree directly or delegates to `scan_partitioned_fingerprints`.
3. Whether `_build_sqlite_tables` copies rows or queries JSON in place via `json_extract`.
4. Whether the DuckDB rung is selected by `import` success, a version check, or an explicit constructor flag.
5. The exact behavior of `benchmark_query_performance` — what it measures (cold build, warm query, or both) and what it prints.
6. Whether `:memory:` is used for both DuckDB and SQLite, and whether any temp files are written during a query (this is the "leaves no cache behind" claim).

---

## 6. Acceptance Criteria for the Drafted Article

- [ ] Every symbol named in prose exists in the named file.
- [ ] Every performance number carries machine spec + corpus size + date.
- [ ] The three-rung ladder is described in terms of *call-site stability*, not identical results.
- [ ] Substack rendering verified: no pipe tables, no `<a><code>…</code></a>`, no `language-text` fences.
- [ ] The `mcp-fingerprints` mention count is `<= 3`.
