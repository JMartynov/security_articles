---
id: 25
title: "Step-by-Step: Adding an MCP Security Drift Gate to GitHub Actions"
directory: mcp-vulnerabilities/25-github-actions-mcp-drift-gate
audience: "DevOps"
target_length: "1,100 words."
status: Planned
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# Step-by-Step: Adding an MCP Security Drift Gate to GitHub Actions

> **TL;DR** — <!-- TODO: 2–3 sentences summarizing the problem, key insight, and actionable takeaway (The copy-paste companion to #13.) -->

## The Hook

<!-- Seed hook from plan: "Here are 25 lines of YAML that stop a poisoned tool from reaching `main`." -->

## Background

<!-- Brief MCP & security context for DevOps -->

## 1. Workflow file

<!-- TODO: Draft section: Workflow file -->

## 2. creating the baseline

<!-- TODO: Draft section: creating the baseline -->

## 3. the PR check

<!-- TODO: Draft section: the PR check -->

## 4. posting the drift report as a PR comment

<!-- TODO: Draft section: posting the drift report as a PR comment -->

## 5. the approval flow when drift is legitimate.

<!-- TODO: Draft section: the approval flow when drift is legitimate. -->

## Try It Yourself

```bash
# TODO: Add reproducible 2-3 command reader lab
# Tie-in (LAB): A complete workflow that uses `mcp-fingerprints` and `mcp-vuln`.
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
- <!-- External references to link: actions docs; sigstore/cosign (optional baseline signing). -->

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
