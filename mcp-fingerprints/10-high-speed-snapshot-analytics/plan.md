# Plan — Article #10: High-Speed Snapshot Analytics: Querying 5,000+ MCP Servers Locally in Under 15 ms With DuckDB

- **Article ID:** `#10`
- **Directory:** `mcp-fingerprints/10-high-speed-snapshot-analytics/`
- **Target Audience:** Data engineers, researchers
- **Target Length:** 1,500 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

Treat the MCP ecosystem as a dataset you can explore with SQL.

## 2. Opening Hook

> Five SQL queries that each reveal something surprising about MCP servers in the wild.

## 3. Section-by-Section Outline

1. Snapshot format (`passports.json.gz`): as of 2026-12-08, `6,666` passports (`4,386` with tools, `69,256` unique tool names); `web/catalog.json` slimmed via `scripts/generate_web_catalog.py`
2. loading it into DuckDB
3. example queries (top ecosystems, tool-count distribution, servers that declare destructive tools, servers with no tools)
4. performance notes
5. the pure-Python fallback.

## 4. Soft Tool Tie-In (DATA + LAB)

- **Format:** `DATA + LAB`
- **Angle:** The whole article runs on the open snapshot. Link the web catalog.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - duckdb/duckdb.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
