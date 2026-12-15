# Article #34 Plan — Dual-Hash Spoof Detection: Pairing `description_hash` with UTS #39 `skeleton_hash` in MCP Security

- **Status:** Planned (Not Done / Not Published)
- **Target Platform:** Substack (cross-post Dev.to)
- **Gated On:** `mcp-fingerprints` Task 108 & `mcp-vulnerabilities` Task 173
- **Origin:** 5-round Gemini selection over Qingfeng (`#1814319`) hardening changes

## Scope
Stealth-preserving `description_hash` (Unicode Tags `U+E0000..U+E007F`, Bidi, zero-width), CommonMark canonicalization, UTS #39 `skeleton_hash`, and `hypothesis` + `tiktoken` differential oracle.

## Lab Demo Outline (Ephemeral Lima VM)
Run a local CLI check comparing an original MCP tool description against a confusable/homoglyph-spoofed variant and a stealth-character variant to show `description_hash` catching exact mutations while `skeleton_hash` flags UTS #39 confusable spoofing, followed by a `hypothesis` + `tiktoken` property test run.
