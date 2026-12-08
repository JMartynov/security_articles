# Plan — Article #02: Deterministic Tool Hashing: Preventing Order-Dependence Flaws in Agent Schema Verification

- **Article ID:** `#02`
- **Directory:** `mcp-fingerprints/02-deterministic-tool-hashing/`
- **Target Audience:** `P1: AI Platform / Agent Engineer` *(Secondary: `P3: Application Security (AppSec) Engineer`)* — AI engineers, architects
- **Target Length:** 1,500 words.
- **Companion Article:** Article #23
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1: AI Platform / Agent Engineer` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Kind of People & Stack:** Senior/Staff engineers building internal agent frameworks (LangGraph, PydanticAI, custom MCP clients/registries) against the Python and TypeScript SDKs, living inside `canonicalizer.py` and the schema-verification step of their pipeline.
- **Working Scenario:** Two identical servers — one built on the Python SDK, one on the TypeScript SDK — emit tool lists in different key order and tool order, so your verification step flags drift on every restart.
- **Active Task / Goal:** Ship deterministic schema verification that produces the same hash for the same logical toolset regardless of runtime, key order, whitespace, or tool order.
- **Current Workflow & Day-to-Day Progress:** The naive `sha256(json.dumps(tools))` shortcut works locally, then breaks across runtimes; engineers chase false drift alarms by hand instead of fixing the canonicalization.
- **Pain Points & Core Blind Spot:** Order-dependence flaws make the hash unstable — key order, whitespace, and tool order all differ between SDKs — so the agent loads tools it shouldn't and AppSec's drift gate either cries wolf or misses real changes.
- **How This Article Resolves It:** Canonicalization rules (sort keys, required fields, types; strip whitespace), a toolset hash defined as sorted per-tool hashes joined, the deliberate decision to keep `description_hash` separate, and test vectors; `canonicalizer.py` is the reference implementation with invariant tests AppSec can re-run.
- **Concrete Before → After:**
  - **Before:** Flaky hashes across Python and TypeScript; false drift alarms fire while real schema changes slip through the gate.
  - **After:** Reproducible hashes pinned by test vectors, so the platform team and the AppSec reviewer reason over the same stable digest.

---

## 1. Core Idea & Value for Readers

Naive `sha256(json.dumps(tools))` breaks across runtimes because key order, whitespace, and tool order all differ.

## 2. Opening Hook

> Two identical servers, one in Python and one in TypeScript, produce two different hashes. Shown live.

## 3. Section-by-Section Outline

1. Demo of the flaw
2. canonicalization rules (sort keys, required fields, types; strip whitespace)
3. toolset hash = sorted per-tool hashes joined
4. the tradeoff: why `description_hash` is kept separate
5. test vectors.

## 4. Soft Tool Tie-In (SNIPPET)

- **Format:** `SNIPPET`
- **Angle:** Use `canonicalizer.py` as the reference implementation and link to its invariant tests.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - python-sdk, typescript-sdk; RFC 8785 (JCS) as prior art.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
