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

1. **Nested `inputSchema` instruction surface:** I checked `extract_tool_signature` in `src/mcp_fingerprints/canonicalizer.py` directly:
   - **Top-level parameter `description`s** (`inputSchema.properties.<param>.description`) **are** included in `canonical_payload`, so mutating a top-level parameter description flips `canonical_hash`.
   - **What still falls between the two hashes today:** `canonical_payload` currently only hashes `"type"` and `"description"` on direct `properties` keys. It omits `enum` values, `default` values, `annotations` (`readOnlyHint`, `destructiveHint`, etc.), and deeply nested object/array sub-property descriptions (`properties.<param>.properties...` / `items`), even though those fields are parsed onto `ParameterMetadata`.
   - So your exact variant — hiding an injected instruction inside an `enum`, `default`, or nested sub-property description — **would** leave both `canonical_hash` and `description_hash` unchanged right now. Folding the full recursive instruction surface (nested descriptions, `enum`, `default`, and `annotations`) into `description_hash` or a dedicated instruction-surface digest is the clear next fix.

2. **Selective / per-session poisoning on hosted servers:** Completely agree. A CI lockfile only proves what the CI runner saw at build time; a remote server that discriminates by client, account, or session can stay clean for CI and poison a single developer's IDE. Pinning solves version drift, while catching selective lying requires **connect-time verification** on the developer's client comparing the live `tools/list` hashes against the signed baseline before the first tool call.
