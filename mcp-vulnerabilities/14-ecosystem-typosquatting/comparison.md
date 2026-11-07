# Competitive Comparison — Article #14: Ecosystem Typosquatting in MCP Registries: Lessons from 5,000+ Cataloged Servers

This file provides the verified competitive comparison table(s) tailored for **Article #14**.

- **Promoted Repos (only these two):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **Verification Basis:** Public READMEs as of `2026-11-07`. Re-verify before publication per [`AGENT.md`](../../AGENT.md).
- **Legend:** ✅ documented · 🟡 partial / different approach · ➖ not documented in README · ⚠️ caveat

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
