---
id: 30
title: "Hardening JSON-RPC 2.0: Defending MCP Against ID Reflection Spoofing and Out-of-Order Handshakes"
directory: mcp-vulnerabilities/30-hardening-jsonrpc-handshake
audience: "AppSec, SDK authors"
target_length: "1,400 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# Hardening JSON-RPC 2.0: Defending MCP Against ID Reflection Spoofing and Out-of-Order Handshakes

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (Protocol-level strictness as a security control.) -->

## The Hook

<!-- Seed hook from plan: "The server answered request #7 with the response for #3. The client accepted it." -->

## Background

<!-- Brief MCP & security context for AppSec, SDK authors -->

## 1. JSON-RPC rules

<!-- TODO: Draft section: JSON-RPC rules -->

## 2. MCP lifecycle ordering

<!-- TODO: Draft section: MCP lifecycle ordering -->

## 3. attacks enabled by loose clients

<!-- TODO: Draft section: attacks enabled by loose clients -->

## 4. a conformance test suite.

<!-- TODO: Draft section: a conformance test suite. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (LAB): Run `mcp-fingerprints validate-protocol "<cmd>"` against servers.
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
- <!-- External references to link: modelcontextprotocol/modelcontextprotocol (lifecycle), modelcontextprotocol/inspector. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
