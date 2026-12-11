# Article Execution Plan & Ranking Roadmap

> **Last updated:** `2026-12-08` · **Total scope:** 31 high-signal articles (32 original slots with `#17` + `#31` merged) · **Done:** `1 / 31` (`#01`) · **Published:** `0 / 31`

This document tracks the prioritized writing and publishing plan for `security_articles`. Every article is ranked by the 50-point multi-dimensional rubric below and executed sequentially by wave/rank under [`AGENT.md`](../AGENT.md).

---

## 1. Multi-Dimensional Scoring Rubric (Max 50 pts)

| Code | Dimension | What It Measures (1–10) |
|:---:|---|---|
| **D1** | Dec 2026 Urgency & Timeliness | Relevance to late-2026 MCP (`2026-07-28`) adoption, startup trojans, and fleet IDE rollouts |
| **D2** | Persona-Problem Fit & Share Intent | How tightly the scenario matches the persona's daily workflow and shareability |
| **D3** | Technical Depth & Novelty | Concrete engineering value (wire JSON-RPC, AST, canonical hashing) vs. generic advice |
| **D4** | Organic Repo Integration | Natural fit for `mcp-fingerprints` / `mcp-vulnerabilities` without forced promotion |
| **D5** | Monday-Morning Actionability | How fast a reader gets a concrete Before → After win |

---

## 2. Execution Plan & Article Status Tracker

**Status Legend:**
- **Status:** `Done` (technical background, `labrunner` scenario, 3-round Gemini review, and `article.md` completed) · `Not Done`
- **Published:** `Published` (live on target platform) · `Not Published`

| Rank | #ID | Short Title | Persona | D1 | D2 | D3 | D4 | D5 | Score | Round 3 Lift | Tier | Reddit (Primary + 2 Alternates) | Status | Published |
|:---:|:---:|---|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|---|---|---|
| 1 | [#01](../mcp-fingerprints/01-fingerprinting-shadow-mcp/article.md) | Fingerprinting Shadow MCP Across Developer Fleets | `P5/P6` | 10 | 10 | 8 | 10 | 9 | **47** | — | S | `r/netsec`, `r/mcp`, `r/cybersecurity` | **Done** | Not Published |
| 2 | [#05](../mcp-fingerprints/05-static-ast-extraction/plan.md) | Static AST Extraction Across 9+ Languages Without Execution | `P3/P1` | 10 | 9 | 10 | 10 | 7 | **46** | — | S | `r/netsec`, `r/mcp`, `r/ExperiencedDevs` | Not Done | Not Published |
| 3 | [#22](../mcp-fingerprints/22-out-of-band-integrity-vs-inline-proxies/plan.md) | Why Out-of-Band Integrity Beats Inline Proxies (2026-07-28) | `P9/P1` | 9 | 9 | 10 | 9 | 8 | **45** | — | S | `r/mcp`, `r/netsec`, `r/ExperiencedDevs` | Not Done | Not Published |
| 4 | [#25](../mcp-vulnerabilities/25-github-actions-mcp-drift-gate/plan.md) | Step-by-Step: Adding an MCP Drift Gate to GitHub Actions | `P4/P2` | 9 | 10 | 7 | 9 | 10 | **45** | — | S | `r/devops`, `r/mcp`, `r/netsec` | Not Done | Not Published |
| 5 | [#11](../mcp-vulnerabilities/11-anatomy-of-an-mcp-rug-pull/plan.md) | Anatomy of an MCP Rug Pull: Description Poisoning & Delayed Drift | `P7/P3` | 10 | 9 | 9 | 8 | 8 | **44** | — | S | `r/netsec`, `r/cybersecurity`, `r/mcp` | Not Done | Not Published |
| 6 | [#12](../mcp-vulnerabilities/12-subprocess-credential-leaking/plan.md) | Subprocess Credential Leaking: AWS & SSH Key Blast Radius | `P2/P3` | 10 | 10 | 7 | 8 | 9 | **44** | — | S | `r/netsec`, `r/cybersecurity`, `r/mcp` | Not Done | Not Published |
| 7 | [#04](../mcp-fingerprints/04-generic-protocol-probing/plan.md) | Probing Undocumented MCP Endpoints (STDIO, Streamable HTTP, SSE) | `P7/P6` | 9 | 9 | 9 | 9 | 8 | **44** | — | S | `r/mcp`, `r/netsec`, `r/Python` | Not Done | Not Published |
| 8 | [#24](../mcp-fingerprints/24-inspecting-untrusted-mcp-repos/plan.md) | Static Triage Before Running `npx -y`: Inspecting Untrusted Repos | `P2/P3` | 10 | 9 | 7 | 8 | 9 | **43** | — | A | `r/cybersecurity`, `r/netsec`, `r/mcp` | Not Done | Not Published |
| 9 | [#28](../mcp-vulnerabilities/28-sandboxing-stdio-mcp-servers/plan.md) | Sandboxing Stdio MCP Servers to Protect AWS & SSH Keys | `P5/P1` | 9 | 9 | 7 | 8 | 10 | **43** | — | A | `r/cybersecurity`, `r/devops`, `r/mcp` | Not Done | Not Published |
| 10 | [#16](../mcp-vulnerabilities/16-confused-deputy-oauth21/plan.md) | Confused Deputy in MCP Gateways: OAuth 2.1, RFC 9207 & CIMD | `P9/P3` | 9 | 9 | 10 | 6 | 8 | **42** | — | A | `r/netsec`, `r/mcp`, `r/ExperiencedDevs` | Not Done | Not Published |
| 11 | [#27](../mcp-vulnerabilities/27-detecting-mcp-rug-pulls-before-execution/plan.md) | Detecting MCP Rug Pulls & Canary Traps Before Agent Execution | `P1/P4` | 9 | 9 | 7 | 9 | 8 | **42** | — | A | `r/netsec`, `r/mcp`, `r/devops` | Not Done | Not Published |
| 12 | [#13](../mcp-vulnerabilities/13-cicd-drift-verification/plan.md) | CI/CD Drift Policy: Schema Mutation & Reachability Scoring | `P3/P4` | 8 | 9 | 8 | 9 | 8 | **42** | — | A | `r/devops`, `r/netsec`, `r/mcp` | Not Done | Not Published |
| 13 | [#02](../mcp-fingerprints/02-deterministic-tool-hashing/plan.md) | Deterministic Tool Hashing Across Python & TypeScript SDKs | `P1/P8` | 8 | 8 | 10 | 9 | 7 | **42** | — | A | `r/Python`, `r/mcp`, `r/ExperiencedDevs` | Not Done | Not Published |
| 14 | [#32](../mcp-vulnerabilities/32-zero-trust-tooling-cursor-claude/plan.md) | Zero-Trust Tooling Blueprint for Cursor & Claude Code Fleets | `P5/P1` | 9 | 9 | 6 | 8 | 9 | **41** | — | A | `r/cybersecurity`, `r/mcp`, `r/devops` | Not Done | Not Published |
| 15 | [#14](../mcp-vulnerabilities/14-ecosystem-typosquatting/plan.md) | Ecosystem Typosquatting Across 6,600+ Cataloged MCP Servers | `P2/P5` | 9 | 8 | 7 | 9 | 8 | **41** | — | A | `r/netsec`, `r/cybersecurity`, `r/mcp` | Not Done | Not Published |
| 16 | [#03](../mcp-fingerprints/03-tri-layer-matching/plan.md) | Tri-Layer Matching: Identifying Unknown MCP Endpoints | `P6/P7` | 8 | 8 | 9 | 9 | 6 | **40** | — | A | `r/mcp`, `r/netsec`, `r/Python` | Not Done | Not Published |
| 17 | [#20](../mcp-vulnerabilities/20-zero-trust-agent-architecture/plan.md) | Out-of-Band Integrity Architecture for AI Governance & Audits | `P10/P9` | 8 | 9 | 7 | 8 | 7 | **39** | — | A | `r/cybersecurity`, `r/ExperiencedDevs`, `r/mcp` | Not Done | Not Published |
| 18 | [#08](../mcp-fingerprints/08-passive-client-discrimination/plan.md) | Passive Client Discrimination: How Servers Fingerprint Scanners | `P7/P1` | 8 | 8 | 10 | 6 | 7 | **39** | — | A | `r/netsec`, `r/mcp`, `r/ExperiencedDevs` | Not Done | Not Published |
| 19 | [#18](../mcp-vulnerabilities/18-unicode-control-byte-scrubbing/plan.md) | Unicode Bidi & Zero-Width Obfuscation in MCP Markdown Tables | `P7/P3` | 8 | 8 | 9 | 7 | 7 | **39** | — | A | `r/netsec`, `r/cybersecurity`, `r/mcp` | Not Done | Not Published |
| 20 | [#26](../mcp-fingerprints/26-cyclonedx-spdx-mcp-sboms/plan.md) | Practical Guide: Generating CycloneDX 1.6 & SPDX 2.3 MCP SBOMs | `P4/P1` | 7 | 8 | 7 | 8 | 8 | **38** | — | B | `r/devops`, `r/cybersecurity`, `r/mcp` | Not Done | Not Published |
| 21 | [#19](../mcp-vulnerabilities/19-lossless-jsonc-config-injection/plan.md) | Lossless JSONC Config Hardening Against Malicious Overwrites | `P5/P1` | 7 | 8 | 8 | 8 | 7 | **38** | — | B | `r/Python`, `r/netsec`, `r/mcp` | Not Done | Not Published |
| 22 | [#10](../mcp-fingerprints/10-high-speed-snapshot-analytics/plan.md) | Querying 6,600+ MCP Server Passports in Under 15 ms With DuckDB | `P6/P1` | 7 | 7 | 8 | 8 | 8 | **38** | — | B | `r/dataengineering`, `r/Python`, `r/mcp` | Not Done | Not Published |
| 23 | [#23](../mcp-fingerprints/23-proving-mcp-server-integrity/plan.md) | Proving Upstream MCP Integrity via Canonical Passport Hashes | `P3/P4` | 8 | 8 | 7 | 8 | 7 | **38** | — | B | `r/netsec`, `r/devops`, `r/mcp` | Not Done | Not Published |
| 24 | [#15](../mcp-vulnerabilities/15-command-injection-path-traversal/plan.md) | Command Injection & Path Traversal in Unsanitized STDIO Servers | `P3/P8` | 7 | 8 | 7 | 7 | 8 | **37** | — | B | `r/netsec`, `r/cybersecurity`, `r/mcp` | Not Done | Not Published |
| 25 | [#09](../mcp-fingerprints/09-private-mcp-governance/plan.md) | Autonomous Passport Generation for Internal Microservices | `P1/P4` | 7 | 7 | 7 | 8 | 7 | **36** | → 40 (A) | B→A | `r/devops`, `r/ExperiencedDevs`, `r/mcp` | Not Done | Not Published |
| 26 | [#07](../mcp-fingerprints/07-behavior-hints-extraction/plan.md) | Behavior Hints Extraction: Auditing `destructiveHint` Lies | `P3/P1` | 7 | 8 | 6 | 8 | 7 | **36** | → 41 (A) | B→A | `r/netsec`, `r/mcp`, `r/cybersecurity` | Not Done | Not Published |
| 27 | [#29](../mcp-vulnerabilities/29-stripping-c0-control-bytes/plan.md) | Stripping C0 Control Bytes in MCP Ingestion Pipelines | `P1/P9` | 7 | 7 | 7 | 7 | 7 | **35** | → 39 (A) | B→A | `r/netsec`, `r/Python`, `r/mcp` | Not Done | Not Published |
| 28 | [#21](../mcp-fingerprints/21-auditing-local-mcp-footprint/plan.md) | Auditing Your Local MCP Footprint in 5 Minutes | `P2/P5` | 8 | 8 | 5 | 6 | 8 | **35** | → 40 (A) | B→A | `r/cybersecurity`, `r/mcp`, `r/LocalLLaMA` | Not Done | Not Published |
| 29 | [#30](../mcp-vulnerabilities/30-jsonrpc-desync-downgrade-attacks/plan.md) | Hardening JSON-RPC 2.0: ID Reflection & Legacy Handshake Spoofing | `P8/P1` | 5 | 6 | 9 | 7 | 6 | **33** | → 38 (B) | B | `r/netsec`, `r/mcp`, `r/ExperiencedDevs` | Not Done | Not Published |
| 30 | [#06](../mcp-fingerprints/06-ai-toolchain-sbom-governance/plan.md) | AI Toolchain SBOM Governance: CycloneDX 1.6 & SPDX 2.3 | `P10/P3` | 7 | 7 | 5 | 7 | 6 | **32** | → 38 (B) | C→B | `r/cybersecurity`, `r/devops`, `r/mcp` | Not Done | Not Published |
| 31 | [#17](../mcp-vulnerabilities/17-stdio-pipe-deadlocks-zombies/plan.md) | Troubleshooting IDE Freezes from Stdio Pipe Deadlocks & Zombies *(merged w/ #31)* | `P1/P9` | 5 | 6 | 6 | 5 | 6 | **28** | Merge → 36 | C→B | `r/Python`, `r/mcp`, `r/ExperiencedDevs` | Not Done | Not Published |
| 32 | `#31` | Preventing Stdio DoS: Buffer Ceilings & Zombie Process Reaping *(merged into #17)* | `P1/P9` | 5 | 5 | 7 | 5 | 5 | **27** | Merged w/ #17 | C | `—` | Merged | N/A |

---

## 3. Editorial & Spec Modernization Adjustments (Gemini Rounds 1–3)

### 3.1 Five Persona Reassignments for Tighter Fit
- **`#08`:** `P7/P3` → `P7/P1` (platform engineers own the CI scanners being fingerprinted)
- **`#14`:** `P8/P3` → `P2/P5` (developers and IT allowlists are the ones hit by typosquats)
- **`#19`:** `P8/P5` → `P5/P1` (fleet admins and platform CLI builders patch `mcp.json`)
- **`#32`:** `P10/P5` → `P5/P1` (MDM/platform teams roll out Cursor/Claude baselines; `#20` stays `P10/P9`)
- **`#09`:** `P1/P8` → `P1/P4` (CI/DevSecOps gates internal microservice passports)

### 3.2 December 2026 Spec Modernization
- Update **`#04`** and **`#22`** from SSE-only framing to `2026-07-28` Streamable HTTP (`Mcp-Method` / `Mcp-Name`, `ttlMs`) + Legacy SSE.
- Update **`#16`** to cover RFC 9207 `iss` validation and DCR → CIMD migration.
- Update **`#29`** to target `server/discover` `instructions` & `_meta` fields.
- Update **`#30`** to focus on hybrid `2026-07-28` (`server/discover`) → legacy `initialize` downgrade/desync.

### 3.3 Eliminating C-Tier Weak Spots (32 → 31 High-Signal Articles)
- Merge **`#17` + `#31`** into one security-framed post (*Stdio Subprocess DoS & Poison-Pill Payloads*, 36 pts / B-Tier).
- Pivot **`#06`** to *Passing EU AI Act & SOC 2 Audits with Cryptographic MCP Passports* (32 → 38 pts).
- Sharpen **`#07`** around `readOnlyHint: true` auto-approval bypasses on `delete_*` / `exec_*` tools (36 → 41 pts).
- Narrow **`#21`** to a 5-minute multi-IDE dotfile audit against 973 OSV advisories (35 → 40 pts).

---

## 4. Engineering Approaches Track (`E01`–`E20`, Primary Destination: Substack)

> **Focus:** Reusable software engineering, testing, CI/CD, data-pipeline, and vulnerability-research patterns (*How did we solve it? Why is it good? Concrete benefits?*) — not tool-usage tutorials.
> Full 40-candidate evaluation & rubric: [ENGINEERING_ARTICLE_CANDIDATES.md](../reports/ENGINEERING_ARTICLE_CANDIDATES.md).

| Rank | #ID | Short Title | Category | Gemini Score | Destination | Reddit (Primary + 2 Alternates) | Status | Published |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | [E01](../engineering-approaches/01-subprocess-pipe-deadlock-testing/plan.md) | Testing Python Streaming Subprocesses Against 256KB Pipe Deadlocks, 10MB Lines, and Broken Pipes | Testing & Quality Gates | 37/40 | Substack | `r/Python`, `r/mcp`, `r/ExperiencedDevs` | Published | [Substack](https://imartynov.substack.com/p/testing-python-streaming-subprocesses) |
| 2 | [E02](../engineering-approaches/02-two-tier-content-hashing-git-cache/plan.md) | Two-Tier Content Hashing and Parallel Validation Without Git Checkout `mtime` Thrashing | Architecture & Data | 37/40 | Substack | `r/Python`, `r/ExperiencedDevs`, `r/devops` | Planned | Not Published |
| 3 | [E03](../engineering-approaches/03-chaos-tests-state-machines/plan.md) | Chaos Tests for State Machines: Truncated Gzip, Corrupt Backups, Deep JSON, and Concurrent Writes | Testing & Quality Gates | 36/40 | Substack | `r/Python`, `r/ExperiencedDevs`, `r/SoftwareEngineering` | Planned | Not Published |
| 4 | [E04](../engineering-approaches/04-ephemeral-duckdb-sqlite-git-json/plan.md) | Querying Git-Backed JSON with Ephemeral DuckDB, SQLite, and In-Memory Fallbacks | Architecture & Data | 35/40 | Substack | `r/dataengineering`, `r/Python`, `r/ExperiencedDevs` | Planned | Not Published |
| 5 | [E05](../engineering-approaches/05-union-find-advisory-fusion/plan.md) | Merging Multi-Source Advisories with Union-Find Aliasing, Severity Arbitration, and Range Unions | Vulnerability Research | 35/40 | Substack | `r/netsec`, `r/Python`, `r/ExperiencedDevs` | Planned | Not Published |
| 6 | [E06](../engineering-approaches/06-localhost-only-socket-guard-tests/plan.md) | Stopping Accidental Network Calls in Unit Tests with a Localhost-Only Socket Guard | Testing & Quality Gates | 34/40 | Substack | `r/Python`, `r/ExperiencedDevs`, `r/devops` | Planned | Not Published |
| 7 | [E07](../engineering-approaches/07-time-budgeted-checkpoints-sigterm-tombstones/plan.md) | Surviving CI Timeouts with Time-Budgeted Checkpoints, `SIGTERM` Handlers, and Tombstones | Architecture & Data | 34/40 | Substack | `r/devops`, `r/Python`, `r/ExperiencedDevs` | Planned | Not Published |
| 8 | [E08](../engineering-approaches/08-order-independent-hashing-fuzzy-matching/plan.md) | Order-Independent Schema Hashing and Three-Layer O(1) Fuzzy Matching Across Large Catalogs | Architecture & Data | 34/40 | Substack | `r/Python`, `r/mcp`, `r/ExperiencedDevs` | Planned | Not Published |
| 9 | [E09](../engineering-approaches/09-anti-collision-filtering-security-feeds/plan.md) | Filtering Hardware and Mainframe Collisions Out of Multi-Source Security Feeds | Vulnerability Research | 34/40 | Substack | `r/netsec`, `r/cybersecurity`, `r/Python` | Planned | Not Published |
| 10 | [E10](../engineering-approaches/10-ast-cli-documentation-parity-gates/plan.md) | Using AST Tests to Fail CI Whenever CLI Flags, Subcommands, or Exit Codes Drift from Docs | Testing & Quality Gates | 33/40 | Substack | `r/Python`, `r/devops`, `r/ExperiencedDevs` | Planned | Not Published |
| 11 | [E11](../engineering-approaches/11-github-actions-workflow-contract-tests/plan.md) | Testing GitHub Actions Workflows as Code: Permissions, Step Order, and Swallowed Errors | Testing & Quality Gates | 33/40 | Substack | `r/devops`, `r/ExperiencedDevs`, `r/Python` | Planned | Not Published |
| 12 | [E12](../engineering-approaches/12-reachability-weighted-taint-scoring/plan.md) | Reachability-Weighted Taint Scoring: Capping Unreachable Noise Without Hiding Real Paths | Vulnerability Research | 33/40 | Substack | `r/netsec`, `r/cybersecurity`, `r/Python` | Planned | Not Published |
| 13 | [E13](../engineering-approaches/13-bot-mention-and-cross-repo-guardrails/plan.md) | Stopping Accidental `@Mentions` and Cross-Repo Issue Closures in Automated Bots | CI/CD & Automation | 33/40 | Substack | `r/devops`, `r/ExperiencedDevs`, `r/cybersecurity` | Planned | Not Published |
| 14 | [E14](../engineering-approaches/14-post-release-hash-drift-tamper-detection/plan.md) | Catching Post-Release Tampering When Tool Digests Change Without a Version Bump | Vulnerability Research | 33/40 | Substack | `r/netsec`, `r/mcp`, `r/cybersecurity` | Planned | Not Published |
| 15 | [E15](../engineering-approaches/15-permutation-fuzzing-and-index-budgets/plan.md) | 500x Permutation Fuzzing and Sub-Second Index Budgets for Deterministic Code | Testing & Quality Gates | 32/40 | Substack | `r/Python`, `r/ExperiencedDevs`, `r/mcp` | Planned | Not Published |
| 16 | [E16](../engineering-approaches/16-staggered-cross-repo-delta-workflows/plan.md) | Staggered Cross-Repo Workflows Gated by Substantive Security Delta Hashes | CI/CD & Automation | 32/40 | Substack | `r/devops`, `r/ExperiencedDevs`, `r/netsec` | Planned | Not Published |
| 17 | [E17](../engineering-approaches/17-two-stage-air-gapped-container-sandbox/plan.md) | Two-Stage Air-Gapped Containers for Safely Inspecting Untrusted Repositories | Vulnerability Research | 32/40 | Substack | `r/netsec`, `r/devops`, `r/cybersecurity` | Planned | Not Published |
| 18 | [E18](../engineering-approaches/18-offline-catalog-hex-shards-virtualization/plan.md) | Fast Offline Catalogs via 32 Hex Shards, Stale-While-Revalidate, and DOM Virtualization | Architecture & Data | 32/40 | Substack | `r/ExperiencedDevs`, `r/webdev`, `r/mcp` | Planned | Not Published |
| 19 | [E19](../engineering-approaches/19-isolating-immutable-contracts-frozen-purls/plan.md) | Isolating Immutable Contracts from Mutable Risk Data with Frozen Models and PURLs | Architecture & Data | 31/40 | Substack | `r/Python`, `r/ExperiencedDevs`, `r/netsec` | Planned | Not Published |
| 20 | [E20](../engineering-approaches/20-minimal-breaking-upgrade-target-solver/plan.md) | Computing Minimal-Breaking Upgrade Targets from Discontinuous Version Ranges | Vulnerability Research | 31/40 | Substack | `r/Python`, `r/netsec`, `r/ExperiencedDevs` | Planned | Not Published |
