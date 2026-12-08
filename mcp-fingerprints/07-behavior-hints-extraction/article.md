---
id: 07
title: "Behavior Hints Extraction: Mining `destructiveHint` and `readOnlyHint`"
directory: mcp-fingerprints/07-behavior-hints-extraction
audience: "AI safety engineers"
target_length: "1,400 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# Behavior Hints Extraction: Mining `destructiveHint` and `readOnlyHint`

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (The MCP tool annotations are useful, but they're only hints. How do you use them without trusting them blindly?) -->

## The Hook

<!-- Seed hook from plan: "Can a tool that's literally named `delete_repository` claim `readOnlyHint: true`? Yes it can." -->

## Background

<!-- Brief MCP & security context for AI safety engineers -->

## 1. What the four hints mean

<!-- TODO: Draft section: What the four hints mean -->

## 2. how often servers actually declare them

<!-- TODO: Draft section: how often servers actually declare them -->

## 3. policy uses (auto-approve read-only, confirm destructive)

<!-- TODO: Draft section: policy uses (auto-approve read-only, confirm destructive) -->

## 4. spotting a lying hint (name and description heuristics)

<!-- TODO: Draft section: spotting a lying hint (name and description heuristics) -->

## 5. spec guidance that hints are untrusted.

<!-- TODO: Draft section: spec guidance that hints are untrusted. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (DATA): Hint-adoption stats pulled from the catalog snapshot. State the date and the count.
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
- <!-- External references to link: modelcontextprotocol/modelcontextprotocol (tool annotations). -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
