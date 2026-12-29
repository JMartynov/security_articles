# Publishing & Metadata — Article N01: Why 127.0.0.1 Is Not a Trust Boundary: Locking Down Localhost AI Bridges

## 1. Editorial Metadata

| Field | Value |
|:---|:---|
| **Article ID** | `N01` *(Candidate #2 in `reports/NEW_ARTICLE_CANDIDATES_TOP10_2026-12-27.md`)* |
| **Title (Primary / Substack / Dev.to / Medium)** | Why 127.0.0.1 Is Not a Trust Boundary: Locking Down Localhost AI Bridges |
| **Hacker News Title (`<= 80` chars)** | Hardening localhost AI bridges against cross-origin command execution *(67 chars)* |
| **Folder** | `mcp-vulnerabilities/39-hardening-localhost-ai-bridges/` |
| **Draft File** | [`article.md`](article.md) |
| **Plan File** | [`plan.md`](plan.md) |
| **Technical Background** | [`technical_background.md`](technical_background.md) |
| **Comparison File** | [`comparison.md`](comparison.md) |
| **Scenario Report** | [`scenario_report.md`](scenario_report.md) |
| **Primary Persona** | `P3: Application Security (AppSec) Engineer` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)* |
| **Target Word Count** | ~1,800 words (`1,764` body words / `1,860` total words) |
| **Current Status** | `Ready` (`Planned` → `Draft` → `Review` → `Ready` → `Published`) |
| **Canonical URL** | `-` *(Substack primary once published)* |
| **Substack Tags (5)** | `AppSec`, `AI Security`, `Model Context Protocol`, `Browser Security`, `Python` |
| **Dev.to Tags (max 4, `^[a-z0-9]+$`)** | `appsec`, `security`, `mcp`, `python` |
| **Social Copy (X, `<= 280` chars, max 2 tags)** | Browser tabs can hit 127.0.0.1. Enforce strict Origin tuples, Host header checks, challenge suppression, and explicit opt-in flags before any local bridge spawns CLIs. #AppSec #MCP |

---

## 2. Platform Distribution & Submission Tracker

| Platform | Role | Status | Publication Date | Published URL | Notes / Platform Rules |
|:---|:---|:---:|:---:|:---|:---|
| Substack | Primary Home | Planned | - | - | Subtitle `<= 255` chars; convert tables to PNG/bullets via `render_substack.py`; no `<a><code>` |
| Dev.to | Cross-post #1 | Planned | - | - | Title `<= 128` chars; set `canonical_url` to Substack; 4 lowercase tags |
| Medium | Cross-post #2 | Planned | - | - | Set `canonical_url` to Substack; convert tables via `render_medium.py`; no nested lists |
| Hacker News | Aggregator | Planned | - | - | Title: `Hardening localhost AI bridges against cross-origin command execution` (`67c`) |
| Reddit (`r/cybersecurity`) | Community (`1x`) | Planned | - | - | No inline PNG upload (link GitHub `blob/main/...` if needed); problem-first; `<10%` promo; `<= 1x/week` |
| LinkedIn / X | Social | Planned | - | - | LinkedIn `<= 3,000` chars; X `<= 280` chars, max 2 hashtags; attach `img/bridge-origin-gate.png` |

---

## 3. Pre-Publication Quality Checklist (per `AGENT.md`)

- [x] Hook and TL;DR are in the first 150 words (2-sentence failure-mode hook, no fabricated "I" stories)
- [x] Top Author Origin Note right after TL;DR linking `JMartynov/mcp-vulnerabilities`
- [x] Follows [`plan.md`](plan.md) `Persona & Problem-Fit Card` (`P3` / `P9`) and passes Persona Swap Test
- [x] Every CLI command, flag, and code symbol verified against current `mcp-vulnerabilities` repo (`technical_background.md`)
- [x] Live `labrunner` zero-mount scenario run and recorded in `scenario_report.md` with terminal screenshots (`img/`)
- [x] `img/bridge-origin-gate.svg` and `img/bridge-origin-gate.png` included and verified
- [x] Every external fact and CVE (`CVE-2025-49596`, `CVE-2026-62863`, `CVE-2026-77363`, `CVE-2026-95855`, `CVE-2026-77283`) verified
- [x] Only `JMartynov/mcp-fingerprints` and `JMartynov/mcp-vulnerabilities` promoted (`<= 3` mentions)
- [x] Parallel tools named fairly using [`comparison.md`](comparison.md)
- [x] Honest limitations stated clearly (non-browser local processes, default `localhost:*` trust when `allow_stdio_spawn=False`, CLI flag scope)
- [x] All PoCs harmless (local loopback only, no external targets or secrets)
- [x] Volatile counts carry `as of 2026-12-27` qualifier
- [x] Extended Bottom Invitation Footer present at the bottom of `article.md`

---

## 4. Step 8 Gemini Review Log

- **Step 4 Pre-Draft Rounds 1–3 (`gemini.google.com/app`, model `Auto`, session `c40006a4e15ec58e`):**
  - Round 1 (Fact-Check): Surfaced `Origin: null` scheme rejection, pre-dispatch `OPTIONS` and `/ws/live` checks, Chromium LNA framing, `/health` & `/api/v1/scan` unauthenticated exposure, and explicit `1.8.33` PyPI vs `main` (`7f007729`) callout.
  - Round 2 (Persona Fit `P3`/`P9`): Tuned PR-review hook (explicit hypothetical framing per `AGENT.md` §2), why SAST/unit tests miss browser-to-loopback bugs, Persona Swap Test (>70% breaks for `P10`/`P2`), and concrete 5-min / 30-min / ongoing Monday steps.
  - Round 3 (Style & Outline): Locked 5-section ~1,800-word structure, image placement, flat bullet formatting, and 4-column comparison matrix.
- **Step 8 Final Review (`gemini.google.com/app`, model `Auto`, session `628384e7a7e7784c`):**
  - **Round 1 (Attempt 1/3 — Reader Value, Hook & Structure):** `VERDICT: APPROVED` (zero blocking issues).
  - **Round 2 (Attempt 1/3 — Readability, Style & Flow):** `VERDICT: APPROVED` (applied non-blocking sentence-splitting polish to Gate 5 and Section 4 opening in `article.md`).
  - **Round 3 (Attempt 1/3 — Technical Accuracy, 3 Clipboard PNGs & Compliance):** `VERDICT: APPROVED` (all 3 PNGs — `img/bridge-origin-gate.png` `2560x1480`, `img/bridge-cli-guardrails.png` `1226x434`, `img/bridge-probe-lab.png` `1136x272` — pasted via macOS clipboard `«class PNGf»` + `Cmd+V`, `attached === 3` verified, zero blocking or alignment issues).
