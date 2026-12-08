---
id: 18
title: "Unicode Control Byte Scrubbing: Preventing Prompt-Injection Obfuscation in MCP Markdown Tables"
directory: mcp-vulnerabilities/18-unicode-control-byte-scrubbing
audience: "LLM security"
target_length: "1,400 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# Unicode Control Byte Scrubbing: Preventing Prompt-Injection Obfuscation in MCP Markdown Tables

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (Invisible characters hide instructions from human reviewers, but the model still reads them.) -->

## The Hook

<!-- Seed hook from plan: Two tool descriptions that render identically. One contains a hidden instruction. -->

## Background

<!-- Brief MCP & security context for LLM security -->

## 1. C0 controls, ANSI escapes, zero-width and bidi characters

<!-- TODO: Draft section: C0 controls, ANSI escapes, zero-width and bidi characters -->

## 2. how rendering hides them

<!-- TODO: Draft section: how rendering hides them -->

## 3. how the model sees them

<!-- TODO: Draft section: how the model sees them -->

## 4. detection

<!-- TODO: Draft section: detection -->

## 5. note that ASCII-only scrubbing misses zero-width and bidi characters.

<!-- TODO: Draft section: note that ASCII-only scrubbing misses zero-width and bidi characters. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (COMPARE): The mcp-fingerprints sanitizer works at the byte level (C0 controls); snyk/agent-scan and cisco mcp-scanner do semantic detection. Be clear about what each one does **not** catch, e.g. the sanitizer misses zero-width and bidi characters.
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
- <!-- External references to link: OWASP LLM Top 10; Unicode TR36 (security considerations). -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
