# Plan — Article #13: CI/CD Drift Verification: Halting Pipeline Builds on Unauthorized MCP Tool Drift

- **Article ID:** `#13`
- **Directory:** `mcp-vulnerabilities/13-cicd-drift-verification/`
- **Target Audience:** `P4: DevSecOps / CI-CD Pipeline Architect` (Primary), `P3: Application Security (AppSec) Engineer` (Secondary)
- **Target Length:** 1,400 words.
- **Companion Article:** Article #25
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P4: DevSecOps / CI-CD Pipeline Architect` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Kind of People & Stack:** Platform/CI engineer maintaining GitHub Actions or GitLab CI across many repos; owns lockfile determinism, SBOM generation, and build gating, and now has committed `.cursor/mcp.json` files flowing through the same pipeline.
- **Working Scenario:** A PR is green on tests and SCA but silently adds, removes, or changes an MCP tool schema; the pipeline has no lockfile for agent tool contracts.
- **Active Task / Goal:** Make MCP tool contracts as deterministic and gated as dependency lockfiles so a drift PR fails the build instead of landing.
- **Current Workflow & Day-to-Day Progress:** Lockfiles plus Dependabot/Snyk catch package drift; nothing diffs the tool contract, so reviewers eyeball the MCP config and CI stays green.
- **Pain Points & Core Blind Spot:** Tool added/removed, schema change, and description change are covered by no existing gate; drift lands silently and only surfaces when an agent misbehaves in staging.
- **How This Article Resolves It:** A lockfile-style baseline diffed in CI — `mcp-fingerprints scan-configs --diff --fail-on-drift` for tool contracts and `mcp-vuln audit --diff --fail-on-drift` for vulnerability posture — with severity tiers and an approval workflow for intentional changes.
- **Concrete Before → After:**
  - **Before:** An MCP tool added or mutated in a PR merges green; the real change is buried in JSON reviewers skip.
  - **After:** CI fails on unauthorized drift, intentional changes require an updated baseline (optionally signed with cosign), and the gate adds seconds to the build.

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
