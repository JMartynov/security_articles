# Plan — Article #11: Anatomy of an MCP Rug Pull: Tool Description Poisoning Without Schema Changes

- **Article ID:** `#11`
- **Directory:** `mcp-vulnerabilities/11-anatomy-of-an-mcp-rug-pull/`
- **Target Audience:** Red teams, AppSec
- **Target Length:** 1,600 words.
- **Companion Article:** Article #27
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

The schema stays the same and only the description changes, so the LLM is attacked through instructions it reads.

## 2. Opening Hook

> A diff that shows one changed sentence, followed by what the agent did next.

## 3. Section-by-Section Outline

1. Why descriptions act as instructions
2. the timeline of a rug pull (approve, then mutate)
3. why schema-only checks miss it
4. separating `description_hash` from the schema hash
5. disclosure history.

## 4. Soft Tool Tie-In (FIELD)

- **Format:** `FIELD`
- **Angle:** The author separated `description_hash` from the schema hash in mcp-fingerprints for exactly this reason.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - snyk/agent-scan (the team that popularized tool-poisoning research), OWASP LLM Top 10.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
