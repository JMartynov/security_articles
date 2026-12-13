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

### Posted Reply

Thanks for taking the time to dig into this and for catching these gaps, Abdullah — both points are spot on.

We do cover top-level parameter descriptions today, while deeper nested fields and metadata (like nested properties, enums, defaults, and tool annotations) are not yet hashed into the drift check. You are also right that CI-time checks alone won't catch a remote server that responds differently per client or session — that needs verification at connect time as well.

Thank you again for flagging this. We are adding these gaps to our roadmap and plan to address them in the next release.
