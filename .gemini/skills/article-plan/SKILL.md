---
name: article-plan
description: Plan a new technical article and scaffold its full accompanying document bundle (plan.md, technical_background.md, scenario_report.md, publishing.md, img/, lab/) in security_articles. Supports both existing MCP tracks and the engineering-approaches track, embeds third-person framing and multi-platform formatting guardrails, and registers the entry in docs/ARTICLE_EXECUTION_PLAN.md.
---

# Article Planning & Scaffolding Skill

Use this skill whenever starting a new article or adding planned articles to `security_articles`. It standardizes track placement, execution-plan registration, the full accompanying document bundle, editorial/persona guardrails, and optional pre-draft Gemini outline validation.

---

## 1. Track Placement & Execution Plan Registration

Choose the track that matches the article's focus:

1. **MCP Usage & Security Tracks (`mcp-fingerprints/` or `mcp-vulnerabilities/`)**
   - Folder: `<repo>/<NN-slug>/` (matching existing `#01`–`#32` entries in `docs/ARTICLE_EXECUTION_PLAN.md`).
   - Focus: Solving concrete practitioner problems with MCP security, auditing, and vulnerability management.
2. **Engineering Approaches Track (`engineering-approaches/`)**
   - Folder: `engineering-approaches/<NN-slug>/` (e.g., `engineering-approaches/01-subprocess-pipe-deadlock-testing/`).
   - Focus: Reusable software engineering, testing, CI/CD, data-pipeline, and vulnerability-research patterns (*"How did we build this? Why is this approach good? What are the benefits?"*) rather than tool-usage tutorials or language-level syntax tricks.
   - Register the article in a dedicated **Engineering Approaches Track** section in `docs/ARTICLE_EXECUTION_PLAN.md` (keeping `#01`–`#32` MCP articles cleanly separated from `E01`+ engineering-approach articles).

---

## 2. Accompanying Document Bundle (Full Article #01 Structure)

Every planned article folder MUST scaffold the full bundle below (matching `mcp-fingerprints/01-fingerprinting-shadow-mcp/`):

```text
<track>/<NN-slug>/
├── plan.md                  # Persona card, hook, outline, framing & platform guardrails
├── technical_background.md  # Verified codebase facts, file paths, versions, benchmarks
├── scenario_report.md       # Reproducible lab/benchmark environment, commands, raw outputs
├── publishing.md            # Target platforms, metadata, pre-pub checklist, Step 8 review log
├── img/                     # Diagrams/screenshots (.png + .svg)
├── lab/                     # Reproducible scripts + observed_outputs.md
└── comparison.md            # (Optional) Feature/approach matrix vs. alternatives
```

### Required `plan.md` Template

```markdown
# Plan — Article #<ID>: <Working Title>

- **Article ID:** `#<ID>`
- **Track & Directory:** `<track>/<NN-slug>/`
- **Target Audience:** `<Primary Persona from PERSONAS.md>` *(Secondary: `<Secondary Persona>`)*
- **Target Length:** `~1,800 words` (or `<N>` words)
- **Target Platforms:** `Medium`, `Substack`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `<Exact repo(s), modules, tests, workflows>`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `<Persona>`
- **Kind of People & Stack:** `<Roles, tools, environment>`
- **Working Scenario:** `<Realistic third-person or hypothetical scenario>`
- **Active Task / Goal:** `<What the reader is trying to achieve this week>`
- **Current Workflow & Pain Points:** `<Why the naive approach breaks>`
- **How This Article Resolves It:** `<Core engineering/research mechanism>`
- **Concrete Before → After:**
  - **Before:** `<Failure mode / bottleneck>`
  - **After:** `<Measurable engineering/security payoff>`

---

## 1. Core Idea & Value for Readers
<2–3 sentences on the transferable pattern and why any developer/security engineer benefits.>

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)
> "<Opening hook>"
- **Framing Check:** Must NOT invent first-person anecdotes ("I counted...", "I noticed...") for events that never happened to the author. Use explicit hypotheticals (*"Imagine an endpoint engineer..."*, *"Consider a platform team..."*) or cite real published incidents/articles with verified URLs.

## 3. Section-by-Section Outline
1. <Problem & failure mode>
2. <Why naive fixes fail>
3. <Core architecture / mechanism (with exact file/test/workflow pattern)>
4. <Trade-offs, edge cases, and verification>
5. <Takeaways / Monday-morning checklist>

## 4. Multi-Platform Formatting Pre-Check
- **Medium (`medium-publish`):** No Markdown pipe tables, no nested `<ul>`/`<ol>`, no `<pre><code>` assumptions without `render_medium.py` conversion, avoid `>=` / short `<25`-char `<li>` traps.
- **Substack (`substack-publish`):** Subtitle `<= 255` chars, no tables, no `<a><code>...</code></a>` links.
- **Dev.to (`devto-publish`):** Title `<= 128` chars, max 4 lowercase alphanumeric tags (`^[a-z0-9]+$`).
- **HN / Reddit (`hn-reddit-publish`):** HN title `<= 80` chars; Reddit supports GFM tables and fenced code.
- **Social (`social-publish`):** LinkedIn `<= 3,000` chars; X `<= 280` chars per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference
- **Source / Promoted Repos (`<= 3` mentions max):** `JMartynov/mcp-fingerprints`, `JMartynov/mcp-vulnerabilities`
- **Public Source & Demo URLs:** Because `JMartynov/security_articles`, `JMartynov/mcp-fingerprints`, and `JMartynov/mcp-vulnerabilities` are public, all `lab/` demo scripts must be committed to `security_articles` and linked in `article.md` via full `https://github.com/JMartynov/<repo>/blob/main/<path>` URLs alongside every mentioned `mcp-fingerprints` / `mcp-vulnerabilities` source file (plain link text without backticks inside `[...]`).
- **External References / Standards:** `<RFCs, OSV 1.6.0, Sigstore, DuckDB, etc.>`

## 6. Local Files in This Article Folder
- `plan.md` — This editorial plan.
- `technical_background.md` — Verified technical dossier from live repositories.
- `scenario_report.md` — Reproducible scenario/benchmark report and raw outputs.
- `lab/` — Runnable reproduction scripts and `observed_outputs.md`.
- `img/` — Diagrams and terminal/UI screenshots (`.png` + `.svg`).
- `publishing.md` — Platform metadata, submission tracker, and Step 8 review log.
```

---

## 3. Workflow Steps

1. **Confirm Topic & Anchor:** Verify exact source files, tests, workflows, or benchmarks in the target repo(s) before writing `plan.md` and `technical_background.md`. Never fabricate counts, timings, or URLs; attach `as of YYYY-MM-DD` qualifiers to volatile metrics.
2. **Register in Execution Plan:** Add or update the row in `docs/ARTICLE_EXECUTION_PLAN.md` with status `Planned` / `Not Done`.
3. **Scaffold Folder & Files:** Create `<track>/<NN-slug>/` with `plan.md`, `technical_background.md`, `scenario_report.md`, `publishing.md`, `img/`, and `lab/`.
4. **Optional Gemini Outline Sanity Check (Flagship Articles):**
   - For high-priority / flagship articles, optionally send the drafted `plan.md` (Hook, Persona Card, Section Outline) to Gemini in Chrome via `.gemini/skills/gemini-chrome-devtools/SKILL.md` to stress-test reader appeal and non-obviousness before drafting `article.md`.
   - Reserve the full **Step 8 Final Review** (`docs/GEMINI_REVIEW_PROMPT.md`) for the completed `article.md` + `img/*.png` screenshots.
5. **Hand Off to Authoring & Publishing:** Only after `plan.md` and `technical_background.md` are complete and verified, draft `article.md` (including the **Top Origin Note** right after the `TL;DR`, the **Extended Bottom Invitation Footer** at the end per `AGENT.md` §2 & §4, and **5 high-value Substack tags** in YAML `substack_tags`), run Step 8 review, and convert/stage per platform using `scripts/publish/render_*.py` and the platform publishing skills (`medium-publish`, `devto-publish`, `substack-publish`, `hn-reddit-publish`, `social-publish`). Never auto-publish on any platform.
