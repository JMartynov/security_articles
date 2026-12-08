# Plan — Article #04: Generic Protocol Probing: Detecting Undocumented MCP Endpoints Over STDIO and SSE

- **Article ID:** `#04`
- **Directory:** `mcp-fingerprints/04-generic-protocol-probing/`
- **Target Audience:** Pentesters
- **Target Length:** 1,500 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

Given a binary, a container, or a port, does it speak MCP?

## 2. Opening Hook

> A Docker image with no docs and no labels. One handshake answers the question.

## 3. Section-by-Section Outline

1. The handshake: MCP 2.0 `server/discover` (`2026-07-28`), with automatic fallback to `2025-11-25` / `2024-11-05` `initialize`
2. `initialize` response and `notifications/initialized`
3. reporting the negotiated version via `ProbeReport.protocol_version` and `detect --format {json,text}`
4. stdio vs HTTP/SSE probing
5. probing without side effects (stop before `tools/call`)
6. ethics and authorization
7. how detection relates to fingerprinting.

## 4. Soft Tool Tie-In (COMPARE)

- **Format:** `COMPARE`
- **Angle:** MCP Inspector (interactive debugging) vs `mcp-fingerprints detect` (scriptable yes/no plus transport). Also mention `mcp-vuln network-scan` for discovery across a subnet.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/modelcontextprotocol (lifecycle spec), modelcontextprotocol/inspector.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
