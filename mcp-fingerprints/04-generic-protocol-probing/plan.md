# Plan — Article #04: Generic Protocol Probing: Detecting Undocumented MCP Endpoints Over STDIO, `2026-07-28` Streamable HTTP, and Legacy SSE

- **Article ID:** `#04`
- **Directory:** `mcp-fingerprints/04-generic-protocol-probing/`
- **Target Audience:** `P7: Offensive Security / AI Red Teamer` *(Secondary: `P6: SecOps / SOC & Incident Responder`)* — pentesters
- **Target Length:** 1,500 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P7: Offensive Security / AI Red Teamer` *(Secondary: `P6: SecOps / SOC & Incident Responder`)*
- **Kind of People & Stack:** Pentesters and red teamers handed a binary, a Docker image, or an open port with no documentation, working with `detect --format {json,text}`, `ProbeReport.protocol_version`, and `mcp-vuln network-scan`; SOC analysts reuse the same handshake output for discovery across STDIO binaries, `2026-07-28` Streamable HTTP endpoints (routing on `Mcp-Method` / `Mcp-Name`), and legacy SSE URLs.
- **Working Scenario:** A Docker image and an open port are both in scope, with no docs and no labels. Before anything else you need to know whether each speaks MCP, over which transport (STDIO, `2026-07-28` Streamable HTTP, or legacy SSE), and which protocol version it will negotiate.
- **Active Task / Goal:** Get a scriptable yes/no plus transport for each target, safely and without side effects, then repeat it across a subnet.
- **Current Workflow & Day-to-Day Progress:** Interactive debugging (MCP Inspector) answers the question one target at a time and leaves no machine-readable record; manual probing does not scale to a range.
- **Pain Points & Core Blind Spot:** Undocumented endpoints, three transports, and protocol-version variance (`server/discover` on `2026-07-28`, `initialize` on `2025-11-25` / `2024-11-05`) mean a probe either fails, mis-routes a Streamable HTTP request sent without `Mcp-Method` / `Mcp-Name` headers, or — worse — steps past the handshake and mutates state.
- **How This Article Resolves It:** The MCP 2.0 `server/discover` handshake with automatic fallback to `initialize`, `notifications/initialized`, `Mcp-Method` / `Mcp-Name` routing for `2026-07-28` Streamable HTTP, a legacy SSE fallback, and both negotiated version and negotiated transport reported via `ProbeReport.protocol_version` from `detect --format {json,text}`; probing stops before `tools/call`, authorization rules are stated, and the COMPARE section frames MCP Inspector vs `mcp-fingerprints detect` vs `mcp-vuln network-scan`.
- **Concrete Before → After:**
  - **Before:** Manual, interactive probing of one target at a time, no consistent handling of STDIO vs Streamable HTTP vs legacy SSE, and no safe stop point.
  - **After:** A scriptable yes/no with negotiated transport and protocol version per target, plus subnet-wide discovery — with side effects avoided by design.

---

## 1. Core Idea & Value for Readers

Given a binary, a container, or a port, does it speak MCP?

## 2. Opening Hook

> A Docker image with no docs and no labels. One handshake answers the question.

## 3. Section-by-Section Outline

1. The handshake: MCP 2.0 `server/discover` (`2026-07-28`), with automatic fallback to `2025-11-25` / `2024-11-05` `initialize`
2. `initialize` response and `notifications/initialized`
3. reporting the negotiated version via `ProbeReport.protocol_version` and `detect --format {json,text}`
4. transport probing: STDIO, `2026-07-28` Streamable HTTP (`Mcp-Method` / `Mcp-Name` headers, `server/discover`), and legacy SSE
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
