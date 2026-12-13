# Dev.to Publishing & Tag Rules

*Verified directly on `https://dev.to` (December 2026).*

## 1. Platform-Wide Publishing Rules

- **Substantial Standalone Content (`/terms`, `/p/editor_guide`, `/guidelines-for-ai-assisted-articles-on-dev`):**
  - Posts must be high-quality, on-topic, and self-contained.
  - **Do not** publish thin wrapper posts that merely link out to an external page or GitHub repo holding the full content.
  - **No SEO backlink-building:** Articles whose primary purpose is promotion or SEO backlink-building risk suspension/ban (exceptions: backlinks to a personal blog, or a company blog when published under that company's DEV Organization).
- **Sharing Open-Source Repos:**
  - Sharing tools you built, docs updates, and changelogs is welcomed (use `#showdev` when introducing/demoing a project).
  - Native GitHub embeds are supported via `{% embed https://github.com/... %}`.
  - Keep posts substantive (technical walkthrough, architecture, threat model, real takeaways) rather than a bare promotional plug.
- **Cross-Posting & Canonical URLs (`/help/writing-editing-scheduling`):**
  - Cross-posting from GitHub Pages or Medium is explicitly allowed if you own the rights.
  - Always set **`canonical_url`** to the original source (e.g., `https://jmartynov.github.io/security_articles/...`):
    - *Rich + Markdown Editor:* Gear/hexagon settings icon next to "Save draft" → **Canonical URL**.
    - *Basic Markdown Editor:* `canonical_url: <URL>` in YAML front matter.
- **AI-Assisted Content & Plagiarism (`/code-of-conduct`, `/guidelines-for-ai-assisted-articles-on-dev`, `/how-to-avoid-plagiarism`):**
  - AI-assisted articles are allowed if fact-checked, published in good faith, and **explicitly disclosed** (via `#ABotWroteThis`, an in-article disclosure, or front-matter `ai_disclosure_level`: `not_disclosed | no_ai | some_ai | fully_autonomous`).
  - Zero tolerance for plagiarism (including patchwork/mosaic plagiarism or copying code/prose without rights).
- **Titles:** Avoid profanity in titles (DEV's internal policy prevents promoting posts with profanity in the title).

---

## 2. Tag Rules (Max 4 Tags per Post)

| Tag | URL | Specific Submission Guidelines |
| :--- | :--- | :--- |
| **`#showdev`** | `https://dev.to/t/showdev` | *"For showing off projects and launching products. Please make posts community-driven and not overly corporate or salesy... Don't just use this tag to share posts or tutorials you're proud of — this is really for projects."* |
| **`#opensource`** | `https://dev.to/t/opensource` | **Do NOT use** for *"showing off something you've built that happens to be open source (Use `#showdev`)"*, *"promoting open source projects"*, or *"tutorials/articles that happen to use an open source tool."* Reserved for OSS management, licensing, or philosophy. |
| **`#security`** | `https://dev.to/t/security` | *"Write as you are pleased, be mindful and keep it civil."* |
| **`#python`** | `https://dev.to/t/python` | *"Articles and discussions should be directly related to the Python programming language."* |
| **`#ai`** | `https://dev.to/t/ai` | *"Posts about artificial intelligence."* |
| **`#mcp`** | `https://dev.to/t/mcp` | No extra sidebar rules beyond description (*"MCP is an open protocol that standardizes how applications provide context to LLMs."*). |
| **`#cli`** | `https://dev.to/t/cli` | No extra sidebar rules beyond description (*"Command Line Interface"*). |
| **`#devsecops`** | `https://dev.to/t/devsecops` | No extra sidebar rules beyond description (*"Integrating security practices into the DevOps lifecycle."*). |
| **`#cybersecurity`** | `https://dev.to/t/cybersecurity` | No extra sidebar rules beyond description (*"Articles related to cybersecurity and much more"*). |

### Recommended 4-Tag Sets
- **Tool launch / demo (`mcp-fingerprints` / `mcp-vulnerabilities`):** `#mcp`, `#security`, `#showdev`, `#cli`
- **Technical audit / CI-CD deep dive:** `#mcp`, `#security`, `#devsecops`, `#ai` (or `#cybersecurity`)
