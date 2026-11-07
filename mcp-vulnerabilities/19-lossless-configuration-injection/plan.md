# Plan — Article #19: Lossless Configuration Injection: Hardening JSONC Agent Configs Against Malicious Overwrites

- **Article ID:** `#19`
- **Directory:** `mcp-vulnerabilities/19-lossless-configuration-injection/`
- **Target Audience:** Tooling authors, IT
- **Target Length:** 1,200 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

Configs are part of the security boundary. Tools that rewrite them can quietly delete comments, pins, or `env` restrictions.

## 2. Opening Hook

> "An 'installer' rewrote my `mcp.json`. My `// DO NOT REMOVE: env allowlist` comment vanished, and the allowlist went with it."

## 3. Section-by-Section Outline

1. Why JSONC matters
2. risks of round-tripping through `json.dump`
3. patching that preserves comments and formatting
4. protecting configs (git-tracked, read-only, diff alerts).

## 4. Soft Tool Tie-In (SNIPPET)

- **Format:** `SNIPPET`
- **Angle:** `mcp-fingerprints export-config` as the example of a lossless patcher.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - microsoft/vscode (JSONC conventions).

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
