# Plan — Article #23: Deterministic Canonical Hashing: Proving an MCP Server Hasn't Been Tampered With

- **Article ID:** `#23`
- **Directory:** `mcp-fingerprints/23-proving-mcp-server-not-tampered/`
- **Target Audience:** AppSec engineers
- **Target Length:** 1,300 words.
- **Companion Article:** Article #02
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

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
