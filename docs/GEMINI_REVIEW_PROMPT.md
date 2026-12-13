# Step 8 — Gemini Final Review Prompt Template

Use this prompt in the **"Mcp security"** Gemini notebook (`https://gemini.google.com/notebook/e9d7204b-0fda-4239-b8a0-e3c6c1071294`) in external Chrome (`chrome-devtools-mcp`) with the model set to **Auto**. **STRICT CONDITION:** Do **NOT** use base64 or encoded files—attach all screenshots referenced in `article.md` (`img/*.png`) via real macOS clipboard image copy/paste (`osascript` `«class PNGf»` + `Cmd+V`) and paste the prompt via `pbcopy` + `Cmd+V`.

---

```markdown
You are conducting the **Step 8 Final Review (Iteration <N> of max 3)** for Article #<NN> in `security_articles`.

## How Our Review Loop Works
Our publishing pipeline runs a bounded review-fix loop (maximum 3 iterations):
1. We submit the full `article.md`, `plan.md` (`Persona & Problem-Fit Card`), `technical_background.md`, `scenario_report.md` / `lab/` details, `AGENT.md` rules (§2–§6), and **all attached PNG screenshots (`img/*.png`)**.
2. You evaluate the article and screenshots and classify **every** finding by **who fixes it**:
   - **`[GEMINI_FIXABLE]`**: Issues you can fix directly (prose clarity, 12–20 word sentence tightening, headings, hook/TL;DR in first 150 words, structure, persona fit, or wording). For every `[GEMINI_FIXABLE]` item, provide the **exact rewritten text or replacement block** so we can apply it immediately.
   - **`[APP_STEP_BACK -> Step N]`**: Issues you **cannot** fix by yourself because they require re-running our local pipeline/app:
     - `Step 2`: Repo facts, versions, symbol names, or counts in `technical_background.md`
     - `Step 3`: Lab script (`lab/`), CLI flags, observed tool outputs (`scenario_report.md`), or regenerating/cropping/fixing attached screenshots (`img/*.png` via `labrunner` / `pyte`)
     - `Step 5`: External CVE, advisory, or GitHub URL verification
     For every `[APP_STEP_BACK -> Step N]` item, state clearly why our local pipeline must fix it, which step (`Step 2`, `Step 3`, or `Step 5`) we must step back to, and what must be re-run before we loop back to you.
3. If `CHANGES_REQUIRED`, we apply `[GEMINI_FIXABLE]` edits directly, step back to `Step N` for any `[APP_STEP_BACK]` items (regenerating outputs/screenshots and looping forward), and re-submit the updated materials and screenshots for the next iteration (up to 3 iterations total).

## What to Verify
1. **Attached Screenshots (Visual Check):** Verify every attached PNG (`img/*.png`) for crisp legibility, zero clipped or garbled ANSI/emoji/Unicode rendering, appropriate vertical length, and exact alignment with the commands and outputs shown in `article.md`.
2. **Style & Structure (`AGENT.md` §2):** Short, human-readable sentences (12–20 words), short paragraphs (≤ 3–4 lines), hook + TL;DR within the first 150 words, target word count (±20%).
3. **Persona Fit (`AGENT.md` §3 & `plan.md`):** Stack-locked examples, realistic existing-tool friction, and concrete "What to Do on Monday" steps for the Primary & Secondary Personas.
4. **Promotion, Fact-Checking & Ethics (`AGENT.md` §4–§6):** Only `JMartynov/mcp-fingerprints` and `JMartynov/mcp-vulnerabilities` promoted (≤ 3 mentions), fair alternative comparison, `as of YYYY-MM-DD` qualifiers, harmless PoCs, and disclosure footer present.

## Required Response Format
1. Start with exactly one verdict line:
   - `VERDICT: APPROVED` (if no blocking issues remain)
   - `VERDICT: CHANGES_REQUIRED` (if any blocking issue remains)
2. List numbered findings. Each finding MUST include:
   - **Tag:** `[GEMINI_FIXABLE]` or `[APP_STEP_BACK -> Step 2|3|5]`
   - **Severity:** `BLOCKING` or `NON-BLOCKING`
   - **Exact Fix / Action:** Either the exact rewritten text (for `[GEMINI_FIXABLE]`) or the exact upstream step & re-run instruction (for `[APP_STEP_BACK]`).

---
[Paste `plan.md` Persona & Problem-Fit Card, `technical_background.md` key facts, `scenario_report.md` / `lab/` summary, `img/` dimensions, and full `article.md` below]
```
