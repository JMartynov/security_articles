# Competitive Comparison — Article #30: Hardening JSON-RPC 2.0: Defending MCP Against ID Reflection Spoofing and Out-of-Order Handshakes

This file provides the verified competitive comparison table(s) tailored for **Article #30**.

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
| **2026-07-28 protocol (`server/discover`)** | ✅ `validate-protocol`, legacy fallback | ✅ `probe` / `resolver`, legacy fallback | ✅ with legacy fallback | (check) |
| Interactive exploration / tool calling | ➖ | ➖ | ➖ | ✅ |

✅ **Gap closed as of `2026-12-08`.** Both promoted tools now send `server/discover` (`2026-07-28`) first and fall back to `2025-11-25` / `2024-11-05` on `-32601` / `-32602` (`protocol_validator.py`, `detector.py`, `prober.py`, `runtime_sandbox.py`, `cli.py`; `probe/client.py`, `probe/network_scanner.py`, `fingerprints/resolver.py`). Cisco's `protocol` check remains read-only and comparable.

---
