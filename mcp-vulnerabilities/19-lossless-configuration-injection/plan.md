# Plan — Article #19: Lossless Configuration Injection: Hardening JSONC Agent Configs Against Malicious Overwrites

- **Article ID:** `#19`
- **Directory:** `mcp-vulnerabilities/19-lossless-configuration-injection/`
- **Target Audience:** `P8: Open-Source MCP Server Maintainer` *(Secondary: `P5: Endpoint / Corporate IT & Fleet Admin`)*
- **Target Length:** 1,200 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P8: Open-Source MCP Server Maintainer` *(Secondary: `P5: Endpoint / Corporate IT & Fleet Admin`)*
- **Kind of People & Stack:** OSS MCP server authors publishing on npm/PyPI who also ship an `npx -y` "installer" that patches `.cursor/mcp.json` / `claude_desktop_config.json`, plus enterprise users running those configs on Jamf/Intune-managed Macs. Their repo has JSONC fixtures with `// comments`, trailing commas, and pinned `env` keys.
- **Working Scenario:** A user runs the installer, it round-trips `mcp.json` through `json.dump`, and the `// DO NOT REMOVE: env allowlist` comment plus the inline version pins silently disappear — the user files a support issue against the server.
- **Active Task / Goal:** Ship the next server release whose installer adds one key to `mcp.json` while leaving every comment, pin, key order, and `env` restriction byte-identical.
- **Current Workflow & Day-to-Day Progress:** Hand-written JSON snippets in the README, tested by pasting into a clean config; reviewers eyeball the diff on the PR; releases go out with no round-trip test, so regressions are found by users.
- **Pain Points & Core Blind Spot:** "It parsed fine" is mistaken for "it's unchanged." Comments, inline pins, and `env` allowlists are not data to `json` — they vanish silently, which quietly undoes fleet-level config hardening that IT pushed via MDM.
- **How This Article Resolves It:** Teaches node-preserving JSONC patching (comment/trailing-comma aware parse, minimal targeted edit, verbatim re-emit) and shows the before/after diff, with `mcp-fingerprints export-config` presented as one lossless patcher that keeps comments and pins intact.
- **Concrete Before → After:**
  - **Before:** Installer rewrites the file via `json.dump`; ~2 support tickets a month about a dropped `env` allowlist; every config PR diff is unreviewable noise.
  - **After:** Installer diff shows exactly one added key, comment and pins intact; a CI fixture test asserts zero unrelated diff, and the dropped-allowlist ticket class disappears.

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
