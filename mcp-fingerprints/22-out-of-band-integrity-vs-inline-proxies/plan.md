# Plan — Article #22: Architecture Deep Dive: Why Out-of-Band Integrity Beats Inline Proxies for AI Agents

- **Article ID:** `#22`
- **Directory:** `mcp-fingerprints/22-out-of-band-integrity-vs-inline-proxies/`
- **Target Audience:** Architects
- **Target Length:** 1,800 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

An honest look at the tradeoffs. Proxies and out-of-band checks catch different things.

## 2. Opening Hook

> "Every security proxy I added broke SSE streaming. So I stopped putting things inline."

## 3. Section-by-Section Outline

1. Inline proxy pros and cons (latency, streaming, single point of failure; the inline levers are `--sandbox {docker,subprocess,none}` and `--canary-detection`)
2. out-of-band pros and cons (no runtime enforcement)
3. a hybrid design
4. decision matrix.

## 4. Soft Tool Tie-In (COMPARE)

- **Format:** `COMPARE`
- **Angle:** mcp-fingerprints is out-of-band; `mcp-vuln proxy --sandbox {docker,subprocess,none} --canary-detection` is the inline option (sandboxed proxy plus canary tripwires); docker/mcp-gateway is the mature inline/isolation reference. Use [COMPARISONS.md §5](COMPARISONS.md#5-runtime-protection--isolation).
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - docker/mcp-gateway (inline example), snyk/agent-scan.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
