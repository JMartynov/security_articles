# Plan — Article #29: Neutralizing Invisible Prompt Injections: Stripping C0 Control Bytes in MCP Tool Schemas

- **Article ID:** `#29`
- **Directory:** `mcp-vulnerabilities/29-stripping-c0-control-bytes/`
- **Target Audience:** LLM security
- **Target Length:** 1,100 words.
- **Companion Article:** Article #18
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

The implementation companion to #18.

## 2. Opening Hook

> "A regex that preserves CJK text, emoji, and newlines while removing everything else that's invisible and dangerous."

## 3. Section-by-Section Outline

1. Character classes
2. the regex and its rationale
3. extending it to zero-width and bidi characters
4. tests
5. where to put the check in the pipeline.

## 4. Soft Tool Tie-In (SNIPPET)

- **Format:** `SNIPPET`
- **Angle:** `sanitize_tool_definition()` for the byte level. For the semantic level, name the third-party scanners (Snyk, Cisco) but don't promote them.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - Unicode TR36.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
