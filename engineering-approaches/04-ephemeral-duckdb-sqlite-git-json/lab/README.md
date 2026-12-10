# Lab — Article #E04

Reproduction harness for *Querying Git-Backed JSON with Ephemeral DuckDB, SQLite, and In-Memory Fallbacks*.

**Status:** `Planned` — no script has been committed yet. `observed_outputs.md` is expected but not yet populated.

---

## 1. Prerequisites

- macOS `arm64` (or any Linux `x86_64`/`aarch64` host — record which).
- Python 3.12+.
- `git` and `duckdb` Python bindings installed in a clean virtualenv.
- A read-only clone of `JMartynov/mcp-fingerprints` pinned to a commit SHA.

---

## 2. Reproduction Commands

```bash
cd engineering-approaches/04-ephemeral-duckdb-sqlite-git-json/lab
git clone https://github.com/JMartynov/mcp-fingerprints work/mcp-fingerprints
cd work/mcp-fingerprints && git rev-parse HEAD
```

Record the SHA. Then from the lab directory:

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e work/mcp-fingerprints
python ../../lab/run_query_ladder.py --repo work/mcp-fingerprints
```

**[PLANNED — `run_query_ladder.py` does not exist yet. The script plan below defines it.]**

---

## 3. Script Plan

### `run_query_ladder.py`

Responsibilities, in order:

1. **Preflight** — assert the repo path exists, print `git rev-parse HEAD`, print `git status --porcelain` (must be empty at start and at end).
2. **Corpus census** — count partition files and records; print both.
3. **DuckDB rung** — construct `EphemeralDBEngine`, run `search_packages` for a fixed package name and `find_by_hash` for a fixed SHA-256 read from the corpus; print the record count returned.
4. **SQLite rung** — force `_fallback_init` / `_build_sqlite_tables` (via an import-block or an explicit constructor flag — **[RE-VERIFY which control exists]**); repeat the same two calls; print the record count and a diff against the DuckDB result.
5. **Dict rung** — force `_build_dict_index`; repeat; print the record count and a diff.
6. **Benchmark** — call `benchmark_query_performance`; capture its output verbatim.
7. **Postflight** — print `git status --porcelain` again and assert it is empty (proves the façade left no cache behind).

### `capture_env.py`

Prints `uname -a`, the CPU model, total RAM, Python version, and the DuckDB version (via `duckdb.__version__` if importable). Written verbatim into `observed_outputs.md` so every timing is attributable to a machine.

### `observed_outputs.md`

Not yet written. When populated it must contain, in this order:

- Environment block from `capture_env.py`.
- Pinned commit SHA.
- Corpus census numbers.
- Per-rung smoke query outputs.
- Verbatim `benchmark_query_performance` stdout.
- Final `git status --porcelain` (must be empty).

---

## 4. Non-Goals

- The harness must **not** mutate the corpus. All runs are read-only.
- The harness must **not** commit any `:memory:` artifacts or temporary files into the lab directory; any scratch files go to `/tmp` and are removed at exit.
