# Plan — Article #24: Static AST Extraction: Inspecting Untrusted MCP Repositories Without Running Code

- **Article ID:** `#24`
- **Directory:** `mcp-fingerprints/24-inspecting-untrusted-mcp-repos-ast/`
- **Target Audience:** Security researchers, tool users
- **Target Length:** 1,300 words.
- **Companion Article:** Article #05
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

The safety-workflow companion to #05: "read before you `npx`".

## 2. Opening Hook

> "`npx -y` runs a stranger's code. Read it first, and you don't need to execute anything to do that."

## 3. Section-by-Section Outline

1. Risks of install scripts
2. clone without installing
3. extract the tool contract
4. red flags (shell, fs, net tools; odd descriptions)
5. only then decide whether to install.

## 4. Soft Tool Tie-In (LAB)

- **Format:** `LAB`
- **Angle:** Run the AST extraction on a real repo from modelcontextprotocol/servers.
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
