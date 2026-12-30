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
* **Reddit (Approved Primary Targets: `r/mcp`, `r/devops`, `r/cybersecurity` — full 17-group matrix in [`docs/REDDIT_PUBLISHING_GROUPS.md`](../../../docs/REDDIT_PUBLISHING_GROUPS.md)):**
  - **Title:** `<= 300` characters (`60–110` recommended); inspect live rules on `/r/<subreddit>/submit/` before staging (e.g., `r/mcp` enforces *No waitlists*, *No AI generated slop*, *No astroturfing*, and requires the `showcase` flair under **View all** when sharing your own MCP work).
  - **Markup:** Reddit-flavored Markdown supports fenced ```` ``` ```` code blocks (use 4-space indentation if targeting `old.reddit.com`), compact tables (`<= 3–4` cols), blockquotes, and lists (avoid `~~~` fences and raw HTML).
  - For self-contained technical text posts (`reddit.md`), follow the dedicated [`reddit-article`](../reddit-article/SKILL.md) skill (anti-ban guardrails, full-source-code & reproduction referencing, and human peer-to-peer tone).

## 2. Workflow
1. Run the renderer & validator:
   ```bash
   python3 scripts/publish/render_hn_reddit.py --article <category>/<NN-slug>/article.md
   ```
2. Review `exports/<category>/<NN-slug>/hn_submission.json` (confirm `hn_title <= 80` chars) and Reddit drafts.
3. **Never submit a live post to Hacker News or Reddit automatically.** Present the exact title, URL, and comment draft to the user for approval, then record live URLs in `publishing.md`.
