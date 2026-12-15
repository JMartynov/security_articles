# Article #38 Plan — Slot-Rebinding Attacks in MCP: Detecting `PURE_RELOCATION` and Governing Schema Refactors (`--allow-pure-moves`)

- **Status:** Planned (Not Done / Not Published)
- **Target Platform:** Substack
- **Gated On:** `mcp-fingerprints` Task 108 & `mcp-vulnerabilities` Task 173
- **Origin:** 5-round Gemini selection over Qingfeng (`#1814319`) hardening changes

## Scope
Path-aware `description_hash` + path-agnostic `instruction_content_hash`, `PURE_RELOCATION` (`src_path -> dst_path`) in `InventoryDiffer`, fail-closed `DESCRIPTION_TAMPERING` by default, and `--allow-pure-moves` (`PURE_RELOCATION_ALLOWED`).

## Lab Demo Outline (Ephemeral Lima VM)
Relocate a parameter constraint from `url` to an optional `debug_note` field without changing text; run `verify_tools_against_lockfile` to show `description_hash` failing closed (`DESCRIPTION_TAMPERING`) while `InventoryDiffer` reports `PURE_RELOCATION`, then re-run with `--allow-pure-moves` (`PURE_RELOCATION_ALLOWED`).
