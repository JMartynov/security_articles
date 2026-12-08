# Plan — Article #26: Generating AI Toolchain SBOMs: A Practical Guide to CycloneDX and SPDX for MCP

- **Article ID:** `#26`
- **Directory:** `mcp-fingerprints/26-practical-guide-cyclonedx-spdx-mcp/`
- **Target Audience:** `P4: DevSecOps / CI-CD Pipeline Architect` (Secondary: `P10: GRC / AI Governance Lead & CISO`)
- **Target Length:** 1,300 words.
- **Companion Article:** Article #06
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P4: DevSecOps / CI-CD Pipeline Architect` *(Secondary: `P10: GRC / AI Governance Lead & CISO`)*
- **Kind of People & Stack:** CI platform engineer maintaining GitHub Actions, release signing, and SBOM generation for container and npm artifacts, now asked to cover MCP servers — using `mcp-fingerprints export-sbom --all --format cyclonedx`, the `mcp-vulnerabilities` OSV feed, and a Dependency-Track instance for continuous matching.
- **Working Scenario:** An auditor requests an AI-tool SBOM by Friday, and the existing pipeline emits CycloneDX for images and packages but has no component model for MCP servers or their tools.
- **Active Task / Goal:** Emit a validated CycloneDX SBOM covering every MCP server the org runs, enrich it with OSV advisories, and have it upload to Dependency-Track on every merge.
- **Current Workflow & Day-to-Day Progress:** SBOM generation is a solved problem for containers — Syft and the official CycloneDX actions are wired in — but MCP servers appear in no manifest, so they land in the spreadsheet that compliance maintains by hand.
- **Pain Points & Core Blind Spot:** MCP components have no stable PURLs, no `commit_sha` provenance, and no link back to advisories, so the auditor's SBOM is unverifiable and the governance team cannot prove continuous monitoring.
- **How This Article Resolves It:** Exports CycloneDX (and SPDX) from `mcp-fingerprints export-sbom --all --format cyclonedx`, validates with the official CycloneDX tooling, enriches with OSV, and uploads to Dependency-Track — using provenance fields (`commit_sha`, optional `sigstore` attestations), `normalize_purl()`, and `provenance.py` alias/related cross-validation before sync.
- **Concrete Before → After:**
  - **Before:** A hand-maintained spreadsheet, zero PURLs or provenance, and no repeatable evidence of continuous advisory monitoring.
  - **After:** A CI job that emits a validated CycloneDX/SPDX SBOM with normalized PURLs and OSV matches, uploaded to Dependency-Track on every merge.

---

## 1. Core Idea & Value for Readers

The hands-on companion to #06: generate, validate, and match against advisories.

## 2. Opening Hook

> "Your auditor asks for an AI-tool SBOM by Friday. Here's how to have it ready by noon."

## 3. Section-by-Section Outline

1. Export
2. validate with the CycloneDX tooling
3. enrich with OSV
4. upload to Dependency-Track (or similar)
5. automate it in CI.

## 4. Soft Tool Tie-In (LAB)

- **Format:** `LAB`
- **Angle:** `mcp-fingerprints export-sbom --all --format cyclonedx` combined with the `mcp-vulnerabilities` OSV feed. Passports now carry provenance — `commit_sha` and optional `sigstore` attestation fields — with component PURLs normalized by `normalize_purl()`, and `provenance.py` cross-validates `aliases`/`related` links before sync.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - CycloneDX/specification, ossf/osv-schema.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
