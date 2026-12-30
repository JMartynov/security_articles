---
name: devto-publish
description: Publish canonical Markdown articles from security_articles to Dev.to using render_devto.py and the official Dev.to REST API (draft-first, never auto-publish).
---

# Dev.to Publishing Skill

Use this skill when preparing or staging an article from `security_articles` onto **Dev.to** (`https://dev.to`).

## 1. Platform Formatting Rules & Constraints
* **Markup:** Full GitHub-Flavored Markdown (GFM) is supported—native pipe tables, fenced ` ```lang ` code blocks, and Liquid tags (`{% embed %}`).
* **Tags:** Maximum **4 tags**, strictly **lowercase alphanumeric only** (`^[a-z0-9]+$` — no hyphens or spaces, e.g., `ai`, `security`, `mcp`, `devsecops`).
* **Title:** Keep `<= 128` characters.
* **Images:** All relative `img/*.png` paths must be rewritten to absolute `https://jmartynov.github.io/security_articles/...` URLs.
* **Canonical URL:** Always set `canonical_url` in the API payload / frontmatter.

## 2. Workflow
1. Run the renderer & validator:
   ```bash
   python3 scripts/publish/render_devto.py --article <category>/<NN-slug>/article.md
   ```
2. Inspect `exports/<category>/<NN-slug>/devto.md` and `devto_payload.json` (verify `devto_tags`, `canonical_url`, and image URLs).
3. Stage as a **draft** (`"published": false`) via `POST https://api.dev.to/api/articles` using `DEVTO_API_KEY`, or in external Chrome (`https://dev.to/new`) per `devto-publishing` (set **AI Disclosure options** → **AI-Assisted (Some AI)** and **Canonical URL** before saving).
4. **Never set `"published": true` automatically.** Ask the user to review the Dev.to draft and approve before publishing, then record the live URL in `publishing.md`.
