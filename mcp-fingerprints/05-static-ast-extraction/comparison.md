# Competitive Comparison — Article #05: Static AST Extraction: Reconstructing MCP Tool Contracts Across 10 Languages Without Code Execution

This file provides the verified competitive comparison table(s) tailored for **Article #05**.

- **Promoted Repos (only these two):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **Verification Basis:** Public READMEs as of `2026-12-08`. Re-verify before publication per [`AGENT.md`](../../AGENT.md).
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
