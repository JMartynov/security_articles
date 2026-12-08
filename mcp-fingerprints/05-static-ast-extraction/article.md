---
id: 05
title: "Static AST Extraction: Reconstructing MCP Tool Contracts Across 10 Languages Without Code Execution"
directory: mcp-fingerprints/05-static-ast-extraction
audience: "Static-analysis engineers"
target_length: "2,200 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# Static AST Extraction: Reconstructing MCP Tool Contracts Across 10 Languages Without Code Execution

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (A survey of how each framework declares its tools, and how to read those declarations without running anything.) -->

## The Hook

<!-- Seed hook from plan: One tool, written six ways: FastMCP decorator, Zod, `mcp.NewTool`, `#[tool]`, `@Tool`, `[McpServerTool]`. -->

## Background

<!-- Brief MCP & security context for Static-analysis engineers -->

## 1. Gallery of declaration patterns

<!-- TODO: Draft section: Gallery of declaration patterns -->

## 2. parsing strategy per language

<!-- TODO: Draft section: parsing strategy per language -->

## 3. docstring parameter parsing (Google/Sphinx/NumPy)

<!-- TODO: Draft section: docstring parameter parsing (Google/Sphinx/NumPy) -->

## 4. limits (dynamic registration, codegen)

<!-- TODO: Draft section: limits (dynamic registration, codegen) -->

## 5. accuracy vs live probing.

<!-- TODO: Draft section: accuracy vs live probing. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (SNIPPET): `parse_mcp_source_code(code, language=...)` as the running example.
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
- <!-- External references to link: PrefectHQ/fastmcp, typescript-sdk, mark3labs/mcp-go, rust-sdk, spring-projects/spring-ai, csharp-sdk. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
