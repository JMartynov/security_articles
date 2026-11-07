# Plan — Article #27: Detecting MCP Rug Pulls: How to Catch Poisoned Tool Descriptions Before Your Agent Runs

- **Article ID:** `#27`
- **Directory:** `mcp-vulnerabilities/27-detecting-mcp-rug-pulls-pre-session/`
- **Target Audience:** AppSec
- **Target Length:** 1,300 words.
- **Companion Article:** Article #11
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

The defense-code companion to #11.

## 2. Opening Hook

> "A pre-session hook that refuses to start when a description has changed."

## 3. Section-by-Section Outline

1. Capture passports
2. compare at startup
3. alert by severity
4. workflow for approving legitimate updates.

## 4. Soft Tool Tie-In (SNIPPET + COMPARE)

- **Format:** `SNIPPET + COMPARE`
- **Angle:** `compare_passports_for_drift()`, compared fairly with tool pinning in agent-scan.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - snyk/agent-scan (alternative approach: tool pinning).

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
