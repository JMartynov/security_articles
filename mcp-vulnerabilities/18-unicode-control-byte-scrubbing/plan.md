# Plan — Article #18: Unicode Control Byte Scrubbing: Preventing Prompt-Injection Obfuscation in MCP Markdown Tables

- **Article ID:** `#18`
- **Directory:** `mcp-vulnerabilities/18-unicode-control-byte-scrubbing/`
- **Target Audience:** `P3: Application Security (AppSec) Engineer` (Primary), `P1: AI Platform / Agent Engineer` (Secondary)
- **Target Length:** 1,400 words.
- **Companion Article:** Article #29
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Kind of People & Stack:** AppSec engineer reviewing MCP tool descriptions and markdown tables before approval, diffing raw bytes alongside rendered output in PR review for `.cursor/mcp.json` / `claude_desktop_config.json` changes.
- **Working Scenario:** Two tool descriptions render identically in the PR; one contains zero-width or bidi characters that a human cannot see but the model reads as instructions.
- **Active Task / Goal:** Decide whether a tool description is safe to approve without eyeballing invisible characters in every single PR.
- **Current Workflow & Day-to-Day Progress:** Visual review of rendered markdown plus SAST that never inspects tool metadata; obfuscation slips through because nothing renders or normalizes the raw bytes.
- **Pain Points & Core Blind Spot:** C0 controls, ANSI escapes, zero-width, and bidi characters hide prompt injection from humans, and ASCII-only scrubbing misses zero-width and bidi entirely — so "we sanitize" becomes false confidence.
- **How This Article Resolves It:** Catalogues the character classes and shows what the model actually sees, then contrasts byte-level C0 scrubbing (the `mcp-fingerprints` sanitizer) with semantic detection in snyk/agent-scan and cisco mcp-scanner, stating explicitly what each one misses.
- **Concrete Before → After:**
  - **Before:** Identical-looking descriptions approved on visual review, with no byte-level check and blanket "sanitized" claims hiding the gaps.
  - **After:** Byte-level scrubbing plus a semantic detector in review, with documented blind spots (zero-width/bidi) covered by the second layer.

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
