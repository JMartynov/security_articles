# Plan — Article #26: Generating AI Toolchain SBOMs: A Practical Guide to CycloneDX and SPDX for MCP

- **Article ID:** `#26`
- **Directory:** `mcp-fingerprints/26-practical-guide-cyclonedx-spdx-mcp/`
- **Target Audience:** Compliance leads
- **Target Length:** 1,300 words.
- **Companion Article:** Article #06
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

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
