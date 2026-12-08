---
id: 21
title: "The Developer's Guide to MCP Security: How to Safely Audit and Manage Your AI Tools"
directory: mcp-fingerprints/21-developers-guide-to-mcp-security
audience: "Everyday developers"
target_length: "1,200 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# The Developer's Guide to MCP Security: How to Safely Audit and Manage Your AI Tools

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (A friendly entry point to the series: a 5-minute workstation checkup for everyday developers.) -->

## The Hook

<!-- Seed hook from plan: "You audit your npm dependencies. Have you ever audited your AI agent's tools?" -->

## Background

<!-- Brief MCP & security context for Everyday developers -->

## 1. 3 risks in plain words

<!-- TODO: Draft section: 3 risks in plain words -->

## 2. checkup step 1: inventory

<!-- TODO: Draft section: checkup step 1: inventory -->

## 3. step 2: check known vulnerabilities

<!-- TODO: Draft section: step 2: check known vulnerabilities -->

## 4. step 3: baseline

<!-- TODO: Draft section: step 3: baseline -->

## 5. habits to keep

<!-- TODO: Draft section: habits to keep -->

## 6. links into the deeper articles.

<!-- TODO: Draft section: links into the deeper articles. -->

## Try It Yourself

```bash
# 1) Inventory what your agent can actually call
mcp-fingerprints interactive          # servers configured across your clients
./demo.sh                             # sandboxed, interactive walkthrough of the CLI

# 2) Check those servers against known advisories (as of 2026-12-08: ~973 OSV
#    advisories covering 6,666 passports)
mcp-vuln audit --all-clients

# Prefer a UI over flags? The mcp-vuln TUI cockpit (audit/tui.py) renders the
# same real OSV advisories interactively.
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
- <!-- External references to link: modelcontextprotocol/servers, OWASP LLM Top 10. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
