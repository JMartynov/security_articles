# Plan — Article #06: Building an Agent Toolchain SBOM: CycloneDX 1.6 & SPDX 2.3 for MCP

- **Article ID:** `#06`
- **Directory:** `mcp-fingerprints/06-agent-toolchain-sbom/`
- **Target Audience:** `P10: GRC / AI Governance Lead & CISO` *(Secondary: `P4: DevSecOps / CI-CD Pipeline Architect`)* — compliance, enterprise architects
- **Target Length:** 1,600 words.
- **Companion Article:** Article #26
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P10: GRC / AI Governance Lead & CISO` *(Secondary: `P4: DevSecOps / CI-CD Pipeline Architect`)*
- **Kind of People & Stack:** Security leadership and compliance leads answering SOC 2, ISO 42001, and EU AI Act questions, working with the CI engineers who own SBOM generation; the artifacts are CycloneDX 1.6, SPDX 2.3, and OSV, touching `export-sbom`, `normalize_purl()`, `SIGSTORE_PROVENANCE_KEYS`, `provenance.py`, and the optional `commit_sha` / `sigstore` fields on `VersionFingerprint` / `ServerPackageSpec`.
- **Working Scenario:** An auditor asks for the AI connector inventory, and your SBOM lists `left-pad` but not the MCP server in the agent toolchain that can delete a database.
- **Active Task / Goal:** Produce an auditable AIBOM/SBOM that models MCP servers as first-class components, and prove continuous CVE monitoring against it.
- **Current Workflow & Day-to-Day Progress:** Existing SBOM tooling models code dependencies only; MCP tools, behavior hints, and provenance cross-references have no representation, so GRC has no repeatable evidence and the CI team has nothing valid to emit.
- **Pain Points & Core Blind Spot:** No component model for an MCP server (purl, hashes, properties for tools and hints), unvalidated provenance cross-references, and no joined OSV trail — leaving zero auditable inventory of third-party AI connectors.
- **How This Article Resolves It:** Regulatory drivers (EO 14028, EU CRA), mapping an MCP server to a component, provenance and PURL modeling with `normalize_purl()` and `SIGSTORE_PROVENANCE_KEYS`, validating provenance cross-references with `provenance.py` in `mcp-vulnerabilities`, the CycloneDX vs SPDX tradeoff, and joining OSV advisories; the SIDEBAR notes that `mcp-fingerprints export-sbom` produces the components while `mcp-vulnerabilities` supplies the OSV feed.
- **Concrete Before → After:**
  - **Before:** No auditable inventory of AI connectors; provenance goes unchecked and the CISO has no continuous-monitoring evidence for the auditor.
  - **After:** A CycloneDX/SPDX AIBOM with MCP components, verified provenance, and an OSV-matched audit trail that can be shown on demand.

---

## 1. Core Idea & Value for Readers

Why AI tooling belongs in your SBOM, and what an MCP component should look like in one.

## 2. Opening Hook

> "Your SBOM lists `left-pad`, but not the MCP server that can delete your database."

## 3. Section-by-Section Outline

1. Regulatory drivers (EO 14028, EU CRA)
2. mapping an MCP server to a component (purl, hashes, properties for tools and hints)
3. provenance & PURL modeling: `normalize_purl()`, `SIGSTORE_PROVENANCE_KEYS`, and optional `commit_sha` / `sigstore` fields on `VersionFingerprint` / `ServerPackageSpec`
4. validating provenance cross-references with `provenance.py` in `mcp-vulnerabilities`
5. CycloneDX vs SPDX
6. joining with OSV advisories.

## 4. Soft Tool Tie-In (SIDEBAR)

- **Format:** `SIDEBAR`
- **Angle:** `mcp-fingerprints export-sbom` produces the components; `mcp-vulnerabilities` supplies the OSV feed to match against.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - CycloneDX/specification, spdx/spdx-spec, ossf/osv-schema.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
