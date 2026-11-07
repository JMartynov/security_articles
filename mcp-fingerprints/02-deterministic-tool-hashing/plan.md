# Plan — Article #02: Deterministic Tool Hashing: Preventing Order-Dependence Flaws in Agent Schema Verification

- **Article ID:** `#02`
- **Directory:** `mcp-fingerprints/02-deterministic-tool-hashing/`
- **Target Audience:** AI engineers, architects
- **Target Length:** 1,500 words.
- **Companion Article:** Article #23
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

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
