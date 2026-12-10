# Publishing — Article #E10: Using AST Tests to Fail CI Whenever CLI Flags, Subcommands, or Exit Codes Drift from Docs

- **Primary Platform:** `Substack`
- **Status:** `Planned`
- **Date:** `2026-12-10`
- **Track:** `engineering-approaches/10-ast-cli-documentation-parity-gates/`

---

## 1. Substack Metadata

- **Draft title:** `Using AST Tests to Fail CI Whenever CLI Flags, Subcommands, or Exit Codes Drift from Docs`
- **Title length:** `89` characters — within Substack norms, within the `<= 128` Dev.to limit.
- **Draft subtitle:**
  `Parsing CLI parsers with Python AST in pytest to fail CI whenever subcommands, flags, exit codes, or env vars drift from documentation.`
- **Subtitle length:** `135` characters — within the `<= 255` Substack limit.
- **Primary tag / section:** `Engineering Practices`
- **Author byline:** repository owner.

### Frontmatter Contract

`scripts/publish/common.py` (`validate_frontmatter`) accepts only flat YAML scalars plus inline or block lists. The planned block is:

```markdown
---
title: Using AST Tests to Fail CI Whenever CLI Flags, Subcommands, or Exit Codes Drift from Docs
hn_title: AST Tests That Fail CI When CLI Docs Drift
subtitle: Parsing CLI parsers with Python AST in pytest to fail CI whenever subcommands, flags, exit codes, or env vars drift from documentation.
devto_tags: [python, testing, devops, cicd]
x_hashtags: [python, testing]
---
```

Constraint check:

- `title` — 89 chars, fine.
- `hn_title` — 40 chars, comfortably within the `<= 80` limit.
- `subtitle` — 135 chars, within `<= 255`.
- `devto_tags` — four lowercase alphanumeric tags, at the maximum, all matching `^[a-z0-9]+$`.
- `x_hashtags` — two tags, at the maximum.
- Flat scalars and inline lists only; no nested mappings, no block scalars.

## 2. Substack Pre-Publication Checklist

- Subtitle is at or under 255 characters — confirmed at 135.
- No Markdown pipe table appears anywhere in the body.
- No `<a>` element wraps a `<code>` element.
- No block is tagged as `language-text`; code fences use `python` or `bash`.
- The opening hook is explicitly hypothetical and claims no first-hand incident.
- Every count of flags, subcommands, exit codes, or environment variables traces to `lab/observed_outputs.md`.
- The document-asymmetry finding from `scenario_report.md` §5 is stated honestly, not smoothed over.
- The `JMartynov/mcp-vulnerabilities` repo is mentioned no more than three times.
- All external links resolve on the day of publication.
- No auto-publish; the draft is staged manually.

## 3. Secondary Platforms (deferred)

- **Medium** — run through `render_medium.py`; the four-parity-test list must survive conversion without collapsing into nested lists.
- **Dev.to** — reuse `title` and `devto_tags` from the frontmatter contract above.
- **Hacker News / Reddit** — use `hn_title`; the 40-char variant leaves ample room for a bracketed qualifier.
- **LinkedIn / X** — one post each; X body at or under 280 characters with at most two hashtags.

## 4. Dependencies Before Drafting

- Every `[RE-VERIFY]` item in `technical_background.md` §7 resolved against the pinned commit.
- `lab/observed_outputs.md` populated with the four drift runs and timing.
- `img/` assets rendered at both `.png` and `.svg`.

## 5. Review Log

- **Step 8 final review:** not started. Reserved for the completed `article.md` plus `img/*.png`.
- **Platform conversion review:** not started.
- **Publication:** not scheduled.

## 6. Status History

- `2026-12-10` — bundle scaffolded; status set to `Planned`.
