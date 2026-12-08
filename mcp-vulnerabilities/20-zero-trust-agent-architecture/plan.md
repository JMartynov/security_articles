# Plan — Article #20: Zero-Trust Agent Architecture: Designing an Out-of-Band Tool Integrity Verification Layer

- **Article ID:** `#20`
- **Directory:** `mcp-vulnerabilities/20-zero-trust-agent-architecture/`
- **Target Audience:** `P10: GRC / AI Governance Lead & CISO` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)*
- **Target Length:** 2,000 words.
- **Companion Article:** Article #32
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P10: GRC / AI Governance Lead & CISO` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)*
- **Kind of People & Stack:** A security leader owning SOC 2 and ISO 42001 evidence, working beside the platform architect who runs the internal MCP gateway on Kubernetes with OAuth 2.1. Their current inventory is a spreadsheet of "approved connectors" and a slide deck of architecture diagrams.
- **Working Scenario:** An auditor asks, "Show me that every third-party AI connector is verified before an agent can use it, and that you monitor it continuously." The answer today is a diagram and a name-based allowlist.
- **Active Task / Goal:** Produce a defensible reference architecture and a maturity model that maps each control layer to audit evidence they can hand over this quarter.
- **Current Workflow & Day-to-Day Progress:** Vendor security reviews once per tool, approval by name in a wiki, architecture drawn in slides; engineers demonstrate "it works" and the gateway team owns runtime auth but nothing verifies tool metadata.
- **Pain Points & Core Blind Spot:** There is no layer in the design where verification actually happens — images get signatures, but agent tools get trusted by name, so there is no baseline artifact and no per-tool audit trail.
- **How This Article Resolves It:** Maps zero-trust tenets onto MCP across four layers (catalog, signed baselines, client-side verification, runtime policy), gives an L0–L4 maturity model, and anchors each level in a concrete artifact: `commit_sha` / `sigstore` baseline fields, `verify-feed` with a deterministic `"sha256-manifest"` fallback when `sigstore` is unavailable, and `mcp-vuln proxy --sandbox {docker,subprocess,none} --canary-detection` as the level-4 runtime control.
- **Concrete Before → After:**
  - **Before:** Level 0–1. Approval by connector name, audit evidence is screenshots and a wiki page; no baseline artifact, no runtime boundary, no continuous check.
  - **After:** Level 3–4. Every connector has a signed (or `sha256-manifest`-hashed) baseline verified before load, the sandboxed proxy enforces runtime policy, and each maturity level maps to a named control with a stored artifact the auditor can sample.

---

## 1. Core Idea & Value for Readers

Apply zero-trust principles to agent tools: verify every server and every tool against signed metadata before the LLM sees it.

## 2. Opening Hook

> "We verify container images with signatures. Agent tools still get trusted by name."

## 3. Section-by-Section Outline

1. Zero-trust tenets mapped to MCP
2. reference architecture (catalog, signed baselines, client-side verification, runtime policy) — baseline fields `commit_sha` / `sigstore` on `VersionFingerprint` and `ServerPackageSpec` (`models.py`), and `verify-feed` (`attestation/verifier.py`) using optional `sigstore` with a deterministic `"sha256-manifest"` fallback (as of `2026-12-08`)
3. maturity model (levels 0–4), with `mcp-vuln proxy --sandbox {docker,subprocess,none} --canary-detection` as the level-4 runtime control.

## 4. Soft Tool Tie-In (COMPARE)

- **Format:** `COMPARE`
- **Angle:** Place the author's tools on the architecture diagram, one per layer, next to alternatives — `sigstore` / `commit_sha` baselines and `verify-feed` at the verification layer, `mcp-vuln proxy --sandbox {docker,subprocess,none} --canary-detection` at the enforcement layer.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - sigstore/cosign, modelcontextprotocol/registry, docker/mcp-gateway.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
