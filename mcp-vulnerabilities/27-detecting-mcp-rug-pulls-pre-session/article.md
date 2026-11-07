---
id: 27
title: "Detecting MCP Rug Pulls: How to Catch Poisoned Tool Descriptions Before Your Agent Runs"
directory: mcp-vulnerabilities/27-detecting-mcp-rug-pulls-pre-session
audience: "AppSec"
target_length: "1,300 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-11-07
---

# Detecting MCP Rug Pulls: How to Catch Poisoned Tool Descriptions Before Your Agent Runs

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (The defense-code companion to #11.) -->

## The Hook

<!-- Seed hook from plan: "A pre-session hook that refuses to start when a description has changed." -->

## Background

<!-- Brief MCP & security context for AppSec -->

## 1. Capture passports

<!-- TODO: Draft section: Capture passports -->

## 2. compare at startup

<!-- TODO: Draft section: compare at startup -->

## 3. alert by severity

<!-- TODO: Draft section: alert by severity -->

## 4. workflow for approving legitimate updates.

<!-- TODO: Draft section: workflow for approving legitimate updates. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (SNIPPET + COMPARE): `compare_passports_for_drift()`, compared fairly with tool pinning in agent-scan.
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
- <!-- External references to link: snyk/agent-scan (alternative approach: tool pinning). -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
