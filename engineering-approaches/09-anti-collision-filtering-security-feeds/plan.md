# Plan — Article #E09: Filtering Hardware and Mainframe Collisions Out of Multi-Source Security Feeds

- **Article ID:** `#E09` (Engineering Approaches Track)
- **Track & Directory:** `engineering-approaches/09-anti-collision-filtering-security-feeds/`
- **Target Audience:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P6: SecOps / SOC & Incident Responder`)*
- **Target Length:** `~1,900 words`
- **Target Platforms:** `Substack` (primary), then `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `JMartynov/mcp-vulnerabilities` — `src/mcp_vulnerabilities/filter.py`, `src/mcp_vulnerabilities/pipeline.py`
- **Composite Score:** `34 / 40` (Transferable / Novel / Hard-won / Reader-payoff)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P3: Application Security (AppSec) Engineer`
- **Kind of People & Stack:** AppSec engineers who own the advisory ingestion path behind a vulnerability-management or SCA pipeline — Python 3.11+, a scheduler, OSV, NVD, GitHub Advisory Database, an internal advisory store, and an on-call rotation for "new critical lands in the queue."
- **Working Scenario:** Consider an AppSec engineer who switches on a new feed aggregator and watches 40 new "critical MCP vulnerabilities" land in the triage queue overnight. Three are real. The rest concern a Microchip MCP2221 USB-to-UART bridge, a Unisys ClearPath mainframe subsystem, a McAfee product line, and a TI WiLink wireless module. The queue loses credibility with the security-operations team within a week.
- **Active Task / Goal:** Restore signal-to-noise on an acronym that is four characters long (`mcp`) and collides with at least four unrelated hardware and mainframe product families, without hand-maintaining a growing blocklist of vague regexes.
- **Current Workflow & Pain Points:** The naive approach is a positive keyword match on `MCP` or `Model Context Protocol`. Because the token is three to four characters, every benign collision passes. Adding more positive keywords tightens nothing; adding ad-hoc negative keywords rots, and nobody can say which exclusion is still load-bearing.
- **How This Article Resolves It:** A two-stage gate at the ingestion boundary — an explicit, auditable negative-exclusion set for the known collision families, followed by structural domain-relevance verification that inspects the advisory's own metadata rather than its free text.
- **Concrete Before → After:**
  - **Before:** Triage queue dominated by Microchip USB bridge errata and Unisys ClearPath bulletins; on-call trust in the feed collapses; real MCP advisories get skimmed past.
  - **After:** Collision families are rejected before they are persisted, each rejection is attributable to a named rule, and a rule that has outlived its usefulness is visible and removable.


---

## 1. Core Idea & Value for Readers

The acronym `MCP` is short enough that any substring or token search over public advisory corpora will return hardware, mainframe, antivirus, and wireless-module noise. The transferable pattern is treating collision suppression as a first-class, testable ingestion stage with two distinct mechanisms — a named negative-exclusion set for known offenders, and a structural relevance check that does not depend on prose — rather than one growing keyword soup. Any engineer filtering a short or overloaded product token through third-party feeds benefits.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Imagine an AppSec engineer who enables a new advisory feed on a Friday and finds forty critical MCP vulnerabilities by Monday. Three are real. The other thirty-seven are about a USB-to-UART bridge."

- **Framing Check:** The scenario is explicitly hypothetical ("Imagine an AppSec engineer…"). It does not assert a first-person anecdote, and it does not put invented counts in the author's mouth as lived experience. Any figure that reaches the final draft must either be a number reproducible from the lab in `scenario_report.md` or carry a visible `as of 2026-12-10` qualifier.

## 3. Section-by-Section Outline

1. **The collision problem** — why a three-to-four-character product token is a pathological search key, and which product families collide (`mcp2221`, `mcp2515`, ClearPath MCP, McAfee, WiLink).
2. **Why naive fixes fail** — positive keyword matching cannot separate `MCP` from a Microchip part number; ad-hoc negative lists grow without ownership; prose-similarity scoring produces confident nonsense.
3. **The two-stage gate** — negative exclusions for known collision families, then structural domain-relevance verification; where in the pipeline each stage runs and what it is allowed to see.
4. **Trade-offs and the cost of a false negative** — over-filtering is worse than under-filtering on a security feed; how the exclusion set stays auditable; what happens when a genuine advisory resembles a collision.
5. **Takeaways / Monday-morning checklist** — write exclusions as named rules, attach them to the ingestion boundary, assert structural shape instead of prose, and log every rejection with the rule that caused it.

## 4. Multi-Platform Formatting Pre-Check

- **Substack (`substack-publish`, primary):** Subtitle must be `<= 255` chars — drafted at `152`. No pipe tables anywhere in the body. No `<a><code>...</code></a>` nesting. Prose over bullet walls; use fenced code only for the exclusion-rule snippet.
- **Medium (`medium-publish`):** No Markdown pipe tables, no nested `<ul>`/`<ol>`, no `<pre><code>` assumptions without `render_medium.py` conversion, avoid `>=` and short `<25`-char `<li>` traps — the exclusion list must render as prose or a long-form block, not a tight `<ul>`.
- **Dev.to (`devto-publish`):** Title `<= 128` chars — current draft is 82. Tags must be `^[a-z0-9]+$`, max 4: `security`, `python`, `devops`, `vulnerabilitymanagement` (recheck the fourth tag against the renderer's length rules).
- **HN / Reddit (`hn-reddit-publish`):** HN title `<= 80` chars — the 82-char article title needs an HN variant; Reddit supports GFM tables and fenced code but the body should still avoid tables for consistency.
- **Social (`social-publish`):** LinkedIn `<= 3,000` chars; X `<= 280` chars per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference

- **Source Repo (`<= 3` mentions max):** `JMartynov/mcp-vulnerabilities`
- **External Feeds / Standards:** OSV schema, NVD CVE API, GitHub Advisory Database, CISA KEV (as a contributor to the queue pressure narrative — verify before citing any count)

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `technical_background.md` — Verified technical dossier grounded in `filter.py` and `pipeline.py`.
- `scenario_report.md` — Reproducible collision-audit scenario and expected metrics.
- `lab/README.md` — Reproduction commands and script plan.
- `lab/` — Runnable audit script and `observed_outputs.md` (to be populated).
- `img/` — Diagram and screenshot specs (`F1`–`F3`).
- `publishing.md` — Substack metadata, frontmatter contract, and review log.
