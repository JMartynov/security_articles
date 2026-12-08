# Article Ranking & Publication Waves (2026-12-08)

## 5-Dimension Scoring Rubric

Each article is scored 1–10 per dimension, for a max score of **50**.

| ID | Dimension | What It Measures |
|:---:|:---|:---|
| `D1` | Dec 2026 Urgency | How acute the risk or gap is right now. |
| `D2` | Persona-Problem Fit | How precisely the article matches its persona card. |
| `D3` | Technical Depth | Schema-level, protocol-level, or code-level substance. |
| `D4` | Organic Repo Integration | Natural fit for `mcp-fingerprints` / `mcp-vulnerabilities`. |
| `D5` | Monday-Morning Actionability | Whether the reader can act in the first hour. |

## Full Ranked Table

| Rank | # | Article | Cluster | Personas | Tier | Score | Audit Notes |
|:---:|:---:|:---|:---|:---:|:---:|:---:|:---|
| 1 | `#01` | Fingerprinting Shadow MCP | `mcp-fingerprints/` | `P5` / `P6` | S-Tier | 47 | Flagship fleet-audit play. |
| 2 | `#05` | Static AST Extraction | `mcp-fingerprints/` | `P3` / `P1` | S-Tier | 46 | Strong no-execution angle. |
| 3 | `#22` | Out-of-Band Integrity vs Inline Proxies | `mcp-fingerprints/` | `P9` / `P1` | S-Tier | 45 | Architecture-level differentiation. |
| 4 | `#25` | Adding an MCP Security Drift Gate to GitHub Actions | `mcp-vulnerabilities/` | `P4` / `P2` | S-Tier | 45 | High practical adoption value. |
| 5 | `#11` | Anatomy of an MCP Rug Pull | `mcp-vulnerabilities/` | `P7` / `P3` | S-Tier | 44 | Strong attack narrative. |
| 6 | `#12` | Subprocess Credential Leaking | `mcp-vulnerabilities/` | `P2` / `P3` | S-Tier | 44 | Broad developer impact. |
| 7 | `#04` | Generic Protocol Probing | `mcp-fingerprints/` | `P7` / `P6` | S-Tier | 44 | Clear red-team utility. |
| 8 | `#24` | Inspecting Untrusted MCP Repos Without Running Code | `mcp-fingerprints/` | `P2` / `P3` | A-Tier | 43 | Safe-audit entry point. |
| 9 | `#28` | Sandboxing Stdio MCP Servers | `mcp-vulnerabilities/` | `P5` / `P1` | A-Tier | 43 | Fleet-admin remediation. |
| 10 | `#16` | The Confused Deputy Dilemma (OAuth 2.1) | `mcp-vulnerabilities/` | `P9` / `P3` | A-Tier | 42 | Gateway-owner relevance. |
| 11 | `#27` | Detecting MCP Rug Pulls Before Your Agent Runs | `mcp-vulnerabilities/` | `P1` / `P4` | A-Tier | 42 | Pre-session integrity hook. |
| 12 | `#13` | CI/CD Drift Verification | `mcp-vulnerabilities/` | `P3` / `P4` | A-Tier | 42 | Pipeline enforcement. |
| 13 | `#02` | Deterministic Tool Hashing | `mcp-fingerprints/` | `P1` / `P3` | A-Tier | 42 | Core canonicalization value. |
| 14 | `#32` | Zero-Trust Tooling in Cursor & Claude (4-Week Rollout) | `mcp-vulnerabilities/` | `P5` / `P1` | A-Tier | 41 | Rollout blueprint. |
| 15 | `#14` | Ecosystem Typosquatting | `mcp-vulnerabilities/` | `P2` / `P5` | A-Tier | 41 | Registry-level risk. |
| 16 | `#07` | Weaponized `readOnlyHint`: Catching Destructive MCP Tools That Lie | `mcp-fingerprints/` | `P3` / `P1` | A-Tier | 41 | Upgraded from 36. |
| 17 | `#03` | Tri-Layer Matching | `mcp-fingerprints/` | `P6` / `P7` | A-Tier | 40 | Identification under SemVer failure. |
| 18 | `#21` | Auditing Your Local MCP Footprint in 5 Minutes | `mcp-fingerprints/` | `P2` / `P5` | A-Tier | 40 | Upgraded from 35. |
| 19 | `#09` | Private MCP Governance: Signed Passports in CI | `mcp-fingerprints/` | `P1` / `P4` | A-Tier | 40 | Upgraded from 36. |
| 20 | `#20` | Zero-Trust Agent Architecture | `mcp-vulnerabilities/` | `P10` / `P9` | A-Tier | 39 | Governance anchor. |
| 21 | `#08` | Passive Client Discrimination | `mcp-fingerprints/` | `P7` / `P1` | A-Tier | 39 | Adversarial research angle. |
| 22 | `#18` | Unicode Control Byte Scrubbing | `mcp-vulnerabilities/` | `P7` / `P3` | A-Tier | 39 | Injection-obfuscation depth. |
| 23 | `#29` | Stripping C0 Control Bytes from `server/discover` Payloads | `mcp-vulnerabilities/` | `P1` / `P9` | A-Tier | 39 | Upgraded from 35. |
| 24 | `#26` | Practical Guide to CycloneDX & SPDX for MCP | `mcp-fingerprints/` | `P4` / `P1` | B-Tier | 38 | SBOM practical guide. |
| 25 | `#19` | Lossless JSONC Config Injection | `mcp-vulnerabilities/` | `P5` / `P1` | B-Tier | 38 | Config integrity angle. |
| 26 | `#10` | High-Speed Snapshot Analytics | `mcp-fingerprints/` | `P6` / `P1` | B-Tier | 38 | Query-speed niche. |
| 27 | `#23` | Proving an MCP Server Hasn't Been Tampered With | `mcp-fingerprints/` | `P3` / `P1` | B-Tier | 38 | Canonical-hash proof. |
| 28 | `#06` | Passing EU AI Act & SOC 2 Audits with MCP Passports | `mcp-fingerprints/` | `P10` / `P3` | B-Tier | 38 | Upgraded from 32. |
| 29 | `#30` | JSON-RPC 2.0 Desync & Downgrade Attacks in Hybrid Clients | `mcp-vulnerabilities/` | `P8` / `P1` | B-Tier | 38 | Upgraded from 33. |
| 30 | `#15` | Command Injection & Path Traversal | `mcp-vulnerabilities/` | `P3` / `P8` | B-Tier | 37 | Classic vuln class. |
| 31 | `#17` | Stdio Subprocess DoS & Poison-Pill Payloads | `mcp-vulnerabilities/` | `P1` / `P9` | B-Tier | 36 | Upgraded from 28/27; merged `#17` + `#31`. |

## 4-Wave Publication Sequence

### Wave 1 — Flagships & Core Discovery/Integrity
`#01`, `#05`, `#22`, `#25`, `#11`, `#12`, `#04` (7 S-Tier articles)

### Wave 2 — Pre-Session, Sandboxing & CI/CD Enforcement
`#24`, `#28`, `#16`, `#27`, `#13`, `#02`, `#32`, `#14` (8 high A-Tier articles)

### Wave 3 — Spec-Aligned Deep Dives & Developer Quickstarts
`#07`, `#03`, `#21`, `#09`, `#20`, `#08`, `#18`, `#29` (8 A-Tier articles)

### Wave 4 — Governance, SBOM, Protocol & Runtime Hardening
`#26`, `#19`, `#10`, `#23`, `#06`, `#30`, `#15`, `#17` (8 B-Tier articles)

## Round 3 Audit Improvements Applied

- Merged `#17` and `#31` into `#17` (`17-stdio-subprocess-dos-and-reaping/`), reducing the total from 32 to 31 articles and upgrading the score from 28/27 to 36.
- Applied 5 targeted persona reassignments and sharpenings during the 3-round Gemini audit. Re-anchored `#06`, `#07`, `#09`, `#17`, `#21`, `#29`, and `#30`. Aligned `#08`, `#11`–`#14`, `#18`, `#19`, `#25`–`#28`, and `#32`.
- Integrated MCP `2026-07-28` specification angles: lying `readOnlyHint` / `destructiveHint` metadata in `#07`, `server/discover` payload C0 scrubbing in `#29`, JSON-RPC 2.0 desync and downgrade in hybrid clients in `#30`, EU AI Act / SOC 2 MCP Passports in `#06`, signed CI passports in `#09`, and stdio poison-pill buffer ceilings in `#17`.
