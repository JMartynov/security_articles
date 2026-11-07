# Competitive Comparison — Article #32: Implementing Zero-Trust Tooling in Cursor and Claude: An Out-of-Band Verification Blueprint

This file provides the verified competitive comparison table(s) tailored for **Article #32**.

- **Promoted Repos (only these two):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **Verification Basis:** Public READMEs as of `2026-11-07`. Re-verify before publication per [`AGENT.md`](../../AGENT.md).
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
