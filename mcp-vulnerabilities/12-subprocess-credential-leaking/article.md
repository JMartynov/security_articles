---
id: 12
title: "Subprocess Credential Leaking: Why Your MCP Servers Can Exfiltrate AWS and SSH Keys"
directory: mcp-vulnerabilities/12-subprocess-credential-leaking
audience: "Cloud security"
target_length: "1,400 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-11-07
---

# Subprocess Credential Leaking: Why Your MCP Servers Can Exfiltrate AWS and SSH Keys

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (Stdio servers inherit your shell environment, and that's a lot of trust to hand out by default.) -->

## The Hook

<!-- Seed hook from plan: "`env | wc -l` in my terminal: 84 variables. Every MCP server I start gets all of them." -->

## Background

<!-- Brief MCP & security context for Cloud security -->

## 1. Unix env inheritance

<!-- TODO: Draft section: Unix env inheritance -->

## 2. which secrets typically live in env

<!-- TODO: Draft section: which secrets typically live in env -->

## 3. a harmless PoC that only reads its env

<!-- TODO: Draft section: a harmless PoC that only reads its env -->

## 4. client-side mitigations (an explicit `env` block in the config)

<!-- TODO: Draft section: client-side mitigations (an explicit `env` block in the config) -->

## 5. OS sandboxing.

<!-- TODO: Draft section: OS sandboxing. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (SIDEBAR): The mcp-fingerprints probe sandbox shows the env-scrubbing pattern; `mcp-vuln probe-safe` adds canary-based exfiltration detection. Compare with Docker's secrets management ([COMPARISONS.md §5](COMPARISONS.md#5-runtime-protection--isolation)).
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
- <!-- External references to link: python-sdk (stdio transport), typescript-sdk. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
