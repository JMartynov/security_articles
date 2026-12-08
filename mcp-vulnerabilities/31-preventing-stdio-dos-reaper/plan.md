# Plan — Article #31: Preventing Stdio DoS: Managing Buffer Ceilings and Zombie Processes in AI Agent Workstations

- **Article ID:** `#31`
- **Directory:** `mcp-vulnerabilities/31-preventing-stdio-dos-reaper/`
- **Target Audience:** `P1: AI Platform / Agent Engineer` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)*
- **Target Length:** 1,100 words.
- **Companion Article:** Article #17
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1: AI Platform / Agent Engineer` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)*
- **Kind of People & Stack:** The engineer whose agent runtime spawns a dozen stdio MCP servers per session on developer workstations and on Linux build hosts. Python `subprocess`, `threading`, `os.setsid`, pytest, and a log of sessions that never exited.
- **Working Scenario:** One server stops draining stdout, its pipe buffer fills, and the whole agent session hangs with no output. Closing the session kills the parent but leaves the server's children running; by midweek the workstation has a dozen orphans.
- **Active Task / Goal:** Replace ad-hoc `subprocess.run(timeout=...)` calls with a bounded, two-stage reaper so no session hangs and no child outlives its parent.
- **Current Workflow & Day-to-Day Progress:** A timeout is wrapped around the call and everyone hopes it fires; when it doesn't, someone runs `pkill` and restarts the IDE. Tests cover the happy path only.
- **Pain Points & Core Blind Spot:** Killing the direct child does not kill the process group, and unbounded reader threads mean a silent server blocks forever — a single misbehaving server takes down a session with no recovery path.
- **How This Article Resolves It:** Walks the two-stage reaper, because one stage isn't enough: bounded reader threads with explicit ceiling, wall-clock timeouts, process-group creation, SIGTERM followed by a grace period and then SIGKILL, and tests that assert every descendant is gone — the `runtime_sandbox.py` pattern.
- **Concrete Before → After:**
  - **Before:** Hung sessions and orphan processes after any stalled server; recovery is a manual `pkill` and IDE restart; no test guards the teardown path.
  - **After:** Deterministic teardown within a fixed grace window, tests that fail if any descendant survives, and a stable process count over a full workday without manual cleanup.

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
