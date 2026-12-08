# Plan — Article #03: Tri-Layer Matching: Identifying Unknown MCP Endpoints When SemVer Fails

- **Article ID:** `#03`
- **Directory:** `mcp-fingerprints/03-tri-layer-matching/`
- **Target Audience:** `P6: SecOps / SOC & Incident Responder` *(Secondary: `P7: Offensive Security / AI Red Teamer`)* — detection engineers
- **Target Length:** 2,000 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P6: SecOps / SOC & Incident Responder` *(Secondary: `P7: Offensive Security / AI Red Teamer`)*
- **Kind of People & Stack:** Threat hunters and detection engineers triaging an unknown MCP endpoint with the fingerprint catalog, `mcp-fingerprints match`, and `probe --format long`; red teamers use the same tooling to fingerprint bait-and-switch servers.
- **Working Scenario:** An endpoint surfaces mid-investigation, its version string means nothing, and its exact hash matches nothing in the catalog.
- **Active Task / Goal:** Attribute the server — vendored build, fork, or renamed package — fast enough to scope blast radius before the incident call ends.
- **Current Workflow & Day-to-Day Progress:** Exact-hash lookup is the only path today and it fails the moment a fork changes one property value; the analyst hands back "unknown binary" and the hunt stalls.
- **Pain Points & Core Blind Spot:** SemVer and exact hashes both break on trivial forks, leaving no attribution path and no defensible way to say "this is version X of server Y".
- **How This Article Resolves It:** L1 exact O(1) lookup, L2 Jaccard similarity over properties/required fields/types (0.4/0.3/0.3), and L3 capability vectors (0.7 topology / 0.3 prompts+resources) with 0.65 as the working threshold; the lab runs `mcp-fingerprints match` and `probe --format long` against a lightly modified fork, where 0.83 similarity correctly identifies a fork of the Postgres server.
- **Concrete Before → After:**
  - **Before:** A hash matching nothing in the catalog is a dead end — the server stays unattributed and blast radius stays unknown.
  - **After:** A 0.83 similarity score ties the fork to its upstream, giving the SOC a starting version and the red team a repeatable way to fingerprint bait-and-switch servers.

---

## 1. Core Idea & Value for Readers

Exact hashes break on tiny changes. How do you still attribute a server you don't recognize?

## 2. Opening Hook

> "The hash didn't match anything in the catalog. 0.83 similarity said it was a fork of the Postgres server."

## 3. Section-by-Section Outline

1. L1 exact O(1) lookup
2. L2 Jaccard over properties, required fields, and types (0.4/0.3/0.3)
3. L3 capability vector (0.7 topology / 0.3 prompts+resources)
4. choosing a threshold (0.65)
5. failure modes and false positives.

## 4. Soft Tool Tie-In (LAB)

- **Format:** `LAB`
- **Angle:** `mcp-fingerprints match` / `probe --format long` on a lightly modified fork of a reference server.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/servers (example targets), mark3labs/mcp-go.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
