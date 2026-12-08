# Plan — Article #09: Autonomous Tool Passport Generation for Internal Enterprise Microservices

- **Article ID:** `#09`
- **Directory:** `mcp-fingerprints/09-autonomous-passport-generation/`
- **Target Audience:** Platform engineers
- **Target Length:** 1,400 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

Your internal MCP servers will never appear in a public catalog. Write passports for them yourself.

## 2. Opening Hook

> "Public registries know about public servers. Who's keeping track of yours?"

## 3. Section-by-Section Outline

1. What a passport contains
2. generating one from a live probe
3. storing passports in git as an internal catalog
4. baselining and drift
5. ownership metadata.

## 4. Soft Tool Tie-In (LAB)

- **Format:** `LAB`
- **Angle:** `scan-configs --auto --auto-passport` and `generate_auto_passport()` for `mcp-fingerprints`; `PassportBuilder.build_from_source` for `mcp-vulnerabilities`.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/registry (the public counterpart).

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
