# Plan — Article #17: Stdio Subprocess DoS & Poison-Pill Payloads: Hardening Buffer Ceilings, Pipe Deadlocks, and Orphan Reaping in MCP Runtimes

- **Article ID:** `#17`
- **Directory:** `mcp-vulnerabilities/17-zombie-processes-pipe-deadlocks/`
- **Target Audience:** `P1: AI Platform / Agent Engineer` (Primary), `P9: Cloud / AI Gateway Infrastructure Engineer` (Secondary)
- **Target Length:** 1,300 words.
- **Companion Article:** None — absorbs Article #31
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1: AI Platform / Agent Engineer` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)*
- **Kind of People & Stack:** Staff engineer building an internal agent framework (LangGraph, PydanticAI, custom MCP client) that launches many stdio servers per session, and the infra engineer running those sessions in a shared multi-tenant runner. Debugging with `ps`, `lsof`, and IDE logs on macOS/Linux.
- **Working Scenario:** The IDE freezes with dozens of orphaned children and a full pipe. In the runner, one poison-pill server sends an oversized frame and its process group survives teardown, leaking workers across tenants.
- **Active Task / Goal:** Keep multi-server agent sessions and the shared runner bounded, so one buggy or hostile server cannot freeze a run or leak processes to another tenant.
- **Current Workflow & Day-to-Day Progress:** Restart the IDE, kill orphans by hand, add an ad-hoc timeout after each hang; the runner gets a `pkill` on deploy. No frame ceiling, no process-group reaping, no backpressure handling.
- **Pain Points & Core Blind Spot:** Full-pipe deadlocks (server floods stdout while the client is blocked writing), unbounded frames, and orphans/zombies when teardown skips the process group. The symptom looks like an IDE or scheduler bug, not a server-side DoS.
- **How This Article Resolves It:** Explains pipe-buffer mechanics, frame-size ceilings, and process-group (`PGID`) reaping, then shows correct client/runner teardown and the bounded limits the `mcp-fingerprints` prober enforces — plus `mcp-vuln proxy --sandbox` and `runtime_sandbox.py` for the runner side.
- **Concrete Before → After:**
  - **Before:** 37 orphaned processes and a frozen editor with no clear culprit; one oversized frame wedges a shared runner worker.
  - **After:** Bounded frames, explicit teardown that reaps the whole process group, and stdout draining, so a hostile server degrades gracefully instead of freezing the run or leaking a tenant.

---

## 1. Core Idea & Value for Readers

Buggy or hostile servers can freeze your IDE with a full pipe, or wedge a shared runner with an oversized frame and a surviving process group.

## 2. Opening Hook

> "My editor froze. `ps` showed 37 orphaned MCP processes."

**And on the runner:** one 40 MB frame, one worker that never came back.

## 3. Section-by-Section Outline

1. Pipe buffer mechanics and bounded frame ceilings
2. full-pipe deadlocks and poison-pill oversized frames
3. orphans, zombies, and process-group (`PGID`) reaping in multi-tenant runners
4. what clients and runners should do — `mcp-vuln proxy --sandbox`, `runtime_sandbox.py`
5. what users can do.

## 4. Soft Tool Tie-In (FIELD)

- **Format:** `FIELD`
- **Angle:** The author hit these hangs while probing thousands of servers for the catalog, which is why the prober has hard limits. The runner-side counterpart is `mcp-vuln proxy --sandbox` and `runtime_sandbox.py`.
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
