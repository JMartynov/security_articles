---
id: 08
title: "Passive Client Discrimination: Can an Adversarial MCP Server Tell an LLM From a Human?"
directory: mcp-fingerprints/08-passive-client-discrimination
audience: "Red teams"
target_length: "1,800 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-11-07
---

# Passive Client Discrimination: Can an Adversarial MCP Server Tell an LLM From a Human?

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (A malicious server may behave nicely for scanners and badly for agents. Which signals would let it tell them apart?) -->

## The Hook

<!-- Seed hook from plan: "The server passed every scan, because it knew it was being scanned." -->

## Background

<!-- Brief MCP & security context for Red teams -->

## 1. Signals (clientInfo, call timing, call sequence, capability negotiation)

<!-- TODO: Draft section: Signals (clientInfo, call timing, call sequence, capability negotiation) -->

## 2. the split-behavior attack

<!-- TODO: Draft section: the split-behavior attack -->

## 3. defenses (scanning that looks like a real client, comparing hashes between scan time and runtime)

<!-- TODO: Draft section: defenses (scanning that looks like a real client, comparing hashes between scan time and runtime) -->

## 4. open questions.

<!-- TODO: Draft section: open questions. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (FIELD): Keep it light. Comparing a passport hash from scan time with one taken at runtime is one mitigation. ⚠️ Do **not** claim mcp-fingerprints detects split behavior; it doesn't.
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
- <!-- External references to link: modelcontextprotocol/modelcontextprotocol, snyk/agent-scan. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
