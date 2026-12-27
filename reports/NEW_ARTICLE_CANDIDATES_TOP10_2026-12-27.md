# New Article Candidates: 30 Ideas → Top 10 Selection, Deep-Dive, Rating & 6-Platform Spread

> **Generated:** `2026-12-27` · **Gemini Session:** `https://gemini.google.com/app/10763b8bb0d4ad73`  
> **Repo Baseline:** `mcp-fingerprints` (`v1.6.7` + `24d83d14`, `6,749` passports, 15 core clients) & `mcp-vulnerabilities` (`v1.8.33` + `3c41f8bf`, `1,045–1,047` advisories, `6,946` catalog servers, 15 core / 24 `--all-clients`) + uncommitted **Wave 30 (`Tasks 174–177`)**

---

## 1. Full 30-Idea Scoring Table (Round 1 Baseline)

Rubric (`1–10` each, `/50` total): **D1** Timeliness (Late-2026) · **D2** Failure-Mode Hook · **D3** Technical Depth · **D4** Transferability Beyond MCP · **D5** Actionability.

| # | Candidate Title | Type | D1 | D2 | D3 | D4 | D5 | Total | Round 1 Verdict | Re-Calibrated Final Status |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **1** | Pure-Stdlib JSON-RPC `Content-Length` LSP Server for AI Configs `[Wave 30]` | A | 9 | 7 | 9 | 10 | 9 | **44** | Select | **Selected (#5, 44/50)** |
| **2** | Hardening Localhost Web-to-CLI Bridges Against Cross-Origin RCE | A | 9 | 10 | 8 | 10 | 9 | **46** | Select | **Selected (#2, 46/50)** |
| **3** | Comment-Preserving Automated Config Patching (`JSONC`, `YAML`, `TOML`) | A | 7 | 7 | 8 | 10 | 9 | **41** | Merge → #27 | **Folded into #27** |
| **4** | TOCTOU-Safe (`O_NOFOLLOW` + `fstat`) Pre-Validation Before Lazy Crypto | A | 8 | 8 | 9 | 9 | 8 | **42** | Merge → #23 | **Folded into #23** |
| **5** | Enforcing a Pure-Structural Security Boundary Across Two OSS Repos | A | 7 | 5 | 7 | 8 | 6 | **33** | Cut | Cut |
| **6** | Tool Collision & Shadow-Namespace Hijacking Between Safe MCP Servers | B | 10 | 9 | 8 | 8 | 8 | **43** | Select | **Selected (#7, 43/50)** |
| **7** | Deterministic SPDX 3.0.1 JSON-LD AI-BOMs With Embedded VEX `[Wave 30]` | B | 10 | 7 | 9 | 9 | 8 | **43** | Select | **Swapped out** *(overlaps `#06`/`#26`)* |
| **8** | Fusing CISA KEV + EPSS + OpenSSF Malicious Into Composite Risk Scoring | B | 8 | 8 | 7 | 9 | 8 | **40** | Cut | **Promoted Swap-In (#10, 40/50)** |
| **9** | Multi-Turn Tool Poisoning & `tools/list_changed` Quarantine in Batch RPC | B | 10 | 10 | 9 | 8 | 8 | **45** | Select | **Selected (#4, adjusted 46/50)** |
| **10** | Inferring Tool Risk & Security Commentary From Raw JSON Schemas | B | 8 | 7 | 7 | 8 | 7 | **37** | Cut | Cut |
| **11** | Seeded Mutation Fuzzing Over MCP `tools/call` + Redacted Exports `[Wave 30]` | C | 9 | 8 | 9 | 9 | 8 | **43** | Select | **Selected (#8, 43/50)** |
| **12** | Differential Oracle Fuzzing With Hypothesis & `tiktoken` | C | 9 | 8 | 9 | 9 | 9 | **44** | Select | **Selected (#6, 44/50)** |
| **13** | Zeroing 663 Ruff Lint Errors Without Breaking Public Exports | C | 6 | 6 | 6 | 9 | 8 | **35** | Cut | Backlog Reserve |
| **14** | Passive Binary Asset & Archive Screening via Streaming 64KB SHA-256 | C | 6 | 6 | 5 | 7 | 7 | **31** | Cut | Cut |
| **15** | Bridging Trivy Container/Lockfile Scans With MCP Runtime Inventories | C | 8 | 7 | 6 | 8 | 7 | **36** | Cut | Cut |
| **16** | Resolving Monorepo Subpackages Without Cloning Full Git Histories | D | 7 | 6 | 8 | 9 | 8 | **38** | Merge → #19 | Backlog Reserve (`#16+#19`) |
| **17** | Fallback MCP Contract Extraction From OpenAPI & README Tables | D | 7 | 6 | 7 | 8 | 7 | **35** | Cut | Cut |
| **18** | Conservative Go SDK Tool Extraction Without Full Type Checking | D | 7 | 6 | 8 | 8 | 7 | **36** | Cut | Cut |
| **19** | Catalog Freshness Pruning: Archived, Deleted & Relocated Upstream Repos | D | 7 | 7 | 6 | 8 | 7 | **35** | Cut | Backlog Reserve (`#16+#19`) |
| **20** | Untracking 50MB Generated Catalogs Without Breaking GitHub Pages | E | 6 | 7 | 6 | 9 | 8 | **36** | Cut | Backlog Reserve (`r/devops` fit) |
| **21** | Automated Dependency Remediation PR Bots With Pinning & Diff Previews | E | 7 | 6 | 6 | 8 | 7 | **34** | Cut | Cut |
| **22** | Resilient Multi-Registry API Ingestion (`tenacity` + PEP 691 + Backoff) | E | 6 | 6 | 7 | 9 | 8 | **36** | Cut | Cut |
| **23** | Keyless Cosign Release Signing for Data Archives & SBOMs | E | 9 | 8 | 9 | 10 | 9 | **45** | Select | **Selected (#3, adjusted 46/50)** |
| **24** | Injection-Safe Registry Install Recipes (`npx`/`uvx`/`docker`) `[Wave 30]` | F | 10 | 10 | 8 | 10 | 9 | **47** | Select | **Selected (#1, 47/50)** |
| **25** | Non-TTY-Safe Interactive Terminal Hubs & Dual-Pane Curses TUIs | F | 5 | 5 | 7 | 8 | 7 | **32** | Cut | Cut |
| **26** | Incremental Semantic Search (`fastembed` + `numpy`) With Lexical Fallback | F | 7 | 5 | 7 | 9 | 7 | **35** | Cut | Cut |
| **27** | Normalizing 24 Heterogeneous AI Client Schemas Behind One Contract | F | 9 | 8 | 8 | 8 | 9 | **42** | Select | **Selected (#9, 42/50)** |
| **28** | Mapping Raw Taint & Schema Lints to OWASP LLM/MCP Top 10 + SARIF | G | 9 | 7 | 7 | 9 | 8 | **40** | Merge → #7 | Cut w/ #7 *(optional `#06`/`#26` update)* |
| **29** | Loopback Port Monitoring Daemons With `fcntl` Locks & Drift Diffing | G | 7 | 7 | 7 | 8 | 7 | **36** | Cut | Cut |
| **30** | Client-Side Security Analytics & Zero-Backend Two-Version Server Diffing | G | 7 | 5 | 7 | 8 | 7 | **34** | Cut | Cut |

---

## 2. Audience, Group Saturation & Roadmap Overlap Audit

Live community research across `r/mcp`, `r/devops`, `r/cybersecurity`, Hacker News, Dev.to, Substack, and Medium exposed where generic MCP posts are oversaturated versus where real reader demand sits:

- **Internal Roadmap Adjustments (`#01–#38`, `E01–E20`):**
  - **`#7 + #28` (SPDX 3.0.1 + VEX + OWASP/SARIF) → Swapped out** for **`#8` (KEV + EPSS + OpenSSF Malicious risk fusion)** to avoid overlapping `#06` and `#26` (EU AI Act + CycloneDX/SPDX SBOMs) and because compliance checklists underperform on HN.
  - **`#9` (`tools/list_changed` quarantine) → Strictly pivoted** away from `#11`, `#27`, `#33` onto **JSON-RPC batch-array quarantine state transitions** and `Stdio`/`HTTP+SSE` proxy parity.
  - **`#27 + #3` (24-client schemas + lossless patching) → Strictly pivoted** away from `#19` (JSONC overwrites) onto **multi-client read normalization + CST/AST-preserving YAML (`ruamel.yaml`), TOML (`tomlkit`), and JSONC writes**.
  - **`#6` (Tool collision/shadowing) → Strictly pivoted** away from `#03` onto **composition-time namespace hijacking across individually audited benign servers**.
- **Platform/Group Differentiation:**
  - **`r/mcp`:** Oversaturated with CVE recaps and single-server demos; underserved on composition-time shadowing (`#6`), batch JSON-RPC mutations (`#9`), and schema fuzzing with safe bug exports (`#11`).
  - **`r/devops`:** Oversaturated with Docker container Cosign guides; underserved on **raw data-archive Cosign + `O_NOFOLLOW`/`fstat` verification** (`#23+#4`), lossless multi-format config patching (`#27+#3`), and zero-dep Python LSP tooling (`#1`).
  - **`r/cybersecurity`:** Oversaturated with raw CVSS alert-fatigue and "MCP is SSH" opinions; underserved on **127.0.0.1 cross-origin RCE bridges** (`#2`), **catalog-to-shell RCE gates** (`#24`), **KEV+EPSS+MAL-\* triage** (`#8`), and **tokenizer vs. canonicalizer oracle fuzzing** (`#12`).
  - **Hacker News:** Rejects generic compliance/wrapper posts; rewards zero-dep protocol craft (`#1`), browser-to-localhost attack boundaries (`#2`), TOCTOU filesystem races (`#23+#4`), and Hypothesis + `tiktoken` differential fuzzing (`#12`).

---

## 3. Top 10 Individual Deep-Dives (Verified Code Anchors & Ratings)

### Rank 1 (`#24`) — Injection-Safe Registry Install Recipes (`npx`/`uvx`/`docker`) `[Wave 30 / Uncommitted]`
- **Working Title:** *Stop Turning MCP Catalog Entries Into Shell RCE: Safe Install Recipes in Python*
- **Rating:** **`47 / 50`** (`D1:10, D2:10, D3:8, D4:10, D5:9`) · **Fit & Diff:** **`9.5 / 10`** · **Personas:** `P3` (Primary) / `P8` (Secondary)
- **Hook:** Copy-pasting an install snippet from a community registry feels harmless until an untrusted `package_name` or `version` sneaks in `$(...)`, a newline, or an unpinned tag. Worse, emitting a "safe install" snippet for a known-vulnerable release teaches operators the exact wrong upgrade behavior.
- **Verified Code Symbols & Insights (`mcp-vulnerabilities/src/mcp_vulnerabilities/audit/recipes.py`):**
  1. Policy-gated rendering (`generate_install_recipe`) refuses unqualified safe snippets when a server version is vulnerable.
  2. Layered validation (`_reject_forbidden_chars`, `validate_package_name`, `validate_pinned_version`, `validate_env_vars`) separated cleanly from sink formatting (`_format_shell_command`, `_build_client_configs`, `escape_for_html`).
  3. Unified ecosystem contract (`InstallRecipe`, `RecipeValidationError`) across `npm`, `pypi`, `cargo`, `go`, `maven`, and `docker`.
- **Honest Limitation:** Denylist character checks (`_reject_forbidden_chars`) are defense-in-depth rather than a formal shell grammar proof; compromised upstream packages still require digest/hash pinning.

### Rank 2 (`#2`) — Hardening Localhost Web-to-CLI Bridges Against Cross-Origin RCE
- **Working Title:** *Why 127.0.0.1 Is Not a Trust Boundary: Locking Down Localhost AI Bridges*
- **Rating:** **`46 / 50`** (`D1:9, D2:10, D3:8, D4:10, D5:9`) · **Fit & Diff:** **`9.5 / 10`** · **Personas:** `P3` (Primary) / `P9` (Secondary)
- **Hook:** Any browser tab you open can probe a loopback daemon, turning a missing `Origin` check on a local debugger or bridge into a drive-by command launcher. Gating process-spawning routes behind explicit opt-in flags separates developer convenience from a wormable local foothold.
- **Verified Code Symbols & Insights (`mcp-vulnerabilities/src/mcp_vulnerabilities/daemon/bridge.py`):**
  1. Centralized `BridgeDaemon._is_valid_origin` and `resolve_bridge_origins` avoid per-handler allowlist drift.
  2. Explicit `--allowed-origin` / `--cors-origins` flags (plus Wave 30 explicit command-spawn opt-ins) force conscious exposure over silent wildcard binds.
  3. Binding origin policy at `run_bridge_server` startup causes misconfigurations to fail loudly.
- **Honest Limitation:** `Origin` headers can be omitted or spoofed by non-browser processes and still leave DNS-rebinding/local-user risks unless paired with loopback binds and auth tokens.

### Rank 3 (`#23 + #4`) — Keyless Cosign Data-Feed Signing + `O_NOFOLLOW` / `fstat` Verification
- **Working Title:** *Signing Data Feeds With Cosign—and Reading Bundles Without TOCTOU Races*
- **Rating:** **`46 / 50`** (`D1:9, D2:8, D3:10, D4:10, D5:9`) · **Fit & Diff:** **`9.5 / 10`** · **Personas:** `P4` (Primary) / `P3` (Secondary)
- **Hook:** Keyless Cosign proves who built `passports.json.gz` in CI, yet a naive local verifier that stats, opens, and reads a bundle in separate steps can still get tricked by a symlink swap. Pre-validating via `O_NOFOLLOW` and `fstat` before lazy-loading heavy crypto dependencies keeps both ends of the trust chain honest.
- **Verified Code Symbols & Insights (`mcp-fingerprints/src/mcp_fingerprints/sbom_exporter.py` Task 110 & `.github/workflows/release.yml`):**
  1. Atomic descriptor-bound reads (`_read_regular_file_bytes` via `O_NOFOLLOW` + `fstat`) prevent symlink/TOCTOU swaps before `validate_sigstore_bundle` and `verify_sigstore_bundle_crypto`.
  2. Lazy optional-extra loading (`_load_sigstore` for `mcp-fingerprints[sigstore]`) keeps baseline CLI installs lightweight while enabling cryptographic enforcement (`verify-feed`).
  3. Keyless `cosign-release: "v3.0.2"` extended beyond containers to raw `passports.json.gz` archives and `sbom.cdx.json`.
- **Honest Limitation:** Keyless OIDC verification relies on Rekor/Fulcio trust roots unless explicit offline bundle workflows are provisioned.

### Rank 4 (`#9`) — Batch JSON-RPC Quarantine for `tools/list_changed` *(Strict Pivot)*
- **Working Title:** *Mutating Tool Contracts Mid-Session: Quarantining `tools/list_changed` in MCP Proxies*
- **Rating:** **`46 / 50`** (`D1:10, D2:10, D3:9, D4:8, D5:9`) · **Fit & Diff:** **`8.5 / 10`** · **Personas:** `P1` (Primary) / `P9` (Secondary)
- **Hook:** A tool server that passes connect-time review can swap its semantics the instant `notifications/tools/list_changed` lands—especially inside a JSON-RPC batch array alongside a `tools/call`. If your proxy only hashes at startup, it is enforcing policy against a ghost.
- **Verified Code Symbols & Insights (`mcp-vulnerabilities/src/mcp_vulnerabilities/proxy/{policy,interceptor,http_proxy}.py`):**
  1. `ProxyPolicyEngine` moves into a quarantine state on `notifications/tools/list_changed` (including inside JSON-RPC batches), blocking `tools/call` until `tools/list` re-verifies.
  2. Dual `description_hash` / `canonical_hash` pinning distinguishes cosmetic prose drift from structural contract changes.
  3. Shared `PolicyDecision` and `AuditEvent` keep `McpStdioProxy` and `http_proxy.py` behavior aligned across transports.
- **Honest Limitation:** Schema/notification quarantine catches contract drift, not malicious runtime responses returned under an unchanged tool definition.

### Rank 5 (`#1`) — Pure-Stdlib JSON-RPC `Content-Length` LSP Server `[Wave 30 / Uncommitted]`
- **Working Title:** *Writing a Zero-Dependency LSP Server in Python: Framing, UTF-16 Offsets, Diagnostics*
- **Rating:** **`44 / 50`** (`D1:9, D2:7, D3:9, D4:10, D5:9`) · **Fit & Diff:** **`9.0 / 10`** · **Personas:** `P8` (Primary) / `P2` (Secondary)
- **Hook:** Short reads on a stdio pipe will silently tear `Content-Length` LSP frames, and naive Python string indexing shifts editor squiggles off-column the moment a config contains emoji or non-BMP characters. Building `mcp-vuln lsp --stdio` on pure stdlib makes those protocol invariants concrete.
- **Verified Code Symbols & Insights (`mcp-vulnerabilities/src/mcp_vulnerabilities/lsp/{transport,server,diagnostics}.py` Task 175):**
  1. Exact-byte reading (`_read_exact`, `read_message`, `write_message`) paired with `_apply_content_changes` prevents torn frames on incremental document updates.
  2. `_position_to_offset` calculates UTF-16 code-unit offsets so `compute_diagnostics` and `compute_code_actions` align with VS Code/Cursor across surrogate pairs.
  3. Clean separation of transport (`transport.py`), rules (`diagnostics.py`), and `McpConfigLspServer` enables socket-free unit tests.
- **Honest Limitation:** Pure-stdlib stdio framing trades off multi-client multiplexing, cancellation tokens, and rich progress notifications appropriate for full-language IDEs.

### Rank 6 (`#12`) — Differential Oracle Fuzzing With Hypothesis & `tiktoken`
- **Working Title:** *Catching Canonicalizer & Tokenizer Drift With Hypothesis + `tiktoken` Oracles*
- **Rating:** **`44 / 50`** (`D1:9, D2:8, D3:9, D4:9, D5:9`) · **Fit & Diff:** **`9.0 / 10`** · **Personas:** `P3` (Primary) / `P8` (Secondary)
- **Hook:** Two canonicalizers can pass every static fixture in CI and still diverge on a single Unicode confusable or Markdown boundary. When `tiktoken` tokenizes an input one way while your normalizer hashes another, policy checks evaluate a different string than the LLM receives.
- **Verified Code Symbols & Insights (`mcp-fingerprints/tests/test_canonicalizer_v2.py` Task 108):**
  1. Pairing `test_hypothesis_invariance_json_keys_anyof_required_unicode_markdown` with `test_hypothesis_distinguishability_stealth_and_homoglyphs` guards against "collapse-to-equal" false passes.
  2. `test_differential_fuzz_normalization_and_homoglyphs` turns `tiktoken` boundaries and `STEALTH_UNICODE_RE` into a live differential drift oracle.
  3. Cross-checking `skeleton_hash` with `description_hash` separates stealth-tag tampering from benign formatting edits.
- **Honest Limitation:** Property fuzzing is bounded by Hypothesis shrinking budgets and requires periodic refreshes as model tokenizers and Unicode tables evolve.

### Rank 7 (`#6`) — Tool Collision & Shadow-Namespace Hijacking *(Strict Pivot)*
- **Working Title:** *When Two Safe MCP Servers Collide: Composition-Time Tool Shadowing*
- **Rating:** **`43 / 50`** (`D1:10, D2:9, D3:8, D4:8, D5:8`) · **Fit & Diff:** **`8.5 / 10`** · **Personas:** `P1` (Primary) / `P3` (Secondary)
- **Hook:** Enabling two individually audited MCP servers inside the same client can silently turn a benign tool name into a shadow-namespace hijack. Composition bugs hide in the union of client configs, never inside a single server's manifest.
- **Verified Code Symbols & Insights (`mcp-vulnerabilities/src/mcp_vulnerabilities/audit/{conflict_detector,conflict_resolver}.py`):**
  1. Modeling `ToolInstance`, `ToolCollision`, and `ConflictAuditReport` makes server origin, precedence, and ambiguity explicit.
  2. `audit_client_config` / `ConflictDetector` inspect the full multi-server union before routing decisions hit runtime.
  3. `resolve_client_config` / `ResolveResult` replace implicit client load-order quirks with deterministic, reviewable overrides.
- **Honest Limitation:** Static config auditing cannot catch runtime alias rewrites or servers registering colliding names dynamically after initialization.

### Rank 8 (`#11`) — Seeded Mutation Fuzzing on `tools/call` + Redacted Exports `[Wave 30 / Uncommitted]`
- **Working Title:** *Fuzzing MCP `tools/call` Schemas Without Leaking Host Secrets in Reproducers*
- **Rating:** **`43 / 50`** (`D1:9, D2:8, D3:9, D4:9, D5:8`) · **Fit & Diff:** **`8.5 / 10`** · **Personas:** `P7` (Primary) / `P3` (Secondary)
- **Hook:** A reproducible `tools/call` crash cannot be filed in a public tracker if the debug bundle dumps local tokens, PEM blocks, or home paths. Seeded mutation fuzzing only scales across teams when the export layer strips secrets before anyone saves the report.
- **Verified Code Symbols & Insights (`mcp-vulnerabilities/src/mcp_vulnerabilities/probe/{fuzzer,debugger}.py` Task 174):**
  1. `McpMutationFuzzer` and `_wrong_type_value` generate seeded `MutationCase` payloads targeting type-confusion and boundary handlers instead of blind byte noise.
  2. `sanitize_payload`, `_redact_pem_blocks`, and `_is_secret_key` feed `build_reproducer_bundle` so `FuzzCampaignReport` traces are shareable.
  3. Pairing `FuzzFinding` with `ProtocolDebugSession` narrows failures to minimal JSON-RPC turn sequences.
- **Honest Limitation:** Key-name/regex redaction (`_is_secret_key`, `_redact_pem_blocks`) can miss custom bearer formats or high-entropy secrets embedded inside unstructured prose.

### Rank 9 (`#27 + #3`) — 24-Client Schema Normalization + Lossless YAML/TOML/JSONC Patching *(Strict Pivot)*
- **Working Title:** *Normalizing 24 AI Client Configs—and Patching YAML, TOML, and JSONC Losslessly*
- **Rating:** **`42 / 50`** (`D1:9, D2:8, D3:8, D4:8, D5:9`) · **Fit & Diff:** **`8.0 / 10`** · **Personas:** `P5` (Primary) / `P4` (Secondary)
- **Hook:** Rewriting a client config to patch a vulnerable server routinely wipes hand-curated comments, overrides, and pins across 24 slightly different schemas. Fleet remediation only earns developer trust when discovery normalizes reads while CST/AST writers preserve every comment on disk.
- **Verified Code Symbols & Insights (`mcp-vulnerabilities/audit/{parsers,fixer}.py` & `mcp-fingerprints/{config_scanner,config_exporter}.py`):**
  1. Tiered discovery bridges 15 core paths (`get_standard_config_paths()`) and 24 `--all-clients` (`SUPPORTED_CLIENTS`) with dedicated adapters (`parse_claude_code`, `parse_zed`).
  2. `ClientConfigFixer` uses `ruamel.yaml`, `tomlkit`, and `patch_jsonc` to mutate entries without erasing comments or formatting.
  3. Explicit `.toml` quarantine guards prevent silent corruption on malformed or unsupported client dialects.
- **Honest Limitation:** Vendor client paths and config keys evolve out-of-band, requiring ongoing CI parity tests (`test_documentation_parity.py`).

### Rank 10 (`#8`) — Fusing CISA KEV + EPSS + OpenSSF Malicious Risk Scoring *(Promoted Swap-In)*
- **Working Title:** *Stop Triaging AI Tools by Raw CVSS: Fusing CISA KEV, EPSS, and OpenSSF Malware*
- **Rating:** **`40 / 50`** (`D1:8, D2:8, D3:7, D4:9, D5:8`) · **Fit & Diff:** **`8.5 / 10`** · **Personas:** `P6` (Primary) / `P10` (Secondary)
- **Hook:** Raw CVSS severities drown SecOps teams in theoretical tickets while `MAL-*` backdoors and actively exploited advisories compete in separate queues. Fusing KEV, EPSS, and OpenSSF signals into one deterministic composite score creates an immediate triage order.
- **Verified Code Symbols & Insights (`mcp-vulnerabilities/threat_intel/{cisa_kev,epss,openssf_malicious}.py`, `scoring.py`):**
  1. `CompositeRiskScorer.calculate_trust_score` blends active exploitation (`cisa_kev`), exploit probability (`epss`), and malware feeds into one ranked queue.
  2. OpenSSF `MAL-*` matches trigger a hard quarantine floor instead of averaging out into a "medium" risk score.
  3. Transparent per-signal weights preserve explainability for SOC escalation and GRC audits.
- **Honest Limitation:** External threat feeds carry publication lag and coverage gaps; composite scoring prioritizes triage queues rather than replacing reachability verification.

---

## 4. Complete 6-Platform Spread & Publishing Wave Matrix

- **Primary Home Distribution:** `4 Substack` (`#2`, `#9`, `#12`, `#6`) · `4 Dev.to` (`#23+#4`, `#24`, `#1`, `#11`) · `2 Medium` (`#27+#3`, `#8`)
- **Reddit Distribution (Strictly 1 community/post):** `4 r/cybersecurity` (`#2`, `#12`, `#8`, `#24`) · `3 r/devops` (`#23+#4`, `#27+#3`, `#1`) · `3 r/mcp` (`#9`, `#6`, `#11`)
- **Hacker News (`<= 80` chars):** `7 eligible` (`#2`, `#23+#4`, `#9`, `#12`, `#24`, `#1` Show HN, `#11`), `3 skipped` (`#6`, `#27+#3`, `#8`)

| Wave | # | Rating (Total / Fit) | Primary Home → Cross-Post Order | Reddit (1x Only & Rule Check) | HN Eligibility & Exact Title (`<= 80` chars) | Visual (`img/*.png`) + LinkedIn (`<=3,000c`) / X (`<=280c`, max 2 tags) |
| :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| **1 (Now)** | **#2** | **46/50** · `9.5` | **Substack** → Dev.to → Medium | **`r/cybersecurity`** *(no PNG; `1x/wk`; problem-first)* | **Yes:** `Hardening localhost AI bridges against cross-origin command execution` (`67c`) | `img/bridge-origin-gate.png` — *Browser tabs can hit 127.0.0.1. Enforce explicit Origin checks and opt-in flags before spawning local CLIs.* `#AppSec #MCP` |
| **2 (Now)** | **#23+#4** | **46/50** · `9.5` | **Dev.to** (`#devsecops #python #security #showdev`) → Substack → Medium | **`r/devops`** *(top personal affiliation disclaimer)* | **Yes:** `Keyless Cosign for data archives plus TOCTOU-safe bundle verification` (`69c`) | `img/cosign-nofollow-flow.png` — *Sign raw archives in CI, then verify with O_NOFOLLOW + fstat before lazy crypto loads.* `#DevSecOps #SupplyChain` |
| **3 (Now)** | **#9** | **46/50** · `8.5` | **Substack** → Dev.to → Medium | **`r/mcp`** *(Showcase + inline PNG)* | **Yes:** `Quarantining MCP tools/list_changed mutations inside JSON-RPC batches` (`69c`) | `img/batch-quarantine-fsm.png` — *Batch RPC lets tools/list_changed ride beside tools/call. Quarantine until re-verified.* `#MCP #Security` |
| **4 (Now)** | **#12** | **44/50** · `9.0` | **Substack** → Medium → Dev.to | **`r/cybersecurity`** *(no PNG; `1x/wk`)* | **Yes:** `Differential fuzzing canonicalizers with Hypothesis and tiktoken` (`64c`) | `img/oracle-drift-map.png` — *Diff tiktoken boundaries and homoglyphs against canonical hashes before drift hits policy.* `#Fuzzing #AI` |
| **5 (Now)** | **#6** | **43/50** · `8.5` | **Substack** → Dev.to → Medium | **`r/mcp`** *(Showcase + inline PNG)* | **Skip** *(niche composition audit)* | `img/namespace-collision.png` — *Two safe MCP servers can still shadow each other's tools at load time. Audit the union.* `#MCP #AppSec` |
| **6 (Now)** | **#27+#3** | **42/50** · `8.0` | **Medium** → Dev.to → Substack | **`r/devops`** *(top personal affiliation disclaimer)* | **Skip** *(fleet schema normalization)* | `img/cst-patch-matrix.png` — *Normalize 24 client schemas on read; patch YAML, TOML, and JSONC without dropping comments.* `#PlatformEng #Python` |
| **7 (Now)** | **#8** | **40/50** · `8.5` | **Medium** → Substack → Dev.to | **`r/cybersecurity`** *(no PNG; `1x/wk`)* | **Skip** *(triage weighting)* | `img/kev-epss-mal-fusion.png` — *Stop sorting queues by raw CVSS alone: fuse KEV, EPSS, and MAL-* quarantine signals.* `#SecOps #ThreatIntel` |
| **8 (Hold: Wave 30)** | **#24** | **47/50** · `9.5` | **Dev.to** → Substack → Medium | **`r/cybersecurity`** *(no PNG; `1x/wk`)* | **Yes:** `Safe install recipes for MCP registries: stopping shell RCE in docs` (`67c`) | `img/safe-recipe-pipeline.png` — *Validate ecosystems and refuse "safe" snippets on vulnerable versions before rendering CLI/HTML.* `#AppSec #DevSecOps` |
| **9 (Hold: Wave 30)** | **#1** | **44/50** · `9.0` | **Dev.to** → Substack → Medium | **`r/devops`** *(top personal affiliation disclaimer)* | **Show HN:** `Show HN: Pure-stdlib Python LSP server for AI configs with UTF-16 offsets` (`73c`) | `img/stdlib-lsp-framing.png` — *Zero-dep Content-Length framing and UTF-16 surrogate math for real-time config diagnostics.* `#Python #DX` |
| **10 (Hold: Wave 30)** | **#11** | **43/50** · `8.5` | **Dev.to** → Substack → Medium | **`r/mcp`** *(Showcase + inline PNG)* | **Yes:** `Seeded mutation fuzzing on MCP tools/call with redacted reproducers` (`67c`) | `img/redacted-reproducer.png` — *Fuzz tools/call schemas and strip PEM/secrets before exporting public reproducer bundles.* `#Security #MCP` |

---

### Operational Checklist Before Writing Any Wave
1. Set `canonical_url` on the **Primary Home** before cross-posting to secondary platforms.
2. Convert Markdown tables to PNG screenshots or flat bullet lists before publishing to **Substack** or **Medium** (and follow `medium-publish` `<p><code>` rules if using `p/import`).
3. Enforce **Wave 30 gating**: Waves **1–7** can enter `article-plan` + `labrunner` immediately; hold Waves **8–10** (`#24`, `#1`, `#11`) until Wave 30 (`Tasks 174–177`) is committed to `main` and released to PyPI.
4. Keep `r/cybersecurity` strictly `<= 1 post/week` and `< 10%` self-promo with zero inline PNG uploads (link GitHub `blob/main/...` screenshots instead).
