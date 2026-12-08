---
id: 24
title: "Static AST Extraction: Inspecting Untrusted MCP Repositories Without Running Code"
directory: mcp-fingerprints/24-inspecting-untrusted-mcp-repos-ast
audience: "Security researchers, tool users"
target_length: "1,300 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# Static AST Extraction: Inspecting Untrusted MCP Repositories Without Running Code

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (The safety-workflow companion to #05: "read before you `npx`".) -->

## The Hook

<!-- Seed hook from plan: "`npx -y` runs a stranger's code. Read it first, and you don't need to execute anything to do that." -->

## Background

<!-- Brief MCP & security context for Security researchers, tool users -->

## 1. Risks of install scripts

<!-- TODO: Draft section: Risks of install scripts -->

## 2. clone without installing

<!-- TODO: Draft section: clone without installing -->

## 3. extract the tool contract

<!-- TODO: Draft section: extract the tool contract -->

## 4. red flags (shell, fs, net tools; odd descriptions)

<!-- TODO: Draft section: red flags (shell, fs, net tools; odd descriptions) -->

## 5. only then decide whether to install.

<!-- TODO: Draft section: only then decide whether to install. -->

## Try It Yourself

```bash
# 1) Clone without installing or running anything
git clone --depth 1 https://github.com/modelcontextprotocol/servers /tmp/mcp-servers

# 2) Static extraction. ast_parser/ covers Python, TS/JS, Go, Rust, JVM, .NET,
#    PHP, Ruby and Swift; the tool contract is read from source, nothing executes.
mcp-fingerprints detect --format text

# 3) PassportBuilder.build_from_source (passport/builder.py) builds the passport
#    from that tree in mcp-vulnerabilities, before you ever run the server.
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
- <!-- External references to link: PrefectHQ/fastmcp, typescript-sdk. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
