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
| **2026-07-28 protocol (`server/discover`)** | ⚠️ ➖ hard-codes `2024-11-05` | ⚠️ ➖ hard-codes `2024-11-05` | ✅ with legacy fallback | (check) |
| Interactive exploration / tool calling | ➖ | ➖ | ➖ | ✅ |

⚠️ **Gap to fix before publishing #04 / #30.** Both promoted tools initialize with `protocolVersion: "2024-11-05"` (`prober.py`, `detector.py`, `mcp-vuln src`). Cisco's README documents negotiating the current `2026-07-28` version via `server/discover`. Either add support first, or state the limitation in the article.

---
