# Plan — Article #20: Zero-Trust Agent Architecture: Designing an Out-of-Band Tool Integrity Verification Layer

- **Article ID:** `#20`
- **Directory:** `mcp-vulnerabilities/20-zero-trust-agent-architecture/`
- **Target Audience:** CISOs, architects
- **Target Length:** 2,000 words.
- **Companion Article:** Article #32
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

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
