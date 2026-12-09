---
name: hn-reddit-publish
description: Prepare Hacker News (Show HN / link) and Reddit (r/netsec, r/cybersecurity) submissions from security_articles using render_hn_reddit.py without auto-submitting.
---

# Hacker News & Reddit Publishing Skill

Use this skill when preparing submissions for **Hacker News** (`news.ycombinator.com`) and **Reddit** (`r/netsec`, `r/cybersecurity`).

## 1. Platform Formatting Rules & Constraints
* **Hacker News:**
  - No official write API (web submission only).
  - **Title:** Strictly **`<= 80` characters**, neutral technical tone (no marketing hype; use `Show HN:` only when launching a tool/project).
  - **Body / Comment:** Link submission to `canonical_url` + optional top-level plain-text comment (only `*italics*`, 2-space indented code blocks, and links). No inline images.
* **Reddit (`r/netsec`, `r/cybersecurity`):**
  - **Title:** `<= 300` characters; check subreddit rules and required post flair before submitting.
  - **Markup:** Reddit-flavored Markdown supports GFM pipe tables, blockquotes, lists, and fenced ```` ``` ```` code blocks (avoid `~~~` fences).
  - Prefer link posts pointing to `canonical_url` (or text posts with `canonical_url` at the top and bottom).

## 2. Workflow
1. Run the renderer & validator:
   ```bash
   python3 scripts/publish/render_hn_reddit.py --article <category>/<NN-slug>/article.md
   ```
2. Review `exports/<category>/<NN-slug>/hn_submission.json` (confirm `hn_title <= 80` chars) and Reddit drafts.
3. **Never submit a live post to Hacker News or Reddit automatically.** Present the exact title, URL, and comment draft to the user for approval, then record live URLs in `publishing.md`.
