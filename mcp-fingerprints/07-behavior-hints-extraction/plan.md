# Plan — Article #07: Behavior Hints Extraction: Mining `destructiveHint` and `readOnlyHint`

- **Article ID:** `#07`
- **Directory:** `mcp-fingerprints/07-behavior-hints-extraction/`
- **Target Audience:** `P1: AI Platform / Agent Engineer` *(Secondary: `P3: Application Security (AppSec) Engineer`)* — AI safety engineers
- **Target Length:** 1,400 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1: AI Platform / Agent Engineer` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Kind of People & Stack:** Agent platform engineers building auto-approve/confirm policies inside internal agent pipelines, working with the four MCP tool annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`) and catalog-wide hint-adoption data.
- **Working Scenario:** A tool literally named `delete_repository` arrives advertising `readOnlyHint: true`, and the pipeline's auto-approve rule is about to believe it.
- **Active Task / Goal:** Use the hints to gate tool calls — auto-approve read-only, confirm destructive — without ever treating a hint as authoritative.
- **Current Workflow & Day-to-Day Progress:** Hints are consumed at face value; there is no adoption baseline to know which servers declare them at all, and no heuristic to flag a hint that contradicts the tool's name or description.
- **Pain Points & Core Blind Spot:** Servers under-declare or outright lie, and the spec itself says hints are untrusted — so blind trust auto-approves exactly the tools that need a confirmation prompt.
- **How This Article Resolves It:** Explains the four hints, reports how often servers actually declare them (catalog-snapshot DATA tie-in with explicit date and count), shows the policy uses, and gives name/description heuristics for spotting a lying hint — anchored to the spec's guidance that hints are untrusted, so AppSec inherits rules it can audit.
- **Concrete Before → After:**
  - **Before:** Hints are trusted blindly; `delete_repository` with `readOnlyHint: true` slips past auto-approve.
  - **After:** Policies rest on adoption data plus heuristics, and a contradictory hint is flagged rather than obeyed.

---

## 1. Core Idea & Value for Readers

The MCP tool annotations are useful, but they're only hints. How do you use them without trusting them blindly?

## 2. Opening Hook

> "Can a tool that's literally named `delete_repository` claim `readOnlyHint: true`? Yes it can."

## 3. Section-by-Section Outline

1. What the four hints mean
2. how often servers actually declare them
3. policy uses (auto-approve read-only, confirm destructive)
4. spotting a lying hint (name and description heuristics)
5. spec guidance that hints are untrusted.

## 4. Soft Tool Tie-In (DATA)

- **Format:** `DATA`
- **Angle:** Hint-adoption stats pulled from the catalog snapshot. State the date and the count.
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
