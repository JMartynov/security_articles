# Article #35 Plan — Per-Client Truncation Matrices: Defending Multi-IDE Teams Against Differential Context Clipping in MCP

- **Status:** Planned (Not Done / Not Published)
- **Target Platform:** Dev.to
- **Gated On:** `mcp-fingerprints` Task 108 & `mcp-vulnerabilities` Task 173
- **Origin:** 5-round Gemini selection over Qingfeng (`#1814319`) hardening changes

## Scope
`CLIENT_TRUNCATION_LIMITS` per client profile (`cursor`, `claude_desktop`, `generic`), `max_description_length=2048` / `total_max_chars=4096`, fail-closed `TRUNCATION_BOUND_EXCEEDED` (`connection_successful=False`), and `rendered_fragments` receipts.

## Lab Demo Outline (Ephemeral Lima VM)
Probe an MCP server exposing a 6,000-character tool description against `claude_desktop`, `cursor`, and `generic` profiles in `CLIENT_TRUNCATION_LIMITS` to demonstrate differential clipping, then show the proxy failing closed with `TRUNCATION_BOUND_EXCEEDED` and emitting `rendered_fragments` in `ProbeReport` / `AuditEvent`.
