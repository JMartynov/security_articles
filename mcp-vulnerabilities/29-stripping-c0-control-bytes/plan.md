# Plan — Article #29: Neutralizing Invisible Prompt Injections: Stripping C0 Control Bytes from `server/discover` `instructions` and `_meta` Payloads

- **Article ID:** `#29`
- **Directory:** `mcp-vulnerabilities/29-stripping-c0-control-bytes/`
- **Target Audience:** `P1: AI Platform / Agent Engineer` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)*
- **Target Length:** 1,100 words.
- **Companion Article:** Article #18
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1: AI Platform / Agent Engineer` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)*
- **Kind of People & Stack:** The engineer who owns the MCP ingest path in an agent runtime or shared gateway: `server/discover` responses (`2026-07-28`) arrive from third-party servers, their `instructions` and `_meta` blobs get normalized, hashed into passports, then rendered into the model context. Python, `re`, `unicodedata`, pytest fixtures of raw discovery payloads.
- **Working Scenario:** A third-party server's `server/discover` response carries `instructions` with `\u202e` and `\u200b` runs, plus a `_meta` field with raw C0 bytes. In the gateway UI it looks like ordinary text; the model receives reversed, zero-width instructions the reviewer never saw.
- **Active Task / Goal:** Normalize every `server/discover` payload at ingest — `instructions` and `_meta` included — so no invisible or control byte reaches the prompt, without mangling legitimate CJK text, emoji, or newlines.
- **Current Workflow & Day-to-Day Progress:** Descriptions are reviewed once during onboarding; hashing is trusted as the integrity signal; there is no normalization step, and the ingest code passes strings through unchanged because "the SDK validated the schema."
- **Pain Points & Core Blind Spot:** Byte-level injection survives schema validation. Because the bytes are stable between releases the passport hash stays identical, so drift detection reports nothing while the payload is present. `instructions` and `_meta` are the newest unbounded carriers, and most gateways render them without a check.
- **How This Article Resolves It:** Builds the character classes, the sanitizing regex and its rationale, extends coverage to zero-width and bidi characters per Unicode TR36, adds test fixtures, and places the check before hashing — covering `instructions` and `_meta`, not just tool descriptions. Uses `sanitize_tool_definition()` for the byte level and points to third-party semantic scanners (Snyk, Cisco) for the layer that regex cannot reach. Distinct from #18, which covers the detection side.
- **Concrete Before → After:**
  - **Before:** A bidi/zero-width payload in `instructions` or `_meta` reaches the model from a stable discovery response; the ingest path has no normalizer and the hash confirms "no change."
  - **After:** Discovery payloads are sanitized before hashing, C0/zero-width/bidi sequences are stripped while CJK and emoji fixtures pass unmodified, and the test suite fails if any control byte re-enters the pipeline.

---

## 1. Core Idea & Value for Readers

The implementation companion to #18.

## 2. Opening Hook

> "`server/discover` returned `instructions` with a bidi run in it. The gateway rendered it. The model read it."

The fix is small: a regex that preserves CJK text, emoji, and newlines while removing everything else invisible and dangerous — applied to `instructions` and `_meta`, not just tool descriptions.

## 3. Section-by-Section Outline

1. Character classes
2. the regex and its rationale
3. extending it to zero-width and bidi characters
4. `server/discover` (`2026-07-28`): sanitizing `instructions` and `_meta` before they reach the prompt
5. tests
6. where to put the check in the gateway/SDK ingest pipeline.

## 4. Soft Tool Tie-In (SNIPPET)

- **Format:** `SNIPPET`
- **Angle:** `sanitize_tool_definition()` for the byte level, applied at the `server/discover` ingest boundary. For the semantic level, name the third-party scanners (Snyk, Cisco) but don't promote them.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - Unicode TR36, modelcontextprotocol/modelcontextprotocol (lifecycle and `server/discover`).

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
