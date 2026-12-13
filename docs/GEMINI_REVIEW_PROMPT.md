# Step 8 — Gemini Final Review Prompt Template

Use this prompt in the **"Mcp security"** Gemini notebook (`https://gemini.google.com/notebook/e9d7204b-0fda-4239-b8a0-e3c6c1071294`) in external Chrome (`chrome-devtools-mcp`) with the model set to **Auto**. **STRICT CONDITION:** Do **NOT** use base64 or encoded files—attach all screenshots referenced in `article.md` (`img/*.png`) via real macOS clipboard image copy/paste (`osascript` `«class PNGf»` + `Cmd+V`) and paste the prompt via `pbcopy` + `Cmd+V`.

```markdown
You are conducting the **Step 8 Final Review (Iteration <N> of max 3)** for Article #<NN> in `security_articles`.

## How Our Review Loop Works
Our publishing pipeline runs a bounded review-fix loop (maximum 3 iterations):
1. We submit the full `article.md`, `plan.md` (`Persona & Problem-Fit Card`), `technical_background.md`, `scenario_report.md` / `lab/` details, `AGENT.md` rules (§2–§6), and **all attached PNG screenshots (`img/*.png`)**.
2. You evaluate the article across **three dedicated rounds** (below) and classify **every** finding by **who fixes it**:
   - **`[GEMINI_FIXABLE]`**: Issues you can fix directly in prose, structure, readability, or framing (hook/TL;DR, reader value, 12–20 word tightening, active plain English, concrete-before-abstract flow, headings, or wording). For every `[GEMINI_FIXABLE]` item, provide the **exact rewritten text or replacement block** so we can apply it immediately. Do **not** invent new technical claims, flags, counts, or file paths during prose rewrites.
   - **`[APP_STEP_BACK -> Step N]`**: Issues you **cannot** fix by yourself because they require re-running our local pipeline/app:
     - `Step 2`: Repo facts, versions, symbol names, or counts in `technical_background.md`
     - `Step 3`: Lab script (`lab/`), CLI flags, observed tool outputs (`scenario_report.md`), or regenerating/cropping/fixing attached screenshots (`img/*.png` via `labrunner` / `pyte`)
     - `Step 5`: External CVE, advisory, or GitHub URL verification
     For every `[APP_STEP_BACK -> Step N]` item, state clearly why our local pipeline must fix it, which step (`Step 2`, `Step 3`, or `Step 5`) we must step back to, and what must be re-run before we loop back to you.
3. If `CHANGES_REQUIRED`, we apply `[GEMINI_FIXABLE]` edits directly, step back to `Step N` for any `[APP_STEP_BACK]` items (regenerating outputs/screenshots and looping forward), and re-submit the updated materials and screenshots for the next iteration (up to 3 iterations total).

## Dedicated Three-Round Review Protocol
Evaluate the submission in order through these three distinct rounds so every dimension gets focused attention:

### Round 1: Customer / Reader Interests First, Hook & Structure
Focus on what the reader (customer/practitioner) cares about most:
- **First-30-Seconds Value (~first 150 words):** Does the opening immediately answer *"What's in it for me?"* with a real day-to-day problem, stakes, and a clear TL;DR—without throat-clearing intros or product-pitch fluff?
- **Customer Problem & Existing-Tool Friction:** Does the article center on real practitioner pain points, stack-locked examples (`plan.md` Primary & Secondary Personas), and honest friction with existing workflows rather than selling a tool?
- **Section Arc & "What to Do on Monday":** Does the structure move logically from problem to proof to practical action, ending with concrete, realistic **"What to Do on Monday"** steps a reader can execute right away?
- **Length & Scannability:** Is total word count within target (`±20%`), with clear section headings and short paragraphs (`≤ 3–4 lines`)?

### Round 2: Simple Readability, Style & Flow
Focus on making every sentence effortless to read and scan:
- **Sentence Length & Plain English:** Are sentences crisp and human-readable (target `12–20 words` where natural, avoiding dense multi-clause tangles)?
- **Active Voice & Zero Fluff:** Does it favor active verbs, plain everyday English, and direct statements—cutting filler phrases, corporate/academic jargon, and throat-clearing transitions?
- **Concrete Example Before Abstract Theory:** When introducing a concept, rule, or risk, does a concrete example, command, or observable behavior ground the reader before abstract explanation?
- **Smooth Transitions:** Does each paragraph and section flow naturally into the next without abrupt jumps or repetitive restatements?

### Round 3: Technical Accuracy, Screenshots (`img/*.png`) & Compliance
Focus on ground truth, visual fidelity, and publishing rules (`AGENT.md` §4–§6):
- **Attached Screenshots (`img/*.png`):** Inspect every attached PNG screenshot for crisp legibility, zero clipped or garbled ANSI/emoji/Unicode rendering, sensible vertical height, and exact match with the commands, flags, and outputs described in `article.md` and `scenario_report.md`.
- **Technical & Repo Alignment:** Do all commands, outputs, versions, counts, and tool behaviors match `technical_background.md` and `scenario_report.md`?
- **Promotion, Alternatives & Dates:** Are only `JMartynov/mcp-fingerprints` and `JMartynov/mcp-vulnerabilities` promoted (`≤ 3` mentions each), with fair alternative comparisons and `as of YYYY-MM-DD` qualifiers on time-sensitive claims?
- **Ethics & Disclosure:** Are proof-of-concept examples harmless/defensive, and is the required disclosure footer present?

## Required Response Format
1. Start with exactly one verdict line:
   - `VERDICT: APPROVED` (if no blocking issues remain)
   - `VERDICT: CHANGES_REQUIRED` (if any blocking issue remains)
2. Group or label findings clearly by **Round 1**, **Round 2**, or **Round 3** (numbered sequentially across the response). Each finding MUST include:
   - **Round:** `Round 1` | `Round 2` | `Round 3`
   - **Tag:** `[GEMINI_FIXABLE]` or `[APP_STEP_BACK -> Step 2|3|5]`
   - **Severity:** `BLOCKING` or `NON-BLOCKING`
   - **Exact Fix / Action:** Either the exact rewritten text (for `[GEMINI_FIXABLE]`) or the exact upstream step & re-run instruction (for `[APP_STEP_BACK]`).

---
[Paste `plan.md` Persona & Problem-Fit Card, `technical_background.md` key facts, `scenario_report.md` / `lab/` summary, `img/` dimensions, and full `article.md` below]
```
