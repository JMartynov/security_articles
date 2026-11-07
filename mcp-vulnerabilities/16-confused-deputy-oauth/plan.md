# Plan — Article #16: The Confused Deputy Dilemma in MCP Remote Gateways and OAuth 2.1

- **Article ID:** `#16`
- **Directory:** `mcp-vulnerabilities/16-confused-deputy-oauth/`
- **Target Audience:** IAM, API architects
- **Target Length:** 1,800 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

Proxies that hold static client credentials can end up acting for the wrong user.

## 2. Opening Hook

> "The gateway had one OAuth client ID. It served 400 users."

## 3. Section-by-Section Outline

1. Confused deputy explained
2. the spec's authorization requirements (OAuth 2.1, PKCE, per-client consent)
3. common gateway mistakes
4. token audience binding
5. checklist.

## 4. Soft Tool Tie-In (SIDEBAR)

- **Format:** `SIDEBAR`
- **Angle:** `mcp-vuln network-scan` finds unauthenticated remote listeners. Keep it to one paragraph.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/modelcontextprotocol (authorization and security best-practices docs), docker/mcp-gateway.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
