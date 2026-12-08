---
id: 26
title: "Generating AI Toolchain SBOMs: A Practical Guide to CycloneDX and SPDX for MCP"
directory: mcp-fingerprints/26-practical-guide-cyclonedx-spdx-mcp
audience: "Compliance leads"
target_length: "1,300 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# Generating AI Toolchain SBOMs: A Practical Guide to CycloneDX and SPDX for MCP

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (The hands-on companion to #06: generate, validate, and match against advisories.) -->

## The Hook

<!-- Seed hook from plan: "Your auditor asks for an AI-tool SBOM by Friday. Here's how to have it ready by noon." -->

## Background

<!-- Brief MCP & security context for Compliance leads -->

## 1. Export

<!-- TODO: Draft section: Export -->

## 2. validate with the CycloneDX tooling

<!-- TODO: Draft section: validate with the CycloneDX tooling -->

## 3. enrich with OSV

<!-- TODO: Draft section: enrich with OSV -->

## 4. upload to Dependency-Track (or similar)

<!-- TODO: Draft section: upload to Dependency-Track (or similar) -->

## 5. automate it in CI.

<!-- TODO: Draft section: automate it in CI. -->

## Try It Yourself

```bash
# 1) Export an SBOM for every configured server
mcp-fingerprints export-sbom --all --format cyclonedx > mcp-sbom.cdx.json

# 2) Provenance travels with the document: passports carry commit_sha and an
#    optional sigstore attestation, and component PURLs are normalized by
#    normalize_purl() so they match advisory ecosystems.

# 3) Enrich against OSV; provenance.py validates advisory aliases/related
#    cross-references before sync.
mcp-vuln audit --all-clients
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
- <!-- External references to link: CycloneDX/specification, ossf/osv-schema. -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
