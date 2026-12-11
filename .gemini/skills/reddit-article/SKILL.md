---
name: reddit-article
description: Write and adapt technical engineering articles into safe, non-ban, human-style, source-code-anchored Reddit posts (reddit.md) for r/Python, r/ExperiencedDevs, r/mcp, r/netsec, and r/cybersecurity.
---

# Reddit Technical Article Writing & Adaptation Skill

Use this skill whenever writing a new Reddit-targeted technical post or adapting an existing Substack/Medium article (`article.md`) into a native Reddit text post (`reddit.md`).

> **Core Goal:** Produce a peer-to-peer engineering post-mortem that is **safe from self-promotion bans**, **native to Reddit's formatting and culture**, **human and engaging to read**, and **rigorously anchored to full GitHub source code and reproducible commands**.

---

## 1. Reddit Platform Features & Formatting Quirks

1. **Author for Markdown Mode (`reddit.com` & `old.reddit.com`):**
   - Reddit's Rich Text ("fancy pants") editor treats raw Markdown as literal text unless **Markdown Mode** (`Switch to Markdown`) is active, and mobile composers strip/restrict several Markdown shortcuts. Author `reddit.md` cleanly for desktop **Markdown Mode**.
2. **Code Blocks:**
   - Modern Reddit supports fenced ```` ```lang ```` blocks (without guaranteed syntax highlighting), while `old.reddit.com` requires **4-space indentation** for reliable rendering.
   - Never use `~~~` fences or raw HTML tags (`<div>`, `<br>`, `<span>`, `<table>`). Keep code blocks clean, concise, and focused on the decisive lines.
3. **Tables & Lists:**
   - GFM pipe tables work on modern Reddit (`<= 3–4` compact columns) but render inconsistently on `old.reddit.com`. Prefer structured bulleted lists over wide tables.
   - Use **4 spaces** for nested list indentation and consistent `-` / `1.` markers (avoid `+`).
4. **Character Limits & Feed Fold:**
   - **Title:** `<= 300` characters hard cap (aim for **`60–110` characters**; front-load the concrete problem and outcome in the first **`60–80` characters** before feed truncation).
   - **Body:** `<= 40,000` characters (`<= 10,000` for comments). Front-load the hook in the first 2–3 sentences before the feed "Read More" fold.
5. **Images & Screenshots in Text Posts:**
   - Standard Markdown image syntax (`![alt](url)`) does **not** render inline images in Reddit Markdown Mode.
   - However, **New Reddit's Rich Text ("Fancy Pants") editor on desktop web DOES support inline PNG/JPG screenshots and diagrams** (drag-and-drop, paste, or click the image icon; Reddit hosts them on `preview.redd.it` and renders them inline on New Reddit and the mobile app). Note that individual subreddits can disable inline images in text posts.
   - Therefore, keep technical deep dives as **self-contained text posts** and embed explicit placement markers with captions inside `reddit.md` (e.g., `**[INSERT IMAGE: img/terminal-before-after.png — Caption...]**`), pasting the Markdown first, switching to Rich Text to drop in the PNGs, and ensuring the surrounding prose still stands alone if a target subreddit disables images.
6. **Links & Flairs:**
   - **Zero** URL shorteners (`bit.ly`, `t.co`) and **zero** UTM/tracking parameters (`?utm_source=...`). Use clean canonical GitHub `blob/main/...` URLs.
   - Always specify a **Target Subreddit** and **Suggested Flair** (e.g., `r/Python`: *Intermediate* or *Showcase*; `r/mcp`: *Technical / Deep Dive* or *Open Source*; `r/ExperiencedDevs`: *Discussion* or *Architecture*). Missing flair often triggers Automoderator removal.

---

## 2. Safe, Anti-Ban & Non-Aggressive Posting Rules

1. **9:1 Community Participation & 1-to-3 Staggered Distribution:**
   - Every article targets **3 Reddit communities (1 Primary + 2 Staggered Alternates)** tailored to its topic (e.g., `r/Python`, `r/mcp`, `r/ExperiencedDevs`, `r/netsec`, `r/cybersecurity`, `r/devops`, `r/dataengineering`).
   - Keep self-referencing posts to `<= 10%` (`9:1`) of overall Reddit activity. **Never** blast identical copy across all 3 subreddits simultaneously:
     1. Publish to **Primary** first and reply to comments for `30–60` minutes.
     2. Wait `24–72` hours before posting to **Alternate 1**, then **Alternate 2**, adjusting the **Title**, **Opening Hook**, and **Flair** to each subreddit's rules (e.g., `r/ExperiencedDevs` requires architecture/trade-off framing rather than tool showcases).
2. **Strip Newsletter & Marketing Scaffolds:**
   - Remove Substack/Medium headers, subscriber CTAs, "About the tools" promotional footers, and listicle templates ("What to do on Monday"). Write as an engineer sharing a debugging/design write-up, never as a brand.
3. **Transparent, Minimal Author Disclosure:**
   - State repository ownership/involvement plainly and once where relevant (e.g., *"While building an open-source MCP scanner (`mcp-vulnerabilities`), we needed..."*). Never hide affiliation and never pitch features.
4. **Honest Limitations & Open Backlog:**
   - Explicitly document what is unfinished, what edge cases remain (e.g., an unguarded code path or OS variance), and where the approach does not apply. Candid trade-offs earn credibility on Reddit.
5. **Zero Fabricated Stories or Metrics:**
   - Never invent first-person incidents ("our CI kept timing out for weeks" if unverified), fake benchmarks, or unverified line numbers. Every number, file path, symbol name, and command must trace directly to observed repo code and lab outputs.
6. **First-Hour Engagement & No Auto-Submit:**
   - **Never** auto-submit a post to Reddit. Present the title options, flair, and `reddit.md` body to the user for manual posting, and plan to monitor/reply neutrally for the first `30–60` minutes.

---

## 3. Human, Attractive Reddit Writing Style

- **Hook with the failure mode first:** Open with what breaks in production/CI and why unit-test mocks miss it—not with a product intro.
- **Trade-offs over dogma:** Explain *why* common shortcuts (`DEVNULL`, `communicate()`, unbounded `readline()`) trade one failure for another.
- **Concrete numbers:** Anchor claims with exact byte sizes, timeouts, and observed timings.
- **Anti-AI / Anti-blogspam voice:** Cut hype adjectives, symmetrical fluff transitions, and rigid templates. Keep paragraphs tight and scannable.
- **Genuine closing question:** End with 1–2 specific, open-ended engineering questions inviting peer trade-offs (threads vs. `asyncio`, OS pipe variance, etc.)—never a promotional CTA.

---

## 4. Detailed Full-Source-Code & Reproduction Referencing

Every technical Reddit post must give readers direct, clickable paths to inspect the full code and reproduce the results locally:
1. **Clickable GitHub File Links:** Link exact `https://github.com/<owner>/<repo>/blob/main/<path>` URLs for every module discussed.
2. **Exact Symbol Anchors:** Name the exact classes, functions, constants, and test names (`StdioTransport._drain_stderr`, `McpStdioProber`, `max_bytes = 10 * 1024 * 1024`, `test_live_stdio_unmocked_stderr_flood_deadlock`). Only include line numbers if directly verified in the current file.
3. **Reproducible Lab & Test Commands:** Include both:
   - A **minimal self-contained copy-paste repro script and fixed script** (when the pattern can be demonstrated in ~10–25 lines of stdlib code) so readers can verify the failure and fix in one command before cloning.
   - Exact repo script/test paths (`lab/...`), runnable CLI / `pytest` commands, environment assumptions (OS/arch/Python version), and observed output summary.
4. **Focused Snippets Only:** Paste only the decisive 4–10 lines inline and point readers to the full GitHub files for complete context.

---

## 5. Reusable Prompt Template (for Gemini / Sub-Agent Adaptation)

Use this prompt template when adapting an article (e.g., via `gemini-chrome-devtools`) into `reddit.md`:

```markdown
Adapt the source technical article into a native, self-contained Reddit text post (`reddit.md`) for `{{TARGET_SUBREDDIT}}` (suggested flair: `{{SUGGESTED_FLAIR}}`).

Rules:
1. Write as a peer-to-peer engineering post-mortem in natural, human language—strip all Substack/Medium wrappers, newsletter CTAs, "About the tools" pitches, and listicle fluff.
2. Format cleanly for Reddit Markdown Mode: concise title (`60-110` chars, core problem in first 80 chars), no raw HTML, no UTM/shortener links, compact bullets instead of wide tables, focused code snippets.
3. Include a dedicated **Full Source Code & Reproduction** section with clickable `github.com/.../blob/main/...` links, exact symbol/test names, exact runnable CLI/pytest commands, and verified environment/timing outputs.
4. Include an honest **Limitations & Open Backlog** section stating real gaps and edge cases.
5. Never invent personal anecdotes, benchmarks, or unverified line numbers.
6. End with 1-2 genuine, open-ended engineering questions (no promotional CTA).

Inputs:
- Target Subreddit & Flair: {{TARGET_SUBREDDIT}} / {{SUGGESTED_FLAIR}}
- Source Article: {{SOURCE_ARTICLE}}
- Verified GitHub Paths & Symbols: {{VERIFIED_REPOS_AND_PATHS}}
- Verified Reproduction Commands & Outputs: {{REPRO_COMMANDS_AND_SCRIPTS}}
- Honest Limitations / Backlog: {{KNOWN_LIMITATIONS_OR_BACKLOG}}
```
