# Plan — Article #28: Child Process Secrets Leak: How to Sandbox Stdio MCP Servers to Protect AWS and SSH Keys

- **Article ID:** `#28`
- **Directory:** `mcp-vulnerabilities/28-sandboxing-stdio-mcp-servers/`
- **Target Audience:** Cloud security, devs
- **Target Length:** 1,300 words.
- **Companion Article:** Article #12
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

The implementation companion to #12.

## 2. Opening Hook

> "Deny-list or allow-list for env vars? (Use an allow-list. Here's why.)"

## 3. Section-by-Section Outline

1. Deny-list vs allow-list
2. per-server `env` blocks
3. containers and OS sandboxes (seatbelt, bubblewrap)
4. verifying that the sandbox works.

## 4. Soft Tool Tie-In (SNIPPET)

- **Format:** `SNIPPET`
- **Angle:** Show `sanitize_environment()` as a deny-list example and point out its limits. That honesty helps credibility.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - docker/mcp-gateway (container isolation), python-sdk.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
