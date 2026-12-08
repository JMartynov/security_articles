---
id: 22
title: "Architecture Deep Dive: Why Out-of-Band Integrity Beats Inline Proxies for AI Agents"
directory: mcp-fingerprints/22-out-of-band-integrity-vs-inline-proxies
audience: "Architects"
target_length: "1,800 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# Architecture Deep Dive: Why Out-of-Band Integrity Beats Inline Proxies for AI Agents

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (An honest look at the tradeoffs. Proxies and out-of-band checks catch different things.) -->

## The Hook

<!-- Seed hook from plan: "Every security proxy I added broke SSE streaming. So I stopped putting things inline." -->

## Background

<!-- Brief MCP & security context for Architects -->

## 1. Inline proxy pros and cons (latency, streaming, single point of failure)

<!-- TODO: Draft section: Inline proxy pros and cons (latency, streaming, single point of failure) -->

## 2. out-of-band pros and cons (no runtime enforcement)

<!-- TODO: Draft section: out-of-band pros and cons (no runtime enforcement) -->

## 3. a hybrid design

<!-- TODO: Draft section: a hybrid design -->

## 4. decision matrix.

<!-- TODO: Draft section: decision matrix. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (COMPARE): mcp-fingerprints is out-of-band; `mcp-vuln proxy` is inline; docker/mcp-gateway is the mature inline/isolation reference. Use [COMPARISONS.md §5](COMPARISONS.md#5-runtime-protection--isolation).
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
- <!-- External references to link: docker/mcp-gateway (inline example), snyk/agent-scan. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
