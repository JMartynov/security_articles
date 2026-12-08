# Plan — Article #30: Hardening JSON-RPC 2.0: Defending MCP Against ID Reflection Spoofing and Out-of-Order Handshakes

- **Article ID:** `#30`
- **Directory:** `mcp-vulnerabilities/30-hardening-jsonrpc-handshake/`
- **Target Audience:** `P8: Open-Source MCP Server Maintainer` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Target Length:** 1,400 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P8: Open-Source MCP Server Maintainer` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Kind of People & Stack:** An OSS author shipping an MCP server over stdio and HTTP, supporting lifecycle versions `2026-07-28` (`server/discover`), `2025-11-25`, and legacy `2024-11-05`. Their test suite drives the server through the spec's lifecycle with a hand-rolled client; the platform engineer who embeds the client on the other side is who files the finding.
- **Working Scenario:** The hybrid path is only half tested. The server answers `server/discover` fine, but on a `-32601` fallback to legacy `initialize` it accepts a request #7 answered with the payload for #3 — an ID-desync / out-of-order handshake bug their own tests never exercised.
- **Active Task / Goal:** Make the server and its example client strict about JSON-RPC identity and lifecycle ordering across the `server/discover` → legacy `initialize` downgrade, so the next review passes without a back-and-forth.
- **Current Workflow & Day-to-Day Progress:** Handshakes are exercised manually in the inspector, edge cases are added as one-off tests after a bug report, and version negotiation is coded as "send `server/discover`, fall back to `initialize`, hope for the best" with no downgrade matrix.
- **Pain Points & Core Blind Spot:** There is no conformance suite, so the protocol surface is only as tested as the last reported bug. The downgrade path and per-version ID correlation are the least covered, and reviewers discover the gaps — each finding delays a release by a review cycle.
- **How This Article Resolves It:** Lays out the JSON-RPC rules (id echo, error codes), the MCP lifecycle ordering including `server/discover` (`2026-07-28`) with fallback to `2025-11-25` / `2024-11-05` on `-32601` / `-32602`, the ID-desync attacks loose clients enable on that downgrade, and a conformance test suite — runnable as `mcp-fingerprints validate-protocol "<cmd>"`, which negotiates `server/discover` first and reports which lifecycle version the server actually supports.
- **Concrete Before → After:**
  - **Before:** ID-desync and out-of-order handshakes are accepted on both the `2026-07-28` path and the legacy `initialize` fallback; gaps are found by a downstream reviewer, costing a release cycle.
  - **After:** A conformance suite runs in CI and `validate-protocol` is green across all three lifecycle versions, including the downgrade, so protocol findings stop arriving from downstream reviewers.

---

## 1. Core Idea & Value for Readers

Protocol-level strictness as a security control.

## 2. Opening Hook

> "The server answered request #7 with the response for #3. The client accepted it."

It only happened on the legacy `initialize` fallback. The `server/discover` path was clean.

## 3. Section-by-Section Outline

1. JSON-RPC rules
2. MCP lifecycle ordering, including MCP 2.0 `server/discover` (`2026-07-28`), `2025-11-25`, and legacy `2024-11-05`
3. the hybrid downgrade: `server/discover` → legacy `initialize` and where ID-desync creeps in
4. attacks enabled by loose clients
5. a conformance test suite.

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
