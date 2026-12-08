# Plan — Article #05: Static AST Extraction: Reconstructing MCP Tool Contracts Across 10 Languages Without Code Execution

- **Article ID:** `#05`
- **Directory:** `mcp-fingerprints/05-static-ast-extraction/`
- **Target Audience:** Static-analysis engineers
- **Target Length:** 2,200 words.
- **Companion Article:** Article #24
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

A survey of how each framework declares its tools, and how to read those declarations without running anything — now via the modularized `ast_parser/` package covering 9+ languages/frameworks.

## 2. Opening Hook

> One tool, written six ways: FastMCP decorator, Zod, `mcp.NewTool`, `#[tool]`, `@Tool`, `[McpServerTool]`.

## 3. Section-by-Section Outline

1. Gallery of declaration patterns
2. parsing strategy per language (Python, TypeScript/JS, Go, Rust, JVM, .NET, PHP, Ruby, Swift)
3. docstring parameter parsing (Google/Sphinx/NumPy)
4. limits (dynamic registration, codegen)
5. accuracy vs live probing.

## 4. Soft Tool Tie-In (SNIPPET)

- **Format:** `SNIPPET`
- **Angle:** `parse_mcp_source_code(code, language=...)` as the running example.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - PrefectHQ/fastmcp, typescript-sdk, mark3labs/mcp-go, rust-sdk, spring-projects/spring-ai, csharp-sdk.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
