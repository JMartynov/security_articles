# Publishing & Metadata — Article N10: Fuzzing MCP `tools/call` Schemas Without Leaking Host Secrets in Reproducers

## 1. Editorial Metadata

| Field | Value |
|:---|:---|
| **Article ID** | `N10` *(Candidate `#11`)* |
| **Title** | Fuzzing MCP `tools/call` Schemas Without Leaking Host Secrets in Reproducers |
| **Substack Subtitle** | "How deterministic seeded mutation fuzzing, ordered JSON-RPC frame correlation, and linear-time PEM redaction produce shareable MCP bug reports without leaking host secrets." (`169` chars, `<= 255`) |
| **Folder** | `engineering-approaches/25-seeded-mutation-fuzzing-redacted-reproducers/` |
| **Draft File** | [`article.md`](article.md) |
| **Plan File** | [`plan.md`](plan.md) |
| **Technical Background** | [`technical_background.md`](technical_background.md) |
| **Scenario Report** | [`scenario_report.md`](scenario_report.md) |
| **Comparison File** | [`comparison.md`](comparison.md) |
| **Primary Audience** | `P7: Offensive Security / AI Red Teamer` *(Secondary: `P3: Application Security (AppSec) Engineer`)* |
| **Target Word Count** | `~1,850 words` *(Final draft: `~1,550 words`)* |
| **Current Status** | `Ready` (`Planned` → `Draft` → `Review` → `Ready` → `Published`) |
| **Primary Platform** | `Dev.to` |
| **Canonical URL** | Dev.to post URL, set after first publication. |
| **Dev.to Tags (`<= 4`)** | `security`, `python`, `testing`, `mcp` |
| **Substack Tags (`5`)** | `appsec`, `fuzzing`, `python`, `mcp-security`, `red-team` |
| **HN Title (`<= 80` chars)** | `Seeded mutation fuzzing on MCP tools/call with redacted reproducers` (`67` chars) |
| **Reddit Target (`1x` only)** | `r/mcp` (`Showcase` flair + inline PNG `img/redacted-reproducer.png`) |
| **LinkedIn / X Blurb** | *Fuzz `tools/call` schemas and strip PEM/secrets before exporting public reproducer bundles.* `#Security #MCP` (`103` chars) |

---

## 2. Platform Distribution & Submission Tracker

| Platform | Order | Status | Publication Date | Published URL | Notes |
|:---|:---:|:---:|:---:|:---|:---|
| Dev.to | 1 (Primary) | Ready | - | - | Set canonical URL here first; max 4 tags (`security`, `python`, `testing`, `mcp`) |
| Substack | 2 (Cross-post) | Ready | - | - | Set `canonical_url`; zero pipe tables in `article.md` |
| Medium | 3 (Cross-post) | Ready | - | - | Use `scripts/publish/render_medium.py` + `canonical_url` |
| Reddit (`r/mcp`) | 4 | Ready | - | - | Strictly `1x` only; `Showcase` + inline PNG `img/redacted-reproducer.png` |
| Hacker News | 5 | Ready | - | - | Exact 67-char title above |
| LinkedIn / X | 6 | Ready | - | - | LinkedIn `<= 3,000c`; X `<= 280c`, max 2 hashtags |

---

## 3. Platform Formatting Guardrails

- **Dev.to:** Title `<= 128` chars; max 4 tags matching `^[a-z0-9]+$`.
- **Substack:** Subtitle `<= 255` chars; no Markdown pipe tables; no `<a><code>...</code></a>`; every code block tagged (`python`, `bash`, `json`); 5 `substack_tags` in YAML frontmatter.
- **Medium:** No pipe tables, no nested lists, no `<25`-char `<li>` traps; render via `scripts/publish/render_medium.py`.
- **Reddit (`r/mcp`):** `Showcase` flair + inline PNG (`img/redacted-reproducer.png`); keep self-promo `< 10%`.

---

## 4. Pre-Publication Quality Checklist (per `AGENT.md`)

- [x] Hook and TL;DR are in the first 150 words (third-person/hypothetical opener)
- [x] Top Author Origin Note and Bottom Extended Invitation Footer included
- [x] Follows [`plan.md`](plan.md) outline and Persona & Problem-Fit Card (`P7` / `P3`)
- [x] Every CLI command, symbol, and output verified against `mcp-vulnerabilities` (`v1.8.40`) + Stage 2 `labrunner` (`lab-n10`)
- [x] Every external fact/standard cited with verified URLs (`gh api` `archived: false` on `2026-12-29`) and `as of 2026-12-29` dates
- [x] Only `JMartynov/mcp-vulnerabilities` (3 mentions) and `JMartynov/mcp-fingerprints` (1 mention) promoted (`<= 3` mentions)
- [x] Alternative approaches/tools named fairly using [`comparison.md`](comparison.md) (`modelcontextprotocol/inspector`, `snyk/agent-scan`, `cisco-ai-defense/mcp-scanner`)
- [x] Honest limitations stated (custom token formats, benign `*_key` over-redaction, shallow schema mutation, `_depth > 20` fail-closed, 5,000-frame ring buffer cap)
- [x] Visual diagram `img/redacted-reproducer.png` + Stage 2 terminal screenshot `img/labrunner-redacted-reproducer.png` verified visually

---

## 5. Step 8 Gemini Review Log

- **Step 4 Pre-Draft Discussions (`2026-12-29`, Chrome Gemini `Авто` / `Auto`):**
  - **Round 1 (Fact-Check, session `5532e2512fc8db34`):** Confirmed deterministic RNG bounds, `_rpc_ids_equal` type hygiene, and linear-time `_redact_pem_blocks`; flagged `_depth > 20` fail-closed behavior, `*_key` over-redaction vs custom token blind spots, and framing `39` markers as redaction activations rather than completeness proof.
  - **Round 2 (Persona Fit, session `2e28335595b4cdb1`):** Passed Persona Swap Test (`>80%` breaks for `P10` CISO, `~65%` breaks for `P2` Feature Dev), locked `P7`/`P3` stack examples and 3-step Monday checklist.
  - **Round 3 (Style & Outline, session `2e28335595b4cdb1`):** Moved `img/redacted-reproducer.png` to end of Section 1 for visual pacing, kept `img/labrunner-redacted-reproducer.png` in Section 5, and enforced zero Markdown pipe tables.
- **Step 8 Final Review (`2026-12-29`, Chrome Gemini `Авто` / `Auto`):**
  - **Round 1 (Customer Value, Hook & Structure, session `712056b22f2db5e7`):**
    - *Attempt 1:* **`VERDICT: APPROVED`** (applied 2 `NON-BLOCKING` polish edits: tightened Author's Note and added top-level schema scope note in Section 2).
  - **Round 2 (Readability, Style & Flow, session `4361f53e43bfd26d`):**
    - *Attempt 1:* `VERDICT: CHANGES_REQUIRED` (split 30–45 word sentences in Sections 2, 3, and 6 Step 2; added concrete payloads/scenarios at top of Sections 2–4; removed rhetorical question in Section 4; pasted full verbatim Section 5).
    - *Attempt 2:* **`VERDICT: APPROVED`**.
  - **Round 3 (Technical Accuracy, Screenshots & Compliance, sessions `c0c5c761f00a4b93` & `785041f1a1caaaeb` — with both `img/redacted-reproducer.png` and `img/labrunner-redacted-reproducer.png` attached via in-browser `<canvas>` `ClipboardEvent` paste):**
    - *Attempt 1:* `VERDICT: CHANGES_REQUIRED` (aligned Stage 4 label in `img/redacted-reproducer.svg` -> `mcp-vulnerabilities/fuzz-report/v1` and re-rendered `img/redacted-reproducer.png`; attached full 126-col wrapped terminal output).
    - *Attempt 2:* **`VERDICT: APPROVED`** (two `NON-BLOCKING` notes: mid-token wrap on `***REDACTED***` at 126 cols and repo artifact parity verified locally against `article.md`, `scenario_report.md`, and `technical_background.md`).
