# Plan — Article E20: Computing Minimal-Breaking Upgrade Targets from Discontinuous Version Ranges

- **Article ID:** `E20`
- **Track & Directory:** `engineering-approaches/20-minimal-breaking-upgrade-target-solver/`
- **Target Audience:** `P2: Product / Feature Developer` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Target Length:** `~1,900 words`
- **Target Platforms:** `Substack` (primary), `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `JMartynov/mcp-vulnerabilities` `v1.7.79` (`src/mcp_vulnerabilities/catalog.py`, `src/mcp_vulnerabilities/cvss.py`)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P2: Product / Feature Developer` *(Secondary: `P3: AppSec Engineer`)*
- **Kind of People & Stack:** Full-stack/backend developers pinning MCP servers in `npx -y pkg@version` or `uvx` invocations, plus the AppSec engineer who files the remediation ticket. Stack: `package.json`/lockfiles, `uv`/`pip` constraints, advisory feeds, CI.
- **Working Scenario:** An advisory lands against a version range that the developer's pinned version falls inside. The ticket says "upgrade to latest". Latest is a major bump with a renamed config key and a changed transport, so the fix costs a day of work — even though a patch release inside the same minor already leaves the vulnerable range.
- **Active Task / Goal:** Clear the advisory today with the smallest change that is actually safe, and know *why* that specific version is the target.
- **Current Workflow & Day-to-Day Progress:** Developers either bump to `latest` and accept breakage, or ignore the ticket. AppSec files the same "upgrade to latest" advice for every advisory because ranges are discontinuous and nobody wants to hand-compute the intersection.
- **Pain Points & Core Blind Spot:** Vulnerable ranges are unions of disjoint intervals, sometimes with `>=0` lower bounds, sometimes with exclusions, and version strings are not reliably semver. "Latest" is the only target that is trivially correct, so it becomes the default — importing breakage to avoid arithmetic.
- **How This Article Resolves It:** A deterministic solver: `normalize_version` canonicalizes strings, `_parse_sort_version` provides a total order that tolerates non-semver, `compute_remediation_target` picks the smallest version that leaves the union of vulnerable ranges, and `generate_upgrade_command` emits the exact pinned command. `VersionSecurityRecord`, `UnifiedMcpSecurityRecord`, `ServerRecord`, `TombstoneRecord`, `ToolSecurityAssessment`, `McpCatalogState`, `load_passport_data`, `_load_passports` supply the data; `calculate_cvss_v3_score`, `score_to_severity`, `extract_advisory_severity` supply the severity context that decides whether a minimal target is worth the extra reasoning.
- **Concrete Before → After:**
  - **Before:** "Upgrade to latest" tickets, major-version breakage, developers silently deferring remediation.
  - **After:** A named minimal safe version plus a ready-to-paste pinned command, with the reason (range exit point) stated explicitly.

---

## 1. Core Idea & Value for Readers
Remediation advice is a small constraint-solving problem, not a lookup. Computing the minimal non-vulnerable version — and emitting it as a pinned command — converts a vague ticket into a one-line change, which is the difference between remediation that happens and remediation that is deferred.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)
> "Imagine a backend developer who gets a ticket: a pinned MCP server version is inside an advisory range. The ticket says upgrade to latest. Latest renames a config key and changes the transport, so the fix is a day of work — even though the very next patch release already sits outside the vulnerable range."
- **Framing Check:** Explicit hypothetical. Must NOT be reframed as a personal incident. Any specific version numbers in the article must come from real captured advisory data in `scenario_report.md` §4 or be clearly labeled illustrative.

## 3. Section-by-Section Outline
1. Why "upgrade to latest" is the default advice, and what it costs.
2. The shape of real vulnerable ranges: unions, exclusions, open lower bounds, non-semver strings.
3. Canonicalizing versions (`normalize_version`) and ordering them (`_parse_sort_version`).
4. Choosing the target: `compute_remediation_target` over discontinuous ranges.
5. Emitting the fix: `generate_upgrade_command` and the pinned invocation.
6. Severity context: `calculate_cvss_v3_score`, `score_to_severity`, `extract_advisory_severity` — when a minimal target is right and when a larger jump is worth it.
7. Data sources and records: `ServerRecord`, `VersionSecurityRecord`, `UnifiedMcpSecurityRecord`, `ToolSecurityAssessment`, `TombstoneRecord`, `McpCatalogState`, `load_passport_data`, `_load_passports`.
8. Edge cases: no safe version exists, only-a-major-exits, tombstoned versions, pre-release ordering.
9. Trade-offs and failure modes: surprising minimal targets, range parsing bugs, stale catalog data.
10. Takeaways / Monday-morning checklist.

## 4. Multi-Platform Formatting Pre-Check
- **Substack (primary):** Subtitle `<= 255` chars; range examples in fenced blocks (they contain `>=` and `<`, which the Substack renderer mangles in prose).
- **Medium:** avoid `>=` and short `<25`-char `<li>` traps; run `render_medium.py`.
- **Dev.to:** title `<= 128` chars; 4 tags `^[a-z0-9]+$`.
- **HN / Reddit:** HN title `<= 80` chars; Reddit supports GFM tables for the range matrix.
- **Social:** LinkedIn `<= 3,000` chars; X `<= 280` per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference
- **Source / Promoted Repos (`<= 3` mentions max):** `JMartynov/mcp-vulnerabilities`
- **External References:** Semantic Versioning 2.0.0, OSV schema `affected[].ranges` (ECOSYSTEM/SEMVER/GIT event types), CVSS v3 specification.

## 6. Local Files in This Article Folder
- `plan.md` — This editorial plan.
- `technical_background.md` — Verified dossier: solver and severity symbols.
- `scenario_report.md` — Range-solver reproduction and raw outputs.
- `lab/` — Range fixture and solver verification scripts.
- `img/` — Range-union and solver-decision diagrams (`.png` + `.svg`).
- `publishing.md` — Substack-primary metadata and pre-publication checklist.
