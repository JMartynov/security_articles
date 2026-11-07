---
id: 23
title: "Deterministic Canonical Hashing: Proving an MCP Server Hasn't Been Tampered With"
directory: mcp-fingerprints/23-proving-mcp-server-not-tampered
audience: "AppSec engineers"
target_length: "1,300 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-11-07
---

# Deterministic Canonical Hashing: Proving an MCP Server Hasn't Been Tampered With

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (The hands-on companion to #02: a step-by-step implementation with test vectors in Python and TypeScript.) -->

## The Hook

<!-- Seed hook from plan: "Here are 40 lines of Python that tell you if your MCP server changed overnight." -->

## Background

<!-- Brief MCP & security context for AppSec engineers -->

## 1. Write the canonicalizer

<!-- TODO: Draft section: Write the canonicalizer -->

## 2. test vectors

<!-- TODO: Draft section: test vectors -->

## 3. pin a hash

<!-- TODO: Draft section: pin a hash -->

## 4. verify at startup

<!-- TODO: Draft section: verify at startup -->

## 5. handle legitimate updates.

<!-- TODO: Draft section: handle legitimate updates. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (SNIPPET + SIDEBAR): "Or use the ready-made catalog hashes, so you don't have to compute your own baseline."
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
- <!-- External references to link: python-sdk, typescript-sdk. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
