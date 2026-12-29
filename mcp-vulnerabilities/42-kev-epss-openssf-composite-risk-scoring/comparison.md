# Competitive Comparison — Article N07: Stop Triaging AI Tools by Raw CVSS: Fusing CISA KEV, EPSS, and OpenSSF Malware

This file provides the verified competitive comparison matrix tailored for **Article N07** (`42-kev-epss-openssf-composite-risk-scoring`).

- **Promoted Repos (only these two):** [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities) · [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
- **Verification Basis:** Live repository inspection of `mcp-vulnerabilities` (`v1.8.33`) and public tool documentation as of `2026-12-27`. Re-verify external tool claims before final publication per [`AGENT.md`](../../AGENT.md).
- **Legend:** ✅ documented · 🟡 partial / different approach · ➖ not documented in public scope · ⚠️ caveat

---

## Multi-Feed Triage & Prioritization Across Security Scanners

**Story for N07:** "Generic scanners flag CVSS or malicious text; SecOps triage needs active-exploitation (KEV), exploit-probability (EPSS), and supply-chain malware (`MAL-*`) fused into one actionable queue for MCP clients."

| Capability | `mcp-vulnerabilities` | Snyk Agent Scan | Cisco MCP Scanner | Aqua Trivy | Anchore Grype |
|---|:---:|:---:|:---:|:---:|:---:|
| MCP client config auto-discovery (15–24 clients) | ✅ (`audit --all-clients`) | ✅ | ✅ (`known-configs`) | ➖ (scans lockfiles/images) | ➖ (scans SBOM/dirs) |
| CISA KEV active-exploitation enrichment | ✅ `CisaKevClient` + SARIF `cisaKev` | 🟡 (via Snyk platform, not OSS CLI) | ➖ | 🟡 (via VEX / commercial DB plugins) | ✅ KEV flag in table/JSON |
| FIRST EPSS probability + `--min-epss` filter | ✅ `EpssClient` + `--min-epss` + `CompositeRiskScorer` | 🟡 (Snyk Risk Score in enterprise) | ➖ | 🟡 (via third-party/VEX workflows) | ✅ EPSS column & percentile |
| OpenSSF `MAL-*` malware quarantine floor | ✅ `OpenSsfMaliciousSync` (exit `2` + config quarantine) | ✅ skills malware checks | 🟡 VirusTotal API integration | ➖ (OSV vuln focus) | ➖ |
| Composite score (`CVSS*0.70 + EPSS*3.0` + tier boost) | ✅ `CompositeRiskScorer` | 🟡 proprietary priority score | ➖ | ➖ | 🟡 `--sort-by` / risk ordering |
| Automated config remediation (`disabled: true`) | ✅ `fix --dry-run / --write` (`_quarantined_reason`) | ➖ | ➖ | ➖ | ➖ |
| Semantic prompt-injection / tool-description LLM scan | 🟡 rule-based `probe --analyzers` | ✅ core LLM/semantic engine | ✅ YARA + LLM + API | ➖ | ➖ |
| Works without vendor account / SaaS lock-in | ✅ (`--snapshot`, local cache) | ⚠️ needs `SNYK_TOKEN` | ✅ core (keys optional for LLM/VT) | ✅ | ✅ |

---

## Honest Takeaways for the Article

1. **Credit Anchore Grype and Trivy fairly:** Grype natively surfaces EPSS and KEV columns for general container/OS/dependency SBOMs, and Trivy has mature multi-ecosystem lockfile and VEX support. Neither parses `~/.cursor/mcp.json` or `claude_desktop_config.json` to quarantine an unpinned `npx` MCP server.
2. **Credit Snyk Agent Scan and Cisco MCP Scanner fairly:** Both lead on semantic analysis of tool descriptions, agent skills, and prompt-injection payloads (via YARA/LLM analyzers). They solve *content safety*, whereas multi-feed composite scoring solves *triage ordering and supply-chain patch priority*.
3. **State `mcp-vulnerabilities` boundaries honestly:** In `v1.8.33`, EPSS scores are fetched dynamically from `api.first.org` (not embedded in the static `vulnerabilities.json.gz` archive), `MAL-*` records cover `npm` and `PyPI` upstream OSV buckets, and composite triage complements—rather than replaces—code-level reachability (`E12`) or runtime sandboxing.
