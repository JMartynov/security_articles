---
id: 16
title: "The Confused Deputy Dilemma in MCP Remote Gateways and OAuth 2.1"
directory: mcp-vulnerabilities/16-confused-deputy-oauth
audience: "IAM, API architects"
target_length: "1,800 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-11-07
---

# The Confused Deputy Dilemma in MCP Remote Gateways and OAuth 2.1

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (Proxies that hold static client credentials can end up acting for the wrong user.) -->

## The Hook

<!-- Seed hook from plan: "The gateway had one OAuth client ID. It served 400 users." -->

## Background

<!-- Brief MCP & security context for IAM, API architects -->

## 1. Confused deputy explained

<!-- TODO: Draft section: Confused deputy explained -->

## 2. the spec's authorization requirements (OAuth 2.1, PKCE, per-client consent)

<!-- TODO: Draft section: the spec's authorization requirements (OAuth 2.1, PKCE, per-client consent) -->

## 3. common gateway mistakes

<!-- TODO: Draft section: common gateway mistakes -->

## 4. token audience binding

<!-- TODO: Draft section: token audience binding -->

## 5. checklist.

<!-- TODO: Draft section: checklist. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (SIDEBAR): `mcp-vuln network-scan` finds unauthenticated remote listeners. Keep it to one paragraph.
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
- <!-- External references to link: modelcontextprotocol/modelcontextprotocol (authorization and security best-practices docs), docker/mcp-gateway. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
