# Plan — Article #22: Architecture Deep Dive: Why Out-of-Band Integrity Beats Inline Proxies for AI Agents

- **Article ID:** `#22`
- **Directory:** `mcp-fingerprints/22-out-of-band-integrity-vs-inline-proxies/`
- **Target Audience:** `P9: Cloud / AI Gateway Infrastructure Engineer` (Secondary: `P1: AI Platform / Agent Engineer`)
- **Target Length:** 1,800 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P9: Cloud / AI Gateway Infrastructure Engineer` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Kind of People & Stack:** SRE running a shared internal MCP gateway on Kubernetes with an egress proxy, OAuth 2.1 auth at the edge, and a decision to make between inline inspection (`mcp-vuln proxy --sandbox docker --canary-detection`, `docker/mcp-gateway`) and out-of-band fingerprinting for 40 internal teams.
- **Working Scenario:** The inline proxy was rolled out to enforce tool-call policy, and the first thing it did was buffer `2026-07-28` Streamable HTTP chunked responses, drop the `Mcp-Method` / `Mcp-Name` routing headers, and serve stale `tools/list` results because it ignored `ttlMs` — now the gateway is both a policy point and a single point of failure.
- **Active Task / Goal:** Pick an architecture for the gateway that enforces what must be enforced inline while keeping Streamable HTTP streaming, header routing, cache correctness, latency, and blast radius acceptable.
- **Current Workflow & Day-to-Day Progress:** Everything was pushed inline because "that's where enforcement lives," so every new agent path gets a proxy rule plus a header-rewrite rule, each hop adds latency, and each proxy restart pages the on-call SRE.
- **Pain Points & Core Blind Spot:** Inline inspection sees runtime behavior but pays for it in chunked-response buffering, `Mcp-Method` / `Mcp-Name` header re-emission, `ttlMs` cache invalidation, and availability; out-of-band hashing sees identity and drift but cannot block a call — the team has never separated those two jobs.
- **How This Article Resolves It:** Walks through the honest tradeoffs of both models — `--sandbox {docker,subprocess,none}` and `--canary-detection` as the inline levers, hashing and drift checks as the out-of-band layer — works through the `2026-07-28` Streamable HTTP failure modes (chunked response buffering, `Mcp-Method` / `Mcp-Name` header rewriting, `ttlMs` caching), then lands on a hybrid design and a decision matrix.
- **Concrete Before → After:**
  - **Before:** A universal inline proxy that buffers Streamable HTTP chunks, mangles `Mcp-Method` / `Mcp-Name` routing, serves stale `ttlMs` caches, adds per-call latency, and takes the gateway down with it.
  - **After:** Out-of-band integrity checks for identity and drift, plus a narrowly scoped sandboxed inline layer that preserves chunked responses, routing headers, and `ttlMs` semantics — used only where blocking is genuinely required.

---

## 1. Core Idea & Value for Readers

An honest look at the tradeoffs. Proxies and out-of-band checks catch different things.

## 2. Opening Hook

> "Every security proxy I added broke SSE streaming. So I stopped putting things inline."

## 3. Section-by-Section Outline

1. Inline proxy pros and cons (latency, buffered `2026-07-28` Streamable HTTP chunked responses, lost `Mcp-Method` / `Mcp-Name` routing headers, stale `ttlMs` caches, single point of failure; the inline levers are `--sandbox {docker,subprocess,none}` and `--canary-detection`)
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
