# Plan — Article #06: Building an Agent Toolchain SBOM: CycloneDX 1.6 & SPDX 2.3 for MCP

- **Article ID:** `#06`
- **Directory:** `mcp-fingerprints/06-agent-toolchain-sbom/`
- **Target Audience:** `P10: GRC / AI Governance Lead & CISO` *(Secondary: `P3: Application Security (AppSec) Engineer`)* — compliance, enterprise architects
- **Target Length:** 1,600 words.
- **Companion Article:** Article #26
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P10: GRC / AI Governance Lead & CISO` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Kind of People & Stack:** Security leadership and compliance leads answering post-August 2026 EU AI Act, SOC 2, and ISO 42001 questions, working with the AppSec reviewers and CI engineers who own SBOM generation; the artifacts are CycloneDX 1.6, SPDX 2.3, and OSV 1.6, touching `export-sbom`, `normalize_purl()`, `SIGSTORE_PROVENANCE_KEYS`, `provenance.py`, and the optional `commit_sha` / `sigstore` fields on `VersionFingerprint` / `ServerPackageSpec`.
- **Working Scenario:** It is September 2026. EU AI Act transparency duties are in force and the SOC 2 Type II evidence window is open. The auditor asks for the AI connector inventory plus proof each connector was cleared against known CVEs — and the SBOM lists `left-pad` but not the MCP server in the agent toolchain that can delete a database.
- **Active Task / Goal:** Ship a repeatable audit-evidence pipeline this quarter: a CycloneDX 1.6 AIBOM whose `services` model each MCP server, `externalReferences` pointing at the tool hashes, and an OSV 1.6 clearance record joined to it.
- **Current Workflow & Day-to-Day Progress:** The CI SBOM job models code dependencies only, and GRC hand-maintains an AI connector spreadsheet beside it; MCP tools, behavior hints, and provenance cross-references have no representation, so every audit cycle restarts from manual collection.
- **Pain Points & Core Blind Spot:** There is no CycloneDX 1.6 `services` entry for an MCP server, no `externalReferences` tying it to the tool hashes, and no OSV clearance record — leaving unvalidated provenance and zero auditable inventory of third-party AI connectors.
- **How This Article Resolves It:** Regulatory drivers (post-August 2026 EU AI Act transparency duties, SOC 2 CC7/CC9 evidence, EO 14028, EU CRA), modeling an MCP server as a CycloneDX 1.6 `services` entry with `externalReferences` to the `mcp-fingerprints` tool hashes, provenance and PURL modeling with `normalize_purl()` and `SIGSTORE_PROVENANCE_KEYS`, validating provenance cross-references with `provenance.py` in `mcp-vulnerabilities`, the CycloneDX vs SPDX tradeoff, and attaching OSV 1.6 advisories as the clearance evidence; the SIDEBAR notes that `mcp-fingerprints export-sbom` produces the components while `mcp-vulnerabilities` supplies the OSV feed.
- **Concrete Before → After:**
  - **Before:** CI emits a dependency SBOM, GRC rebuilds the AI connector list by hand each audit cycle, and provenance and CVE clearance go unproven — no continuous-monitoring evidence exists.
  - **After:** A CycloneDX/SPDX AIBOM with `services` entries per MCP server, `externalReferences` to the tool hashes, verified provenance, and an OSV-matched clearance trail that can be shown on demand.

---

## 1. Core Idea & Value for Readers

Why AI tooling belongs in your SBOM, and what an MCP component should look like in one.

## 2. Opening Hook

> "Your SBOM lists `left-pad`, but not the MCP server that can delete your database."

## 3. Section-by-Section Outline

1. Regulatory drivers: post-August 2026 EU AI Act transparency duties, SOC 2 evidence, EO 14028, EU CRA
2. modeling an MCP server as a CycloneDX 1.6 `services` entry (purl, hashes, properties for tools and hints)
3. `externalReferences` from that component to `mcp-fingerprints` tool hashes
4. provenance & PURL modeling: `normalize_purl()`, `SIGSTORE_PROVENANCE_KEYS`, and optional `commit_sha` / `sigstore` fields on `VersionFingerprint` / `ServerPackageSpec`
5. validating provenance cross-references with `provenance.py` in `mcp-vulnerabilities`
6. attaching the OSV 1.6 clearance record as audit evidence
7. CycloneDX vs SPDX
8. what the auditor actually accepts.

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
