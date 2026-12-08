# Plan — Article #32: Implementing Zero-Trust Tooling in Cursor and Claude: An Out-of-Band Verification Blueprint

- **Article ID:** `#32`
- **Directory:** `mcp-vulnerabilities/32-zero-trust-tooling-cursor-claude/`
- **Target Audience:** Security leads
- **Target Length:** 1,800 words.
- **Companion Article:** Article #20
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

The practical blueprint companion to #20.

## 2. Opening Hook

> "A 4-week rollout plan for one team: inventory, baseline, gate, enforce."

## 3. Section-by-Section Outline

1. Week 1 inventory
2. week 2 vulnerability and typosquat audit (`973` advisories as of `2026-12-08`)
3. week 3 baselines and CI gate — `commit_sha` / `sigstore` fields (`models.py`) and `verify-feed` (`attestation/verifier.py`, optional `sigstore` with deterministic `"sha256-manifest"` fallback)
4. week 4 runtime policy — `mcp-vuln proxy --sandbox {docker,subprocess,none} --canary-detection`
5. metrics.

## 4. Soft Tool Tie-In (LAB per week)

- **Format:** `LAB per week`
- **Angle:** Each week uses one of the author's tools, with an alternative named alongside it — inventory, advisory audit, `verify-feed` baseline gate, then `mcp-vuln proxy --sandbox {docker,subprocess,none} --canary-detection` enforcement.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/registry, docker/mcp-gateway, snyk/agent-scan.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
