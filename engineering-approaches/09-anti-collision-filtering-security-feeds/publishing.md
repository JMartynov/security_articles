# Publishing — Article #E09: Filtering Hardware and Mainframe Collisions Out of Multi-Source Security Feeds

- **Primary Platform:** `Substack`
- **Status:** `Planned`
- **Date:** `2026-12-10`
- **Track:** `engineering-approaches/09-anti-collision-filtering-security-feeds/`

---

## 1. Substack Metadata

- **Draft title:** `Filtering Hardware and Mainframe Collisions Out of Multi-Source Security Feeds`
- **Title length:** `82` characters — within Substack norms, and within the `<= 128` Dev.to limit.
- **Draft subtitle:**
  `Stopping short-acronym collisions from Microchip, Unisys, and McAfee from flooding security triage queues with negative-exclusion and relevance filters.`
- **Subtitle length:** `152` characters — within the `<= 255` Substack limit.
- **Primary tag / section:** `Security Engineering`
- **Author byline:** repository owner.

### Frontmatter Contract

The publishing pipeline (`scripts/publish/common.py`, `validate_frontmatter`) accepts only flat YAML scalars plus inline or block lists. The planned frontmatter block is:

```markdown
---
title: Filtering Hardware and Mainframe Collisions Out of Multi-Source Security Feeds
hn_title: Filtering MCP Acronym Collisions Out of Security Feeds
subtitle: Stopping short-acronym collisions from Microchip, Unisys, and McAfee from flooding security triage queues with negative-exclusion and relevance filters.
devto_tags: [security, python, devops, vulnerabilitymanagement]
x_hashtags: [mcp, security]
---
```

Constraint check:

- `title` — 82 chars, fine.
- `hn_title` — 53 chars, within the `<= 80` limit.
- `subtitle` — 152 chars, within `<= 255`.
- `devto_tags` — four lowercase alphanumeric tags, at the four-tag maximum; `vulnerabilitymanagement` is long but legal.
- `x_hashtags` — two tags, at the maximum.
- No nested YAML mappings; no anchors; no multi-line scalars.

## 2. Substack Pre-Publication Checklist

- Subtitle is at or under 255 characters — confirmed at 152.
- No Markdown pipe table appears anywhere in the body.
- No `<a>` element wraps a `<code>` element.
- No block is tagged as `language-text`; code fences use `bash` or `python`.
- The opening hook is explicitly hypothetical and does not claim first-hand experience.
- Every numeric claim traces to `scenario_report.md` or carries an `as of 2026-12-10` qualifier.
- The five collision families are named exactly as the source repo spells them.
- The `JMartynov/mcp-vulnerabilities` repo is mentioned no more than three times.
- All external links resolve on the day of publication.
- No auto-publish; the draft is staged manually.

## 3. Secondary Platforms (deferred)

- **Medium** — run through `render_medium.py`; re-verify no pipe tables and no nested lists survive conversion.
- **Dev.to** — reuse `title` and `devto_tags` from the frontmatter contract above.
- **Hacker News / Reddit** — use `hn_title`; 53 chars leaves room for a bracketed qualifier if desired.
- **LinkedIn / X** — one post each; X body at or under 280 characters with at most two hashtags.

## 4. Dependencies Before Drafting

- Every `[RE-VERIFY]` item in `technical_background.md` §7 resolved against the pinned commit.
- `lab/observed_outputs.md` populated, or the article explicitly written without measured numbers.
- `img/` assets rendered at both `.png` and `.svg`.

## 5. Review Log

- **Step 8 final review:** not started. Reserved for the completed `article.md` plus `img/*.png`.
- **Platform conversion review:** not started.
- **Publication:** not scheduled.

## 6. Status History

- `2026-12-10` — bundle scaffolded; status set to `Planned`.
