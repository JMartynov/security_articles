# Plan — Article #07: Behavior Hints Extraction: Mining `destructiveHint` and `readOnlyHint`

- **Article ID:** `#07`
- **Directory:** `mcp-fingerprints/07-behavior-hints-extraction/`
- **Target Audience:** AI safety engineers
- **Target Length:** 1,400 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

The MCP tool annotations are useful, but they're only hints. How do you use them without trusting them blindly?

## 2. Opening Hook

> "Can a tool that's literally named `delete_repository` claim `readOnlyHint: true`? Yes it can."

## 3. Section-by-Section Outline

1. What the four hints mean
2. how often servers actually declare them
3. policy uses (auto-approve read-only, confirm destructive)
4. spotting a lying hint (name and description heuristics)
5. spec guidance that hints are untrusted.

## 4. Soft Tool Tie-In (DATA)

- **Format:** `DATA`
- **Angle:** Hint-adoption stats pulled from the catalog snapshot. State the date and the count.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/modelcontextprotocol (tool annotations).

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
