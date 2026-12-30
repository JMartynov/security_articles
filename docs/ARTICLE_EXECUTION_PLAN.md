# Article Execution Plan & Ranking Roadmap

> **Last updated:** `2026-12-27` · **Total core scope:** 37 active slots (`#01`–`#38`, with `#17` + `#31` merged) · **Done:** `2 / 37` (`#01`, `#11`) · **Published:** `2 / 37` (`#01` Medium, `#11` Dev.to) · **Engineering Track:** `20` (`E01` Published on Substack) · **New Top 10 Wave:** `10` (`N01–N10`)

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

| Rank | #ID | Short Title | Persona | D1 | D2 | D3 | D4 | D5 | Score | Round 3 Lift | Tier | Status | Published |
|:---:|:---:|---|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | [#01](../mcp-fingerprints/01-fingerprinting-shadow-mcp/article.md) | Fingerprinting Shadow MCP Across Developer Fleets | `P5/P6` | 10 | 10 | 8 | 10 | 9 | **47** | — | S | **Done** | [Published (Medium)](https://medium.com/@gorbunovaelena641/fingerprinting-shadow-mcp-how-to-audit-14-ai-agents-across-your-developer-fleet-b8e11e2c232f) |
| 2 | [#05](../mcp-fingerprints/05-static-ast-extraction/plan.md) | Static AST Extraction Across 9+ Languages Without Execution | `P3/P1` | 10 | 9 | 10 | 10 | 7 | **46** | — | S | Not Done | Not Published |
| 3 | [#22](../mcp-fingerprints/22-out-of-band-integrity-vs-inline-proxies/plan.md) | Why Out-of-Band Integrity Beats Inline Proxies (2026-07-28) | `P9/P1` | 9 | 9 | 10 | 9 | 8 | **45** | — | S | Not Done | Not Published |
| 4 | [#25](../mcp-vulnerabilities/25-github-actions-mcp-drift-gate/plan.md) | Step-by-Step: Adding an MCP Drift Gate to GitHub Actions | `P4/P2` | 9 | 10 | 7 | 9 | 10 | **45** | — | S | Not Done | Not Published |
| 5 | [#11](../mcp-vulnerabilities/11-anatomy-of-an-mcp-rug-pull/article.md) | Anatomy of an MCP Rug Pull: Description Poisoning & Delayed Drift | `P7/P3` | 10 | 9 | 9 | 8 | 8 | **44** | — | S | **Done** | [Published (Dev.to)](https://dev.to/ivan_martynov/anatomy-of-an-mcp-rug-pull-tool-description-poisoning-without-schema-changes-pc0) |
| 6 | [#12](../mcp-vulnerabilities/12-subprocess-credential-leaking/plan.md) | Subprocess Credential Leaking: AWS & SSH Key Blast Radius | `P2/P3` | 10 | 10 | 7 | 8 | 9 | **44** | — | S | Not Done | Not Published |
| 7 | [#04](../mcp-fingerprints/04-generic-protocol-probing/plan.md) | Probing Undocumented MCP Endpoints (STDIO, Streamable HTTP, SSE) | `P7/P6` | 9 | 9 | 9 | 9 | 8 | **44** | — | S | Not Done | Not Published |
| 8 | [#24](../mcp-fingerprints/24-inspecting-untrusted-mcp-repos/plan.md) | Static Triage Before Running `npx -y`: Inspecting Untrusted Repos | `P2/P3` | 10 | 9 | 7 | 8 | 9 | **43** | — | A | Not Done | Not Published |
| 9 | [#28](../mcp-vulnerabilities/28-sandboxing-stdio-mcp-servers/plan.md) | Sandboxing Stdio MCP Servers to Protect AWS & SSH Keys | `P5/P1` | 9 | 9 | 7 | 8 | 10 | **43** | — | A | Not Done | Not Published |
| 10 | [#16](../mcp-vulnerabilities/16-confused-deputy-oauth21/plan.md) | Confused Deputy in MCP Gateways: OAuth 2.1, RFC 9207 & CIMD | `P9/P3` | 9 | 9 | 10 | 6 | 8 | **42** | — | A | Not Done | Not Published |
| 11 | [#27](../mcp-vulnerabilities/27-detecting-mcp-rug-pulls-before-execution/plan.md) | Detecting MCP Rug Pulls & Canary Traps Before Agent Execution | `P1/P4` | 9 | 9 | 7 | 9 | 8 | **42** | — | A | Not Done | Not Published |
| 12 | [#13](../mcp-vulnerabilities/13-cicd-drift-verification/plan.md) | CI/CD Drift Policy: Schema Mutation & Reachability Scoring | `P3/P4` | 8 | 9 | 8 | 9 | 8 | **42** | — | A | Not Done | Not Published |
| 13 | [#02](../mcp-fingerprints/02-deterministic-tool-hashing/plan.md) | Deterministic Tool Hashing Across Python & TypeScript SDKs | `P1/P8` | 8 | 8 | 10 | 9 | 7 | **42** | — | A | Not Done | Not Published |
| 14 | [#32](../mcp-vulnerabilities/32-zero-trust-tooling-cursor-claude/plan.md) | Zero-Trust Tooling Blueprint for Cursor & Claude Code Fleets | `P5/P1` | 9 | 9 | 6 | 8 | 9 | **41** | — | A | Not Done | Not Published |
| 15 | [#14](../mcp-vulnerabilities/14-ecosystem-typosquatting/plan.md) | Ecosystem Typosquatting Across 6,600+ Cataloged MCP Servers | `P2/P5` | 9 | 8 | 7 | 9 | 8 | **41** | — | A | Not Done | Not Published |
| 16 | [#03](../mcp-fingerprints/03-tri-layer-matching/plan.md) | Tri-Layer Matching: Identifying Unknown MCP Endpoints | `P6/P7` | 8 | 8 | 9 | 9 | 6 | **40** | — | A | Not Done | Not Published |
| 17 | [#20](../mcp-vulnerabilities/20-zero-trust-agent-architecture/plan.md) | Out-of-Band Integrity Architecture for AI Governance & Audits | `P10/P9` | 8 | 9 | 7 | 8 | 7 | **39** | — | A | Not Done | Not Published |
| 18 | [#08](../mcp-fingerprints/08-passive-client-discrimination/plan.md) | Passive Client Discrimination: How Servers Fingerprint Scanners | `P7/P1` | 8 | 8 | 10 | 6 | 7 | **39** | — | A | Not Done | Not Published |
| 19 | [#18](../mcp-vulnerabilities/18-unicode-control-byte-scrubbing/plan.md) | Unicode Bidi & Zero-Width Obfuscation in MCP Markdown Tables | `P7/P3` | 8 | 8 | 9 | 7 | 7 | **39** | — | A | Not Done | Not Published |
| 20 | [#26](../mcp-fingerprints/26-cyclonedx-spdx-mcp-sboms/plan.md) | Practical Guide: Generating CycloneDX 1.6 & SPDX 2.3 MCP SBOMs | `P4/P1` | 7 | 8 | 7 | 8 | 8 | **38** | — | B | Not Done | Not Published |
| 21 | [#19](../mcp-vulnerabilities/19-lossless-jsonc-config-injection/plan.md) | Lossless JSONC Config Hardening Against Malicious Overwrites | `P5/P1` | 7 | 8 | 8 | 8 | 7 | **38** | — | B | Not Done | Not Published |
| 22 | [#10](../mcp-fingerprints/10-high-speed-snapshot-analytics/plan.md) | Querying 6,600+ MCP Server Passports in Under 15 ms With DuckDB | `P6/P1` | 7 | 7 | 8 | 8 | 8 | **38** | — | B | Not Done | Not Published |
| 23 | [#23](../mcp-fingerprints/23-proving-mcp-server-integrity/plan.md) | Proving Upstream MCP Integrity via Canonical Passport Hashes | `P3/P4` | 8 | 8 | 7 | 8 | 7 | **38** | — | B | Not Done | Not Published |
| 24 | [#15](../mcp-vulnerabilities/15-command-injection-path-traversal/plan.md) | Command Injection & Path Traversal in Unsanitized STDIO Servers | `P3/P8` | 7 | 8 | 7 | 7 | 8 | **37** | — | B | Not Done | Not Published |
| 25 | [#09](../mcp-fingerprints/09-private-mcp-governance/plan.md) | Autonomous Passport Generation for Internal Microservices | `P1/P4` | 7 | 7 | 7 | 8 | 7 | **36** | → 40 (A) | B→A | Not Done | Not Published |
| 26 | [#07](../mcp-fingerprints/07-behavior-hints-extraction/plan.md) | Behavior Hints Extraction: Auditing `destructiveHint` Lies | `P3/P1` | 7 | 8 | 6 | 8 | 7 | **36** | → 41 (A) | B→A | Not Done | Not Published |
| 27 | [#29](../mcp-vulnerabilities/29-stripping-c0-control-bytes/plan.md) | Stripping C0 Control Bytes in MCP Ingestion Pipelines | `P1/P9` | 7 | 7 | 7 | 7 | 7 | **35** | → 39 (A) | B→A | Not Done | Not Published |
| 28 | [#21](../mcp-fingerprints/21-auditing-local-mcp-footprint/plan.md) | Auditing Your Local MCP Footprint in 5 Minutes | `P2/P5` | 8 | 8 | 5 | 6 | 8 | **35** | → 40 (A) | B→A | Not Done | Not Published |
| 29 | [#30](../mcp-vulnerabilities/30-jsonrpc-desync-downgrade-attacks/plan.md) | Hardening JSON-RPC 2.0: ID Reflection & Legacy Handshake Spoofing | `P8/P1` | 5 | 6 | 9 | 7 | 6 | **33** | → 38 (B) | B | Not Done | Not Published |
| 30 | [#06](../mcp-fingerprints/06-ai-toolchain-sbom-governance/plan.md) | AI Toolchain SBOM Governance: CycloneDX 1.6 & SPDX 2.3 | `P10/P3` | 7 | 7 | 5 | 7 | 6 | **32** | → 38 (B) | C→B | Not Done | Not Published |
| 31 | [#17](../mcp-vulnerabilities/17-stdio-pipe-deadlocks-zombies/plan.md) | Troubleshooting IDE Freezes from Stdio Pipe Deadlocks & Zombies *(merged w/ #31)* | `P1/P9` | 5 | 6 | 6 | 5 | 6 | **28** | Merge → 36 | C→B | Not Done | Not Published |
| 32 | `#31` | Preventing Stdio DoS: Buffer Ceilings & Zombie Process Reaping *(merged into #17)* | `P1/P9` | 5 | 5 | 7 | 5 | 5 | **27** | Merged w/ #17 | C | Merged | N/A |
| 33 | [#33](../mcp-vulnerabilities/33-nested-schema-and-connect-time-rug-pull-defense/plan.md) | Closing the Rug Pull Gap: Recursive Schema Hashing & Connect-Time Drift Defense *(sequel to #11; unblocked — Task 107 & Task 172 shipped)* | `P3/P7` | — | — | — | — | — | **New** | — | S | Not Done | Not Published |
| 34 | [#34](../mcp-vulnerabilities/34-dual-hash-spoof-detection-skeleton-hash/plan.md) | Dual-Hash Spoof Detection: Pairing `description_hash` with UTS #39 `skeleton_hash` in MCP Security *(unblocked — Task 108 & Task 173 shipped)* | `P3/P7` | — | — | — | — | — | **New** | — | S | Not Done | Not Published |
| 35 | [#35](../mcp-vulnerabilities/35-per-client-truncation-matrices-context-clipping/plan.md) | Per-Client Truncation Matrices: Defending Multi-IDE Teams Against Differential Context Clipping in MCP *(unblocked — Task 108 & Task 173 shipped)* | `P3/P7` | — | — | — | — | — | **New** | — | S | Not Done | Not Published |
| 36 | [#36](../mcp-vulnerabilities/36-outside-tree-lockfiles-and-accept-diff/plan.md) | Never Trust an In-Repo MCP Lockfile: Outside-Tree Baselines and Diff-Anchored Approvals (`--accept-diff`) *(unblocked — Task 108 & Task 173 shipped)* | `P3/P7` | — | — | — | — | — | **New** | — | S | Not Done | Not Published |
| 37 | [#37](../mcp-vulnerabilities/37-context-aware-import-linting-mcp/plan.md) | A Tool Description Is a Promise, Not a Program: Context-Aware Import Linting for MCP (`IMPORT_LINT_REJECTED`) *(unblocked — Task 108 & Task 173 shipped)* | `P3/P7` | — | — | — | — | — | **New** | — | S | Not Done | Not Published |
| 38 | [#38](../mcp-vulnerabilities/38-slot-rebinding-and-pure-relocation-policy/plan.md) | Slot-Rebinding Attacks in MCP: Detecting `PURE_RELOCATION` and Governing Schema Refactors (`--allow-pure-moves`) *(unblocked — Task 108 & Task 173 shipped)* | `P3/P7` | — | — | — | — | — | **New** | — | S | Not Done | Not Published |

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

| Rank | #ID | Short Title | Category | Gemini Score | Destination | Status | Published |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | [E01](../engineering-approaches/01-subprocess-pipe-deadlock-testing/plan.md) | Testing Python Streaming Subprocesses Against 256KB Pipe Deadlocks, 10MB Lines, and Broken Pipes | Testing & Quality Gates | 37/40 | Substack | Published | [Substack](https://imartynov.substack.com/p/testing-python-streaming-subprocesses) |
| 2 | [E02](../engineering-approaches/02-two-tier-content-hashing-git-cache/plan.md) | Two-Tier Content Hashing and Parallel Validation Without Git Checkout `mtime` Thrashing | Architecture & Data | 37/40 | Substack | Planned | Not Published |
| 3 | [E03](../engineering-approaches/03-chaos-tests-state-machines/plan.md) | Chaos Tests for State Machines: Truncated Gzip, Corrupt Backups, Deep JSON, and Concurrent Writes | Testing & Quality Gates | 36/40 | Substack | Planned | Not Published |
| 4 | [E04](../engineering-approaches/04-ephemeral-duckdb-sqlite-git-json/plan.md) | Querying Git-Backed JSON with Ephemeral DuckDB, SQLite, and In-Memory Fallbacks | Architecture & Data | 35/40 | Substack | Planned | Not Published |
| 5 | [E05](../engineering-approaches/05-union-find-advisory-fusion/plan.md) | Merging Multi-Source Advisories with Union-Find Aliasing, Severity Arbitration, and Range Unions | Vulnerability Research | 35/40 | Substack | Planned | Not Published |
| 6 | [E06](../engineering-approaches/06-localhost-only-socket-guard-tests/plan.md) | Stopping Accidental Network Calls in Unit Tests with a Localhost-Only Socket Guard | Testing & Quality Gates | 34/40 | Substack | Planned | Not Published |
| 7 | [E07](../engineering-approaches/07-time-budgeted-checkpoints-sigterm-tombstones/plan.md) | Surviving CI Timeouts with Time-Budgeted Checkpoints, `SIGTERM` Handlers, and Tombstones | Architecture & Data | 34/40 | Substack | Planned | Not Published |
| 8 | [E08](../engineering-approaches/08-order-independent-hashing-fuzzy-matching/plan.md) | Order-Independent Schema Hashing and Three-Layer O(1) Fuzzy Matching Across Large Catalogs | Architecture & Data | 34/40 | Substack | Planned | Not Published |
| 9 | [E09](../engineering-approaches/09-anti-collision-filtering-security-feeds/plan.md) | Filtering Hardware and Mainframe Collisions Out of Multi-Source Security Feeds | Vulnerability Research | 34/40 | Substack | Planned | Not Published |
| 10 | [E10](../engineering-approaches/10-ast-cli-documentation-parity-gates/plan.md) | Using AST Tests to Fail CI Whenever CLI Flags, Subcommands, or Exit Codes Drift from Docs | Testing & Quality Gates | 33/40 | Substack | Planned | Not Published |
| 11 | [E11](../engineering-approaches/11-github-actions-workflow-contract-tests/plan.md) | Testing GitHub Actions Workflows as Code: Permissions, Step Order, and Swallowed Errors | Testing & Quality Gates | 33/40 | Substack | Planned | Not Published |
| 12 | [E12](../engineering-approaches/12-reachability-weighted-taint-scoring/plan.md) | Reachability-Weighted Taint Scoring: Capping Unreachable Noise Without Hiding Real Paths | Vulnerability Research | 33/40 | Substack | Planned | Not Published |
| 13 | [E13](../engineering-approaches/13-bot-mention-and-cross-repo-guardrails/plan.md) | Stopping Accidental `@Mentions` and Cross-Repo Issue Closures in Automated Bots | CI/CD & Automation | 33/40 | Substack | Planned | Not Published |
| 14 | [E14](../engineering-approaches/14-post-release-hash-drift-tamper-detection/plan.md) | Catching Post-Release Tampering When Tool Digests Change Without a Version Bump | Vulnerability Research | 33/40 | Substack | Planned | Not Published |
| 15 | [E15](../engineering-approaches/15-permutation-fuzzing-and-index-budgets/plan.md) | 500x Permutation Fuzzing and Sub-Second Index Budgets for Deterministic Code | Testing & Quality Gates | 32/40 | Substack | Planned | Not Published |
| 16 | [E16](../engineering-approaches/16-staggered-cross-repo-delta-workflows/plan.md) | Staggered Cross-Repo Workflows Gated by Substantive Security Delta Hashes | CI/CD & Automation | 32/40 | Substack | Planned | Not Published |
| 17 | [E17](../engineering-approaches/17-two-stage-air-gapped-container-sandbox/plan.md) | Two-Stage Air-Gapped Containers for Safely Inspecting Untrusted Repositories | Vulnerability Research | 32/40 | Substack | Planned | Not Published |
| 18 | [E18](../engineering-approaches/18-offline-catalog-hex-shards-virtualization/plan.md) | Fast Offline Catalogs via 32 Hex Shards, Stale-While-Revalidate, and DOM Virtualization | Architecture & Data | 32/40 | Substack | Planned | Not Published |
| 19 | [E19](../engineering-approaches/19-isolating-immutable-contracts-frozen-purls/plan.md) | Isolating Immutable Contracts from Mutable Risk Data with Frozen Models and PURLs | Architecture & Data | 31/40 | Substack | Planned | Not Published |
| 20 | [E20](../engineering-approaches/20-minimal-breaking-upgrade-target-solver/plan.md) | Computing Minimal-Breaking Upgrade Targets from Discontinuous Version Ranges | Vulnerability Research | 31/40 | Substack | Planned | Not Published |

---

## 5. New Cross-Repo Top 10 Expansion (`N01`–`N10`, Evaluated `2026-12-27`)

> **Full 30-idea scoring, saturation audit, individual deep-dives, and 6-platform spread:** [NEW_ARTICLE_CANDIDATES_TOP10_2026-12-27.md](../reports/NEW_ARTICLE_CANDIDATES_TOP10_2026-12-27.md) *(Gemini session `10763b8bb0d4ad73`)*.

| Wave | #ID | Idea # | Working Title | Rating (`/50`) | Fit & Diff (`/10`) | Primary Home → Cross-Post | Reddit (1x) | HN Title (`<= 80c`) | Status |
| :---: | :---: | :---: | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| 1 | [`N01`](../mcp-vulnerabilities/39-hardening-localhost-ai-bridges/article.md) | `#2` | Why `127.0.0.1` Is Not a Trust Boundary: Locking Down Localhost AI Bridges | **46** | `9.5` | **Substack** → Dev.to → Medium | `r/cybersecurity` | `Hardening localhost AI bridges against cross-origin command execution` | **Ready** |
| 2 | [`N02`](../engineering-approaches/21-keyless-cosign-nofollow-verification/article.md) | `#23+#4` | Signing Data Feeds With Cosign—and Reading Bundles Without TOCTOU Races | **46** | `9.5` | **Dev.to** → Substack → Medium | `r/devops` | `Keyless Cosign for data archives plus TOCTOU-safe bundle verification` | **Ready** |
| 3 | [`N03`](../mcp-vulnerabilities/40-batch-jsonrpc-list-changed-quarantine/article.md) | `#9` | Mutating Tool Contracts Mid-Session: Quarantining `tools/list_changed` in MCP Proxies | **46** | `8.5` | **Substack** → Dev.to → Medium | `r/mcp` | `Quarantining MCP tools/list_changed mutations inside JSON-RPC batches` | [Published (Dev.to)](https://dev.to/ivan_martynov/mutating-tool-contracts-mid-session-quarantining-toolslistchanged-in-mcp-proxies-3bm) |
| 4 | [`N04`](../engineering-approaches/22-differential-fuzzing-hypothesis-tiktoken/article.md) | `#12` | Catching Canonicalizer & Tokenizer Drift With Hypothesis + `tiktoken` Oracles | **44** | `9.0` | **Substack** → Medium → Dev.to | `r/cybersecurity` | `Differential fuzzing canonicalizers with Hypothesis and tiktoken` | **Ready** |
| 5 | [`N05`](../mcp-vulnerabilities/41-composition-tool-collision-shadowing/article.md) | `#6` | When Two Safe MCP Servers Collide: Composition-Time Tool Shadowing | **43** | `8.5` | **Substack** → Dev.to → Medium | `r/mcp` | *Skip* | **Ready** |
| 6 | [`N06`](../engineering-approaches/23-multi-client-schema-normalization-cst-patching/article.md) | `#27+#3` | Normalizing 24 AI Client Configs—and Patching YAML, TOML, and JSONC Losslessly | **42** | `8.0` | **Medium** → Dev.to → Substack | `r/devops` | *Skip* | **Ready** |
| 7 | [`N07`](../mcp-vulnerabilities/42-kev-epss-openssf-composite-risk-scoring/article.md) | `#8` | Stop Triaging AI Tools by Raw CVSS: Fusing CISA KEV, EPSS, and OpenSSF Malware | **40** | `8.5` | **Medium** → Substack → Dev.to | `r/cybersecurity` | *Skip* | **Ready** |
| 8 | [`N08`](../mcp-vulnerabilities/43-injection-safe-install-recipes/article.md) | `#24` | Stop Turning MCP Catalog Entries Into Shell RCE: Safe Install Recipes in Python | **47** | `9.5` | **Dev.to** → Substack → Medium | `r/cybersecurity` | `Safe install recipes for MCP registries: stopping shell RCE in docs` | **Ready** |
| 9 | [`N09`](../engineering-approaches/24-pure-stdlib-lsp-server-ai-configs/article.md) | `#1` | Writing a Zero-Dependency LSP Server in Python: Framing, UTF-16 Offsets, Diagnostics | **44** | `9.0` | **Dev.to** → Substack → Medium | `r/devops` | `Show HN: Pure-stdlib Python LSP server for AI configs with UTF-16 offsets` | **Ready** |
| 10 | [`N10`](../engineering-approaches/25-seeded-mutation-fuzzing-redacted-reproducers/article.md) | `#11` | Fuzzing MCP `tools/call` Schemas Without Leaking Host Secrets in Reproducers | **43** | `8.5` | **Dev.to** → Substack → Medium | `r/mcp` | `Seeded mutation fuzzing on MCP tools/call with redacted reproducers` | **Ready** |
| 11 | [`N11`](../mcp-vulnerabilities/44-proxy-live-cve-blocking/article.md) | `#114` | Blocking Vulnerable & Malicious MCP Servers Live Inside the Proxy | — | — | **Substack** → Dev.to → Medium | `r/mcp` | `Blocking vulnerable and malicious MCP servers live in an inline proxy` | [Published (r/mcp)](https://www.reddit.com/r/mcp/comments/1yxin1y/blocking_vulnerable_and_mal_mcp_servers_live_at/) |
| 11 | [`N11`](../mcp-vulnerabilities/44-proxy-live-cve-blocking/plan.md) | `#114` | Blocking Vulnerable & Malicious MCP Servers Live Inside the Proxy | — | — | **Substack** → Dev.to → Medium | `r/mcp` | `Blocking vulnerable and malicious MCP servers live in an inline proxy` | **Planned** *(blocked on `mcp-vulnerabilities#114`)* |
