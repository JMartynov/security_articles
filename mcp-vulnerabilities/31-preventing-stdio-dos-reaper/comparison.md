# Competitive Comparison — Article #31: Preventing Stdio DoS: Managing Buffer Ceilings and Zombie Processes in AI Agent Workstations

This file provides the verified competitive comparison table(s) tailored for **Article #31**.

- **Promoted Repos (only these two):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **Verification Basis:** Public READMEs as of `2026-11-07`. Re-verify before publication per [`AGENT.md`](../../AGENT.md).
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
