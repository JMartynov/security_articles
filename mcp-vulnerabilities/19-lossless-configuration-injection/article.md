---
id: 19
title: "Lossless Configuration Injection: Hardening JSONC Agent Configs Against Malicious Overwrites"
directory: mcp-vulnerabilities/19-lossless-configuration-injection
audience: "Tooling authors, IT"
target_length: "1,200 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-11-07
---

# Lossless Configuration Injection: Hardening JSONC Agent Configs Against Malicious Overwrites

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (Configs are part of the security boundary. Tools that rewrite them can quietly delete comments, pins, or `env` restrictions.) -->

## The Hook

<!-- Seed hook from plan: "An 'installer' rewrote my `mcp.json`. My `// DO NOT REMOVE: env allowlist` comment vanished, and the allowlist went with it." -->

## Background

<!-- Brief MCP & security context for Tooling authors, IT -->

## 1. Why JSONC matters

<!-- TODO: Draft section: Why JSONC matters -->

## 2. risks of round-tripping through `json.dump`

<!-- TODO: Draft section: risks of round-tripping through `json.dump` -->

## 3. patching that preserves comments and formatting

<!-- TODO: Draft section: patching that preserves comments and formatting -->

## 4. protecting configs (git-tracked, read-only, diff alerts).

<!-- TODO: Draft section: protecting configs (git-tracked, read-only, diff alerts). -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (SNIPPET): `mcp-fingerprints export-config` as the example of a lossless patcher.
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
- <!-- External references to link: microsoft/vscode (JSONC conventions). -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
