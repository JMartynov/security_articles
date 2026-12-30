---
name: reddit-article
description: Write and adapt technical engineering articles into safe, non-ban, human-style, source-code-anchored Reddit posts (reddit.md) targeting r/mcp, r/devops, and r/cybersecurity.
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

1. **9:1 Community Participation & Approved Target Subreddits (`r/mcp`, `r/devops`, `r/cybersecurity` Only):**
   - **Approved Target Pool (Strict):** Only target **one** best-fit primary community per article from these three approved subreddits:
     1. **`r/mcp`** — MCP tooling, protocol deep dives, server/probe mechanics (supports inline PNGs).
     2. **`r/devops`** — CI/CD, GitHub Actions, workflow/timeout reliability (supports inline PNGs; requires top personal affiliation disclaimer).
     3. **`r/cybersecurity`** — SecOps, fleet defense, supply-chain/credential security (no inline PNGs; max `1x/week` & `< 10%` self-promo).
   - Keep self-referencing posts to `<= 10%` (`9:1`) of overall Reddit activity and never blast identical copy across multiple subreddits simultaneously.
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

---

## 6. Subreddit-Specific Repo & Tool Capabilities Matrix (Verified `2026-12-30`)

> **Full 17-subreddit directory, subscriber counts, and topic mapping:** See [`docs/REDDIT_PUBLISHING_GROUPS.md`](../../../docs/REDDIT_PUBLISHING_GROUPS.md).

Every rule below was verified directly against each subreddit's live `/submit/` composer and `/about/rules.json` (and re-verified on `2026-12-30`). Always check whether a subreddit allows repo links and inline images **before** drafting `reddit.md`.

### 1. `r/mcp` — **YES (Best & Easiest for MCP Tooling + Repo Deep Dives, Re-Verified `2026-12-30`)**
- **Composer Capabilities:** Inline `Image`, `Video`, and `Link Embed` **enabled**; flair list includes `showcase` (click **View all** in the flair modal to select `showcase`). No extra community-highlight posting restrictions on `/r/mcp/`.
- **Proofed Rules (verified live on `/r/mcp/submit/`):**
  - **Rule 1 (*No waitlists*):** *"If you are working on a service, you are welcome to share it with the community after its fully launched... we don't allow links to announcements of future-services."*
  - **Rule 2 (*No AI generated slop*):** *"AI-generated slop used to promote random services, usually disguised as sensational topics like MCP security... will result in a ban."*
  - **Rule 3 (*No astroturfing*):** *"Self-promotion is allowed with proper disclosure. Anyone caught promoting their product while pretending to be an unaffiliated user will be permanently banned."*
  - **Rule 4 (*Use showcase tag to share your work*):** *"If you've built something in the MCP ecosystem, use showcase tag to indicate authorship and intent of demonstrating your work to others."*
- **How to Stage in Chrome (`shreddit-composer`):**
  1. Fill `Title`, open **Add flair and tags** → **View all** → select **`showcase`** → **Add**.
  2. Click **Switch to Markdown**, use `chrome-devtools-mcp:fill` on the Markdown textarea (avoid raw `HTMLTextAreaElement.value` setter, which desyncs Lit state), then click **Switch to Rich Text Editor** so Reddit renders Markdown cleanly.
  3. Attach PNGs via macOS clipboard (`osascript` `«class PNGf»` + `key code 9 using command down`, avoiding `__...__` markers which parse as bold) and never click **Post** automatically.

### 2. `r/devops` — **YES (Self-Contained Discussion + Top Affiliation Disclaimer)**
- **Composer Capabilities:** Inline `Image` and `Link Embed` **enabled**; flair **required** (`*`).
- **Proofed Rules:**
  - **Rule 1 (*Submissions must include discussion information*):** *"Can't be just a link, but also commentary about a link."*
  - **Rule 4 (*Self Promotion / Vendors / Personal Affiliation Disclaimer*):** *"Self promotion goes in the weekly self promotion thread. Any personal affiliation with a product or tool must be fully disclosed at the top of a post or comment. We won't mind you promoting projects you're part of but if this is your sole purpose in this subreddit we don't want it... Note that posts should be as self-contained as possible and not link to external blogs. This is not a space to funnel traffic."*
  - **Rule 5 (*Low-Effort / Low-Quality Content Not Allowed*):** Bans AI content dumps and stealth marketing.
  - **Rule 7 (*No shortened URLs*).**
- **How to Post:** Put pure tool promos in the weekly self-promotion thread; for main-feed CI/CD architecture articles referencing your repo, put a **clear affiliation disclaimer at the very top**, keep the post **fully self-contained** (do not funnel traffic to an external blog), and embed inline PNGs.

### 3. `r/cybersecurity` — **YES (Problem-First, Max 1x/Week & `< 10%`, No Inline Images)**
- **Composer Capabilities:** `Link Embed` + `AMA` only (**inline `Image` uploads disabled**); flair **required** (`*`).
- **Proofed Rules:**
  - **Rule 2 (*Must be relevant to cybersecurity professionals*).**
  - **Rule 5 (*No advertising*):** *"Educational articles or blogs that contain advertisement to a service are to flair their posts with 'Corporate Blog.' Soliciting DMs/calls/etc... may also result in a ban."*
  - **Rule 6 (*No excessive promotion*):** *"All promotion (i.e. self-promotion) on this subreddit must be both: Under 10% of your posts and comments on this subreddit. Once per week at most per promoted entity."*
- **How to Post:** Lead with the SecOps defense/problem, disclose authorship transparently, link PNGs via GitHub `blob/main/...` (since inline images are disabled), and keep self-promo strictly `<= 1x/week` and `< 10%`.

### 4. `r/dataengineering` — **YES (Max 1x/Month, Brand Affiliate Flag, No "Feedback" Solicitation)**
- **Composer Capabilities:** Inline `Image`, `Video`, and `Link Embed` **enabled**; flair **required** (`*`).
- **Proofed Rules:**
  - **Rule 4 (*Limit self-promotion posts/comments to once a month*):** *"We allow self promotion once per month."*
  - **Rule 5 (*No shill/opaque marketing*):** *"If you work for a company/have any interest in the entity you are promoting, you must clearly state your relationship. For posts, you must distinguish the post with the Brand Affiliate flag and adhere to the promotion limits."*
  - **Rule 6 (*No recruiting, solicitation, or networking posts*):** Explicitly bans *"Best tester invites"* and *'"Does anybody need this tool?" or "looking for feedback" type posts'*.
  - **Rule 9 (*No AI generated content/text*):** *"Posting heavily AI generated/assisted content/text into the subreddit is not allowed and will result in a permaban."*
  - **Rule 11 (*All links are reviewed*):** *"If you post a link, it will be added to our queue. Please do not delete your post or alter it to try and get it to publish."*
- **How to Post:** Only for data-pipeline articles (e.g. DuckDB/SQLite over Git-backed JSON), max `1x/month`, enable the **Brand Affiliate** switch, and never ask *"looking for feedback?"*.

### 5. `r/netsec` — **NO for Tool Posts (Link-Only Research Articles Only)**
- **Composer Capabilities:** **Requires `Link Embed`, `Video`, or `AMA`** (plain text-only posts and inline `Image` uploads are **disabled**).
- **Proofed Rules:**
  - **Rule 1 (*Always link to the original source*).**
  - **Rule 8 (*No tool posts*):** *"We do not accept links to tool/exploit code or READMEs - please post these in the monthly discussion/tool thread instead. We do accept links to quality technical posts explaining what is innovative about a tool."*
  - **Rule 9 (*No AI-generated posts*):** *"LLM-generated posts are not welcome."*
- **How to Post:** **Never** post a GitHub tool repo or README directly on the main feed. Submit a **link post** to an original, deeply technical research article (e.g., on Substack) explaining the vulnerability/technique, or use the monthly discussion/tool thread for raw repos.

### 6. `r/Python` — **NO for Main-Feed Showcases (Pure Python Engineering or Pinned Showcase Thread Only)**
- **Composer Capabilities:** Inline `Image` uploads **disabled**; flair **required** (`*`: `Discussion`, `News`, `Showcase`).
- **Proofed Rules:**
  - **Rule 1 (*No showcase posts*):** *"Due to an increase of showcases featuring AI content such as working with multiple AI models or wrappers around APIs, this is no longer allowed. Please post your showcases in the appropriate monthly showcase post or a daily thread instead."* (Live Post Guidance also warns that main-feed showcase/GitHub posts *"will most likely be downvoted and reported by the community into oblivion"*.)
  - **Rule 8 (*No Banned Links*):** *"Banned links can include Medium.com and similar content and paywalled content."*
- **How to Post:** On the main feed, use **Option A** (pure Python/`pytest` engineering post-mortem with `Discussion` flair, **no** repo links or project-showcase framing; let interested readers find repos via your Reddit profile or comment replies). Put direct repo showcases only in the pinned monthly showcase thread.
