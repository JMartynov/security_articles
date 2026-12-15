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

### Posted Reply (`id: 1814197`)

Thanks for taking the time to dig into this and for catching these gaps, Abdullah — both points are spot on.

We do cover top-level parameter descriptions today, while deeper nested fields and metadata (like nested properties, enums, defaults, and tool annotations) are not yet hashed into the drift check. You are also right that CI-time checks alone won't catch a remote server that responds differently per client or session — that needs verification at connect time as well.

Thank you again for flagging this. We are adding these gaps to our roadmap and plan to address them in the next release.

---

## Comment #2 — Abdullah Naseer (Follow-Up)

- **Comment ID:** `1814244`

### Original Comment

> Appreciate the straight answer, Ivan — "top-level covered, nested not yet" is exactly the kind of boundary users need stated plainly instead of discovering it in an incident.
>
> One design question for the next release: when you fold nested properties, enums, defaults and annotations into the drift check, will they go into description_hash (so a poisoned nested doc reads as instruction-surface drift) or into canonical_hash (so it reads as a schema change)? I'd argue description_hash — the shape didn't change, the instructions did — but it changes what teams see in the diff and how loudly CI should fail.
>
> And for connect-time verification: are you thinking the client re-checks against the same committed lockfile on every session, or a signed baseline the server presents? The first is simpler but breaks the moment a legitimate server updates between deploys.
>
> Which way are you leaning on the hash placement?

### Posted Reply

Big thank you for taking such a close look at this and pushing on the design details, Abdullah — your questions are spot on.

1. **Hash placement (`canonicalizer_version: "2.0.0"`):** I am leaning right with you toward **`description_hash`** for nested descriptions and behavioral hints, while keeping **`canonical_hash`** strictly for the structural schema shape (enums, defaults, types, nested object shapes). Keeping those separated means a poisoned nested doc or flipped hint always surfaces cleanly as instruction drift rather than a noisy schema error, and tagging the canonicalizer version keeps baseline migrations auditable.

2. **Connect-time source of truth:** Since most third-party hosted MCP servers don't publish signed manifests or Sigstore bundles today, I am making **client/org-pinned `tools/list` baselines + drift quarantine** (checked at connect time and re-verified mid-session) the universal baseline that works out of the box—using a two-level split (portable server contracts + OS/client-scoped bindings) so teams across macOS, Linux, Windows, and multiple IDEs can share baselines without path churn or name collisions, while supporting **optional publisher-signed attestations (like Sigstore)** where a server provides them.

Thanks again for the thoughtful feedback — it directly shaped how I am scoping the next release.

---

## Comment #3 — Qingfeng

- **Comment ID:** `1814319`
- **Timestamp:** `2026-10-20T20:30:15Z`

### Original Comment

> The two-hash split is the right plumbing, and the "top-level now, nested next" answer is the honest kind of boundary that makes the tool usable. Three things I would put ahead of the nested-field work, because they are properties of the hash function itself rather than of its coverage.
>
> 1. Test the canonicalizer for completeness, not just for the cases you thought of. A pair of hashes is only as good as the canonicalizer being sound: any change the model can distinguish must flip a hash, and any change it cannot distinguish must not. That is testable by differential fuzzing against a benign tool list — zero-width characters and bidi overrides inside a description (invisible in a PR review, perfectly visible to a tokenizer), NFC vs NFD forms of the same sentence, trailing whitespace, markdown that renders identically but tokenizes differently, JSON key order, homoglyphs. Run each mutation through extract_tool_signature and assert the description hash flips while the canonical one does not. Every mutation that survives review and does not flip is a live attack, and you find them before an attacker does.
>
> 2. The hashed bytes are not necessarily the bytes the model saw. If any client truncates a long description to fit context, the effective instruction surface is a prefix of what you hashed — and two servers can hash differently while rendering the same string, or hash identically while one client truncates into the poisoned tail. That is exactly the shape of "the same server behaves differently per client". A cheap guard: assert len(description) < min_truncation_of_supported_clients, fail the connection if it is not, and record the rendered fragment (not the declared field) in the connect-time receipt.
>
> 3. Where the baseline lives decides whether the gate is a gate. If the lockfile sits anywhere the agent can write, a poisoned description can be accepted by updating the baseline, and the drift check certifies the new state forever after. Two rules I would state in the docs: the baseline is stored outside the agent's writable tree, and a description-hash change is not a tolerance window but a human accept anchored to the diff string, because a hash mismatch alone is unauditable — the reviewer cannot see what they approved.
>
> And before any of that, an import-time lint on description text pays for itself: reject imperatives aimed at the model (IMPORTANT:, you must, do not tell the user), absolute paths, credentials-looking strings and URLs. A description is a promise, not a program, so false positives are cheap and the class of attack in your ~/.aws/credentials example dies at the door.
>
> One question on the roadmap: when nested annotations land in description_hash, does the drift gate then fire on a pure move — a sentence relocated from the top-level description into a parameter description with the text unchanged? Same instruction surface, different place in the JSON. I would want that to be green, and it is the case where folding everything into one bucket starts costing you false alarms.

### Posted Reply (`id: 1818819`)

Thank you for taking the time to look closely at this, Qingfeng — every one of these points is spot on.

I already have recursive nested-schema hashing, connect-time lockfile checks, and initial import-time linting in place, and your feedback gave me a clear checklist for the next hardening pass:

1. **Canonicalizer fuzzing:** Adding property-based fuzzing for zero-width/bidi/tag characters, Unicode normalization, Markdown equivalences, and homoglyphs so invisible tampering always flips the hash.
2. **Truncation guard:** Enforcing an upper length bound across supported clients (failing closed when exceeded) and recording the rendered fragment in the connect-time receipt.
3. **Outside-tree baselines & human-readable diffs:** Rejecting agent-writable workspace lockfiles in strict mode and anchoring drift approvals to the actual text diff rather than bare hashes.
4. **Stricter import-time lint:** Blocking generic paths, credential-like tokens, and model-directed imperatives at import/lock time.
5. **Pure moves:** Keeping the hash path-aware to catch slot-rebinding attacks, while detecting pure sentence relocations cleanly in the diff (with an opt-in flag if a team wants pure moves to stay green).

Thanks again for the thorough review — it directly shaped the next release.

