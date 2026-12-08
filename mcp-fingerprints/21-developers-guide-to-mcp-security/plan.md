# Plan — Article #21: The Developer's Guide to MCP Security: How to Safely Audit and Manage Your AI Tools

- **Article ID:** `#21`
- **Directory:** `mcp-fingerprints/21-developers-guide-to-mcp-security/`
- **Target Audience:** Everyday developers
- **Target Length:** 1,200 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

A friendly entry point to the series: a 5-minute workstation checkup for everyday developers.

## 2. Opening Hook

> "You audit your npm dependencies. Have you ever audited your AI agent's tools?"

## 3. Section-by-Section Outline

1. 3 risks in plain words
2. checkup step 1: inventory
3. step 2: check known vulnerabilities
4. step 3: baseline
5. habits to keep
6. links into the deeper articles.

## 4. Soft Tool Tie-In (LAB)

- **Format:** `LAB`
- **Angle:** `mcp-fingerprints interactive` for the inventory, `mcp-vuln audit --all-clients` for the vulnerability check, and `demo.sh` for a sandboxed, interactive walkthrough. The `mcp-vuln` TUI cockpit (`audit/tui.py`) renders the real OSV feed, so "what can this server do, and is it already known-bad?" gets answered against ~973 OSV advisories and 6,666 passports (as of 2026-12-08). Present both as "the free tools I use".
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/servers, OWASP LLM Top 10.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
