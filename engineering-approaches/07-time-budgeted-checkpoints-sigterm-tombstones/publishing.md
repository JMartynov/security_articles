# Publishing — Article #E07

**Status:** `Planned`
**Primary Platform:** `Substack`
**Secondary Platforms:** `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
**Track:** `engineering-approaches/07-time-budgeted-checkpoints-sigterm-tombstones/`

---

## 1. Metadata

| Field | Value |
|---|---|
| Article ID | `#E07` |
| Working title | `Surviving CI Timeouts with Time-Budgeted Checkpoints, SIGTERM Handlers, and Tombstones` |
| Substack title | `Surviving CI Timeouts with Time-Budgeted Checkpoints, SIGTERM Handlers, and Tombstones` |
| Substack subtitle | `Making long-running sync pipelines resumable and audit-safe with monotonic time budgets, SIGTERM checkpoint flushes, and 404/410 tombstones.` |
| Subtitle length | `140` characters (limit `255`) |
| HN title (<= 80) | `Time-budgeted checkpoints and SIGTERM handlers for resumable sync jobs` (72) |
| Dev.to title (<= 128) | `Surviving CI Timeouts: Time Budgets, SIGTERM Checkpoints, and Tombstones` (74) |
| Dev.to tags (<= 4, `^[a-z0-9]+$`) | `python`, `devops`, `cicd`, `architecture` |
| X hashtags (<= 2) | `#Python`, `#CICD` |
| Canonical URL | _filled in after first publish_ |

### Frontmatter contract

`article.md` frontmatter must use the keys enforced by `scripts/publish/common.py::validate_frontmatter` — `title`, `hn_title`, `subtitle`, `devto_tags`, `x_hashtags` — as **flat** YAML (scalars, inline `[a, b]` lists, or `- item` block lists; no nested maps).

---

## 2. Substack Pre-Publication Checklist

- [ ] Subtitle `<= 255` chars (`140` as drafted).
- [ ] No Markdown pipe tables anywhere in the body — the failure-mode matrix and metrics tables from `technical_background.md` / `scenario_report.md` must be converted to bullet lists or images.
- [ ] No `<a><code>...</code></a>` constructs.
- [ ] Fenced code blocks verified to survive the Substack editor (paste, then confirm no smart-quote substitution inside code).
- [ ] `SIGTERM` / `SIGINT` rendered in code style, not as plain prose, so the article is greppable.
- [ ] First paragraph contains no first-person anecdote; framing is hypothetical or cites a verified source.
- [ ] Every number traced to `lab/observed_outputs.md`, or explicitly labelled illustrative.
- [ ] Repository mentions `<= 3`, drawn only from `JMartynov/mcp-fingerprints` / `JMartynov/mcp-vulnerabilities`.
- [ ] Internal links to `technical_background.md` sections replaced with inline prose (Substack readers cannot follow a relative path).

## 3. Secondary Platform Notes

| Platform | Constraint | Action |
|---|---|---|
| Medium | No pipe tables, no nested lists | Stage via `scripts/publish/render_medium.py`; inspect manifest |
| Dev.to | Title `<= 128`; tags lowercase alnum | Use short title above |
| HN | Title `<= 80`; no self-promo in first comment | Use HN title above |
| Reddit | GFM tables OK | Post the full body as-is |
| LinkedIn | `<= 3,000` chars | Link out rather than paste full body |
| X | `<= 280` chars/post, `<= 2` hashtags | Thread of 4–6 posts |

---

## 4. Review Log

| Date | Reviewer | Stage | Outcome |
|---|---|---|---|
| `2026-12-10` | planning | Plan scaffolded | Pending `technical_background.md` `[RE-VERIFY]` resolution |

## 5. Blockers Before Drafting

1. Resolve every `[RE-VERIFY]` item in `technical_background.md` §7 by reading `src/mcp_fingerprints/sync/checkpoint_mixin.py` and `src/mcp_fingerprints/synchronizer.py`.
2. Execute `lab/` and populate `lab/observed_outputs.md`.
3. Produce the three `img/` assets described in `img/README.md`.
