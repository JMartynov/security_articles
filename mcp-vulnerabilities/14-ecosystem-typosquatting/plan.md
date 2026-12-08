# Plan — Article #14: Ecosystem Typosquatting in MCP Registries: Lessons from 5,000+ Cataloged Servers

- **Article ID:** `#14`
- **Directory:** `mcp-vulnerabilities/14-ecosystem-typosquatting/`
- **Target Audience:** Threat researchers, maintainers
- **Target Length:** 1,800 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

Lookalike package names across npm, PyPI, and crates, plus AI-hallucinated package names.

## 2. Opening Hook

> "An LLM suggested installing `mcp-server-postgress`. Does that package exist, and who owns it?"

## 3. Section-by-Section Outline

1. Methods (edit distance, homoglyphs, scope confusion)
2. findings from the catalog data (`6,860` catalog entries in `docs/data/mcp_catalog_index.json`; `6,381` in `data/mcp_servers.json`; `973` OSV 1.6 advisories — as of `2026-12-08`)
3. slopsquatting via hallucinated names
4. defenses, including OpenSSF malware quarantine via `"disabled": true` + `"_quarantined_reason"` in `audit/fixer.py`.

## 4. Soft Tool Tie-In (DATA + LAB)

- **Format:** `DATA + LAB`
- **Angle:** Name-collision data from the mcp-fingerprints catalog (`6,860` entries, as of `2026-12-08`); `mcp-vuln audit-typosquat --config …` as the reader lab, with OpenSSF quarantine output surfaced from `audit/fixer.py`.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/registry, modelcontextprotocol/servers.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
