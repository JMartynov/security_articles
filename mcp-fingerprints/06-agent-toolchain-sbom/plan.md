# Plan — Article #06: Building an Agent Toolchain SBOM: CycloneDX 1.6 & SPDX 2.3 for MCP

- **Article ID:** `#06`
- **Directory:** `mcp-fingerprints/06-agent-toolchain-sbom/`
- **Target Audience:** Compliance, enterprise architects
- **Target Length:** 1,600 words.
- **Companion Article:** Article #26
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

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
