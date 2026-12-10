# Plan — Article E12: Reachability-Weighted Taint Scoring: Capping Unreachable Noise Without Hiding Real Paths

- **Article ID:** `E12`
- **Track & Directory:** `engineering-approaches/12-reachability-weighted-taint-scoring/`
- **Target Audience:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Target Length:** `~2,300 words`
- **Target Platforms:** `Substack` (primary), `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `mcp-vulnerabilities` `1.7.79` -> `src/mcp_vulnerabilities/analyzers/reachability/call_graph.py`, `src/mcp_vulnerabilities/analyzers/ast_taint/visitor.py`, `src/mcp_vulnerabilities/scoring.py`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P3: Application Security (AppSec) Engineer`
- **Kind of People & Stack:** AppSec engineers clearing dependency and MCP-server findings across many repos — Python and JS/TS AST tooling, OSV-style advisory feeds, SAST/SCA dashboards, PR gates.
- **Working Scenario:** Consider a reviewer facing forty transitive findings where most packages are never imported by the service that ships to production.
- **Active Task / Goal:** Clear this week's advisory backlog without suppressing a finding that is actually reachable from an MCP tool handler.
- **Current Workflow & Day-to-Day Progress:** Every finding gets the same severity; reviewers either triage by hand or blanket-suppress noisy packages, and the difference between the two is invisible in the tracker.
- **Pain Points & Core Blind Spot:** Unweighted severity treats unreachable transitives identically to live exploit paths, so triage cost scales with dependency count rather than real risk — and blanket suppression hides the reachable case too.
- **How This Article Resolves It:** Combine dependency reachability (`AstReachabilityAnalyzer`) with taint findings (`McpToolAstVisitor`) and neutral scoring (`CompositeRiskScorer`) so unreachable packages are damped while reachable, tainted paths stay loud.
- **Concrete Before -> After:**
  - **Before:** Forty flat findings, manual triage, and blanket package suppressions.
  - **After:** A ranked shortlist where reachable-tainted findings rise to the top and unreachable transitives are capped but still reported.

## 1. Core Idea & Value for Readers

Reachability is a multiplier, not a delete key. Weighting the score by whether a package is actually imported — and by whether tainted data flows into an MCP tool — compresses noise without losing evidence, which is the difference between a defensible triage and a suppressed backlog.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "If every transitive vulnerability scores like a live exploit path, your team wastes cycles chasing code that is never reached."

- **Framing Check:** Hypothetical/third-person framing only. No invented first-person triage stories; real advisories need verified URLs at draft time.

## 3. Section-by-Section Outline

1. **The failure mode:** flat severity and its cost curve as dependency trees grow.
2. **Why naive fixes fail:** blanket suppression, reachability-only scoring that hides data flow, and taint-only scoring that ignores imports.
3. **Core mechanism:** `DependencyReachability` / `ReachabilityReport` from `call_graph.py`, taint combination in `_combine_taints` / `_is_tainted` from `visitor.py`, and `calculate_composite_score` / `calculate_trust_score` from `scoring.py`.
4. **Trade-offs and edge cases:** dynamic imports, JS/TS resolution limits, decorator detection, and keeping a floor so nothing disappears.
5. **Takeaways:** a weighting policy you can review in one page.

## 4. Multi-Platform Formatting Pre-Check

- **Substack (primary):** subtitle `<= 255` chars; no Markdown pipe tables; no `<a><code>...</code></a>` links; no `language-text` fenced blocks — tag fences (`python`, `bash`, `markdown`).
- **Medium:** no pipe tables, no nested lists; convert via `scripts/publish/render_medium.py`.
- **Dev.to:** title `<= 128` chars; max 4 lowercase alphanumeric tags.
- **HN / Reddit:** HN title `<= 80` chars; Reddit supports fenced code.
- **LinkedIn / X:** LinkedIn `<= 3,000` chars; X `<= 280` chars per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference

- **Promoted repos (max 3 mentions each):** `JMartynov/mcp-fingerprints`, `JMartynov/mcp-vulnerabilities`
- **External:** CVSS v4.0, OSV schema `1.6.0`, Python `ast`, type-annotation-driven taint sources.

## 6. Local Files in This Article Folder

- `plan.md`, `technical_background.md`, `scenario_report.md`, `publishing.md`
- `lab/` — Weighting harness and expected-metric capture plan.
- `img/` — Scoring-pipeline diagram and screenshot specs.
