# Publishing — Article E16: Staggered Cross-Repo Workflows Gated by Substantive Security Delta Hashes

- **Article ID:** `E16`
- **Primary Platform:** `Substack`
- **Secondary Platforms:** `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Status:** `Planned`
- **Draft Title:** `Staggered Cross-Repo Workflows Gated by Substantive Security Delta Hashes`
- **Substack Subtitle (<= 255 chars):** `Two repos, two cron schedules, and a release fired on every tick: how substantive-delta hashes make cross-repo sync deterministic instead of hopeful.`
- **Tags (Dev.to, max 4, `^[a-z0-9]+$`):** `githubactions`, `cicd`, `supplychain`, `security`
- **Canonical URL:** publish on Substack first; Substack canonical points to the Substack post.

---

## 1. Substack Pre-Publication Checklist

- [ ] Subtitle is `<= 255` characters — recount after any edit, do not eyeball.
- [ ] Title field holds the title; body starts at H2 (no H1 duplicate).
- [ ] No GFM pipe tables anywhere in the body — converted to bullets or fenced blocks.
- [ ] No nested `<a><code>…</code></a>` constructs (Substack mangles them).
- [ ] YAML/cron snippets in fenced blocks, re-read after paste to confirm leading-space preservation.
- [ ] Every number traceable to `technical_background.md` or a pasted block in `scenario_report.md` §4.
- [ ] Hypothetical framing preserved — no invented first-person incidents.
- [ ] Images uploaded at 2x; alt text matches `img/README.md`.
- [ ] "Preview" viewed on mobile width before sending.
- [ ] Scheduled send, never an immediate publish on first upload.

## 2. Secondary Platform Notes

- **Medium:** run `scripts/publish/render_medium.py`; re-check that code blocks did not collapse to flat text.
- **Dev.to:** title `<= 128` chars; four tags from the list above.
- **HN / Reddit:** HN title `<= 80` chars — candidate: `Cron isn't a contract: gating cross-repo sync on delta hashes`; Reddit may keep the fenced blocks as-is.
- **Social:** one LinkedIn post `<= 3,000` chars; X thread `<= 280` chars per post, max 2 hashtags.

## 3. Submission Tracker

| Platform | Status | Date | URL |
|:---|:---|:---|:---|
| Substack | `Not started` | — | — |
| Medium | `Not started` | — | — |
| Dev.to | `Not started` | — | — |
| HN / Reddit | `Not started` | — | — |
| LinkedIn / X | `Not started` | — | — |

## 4. Step 8 Review Log

| Iteration | Date | Reviewer | Blocking findings | Resolution |
|:---|:---|:---|:---|:---|
| — | — | `docs/GEMINI_REVIEW_PROMPT.md` pass over `article.md` + `img/*.png` | — | — |

> Step 8 runs only against a completed `article.md`. This folder intentionally contains no `article.md` yet.
