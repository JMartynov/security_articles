# Plan — Article #17: Zombie Processes and Pipe Deadlocks: Subprocess DoS Vectors in Developer IDEs

- **Article ID:** `#17`
- **Directory:** `mcp-vulnerabilities/17-zombie-processes-pipe-deadlocks/`
- **Target Audience:** `P1: AI Platform / Agent Engineer` (Primary), `P2: Product / Feature Developer` (Secondary)
- **Target Length:** 1,300 words.
- **Companion Article:** Article #31
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1: AI Platform / Agent Engineer` *(Secondary: `P2: Product / Feature Developer`)*
- **Kind of People & Stack:** Staff engineer building an internal agent framework (LangGraph, PydanticAI, custom MCP client) that launches many stdio servers per session; debugging with `ps`, `lsof`, and IDE logs on macOS/Linux.
- **Working Scenario:** The IDE or agent run freezes; `ps` shows dozens of orphaned MCP child processes and the pipe to one of them is full.
- **Active Task / Goal:** Keep multi-server agent sessions reliable and bounded so one buggy or hostile server cannot freeze the whole run.
- **Current Workflow & Day-to-Day Progress:** Restart the IDE, kill orphans by hand, add an ad-hoc timeout after each hang; no systematic lifecycle or backpressure handling.
- **Pain Points & Core Blind Spot:** Full-pipe deadlocks (server floods stdout while the client is blocked writing) plus orphans and zombies when teardown is skipped; the symptom looks like an IDE bug rather than a server-side DoS.
- **How This Article Resolves It:** Explains pipe-buffer mechanics and correct client teardown, and shows the bounded stdio session limits the `mcp-fingerprints` prober enforces after hitting these hangs while probing thousands of servers.
- **Concrete Before → After:**
  - **Before:** 37 orphaned processes and a frozen editor with no clear culprit.
  - **After:** Bounded child sessions with explicit teardown and stdout draining, so a hostile server degrades gracefully instead of freezing the run.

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
