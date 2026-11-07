---
id: 29
title: "Neutralizing Invisible Prompt Injections: Stripping C0 Control Bytes in MCP Tool Schemas"
directory: mcp-vulnerabilities/29-stripping-c0-control-bytes
audience: "LLM security"
target_length: "1,100 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-11-07
---

# Neutralizing Invisible Prompt Injections: Stripping C0 Control Bytes in MCP Tool Schemas

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (The implementation companion to #18.) -->

## The Hook

<!-- Seed hook from plan: "A regex that preserves CJK text, emoji, and newlines while removing everything else that's invisible and dangerous." -->

## Background

<!-- Brief MCP & security context for LLM security -->

## 1. Character classes

<!-- TODO: Draft section: Character classes -->

## 2. the regex and its rationale

<!-- TODO: Draft section: the regex and its rationale -->

## 3. extending it to zero-width and bidi characters

<!-- TODO: Draft section: extending it to zero-width and bidi characters -->

## 4. tests

<!-- TODO: Draft section: tests -->

## 5. where to put the check in the pipeline.

<!-- TODO: Draft section: where to put the check in the pipeline. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (SNIPPET): `sanitize_tool_definition()` for the byte level. For the semantic level, name the third-party scanners (Snyk, Cisco) but don't promote them.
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
- <!-- External references to link: Unicode TR36. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
