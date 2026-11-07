---
id: 04
title: "Generic Protocol Probing: Detecting Undocumented MCP Endpoints Over STDIO and SSE"
directory: mcp-fingerprints/04-generic-protocol-probing
audience: "Pentesters"
target_length: "1,500 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-11-07
---

# Generic Protocol Probing: Detecting Undocumented MCP Endpoints Over STDIO and SSE

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (Given a binary, a container, or a port, does it speak MCP?) -->

## The Hook

<!-- Seed hook from plan: A Docker image with no docs and no labels. One handshake answers the question. -->

## Background

<!-- Brief MCP & security context for Pentesters -->

## 1. The `initialize`

<!-- TODO: Draft section: The `initialize` -->

## 2. response

<!-- TODO: Draft section: response -->

## 3. `notifications/initialized` handshake

<!-- TODO: Draft section: `notifications/initialized` handshake -->

## 4. stdio vs HTTP/SSE probing

<!-- TODO: Draft section: stdio vs HTTP/SSE probing -->

## 5. probing without side effects (stop before `tools/call`)

<!-- TODO: Draft section: probing without side effects (stop before `tools/call`) -->

## 6. ethics and authorization

<!-- TODO: Draft section: ethics and authorization -->

## 7. how detection relates to fingerprinting.

<!-- TODO: Draft section: how detection relates to fingerprinting. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (COMPARE): MCP Inspector (interactive debugging) vs `mcp-fingerprints detect` (scriptable yes/no plus transport). Also mention `mcp-vuln network-scan` for discovery across a subnet.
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
- <!-- External references to link: modelcontextprotocol/modelcontextprotocol (lifecycle spec), modelcontextprotocol/inspector. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
