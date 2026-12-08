# Persona Taxonomy & Article Planning Guide (`PERSONAS.md`)

Every article in `security_articles` is planned and written **friction-first** rather than topic-first. Instead of a generic 1-line audience label, each `plan.md` includes a **`## Persona & Problem-Fit Card`** anchored to the 10 personas below.

---

## 1. The 2026 MCP Security Persona Taxonomy (`P1`–`P10`)

| ID | Persona & Role | Kind of People & Primary Stack | Day-to-Day Work & Progress | Core MCP Pain Point / Blind Spot | Primary Tool Fit |
|:---:|:---|:---|:---|:---|:---|
| **P1** | **AI Platform / Agent Engineer** | Senior/Staff engineers building internal agent frameworks (LangGraph, PydanticAI, custom MCP clients/registries). | Shipping reliable multi-tool agent pipelines and onboarding internal/external MCP servers. | Needs deterministic schema verification before loading tools; worries about docstring prompt injection and silent schema drift. | `mcp-fingerprints` (canonical hashing, AST extraction, tri-layer matching) |
| **P2** | **Product / Feature Developer** | Everyday full-stack/backend builders using Cursor, Claude Code, VS Code, or Windsurf. | Shipping product features fast by wiring `npx -y` / `uvx` MCP servers into local IDEs. | Copies JSON snippets from READMEs without realizing `stdio` servers inherit shell env (`AWS_*`, `SSH_*`) and execute arbitrary code. | `mcp-fingerprints` (workstation audit) + `mcp-vulnerabilities` (typosquat/CVE check) |
| **P3** | **Application Security (AppSec) Engineer** | Product/AppSec engineers owning PR gates, SAST/SCA, and security reviews across 20–200 repos. | Reviewing new dependencies and clearing security tickets without blocking feature teams. | Traditional SAST/SCA ignores `.cursor/mcp.json` and misses post-approval tool description "rug pulls" or indirect command injection. | `mcp-vulnerabilities` (CI drift gates, OSV 1.6 DB) + `mcp-fingerprints` (hashing) |
| **P4** | **DevSecOps / CI-CD Pipeline Architect** | Platform/CI engineers maintaining GitHub Actions, GitLab CI, container registries, and release signing. | Automating fast, deterministic build checks, SBOM generation, and Sigstore/OIDC attestations. | Needs zero-fluff CLI exit codes and CycloneDX/SPDX/SARIF artifacts that don't slow down PR builds. | Both (SBOM export, `--fail-on-drift`, SARIF) |
| **P5** | **Endpoint / Corporate IT & Fleet Admin** | IT/MDM admins managing Jamf, Intune, FleetDM, and developer MacBook/Linux/Windows baselines. | Rolling out approved AI IDEs while maintaining workstation compliance and asset visibility. | "Shadow MCP" — engineers installing unapproved local MCP servers across 14+ AI clients with plaintext PATs. | `mcp-fingerprints` (`scan-configs --scan-global`, `~/.mcp_fingerprints.toml`) |
| **P6** | **SecOps / SOC & Incident Responder** | Threat hunters, detection engineers, and SOC analysts investigating endpoint alerts and zero-days. | Triaging CVE disclosures, hunting exposed listeners, and scoping blast radius during incidents. | During a zero-day disclosure, cannot answer "which laptops or hosts ran vulnerable version X of MCP server Y last week?" | Both (historical SBOMs, `network-scan`, OSV lookup) |
| **P7** | **Offensive Security / AI Red Teamer** | Pentesters, red teamers, and vulnerability researchers testing agentic systems and MCP servers. | Running adversary simulations, probing undocumented endpoints, and demonstrating exploit chains. | Needs repeatable ways to fingerprint exposed STDIO/SSE surfaces, spot bait-and-switch servers, and test sandbox escapes. | `mcp-fingerprints` (`detect`, `probe`) + `mcp-vulnerabilities` (`proxy`, `probe-safe`) |
| **P8** | **Open-Source MCP Server Maintainer** | OSS authors and SDK maintainers publishing MCP servers on npm, PyPI, crates.io, or Docker Hub. | Shipping new server releases, managing schemas, and helping enterprise users pass security reviews. | Wants enterprises to trust their server without manual review bottlenecks; needs to catch downstream typosquats and breaking protocol bugs. | `mcp-fingerprints` (`validate-protocol`, passport) + `mcp-vulnerabilities` (`audit-typosquat`) |
| **P9** | **Cloud / AI Gateway Infrastructure Engineer** | SREs and infra engineers running Kubernetes, API gateways, and egress proxies for remote HTTP/SSE MCPs. | Operating shared internal MCP gateways, OAuth 2.1 auth, and runtime isolation boundaries. | Needs an inline runtime enforcement boundary (sandboxed proxy) to block unauthorized tool calls, credential leaks, or OAuth confused-deputy flaws. | `mcp-vulnerabilities` (`proxy --sandbox --canary-detection`) |
| **P10** | **GRC / AI Governance Lead & CISO** | Security leadership, compliance officers, and risk leads answering board, SOC 2, ISO 42001, and EU AI Act audits. | Building auditable AI governance programs and proving continuous third-party supply-chain monitoring. | Has zero auditable inventory (AIBOM/SBOM) of third-party AI connectors and no repeatable proof of continuous CVE monitoring. | Both (CycloneDX/SPDX SBOMs + OSV audit trails) |

---

## 2. Standard `## Persona & Problem-Fit Card` Template (for `plan.md`)

Every `plan.md` must include this exact section near the top:

```markdown
## Persona & Problem-Fit Card

- **Primary Persona:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P4: DevSecOps Architect`)*
- **Kind of People & Stack:** Exact role, experience level, and tools/files in their hands (e.g., `.cursor/mcp.json`, GitHub Actions, Snyk/Trivy).
- **Working Scenario:** 1–2 sentences describing the concrete operational trigger.
- **Active Task / Goal:** What they are trying to ship, unblock, or audit *this week*.
- **Current Workflow & Day-to-Day Progress:** How they handle it today, what progress they are making, and where the process breaks.
- **Pain Points & Core Blind Spot:** Specific friction and the exact failure mode if left unfixed.
- **How This Article Resolves It:** Concrete mechanism + exact `mcp-fingerprints` / `mcp-vulnerabilities` capability.
- **Concrete Before → After:**
  - **Before:** *Tangible current state (time lost, blind spot, manual bottleneck).*
  - **After:** *Measurable or concrete workflow outcome after applying the article.*
```

---

## 3. Master 31-Article Persona Distribution Matrix

| # | Article | Primary | Secondary | Cluster |
|:---:|:---|:---:|:---:|:---|
| 01 | Fingerprinting Shadow MCP | `P5` | `P6` | `mcp-fingerprints/` |
| 02 | Deterministic Tool Hashing | `P1` | `P3` | `mcp-fingerprints/` |
| 03 | Tri-Layer Matching | `P6` | `P7` | `mcp-fingerprints/` |
| 04 | Generic Protocol Probing | `P7` | `P6` | `mcp-fingerprints/` |
| 05 | Static AST Extraction | `P3` | `P1` | `mcp-fingerprints/` |
| 06 | Passing EU AI Act & SOC 2 Audits with MCP Passports | `P10` | `P3` | `mcp-fingerprints/` |
| 07 | Weaponized readOnlyHint: Catching Destructive MCP Tools That Lie | `P3` | `P1` | `mcp-fingerprints/` |
| 08 | Passive Client Discrimination | `P7` | `P1` | `mcp-fingerprints/` |
| 09 | Private MCP Governance: Signed Passports in CI | `P1` | `P4` | `mcp-fingerprints/` |
| 10 | High-Speed Snapshot Analytics | `P6` | `P1` | `mcp-fingerprints/` |
| 11 | Anatomy of an MCP Rug Pull | `P7` | `P3` | `mcp-vulnerabilities/` |
| 12 | Subprocess Credential Leaking | `P2` | `P3` | `mcp-vulnerabilities/` |
| 13 | CI/CD Drift Verification | `P3` | `P4` | `mcp-vulnerabilities/` |
| 14 | Ecosystem Typosquatting | `P2` | `P5` | `mcp-vulnerabilities/` |
| 15 | Command Injection & Path Traversal | `P3` | `P8` | `mcp-vulnerabilities/` |
| 16 | The Confused Deputy Dilemma (OAuth 2.1) | `P9` | `P3` | `mcp-vulnerabilities/` |
| 17 | Stdio Subprocess DoS & Poison-Pill Payloads | `P1` | `P9` | `mcp-vulnerabilities/` |
| 18 | Unicode Control Byte Scrubbing | `P7` | `P3` | `mcp-vulnerabilities/` |
| 19 | Lossless JSONC Config Injection | `P5` | `P1` | `mcp-vulnerabilities/` |
| 20 | Zero-Trust Agent Architecture | `P10` | `P9` | `mcp-vulnerabilities/` |
| 21 | Auditing Your Local MCP Footprint in 5 Minutes | `P2` | `P5` | `mcp-fingerprints/` |
| 22 | Out-of-Band Integrity vs Inline Proxies | `P9` | `P1` | `mcp-fingerprints/` |
| 23 | Proving an MCP Server Hasn't Been Tampered With | `P3` | `P1` | `mcp-fingerprints/` |
| 24 | Inspecting Untrusted MCP Repos Without Running Code | `P2` | `P3` | `mcp-fingerprints/` |
| 25 | Adding an MCP Security Drift Gate to GitHub Actions | `P4` | `P2` | `mcp-vulnerabilities/` |
| 26 | Practical Guide to CycloneDX & SPDX for MCP | `P4` | `P1` | `mcp-fingerprints/` |
| 27 | Detecting MCP Rug Pulls Before Your Agent Runs | `P1` | `P4` | `mcp-vulnerabilities/` |
| 28 | Sandboxing Stdio MCP Servers | `P5` | `P1` | `mcp-vulnerabilities/` |
| 29 | Stripping C0 Control Bytes from server/discover Payloads | `P1` | `P9` | `mcp-vulnerabilities/` |
| 30 | JSON-RPC 2.0 Desync & Downgrade Attacks in Hybrid Clients | `P8` | `P1` | `mcp-vulnerabilities/` |
| 32 | Zero-Trust Tooling in Cursor & Claude (4-Week Rollout) | `P5` | `P1` | `mcp-vulnerabilities/` |
