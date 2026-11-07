# Plan — Article #13: CI/CD Drift Verification: Halting Pipeline Builds on Unauthorized MCP Tool Drift

- **Article ID:** `#13`
- **Directory:** `mcp-vulnerabilities/13-cicd-drift-verification/`
- **Target Audience:** DevSecOps
- **Target Length:** 1,400 words.
- **Companion Article:** Article #25
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

Treat agent tool contracts like lockfiles: baseline them, diff them, and fail the build on drift.

## 2. Opening Hook

> "We lock `package-lock.json`. Why don't we lock our agent's tools?"

## 3. Section-by-Section Outline

1. The lockfile analogy
2. what counts as drift (tool added or removed, schema change, description change)
3. severity tiers
4. approval workflow
5. handling false positives.

## 4. Soft Tool Tie-In (COMPARE)

- **Format:** `COMPARE`
- **Angle:** Two baseline approaches: `mcp-fingerprints scan-configs --diff --fail-on-drift` for tool contracts, and `mcp-vuln audit --diff --fail-on-drift` for vulnerability posture.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - sigstore/cosign (signing baselines).

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
