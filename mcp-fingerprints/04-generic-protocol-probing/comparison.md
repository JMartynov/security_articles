# Competitive Comparison — Article #04: Generic Protocol Probing: Detecting Undocumented MCP Endpoints Over STDIO and SSE

This file provides the verified competitive comparison table(s) tailored for **Article #04**.

- **Promoted Repos (only these two):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **Verification Basis:** Public READMEs as of `2026-12-08`. Re-verify before publication per [`AGENT.md`](../../AGENT.md).
- **Legend:** ✅ documented · 🟡 partial / different approach · ➖ not documented in README · ⚠️ caveat

---

## 6. Protocol Probing & Conformance

**Use in:** #04, #30 · **Story:** "is it MCP, and does it follow the rules?"

| Capability | mcp-fingerprints | mcp-vuln | Cisco MCP Scanner | MCP Inspector |
|---|:---:|:---:|:---:|:---:|
| Yes/no "is this MCP?" for a command or URL | ✅ `detect` | ✅ `probe`, `identify` | 🟡 | 🟡 manual |
| JSON-RPC 2.0 + handshake-order validation | ✅ `validate-protocol` | 🟡 `lint --compliance` | ✅ `protocol` (read-only) | ➖ |
| stdio + HTTP/SSE | ✅ | ✅ | ✅ | ✅ |
| **2026-07-28 protocol (`server/discover`)** | ✅ `server/discover` with `2025-11-25` / `2024-11-05` fallback | ✅ `server/discover` with `2025-11-25` / `2024-11-05` fallback | ✅ with legacy fallback | (check) |
| Interactive exploration / tool calling | ➖ | ➖ | ➖ | ✅ |

✅ **Verified as of `2026-12-08`.** Both promoted tools now send `server/discover` (`2026-07-28`) first and fall back automatically to `2025-11-25` and legacy `2024-11-05` on `-32601` / `-32602`: `protocol_validator.py`, `detector.py`, `prober.py`, `runtime_sandbox.py`, and `cli.py` (`validate-protocol`) in `mcp-fingerprints` (`84cd4512`, `1c3045ed`); `probe/client.py`, `probe/network_scanner.py`, and `fingerprints/resolver.py` in `mcp-vulnerabilities` (`a72afa6`, `c083e20`).

---
