# Plan — Article #25: Step-by-Step: Adding an MCP Security Drift Gate to GitHub Actions

- **Article ID:** `#25`
- **Directory:** `mcp-vulnerabilities/25-github-actions-mcp-drift-gate/`
- **Target Audience:** `P4: DevSecOps / CI-CD Pipeline Architect` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Target Length:** 1,100 words.
- **Companion Article:** Article #13
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P4: DevSecOps / CI-CD Pipeline Architect` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Kind of People & Stack:** Platform engineers maintaining the org's reusable `.github/workflows/*.yml`, branch protection, and required checks across many repos; AppSec reviewers are the ones who get pinged when a PR touches `.cursor/mcp.json` or `claude_desktop_config.json`. Existing stack: Dependabot, Snyk, Trivy, a container registry.
- **Working Scenario:** A PR bumps an MCP server pin in a checked-in agent config. Nothing in CI looks at the tool description, so the only signal is a reviewer's eyes on a 200-line JSONC diff.
- **Active Task / Goal:** Land a reusable workflow that fails any PR whose MCP tools drifted from an approved baseline, and posts the reason as a PR comment.
- **Current Workflow & Day-to-Day Progress:** Dependabot covers npm/PyPI dependencies; Snyk/Trivy cover images and packages; MCP config changes ride along in unrelated PRs and are approved by familiarity. Drift is found weeks later when an agent behaves strangely.
- **Pain Points & Core Blind Spot:** The existing gates have no notion of a tool schema, so a silently rewritten description ships straight to `main`. The architect also needs this to be cheap: a global CLI with real exit codes, not a slow scanner that adds ten minutes to every PR.
- **How This Article Resolves It:** Gives the complete workflow file, the baseline-creation job, a PR check that exits non-zero on drift, a step that comments the drift report on the PR, and an approval path for legitimate changes (baseline update commit plus a required reviewer) — built once with `mcp-fingerprints` and `mcp-vuln` and optional cosign signing of the baseline artifact.
- **Concrete Before → After:**
  - **Before:** No blocking check; ~40 minutes of manual diff review per MCP-touching PR; drift discovered in production logs.
  - **After:** PR fails in under a minute with an inline drift report naming the changed tool, and any legitimate update requires a committed baseline change plus a second reviewer.

---

## 1. Core Idea & Value for Readers

The copy-paste companion to #13.

## 2. Opening Hook

> "Here are 25 lines of YAML that stop a poisoned tool from reaching `main`."

## 3. Section-by-Section Outline

1. Workflow file
2. creating the baseline
3. the PR check
4. posting the drift report as a PR comment
5. the approval flow when drift is legitimate.

## 4. Soft Tool Tie-In (LAB)

- **Format:** `LAB`
- **Angle:** A complete workflow that uses `mcp-fingerprints` and `mcp-vuln`.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - actions docs; sigstore/cosign (optional baseline signing).

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
