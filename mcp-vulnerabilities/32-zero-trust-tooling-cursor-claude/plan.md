# Plan — Article #32: Implementing Zero-Trust Tooling in Cursor and Claude: An Out-of-Band Verification Blueprint

- **Article ID:** `#32`
- **Directory:** `mcp-vulnerabilities/32-zero-trust-tooling-cursor-claude/`
- **Target Audience:** `P10: GRC / AI Governance Lead & CISO` *(Secondary: `P5: Endpoint / Corporate IT & Fleet Admin`)*
- **Target Length:** 1,800 words.
- **Companion Article:** Article #20
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P10: GRC / AI Governance Lead & CISO` *(Secondary: `P5: Endpoint / Corporate IT & Fleet Admin`)*
- **Kind of People & Stack:** A security leader standing up an AI tooling program for one 25-engineer team that uses Cursor and Claude Code on Jamf-managed MacBooks, with a fleet admin who can push MDM config and collect reports. Existing tools: a policy wiki page, an email approval thread, Jamf, GitHub Actions.
- **Working Scenario:** The board asks how AI coding tools are governed. The honest answer today is "we wrote a policy and people mostly follow it" — there is no inventory of which MCP servers are installed, no advisory check, and no gate on config changes.
- **Active Task / Goal:** Deliver a four-week rollout for this one team — inventory, advisory audit, baseline plus CI gate, runtime policy — with metrics that show the program is real and not a document.
- **Current Workflow & Day-to-Day Progress:** Approvals happen by email per request, developers self-install `npx -y` servers, and the fleet admin finds out what's installed only when asking. Every week adds new configs nobody tracks.
- **Pain Points & Core Blind Spot:** Four separate gaps compound: no shadow-inventory, no typosquat/advisory audit against a pinned database, no baseline artifact to gate on, and no runtime boundary — so there is nothing to measure and nothing to show.
- **How This Article Resolves It:** A week-by-week LAB with one tool per week and an alternative named each time: Week 1 inventory via `scan-configs --scan-global`; Week 2 advisory and typosquat audit (973 advisories as of `2026-12-08`); Week 3 baselines and CI gate built on the `commit_sha` / `sigstore` fields and `verify-feed` (optional `sigstore` with the deterministic `"sha256-manifest"` fallback); Week 4 runtime enforcement with `mcp-vuln proxy --sandbox {docker,subprocess,none} --canary-detection`, closing with the metrics that prove each week landed.
- **Concrete Before → After:**
  - **Before:** Zero inventory, name-by-name email approvals, no audit trail; the board question is answered with a policy link.
  - **After:** An exported inventory of every configured server, a dated advisory report, a gated baseline that blocks unapproved drift, a sandboxed proxy in enforcement mode, and five tracked metrics with week-over-week deltas.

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
