# Competitive Comparison — Article N01: Why 127.0.0.1 Is Not a Trust Boundary: Locking Down Localhost AI Bridges

This file provides the verified competitive comparison matrix for **Article N01** (`mcp-vulnerabilities/39-hardening-localhost-ai-bridges/`).

- **Promoted Repos (only these two):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **Verification Basis:** Live repository inspection (`src/mcp_vulnerabilities/daemon/bridge.py`, `data/vulnerabilities/CVE-2025-49596.json`) and public repository capabilities verified as of `2026-12-27`.
- **Legend:** ✅ documented / verified · 🟡 partial / conditional · ➖ not in scope

---

## 1. Browser-to-Localhost Bridge & Runtime Boundary Comparison

**Use in:** Article N01 Section 4 · **Story:** "Pick the right boundary for browser-driven local bridges, isolated containers, or offline scanning."

| Security Control / Capability | `mcp-vulnerabilities` (`BridgeDaemon`) | MCP Inspector (`>= 0.14.1`) | Docker MCP Gateway | Naive Localhost Bridge (`CORS: *`) | Snyk Agent Scan / Cisco MCP Scanner |
|---|:---:|:---:|:---:|:---:|:---:|
| **Primary Role** | Local loopback bridge for web UI + MCP debugger/fuzzer | Interactive browser UI + local MCP proxy | Containerized MCP server gateway | DIY local HTTP/SSE helper | Static & scan-time security auditors |
| **Loopback-Only Bind Enforcement** | ✅ `127.0.0.1` / `::1` enforced in `__init__` & CLI | 🟡 Configurable (`localhost` default; `0.0.0.0` exposure patched in `0.14.1`) | ✅ Gateway/container network boundary | 🟡 Often `127.0.0.1` (sometimes `0.0.0.0`) | ➖ Not a persistent HTTP bridge |
| **Strict `Origin` Tuple Parsing** | ✅ `_parse_origin` + `_is_valid_origin` (rejects userinfo `@` & prefix bypass) | ✅ `originValidationMiddleware` added in `0.14.1` | ➖ Not browser-driven | ❌ `Access-Control-Allow-Origin: *` or `.startswith()` | ➖ Not applicable |
| **Fail-Closed Explicit Allowlist** | ✅ `_explicit_origins` (`--cors-origins ""` → `[]` rejects all) | 🟡 Explicit `ALLOWED_ORIGINS` env option | ➖ Not applicable | ❌ Often merges defaults silently | ➖ Not applicable |
| **DNS Rebinding `Host` Header Guard** | ✅ `_is_valid_host` (HTTP/1.1 mandatory loopback `Host`) | ✅ `Host` / `Origin` checks added post-`CVE-2025-49596` | ➖ Not applicable | ❌ Accepts arbitrary `Host: evil.com` | ➖ Not applicable |
| **Per-Session Auth Token** | ✅ 128-bit `session_token` (`X-MCP-Bridge-Token`, `compare_digest`) | ✅ Session proxy token added in `0.14.1` | ✅ Gateway credentials / OAuth | ❌ Relies on `127.0.0.1` source IP | ➖ Not applicable |
| **Challenge Suppression on Wildcards** | ✅ `_challenge_allowed()` returns `403` when `allow_stdio_spawn` lacks pinned origin | ➖ Token printed at startup | ➖ Not applicable | ❌ Exposes token or unauthenticated routes | ➖ Not applicable |
| **Process-Spawn (`stdio`) Opt-In Gate** | ✅ `allow_stdio_spawn=False` default; `mcp-vuln bridge` keeps it off | 🟡 Interactive debug tool (`stdio` is core purpose) | ✅ Isolated per-server containers | ❌ Unauthenticated `/run` or `/sse` spawn | ➖ Scan-time only |
| **Container Isolation for Subprocesses** | 🟡 Bridge runs host `stdio` only when opted in (`sandbox` subcommand uses containers separately) | ➖ Runs `stdio` on host | ✅ Per-server container isolation | ❌ Runs on host | 🟡 Cisco scans PyPI in Docker |

---

## 2. Honest Takeaways for AppSec Reviewers (`P3`) & Infra Engineers (`P9`)

1. **Docker MCP Gateway** provides stronger **OS/filesystem isolation** when you want every MCP server confined to its own container with managed secrets; recommend it whenever teams can run Docker rather than host `stdio` processes.
2. **MCP Inspector (`>= 0.14.1`)** is the standard interactive developer debugger once upgraded past `CVE-2025-49596` (`< 0.14.1`), though its primary workflow still intentionally enables `stdio` server launches for local debugging.
3. **`mcp-vulnerabilities` (`BridgeDaemon`)** shows how a pure-Python loopback bridge can stay safe by default (`allow_stdio_spawn=False`), gate `stdio` behind explicit opt-ins, and suppress `/api/v1/auth/challenge` unless origins are pinned without wildcards—while honestly noting that `Origin`/`Host` headers do not stop a malicious *local* non-browser process on the same workstation.
4. **Snyk Agent Scan** and **Cisco MCP Scanner** solve a different layer (analyzing tool descriptions, prompts, and package risk), not browser-to-localhost HTTP bridge hardening.
