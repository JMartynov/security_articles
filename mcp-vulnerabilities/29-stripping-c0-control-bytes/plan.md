# Plan — Article #29: Neutralizing Invisible Prompt Injections: Stripping C0 Control Bytes in MCP Tool Schemas

- **Article ID:** `#29`
- **Directory:** `mcp-vulnerabilities/29-stripping-c0-control-bytes/`
- **Target Audience:** `P1: AI Platform / Agent Engineer` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Target Length:** 1,100 words.
- **Companion Article:** Article #18
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1: AI Platform / Agent Engineer` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Kind of People & Stack:** The engineer who owns the tool-ingest path in the agent runtime: JSON-RPC tool listings arrive from third-party servers, get normalized, hashed into passports, then rendered into the model context. Python, `re`, `unicodedata`, pytest fixtures of raw schema payloads.
- **Working Scenario:** A third-party server returns a tool description containing `\u202e` and `\u200b` runs. In the IDE preview it looks like ordinary text, but the model receives reversed and zero-width text carrying instructions the reviewer never saw.
- **Active Task / Goal:** Normalize every tool definition at ingest so no invisible or control byte can reach the prompt, without mangling legitimate CJK text, emoji, or newlines.
- **Current Workflow & Day-to-Day Progress:** Descriptions are reviewed once in the IDE during onboarding; hashing is trusted as the integrity signal; there is no normalization step, and the ingest code passes strings through unchanged because "the SDK validated the schema."
- **Pain Points & Core Blind Spot:** Byte-level injection survives schema validation, and because the bytes are stable between releases the passport hash stays identical — so drift detection reports nothing while the payload is present.
- **How This Article Resolves It:** Builds the character classes, the sanitizing regex and its rationale, extends coverage to zero-width and bidi characters per Unicode TR36, adds test fixtures, and places the check before hashing. Uses `sanitize_tool_definition()` for the byte level and points to third-party semantic scanners (Snyk, Cisco) for the layer that regex cannot reach.
- **Concrete Before → After:**
  - **Before:** A bidi/zero-width payload reaches the model from a stable schema; the ingest path has no normalizer and the hash confirms "no change."
  - **After:** Definitions are sanitized before hashing, C0/zero-width/bidi sequences are stripped while CJK and emoji fixtures pass unmodified, and the test suite fails if any control byte re-enters the pipeline.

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
