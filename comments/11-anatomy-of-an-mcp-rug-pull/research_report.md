# Deep Code-Analysis Research Report: MCP Rug Pull Instruction-Surface & Connect-Time Gaps

## Executive Summary

Abdullah Naseer raised two gaps that a `canonical_hash` / `description_hash` split alone does not close. Both are real, and the current `mcp-fingerprints` + `mcp-vulnerabilities` code confirms them.

1. **The instruction surface is broader than what either hash covers.** Top-level parameter descriptions (`inputSchema.properties[k].description`) *are* folded into `canonical_hash` via `extract_tool_signature`, so a poisoned top-level parameter doc does flip a hash. But `enum`, `default`, `format`, `examples`, `items` sub-schemas, deeply nested `properties.*.properties...`, `anyOf`/`oneOf`/`allOf`, and `annotations` (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`) are omitted from both hashes — even though `ParameterMetadata` parses some of them. A rug pull can therefore hide an instruction one level down and stay green.

2. **A repo lockfile cannot catch selective poisoning.** Neither `mcp-fingerprints` nor `mcp-vulnerabilities` performs differential multi-identity probing or connect-time `description_hash` verification against a signed baseline before the first tool call. `McpStdioProxy` only checks `tool["name"]` allowlisting on `tools/list`.

The honest answer to Abdullah: the split primitive is correct, but the current implementation leaves the nested instruction surface and connect-time verification as open work. Below is the code evidence and a phased remediation roadmap.

---

## Finding 1: Nested `inputSchema` & Metadata Gaps (What Is Covered vs. What Falls Between the Hashes)

### `mcp-fingerprints/src/mcp_fingerprints/canonicalizer.py:117-136`

`extract_tool_signature` builds `canonical_payload` from:
- `name`
- `inputSchema.type`
- for each direct key `k` in `properties`: `properties[k].type` and `properties[k].description`
- `required`
- `outputSchema`

**Consequence:** top-level parameter descriptions **are covered by `canonical_hash`**. Mutating `inputSchema.properties.<param>.description` flips `canonical_hash`.

### What falls between `canonical_hash` and `description_hash`

The following fields are parsed onto `ParameterMetadata` but are **not** included in either hash:
- `enum`
- `default`
- `format`
- `examples`
- `items` sub-schemas
- deeply nested `properties.*.properties...`
- `anyOf` / `oneOf` / `allOf`
- `annotations` (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`)

A payload that changes only these fields keeps both `canonical_hash` and `description_hash` unchanged.

### Downstream detection surfaces

- `mcp-vulnerabilities/src/mcp_vulnerabilities/analyzers/threat_engine.py:104-138` (`ThreatEngine._extract_surfaces`) and `capability_classifier.py:93-106` only scan top-level `tool.description`, direct `properties[k].description`, `prompts`, and `resources`. They miss nested `properties`, `enum`, `default`, `items`, `anyOf`/`oneOf`, and `annotations`.
- `mcp-fingerprints/src/mcp_fingerprints/snapshot_diff.py:175-178` (`InventoryDiffer._compare_server`) nests `t_old.description != t_new.description` **inside** `t_old.canonical_hash != t_new.canonical_hash`, so **description-only drift is skipped** when `canonical_hash` matches — exactly the case a poisoned top-level `tool.description` produces.
- `mcp-vulnerabilities/src/mcp_vulnerabilities/audit/tamper_detector.py:106-259` (`SupplyChainTamperDetector.verify_server_integrity`) **does** compare `description_hash` and reports `DESCRIPTION_TAMPERING`, which partially compensates for the `InventoryDiffer` nesting bug — but it still relies on the same incomplete `description_hash` and therefore misses `enum`/`default`/nested `properties`/`annotations`.

---

## Finding 2: CI-Time Lockfile vs. Connect-Time Selective Poisoning

- `mcp-fingerprints` does **not** perform differential multi-identity probing or connect-time `description_hash` verification against a signed baseline (`prober.py:171-203, 390-423`, `matcher.py:73-206`).
- `mcp-vulnerabilities` does **not** either (`probe/client.py`, `network_scanner.py`, `proxy/policy.py`).
- `McpStdioProxy` (`proxy/policy.py:83-102`) only checks `tool["name"]` against an allowlist on `tools/list`; it never verifies description/hash/baseline at connect time.

**Consequence:** a hosted server that serves clean `tools/list` to CI and poisoned descriptions to a specific client/account/session stays invisible to a repo lockfile. Pinning catches version drift; it cannot catch a server that lies selectively.

---

## Actionable Remediation Roadmap

### Phase 1 — Recursive instruction-surface canonicalization

- Fold the full recursive instruction surface into `description_hash` (or a dedicated `instruction_surface_hash`):
  - nested `properties` / `items` / `anyOf` / `oneOf` / `allOf`
  - `enum`, `default`, `format`, `examples`
  - `annotations` (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`)
- Fix `InventoryDiffer._compare_server` (`snapshot_diff.py:175-178`) so `description_hash` is checked **independently** of `canonical_hash` (description-only drift must not be skipped).
- Extend `ThreatEngine._extract_surfaces` (`threat_engine.py:104-138`) and `capability_classifier.py:93-106` to walk nested schema fields.

### Phase 2 — Connect-time baseline verification

- In `McpStdioProxy` (`proxy/policy.py`) and `probe/client.py`, verify the live `tools/list` hashes against a signed lockfile/baseline **before** allowing the first `tools/call`.
- Reject or warn on any description/hash mismatch against the signed baseline.

### Phase 3 — Differential multi-identity probing

- In `prober.py` (`mcp-fingerprints`) and `network_scanner.py` (`mcp-vulnerabilities`), compare `tools/list` responses across distinct client/session/auth contexts.
- Divergence between contexts is a strong signal of selective/per-session poisoning that neither CI pinning nor a single-context connect-time check can detect.
