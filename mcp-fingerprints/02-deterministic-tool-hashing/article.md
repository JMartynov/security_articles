---
id: 02
title: "Deterministic Tool Hashing: Preventing Order-Dependence Flaws in Agent Schema Verification"
directory: mcp-fingerprints/02-deterministic-tool-hashing
audience: "AI engineers, architects"
target_length: "1,500 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# Deterministic Tool Hashing: Preventing Order-Dependence Flaws in Agent Schema Verification

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (Naive `sha256(json.dumps(tools))` breaks across runtimes because key order, whitespace, and tool order all differ.) -->

## The Hook

<!-- Seed hook from plan: Two identical servers, one in Python and one in TypeScript, produce two different hashes. Shown live. -->

## Background

<!-- Brief MCP & security context for AI engineers, architects -->

## 1. Demo of the flaw

<!-- TODO: Draft section: Demo of the flaw -->

## 2. canonicalization rules (sort keys, required fields, types; strip whitespace)

<!-- TODO: Draft section: canonicalization rules (sort keys, required fields, types; strip whitespace) -->

## 3. toolset hash = sorted per-tool hashes joined

<!-- TODO: Draft section: toolset hash = sorted per-tool hashes joined -->

## 4. the tradeoff: why `description_hash` is kept separate

<!-- TODO: Draft section: the tradeoff: why `description_hash` is kept separate -->

## 5. test vectors.

<!-- TODO: Draft section: test vectors. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (SNIPPET): Use `canonicalizer.py` as the reference implementation and link to its invariant tests.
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
- <!-- External references to link: python-sdk, typescript-sdk; RFC 8785 (JCS) as prior art. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
