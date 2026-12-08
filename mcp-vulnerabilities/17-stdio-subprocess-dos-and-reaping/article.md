---
id: 17
title: "Zombie Processes and Pipe Deadlocks: Subprocess DoS Vectors in Developer IDEs"
directory: mcp-vulnerabilities/17-zombie-processes-pipe-deadlocks
audience: "Systems programmers"
target_length: "1,300 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# Zombie Processes and Pipe Deadlocks: Subprocess DoS Vectors in Developer IDEs

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (Buggy or hostile servers can freeze your IDE by flooding stdout or refusing to exit.) -->

## The Hook

<!-- Seed hook from plan: "My editor froze. `ps` showed 37 orphaned MCP processes." -->

## Background

<!-- Brief MCP & security context for Systems programmers -->

## 1. Pipe buffer mechanics

<!-- TODO: Draft section: Pipe buffer mechanics -->

## 2. full-pipe deadlocks

<!-- TODO: Draft section: full-pipe deadlocks -->

## 3. orphans and zombies

<!-- TODO: Draft section: orphans and zombies -->

## 4. what clients should do

<!-- TODO: Draft section: what clients should do -->

## 5. what users can do.

<!-- TODO: Draft section: what users can do. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (FIELD): The author hit these hangs while probing thousands of servers for the catalog, which is why the prober has hard limits.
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
