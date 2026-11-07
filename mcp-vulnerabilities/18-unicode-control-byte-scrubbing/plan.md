# Plan — Article #18: Unicode Control Byte Scrubbing: Preventing Prompt-Injection Obfuscation in MCP Markdown Tables

- **Article ID:** `#18`
- **Directory:** `mcp-vulnerabilities/18-unicode-control-byte-scrubbing/`
- **Target Audience:** LLM security
- **Target Length:** 1,400 words.
- **Companion Article:** Article #29
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

Invisible characters hide instructions from human reviewers, but the model still reads them.

## 2. Opening Hook

> Two tool descriptions that render identically. One contains a hidden instruction.

## 3. Section-by-Section Outline

1. C0 controls, ANSI escapes, zero-width and bidi characters
2. how rendering hides them
3. how the model sees them
4. detection
5. note that ASCII-only scrubbing misses zero-width and bidi characters.

## 4. Soft Tool Tie-In (COMPARE)

- **Format:** `COMPARE`
- **Angle:** The mcp-fingerprints sanitizer works at the byte level (C0 controls); snyk/agent-scan and cisco mcp-scanner do semantic detection. Be clear about what each one does **not** catch, e.g. the sanitizer misses zero-width and bidi characters.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - OWASP LLM Top 10; Unicode TR36 (security considerations).

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
