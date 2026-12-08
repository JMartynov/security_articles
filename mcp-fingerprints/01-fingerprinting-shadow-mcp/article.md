---
id: 01
title: "Fingerprinting Shadow MCP: How to Audit 14+ AI Agents Across Your Developer Fleet"
directory: mcp-fingerprints/01-fingerprinting-shadow-mcp
audience: "SecOps, IT admins"
target_length: "1,800 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# Fingerprinting Shadow MCP: How to Audit 14+ AI Agents Across Your Developer Fleet

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (Developers install MCP servers in Cursor, Claude Desktop, Claude Code, Windsurf, Zed, and others, and the configs end up scattered across a dozen dotfiles. Nobody has the full inventory.) -->

## The Hook

<!-- Seed hook from plan: "I counted the MCP servers on my own laptop. I'd forgotten about seven of them." -->

## Background

<!-- Brief MCP & security context for SecOps, IT admins -->

## 1. Where each client keeps its config (table of paths)

<!-- TODO: Draft section: Where each client keeps its config (table of paths) -->

## 2. why shadow MCP matters (unreviewed code running under your user account)

<!-- TODO: Draft section: why shadow MCP matters (unreviewed code running under your user account) -->

## 3. building an inventory

<!-- TODO: Draft section: building an inventory -->

## 4. turning it into a fleet-wide report

<!-- TODO: Draft section: turning it into a fleet-wide report -->

## 5. policy suggestions.

<!-- TODO: Draft section: policy suggestions. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (FIELD + LAB): Open with the author's own laptop audit, done with `mcp-fingerprints scan-configs --no-probe-live --scan-global`. Readers get a 2-command lab.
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
- <!-- External references to link: modelcontextprotocol/servers, microsoft/vscode, snyk/agent-scan. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
