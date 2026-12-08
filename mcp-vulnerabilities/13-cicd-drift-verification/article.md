---
id: 13
title: "CI/CD Drift Verification: Halting Pipeline Builds on Unauthorized MCP Tool Drift"
directory: mcp-vulnerabilities/13-cicd-drift-verification
audience: "DevSecOps"
target_length: "1,400 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# CI/CD Drift Verification: Halting Pipeline Builds on Unauthorized MCP Tool Drift

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (Treat agent tool contracts like lockfiles: baseline them, diff them, and fail the build on drift.) -->

## The Hook

<!-- Seed hook from plan: "We lock `package-lock.json`. Why don't we lock our agent's tools?" -->

## Background

<!-- Brief MCP & security context for DevSecOps -->

## 1. The lockfile analogy

<!-- TODO: Draft section: The lockfile analogy -->

## 2. what counts as drift (tool added or removed, schema change, description change)

<!-- TODO: Draft section: what counts as drift (tool added or removed, schema change, description change) -->

## 3. severity tiers

<!-- TODO: Draft section: severity tiers -->

## 4. approval workflow

<!-- TODO: Draft section: approval workflow -->

## 5. handling false positives.

<!-- TODO: Draft section: handling false positives. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (COMPARE): Two baseline approaches: `mcp-fingerprints scan-configs --diff --fail-on-drift` for tool contracts, and `mcp-vuln audit --diff --fail-on-drift` for vulnerability posture.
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
- <!-- External references to link: sigstore/cosign (signing baselines). -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
