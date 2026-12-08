# Plan — Article #23: Deterministic Canonical Hashing: Proving an MCP Server Hasn't Been Tampered With

- **Article ID:** `#23`
- **Directory:** `mcp-fingerprints/23-proving-mcp-server-not-tampered/`
- **Target Audience:** `P3: Application Security (AppSec) Engineer` (Secondary: `P1: AI Platform / Agent Engineer`)
- **Target Length:** 1,300 words.
- **Companion Article:** Article #02
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Kind of People & Stack:** AppSec engineer owning PR gates and SAST/SCA across 20–200 repos, writing Python against `modelcontextprotocol/python-sdk` clients and TypeScript against `typescript-sdk`, with a schema snapshot checked into each repo and a CI job that already runs `npm audit` and Trivy.
- **Working Scenario:** An MCP server dependency bumped a patch version overnight, and the lockfile diff says nothing useful about whether the tool contract — names, descriptions, input schemas — actually changed.
- **Active Task / Goal:** Prove, mechanically, that the server the agent loads today is byte-for-byte the same contract that was reviewed last month.
- **Current Workflow & Day-to-Day Progress:** Read the release notes, diff the README tool list, eyeball the `inputSchema` in the inspector, and approve. It works until descriptions get reworded or key ordering shifts and the review becomes guesswork.
- **Pain Points & Core Blind Spot:** Naive `hashlib.sha256(json.dumps(schema))` is unstable across key ordering, whitespace, and Unicode normalization, so the baseline either cries wolf on every release or gets quietly disabled — and a silent description change is precisely the rug-pull shape.
- **How This Article Resolves It:** Writes a canonicalizer (~40 lines of Python) with published test vectors, pins the resulting hash in the repo, verifies it at agent startup, and shows how to handle legitimate updates — with a sidebar on using ready-made catalog hashes when a public baseline already exists.
- **Concrete Before → After:**
  - **Before:** Manual README diffs and a hash that flips on cosmetic changes, so nobody trusts the check.
  - **After:** A canonical hash with test vectors that fails cleanly on real contract changes and is verified in CI and at startup.

---

## 1. Core Idea & Value for Readers

The hands-on companion to #02: a step-by-step implementation with test vectors in Python and TypeScript.

## 2. Opening Hook

> "Here are 40 lines of Python that tell you if your MCP server changed overnight."

## 3. Section-by-Section Outline

1. Write the canonicalizer
2. test vectors
3. pin a hash
4. verify at startup
5. handle legitimate updates.

## 4. Soft Tool Tie-In (SNIPPET + SIDEBAR)

- **Format:** `SNIPPET + SIDEBAR`
- **Angle:** "Or use the ready-made catalog hashes, so you don't have to compute your own baseline."
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - python-sdk, typescript-sdk.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
