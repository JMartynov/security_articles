# Competitive Comparison — Article #26: Generating AI Toolchain SBOMs: A Practical Guide to CycloneDX and SPDX for MCP

This file provides the verified competitive comparison table(s) tailored for **Article #26**.

- **Promoted Repos (only these two):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **Verification Basis:** Public READMEs as of `2026-11-07`. Re-verify before publication per [`AGENT.md`](../../AGENT.md).
- **Legend:** ✅ documented · 🟡 partial / different approach · ➖ not documented in README · ⚠️ caveat

---

## 3. Catalogs & Registries

**Use in:** #05, #06, #09, #10, #26 · **Story:** "registries tell you what a server *claims*; passports tell you what it *exposes*."

| Capability | mcp-fingerprints | Official MCP Registry | Docker MCP Catalog | Smithery / Glama / PulseMCP⚠️ |
|---|:---:|:---:|:---:|:---:|
| Primary purpose | Structural passports & tool signatures | Canonical publisher metadata | Curated containerized servers | Hosted directories / install |
| Tool schemas captured | ✅ static AST + live probe | 🟡 publisher-supplied | 🟡 per-image | 🟡 varies |
| Polyglot static extraction (Py, TS, Go, Rust, JVM, .NET) | ✅ | ➖ | ➖ | ➖ |
| Version-to-version schema diff | ✅ `detect-drift`, `snapshot_diff` | 🟡 version list | 🟡 image tags | ➖ |
| Offline consolidated snapshot | ✅ `passports.json.gz` | 🟡 API / self-host | ➖ | ➖ |
| SBOM export (CycloneDX / SPDX) | ✅ `export-sbom` | ➖ | 🟡 container SBOMs | ➖ |
| Lossless JSONC config export | ✅ `export-config` | ➖ | ✅ via Docker Desktop | 🟡 snippets / CLI |
| Namespace / publisher verification | ➖ | ✅ GitHub OAuth, namespace auth | ✅ curated | 🟡 |
| Container isolation at runtime | ➖ | ➖ | ✅ | ➖ |

⚠️ Smithery, Glama, and PulseMCP are mostly hosted services without a single public repo that documents these features. These cells come from the earlier internal benchmark ([ECOSYSTEM_BENCHMARK_AND_GAP_ANALYSIS_REPORT.md](https://github.com/JMartynov/mcp-fingerprints/blob/main/docs/reports/ECOSYSTEM_BENCHMARK_AND_GAP_ANALYSIS_REPORT.md)). **Verify on their sites before quoting**, or drop the column.

**Honest takeaways:**
- Position mcp-fingerprints as **complementary** to the official registry: it adds a structural, hash-verifiable layer on top of publisher metadata. It isn't a replacement.
- Docker wins on runtime isolation and curation. Our angle is ecosystem-wide coverage beyond containerized servers.

---

---

## 4. Vulnerability Data Sources

**Use in:** #14, #15, #06/#26, #21 · **Story:** "generic databases know packages; an MCP database knows tools, clients, and configs."

| Capability | mcp-vulnerabilities | OSV.dev | GitHub Advisory DB | Cisco (pip-audit) |
|---|:---:|:---:|:---:|:---:|
| Schema | ✅ OSV 1.6 | ✅ OSV | ✅ OSV-compatible | uses PyPI/OSV data |
| MCP-specific curation (server ↔ advisory) | ✅ | ➖ | ➖ | ➖ |
| Aggregates CVE v5, GHSA, OSV, NVD, GitLab, PyPA, OpenSSF Malicious | ✅ | 🟡 its own aggregation | 🟡 GHSA + CVE | ➖ |
| Ecosystems | npm, PyPI, crates, Maven, Go, Docker | all | many | Python only |
| Maps to client configs (Claude/Cursor/…) | ✅ `audit --all-clients` | ➖ | ➖ | 🟡 |
| EPSS / CISA KEV enrichment | ✅ (`epss_cache.json`, `cisa_kev.json`) | ➖ | ➖ | ➖ |
| Per-version vuln timeline for a server | ✅ `timeline` | 🟡 | 🟡 | ➖ |
| Reachability (is the vulnerable code reachable from a tool?) | ✅ `audit-transitive --reachable-only` | ➖ | ➖ | ➖ |
| Air-gapped bundle + Sigstore-verified feed | ✅ | 🟡 bulk export | 🟡 git clone | ➖ |
| Scale | MCP-focused (819 records) | very large | very large | n/a |

**Honest takeaways:**
- Be explicit that mcp-vulnerabilities **builds on** OSV, GHSA, and NVD rather than competing with them. The value is MCP context: which tool, which client config, whether the code is reachable.
- Don't imply a larger corpus. The generic databases are far bigger.

---
