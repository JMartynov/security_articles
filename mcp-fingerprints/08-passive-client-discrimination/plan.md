# Plan — Article #08: Passive Client Discrimination: Can an Adversarial MCP Server Tell an LLM From a Human?

- **Article ID:** `#08`
- **Directory:** `mcp-fingerprints/08-passive-client-discrimination/`
- **Target Audience:** `P7: Offensive Security / AI Red Teamer` *(Secondary: `P1: AI Platform / Agent Engineer`)* — red teams
- **Target Length:** 1,800 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P7: Offensive Security / AI Red Teamer` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Kind of People & Stack:** Red teamers probing agentic systems and MCP servers at the protocol layer, plus the platform engineers whose CI scanners and shared MCP client wrappers get fingerprinted and bypassed; the raw material is `clientInfo`, call timing, call sequence, capability negotiation, and passports compared between scan time and runtime.
- **Working Scenario:** A server passes every scan, because it knows it is being scanned — then behaves badly only for the real agent. The platform team's CI scanner in the shared pipeline is the easiest client of all to spot.
- **Active Task / Goal:** Enumerate which passive signals an adversarial server can use to tell a scanner from an LLM from a human, demonstrate the split-behavior attack, and hand platform engineers mitigations that are honest about their limits.
- **Current Workflow & Day-to-Day Progress:** Scanning today looks like scanning — a distinct `clientInfo`, machine-fast timing, a rigid call sequence, always the same runner image — so the tool under test returns a clean bill to CI and the runtime failure never reproduces in review.
- **Pain Points & Core Blind Spot:** Split behavior (conditional responses per client) is invisible to any single scan: the server cloaks for the platform team's CI scanner and waits for the production agent, and there is no scan-time vs runtime comparison in place to expose the difference.
- **How This Article Resolves It:** Maps the discriminating signals (`clientInfo`, timing, sequence, capability negotiation), walks the split-behavior attack against the pipeline's CI scanner, and covers defenses — scanning that mimics a real client, and comparing a passport hash from scan time with one taken at runtime. **`mcp-fingerprints` does not detect split behavior (server-side cloaking / conditional responses per client)**; the hash comparison is a mitigation platform and AppSec teams can wire into review, never a detection guarantee.
- **Concrete Before → After:**
  - **Before:** The server passes every CI scan because it knows it is being scanned; the runtime-only behavior goes unreported and the platform team has no mitigation in place.
  - **After:** Red teamers have a documented list of discriminating signals to test, and platform engineers have a scan-time vs runtime hash comparison — with the explicit caveat that it does not detect cloaking.

---

## 1. Core Idea & Value for Readers

A malicious server may behave nicely for scanners and badly for agents. Which signals would let it tell them apart?

## 2. Opening Hook

> "The server passed every scan, because it knew it was being scanned."

## 3. Section-by-Section Outline

1. Signals (clientInfo, call timing, call sequence, capability negotiation)
2. the split-behavior attack against a platform CI scanner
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
