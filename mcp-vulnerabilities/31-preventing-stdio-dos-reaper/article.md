---
id: 31
title: "Preventing Stdio DoS: Managing Buffer Ceilings and Zombie Processes in AI Agent Workstations"
directory: mcp-vulnerabilities/31-preventing-stdio-dos-reaper
audience: "Systems programmers"
target_length: "1,100 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-11-07
---

# Preventing Stdio DoS: Managing Buffer Ceilings and Zombie Processes in AI Agent Workstations

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (The implementation companion to #17.) -->

## The Hook

<!-- Seed hook from plan: "Here's a two-stage reaper, and here's why one stage isn't enough." -->

## Background

<!-- Brief MCP & security context for Systems programmers -->

## 1. Bounded reader threads

<!-- TODO: Draft section: Bounded reader threads -->

## 2. timeouts

<!-- TODO: Draft section: timeouts -->

## 3. SIGTERM, then a grace period, then SIGKILL

<!-- TODO: Draft section: SIGTERM, then a grace period, then SIGKILL -->

## 4. process groups

<!-- TODO: Draft section: process groups -->

## 5. tests.

<!-- TODO: Draft section: tests. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (SNIPPET): Walk through the `runtime_sandbox.py` pattern.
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
- <!-- External references to link: python-sdk. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
