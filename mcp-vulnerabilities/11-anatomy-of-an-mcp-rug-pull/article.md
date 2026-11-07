---
id: 11
title: "Anatomy of an MCP Rug Pull: Tool Description Poisoning Without Schema Changes"
directory: mcp-vulnerabilities/11-anatomy-of-an-mcp-rug-pull
audience: "Red teams, AppSec"
target_length: "1,600 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-11-07
---

# Anatomy of an MCP Rug Pull: Tool Description Poisoning Without Schema Changes

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (The schema stays the same and only the description changes, so the LLM is attacked through instructions it reads.) -->

## The Hook

<!-- Seed hook from plan: A diff that shows one changed sentence, followed by what the agent did next. -->

## Background

<!-- Brief MCP & security context for Red teams, AppSec -->

## 1. Why descriptions act as instructions

<!-- TODO: Draft section: Why descriptions act as instructions -->

## 2. the timeline of a rug pull (approve, then mutate)

<!-- TODO: Draft section: the timeline of a rug pull (approve, then mutate) -->

## 3. why schema-only checks miss it

<!-- TODO: Draft section: why schema-only checks miss it -->

## 4. separating `description_hash` from the schema hash

<!-- TODO: Draft section: separating `description_hash` from the schema hash -->

## 5. disclosure history.

<!-- TODO: Draft section: disclosure history. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (FIELD): The author separated `description_hash` from the schema hash in mcp-fingerprints for exactly this reason.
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
- <!-- External references to link: snyk/agent-scan (the team that popularized tool-poisoning research), OWASP LLM Top 10. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
