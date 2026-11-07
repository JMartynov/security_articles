# Plan — Article #08: Passive Client Discrimination: Can an Adversarial MCP Server Tell an LLM From a Human?

- **Article ID:** `#08`
- **Directory:** `mcp-fingerprints/08-passive-client-discrimination/`
- **Target Audience:** Red teams
- **Target Length:** 1,800 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

A malicious server may behave nicely for scanners and badly for agents. Which signals would let it tell them apart?

## 2. Opening Hook

> "The server passed every scan, because it knew it was being scanned."

## 3. Section-by-Section Outline

1. Signals (clientInfo, call timing, call sequence, capability negotiation)
2. the split-behavior attack
3. defenses (scanning that looks like a real client, comparing hashes between scan time and runtime)
4. open questions.

## 4. Soft Tool Tie-In (FIELD)

- **Format:** `FIELD`
- **Angle:** Keep it light. Comparing a passport hash from scan time with one taken at runtime is one mitigation. ⚠️ Do **not** claim mcp-fingerprints detects split behavior; it doesn't.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/modelcontextprotocol, snyk/agent-scan.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
