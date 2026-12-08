# Plan — Article #07: Behavior Hints Extraction: Mining `destructiveHint` and `readOnlyHint`

- **Article ID:** `#07`
- **Directory:** `mcp-fingerprints/07-behavior-hints-extraction/`
- **Target Audience:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P1: AI Platform / Agent Engineer`)* — AI safety engineers
- **Target Length:** 1,400 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Kind of People & Stack:** AppSec reviewers who sign off on the auto-approve/confirm policy for internal agent pipelines and on each MCP server version that policy admits, working with the four MCP tool annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`) and the 6,666+ passport catalog.
- **Working Scenario:** A vendor MCP server bumps its version and ships `delete_*`, `exec_*`, and `write_*` tools that all advertise `readOnlyHint: true` — and the auto-approve rule you signed off on runs every one of them without a confirmation prompt.
- **Active Task / Goal:** Catch tools that lie about `readOnlyHint` at review time, before the policy admits them, and keep the confirmation gate closed for destructive names.
- **Current Workflow & Day-to-Day Progress:** Hints are read at face value during review; there is no adoption baseline to know which servers declare them at all, and no heuristic to flag a hint that contradicts a tool's name or description.
- **Pain Points & Core Blind Spot:** Servers under-declare or outright lie, and the spec itself says hints are untrusted — so the production auto-approve rule is driven by exactly the field an attacker controls.
- **How This Article Resolves It:** Explains the four hints, reports how often servers actually declare them (catalog-snapshot DATA tie-in with explicit date and count), shows the policy uses, and gives name/description heuristics for spotting a lying hint across the 6,666+ passport catalog — anchored to the spec's guidance that hints are untrusted, so the auto-approve rule rests on evidence rather than a self-declared boolean.
- **Concrete Before → After:**
  - **Before:** `delete_*`, `exec_*`, and `write_*` tools claiming `readOnlyHint: true` slip past auto-approve, and nobody has catalog-wide data on how often hints are declared at all.
  - **After:** Every destructive-looking tool with a contradictory hint is flagged against the 6,666+ passport catalog, and auto-approve rests on adoption data plus heuristics instead of the hint alone.

---

## 1. Core Idea & Value for Readers

The MCP tool annotations are useful, but they're only hints. How do you use them without trusting them blindly?

## 2. Opening Hook

> "Can a tool that's literally named `delete_repository` claim `readOnlyHint: true`? Yes it can."

## 3. Section-by-Section Outline

1. What the four hints mean
2. how often servers actually declare them (adoption baseline)
3. weaponized `readOnlyHint: true`: `delete_*`, `exec_*`, `write_*` tools that claim to be read-only
4. policy uses (auto-approve read-only, confirm destructive) and why the policy cannot trust a hint
5. spotting a lying hint (name and description heuristics, catalog-wide sweep over 6,666+ passports)
6. spec guidance that hints are untrusted.

## 4. Soft Tool Tie-In (DATA)

- **Format:** `DATA`
- **Angle:** Hint-adoption stats pulled from the catalog snapshot across 6,666+ passports. State the date and the count.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/modelcontextprotocol (tool annotations).

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
