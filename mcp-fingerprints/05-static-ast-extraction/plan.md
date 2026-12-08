# Plan — Article #05: Static AST Extraction: Reconstructing MCP Tool Contracts Across 10 Languages Without Code Execution

- **Article ID:** `#05`
- **Directory:** `mcp-fingerprints/05-static-ast-extraction/`
- **Target Audience:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P1: AI Platform / Agent Engineer`)* — static-analysis engineers
- **Target Length:** 2,200 words.
- **Companion Article:** Article #24
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Kind of People & Stack:** AppSec engineers owning PR gates, SAST/SCA, and security reviews across 20–200 repos, now facing MCP servers written with FastMCP, the TypeScript/Zod SDK, `mcp.NewTool`, the Rust SDK, Spring AI, and the C# SDK; the modularized `ast_parser/` package and `parse_mcp_source_code(code, language=...)` are the running example.
- **Working Scenario:** A PR adds a new MCP server in a language your SAST rules don't model, and reviewing it means either hand-reading six declaration styles or running untrusted code to enumerate tools.
- **Active Task / Goal:** Reconstruct the server's tool contracts — names, parameters, descriptions — across 9+ languages/frameworks without executing a line, before the PR merges.
- **Current Workflow & Day-to-Day Progress:** Traditional SAST/SCA understands imports and dependencies, not framework-level tool declarations; reviewers fall back to per-language manual reading, so the gate is inconsistent from repo to repo.
- **Pain Points & Core Blind Spot:** Every framework declares tools differently (FastMCP decorator, Zod, `mcp.NewTool`, `#[tool]`, `@Tool`, `[McpServerTool]`), docstrings carry parameter semantics in Google/Sphinx/NumPy styles, and dynamic registration or codegen defeats naive static reading — so the very contract an attacker targets is invisible to review.
- **How This Article Resolves It:** A gallery of declaration patterns, a per-language parsing strategy (Python, TypeScript/JS, Go, Rust, JVM, .NET, PHP, Ruby, Swift), docstring parameter parsing for the three common styles, and an honest limits section (dynamic registration, codegen) with accuracy measured against live probing; agent engineers reuse the same extraction for schema verification.
- **Concrete Before → After:**
  - **Before:** Cross-language MCP review is manual and inconsistent, or requires executing untrusted code just to see the tool list.
  - **After:** Tool contracts are extracted statically in the PR for every supported language, with documented limits so the gate is trusted where it applies.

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
