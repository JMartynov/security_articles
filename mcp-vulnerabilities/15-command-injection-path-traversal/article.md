---
id: 15
title: "Command Injection & Path Traversal via Unsanitized STDIO Transports"
directory: mcp-vulnerabilities/15-command-injection-path-traversal
audience: "Vulnerability researchers"
target_length: "2,000 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# Command Injection & Path Traversal via Unsanitized STDIO Transports

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (Classic CWE-77, CWE-78, and CWE-22 bugs, now reachable through an LLM's arguments.) -->

## The Hook

<!-- Seed hook from plan: A one-line tool handler, and the prompt that turns it into RCE. -->

## Background

<!-- Brief MCP & security context for Vulnerability researchers -->

## 1. Vulnerable patterns (`shell=True`, `exec`, unchecked `path.join`)

<!-- TODO: Draft section: Vulnerable patterns (`shell=True`, `exec`, unchecked `path.join`) -->

## 2. why an LLM makes a good fuzzer

<!-- TODO: Draft section: why an LLM makes a good fuzzer -->

## 3. real advisories

<!-- TODO: Draft section: real advisories -->

## 4. fixed versions of the patterns

<!-- TODO: Draft section: fixed versions of the patterns -->

## 5. reachability analysis.

<!-- TODO: Draft section: reachability analysis. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (DATA + LAB): CWE breakdown from the mcp-vulnerabilities DB; `mcp-vuln audit-transitive --reachable-only` and `mcp-vuln lookup <CVE>`.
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
- <!-- External references to link: modelcontextprotocol/servers (filesystem server advisories, e.g. CVE-2025-53109; verify the details first), punkpeye/mcp-remote (CVE-2025-6514). -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
