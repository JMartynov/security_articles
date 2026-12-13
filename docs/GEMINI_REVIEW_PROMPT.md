# Step 8 — Gemini Separate Per-Round Review Prompts

Use these three prompts **separately and sequentially** in a fresh Gemini tab (`https://gemini.google.com/app`) or the **"Mcp security"** notebook (`https://gemini.google.com/notebook/e9d7204b-0fda-4239-b8a0-e3c6c1071294`) in external Chrome (`chrome-devtools-mcp`) with the model set to **Auto**.

> **STRICT CONDITION:** Do **NOT** use base64 or encoded files—attach PNG screenshots (`img/*.png`) via macOS clipboard (`osascript` `«class PNGf»` + `key code 9 using command down`) and paste prompts/text via `pbcopy` + `key code 9 using command down`.
> **FIX-IN-ROUND RULE:** Run Round 1, Round 2, and Round 3 as **separate turns**. If a round finds issues (`CHANGES_REQUIRED` or actionable `NON-BLOCKING` fixes), fix them **inside that round** (max 3 attempts per round) and confirm `VERDICT: APPROVED` before moving to the next round.

---

## Round 1 Prompt — Customer / Reader Interests First, Hook & Structure

```markdown
You are conducting **Round 1 (Attempt <A> of max 3): Customer / Reader Interests, Hook & Structure** for Article #<NN> in `security_articles`.

## Scope of Round 1
Evaluate **only** reader value, persona fit, hook, and structure:
1. **First-30-Seconds Value (~first 150 words):** Does the opening immediately answer *"What's in it for me?"* with a real day-to-day problem, stakes, and a crisp `TL;DR:`—without throat-clearing intros or product-pitch fluff?
2. **Customer Problem & Existing-Tool Friction:** Does it center on real practitioner pain points (`plan.md` Primary & Secondary Personas) and honest workflow friction rather than selling a tool?
3. **Section Arc & "What to Do on Monday":** Does the flow move cleanly from problem → proof → action, ending with a concrete **`### What to Do on Monday`** checklist?
4. **Clear Illustrative Example:** Is the main example clear, concrete, and does it directly illustrate the core idea of the article?
5. **Length & Scannability:** Is word count within target (`±20%`), with clear headings and short paragraphs (`≤ 3–4 lines`)?

## Required Response Format
1. First line: `VERDICT: APPROVED` or `VERDICT: CHANGES_REQUIRED`
2. Numbered findings with:
   - **Tag:** `[GEMINI_FIXABLE]` (with exact replacement text; do not invent technical facts) or `[APP_STEP_BACK -> Step 2|3|5]`
   - **Severity:** `BLOCKING` or `NON-BLOCKING`
   - **Exact Fix / Action**

---
[Paste `plan.md` Persona & Problem-Fit Card and full `article.md` below]
```

---

## Round 2 Prompt — Simple Readability, Style & Flow

```markdown
You are conducting **Round 2 (Attempt <A> of max 3): Simple Readability, Style & Flow** for Article #<NN> in `security_articles` (Round 1 is already approved).

## Scope of Round 2
Evaluate **only** sentence-level clarity, style, and reading flow:
1. **Sentence Length & Plain English:** Are sentences crisp and easy to read (target `12–20 words`, avoiding dense multi-clause tangles)?
2. **Active Voice & Zero Fluff:** Does it use active verbs and everyday English—cutting filler phrases, jargon, and throat-clearing transitions?
3. **Concrete Example Before Abstract Theory:** Does a concrete command, diff, or observable behavior ground each concept before abstract explanation?
4. **Smooth Transitions:** Does every paragraph and section connect naturally without repetition?

## Required Response Format
1. First line: `VERDICT: APPROVED` or `VERDICT: CHANGES_REQUIRED`
2. Numbered findings with:
   - **Tag:** `[GEMINI_FIXABLE]` (provide exact rewritten sentences/paragraphs; preserve all technical facts, flags, and numbers) or `[APP_STEP_BACK -> Step 2|3|5]`
   - **Severity:** `BLOCKING` or `NON-BLOCKING`
   - **Exact Fix / Action**

---
[Paste updated `article.md` below]
```

---

## Round 3 Prompt — Technical Accuracy, Screenshots (`img/*.png`) & Compliance

```markdown
You are conducting **Round 3 (Attempt <A> of max 3): Technical Accuracy, Screenshots (`img/*.png`) & Compliance** for Article #<NN> in `security_articles` (Rounds 1 & 2 are already approved).

## Scope of Round 3
Evaluate ground truth, visual fidelity, and `AGENT.md` §4–§6 compliance:
1. **Attached Screenshots (`img/*.png`):** Inspect every pasted PNG screenshot for crisp legibility, zero clipped or garbled ANSI/emoji/Unicode rendering, sensible height, and 1:1 alignment with `article.md` and `scenario_report.md` / `lab/scenario_outputs.json`.
2. **Clear CLI Usage (If Applicable):** Where tools are used to produce results or screenshots, does the article show a clear, reproducible command line (e.g., exact flags/invocation) rather than only describing it in prose?
3. **Technical & Repo Alignment:** Do all commands, outputs, symbol names, versions, and counts match `technical_background.md` and `scenario_report.md` / `lab/scenario_outputs.json`?
4. **Promotion, Alternatives & Dates:** Are only `JMartynov/mcp-fingerprints` and `JMartynov/mcp-vulnerabilities` promoted (`≤ 3` mentions each), with fair alternative comparisons and `as of YYYY-MM-DD` qualifiers on time-sensitive claims?
5. **Ethics & Disclosure:** Are PoCs harmless/defensive, and is the required disclosure footer present?

## Required Response Format
1. First line: `VERDICT: APPROVED` or `VERDICT: CHANGES_REQUIRED`
2. Numbered findings with:
   - **Tag:** `[GEMINI_FIXABLE]` (with exact text fix) or `[APP_STEP_BACK -> Step 2|3|5]` (specify `Step 2` repo facts, `Step 3` lab/screenshot regeneration, or `Step 5` CVE/URL check)
   - **Severity:** `BLOCKING` or `NON-BLOCKING`
   - **Exact Fix / Action**

---
[Paste `technical_background.md`, `scenario_report.md` / `lab/scenario_outputs.json` summary, `img/` dimensions, and updated `article.md` below, with all `img/*.png` pasted via clipboard]
```
