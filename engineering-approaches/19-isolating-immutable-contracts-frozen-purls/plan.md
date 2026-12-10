# Plan — Article E19: Isolating Immutable Contracts from Mutable Risk Data with Frozen Models and PURLs

- **Article ID:** `E19`
- **Track & Directory:** `engineering-approaches/19-isolating-immutable-contracts-frozen-purls/`
- **Target Audience:** `P1: AI Platform / Agent Engineer` *(Secondary: `P10: GRC / AI Governance Lead & CISO`)*
- **Target Length:** `~2,000 words`
- **Target Platforms:** `Substack` (primary), `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `JMartynov/mcp-fingerprints` `v1.4.34` (`src/mcp_fingerprints/models.py`); `JMartynov/mcp-vulnerabilities` `v1.7.79` (`src/mcp_vulnerabilities/fingerprints/correlator.py`)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1: AI Platform / Agent Engineer` *(Secondary: `P10: GRC / AI Governance Lead & CISO`)*
- **Kind of People & Stack:** Engineers maintaining a tool-contract registry: hashed MCP tool signatures, prompt/resource signatures, per-version fingerprints, and package specs. Stack: Python dataclasses/pydantic models, PURLs, an OSV-backed advisory store, a correlator that joins the two.
- **Working Scenario:** A model that represents a tool contract gets a new required field for a severity score. The schema migration now touches every stored fingerprint, every checksum of a stored record changes, and provenance/matching logic starts disagreeing across versions.
- **Active Task / Goal:** Add richer risk data to the registry this sprint without invalidating previously signed or published contract records.
- **Current Workflow & Day-to-Day Progress:** Structural fields and risk fields live in the same object. Each enrichment pass mutates the record, so "has this contract changed?" and "has this risk assessment changed?" become the same question.
- **Pain Points & Core Blind Spot:** The system conflates *identity* with *assessment*. Identity must be frozen and canonicalizable; assessment changes daily by design. Mixing them guarantees churn in signatures, unstable dedupe keys, and migrations that cannot be reasoned about.
- **How This Article Resolves It:** Freeze the structural layer (`ParameterMetadata`, `ToolContractSignature`, `PromptSignature`, `ResourceSignature`, `VersionFingerprint`, `ServerPackageSpec`, `FingerprintMatchResult`) with a canonical package identity via `normalize_purl` and a fixed provenance surface `SIGSTORE_PROVENANCE_KEYS`, then join risk on top through `VulnerabilityCorrelator` (`from_paths`, `correlate_package`, `generate_remediation_command`, `correlate_all`) at read time rather than storing it in the record.
- **Concrete Before → After:**
  - **Before:** Adding a severity field rewrites stored contracts; match results shift; provenance keys drift; migrations are risky and slow.
  - **After:** Contracts are frozen and identical across advisory refreshes; risk is a derived join keyed by canonical PURL, so advisory data can change hourly without touching a single stored contract.

---

## 1. Core Idea & Value for Readers
Separate the immutable contract from the mutable assessment, and make the join key canonical (PURL) rather than incidental. The pattern generalizes to SBOMs, model cards, API schemas, and any registry where an identity record is validated once and enriched forever.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)
> "Consider a platform team that owns the tool-contract registry for an internal agent framework. One sprint, they add a severity field to the record so the console can show risk. The next sprint, they discover every stored fingerprint changed, every prior signature is stale, and the migration that looked like a one-line model edit now has to replay months of records."
- **Framing Check:** Explicit hypothetical ("Consider a platform team…"). Must NOT be rewritten as a first-person war story. Field-level claims must cite `technical_background.md`; nothing about how many records exist may be stated without a captured count in `scenario_report.md` §4.

## 3. Section-by-Section Outline
1. The two questions hiding in one model: "is this the same contract?" vs. "how risky is it today?"
2. What must be frozen: `ParameterMetadata`, `ToolContractSignature`, `PromptSignature`, `ResourceSignature`, `VersionFingerprint`, `ServerPackageSpec`.
3. Canonical identity: `normalize_purl` and why string identity is not identity.
4. Provenance as a fixed surface: `SIGSTORE_PROVENANCE_KEYS` and what belongs in it.
5. Matching semantics: `FingerprintMatchResult` and keeping match outcomes stable under enrichment.
6. The join: `VulnerabilityCorrelator.from_paths` / `correlate_package` / `correlate_all`, and `generate_remediation_command` as a derived, not stored, output.
7. Trade-offs: read-time join cost, cache invalidation, PURL edge cases (case, namespace, qualifiers).
8. Migration strategy: how to split an entangled record without a big-bang rewrite.
9. Takeaways / Monday-morning checklist.

## 4. Multi-Platform Formatting Pre-Check
- **Substack (primary):** Subtitle `<= 255` chars; the frozen-vs-mutable field list must be bullets, not a pipe table; no `<a><code>` links around symbol names.
- **Medium:** `render_medium.py`; keep the model listing as a fenced block rather than nested lists.
- **Dev.to:** title `<= 128` chars — plan the shortened variant; 4 tags `^[a-z0-9]+$`.
- **HN / Reddit:** HN title `<= 80` chars; Reddit may keep a field table.
- **Social:** LinkedIn `<= 3,000` chars; X `<= 280` per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference
- **Source / Promoted Repos (`<= 3` mentions max):** `JMartynov/mcp-fingerprints`, `JMartynov/mcp-vulnerabilities`
- **External References:** Package URL (PURL) specification, OSV schema, Sigstore provenance/attestation model.

## 6. Local Files in This Article Folder
- `plan.md` — This editorial plan.
- `technical_background.md` — Verified dossier: frozen model surface and correlator API.
- `scenario_report.md` — Migration simulation and stability capture procedure.
- `lab/` — PURL normalization, digest-stability, and read-time join scripts.
- `img/` — Layer separation, identity, and migration-path diagrams (`.png` + `.svg`).
- `publishing.md` — Substack-primary metadata and pre-publication checklist.
