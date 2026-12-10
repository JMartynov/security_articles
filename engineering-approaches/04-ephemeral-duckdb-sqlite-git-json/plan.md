# Plan — Article #E04: Querying Git-Backed JSON with Ephemeral DuckDB, SQLite, and In-Memory Fallbacks

- **Article ID:** `#E04`
- **Track & Directory:** `engineering-approaches/04-ephemeral-duckdb-sqlite-git-json/`
- **Target Audience:** `P6: SecOps / SOC & Incident Responder` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Target Length:** `~2,200 words`
- **Target Platforms:** `Substack` (primary), `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `JMartynov/mcp-fingerprints` — `src/mcp_fingerprints/db_engine.py` (`EphemeralDBEngine`), `src/mcp_fingerprints/partitioner.py` (`partition_path_for_package`, `migrate_to_partitioned_layout`, `scan_partitioned_fingerprints`)
- **Category:** Architecture & Data Engineering
- **Score:** `35/40`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P6: SecOps / SOC & Incident Responder`
- **Secondary Persona:** `P1: AI Platform / Agent Engineer`
- **Kind of People & Stack:** SOC analysts and detection engineers who triage an inventory of AI tooling during an incident. They work from a terminal, `git`, `jq`, and Python, and they need answers ("which servers ship this package?", "which record owns this SHA-256?") against a corpus that lives in a reviewable repository — not in a managed data warehouse they cannot stand up at 02:00.
- **Working Scenario:** A supply-chain alert lands for a package that may be reachable through several MCP servers. The responder has the `mcp-fingerprints` clone on disk and needs to pivot from package name to server passport, and from SHA-256 back to the owning record, without a live database service and without mutating the working tree.
- **Active Task / Goal:** Run ad-hoc SQL over Git-tracked records with zero infrastructure: no server to start, no schema to migrate, no cache directory to leave behind.
- **Current Workflow & Pain Points:** The naive answer is "load the JSON into Postgres" — too heavy for a responder laptop and it drifts from the canonical Git state. The other naive answer is "parse everything in Python" — fine at ten files, painful when the corpus grows and every query re-reads the whole tree. Committing a binary database (`.duckdb`, `.sqlite`) is worse: opaque diffs, merge conflicts, and unreviewable binary churn.
- **How This Article Resolves It:** `EphemeralDBEngine` treats Git as the system of record and builds a throwaway `:memory:` façade around it — DuckDB `read_json_auto` views when the driver is available, a SQLite `json_extract` layer when it is not, and an in-memory dict index as the last resort. The corpus stays partitioned JSON; the query engine is disposable.
- **Concrete Before → After:**
  - **Before:** Postgres/SQLite dump checked in, or a hand-rolled Python loop re-reading and re-parsing the tree per query. Binary merge conflicts; unbounded query latency growth.
  - **After:** `git pull` is the entire sync step. Every query runs against an ephemeral engine built from the committed JSON, and the fallback chain guarantees the query works even on a machine with no DuckDB wheel installed.

---

## 1. Core Idea & Value for Readers

The transferable pattern is **separate the storage format from the query engine**. Canonical, human-reviewable JSON in Git is a great *system of record* and a poor *query surface*; an embedded columnar engine is a great query surface and a poor system of record. This article shows how to keep both, with a three-rung capability ladder (DuckDB → SQLite → dict index) so the same call site works on a hardened CI runner, a responder laptop, and an air-gapped host — and how partitioning the on-disk layout by package name is what keeps individual Git diffs small enough to review.

---

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Imagine a SOC analyst at 03:10 who has the fingerprint corpus cloned to a laptop, an alert naming a single npm package, and no permission to spin up a managed database in the production VPC. The record they need is *in* the repository. The question is whether the repository can answer a SQL question without becoming one."

- **Framing Check:** This must remain an explicit hypothetical ("Imagine a SOC analyst…") or cite a real, verifiable incident with a URL. Do **not** invent first-person vignettes ("I once got paged at 3 a.m. and…") for events that never happened to the author. When describing the `mcp-fingerprints` corpus, keep to what the source files actually do and label any measurement as planned.

---

## 3. Section-by-Section Outline

1. **The mismatch: Git is a system of record, not a query engine.** Why binary database files in Git are an anti-pattern (unreviewable diffs, merge conflicts, no line-level blame) and why full-table Python scans stop scaling once the corpus is partitioned across many files.
2. **Why the obvious fixes fail.** (a) Commit a SQLite file → binary churn. (b) Always parse in memory → repeated cost, no predicate pushdown. (c) Require DuckDB → hard failure on air-gapped or minimal CI images.
3. **The architecture: partitioned JSON + ephemeral façade.** Walk through `partition_path_for_package`, `migrate_to_partitioned_layout` and `scan_partitioned_fingerprints` for the storage side; then `EphemeralDBEngine._initialize_db` → `_build_duckdb_views` (DuckDB `read_json_auto`) → `_fallback_init` → `_build_sqlite_tables` (SQLite `json_extract`) → `_build_dict_index` for the query side; then the public surface `search_packages` and `find_by_hash`.
4. **Trade-offs, edge cases, and verification.** Cold-build cost vs. steady-state query cost; the git-diff reviewability payoff of partitioning; how `benchmark_query_performance` is used to keep the ladder honest; what breaks when a schema field is missing in one partition file.
5. **Takeaways / Monday-morning checklist.** Five steps to retrofit the pattern onto an existing JSON corpus, and the questions to ask before choosing a fallback rung.

---

## 4. Multi-Platform Formatting Pre-Check

- **Substack (`substack-publish`, PRIMARY):**
  - Subtitle `<= 255` characters (draft: **130 chars** — verified).
  - **No Markdown pipe tables** — render any comparison as prose bullets or a fenced block.
  - **No `<a><code>…</code></a>`** link-wrapped code spans.
  - **No `language-text` fenced blocks** — use ` ```sql `, ` ```python `, ` ```bash `, or a plain fenced block with no language tag.
  - No raw `<pre><code>` assumptions; Substack's editor reflows them.
- **Medium (`medium-publish`):** No Markdown pipe tables; no nested `<ul>`/`<ol>`; run `render_medium.py` before staging.
- **Dev.to (`devto-publish`):** Title `<= 128` chars (draft title is 81 chars — ok); max 4 tags, each matching `^[a-z0-9]+$` (planned: `duckdb`, `sqlite`, `git`, `dataengineering`).
- **HN / Reddit (`hn-reddit-publish`):** HN title `<= 80` chars — use a shortened variant; Reddit supports GFM tables and fenced code, so the pipe-table version may be used there only.
- **Social (`social-publish`):** LinkedIn `<= 3,000` chars; X `<= 280` chars per post, max 2 hashtags.

---

## 5. GitHub Repositories & Standards to Reference

- **Source repo (one mention):** `JMartynov/mcp-fingerprints`.
- **Adjacent repo (optional, `<= 3` total mentions):** `JMartynov/mcp-vulnerabilities` — only if the incident-response framing needs the advisory side.
- **External references / standards:**
  - DuckDB `read_json_auto` documentation (version pin to re-verify at draft time).
  - SQLite JSON1 extension (`json_extract`, `json_each`) documentation.
  - Git best practices for large/partitioned text corpora (`.gitattributes`, `text=auto`).
  - RFC 8785 JSON Canonicalization Scheme — relevant to why the records are canonical before they are hashed.

---

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `technical_background.md` — Verified symbol dossier from `mcp-fingerprints`.
- `scenario_report.md` — Reproducible lab outline and metrics to capture.
- `lab/README.md` — Reproduction commands and script plan.
- `img/README.md` — Diagram and screenshot specifications.
- `publishing.md` — Substack metadata, checklist, and status.
