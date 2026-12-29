# Publishing & Metadata — Article N05 (#41): When Two Safe MCP Servers Collide: Composition-Time Tool Shadowing

## 1. Editorial Metadata

| Field | Value |
|:---|:---|
| **Article ID** | `N05` (`#41`) |
| **Title** | When Two Safe MCP Servers Collide: Composition-Time Tool Shadowing |
| **Folder** | `mcp-vulnerabilities/41-composition-tool-collision-shadowing/` |
| **Draft File** | [`article.md`](article.md) |
| **Plan File** | [`plan.md`](plan.md) |
| **Comparison File** | [`comparison.md`](comparison.md) |
| **Technical Background** | [`technical_background.md`](technical_background.md) |
| **Scenario Report** | [`scenario_report.md`](scenario_report.md) |
| **Primary Audience** | `P1: AI Platform / Agent Engineer` *(Secondary: `P3: Application Security (AppSec) Engineer`)* |
| **Target Word Count** | `~1,800 words` *(Actual: `1,675` words)* |
| **Current Status** | `Ready` (`Planned` → `Draft` → `Review` → `Ready` → `Published`) |
| **Canonical URL (Primary Home)** | *TBD — Substack primary URL upon publication* |
| **Substack Tags (5)** | `MCP Security`, `AI Engineering`, `AppSec`, `LLM Agents`, `DevSecOps` |
| **Dev.to Tags (max 4)** | `mcp`, `appsec`, `security`, `python` |

---

## 2. Platform Distribution & Submission Tracker

| Platform | Role | Status | Publication Date | Published URL | Notes |
|:---|:---|:---:|:---:|:---|:---|
| **Substack** | **Primary Home** | Ready | - | - | Set `canonical_url` here first; zero pipe tables in `article.md` |
| **Dev.to** | Cross-post #1 | Ready | - | - | Set `canonical_url` to Substack; tags: `mcp`, `appsec`, `security`, `python` |
| **Medium** | Cross-post #2 | Ready | - | - | Set `canonical_url` to Substack; no pipe tables; use `render_medium.py` |
| **Reddit (`r/mcp`)** | Community (`1x` only) | Ready | - | - | `Showcase` flair + inline `img/namespace-collision.png` + disclosure |
| **Hacker News** | **Skip** | Skipped | - | - | Per Wave 5 spread matrix (niche composition audit) |
| **LinkedIn / X** | Social | Ready | - | - | Attach `img/namespace-collision.png`; X `<= 280c` (`#MCP #AppSec`) |

---

## 3. Pre-Publication Quality Checklist (per `AGENT.md`)

- [x] Hook and TL;DR are in the first 150 words (`P1` config-union working scenario)
- [x] Top Author Origin Note right after TL;DR (linking `JMartynov/mcp-vulnerabilities`)
- [x] Follows [`plan.md`](plan.md) outline and strict pivot away from `#03`
- [x] Every CLI command and Python symbol verified against `mcp-vulnerabilities` `v1.8.33` / PyPI `1.8.34`
- [x] Stage 2 `labrunner` VM verification completed (`lab-n05`, `scenario_report.md`, terminal PNGs)
- [x] Only `JMartynov/mcp-fingerprints` and `JMartynov/mcp-vulnerabilities` promoted (≤ 3 mentions in body)
- [x] Alternative tools named fairly using [`comparison.md`](comparison.md) (verified non-archived on `2026-12-29`)
- [x] Honest limitations stated (static config scope, alphabetical tie-breaker, `MCP_PREFIX_*` runtime assumption, `.json.gz` wrapper quirk, unwired `audit.py` stub)
- [x] Counts carry `as of 2026-12-27` qualifiers
- [x] Extended Bottom Invitation Footer present at end of `article.md`
- [x] Step 8 Final Gemini Review completed across 3 separate rounds (`VERDICT: APPROVED`)

---

## 4. Stage 2 Gemini Review Log

- **Step 4 Pre-Draft Discussions (`pageId: 17`, `https://gemini.google.com/app/f28f4b407a4abe21`, Model: `Авто`):**
  - **Round 1 (Fact-Check):** Locked orthogonal framing vs. semantic scanners, identical-hash auth-scope caveat, alphabetical winner trap, and `MCP_PREFIX_*` wrapper requirement.
  - **Round 2 (Persona Fit):** Passed `P1 -> P10` and `P1 -> P2` Persona Swap Tests; tightened staging/golden-config hook and exact JSON diff fields.
  - **Round 3 (Style & Outline):** Locked 1,800-word structure, zero pipe tables, and 1:1 visual figure mapping.
- **Step 8 Final Review (`pageId: 18`, `https://gemini.google.com/app/68e76dc333c921eb`, Model: `Авто`, Date: `2026-12-29`):**
  - **Round 1 (Customer / Reader Interests, Hook & Structure — Attempt 1 of 3):** `VERDICT: APPROVED` (`0` blocking findings; `2` non-blocking notes—fenced `bash` blocks already present in `article.md` on disk, and required `AGENT.md` §4 footer preserved).
  - **Round 2 (Simple Readability, Style & Flow — Attempt 1 of 3):** `VERDICT: APPROVED` (`0` blocking findings; all `3` sentence-splitting polish suggestions in §3 and §5 applied to `article.md`).
  - **Round 3 (Technical Accuracy, Screenshots & Compliance — Attempt 1 of 3):** `VERDICT: APPROVED` (`attached: 4` PNGs pasted via in-browser `<canvas>` `ClipboardEvent("paste")`: `img/namespace-collision.png` `2400x1280`, `img/collision-audit.png` `1550x722`, `img/resolve-prefix.png` `1100x542`, `img/resolve-priority.png` `1136x578`; `0` blocking findings; `1` non-blocking note on `workspace_search` signature brevity in `namespace-collision.png`).
