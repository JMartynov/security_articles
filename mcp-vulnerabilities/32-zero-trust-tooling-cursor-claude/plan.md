# Plan — Article #32: Implementing Zero-Trust Tooling in Cursor and Claude: An Out-of-Band Verification Blueprint

- **Article ID:** `#32`
- **Directory:** `mcp-vulnerabilities/32-zero-trust-tooling-cursor-claude/`
- **Target Audience:** `P5: Endpoint / Corporate IT & Fleet Admin` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Target Length:** 1,800 words.
- **Companion Article:** Article #20 (governance architecture, `P10` / `P9`)
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P5: Endpoint / Corporate IT & Fleet Admin` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Kind of People & Stack:** A fleet admin rolling Cursor and Claude Code out to one 25-engineer team on Jamf-managed MacBooks, pushing `claude_desktop_config.json` / `.cursor/mcp.json` baselines via MDM. Existing tools: Jamf, GitHub Actions, a policy wiki page.
- **Working Scenario:** An engineer hand-edits their local `mcp.json` to add an `npx -y` server. The next MDM push round-trips the file, drops the admin's `// DO NOT REMOVE` comment and `env` allowlist, and nobody notices until the machine is audited.
- **Active Task / Goal:** Deliver a four-week fleet rollout for this one team — inventory, advisory audit, lossless JSONC baseline plus CI gate, runtime policy — with metrics that show the program is real and not a document.
- **Current Workflow & Day-to-Day Progress:** Approvals happen by email per request, developers self-install `npx -y` servers, baselines are re-uploaded by hand, and the fleet admin finds out what's installed only when asking.
- **Pain Points & Core Blind Spot:** Four separate gaps compound: no shadow-inventory across the fleet, no typosquat/advisory audit against a pinned database, no baseline that survives a patch without losing comments and pins, and no runtime boundary — so there is nothing to measure and nothing to show.
- **How This Article Resolves It:** A week-by-week LAB with one tool per week and an alternative named each time: Week 1 fleet inventory via `scan-configs --scan-global`; Week 2 advisory and typosquat audit (973 advisories as of `2026-12-08`); Week 3 lossless JSONC baseline plus CI gate built on `export-config`, the `commit_sha` / `sigstore` fields and `verify-feed` (optional `sigstore` with the deterministic `"sha256-manifest"` fallback); Week 4 runtime enforcement with `mcp-vuln proxy --sandbox {docker,subprocess,none} --canary-detection`, closing with the metrics that prove each week landed.
- **Concrete Before → After:**
  - **Before:** Zero fleet inventory, name-by-name email approvals, an MDM patch that silently deletes comments and pins, no audit trail; the board question is answered with a policy link.
  - **After:** An exported inventory of every configured server, a dated advisory report, a lossless baseline that patches one key with zero unrelated diff and blocks unapproved drift, a sandboxed proxy in enforcement mode, and five tracked metrics with week-over-week deltas.

---

## 1. Core Idea & Value for Readers

The practical blueprint companion to #20.

## 2. Opening Hook

> "A 4-week fleet rollout for one team: inventory, lossless baseline, gate, enforce."

Governance architecture lives in #20 (`P10` / `P9`). This is the MDM-side plan the admin actually executes.

## 3. Section-by-Section Outline

1. Week 1 inventory
2. week 2 vulnerability and typosquat audit (`973` advisories as of `2026-12-08`)
3. week 3 lossless JSONC baselines and CI gate — `export-config`, `commit_sha` / `sigstore` fields (`models.py`) and `verify-feed` (`attestation/verifier.py`, optional `sigstore` with deterministic `"sha256-manifest"` fallback)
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
