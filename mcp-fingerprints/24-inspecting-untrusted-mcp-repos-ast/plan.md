# Plan — Article #24: Static AST Extraction: Inspecting Untrusted MCP Repositories Without Running Code

- **Article ID:** `#24`
- **Directory:** `mcp-fingerprints/24-inspecting-untrusted-mcp-repos-ast/`
- **Target Audience:** `P2: Product / Feature Developer` (Secondary: `P3: Application Security (AppSec) Engineer`)
- **Target Length:** 1,300 words.
- **Companion Article:** Article #05
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P2: Product / Feature Developer` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Kind of People & Stack:** Full-stack developer wiring `npx -y @scope/some-mcp` or `uvx some-mcp` into Cursor and Claude Code, comfortable reading TypeScript and Python source, with a cloned checkout under `~/review/` and no sandbox in the loop.
- **Working Scenario:** A README advertises a perfect server for the current feature, and the only thing standing between the developer and `npx -y` is an unfamiliar GitHub repo whose install scripts will run as them.
- **Active Task / Goal:** Understand the server's exact tool contract — names, descriptions, input schemas — and spot suspicious shell, filesystem, or network behavior before deciding whether to install.
- **Current Workflow & Day-to-Day Progress:** Skim the README, glance at the entry file, and run it. If it misbehaves, uninstall and move on — which means the review is effectively "trust the publisher."
- **Pain Points & Core Blind Spot:** There is no structured contract to review until the process starts, docstring text is a prompt-injection surface, and `npm install` hooks execute before any manual inspection could happen.
- **How This Article Resolves It:** Clones the repo without installing, runs the modularized `ast_parser/` (Python, TS/JS, Go, Rust, JVM, .NET, PHP, Ruby, Swift) to extract the tool contract statically, builds the same tree into a passport with `PassportBuilder.build_from_source` (`passport/builder.py`) in `mcp-vulnerabilities`, and reviews a red-flag list — shell tools, filesystem tools, network tools, odd descriptions — before the install decision, using a real `modelcontextprotocol/servers` repo as the lab target.
- **Concrete Before → After:**
  - **Before:** `npx -y` executes a stranger's postinstall hook with the developer's full shell environment and credentials.
  - **After:** A static contract and red-flag report reviewed in minutes, with execution deferred until the repo earns it.

---

## 1. Core Idea & Value for Readers

The safety-workflow companion to #05: "read before you `npx`".

## 2. Opening Hook

> "`npx -y` runs a stranger's code. Read it first, and you don't need to execute anything to do that."

## 3. Section-by-Section Outline

1. Risks of install scripts
2. clone without installing
3. extract the tool contract (`ast_parser/`: Python, TS/JS, Go, Rust, JVM, .NET, PHP, Ruby, Swift; then `PassportBuilder.build_from_source` in `mcp-vulnerabilities`)
4. red flags (shell, fs, net tools; odd descriptions)
5. only then decide whether to install.

## 4. Soft Tool Tie-In (LAB)

- **Format:** `LAB`
- **Angle:** Run the AST extraction on a real repo from modelcontextprotocol/servers. The modularized `ast_parser/` now covers 9+ languages/frameworks — Python, TypeScript/JS, Go, Rust, JVM, .NET, PHP, Ruby and Swift — and `PassportBuilder.build_from_source` (`passport/builder.py`) in `mcp-vulnerabilities` turns the same tree into a passport.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - PrefectHQ/fastmcp, typescript-sdk.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
