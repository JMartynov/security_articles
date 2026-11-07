# Plan — Article #31: Preventing Stdio DoS: Managing Buffer Ceilings and Zombie Processes in AI Agent Workstations

- **Article ID:** `#31`
- **Directory:** `mcp-vulnerabilities/31-preventing-stdio-dos-reaper/`
- **Target Audience:** Systems programmers
- **Target Length:** 1,100 words.
- **Companion Article:** Article #17
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

The implementation companion to #17.

## 2. Opening Hook

> "Here's a two-stage reaper, and here's why one stage isn't enough."

## 3. Section-by-Section Outline

1. Bounded reader threads
2. timeouts
3. SIGTERM, then a grace period, then SIGKILL
4. process groups
5. tests.

## 4. Soft Tool Tie-In (SNIPPET)

- **Format:** `SNIPPET`
- **Angle:** Walk through the `runtime_sandbox.py` pattern.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - python-sdk.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
