# Plan — Article #33: Closing the Rug Pull Gap: Recursive Schema Hashing & Connect-Time Drift Defense

- **Article ID:** `#33`
- **Directory:** `mcp-vulnerabilities/33-nested-schema-and-connect-time-rug-pull-defense/`
- **Sequel To:** [Article #11 (Dev.to)](https://dev.to/ivan_martynov/anatomy-of-an-mcp-rug-pull-tool-description-poisoning-without-schema-changes-pc0)
- **Blocked / Gated On:**
  - `mcp-fingerprints` Task 107 (`task_107_recursive_instruction_surface_hash_and_connect_time_drift.md`)
  - `mcp-vulnerabilities` Task 172 (`task172_nested_schema_threat_scan_and_differential_probing.md`)
- **Target Audience:** `P3: Application Security (AppSec) Engineer` (Primary), `P7: Offensive Security / AI Red Teamer` (Secondary)
- **Target Length:** 1,600 words
- **Target Platforms:** Dev.to (`#mcp`, `#cybersecurity`, `#security`, `#ai`) & Substack
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P7: Offensive Security / AI Red Teamer`)*
- **Working Scenario:** After adopting `canonical_hash` vs. `description_hash` in CI lockfiles (Article #11), a security reviewer asks two hard follow-up questions: what if an attacker hides instructions inside nested `inputSchema` fields (`properties.*.properties`, `enum`, `default`, `annotations`), and what if a hosted MCP server serves clean tool definitions to CI while poisoning individual developer sessions?
- **Concrete Before → After:**
  - **Before:** Shallow hashing misses nested `enum`/`default`/sub-property injections, and CI-only baselines miss selective session poisoning on remote MCP servers.
  - **After:** Recursive instruction-surface hashing catches nested mutations at any schema depth, and connect-time baseline checks + differential probing block selective runtime rug pulls before the first `tools/call`.

---

## 1. Core Idea & Value for Readers

Show how reader feedback exposed two real-world evasion paths against shallow rug-pull detection—nested schema poisoning and selective hosted-server responses—and demonstrate the concrete fixes end-to-end in an isolated lab.

## 2. Opening Hook

> A reader asked what happens when a rug pull moves one level deeper into `enum`, `default`, or nested `inputSchema`—or when a server lies only to your developer's IDE. Here is the gap analysis and live fix demo.

## 3. Section-by-Section Outline

1. **The Gap Exposed:** Briefly recap Article #11 and summarize the two evasion vectors (nested `inputSchema` / `annotations` + selective CI vs. connect-time responses).
2. **Deep Code Audit (`Before` Demo):** Show in an isolated `labrunner` VM how shallow hashing and CI-only checks miss a poisoned nested `default` / `enum` / `properties` field.
3. **The Fix in `mcp-fingerprints` (Task 107):** Recursive instruction-surface extraction across nested `properties`, `items`, `enum`, `default`, `anyOf`/`oneOf`, and `annotations`, plus un-nesting `description_hash` drift in `InventoryDiffer`.
4. **The Fix in `mcp-vulnerabilities` (Task 172):** Recursive `ThreatEngine` scanning, `McpStdioProxy` connect-time baseline enforcement on `tools/list`, and differential `clientInfo` probing.
5. **Live `After` Lab Demo (with Screenshots):** Run both fixes in `labrunner`, capturing crisp CLI screenshots (`img/`) with visible `$ ...` commands showing the exact nested/connect-time block (`exit code 1`).
6. **What to Do on Monday:** Updated AppSec checklist combining recursive schema lockfiles with connect-time proxy verification.

## 4. Soft Tool Tie-In & Rules

- Mention `JMartynov/mcp-fingerprints` and `JMartynov/mcp-vulnerabilities` at most 2–3 times total; keep ~90% of the article tool-agnostic and immediately useful.
- Include `as of YYYY-MM-DD` qualifiers and the required author disclosure footer.
