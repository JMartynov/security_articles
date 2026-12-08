# Plan — Article #16: The Confused Deputy Dilemma in MCP Remote Gateways and OAuth 2.1

- **Article ID:** `#16`
- **Directory:** `mcp-vulnerabilities/16-confused-deputy-oauth/`
- **Target Audience:** `P9: Cloud / AI Gateway Infrastructure Engineer` (Primary), `P3: Application Security (AppSec) Engineer` (Secondary)
- **Target Length:** 1,800 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P9: Cloud / AI Gateway Infrastructure Engineer` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Kind of People & Stack:** SRE/infra engineer running a shared internal MCP gateway for remote HTTP/SSE servers, owning Kubernetes ingress, OAuth 2.1 authorization-server config, PKCE, and per-client consent.
- **Working Scenario:** The gateway was wired once with a single static OAuth client ID and shared secret; hundreds of users now flow through it and the upstream MCP server cannot tell who is actually calling.
- **Active Task / Goal:** Make each tool call attributable to a specific user and audience without breaking existing clients or re-platforming the gateway.
- **Current Workflow & Day-to-Day Progress:** The gateway terminates auth, then re-issues a broad token upstream; logs name the gateway, not the end user, and audit requests stall on "who did this?".
- **Pain Points & Core Blind Spot:** Confused deputy — the gateway holds credentials for many users and can act for the wrong one; missing token audience binding and per-client consent mean consent granted by user A can be exercised for user B.
- **How This Article Resolves It:** Walks the OAuth 2.1/PKCE requirements, per-client consent, and audience-bound tokens, with `mcp-vuln network-scan` to find unauthenticated remote listeners before they inherit a shared credential.
- **Concrete Before → After:**
  - **Before:** One client ID for 400 users, and an incident review cannot attribute a tool call to a user.
  - **After:** Tokens bound to audience and user, per-client consent enforced, and no unauthenticated listener reachable from the gateway.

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
