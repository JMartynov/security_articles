---
id: 03
title: "Tri-Layer Matching: Identifying Unknown MCP Endpoints When SemVer Fails"
directory: mcp-fingerprints/03-tri-layer-matching
audience: "Detection engineers"
target_length: "2,000 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-11-07
---

# Tri-Layer Matching: Identifying Unknown MCP Endpoints When SemVer Fails

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (Exact hashes break on tiny changes. How do you still attribute a server you don't recognize?) -->

## The Hook

<!-- Seed hook from plan: "The hash didn't match anything in the catalog. 0.83 similarity said it was a fork of the Postgres server." -->

## Background

<!-- Brief MCP & security context for Detection engineers -->

## 1. L1 exact O(1) lookup

<!-- TODO: Draft section: L1 exact O(1) lookup -->

## 2. L2 Jaccard over properties, required fields, and types (0.4/0.3/0.3)

<!-- TODO: Draft section: L2 Jaccard over properties, required fields, and types (0.4/0.3/0.3) -->

## 3. L3 capability vector (0.7 topology / 0.3 prompts+resources)

<!-- TODO: Draft section: L3 capability vector (0.7 topology / 0.3 prompts+resources) -->

## 4. choosing a threshold (0.65)

<!-- TODO: Draft section: choosing a threshold (0.65) -->

## 5. failure modes and false positives.

<!-- TODO: Draft section: failure modes and false positives. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (LAB): `mcp-fingerprints match` / `probe --format long` on a lightly modified fork of a reference server.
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
- <!-- External references to link: modelcontextprotocol/servers (example targets), mark3labs/mcp-go. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
