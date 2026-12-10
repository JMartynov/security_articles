# Publishing — Article E20: Computing Minimal-Breaking Upgrade Targets from Discontinuous Version Ranges

- **Article ID:** `E20`
- **Primary Platform:** `Substack`
- **Secondary Platforms:** `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Status:** `Planned`
- **Draft Title:** `Computing Minimal-Breaking Upgrade Targets from Discontinuous Version Ranges`
- **Substack Subtitle (<= 255 chars):** `Telling engineers to jump to latest imports avoidable breakage. Vulnerable ranges are discontinuous unions — so compute the smallest version that leaves them.`
- **Dev.to Title (<= 128 chars):** `Minimal-Breaking Upgrade Targets from Discontinuous Version Ranges`
- **Tags (Dev.to, max 4, `^[a-z0-9]+$`):** `security`, `dependencies`, `semver`, `tooling`
- **Canonical URL:** Substack is canonical.

---

## 1. Substack Pre-Publication Checklist

- [ ] Subtitle `<= 255` chars — recount after edits (the draft is close to the limit when a clause is added).
- [ ] No GFM pipe tables; the range examples and target distribution are fenced blocks or bullets.
- [ ] `>=` and `<` never sit bare in prose — wrap them in backticks or put them in fenced blocks, or Substack's renderer will eat them.
- [ ] No `<a><code>…</code></a>`.
- [ ] Every distributional number names the advisory snapshot and cites `scenario_report.md` §4.
- [ ] Emitted upgrade commands are quoted verbatim from §4.3, not retyped.
- [ ] Illustrative versions clearly labeled as illustrative when not from the snapshot.
- [ ] Images at 2x with alt text per `img/README.md`.
- [ ] Mobile preview checked; long range expressions are the usual overflow.
- [ ] Scheduled send, not immediate publish.

## 2. Secondary Platform Notes

- **Medium:** `render_medium.py`; watch the `<25`-char list-item and `>=` cases specifically.
- **Dev.to:** shortened title above fits 128 chars.
- **HN / Reddit:** HN title `<= 80` chars — candidate: `Stop saying upgrade to latest: solving for minimal safe versions`.
- **Social:** LinkedIn `<= 3,000` chars; X `<= 280` per post, max 2 hashtags.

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
| — | — | Step 8 pass over `article.md` + `img/*.png` | — | — |

> Step 8 requires a completed `article.md`. This folder intentionally has none.
