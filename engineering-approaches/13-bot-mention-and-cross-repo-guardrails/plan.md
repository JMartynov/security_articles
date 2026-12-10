# Plan — Article E13: Stopping Accidental `@Mentions` and Cross-Repo Issue Closures in Automated Bots

- **Article ID:** `E13`
- **Track & Directory:** `engineering-approaches/13-bot-mention-and-cross-repo-guardrails/`
- **Target Audience:** `P8: Open-Source MCP Server Maintainer` *(Secondary: `P4: DevSecOps / CI-CD Pipeline Architect`)*
- **Target Length:** `~2,000 words`
- **Target Platforms:** `Substack` (primary), `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `mcp-fingerprints` `1.4.34` -> `scripts/mention_guard.py`, `.github/workflows/check-cross-refs.yml`; `mcp-vulnerabilities` `1.7.79` -> `src/mcp_vulnerabilities/provenance.py`, `.github/workflows/check-cross-refs.yml`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P8: Open-Source MCP Server Maintainer`
- **Kind of People & Stack:** Maintainers publishing MCP servers who run sync bots, advisory generators, and release automation across multiple repositories — GitHub Actions, `PyYAML`/regex guards, `repository_dispatch`, PR comment bots.
- **Working Scenario:** Consider a maintainer whose sync bot copies advisory text from an upstream feed into a pull request body; the text contains `@someuser` and `closes owner/repo#123`.
- **Active Task / Goal:** Ship the next advisory batch this week without pinging strangers or closing issues in a repository the bot does not own.
- **Current Workflow & Day-to-Day Progress:** Bots post generated Markdown directly; review catches formatting but not side effects, and progress stalls whenever an external feed changes shape.
- **Pain Points & Core Blind Spot:** GitHub interprets `@name` and closing keywords in bot-authored text regardless of intent — mentions notify innocent users and cross-repo closures mutate issue state in unrelated projects.
- **How This Article Resolves It:** Sanitize and gate generated text before publishing: `find_usernames` / `find_cross_repo_close_refs` plus `sanitize_at_mentions` / `check_at_mentions_directory`, enforced by a `check-cross-refs` workflow.
- **Concrete Before -> After:**
  - **Before:** A single upstream advisory triggers stray notifications and an unintended cross-repo issue closure.
  - **After:** CI rejects the rendered text and names the offending mention or close reference before anything is posted.

## 1. Core Idea & Value for Readers

Bot output is untrusted input. Detect the two GitHub side-effect primitives — mentions and cross-repo closing keywords — at render time, and sanitize by escaping rather than deleting evidence. This generalizes to any automation that echoes external text into GitHub.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "A bot echoing external text can easily ping an innocent user or auto-close an issue in another repository."

- **Framing Check:** Hypothetical/third-person only — do not fabricate a specific incident involving real users or repositories. Any real case study requires a verified URL and explicit permission to name the parties.

## 3. Section-by-Section Outline

1. **The failure mode:** how GitHub parses mentions and closing keywords in generated text.
2. **Why naive fixes fail:** blocklists miss scoped tokens and email-lookalikes; deletion destroys advisory content.
3. **Core mechanism:** `_EMAIL_RE`, `_SCOPED_TOKEN_RE`, `_MENTION_RE`, `_CROSS_REPO_CLOSE_RE` in `mention_guard.py`; `_AT_MENTION_RE`, `_URL_SCHEME_REGEX`, `sanitize_at_mentions`, `check_cross_references` in `provenance.py`; enforcement via `check-cross-refs.yml`.
4. **Trade-offs and edge cases:** `_SKIP_FILES`, `MAX_SYNC_DELTA_CHARS`, code blocks that legitimately contain `@`, and escaping vs. rejection.
5. **Takeaways:** a three-step pre-post gate for any bot.

## 4. Multi-Platform Formatting Pre-Check

- **Substack (primary):** subtitle `<= 255` chars; no Markdown pipe tables; no `<a><code>...</code></a>` links; no `language-text` fenced blocks — tag fences (`python`, `yaml`, `bash`).
- **Medium:** no pipe tables, no nested lists; convert via `scripts/publish/render_medium.py`.
- **Dev.to:** title `<= 128` chars; max 4 lowercase alphanumeric tags.
- **HN / Reddit:** HN title `<= 80` chars; Reddit supports fenced code.
- **LinkedIn / X:** LinkedIn `<= 3,000` chars; X `<= 280` chars per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference

- **Promoted repos (max 3 mentions each):** `JMartynov/mcp-fingerprints`, `JMartynov/mcp-vulnerabilities`
- **External:** GitHub Docs on closing keywords and team/user mentions, GitHub Actions `permissions`, `repository_dispatch`.

## 6. Local Files in This Article Folder

- `plan.md`, `technical_background.md`, `scenario_report.md`, `publishing.md`
- `lab/` — Adversarial string corpus and guard-harness plan.
- `img/` — Guard pipeline diagram and screenshot specs.
