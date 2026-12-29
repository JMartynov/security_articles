# Publishing & Metadata — Article N04: Catching Canonicalizer & Tokenizer Drift With Hypothesis + tiktoken Oracles

## 1. Editorial Metadata

| Field | Value |
|:---|:---|
| **Article ID** | `N04` *(Candidate `#12`)* |
| **Title** | Catching Canonicalizer & Tokenizer Drift With Hypothesis + tiktoken Oracles |
| **Substack Subtitle** | "How paired invariance and distinguishability properties plus a tiktoken differential oracle catch canonicalizer bugs that pass golden-file tests." (`144` chars, `<= 255`) |
| **Folder** | `engineering-approaches/22-differential-fuzzing-hypothesis-tiktoken/` |
| **Draft File** | [`article.md`](article.md) |
| **Plan File** | [`plan.md`](plan.md) |
| **Technical Background** | [`technical_background.md`](technical_background.md) |
| **Scenario Report** | [`scenario_report.md`](scenario_report.md) |
| **Comparison File** | [`comparison.md`](comparison.md) |
| **Primary Audience** | `P3: Application Security (AppSec) Engineer` *(Secondary: `P8: Open-Source MCP Server Maintainer`)* |
| **Target Word Count** | `~1,900 words` *(Final draft: `~1,640 words`)* |
| **Current Status** | `Ready` (`Planned` → `Draft` → `Review` → `Ready` → `Published`) |
| **Primary Platform** | `Substack` |
| **Canonical URL** | Substack post URL, set after first publication. |
| **Substack Tags (`5`)** | `appsec`, `fuzzing`, `python`, `llm-security`, `testing` |
| **Dev.to Tags (`<= 4`)** | `python`, `security`, `testing`, `ai` |
| **HN Title (`<= 80` chars)** | `Differential fuzzing canonicalizers with Hypothesis and tiktoken` (`64` chars) |
| **Reddit Target (`1x` only)** | `r/cybersecurity` *(no inline PNG; `1x/wk` rule; problem-first framing)* |
| **LinkedIn / X Blurb** | *Diff tiktoken boundaries and homoglyphs against canonical hashes before drift hits policy.* `#Fuzzing #AI` (`103` chars) |

---

## 2. Platform Distribution & Submission Tracker

| Platform | Order | Status | Publication Date | Published URL | Notes |
|:---|:---:|:---:|:---:|:---|:---|
| Substack | 1 (Primary) | Ready | - | - | Set canonical URL here first; zero pipe tables in `article.md` |
| Medium | 2 (Cross-post) | Ready | - | - | Use `scripts/publish/render_medium.py` + `canonical_url` |
| Dev.to | 3 (Cross-post) | Ready | - | - | Max 4 lowercase alphanumeric tags + `canonical_url` |
| Hacker News | 4 | Ready | - | - | Exact 64-char title above |
| Reddit (`r/cybersecurity`) | 5 | Ready | - | - | Strictly `1x` only, no inline PNG upload (link GitHub PNG URL), `<= 1x/wk` |
| LinkedIn / X | 6 | Ready | - | - | LinkedIn `<= 3,000c`; X `<= 280c`, max 2 hashtags |

---

## 3. Platform Formatting Guardrails

- **Substack:** Subtitle `<= 255` chars; no Markdown pipe tables (verified zero pipe tables in `article.md`); no `<a><code>...</code></a>`; every code block tagged (`python`, `bash`, `text`); 5 `substack_tags` in YAML frontmatter.
- **Medium:** No pipe tables, no nested lists, no `<25`-char `<li>` traps; render via `scripts/publish/render_medium.py`.
- **Dev.to:** Title `<= 128` chars; max 4 tags matching `^[a-z0-9]+$`.
- **Reddit (`r/cybersecurity`):** Zero inline PNG uploads; link verified GitHub `blob/main/...` screenshot URLs if visual reference is needed; keep self-promo `< 10%`.

---

## 4. Pre-Publication Quality Checklist (per `AGENT.md`)

- [x] Hook and TL;DR are in the first 150 words (third-person/hypothetical opener)
- [x] Top Author Origin Note and Bottom Extended Invitation Footer included
- [x] Follows [`plan.md`](plan.md) outline and Persona & Problem-Fit Card (`P3` / `P8`)
- [x] Strictly distinct from `#18` (Unicode scrubbing) and `E15` (permutation fuzzing)
- [x] Every CLI command, symbol, and output verified against `mcp-fingerprints` + Stage 2 `labrunner` (`lab-n04`)
- [x] Every external fact/standard cited with verified URLs (`HTTP 200` on `2026-12-27`) and `as of 2026-12-27` dates
- [x] Only `JMartynov/mcp-fingerprints` (2 mentions) and `JMartynov/mcp-vulnerabilities` (1 mention) promoted (`<= 3` mentions)
- [x] Alternative approaches/tools named fairly using [`comparison.md`](comparison.md) (`snyk/agent-scan`, `cisco-ai-defense/mcp-scanner`)
- [x] Honest limitations stated (Hypothesis budget, `cl100k_base` scope, structural vs semantic, offline skip trap)
- [x] Visual diagram `img/oracle-drift-map.png` + Stage 2 terminal screenshot `img/labrunner-differential-oracle.png` verified visually in Round 3

---

## 5. Step 8 Gemini Review Log

- **Step 4 Pre-Draft Discussions (`2026-12-27`, Chrome Gemini `Авто` / `Auto`, session `37cccfb054a0d93d`):**
  - **Round 1 (Fact-Check):** Flagged 8 intervals in `STEALTH_UNICODE_RE` (corrected from 7), qualifying `_CONFUSABLES` as a curated subset inspired by UTS #39, documenting the `skeletonize_instruction_text` pipeline order, and highlighting the offline `pytest.skip()` CI hazard.
  - **Round 2 (Persona Fit):** Verified Persona Swap Test (`P3` / `P8`), tightened 3-sentence hook, added explicit Boundary Callout bullets vs `#18` / `E15`, and upgraded Monday Step 2 with explicit diff-review (`--accept-diff`).
  - **Round 3 (Style & Outline):** Locked ~1,900-word budget, zero pipe tables, code-first transitions, and deduplicated scanner mentions.
- **Step 8 Final Review (`2026-12-27`, Chrome Gemini `Авто` / `Auto`):**
  - **Round 1 (Customer Value, Hook & Structure):**
    - *Attempt 1:* `VERDICT: CHANGES_REQUIRED` (4 `[GEMINI_FIXABLE]` `NON-BLOCKING`: split Section 1 prose paragraph, tighten Origin Note, add `### What to Do on Monday` + `Before -> After` line, add dual-digest rationale in Section 3).
    - *Attempt 2:* **`VERDICT: APPROVED`**.
  - **Round 2 (Readability, Style & Flow):**
    - *Attempt 1:* `VERDICT: CHANGES_REQUIRED` (4 `[GEMINI_FIXABLE]` `NON-BLOCKING`: tighten Section 2 `description_hash` bullet, tighten Section 3 transition, split 39-word Section 4 VM sentence, tighten Section 6 Step 3 active imperative).
    - *Attempt 2:* **`VERDICT: APPROVED`**.
  - **Round 3 (Technical Accuracy, Screenshots & Compliance — with `img/oracle-drift-map.png` & `img/labrunner-differential-oracle.png` attached via native clipboard `«class PNGf»` + `Cmd+V`):**
    - *Attempt 1:* **`VERDICT: APPROVED`**. Both PNGs verified legible and unclipped; all counts, symbols, versions, dates (`as of 2026-12-27`), promotions, alternatives, and disclosure verified. Single `NON-BLOCKING` caption note (`HYPOTHESIS_STORAGE_DIRECTORY=/tmp/hyp_cache` exported prior to capture) applied directly under `img/labrunner-differential-oracle.png` in `article.md`.
