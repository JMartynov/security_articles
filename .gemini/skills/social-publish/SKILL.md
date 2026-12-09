---
name: social-publish
description: Prepare LinkedIn posts/articles and X (Twitter) threads from security_articles using render_social.py without auto-posting.
---

# Social (LinkedIn & X Thread) Publishing Skill

Use this skill when preparing **LinkedIn** posts/articles and **X (Twitter)** threads for `security_articles`.

## 1. Platform Formatting Rules & Constraints
* **LinkedIn Post:**
  - **Length:** `<= 3,000` characters (`~210` characters before the "See more" fold).
  - **Markup:** Plain text only (no Markdown `**`, `` ` ``, or `#` headings; use Unicode emphasis or clean spacing if needed).
  - **Hashtags & Media:** 3–5 hashtags; up to 9 PNG images or 1 PDF carousel; include `canonical_url`.
* **LinkedIn Article:**
  - Rich text (`<= 125,000` chars), headings, lists, native code block button—**no tables** (render tables as PNG). Set Canonical/SEO URL in article settings.
* **X (Twitter) Thread:**
  - **Length:** `<= 280` characters per post (every URL counts as 23 chars).
  - **Markup:** Plain text only (no native code blocks; attach PNG screenshots of code/diagrams).
  - **Hashtags & Media:** Max **2 hashtags**; up to 4 images per post (`2:1` to `3:4` aspect ratio).

## 2. Workflow
1. Run the renderer & validator:
   ```bash
   python3 scripts/publish/render_social.py --article <category>/<NN-slug>/article.md
   ```
2. Review `exports/<category>/<NN-slug>/linkedin_post.txt` and `x_thread.json` alongside `img/*.png` assets.
3. **Never post to LinkedIn or X automatically.** Present the exact final copy and image attachments to the user for approval, then record live URLs in `publishing.md`.
