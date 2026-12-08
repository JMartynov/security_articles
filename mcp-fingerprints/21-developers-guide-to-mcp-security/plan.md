# Plan — Article #21: The Developer's Guide to MCP Security: How to Safely Audit and Manage Your AI Tools

- **Article ID:** `#21`
- **Directory:** `mcp-fingerprints/21-developers-guide-to-mcp-security/`
- **Target Audience:** `P2: Product / Feature Developer` (Secondary: `P5: Endpoint / Corporate IT & Fleet Admin`)
- **Target Length:** 1,200 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P2: Product / Feature Developer` *(Secondary: `P5: Endpoint / Corporate IT & Fleet Admin`)*
- **Kind of People & Stack:** Full-stack developer in Cursor and Claude Code on a MacBook, with `~/Library/Application Support/Claude/claude_desktop_config.json` and `.cursor/mcp.json` holding six or seven `npx -y` / `uvx`-launched servers copied from READMEs.
- **Working Scenario:** A new MCP server lands in the editor config to unblock a feature branch, and nobody has asked what those seven stdio processes can read, write, or inherit from the shell.
- **Active Task / Goal:** Run a five-minute workstation checkup before the feature ships: what is installed, is any of it known-bad, and what is the baseline I can diff against next week?
- **Current Workflow & Day-to-Day Progress:** `npm audit` and Dependabot keep the JS dependencies clean, so it feels like dependencies are covered. MCP configs live outside that loop and drift with every README copy-paste.
- **Pain Points & Core Blind Spot:** `stdio` servers inherit `AWS_*`, `SSH_*`, and personal access tokens from the shell environment, and the developer has no inventory, no CVE check, and no baseline — the exact blind spot CI tooling was never pointed at.
- **How This Article Resolves It:** A three-step checkup using `mcp-fingerprints interactive` for inventory, `mcp-vuln audit --all-clients` against the OSV feed (the same feed rendered in the `mcp-vuln` TUI at `audit/tui.py`, ~973 advisories and 6,666 passports as of 2026-12-08), and `demo.sh` for a sandboxed walkthrough before saving a baseline.
- **Concrete Before → After:**
  - **Before:** Zero visibility into locally installed MCP servers; secret-bearing stdio processes multiply unnoticed.
  - **After:** A printed inventory, a named CVE list if any apply, and a committed baseline that makes the next config change visible.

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
