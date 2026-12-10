# Engineering & Security Research Article Candidates (Top 20 of 40)

**Date:** 2026-12-10  
**Source Codebases:** `mcp-fingerprints`, `mcp-vulnerabilities`  
**Evaluation:** 40 candidates scored across 4 dimensions, Top 20 selected

> **Editorial Focus:** Reusable software engineering, testing, CI/CD, data-pipeline, and vulnerability-research approaches (*How did we solve it? Why is it good? What are the concrete benefits?*) — not tool usage guides and not language-level syntax tricks.

## Top 20 Selected Article Candidates

| Rank | ID | Score | Category | Working Title | Repo Anchor | Target Directory | Status |
|---:|---|---:|---|---|---|---|---|
| 1 | E01 | 37/40 | Testing & Quality Gates | Testing Streaming Subprocesses Against 256KB Pipe Deadlocks, 10MB Lines, and Broken Pipes | `mcp-vulnerabilities` | `engineering-approaches/01-subprocess-pipe-deadlock-testing/` | Planned |
| 2 | E02 | 37/40 | Architecture & Data Engineering | Two-Tier Content Hashing and Parallel Validation Without Git Checkout `mtime` Thrashing | `mcp-fingerprints` | `engineering-approaches/02-two-tier-content-hashing-git-cache/` | Planned |
| 3 | E03 | 36/40 | Testing & Quality Gates | Chaos Tests for State Machines: Truncated Gzip, Corrupt Backups, Deep JSON, and Concurrent Writes | Both | `engineering-approaches/03-chaos-tests-state-machines/` | Planned |
| 4 | E04 | 35/40 | Architecture & Data Engineering | Querying Git-Backed JSON with Ephemeral DuckDB, SQLite, and In-Memory Fallbacks | `mcp-fingerprints` | `engineering-approaches/04-ephemeral-duckdb-sqlite-git-json/` | Planned |
| 5 | E05 | 35/40 | Vulnerability Research & Defense | Merging Multi-Source Advisories with Union-Find Aliasing, Severity Arbitration, and Range Unions | `mcp-vulnerabilities` | `engineering-approaches/05-union-find-advisory-fusion/` | Planned |
| 6 | E06 | 34/40 | Testing & Quality Gates | Stopping Accidental Network Calls in Unit Tests with a Localhost-Only Socket Guard | Both | `engineering-approaches/06-localhost-only-socket-guard-tests/` | Planned |
| 7 | E07 | 34/40 | Architecture & Data Engineering | Surviving CI Timeouts with Time-Budgeted Checkpoints, `SIGTERM` Handlers, and Tombstones | `mcp-fingerprints` | `engineering-approaches/07-time-budgeted-checkpoints-sigterm-tombstones/` | Planned |
| 8 | E08 | 34/40 | Architecture & Data Engineering | Order-Independent Schema Hashing and Three-Layer O(1) Fuzzy Matching Across Large Catalogs | `mcp-fingerprints` | `engineering-approaches/08-order-independent-hashing-fuzzy-matching/` | Planned |
| 9 | E09 | 34/40 | Vulnerability Research & Defense | Filtering Hardware and Mainframe Collisions Out of Multi-Source Security Feeds | `mcp-vulnerabilities` | `engineering-approaches/09-anti-collision-filtering-security-feeds/` | Planned |
| 10 | E10 | 33/40 | Testing & Quality Gates | Using AST Tests to Fail CI Whenever CLI Flags, Subcommands, or Exit Codes Drift from Docs | Both | `engineering-approaches/10-ast-cli-documentation-parity-gates/` | Planned |
| 11 | E11 | 33/40 | Testing & Quality Gates | Testing GitHub Actions Workflows as Code: Permissions, Step Order, and Swallowed Errors | Both | — | Planned |
| 12 | E12 | 33/40 | Vulnerability Research & Defense | Reachability-Weighted Taint Scoring: Capping Unreachable Noise Without Hiding Real Paths | `mcp-vulnerabilities` | — | Planned |
| 13 | E13 | 33/40 | CI/CD & Supply-Chain Automation | Stopping Accidental `@Mentions` and Cross-Repo Issue Closures in Automated Bots | Both | — | Planned |
| 14 | E14 | 33/40 | Vulnerability Research & Defense | Catching Post-Release Tampering When Tool Digests Change Without a Version Bump | Both | — | Planned |
| 15 | E15 | 32/40 | Testing & Quality Gates | 500x Permutation Fuzzing and Sub-Second Index Budgets for Deterministic Code | `mcp-fingerprints` | — | Planned |
| 16 | E16 | 32/40 | CI/CD & Supply-Chain Automation | Staggered Cross-Repo Workflows Gated by Substantive Security Delta Hashes | Both | — | Planned |
| 17 | E17 | 32/40 | Vulnerability Research & Defense | Two-Stage Air-Gapped Containers for Safely Inspecting Untrusted Repositories | `mcp-vulnerabilities` | — | Planned |
| 18 | E18 | 32/40 | Architecture & Data Engineering | Fast Offline Catalogs via 32 Hex Shards, Stale-While-Revalidate, and DOM Virtualization | Both | — | Planned |
| 19 | E19 | 31/40 | Architecture & Data Engineering | Isolating Immutable Contracts from Mutable Risk Data with Frozen Models and PURLs | Both | — | Planned |
| 20 | E20 | 31/40 | Vulnerability Research & Defense | Computing Minimal-Breaking Upgrade Targets from Discontinuous Version Ranges | `mcp-vulnerabilities` | — | Planned |

## Detailed Breakdown of Top 20

### E01 — Testing Streaming Subprocesses Against 256KB Pipe Deadlocks, 10MB Lines, and Broken Pipes (37/40)

- **Category:** Testing & Quality Gates
- **Anchor:** `mcp-vulnerabilities` (`tests/test_acceptance_transport_deadlock.py`, `src/mcp_vulnerabilities/probe/transport.py`)
- **Reader Hook:** Your subprocess wrapper works fine in local tests until a noisy child process fills a 256 KB pipe buffer and deadlocks the parent.
- **How We Did It:** Built fault-injection harnesses around subprocess stream bridges that simulate interleaved logs, single lines over 10 MB, stalled child processes, broken pipes, and 256 KB `stderr` buffer saturation, asserting non-blocking drain behavior and clean teardown.
- **Why It's Good & Benefits:** Subprocess bridges pass normal unit tests yet freeze or crash under realistic log bursts or full OS pipe buffers. Engineers building CLI wrappers, proxies, or runners get deterministic tests that catch deadlocks before production.

### E02 — Two-Tier Content Hashing and Parallel Validation Without Git Checkout `mtime` Thrashing (37/40)

- **Category:** Architecture & Data Engineering
- **Anchor:** `mcp-fingerprints` (`src/mcp_fingerprints/cache.py`, `schema_validator.py`)
- **Reader Hook:** A `git checkout` or rebase just reset your file timestamps, turning your fast incremental linter into a slow full-repo scan.
- **How We Did It:** Paired a fast `st_size` + `st_mtime_ns` pre-filter (Tier 1) with a streaming 64 KB SHA-256 content check (Tier 2) and `ProcessPoolExecutor` batch validation so unchanged files skip re-verification even after timestamp shifts.
- **Why It's Good & Benefits:** Naive `mtime` caches thrash on Git operations, while hashing every file from scratch wastes CPU. Teams get sub-second incremental local and CI runs across 5,000+ files without false cache misses.

### E03 — Chaos Tests for State Machines: Truncated Gzip, Corrupt Backups, Deep JSON, and Concurrent Writes (36/40)

- **Category:** Testing & Quality Gates
- **Anchor:** Both (`tests/test_acceptance_chaos_hardening.py`, `src/mcp_vulnerabilities/state.py`)
- **Reader Hook:** Clean happy-path tests will not warn you when a truncated archive, deep JSON frame, or concurrent write corrupts your state file.
- **How We Did It:** Subjected persistence and protocol handlers to truncated gzip streams, `.corrupt.bak` state-recovery paths, 1,500-deep nested JSON-RPC frames, and 5-thread concurrent state writes, verifying atomic recovery and bounded parsing.
- **Why It's Good & Benefits:** Production corruption comes from half-written files, crash recovery paths, pathological nesting, and write races. Teams gain repeatable resilience guarantees for state stores and wire parsers.

### E04 — Querying Git-Backed JSON with Ephemeral DuckDB, SQLite, and In-Memory Fallbacks (35/40)

- **Category:** Architecture & Data Engineering
- **Anchor:** `mcp-fingerprints` (`src/mcp_fingerprints/db_engine.py`, `partitioner.py`)
- **Reader Hook:** Committing binary database files bloats Git history, yet scanning thousands of JSON files in code gets slow fast.
- **How We Did It:** Stored canonical records as partitioned JSON files in Git (`ecosystem/first_char/*.json`) and built an ephemeral `:memory:` query facade that uses DuckDB (`read_json_auto`) when available, falls back to SQLite `json_extract`, and degrades to in-memory dicts.
- **Why It's Good & Benefits:** Eliminates binary merge conflicts and repo bloat while preserving human-readable Git diffs and fast ad-hoc SQL analytics.

### E05 — Merging Multi-Source Advisories with Union-Find Aliasing, Severity Arbitration, and Range Unions (35/40)

- **Category:** Vulnerability Research & Defense
- **Anchor:** `mcp-vulnerabilities` (`src/mcp_vulnerabilities/graph/alias_graph.py`, `dedup/fusion.py`, `dedup/url_normalizer.py`)
- **Reader Hook:** When three threat feeds describe the same vulnerability with different version ranges and IDs, naive deduplication leaves gaps and duplicates.
- **How We Did It:** Grouped overlapping `id`/`aliases` via Disjoint-Set (Union-Find), selected canonical IDs by precedence (`CVE > GHSA > MAL > PYSEC > GLAD`), arbitrated conflicting severities, computed mathematical interval unions over `RangeSpec`s, and stripped URL tracking parameters.
- **Why It's Good & Benefits:** Collapses fragmented multi-feed advisories into one deterministic, provenance-preserving record without creating invalid adjacent version bounds.

### E06 — Stopping Accidental Network Calls in Unit Tests with a Localhost-Only Socket Guard (34/40)

- **Category:** Testing & Quality Gates
- **Anchor:** Both (`tests/conftest.py` `network_guard` in `mcp-fingerprints`)
- **Reader Hook:** One unmocked HTTP client call buried deep in a helper function can make your entire unit test suite flaky or slow.
- **How We Did It:** Added an `autouse=True` fixture monkeypatching `socket.socket.connect` to reject any non-localhost destination unless explicitly opted out via marker.
- **Why It's Good & Benefits:** Catches unmocked `urllib`/`requests`/SDK calls anywhere in the stack at test time, enforcing hermetic, fast offline CI without relying on manual code review.

### E07 — Surviving CI Timeouts with Time-Budgeted Checkpoints, `SIGTERM` Handlers, and Tombstones (34/40)

- **Category:** Architecture & Data Engineering
- **Anchor:** `mcp-fingerprints` (`src/mcp_fingerprints/sync/checkpoint_mixin.py`, `synchronizer.py`)
- **Reader Hook:** When a CI job hits its timeout or an upstream resource returns `410 Gone`, abrupt exits and hard deletes lose work and history.
- **How We Did It:** Enforced monotonic wall-clock budgets, trapped `SIGINT`/`SIGTERM` to atomically flush cursor/stage checkpoints (`mkstemp` + `os.replace`) and exit `0`, and wrote explicit tombstones (`is_archived`/`is_unpublished`) for 404/410 upstream items instead of deleting records.
- **Why It's Good & Benefits:** Turns long-running sync pipelines into resumable, audit-safe jobs that survive CI time limits and upstream disappearances cleanly.

### E08 — Order-Independent Schema Hashing and Three-Layer O(1) Fuzzy Matching Across Large Catalogs (34/40)

- **Category:** Architecture & Data Engineering
- **Anchor:** `mcp-fingerprints` (`src/mcp_fingerprints/canonicalizer.py`, `index.py`, `matcher.py`)
- **Reader Hook:** Identical schemas with reordered keys produce different hashes, while brute-force fuzzy matching collapses once a catalog hits thousands of items.
- **How We Did It:** Sorted tool property/required keys canonically before SHA-256 hashing, paired the corpus with 5 O(1) inverted indices, and executed a 3-layer cascade (exact hash -> inverted-index candidate pruning + weighted Jaccard topology -> capability Jaccard).
- **Why It's Good & Benefits:** Survives upstream JSON key/array shuffling without false diffs and avoids O(N) scans during similarity matching.

### E09 — Filtering Hardware and Mainframe Collisions Out of Multi-Source Security Feeds (34/40)

- **Category:** Vulnerability Research & Defense
- **Anchor:** `mcp-vulnerabilities` (`src/mcp_vulnerabilities/filter.py`, `pipeline.py`)
- **Reader Hook:** A short acronym or shared identifier can pull unrelated hardware or mainframe advisories straight into your security feed.
- **How We Did It:** Ingested 9 feeds and applied explicit negative-exclusion rules (`LEGACY_EXCLUSIONS` for Microchip `mcp2221`/`mcp2515`, Unisys `clearpath` MCP, McAfee `mcp`, TI `wilink`) paired with structural domain-relevance verification.
- **Why It's Good & Benefits:** Prevents high-collision acronyms from flooding triage queues and skewing vulnerability metrics right at the ingestion boundary.

### E10 — Using AST Tests to Fail CI Whenever CLI Flags, Subcommands, or Exit Codes Drift from Docs (33/40)

- **Category:** Testing & Quality Gates
- **Anchor:** Both (`tests/test_documentation_parity.py`, `tests/test_acceptance_invariants.py` in `mcp-vulnerabilities`)
- **Reader Hook:** Adding a new CLI flag takes five minutes, while updating every doc table and exit-code note is the step everyone forgets.
- **How We Did It:** Parsed the CLI parser via Python `ast` in pytest to extract every subcommand, `--flag`, exit code, and env var, failing CI if any item is missing from `README.md` or `docs/SPECIFICATION.md`.
- **Why It's Good & Benefits:** Eliminates documentation drift mechanically with zero manual reconciliation chores.

### E11 — Testing GitHub Actions Workflows as Code: Permissions, Step Order, and Swallowed Errors (33/40)

- **Category:** Testing & Quality Gates
- **Anchor:** Both (`tests/test_workflow_contracts.py`, `tests/test_ci_pipeline.py`)
- **Reader Hook:** A harmless-looking `|| true` or extra permission scope in a workflow YAML file can silently weaken your CI pipeline.
- **How We Did It:** Parsed `.github/workflows/*.yml` in pytest to assert least-privilege token scopes, required step ordering, absence of `|| true` error swallowing, no direct pushes to `main`, and zero stray `@mentions`.
- **Why It's Good & Benefits:** Catches CI security and reliability regressions locally in seconds before pushing.

### E12 — Reachability-Weighted Taint Scoring: Capping Unreachable Noise Without Hiding Real Paths (33/40)

- **Category:** Vulnerability Research & Defense
- **Anchor:** `mcp-vulnerabilities` (`src/mcp_vulnerabilities/analyzers/reachability/call_graph.py`, `ast_taint/visitor.py`, `scoring.py`)
- **Reader Hook:** If every transitive vulnerability scores like a live exploit path, your team wastes cycles chasing code that is never reached.
- **How We Did It:** Combined static AST call-graph reachability from exposed tool entrypoints with category-aware taint tracking, capping risk penalties for unreachable CVEs (15.0 pts) while keeping tool-reachable taint uncapped.
- **Why It's Good & Benefits:** Cuts alert fatigue while prioritizing genuinely reachable attack paths without blinding teams to latent dependency risk.

### E13 — Stopping Accidental `@Mentions` and Cross-Repo Issue Closures in Automated Bots (33/40)

- **Category:** CI/CD & Supply-Chain Automation
- **Anchor:** Both (`scripts/mention_guard.py`, `src/mcp_vulnerabilities/provenance.py`, `.github/workflows/check-cross-refs.yml`)
- **Reader Hook:** A bot echoing external text can easily ping an innocent user or auto-close an issue in another repository.
- **How We Did It:** Built regex/token guardrails that preserve emails, `@scope/pkg` npm packages, and PURLs while flagging or neutralizing bare `@username` mentions and blocking `Fixes owner/repo#123` cross-repo closures unless explicitly labeled.
- **Why It's Good & Benefits:** Prevents OSS automation bots from spamming external maintainers or triggering unintended GitHub workflow side effects.

### E14 — Catching Post-Release Tampering When Tool Digests Change Without a Version Bump (33/40)

- **Category:** Vulnerability Research & Defense
- **Anchor:** Both (`src/mcp_fingerprints/drift_detector.py`, `src/mcp_vulnerabilities/audit/tamper_detector.py`)
- **Reader Hook:** A version number can stay identical on paper while the underlying code or definition behind it silently changes.
- **How We Did It:** Tracked canonical toolset hashes alongside `(package_name, version)` and flagged `hash_tamper` (exempting initial empty-to-populated enrichment) whenever digests mutate without a version bump.
- **Why It's Good & Benefits:** Catches silent post-release drift, rug-pulls, and sloppy re-publishing on immutable version tags.

### E15 — 500x Permutation Fuzzing and Sub-Second Index Budgets for Deterministic Code (32/40)

- **Category:** Testing & Quality Gates
- **Anchor:** `mcp-fingerprints` (`tests/test_live_canonicalizer_snapshot_invariants.py`, `tests/test_live_matcher_search_invariants.py`)
- **Reader Hook:** A hash or index that passes one test case can still depend on accidental input order or slow down quietly as data grows.
- **How We Did It:** Ran 500x randomized permutations of property dicts, required-key lists, and whitespace asserting bit-identical hashes, paired with 2,000-record index build budgets (`<2.0s`) and lookup budgets (`<0.01s`).
- **Why It's Good & Benefits:** Locks in mathematical order-independence and performance SLAs simultaneously in unit tests.

### E16 — Staggered Cross-Repo Workflows Gated by Substantive Security Delta Hashes (32/40)

- **Category:** CI/CD & Supply-Chain Automation
- **Anchor:** Both (`.github/workflows/daily_sync.yml`, `cross_repo_sync.yml`, `src/mcp_vulnerabilities/delta_detector.py`)
- **Reader Hook:** Running two repos on separate cron schedules causes races, while publishing a release on every timestamp tick burns out consumers.
- **How We Did It:** Staggered upstream (`0 4 * * *`) and downstream (`0 5 * * *` + `repository_dispatch`) syncs, and hashed affected version ranges and severities so releases only cut when substantive security state changes.
- **Why It's Good & Benefits:** Eliminates cross-repo race conditions and release fatigue on routine timestamp-only churn.

### E17 — Two-Stage Air-Gapped Containers for Safely Inspecting Untrusted Repositories (32/40)

- **Category:** Vulnerability Research & Defense
- **Anchor:** `mcp-vulnerabilities` (`src/mcp_vulnerabilities/sandbox/runner.py`, `probe/sandbox_prober.py`)
- **Reader Hook:** Analyzing untrusted code inside a container that still has network access or default capabilities turns your scanner into an exfiltration risk.
- **How We Did It:** Split inspection into a networked Stage 1 (`pip download`/`npm pack`) and an offline Stage 2 (`--network none --read-only --cap-drop ALL --security-opt no-new-privileges --pids-limit 100`) for execution.
- **Why It's Good & Benefits:** Achieves strong runtime containment for untrusted package inspection without sacrificing dependency retrieval.

### E18 — Fast Offline Catalogs via 32 Hex Shards, Stale-While-Revalidate, and DOM Virtualization (32/40)

- **Category:** Architecture & Data Engineering
- **Anchor:** Both (`src/mcp_vulnerabilities/site_builder.py`, `scripts/generate_web_catalog.py`, `web/app.js`, `web/sw.js`)
- **Reader Hook:** Shipping a giant catalog as one JSON blob or rendering thousands of DOM nodes at once makes web UIs feel sluggish.
- **How We Did It:** Sharded payloads into 32 deterministic SHA-256 hex shards (or `<50MB` slimmed static catalogs), added Service Worker stale-while-revalidate caching, and virtualized DOM rendering (`<500` active nodes).
- **Why It's Good & Benefits:** Delivers fast, offline-capable static web portals on GitHub Pages with zero backend infrastructure.

### E19 — Isolating Immutable Contracts from Mutable Risk Data with Frozen Models and PURLs (31/40)

- **Category:** Architecture & Data Engineering
- **Anchor:** Both (`src/mcp_fingerprints/models.py`, `src/mcp_vulnerabilities/fingerprints/correlator.py`)
- **Reader Hook:** Entangling fast-changing risk scores with core structural records makes both your data model and your migrations harder to reason about.
- **How We Did It:** Kept immutable tool-contract facts in `@dataclass(frozen=True)` models keyed by canonical PURLs (stripping legacy CVE fields) and joined mutable advisory overlays in a separate downstream layer.
- **Why It's Good & Benefits:** Clean domain boundaries, cacheable immutable artifacts, and independent release cadences.

### E20 — Computing Minimal-Breaking Upgrade Targets from Discontinuous Version Ranges (31/40)

- **Category:** Vulnerability Research & Defense
- **Anchor:** `mcp-vulnerabilities` (`src/mcp_vulnerabilities/catalog.py`, `cvss.py`)
- **Reader Hook:** Telling engineers to jump to `latest` for every patch creates avoidable breaking changes when a minimal non-vulnerable version already fixes the flaw.
- **How We Did It:** Reconstructed discontinuous `(introduced, fixed, last_affected)` intervals rather than naive `min..max` bounds, and computed the lowest non-vulnerable version `>= current_version`.
- **Why It's Good & Benefits:** Gives developers minimal-breaking upgrade paths and eliminates false positives on patched intermediate releases.

## Full 40-Candidate Evaluation Table

**Rubric (1–10 each):** `T` = Transferability, `N` = Non-Obviousness & Depth, `H` = Story & Failure-Mode Hook, `R` = Reader Appeal. **Total:** `/40`.

| Rank | Candidate | T | N | H | R | Total | Status |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Subprocess Fault Injection and 256KB Pipe-Deadlock Testing for Streaming CLI Bridges | 9 | 9 | 10 | 9 | 37/40 | Keep |
| 2 | Two-Tier Content-Addressable Caching and Parallel Batch Validation Without Git Checkout Thrashing | 10 | 9 | 9 | 9 | 37/40 | Keep |
| 3 | Chaos Hardening Tests: Truncated Gzip, Corrupt State Recovery, Deep Nesting, and Concurrent Writes | 9 | 9 | 9 | 9 | 36/40 | Keep |
| 4 | Ephemeral Zero-Footprint SQL Over Partitioned JSON: DuckDB to SQLite to In-Memory Fallback | 9 | 9 | 8 | 9 | 35/40 | Keep |
| 5 | Disjoint-Set Advisory Fusion: Canonical ID Precedence, Severity Arbitration, and Range Unions | 8 | 10 | 8 | 9 | 35/40 | Keep |
| 6 | Enforcing Hermetic Unit Tests with an Autouse Localhost-Only Socket Guard | 9 | 8 | 9 | 8 | 34/40 | Keep |
| 7 | Time-Budgeted Checkpointing, SIGTERM Graceful Exit, and Tombstoning for Resumable Sync Pipelines | 9 | 9 | 8 | 8 | 34/40 | Keep |
| 8 | Order-Independent Toolset Hashing and Three-Layer O(1) Fuzzy Matching at Scale | 8 | 9 | 8 | 9 | 34/40 | Keep |
| 9 | Multi-Source Advisory Ingestion with Anti-Collision Filtering for Ambiguous Names | 8 | 8 | 10 | 8 | 34/40 | Keep |
| 10 | AST-Driven Documentation and CLI Parity Gates That Prevent Silent Flag Drift | 9 | 8 | 8 | 8 | 33/40 | Keep |
| 11 | Workflow-as-Code Contract Tests for GitHub Actions: Guarding Permissions, Order, and Error Swallowing | 9 | 8 | 8 | 8 | 33/40 | Keep |
| 12 | Reachability-Weighted Taint Analysis: Capping Unreachable Transitive Noise Without Masking Exposure | 8 | 9 | 8 | 8 | 33/40 | Keep |
| 13 | Automated Guardrails Against Accidental @Mentions and Cross-Repo Issue Auto-Closes in Bots | 8 | 8 | 9 | 8 | 33/40 | Keep |
| 14 | Detecting Supply-Chain Tampering and Hash Drift Without Version Bumps in Tool Registries | 8 | 8 | 9 | 8 | 33/40 | Keep |
| 15 | 500x Permutation Fuzzing and Sub-Second Index Budgets for Deterministic Data Structures | 8 | 8 | 8 | 8 | 32/40 | Keep |
| 16 | Staggered Cross-Repo Event Dispatch Gated by Substantive Security Delta Hashes | 8 | 8 | 8 | 8 | 32/40 | Keep |
| 17 | Two-Stage Air-Gapped Container Sandboxing for Untrusted Repository Inspection | 8 | 8 | 8 | 8 | 32/40 | Keep |
| 18 | Building an Offline-First Web Catalog with 32 Hex Shards, Stale-While-Revalidate, and DOM Virtualization | 8 | 8 | 7 | 9 | 32/40 | Keep |
| 19 | Separating Immutable Tool Contracts from Mutable Risk Feeds via Frozen Models and Canonical PURLs | 8 | 8 | 7 | 8 | 31/40 | Keep |
| 20 | Version-Separated Correlation and Minimal-Breaking Remediation Target Calculation | 7 | 8 | 8 | 8 | 31/40 | Keep |
| 21 | Sublinear Typosquatting Detection with Length-Partitioned BK-Trees and Damerau-Levenshtein Distance | 8 | 8 | 7 | 7 | 30/40 | Cut |
| 22 | Incremental Corpus-Hashed Semantic Embeddings with Deterministic Lexical Fallbacks | 8 | 8 | 6 | 8 | 30/40 | Cut |
| 23 | Keyless Supply-Chain Attestation: OIDC Publishing, Build Provenance, and Sigstore Bundle Verification | 8 | 7 | 7 | 8 | 30/40 | Cut |
| 24 | Canary Honeytoken Guards and Shadow-Tool Conflict Detection for Agentic Tooling | 7 | 8 | 8 | 7 | 30/40 | Cut |
| 25 | PR-Mediated Sync Branches with Automated Check Watching, Bounded Changelogs, and Skip-CI Hygiene | 8 | 7 | 7 | 7 | 29/40 | Cut |
| 26 | Polyglot Static Tool Extraction and Stateful Schema Parsing Across Heterogeneous Codebases | 6 | 8 | 7 | 7 | 28/40 | Cut |
| 27 | Automated Web-Shard-to-Source Parity Auditing in CI to Catch Stale or Mismatched Portal Cards | 7 | 7 | 7 | 7 | 28/40 | Cut |
| 28 | Real-Browser Playwright E2E Testing for Offline PWAs and Virtualized DOM Lists | 8 | 6 | 6 | 7 | 27/40 | Cut |
| 29 | Feedback-Driven Zero-Tool Audits to Systematically Uncover Static Extractor Blind Spots | 6 | 7 | 7 | 7 | 27/40 | Cut |
| 30 | Sandboxed Runtime Probing with Protocol Negotiation and Deterministic Transport Checks | 6 | 7 | 7 | 7 | 27/40 | Cut |
| 31 | Turning Daily Anomaly Audits into Actionable Quality Reports Instead of Noisy Alerts | 8 | 6 | 6 | 6 | 26/40 | Cut |
| 32 | Modeling Individual AI/MCP Tools as Subcomponents in Deterministic CycloneDX SBOMs | 6 | 7 | 6 | 7 | 26/40 | Cut |
| 33 | Corpus-Wide Sanitization and Stratified Research Audit Gates for Large Security Datasets | 6 | 7 | 6 | 6 | 25/40 | Cut |
| 34 | Packaging Security Scanners as Reusable Composite GitHub Actions with SARIF Export and Remediation PRs | 7 | 6 | 5 | 6 | 24/40 | Cut |
| 35 | Designing Repository Data Layouts That Balance Diff Readability, Shard Size, and Query Locality | 7 | 6 | 5 | 6 | 24/40 | Cut |
| 36 | Preventing Release Fatigue in High-Frequency Security Feeds Through Semantic Change Gating | 7 | 6 | 5 | 5 | 23/40 | Cut |
| 37 | Verifying Cryptographic Provenance and Identity Claims Across Multi-Artifact Release Pipelines | 7 | 6 | 5 | 5 | 23/40 | Cut |
| 38 | Safe Automated Pull Requests: Balancing Autonomous Maintenance with Human Review Guardrails | 7 | 5 | 5 | 5 | 22/40 | Cut |
| 39 | Zero-Secret Release Workflows: Eliminating Long-Lived Credentials in Open-Source Pipelines | 7 | 5 | 5 | 5 | 22/40 | Cut |
| 40 | Designing Deterministic Failure-Mode Test Suites for Long-Running Data and Security Pipelines | 7 | 5 | 5 | 5 | 22/40 | Cut |
