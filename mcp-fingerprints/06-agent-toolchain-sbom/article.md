---
id: 06
title: "Building an Agent Toolchain SBOM: CycloneDX 1.6 & SPDX 2.3 for MCP"
directory: mcp-fingerprints/06-agent-toolchain-sbom
audience: "Compliance, enterprise architects"
target_length: "1,600 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-11-07
---

# Building an Agent Toolchain SBOM: CycloneDX 1.6 & SPDX 2.3 for MCP

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (Why AI tooling belongs in your SBOM, and what an MCP component should look like in one.) -->

## The Hook

<!-- Seed hook from plan: "Your SBOM lists `left-pad`, but not the MCP server that can delete your database." -->

## Background

<!-- Brief MCP & security context for Compliance, enterprise architects -->

## 1. Regulatory drivers (EO 14028, EU CRA)

<!-- TODO: Draft section: Regulatory drivers (EO 14028, EU CRA) -->

## 2. mapping an MCP server to a component (purl, hashes, properties for tools and hints)

<!-- TODO: Draft section: mapping an MCP server to a component (purl, hashes, properties for tools and hints) -->

## 3. CycloneDX vs SPDX

<!-- TODO: Draft section: CycloneDX vs SPDX -->

## 4. joining with OSV advisories.

<!-- TODO: Draft section: joining with OSV advisories. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (SIDEBAR): `mcp-fingerprints export-sbom` produces the components; `mcp-vulnerabilities` supplies the OSV feed to match against.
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
- <!-- External references to link: CycloneDX/specification, spdx/spdx-spec, ossf/osv-schema. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
