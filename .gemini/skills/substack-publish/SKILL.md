---
name: substack-publish
description: Prepare and stage articles from security_articles for Substack using render_substack.py, respecting Substack's HTML quirks (no tables, no language-text math traps, no <a> wrapping <code>, subtitle <= 255 chars).
---

# Substack Publishing Skill

Use this skill when preparing or staging an article from `security_articles` for **Substack**.

## 1. Platform Formatting Rules & Constraints
* **Ingestion:** No public write API—paste sanitized HTML into the Substack web editor.
* **Tables:** **Not supported** (dropped completely). Render tables to PNGs hosted on GitHub Pages or convert to flat bulleted lists.
* **Code Blocks:** Multi-line `<pre><code>` is preserved, **except** `class="language-text"` is misparsed by Substack as a LaTeX math block—strip `language-text` classes before pasting.
* **Links + Inline Code Quirk:** Substack drops `<a>` links that wrap `<code>` (`<a href="..."><code>foo</code></a>`). Keep link text as plain text outside `<code>`.
* **Images:** Paste absolute `https://` `<img src>` URLs; Substack fetches and re-hosts them on its CDN while preserving `alt` text.
* **Limits:** Subtitle must be **strictly `<= 255` characters** (exceeding breaks draft save); up to 5 tags.
* **Canonical URL:** Set manually under **Settings → SEO Options → Canonical URL**.

## 2. Workflow
1. Run the renderer & validator:
   ```bash
   python3 scripts/publish/render_substack.py --article <category>/<NN-slug>/article.md
   ```
2. Verify `subtitle <= 255` chars, zero pipe tables, zero `language-text` classes, and zero `<a><code>` wrappers.
3. Stage as a draft in Substack and set the SEO Canonical URL.
4. **Never publish or email subscribers automatically.** Ask the user to review the preview and publish manually, then record the live URL in `publishing.md`.
