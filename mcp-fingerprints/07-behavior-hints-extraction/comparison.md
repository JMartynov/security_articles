# Competitive Comparison — Article #07: Behavior Hints Extraction: Mining `destructiveHint` and `readOnlyHint`

This file provides the verified competitive comparison table(s) tailored for **Article #07**.

- **Promoted Repos (only these two):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **Verification Basis:** Public READMEs as of `2026-11-07`. Re-verify before publication per [`AGENT.md`](../../AGENT.md).
- **Legend:** ✅ documented · 🟡 partial / different approach · ➖ not documented in README · ⚠️ caveat

---

## 2. Tool Integrity, Rug Pulls & Drift

**Use in:** #02, #11, #13, #23, #25, #27 · **Story:** "detecting *change* needs a trustworthy *baseline*."

| Capability | mcp-fingerprints | mcp-vuln | Snyk Agent Scan | Cisco MCP Scanner | MCP-Shield |
|---|:---:|:---:|:---:|:---:|:---:|
| Order-invariant canonical tool hash | ✅ `canonical_hash`, `toolset_canonical_hash` | ➖ | ➖ | ➖ | ➖ |
| Separate **description** hash (catches text-only rug pulls) | ✅ `description_hash` | ➖ | ➖ | ➖ | ➖ |
| Public catalog of known-good hashes per version | ✅ 6,055 passports | 🟡 consumes passports (`correlate`) | ➖ | ➖ | ➖ |
| Same-version tamper severity (CRITICAL / HIGH / MEDIUM) | ✅ `detect-drift` | ➖ | ➖ | ➖ | ➖ |
| Workstation baseline + CI fail on drift | ✅ `scan-configs --save-baseline / --diff --fail-on-drift` | ✅ `audit --save-baseline / --diff --fail-on-drift` | ➖ | ➖ | ➖ |
| Continuous drift monitor daemon | ➖ | ✅ `monitor` | 🟡 background/fleet mode | ➖ | ➖ |
| Bait-and-switch probing (different client IDs) | ➖ | ➖ | ➖ | ➖ | ✅ `--identify-as` |
| Signed feed provenance | ➖ | ✅ `verify-feed` (Sigstore) | ✅ signed release checksums (binary) | ➖ | ➖ |

**Honest takeaways:**
- This is the **strongest differentiator**. No other tool here documents canonical tool hashing, a public hash catalog, or same-version tamper classification.
- Credit MCP-Shield's `--identify-as` in #08. It's the only documented bait-and-switch probe, and neither of our tools has one.

---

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
