# Plan — Article #25: Step-by-Step: Adding an MCP Security Drift Gate to GitHub Actions

- **Article ID:** `#25`
- **Directory:** `mcp-vulnerabilities/25-github-actions-mcp-drift-gate/`
- **Target Audience:** DevOps
- **Target Length:** 1,100 words.
- **Companion Article:** Article #13
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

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
