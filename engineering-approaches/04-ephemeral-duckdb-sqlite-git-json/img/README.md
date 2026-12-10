# Images — Article #E04

All visuals ship as **`.png` (raster, for Substack)** and **`.svg` (vector, for the repo and Dev.to)**. Every image must have descriptive alt text recorded in this file and repeated in the article.

---

## 1. `img/hero.png` / `img/hero.svg`

- **Dimensions:** `1600 x 900` (16:9 PNG); SVG viewBox `0 0 1600 900`.
- **Must show:** A split composition. Left: a Git tree of small partitioned JSON files (visible file names, small hunks). Right: a translucent `:memory:` cylinder containing a DuckDB logo-less hexagonal grid. A dashed arrow labelled `read_json_auto` crosses from the tree into the cylinder, with two thinner dashed arrows below it labelled `json_extract` and `dict index`. A circular arrow labelled "ephemeral — discarded on exit" wraps the cylinder.
- **Alt text:** "Diagram: a Git tree of partitioned JSON files feeding an ephemeral in-memory DuckDB engine, with SQLite and dict-index fallback paths beneath it."
- **Must NOT show:** any invented timings, any corpus counts, any brand logos that require attribution.

## 2. `img/ladder.png` / `img/ladder.svg`

- **Dimensions:** `1200 x 700`.
- **Must show:** The three-rung capability ladder as a vertical stack, top to bottom: **(1) DuckDB `_build_duckdb_views`**, **(2) SQLite `_build_sqlite_tables`**, **(3) dict `_build_dict_index`**. To the left of the stack, a single box labelled "`search_packages` / `find_by_hash`" with three arrows — one into each rung — captioned "call site unchanged". To the right, a small checkmark on rung 1 and 2, and a triangle-with-`!` on rung 3 captioned "degraded".
- **Alt text:** "Diagram: a three-rung capability ladder from DuckDB to SQLite to an in-memory dict index, with a single unchanged public call site fanning into all three."
- **Must NOT show:** performance numbers. This diagram is about *capability*, not speed.

## 3. `img/partition-layout.png` / `img/partition-layout.svg`

- **Dimensions:** `1200 x 600`.
- **Must show:** A directory tree rendered as text inside a framed terminal window: the ecosystem directory, then the first-character buckets, then the `*.json` leaves. Highlight one leaf with a callout reading "one record, one small diff". **[The literal path template must be copied from `partition_path_for_package` at screenshot time — do not draw a placeholder path into the final asset.]**
- **Alt text:** "Terminal-style diagram of a partitioned JSON corpus directory tree, with one record highlighted to show that a single change produces a single small diff."
- **Must NOT show:** a fabricated path that does not exist in the source file.

## 4. `img/benchmark-terminal.png`

- **Dimensions:** `1600 x 900` (PNG only — it is a screenshot, so SVG is not required).
- **Must show:** The *actual* verbatim output of `benchmark_query_performance` from the lab run, on a terminal with a readable font size (minimum 16 px), with the top-of-window title bar cropped away. The commit SHA must be legible in the same screenshot (e.g. a preceding `git rev-parse HEAD` line).
- **Alt text:** "Terminal screenshot showing the measured benchmark output of the ephemeral DuckDB engine against a pinned corpus commit."
- **Must NOT show:** any number that is not present in `lab/observed_outputs.md`.

---

## Style & Accessibility Rules

- Colour palette: neutral greys for the repo/file tree, one accent colour for the active query path, one distinct accent for fallback paths. Do not rely on colour alone to convey state — pair every colour with a label or icon.
- Minimum font size in any diagram: 14 px at native resolution; 16 px in terminal screenshots.
- Contrast: body text against background must be at least 4.5:1.
- Every `.png` must have a matching `.svg` except `benchmark-terminal.png`, which is a screenshot.
- Filenames are lowercase, hyphenated, and stable — do not rename after publishing an article that references them.
