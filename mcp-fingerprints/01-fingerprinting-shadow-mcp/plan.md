# Plan — Article #01: Fingerprinting Shadow MCP: How to Audit 14+ AI Agents Across Your Developer Fleet

- **Article ID:** `#01`
- **Directory:** `mcp-fingerprints/01-fingerprinting-shadow-mcp/`
- **Target Audience:** SecOps, IT admins
- **Target Length:** 1,800 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

Developers install MCP servers in Cursor, Claude Desktop, Claude Code, Windsurf, Zed, and others, and the configs end up scattered across a dozen dotfiles. Nobody has the full inventory.

## 2. Opening Hook

> "I counted the MCP servers on my own laptop. I'd forgotten about seven of them."

## 3. Section-by-Section Outline

1. Where each client keeps its config (table of paths)
2. why shadow MCP matters (unreviewed code running under your user account)
3. building an inventory
4. turning it into a fleet-wide report (as of 2026-12-08 the catalog holds 6,666–6,702 passports)
5. extending coverage with `~/.mcp_fingerprints.toml` (`load_user_config`), directory-wide `scan-configs`, and `--custom-clients`
6. policy suggestions.

## 4. Soft Tool Tie-In (FIELD + LAB)

- **Format:** `FIELD + LAB`
- **Angle:** Open with the author's own laptop audit, done with `mcp-fingerprints scan-configs --no-probe-live --scan-global`. Show how `~/.mcp_fingerprints.toml` (`load_user_config`), directory scanning, and `--custom-clients` extend coverage to internal clients. Readers get a 2-command lab.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/servers, microsoft/vscode, snyk/agent-scan.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
