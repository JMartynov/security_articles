# Competitive Comparison — Article #20: Zero-Trust Agent Architecture: Designing an Out-of-Band Tool Integrity Verification Layer

This file provides the verified competitive comparison table(s) tailored for **Article #20**.

- **Promoted Repos (only these two):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **Verification Basis:** Public READMEs as of `2026-12-08`. Re-verify before publication per [`AGENT.md`](../../AGENT.md).
- **Legend:** ✅ documented · 🟡 partial / different approach · ➖ not documented in README · ⚠️ caveat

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
