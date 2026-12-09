# Publishing & Metadata — Article #01: Fingerprinting Shadow MCP: How to Audit 14+ AI Agents Across Your Developer Fleet

## 1. Editorial Metadata

| Field | Value |
|:---|:---|
| **Article ID** | `#01` |
| **Title** | Fingerprinting Shadow MCP: How to Audit 14+ AI Agents Across Your Developer Fleet |
| **Folder** | `mcp-fingerprints/01-fingerprinting-shadow-mcp/` |
| **Draft File** | [`article.md`](article.md) |
| **Plan File** | [`plan.md`](plan.md) |
| **Comparison File** | [`comparison.md`](comparison.md) |
| **Primary Audience** | SecOps, IT admins |
| **Target Word Count** | 1,800 words. |
| **Current Status** | `Published` (`Planned` → `Draft` → `Review` → `Ready` → `Published`) |
| **Canonical URL** | `https://jmartynov.github.io/security_articles/mcp-fingerprints/01-fingerprinting-shadow-mcp/` |
| **Tags / Keywords** | `mcp`, `model-context-protocol`, `ai-security`, `llm-security`, `devsecops` |

---

## 2. Platform Distribution & Submission Tracker

| Platform | Status | Publication Date | Published URL | Views / Reactions / Notes |
|:---|:---:|:---:|:---|:---|
| Medium | Published | 2026-12-09 | https://medium.com/@gorbunovaelena641/fingerprinting-shadow-mcp-how-to-audit-14-ai-agents-across-your-developer-fleet-b8e11e2c232f | Imported via GitHub Pages + medium.com/p/import |
| Substack | Planned | - | - | - |
| Dev.to | Planned | - | - | - |
| Hacker News / Reddit | Planned | - | - | - |
| LinkedIn / X Thread | Planned | - | - | - |

---

## 3. Pre-Publication Quality Checklist (per `AGENT.md`)

- [x] Hook and TL;DR are in the first 150 words
- [x] Follows [`plan.md`](plan.md) outline
- [x] Every CLI command and code snippet verified against current repo
- [x] Every external fact has a numbered reference; all GitHub links resolve
- [x] Only `JMartynov/mcp-fingerprints` and `JMartynov/mcp-vulnerabilities` are promoted (≤ 3 mentions)
- [x] At least one alternative tool named fairly using [`comparison.md`](comparison.md)
- [x] Limitations of our tool stated honestly where relevant
- [x] PoCs are harmless; scanning is scoped to owned systems
- [x] Counts carry an "as of YYYY-MM-DD" qualifier
- [x] Disclosure footer present at the bottom of [`article.md`](article.md)

---

## 4. Final Gemini Review (Iteration 1 — VERDICT: APPROVED)

| Field | Value |
|:---|:---|
| **Review Date** | 2026-12-08 |
| **Verdict** | `VERDICT: APPROVED` |
| **Iteration** | 1 of max 3 |

### Non-Blocking Notes

1. **[PROSE]** Tighten long sentences in Sections 3 & 5 and refine the `## The Hook` heading.
2. **[PROSE]** Trim internal symbol `load_user_config()` in Section 3, bullet 2.
3. **[LAB/SCREENSHOT]** Visual check of rendered PNGs: `img/scan-configs.png` (1055x272) is crisp and legible, while `img/mcp-vuln-audit.png` (1055x560) clips/hides text after the `⚠️` emoji on the `[VULNERABLE - CRITICAL] [Cursor] filesystem` line (consider re-capturing with `NO_COLOR=1` or stripping the variation selector if needed before publishing).
4. **[TECH_BG]** Optionally include the exact `vulnerabilities.json.gz` curl fetch step in Section 4 and mention `uvx`/`pipx` for PEP 668 hosts in Section 6.
5. **[TECH_BG]** All version numbers, counts, advisories, and safety rules verified.

---

## 5. Final Gemini Review (Iteration 2 — VERDICT: APPROVED)

| Field | Value |
|:---|:---|
| **Review Date** | 2026-12-08 |
| **Verdict** | `VERDICT: APPROVED` |
| **Iteration** | 2 of max 3 |
| **Attachments Verified** | `img/scan-configs.png` (`1055x272`), `img/mcp-vuln-audit.png` (`1055x560`) |

### Non-Blocking Notes (Applied)

1. **[GEMINI_FIXABLE]** Capitalized `Cursor` in Section 3 (`Avoiding the $HOME Double-Count`); CLI status/package/redaction tokens (`env`, `jq`, `AKIA...`, `ghp_...`, `***REDACTED***`, `mcp-server-sqlite`, `2025.4.25`) verified in backticks.
2. **[GEMINI_FIXABLE]** `img/mcp-vuln-audit.png` (`1055x560`) clearly shows the header (`6 servers scanned across 5 clients`), all 5 client configs, first 5 inspected servers, and `SUMMARY: 6 vulnerability findings (CRITICAL/HIGH issues detected!).`; `sqlite-mcp@2025.4.25 [fingerprinted: passport]` sits below the viewport crop (verified in `scenario_report.md` §4.13) and is valid as-is.

---

## 6. Final Gemini Review (Iteration 3 — VERDICT: APPROVED)

| Field | Value |
|:---|:---|
| **Review Date** | 2026-12-08 |
| **Verdict** | `VERDICT: APPROVED` |
| **Iteration** | 3 of max 3 |
| **Attachments Verified** | `img/scan-configs.png` (`1055x272`), `img/mcp-vuln-audit.png` (`1055x560`) |
| **Findings** | None — zero `[GEMINI_FIXABLE]` or `[APP_STEP_BACK]` items remaining. |
