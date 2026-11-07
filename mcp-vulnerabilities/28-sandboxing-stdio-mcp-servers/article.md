---
id: 28
title: "Child Process Secrets Leak: How to Sandbox Stdio MCP Servers to Protect AWS and SSH Keys"
directory: mcp-vulnerabilities/28-sandboxing-stdio-mcp-servers
audience: "Cloud security, devs"
target_length: "1,300 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-11-07
---

# Child Process Secrets Leak: How to Sandbox Stdio MCP Servers to Protect AWS and SSH Keys

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (The implementation companion to #12.) -->

## The Hook

<!-- Seed hook from plan: "Deny-list or allow-list for env vars? (Use an allow-list. Here's why.)" -->

## Background

<!-- Brief MCP & security context for Cloud security, devs -->

## 1. Deny-list vs allow-list

<!-- TODO: Draft section: Deny-list vs allow-list -->

## 2. per-server `env` blocks

<!-- TODO: Draft section: per-server `env` blocks -->

## 3. containers and OS sandboxes (seatbelt, bubblewrap)

<!-- TODO: Draft section: containers and OS sandboxes (seatbelt, bubblewrap) -->

## 4. verifying that the sandbox works.

<!-- TODO: Draft section: verifying that the sandbox works. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (SNIPPET): Show `sanitize_environment()` as a deny-list example and point out its limits. That honesty helps credibility.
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
- <!-- External references to link: docker/mcp-gateway (container isolation), python-sdk. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
