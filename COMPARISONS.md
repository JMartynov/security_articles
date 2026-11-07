# Competitive Comparisons — mcp-fingerprints & mcp-vulnerabilities

Ready-to-use comparison tables for articles. They show what the two promoted projects offer next to parallel tools.

- **Promoted (only these two):** [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) · [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities)
- **Compared (reference only, never promoted):** the tools listed in §0.

> **Verification basis.** Every competitor cell is based on that project's **public README as of 2026-11-07**. Where a README doesn't mention a feature, the cell says "not documented". It does **not** say "doesn't have it". Re-check before publishing (see [AGENT.md §5](AGENT.md)); these tools ship weekly.
>
> Legend: ✅ documented · 🟡 partial / different approach · ➖ not documented in README · ⚠️ caveat (see notes)

---

## 0. Tools Compared

| Tool | Repo | Category | Stars* | Notes |
|---|---|---|---|---|
| **mcp-fingerprints** | [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) | Structural catalog, tool hashes, drift | — | 6,055 passport files in `data/fingerprints/` |
| **mcp-vulnerabilities** (`mcp-vuln`) | [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) | OSV advisory DB + audit/defense toolkit | — | 819 OSV records in `data/vulnerabilities/` (includes dependency-level CVEs); 34 CLI subcommands |
| Snyk Agent Scan | [snyk/agent-scan](https://github.com/snyk/agent-scan) | Agent/MCP/skills scanner (formerly `invariantlabs-ai/mcp-scan`) | 3.2k | Needs `SNYK_TOKEN`; analysis via Snyk API |
| Cisco MCP Scanner | [cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner) | MCP threat scanner (YARA, LLM, API) | 1.1k | Optional Cisco AI Defense / LLM / VirusTotal keys |
| MCP-Shield | [riseandignite/mcp-shield](https://github.com/riseandignite/mcp-shield) | Config scanner | 0.6k | Last push 2025-04 (likely unmaintained) |
| MCP Inspector | [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector) | Interactive debugging UI | 11k | A dev tool, not a security tool |
| Official MCP Registry | [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry) | Canonical metadata registry | 7.5k | Publisher-supplied metadata, namespace auth |
| Docker MCP Gateway / Catalog | [docker/mcp-gateway](https://github.com/docker/mcp-gateway), [docker/mcp-registry](https://github.com/docker/mcp-registry) | Container isolation + curated catalog | 1.6k / 0.6k | Secrets mgmt, OAuth, profiles |
| OSV.dev | [google/osv.dev](https://github.com/google/osv.dev) | Generic vuln DB | 3.0k | All ecosystems, not MCP-aware |
| GitHub Advisory DB | [github/advisory-database](https://github.com/github/advisory-database) | Generic vuln DB | 2.5k | All ecosystems, not MCP-aware |

\*Stars as of 2026-11-07. Don't quote star counts in articles (AGENT.md §4).

---

## 1. Workstation & Server Security Scanners

**Use in:** #01, #21, #32 · **Story:** "scanners find bad content; we add identity, history, and known-CVE context."

| Capability | mcp-fingerprints | mcp-vuln | Snyk Agent Scan | Cisco MCP Scanner | MCP-Shield |
|---|:---:|:---:|:---:|:---:|:---:|
| Auto-discover client configs | ✅ 14+ clients | ✅ `audit --all-clients` | ✅ many agents + skills | ✅ `known-configs` | 🟡 a few paths |
| Works with **no account / API key** | ✅ | ✅ | ⚠️ needs `SNYK_TOKEN` | ✅ core; keys optional for LLM/API/VT | ✅ (Claude key optional) |
| Fully offline / air-gapped | ✅ snapshot `passports.json.gz` | ✅ `export-airgap`, `--offline` | ➖ analysis via Snyk API | ✅ static/offline JSON mode | 🟡 |
| Scans **without starting servers** | ✅ `--no-probe-live`, AST | ✅ config + OSV match | 🟡 consent prompt; skips stdio in background mode | ✅ static mode | ➖ |
| Server **identity** (which package/version is this?) | ✅ tri-layer matching | ✅ `identify --correlate` | ➖ | ➖ | ➖ |
| Known-CVE matching for MCP packages | ➖ (by design) | ✅ OSV 1.6 DB | 🟡 "vulnerabilities" (scope not detailed) | 🟡 Python deps via pip-audit | ➖ |
| Prompt-injection / poisoning in descriptions | 🟡 control-byte sanitizer only | 🟡 `probe --analyzers` | ✅ core feature | ✅ YARA + LLM + API | ✅ |
| Agent **skills** scanning | ➖ | ➖ | ✅ | ➖ | ➖ |
| Malware / binary hash checks | ➖ | ✅ `scan-binaries` (VirusTotal) | ✅ skills malware | ✅ VirusTotal | ➖ |
| Typosquat / hallucinated package detection | ➖ | ✅ `audit-typosquat` | ➖ | ➖ | ➖ |
| Auto-fix (upgrade to safe pinned version) | ➖ | ✅ `fix --dry-run/--write`, `remediate-pr` | ➖ | ➖ | ➖ |
| Stable machine output | ✅ JSON | ✅ JSON, SARIF | ⚠️ README: output "experimental" | ✅ JSON/raw/summary | 🟡 text |

**Honest takeaways for the article:**
- Snyk and Cisco are stronger at **semantic** detection (LLM/YARA analysis of descriptions, skills, malware). Say so.
- Our pair's distinct value: **no-account offline use**, **server identity**, **MCP-specific CVE DB**, **typosquat detection**, and **auto-remediation**.
- Good framing: "Run a content scanner *and* an identity/CVE check. They answer different questions."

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

## 5. Runtime Protection & Isolation

**Use in:** #12, #17, #22, #28, #31 · **Story:** "out-of-band checks plus inline guards. Pick per risk."

| Capability | mcp-fingerprints | mcp-vuln | Docker MCP Gateway | Cisco MCP Scanner | MCP Inspector |
|---|:---:|:---:|:---:|:---:|:---:|
| Position | Out-of-band | Out-of-band **and** inline (`proxy`) | Inline gateway | Scan-time (runtime boundary documented) | Dev/debug |
| Inline JSON-RPC firewall (block tools, audit log) | ➖ | ✅ `proxy --mode block\|audit` | 🟡 gateway policies | ➖ | ➖ |
| Container sandbox for untrusted packages | ➖ | ✅ `sandbox`, `probe-safe` (docker\|subprocess) | ✅ per-server containers | ✅ PyPI packages in Docker | ➖ |
| Env-credential scrubbing during probes | ✅ deny-list (`AWS_`, `GITHUB_TOKEN`, `SSH_`, …) | ✅ (sandbox) | ✅ secrets kept out of env | ➖ | ➖ |
| Canary / exfiltration detection | ➖ | ✅ `probe-safe` canaries | ➖ | ➖ | ➖ |
| Bounded output + 2-stage process reaping | ✅ 10 MB cap, SIGTERM→SIGKILL | 🟡 timeouts | ✅ container lifecycle | ✅ timeouts | ➖ |
| OAuth for remote servers | 🟡 partial | 🟡 bearer headers | ✅ | ✅ full OAuth | ✅ |
| Network discovery of unauthenticated listeners | ➖ | ✅ `network-scan --cidr` | ➖ | 🟡 `protocol` probe (single URL) | ➖ |

**Honest takeaways:**
- Docker's gateway is the more mature **isolation** story. Recommend it for runtime isolation, and present `mcp-vuln proxy` as a lightweight option that needs no Docker.
- `mcp-fingerprints`' env scrubbing is a **deny-list**, which is weaker than an allow-list. #28 should say so openly.

---

## 6. Protocol Probing & Conformance

**Use in:** #04, #30 · **Story:** "is it MCP, and does it follow the rules?"

| Capability | mcp-fingerprints | mcp-vuln | Cisco MCP Scanner | MCP Inspector |
|---|:---:|:---:|:---:|:---:|
| Yes/no "is this MCP?" for a command or URL | ✅ `detect` | ✅ `probe`, `identify` | 🟡 | 🟡 manual |
| JSON-RPC 2.0 + handshake-order validation | ✅ `validate-protocol` | 🟡 `lint --compliance` | ✅ `protocol` (read-only) | ➖ |
| stdio + HTTP/SSE | ✅ | ✅ | ✅ | ✅ |
| **2026-07-28 protocol (`server/discover`)** | ⚠️ ➖ hard-codes `2024-11-05` | ⚠️ ➖ hard-codes `2024-11-05` | ✅ with legacy fallback | (check) |
| Interactive exploration / tool calling | ➖ | ➖ | ➖ | ✅ |

⚠️ **Gap to fix before publishing #04 / #30.** Both promoted tools initialize with `protocolVersion: "2024-11-05"` (`prober.py`, `detector.py`, `mcp-vuln src`). Cisco's README documents negotiating the current `2026-07-28` version via `server/discover`. Either add support first, or state the limitation in the article.

---

## 7. One-Glance Summary (for intros and #21)

| Question you're asking | Best fit |
|---|---|
| "What MCP servers do I have, and which exact package/version is each?" | **mcp-fingerprints** |
| "Did a server's tools or descriptions change since I approved them?" | **mcp-fingerprints** (hash baseline + drift) |
| "Do my configured servers have known CVEs, and can I auto-fix them?" | **mcp-vulnerabilities** |
| "Is this package name a typosquat or an AI hallucination?" | **mcp-vulnerabilities** |
| "Are there unauthenticated MCP listeners on my network?" | **mcp-vulnerabilities** |
| "Does this tool description contain a prompt injection?" | Snyk Agent Scan / Cisco MCP Scanner (semantic analysis) |
| "Are my agent *skills* malicious?" | Snyk Agent Scan |
| "Run every server isolated with managed secrets" | Docker MCP Gateway |
| "Debug a server interactively" | MCP Inspector |
| "Who published this server, officially?" | Official MCP Registry |

Using this table in articles signals fairness, and readers trust the "best fit" rows for our tools more when they see us recommending others too.

---

## 8. Article ↔ Comparison Map

| Article(s) | Use section |
|---|---|
| #01, #21, #32 | §1 Scanners, §7 Summary |
| #02, #11, #13, #23, #25, #27 | §2 Integrity & drift |
| #05, #06, #09, #10, #26 | §3 Catalogs |
| #14, #15 | §4 Vuln data (+ typosquat row in §1) |
| #12, #17, #22, #28, #31 | §5 Runtime |
| #04, #30 | §6 Protocol (mind the 2026-07-28 gap) |
| #08 | §2 (credit MCP-Shield `--identify-as`) |
| #18, #29 | §1 prompt-injection row (credit Snyk/Cisco for semantics; ours = byte-level) |
