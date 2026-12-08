# Plan — Article #30: Hardening JSON-RPC 2.0: Defending MCP Against ID Reflection Spoofing and Out-of-Order Handshakes

- **Article ID:** `#30`
- **Directory:** `mcp-vulnerabilities/30-hardening-jsonrpc-handshake/`
- **Target Audience:** AppSec, SDK authors
- **Target Length:** 1,400 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

Protocol-level strictness as a security control.

## 2. Opening Hook

> "The server answered request #7 with the response for #3. The client accepted it."

## 3. Section-by-Section Outline

1. JSON-RPC rules
2. MCP lifecycle ordering, including MCP 2.0 `server/discover` (`2026-07-28`), `2025-11-25`, and legacy `2024-11-05`
3. attacks enabled by loose clients
4. a conformance test suite.

## 4. Soft Tool Tie-In (LAB)

- **Format:** `LAB`
- **Angle:** Run `mcp-fingerprints validate-protocol "<cmd>"` against servers; as of `2026-12-08` it negotiates `server/discover` (`2026-07-28`) first and falls back to `2025-11-25` / `2024-11-05` on `-32601` / `-32602`. On the client side, `mcp-vuln` `probe/client.py`, `probe/network_scanner.py`, and `fingerprints/resolver.py` send `MCP-Protocol-Version: 2026-07-28` / `server/discover` first, falling back to `initialize` (`2024-11-05`).
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/modelcontextprotocol (lifecycle), modelcontextprotocol/inspector.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
