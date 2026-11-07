---
id: 14
title: "Ecosystem Typosquatting in MCP Registries: Lessons from 5,000+ Cataloged Servers"
directory: mcp-vulnerabilities/14-ecosystem-typosquatting
audience: "Threat researchers, maintainers"
target_length: "1,800 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-11-07
---

# Ecosystem Typosquatting in MCP Registries: Lessons from 5,000+ Cataloged Servers

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (Lookalike package names across npm, PyPI, and crates, plus AI-hallucinated package names.) -->

## The Hook

<!-- Seed hook from plan: "An LLM suggested installing `mcp-server-postgress`. Does that package exist, and who owns it?" -->

## Background

<!-- Brief MCP & security context for Threat researchers, maintainers -->

## 1. Methods (edit distance, homoglyphs, scope confusion)

<!-- TODO: Draft section: Methods (edit distance, homoglyphs, scope confusion) -->

## 2. findings from the catalog data

<!-- TODO: Draft section: findings from the catalog data -->

## 3. slopsquatting via hallucinated names

<!-- TODO: Draft section: slopsquatting via hallucinated names -->

## 4. defenses.

<!-- TODO: Draft section: defenses. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (DATA + LAB): Name-collision data from the mcp-fingerprints catalog; `mcp-vuln audit-typosquat --config …` as the reader lab.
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
- <!-- External references to link: modelcontextprotocol/registry, modelcontextprotocol/servers. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
