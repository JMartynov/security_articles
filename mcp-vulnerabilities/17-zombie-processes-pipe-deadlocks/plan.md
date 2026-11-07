# Plan — Article #17: Zombie Processes and Pipe Deadlocks: Subprocess DoS Vectors in Developer IDEs

- **Article ID:** `#17`
- **Directory:** `mcp-vulnerabilities/17-zombie-processes-pipe-deadlocks/`
- **Target Audience:** Systems programmers
- **Target Length:** 1,300 words.
- **Companion Article:** Article #31
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

Buggy or hostile servers can freeze your IDE by flooding stdout or refusing to exit.

## 2. Opening Hook

> "My editor froze. `ps` showed 37 orphaned MCP processes."

## 3. Section-by-Section Outline

1. Pipe buffer mechanics
2. full-pipe deadlocks
3. orphans and zombies
4. what clients should do
5. what users can do.

## 4. Soft Tool Tie-In (FIELD)

- **Format:** `FIELD`
- **Angle:** The author hit these hangs while probing thousands of servers for the catalog, which is why the prober has hard limits.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - python-sdk, typescript-sdk (stdio client lifecycle).

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
