# Plan — Article #03: Tri-Layer Matching: Identifying Unknown MCP Endpoints When SemVer Fails

- **Article ID:** `#03`
- **Directory:** `mcp-fingerprints/03-tri-layer-matching/`
- **Target Audience:** Detection engineers
- **Target Length:** 2,000 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

Exact hashes break on tiny changes. How do you still attribute a server you don't recognize?

## 2. Opening Hook

> "The hash didn't match anything in the catalog. 0.83 similarity said it was a fork of the Postgres server."

## 3. Section-by-Section Outline

1. L1 exact O(1) lookup
2. L2 Jaccard over properties, required fields, and types (0.4/0.3/0.3)
3. L3 capability vector (0.7 topology / 0.3 prompts+resources)
4. choosing a threshold (0.65)
5. failure modes and false positives.

## 4. Soft Tool Tie-In (LAB)

- **Format:** `LAB`
- **Angle:** `mcp-fingerprints match` / `probe --format long` on a lightly modified fork of a reference server.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/servers (example targets), mark3labs/mcp-go.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
