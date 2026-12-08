# Competitive Comparison — Article #03: Tri-Layer Matching: Identifying Unknown MCP Endpoints When SemVer Fails

This file provides the verified competitive comparison table(s) tailored for **Article #03**.

- **Promoted Repos (only these two):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **Verification Basis:** Public READMEs as of `2026-12-08`. Re-verify before publication per [`AGENT.md`](../../AGENT.md).
- **Legend:** ✅ documented · 🟡 partial / different approach · ➖ not documented in README · ⚠️ caveat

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

---

## 2. Tool Integrity, Rug Pulls & Drift

**Use in:** #02, #11, #13, #23, #25, #27 · **Story:** "detecting *change* needs a trustworthy *baseline*."

| Capability | mcp-fingerprints | mcp-vuln | Snyk Agent Scan | Cisco MCP Scanner | MCP-Shield |
|---|:---:|:---:|:---:|:---:|:---:|
| Order-invariant canonical tool hash | ✅ `canonical_hash`, `toolset_canonical_hash` | ➖ | ➖ | ➖ | ➖ |
| Separate **description** hash (catches text-only rug pulls) | ✅ `description_hash` | ➖ | ➖ | ➖ | ➖ |
| Public catalog of known-good hashes per version | ✅ 6,666 passports | 🟡 consumes passports (`correlate`) | ➖ | ➖ | ➖ |
| Same-version tamper severity (CRITICAL / HIGH / MEDIUM) | ✅ `detect-drift` | ➖ | ➖ | ➖ | ➖ |
| Workstation baseline + CI fail on drift | ✅ `scan-configs --save-baseline / --diff --fail-on-drift` | ✅ `audit --save-baseline / --diff --fail-on-drift` | ➖ | ➖ | ➖ |
| Continuous drift monitor daemon | ➖ | ✅ `monitor` | 🟡 background/fleet mode | ➖ | ➖ |
| Bait-and-switch probing (different client IDs) | ➖ | ➖ | ➖ | ➖ | ✅ `--identify-as` |
| Signed feed provenance | ➖ | ✅ `verify-feed` (Sigstore) | ✅ signed release checksums (binary) | ➖ | ➖ |

**Honest takeaways:**
- This is the **strongest differentiator**. No other tool here documents canonical tool hashing, a public hash catalog, or same-version tamper classification.
- Credit MCP-Shield's `--identify-as` in #08. It's the only documented bait-and-switch probe, and neither of our tools has one.

---
