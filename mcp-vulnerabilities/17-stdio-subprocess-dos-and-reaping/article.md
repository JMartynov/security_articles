---
id: 17
title: "Stdio Subprocess DoS & Poison-Pill Payloads: Hardening Buffer Ceilings, Pipe Deadlocks, and Orphan Reaping in MCP Runtimes"
directory: mcp-vulnerabilities/17-zombie-processes-pipe-deadlocks
audience: "AI platform / agent engineers"
target_length: "1,300 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# Stdio Subprocess DoS & Poison-Pill Payloads: Hardening Buffer Ceilings, Pipe Deadlocks, and Orphan Reaping in MCP Runtimes

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (A hostile stdio server can freeze your IDE with a full pipe, or wedge a shared runner with an oversized frame and a surviving process group. Bound frames, drain stdout, reap the PGID.) -->

## The Hook

<!-- Seed hook from plan: "My editor froze. `ps` showed 37 orphaned MCP processes." Then the runner view: one 40 MB frame, one worker that never came back. -->

## Background

<!-- Brief MCP & security context for AI platform / agent engineers -->

## 1. Pipe buffer mechanics and bounded frame ceilings

<!-- TODO: Draft section: pipe buffer mechanics and bounded frame ceilings -->

## 2. full-pipe deadlocks and poison-pill oversized frames

<!-- TODO: Draft section: full-pipe deadlocks and poison-pill oversized frames -->

## 3. orphans, zombies, and process-group (`PGID`) reaping in multi-tenant runners

<!-- TODO: Draft section: orphans, zombies, and PGID reaping -->

## 4. what clients and runners should do — `mcp-vuln proxy --sandbox`, `runtime_sandbox.py`

<!-- TODO: Draft section: client and runner teardown, sandboxed proxy -->

## 5. what users can do.

<!-- TODO: Draft section: what users can do. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (FIELD): The author hit these hangs while probing thousands of servers for the catalog, which is why the prober has hard limits.
# Runner-side: mcp-vuln proxy --sandbox and runtime_sandbox.py
```

## How Tools Compare

<!-- Reference or embed table from ./comparison.md -->

## Defenses & What to Do on Monday

1. <!-- Concrete, tool-agnostic action 1 -->
2. <!-- Concrete, tool-agnostic action 2 -->
3. <!-- Optional automation using mcp-fingerprints / mcp-vulnerabilities -->

## References

- [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints)
- [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities)
- <!-- External references to link: python-sdk, typescript-sdk (stdio client lifecycle). -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
