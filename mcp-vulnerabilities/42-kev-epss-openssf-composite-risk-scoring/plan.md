# Plan — Article N07: Stop Triaging AI Tools by Raw CVSS: Fusing CISA KEV, EPSS, and OpenSSF Malware

- **Article ID:** `N07` *(Candidate `#8` / Wave 7)*
- **Track & Directory:** `mcp-vulnerabilities/42-kev-epss-openssf-composite-risk-scoring/`
- **Target Audience:** `P6: SecOps / SOC & Incident Responder` *(Secondary: `P10: GRC / AI Governance Lead & CISO`)*
- **Target Length:** `~1,800 words`
- **Target Platforms:** `Medium` *(Primary)* → `Substack` → `Dev.to` · Reddit (`1x` only): `r/cybersecurity` *(no inline PNG; link GitHub blob URLs)* · HN: `Skip` · `LinkedIn / X`
- **Source Anchors:** [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities) (`v1.8.33`, commit `7fee1672`) — `src/mcp_vulnerabilities/threat_intel/{cisa_kev,epss,openssf_malicious}.py`, `src/mcp_vulnerabilities/scoring.py` (`CompositeRiskScorer`), `src/mcp_vulnerabilities/audit/fixer.py` (`ClientConfigFixer`, `_quarantined_reason`), `src/mcp_vulnerabilities/cli/handlers/audit.py` (`--min-epss`), `src/mcp_vulnerabilities/audit/reporters.py`, and `data/vulnerabilities/` (`1,047` JSON files / `1,045` advisories in `vulnerabilities.json.gz` as of `2026-12-27`).
- **Strict Pivot (vs. `E12`):** `N07` focuses exclusively on **multi-feed threat-intelligence prioritization** (fusing CISA KEV active exploitation, FIRST EPSS exploitation probability, and OpenSSF `MAL-*` malware quarantine floors) to defeat raw CVSS alert fatigue in SecOps and GRC queues. It does **not** cover AST call-graph reachability or static taint scoring (`E12`).

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P6: SecOps / SOC & Incident Responder` *(Secondary: `P10: GRC / AI Governance Lead & CISO`)*
- **Kind of People & Stack:** SOC analysts, threat hunters, detection engineers, and GRC risk leads triaging endpoint/IDE AI tool alerts across developer workstations (`~/.cursor/mcp.json`, `~/Library/Application Support/Claude/claude_desktop_config.json`, `~/.claude.json`), SARIF feeds, and vulnerability trackers.
- **Working Scenario:** Consider a SecOps analyst opening Monday's MCP vulnerability queue after an overnight catalog sync returns dozens of `HIGH` and `CRITICAL` CVSS alerts across developer laptops—while an unscoped npm typosquat (`MAL-2026-5477`) sits unranked without a CVSS score and a medium-CVSS gateway bug (`CVE-2026-59822`) is already in CISA KEV.
- **Active Task / Goal:** Produce a single, defensible triage order and quarantine policy this week so analysts patch actively exploited or malicious MCP servers first and give GRC/CISO leadership auditable evidence for why low-likelihood theoretical CVEs were deprioritized.
- **Current Workflow & Day-to-Day Progress:** Teams sort tickets strictly by raw CVSS base score (`>= 9.0`, then `>= 7.0`), manually cross-reference CISA KEV spreadsheets in a separate tab, rarely query EPSS probabilities, and treat OpenSSF malware advisories as ad-hoc slack escalations rather than automated config quarantines.
- **Pain Points & Core Blind Spot:** Raw CVSS measures theoretical impact rather than active exploitation or supply-chain intent. As of `2026-12-27`, `428` of `659` CVSS-scored advisories in the MCP catalog sit at `>= 7.0`, creating severe alert fatigue while `MAL-*` backdoors lacking CVSS metadata (`severity: null`) sink to the bottom of severity-sorted tables.
- **How This Article Resolves It:** Fuse three distinct feeds ahead of raw CVSS sorting: (1) an OpenSSF `MAL-*` hard quarantine floor (`OpenSsfMaliciousSync` + `ClientConfigFixer` setting `"disabled": true` and `"_quarantined_reason"`), (2) a CISA KEV active-exploitation override (`CisaKevClient` + SARIF `error` promotion + BOD due dates), and (3) a deterministic CVSS+EPSS blend (`CompositeRiskScorer.calculate_composite_score`, `calculate_elevated_tier`, and `--min-epss` triage filtering).
- **Concrete Before → After:**
  - **Before:** Hundreds of flat `HIGH`/`CRITICAL` CVSS alerts drown the SOC queue; an unscored `MAL-*` npm package keeps executing on developer laptops; CISA KEV due dates live in a disconnected tracker.
  - **After:** A deterministic 3-tier triage pipeline quarantines `MAL-*` packages immediately (exit code `2` + `"disabled": true`), escalates KEV matches with BOD due dates, and re-ranks remaining CVEs by `CVSS × 0.70 + EPSS × 3.0` with `--min-epss` noise filtering.

---

## 1. Core Idea & Value for Readers

Raw CVSS scores fail SOC triage in opposite directions at once: they flood queues with theoretical `7.0–9.8` severities that are rarely exploited, while leaving deliberate supply-chain malware (`MAL-*`) unranked when no CVSS vector exists. Fusing CISA KEV, FIRST EPSS, and OpenSSF Malicious Packages behind one deterministic scoring and quarantine policy gives both SecOps responders and GRC auditors a repeatable, explainable triage order.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Picture a SOC analyst staring at Monday's MCP audit export: 400+ 'High' and 'Critical' CVSS alerts across developer laptops, a medium-scoring OAuth bug already listed in CISA KEV, and an npm typosquat with no CVSS score at all."

- **Framing Check:** Strictly hypothetical third-person SecOps scenario grounded in real snapshot statistics (`1,045` advisories in `vulnerabilities.json.gz` as of `2026-12-27`, including `428` advisories with numeric `CVSS >= 7.0`, `2` CISA KEV advisories, and `2` OpenSSF `MAL-*` advisories). No fabricated first-person anecdotes.

## 3. Section-by-Section Outline

1. **The Raw CVSS Trap in AI Tool Queues:** Why sorting MCP configs by `CVSS >= 7.0` breaks down—illustrated with the real advisory distribution (`659` CVSS-scored records out of `1,045`, `428` at `>= 7.0`) vs. what attackers actually exploit (`2` KEV entries, `2` `MAL-*` entries as of `2026-12-27`).
2. **Why Naive Single-Feed Fixes Fail:**
   - Why EPSS alone misses supply-chain backdoors (`MAL-*` has no CVE/EPSS score) and slow-moving enterprise KEV bugs.
   - Why KEV alone lags newly weaponized vulnerabilities before CISA adds them.
   - Why averaging malware risk into a numeric score hides deliberate backdoors like `MAL-2026-5477` (`mcp-server-figma`).
3. **Architecture of a 3-Feed Triage & Quarantine Pipeline:**
   - **Gate 0 (Quarantine Floor):** OpenSSF `MAL-*` matching (`OpenSsfMaliciousSync`) → immediate exit code `2` in CI/endpoint audit and lossless config quarantine (`"disabled": true`, `"_quarantined_reason"`).
   - **Gate 1 (Active Exploitation Override):** CISA KEV matching (`CisaKevClient` with ETag/`304` caching) → SARIF `"error"` level promotion, BOD due-date metadata, and `CRITICAL` tier elevation.
   - **Gate 2 (Probabilistic Ranking):** FIRST EPSS (`EpssClient`, 100-CVE batching, 24h TTL) + `CompositeRiskScorer.calculate_composite_score` (`cvss * 0.70 + epss * 3.0`) + `calculate_elevated_tier` (`is_high_risk` when `EPSS >= 0.36` or `>= 90th` percentile) + `--min-epss` filtering.
   - **Server-Level Context (`calculate_trust_score`):** Brief explanation of how per-CVE composite scores sit alongside server-level posture (`100.0` baseline minus reachable/unreachable/protocol penalties) for GRC reporting without duplicating AST taint analysis (`E12`).
4. **Reproducible Lab: Raw CVSS vs. Fused KEV + EPSS + `MAL-*` Ordering:** Side-by-side ranking on a realistic 5-server workstation config (`~/.cursor/mcp.json` + `claude_desktop_config.json`) showing how `MAL-2026-5477` and KEV/high-EPSS findings jump ahead of theoretical `CVSS 9.8` noise, plus exact quarantine diff output.
5. **Trade-Offs, Feed Blind Spots & Honest Limitations:**
   - Feed publication lag (KEV reflects confirmed exploitation; EPSS updates daily and only covers CVEs, not `GHSA-*`-only or `MAL-*` IDs).
   - Current implementation boundaries in `mcp-vulnerabilities` `v1.8.33`: static `vulnerabilities.json.gz` does not pre-bundle EPSS scores (fetched live/cached via `EpssClient`), and CLI `audit` surfaces `is_cisa_kev` fields on `AuditFinding` when populated by downstream enrichment rather than inside `VulnerabilityMatcher._evaluate_vulnerability` directly.
6. **Defenses & What to Do on Monday (P6 + P10 Operational Checklist):**
   - **Step 1 (5 mins — Read-Only Baseline):** Run `mcp-vuln audit --all-clients --format json` and filter with `--min-epss 0.10` to separate noise from immediate targets.
   - **Step 2 (30 mins — Lock & Quarantine):** Run `mcp-vuln fix --dry-run` (then `--write`) to pin safe releases and quarantine any `MAL-*` entry with `"disabled": true` and `_quarantined_reason`.
   - **Step 3 (Ongoing — SOC & GRC Evidence):** Export SARIF (`--format sarif`) with `cisaKev`/`epssScore` properties for SIEM routing and archive weekly audit snapshots for BOD/SOC 2/ISO 42001 evidence.

## 4. Multi-Platform Formatting Pre-Check

- **Medium (`medium-publish` — Primary):** No Markdown pipe tables (convert comparison/ranking tables to PNGs or flat bullet lists); no nested `<ul>`/`<ol>`; avoid `>=` / `<25`-char `<li>` traps when using `render_medium.py`.
- **Substack (`substack-publish`):** Subtitle `<= 255` chars; no pipe tables; no `<a><code>...</code></a>` links; tag code fences (`python`, `bash`, `json`).
- **Dev.to (`devto-publish`):** Title `<= 128` chars; max 4 lowercase alphanumeric tags (`secops`, `cybersecurity`, `appsec`, `python`).
- **Reddit (`hn-reddit-publish`):** `r/cybersecurity` only (`1x/wk` rule, problem-first framing, zero inline PNG uploads—link GitHub blob URLs if referencing visuals).
- **Hacker News:** `Skip` (per Wave 7 distribution matrix).
- **Social (`social-publish`):** LinkedIn `<= 3,000` chars; X `<= 280` chars, max 2 hashtags (`#SecOps #ThreatIntel`).

## 5. GitHub Repositories & Standards to Reference

- **Promoted Repos (`<= 3` mentions max):**
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
- **External References / Standards:**
  - CISA Known Exploited Vulnerabilities (KEV) Catalog (`cisa.gov/known-exploited-vulnerabilities-catalog`) & BOD 22-01 / BOD 26-04
  - FIRST Exploit Prediction Scoring System (EPSS) v3/v4 API (`first.org/epss`)
  - OpenSSF Malicious Packages Repository (`github.com/ossf/malicious-packages`)
  - OSV Schema `1.6.0` (`ossf.github.io/osv-schema/`)
  - OASIS SARIF `v2.1.0`

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`technical_background.md`](technical_background.md) — Verified technical dossier from live `mcp-vulnerabilities` code & snapshot (`2026-12-27`).
- [`comparison.md`](comparison.md) — Competitive prioritization & threat-intel comparison matrix.
- [`publishing.md`](publishing.md) — Platform metadata, distribution plan, pre-pub checklist, and review log.
- [`lab/`](lab/README.md) — Reproducible standalone triage-ordering & quarantine lab scripts + `observed_outputs.md`.
- [`img/`](img/) — Architecture diagram `kev-epss-mal-fusion.{svg,png}` (plus Stage 2 `labrunner` terminal captures).
- `scenario_report.md` — To be generated in Stage 2 via isolated `labrunner` VM execution.
