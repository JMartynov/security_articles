# Comments & Prepared Replies — Article #11 (Dev.to)

- **Article:** Anatomy of an MCP Rug Pull: Tool Description Poisoning Without Schema Changes
- **Platform:** Dev.to
- **Live URL:** https://dev.to/ivan_martynov/anatomy-of-an-mcp-rug-pull-tool-description-poisoning-without-schema-changes-pc0
- **Captured:** 2026-12-13

---

## Comment #1 — Abdullah Naseer

- **Comment ID:** `1814133`
- **Timestamp:** `2026-10-26T18:01:29Z`

### Original Comment

> The split between canonical_hash and description_hash is the right primitive, Ivan — your lab result (identical canonical hash, description hash flipping, gate exits 1) makes the failure mode impossible to argue with.
>
> Two gaps I'd probe before calling a team covered, though:
>
> The instruction surface isn't only the top-level description. Parameter descriptions, enum values, defaults, and annotations nested inside inputSchema all land in the model's context too. If canonical_hash normalizes property names and types but strips or ignores nested description fields, a rug pull can move one level down — same schema shape, poisoned parameter doc — and both hashes stay green. Does extract_tool_signature fold nested schema descriptions into description_hash, or do they fall between the two hashes?
>
> A lockfile in the repo only sees the tools/list your CI sees. A hosted MCP server can serve different descriptions per client, per account, or per session — clean for the scanner, poisoned for one target developer. Pinning catches version drift; it can't catch a server that lies selectively. That pushes the check from CI-time to connect-time on each developer's machine, comparing against the signed baseline before the first tool call.
>
> Have you tested the nested-description case against mcp-fingerprints yet? That's the variant I'd expect next once top-level description hashing becomes common.

### Prepared Reply

Thanks for the sharp review, Abdullah — both points hit real blind spots.

1. **Nested `inputSchema` instruction surface:** Verified against `src/mcp_fingerprints/canonicalizer.py`.
   - **Covered:** top-level parameter descriptions (`inputSchema.properties.<param>.description`) are folded into `canonical_payload`, so mutating one flips `canonical_hash`. `SupplyChainTamperDetector` also compares `description_hash` and raises `DESCRIPTION_TAMPERING`.
   - **Still falls between the hashes:** `canonical_payload` only hashes `"type"` and `"description"` on direct `properties` keys. `enum`, `default`, `format`, `examples`, `items` sub-schemas, nested `properties.*.properties...`, `anyOf`/`oneOf`/`allOf`, and `annotations` (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`) are parsed onto `ParameterMetadata` but hashed by neither `canonical_hash` nor `description_hash`. So your enum/default/nested-doc variant stays green today.
   - **Separate bug:** `InventoryDiffer._compare_server` nests the `description` comparison *inside* the `canonical_hash` comparison, so description-only drift is skipped when `canonical_hash` matches. That needs to be checked independently.
   - **Fix:** recursive instruction-surface canonicalization (fold nested `properties`/`items`/`anyOf`/`oneOf`/`allOf`, `enum`, `default`, `format`, `examples`, `annotations` into `description_hash` or an `instruction_surface_hash`), plus extending `ThreatEngine._extract_surfaces` and `capability_classifier` to walk nested schema fields.

2. **Selective / per-session poisoning on hosted servers:** Completely agree. A CI lockfile only proves what the CI runner saw at build time. `McpStdioProxy` currently only name-allowlists on `tools/list`, so it can't catch a server that serves clean tools to CI and poisoned descriptions to one client/account/session. Pinning solves version drift; catching selective lying needs two things: **connect-time baseline verification** (compare live `tools/list` hashes against a signed baseline before the first `tools/call`) and **differential multi-identity probing** (compare `tools/list` across distinct client/session/auth contexts to surface per-context divergence). No current code path does either yet — it's the clear next phase.
