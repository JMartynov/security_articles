---
name: medium-publish
description: Publish Markdown articles to Medium via chrome-devtools-mcp on macOS. Includes pre-evaluation for unsupported Markdown (tables, H4+, callouts), full Medium editor formatting reference, paragraph-by-paragraph UTF-8 RTF copy/paste, PNG clipboard image paste, mandatory 15-second UI cycle pauses, and visual verification.
---

# Medium Publishing Skill (`chrome-devtools-mcp` on macOS)

Use this skill whenever publishing or staging a Markdown article from `security_articles` onto **Medium** (`https://medium.com/new-story` or `https://medium.com/p/<id>/edit`) via `chrome-devtools-mcp`.

---

## 1. Medium Story Editor: Supported Elements, Variants & Limitations

Before editing, know every element Medium's rich-text editor supports and what it rejects.

### Supported Elements & Shortcuts (macOS)

| Element / Variant | Toolbar / `+` Menu | Keyboard / Markdown Shortcut | Notes |
| :--- | :--- | :--- | :--- |
| **Title** | Top heading (`Title`) | Focus top line | Main story H3-level display title. |
| **Subtitle** | Select line under title → small **t** | `Cmd + Opt + 2` | Displayed as deck/preview subtitle. |
| **Kicker** | Line *above* title → small **t** | `Cmd + Opt + 2` | Optional small category label above title. |
| **Large Header (H1)** | Select text → large **T** | `Cmd + Opt + 1` or `# ` + Space | Section heading. |
| **Subheader (H2)** | Select text → small **t** | `Cmd + Opt + 2` or `## ` + Space | Subsection heading. |
| **Bold / Italic** | Select text → **B** / **i** | `Cmd + B` / `Cmd + I` | Standard inline emphasis. |
| **Hyperlink** | Select text → link icon | `Cmd + K` | Paste URL + Enter. |
| **Inline Code** | Wrap in single backticks | `` `code` `` | Monospace inline span. |
| **Block Quote** | Select text → quote icon (1x) | `Cmd + Opt + 5` (1x) or `> ` + Space | Left-bordered quote block. |
| **Pull Quote (Super Quote)** | Select text → quote icon (2x) | `Cmd + Opt + 5` (2x) | Large centered pull quote. |
| **Code Block (Multi-line)** | `+` → **Add a new code block** (`{ }`) | `Cmd + Opt + 6` or ```` ``` ```` + Enter | Preserves `--` flags without smart-dash conversion. |
| **Bulleted List** | Type `- ` or `* ` | `- ` or `* ` + Space | Single-level works best; nested lists flatten. |
| **Numbered List** | Type `1. ` | `1. ` + Space | Sequential list. |
| **Divider / New Part** | `+` → **Add a new part** | `---` on blank line or `Cmd + Enter` | Renders `…` section separator. |
| **Image (Local)** | `+` → **Add an image** | Clipboard `Cmd + V` on blank line | Supports PNG/JPG; `Shift + F` sets featured image; `Opt + Click` sets focal point. |
| **Image (Unsplash)** | `+` → **Add an image from Unsplash** | — | Built-in stock search. |
| **Video / Embed** | `+` → **Add a video** / **Add an embed** | Paste raw URL on blank line + Enter | Auto-embeds YouTube, GitHub, X/Twitter, Gists, Medium stories. |
| **Mention** | Type `@username` | `@` + name | Links profile & notifies on publish. |
| **TK Reminder** | Type `TK` | `TK` | Draft placeholder; Medium blocks publishing until removed. |
| **Shortcuts Help** | — | `Cmd + ?` | Opens Medium's in-editor cheat sheet. |

### Unsupported in Medium (Requires Pre-Evaluation & Analogs)
* **Markdown pipe tables (`| col | ... |`) & HTML `<table>`:** Medium strips table layout and flattens cells.
* **H4–H6 headings (`####`+):** Only Title, Large Header (`T`), and Subheader (`t`) exist.
* **YAML frontmatter (`--- ... ---`):** Must be stripped before pasting.
* **GitHub callouts (`> [!NOTE]`):** Convert to normal Block Quote or bold-prefixed paragraph.
* **LaTeX math (`$...$`) & footnotes (`[^1]`):** Convert to Unicode/plain text or inline links.
* **Smart-typography `--` hazard:** Medium converts `--` to `—` in normal paragraphs. CLI flags (`--no-probe-live`) MUST be placed in inline code or a Code Block (`{ }`).

---

## 2. Step 0: Pre-Evaluate the Article (Before Opening Chrome)

Before touching Chrome or rendering HTML, scan the source `article.md` for unsupported elements and use **only** Medium-supported structures from §1:
1. Check for Markdown tables (`^\|`), nested lists (`^\s{2,}[-*]`), H4+ headings (`^####`), callouts (`\[!(NOTE|TIP|WARNING|IMPORTANT|CAUTION)\]`), YAML frontmatter, LaTeX (`\$\$`), or relative links (`img/`, `./`, `../`).
2. **Ask the user** if any unsupported formatting is present and needs an analog chosen:
   - **Tables** → Offer analogs: (a) `<p><strong>Title</strong></p>` + flat single-level `<ul>` list, (b) rendered PNG image of the table, or (c) embedded GitHub Gist.
   - **Nested lists (`<ul><ul>` / `<ol><ul>`)** → Flatten into `<p><strong>Group</strong></p>` + single-level `<ul>`, or standalone `<p>` paragraphs.
   - **H4+ headings** → Promote to H2 (`##`) or bold paragraph lead-in.
   - **Relative links** → Replace with full `https://github.com/...` URLs (local images use absolute GitHub Pages URLs or separate paste).
3. Strip YAML frontmatter before rendering or pasting.

### Medium `p/import` (GitHub Pages HTML) Formatting Rules
When publishing via static HTML (e.g. `.github/scripts/render_article01_page.py` + `https://medium.com/p/import`) to avoid Cloudflare `403` blocks on CDP browser sessions, enforce these strict rules so Medium's server-side importer drops nothing and creates no duplicate empty boxes:
* **No `<pre>` / `<pre><code>` tags for CLI snippets:** Medium's `p/import` splits `<pre><code class="...">` or appends a second empty grey code box below `<pre>`. Render fenced bash/CLI blocks as `<p><code>line1</code><br><code>line2</code></p>` (which preserves `--` flags without smart-dash conversion and produces zero empty boxes), or embed a GitHub Gist for long multi-line scripts.
* **No short `<p>` or `<li>` items (< ~25 chars) with high `<code>` density:** Medium's Readability-based importer silently strips short items (such as `All OS: ...` or `Key: ...`). Combine short metadata into the parent `<p>` header (e.g. `<p><strong>1. Client</strong> — Schema key: <code>mcpServers</code></p>`) and use descriptive labels (`<strong>macOS / Linux / Windows config path:</strong>`).
* **No `<p>` inside `<blockquote>` and no inter-tag whitespace:** Emit `<blockquote>...</blockquote>` directly and join block tags with `""`.
* **Absolute image URLs & tags:** Use `<figure><img src="https://...png" alt="..."><figcaption>...</figcaption></figure>` and `<meta name="keywords" content="...">`.
* **Cache busting on re-import:** Medium's `p/import` caches previously fetched URLs; append `?v=2`, `?v=3`, etc. when re-importing an updated page.

---

## 3. Step 1: Careful Paragraph-by-Paragraph Copy/Paste

Never dump the entire article in one huge paste—large multi-table/code pastes trigger Medium layout glitches, encoding issues, or autosave failures.

### Encoding Rule (Mandatory on macOS)
When converting Markdown blocks to HTML → RTF for `pbcopy`, **always** include `<meta charset="utf-8">` so `textutil` does not corrupt `—`, `·`, quotes, or emojis into MacRoman mojibake (`â€”`, `Â·`):

```html
<!DOCTYPE html><html><head><meta charset="utf-8"></head><body>...</body></html>
```

Pipe through:
```bash
textutil -stdin -format html -convert rtf -stdout | pbcopy
```

### Pasting Flow (One Block After Another)
1. **Activate Chrome & verify tab:** Run `osascript -e 'tell application "Google Chrome" to activate'`, then `select_page` (`pageId`) on Medium (`https://medium.com/new-story`), then `click` the target editor element (`Title` first, then `Tell your story…`). Never paste without clicking inside the editor first (otherwise `Cmd+V` can hit Chrome's omnibox).
2. **Paste Title:** Copy plain-text title with `pbcopy`, click `Title`, send layout-independent `Cmd+V`:
   ```bash
   osascript -e 'tell application "System Events" to tell process "Google Chrome" to key code 9 using command down'
   ```
3. **Paste Body One Paragraph / Block at a Time:**
   - Convert the next paragraph, heading, or list item to UTF-8 RTF on the clipboard.
   - Send `Cmd+V` (`key code 9 using command down`), then press `Return` (`key code 36`).
   - For **multi-line code blocks**, click `+` → `"Add a new code block"` (or type ```` ``` ```` + Enter) and paste plain text (`pbcopy`) inside the code block so `--` flags are preserved verbatim.
   - **Pause 15 seconds** after each edit/UI cycle (see §5).

---

## 4. Step 2: Copy/Paste Images (Chrome Clipboard Approach)

Use the same macOS clipboard approach proven in `gemini-chrome-devtools` (do **not** use `chrome-devtools-mcp` `upload_file`, which fails with `not within any of the configured workspace roots` under `--autoConnect`):

1. Ensure the cursor is on a blank paragraph in Medium.
2. Load the PNG onto the macOS clipboard and activate Chrome:
   ```bash
   osascript -e 'set the clipboard to (read (POSIX file "/ABS/PATH/TO/image.png") as «class PNGf»)' -e 'tell application "Google Chrome" to activate'
   ```
3. Send layout-independent `Cmd+V`:
   ```bash
   osascript -e 'tell application "System Events" to tell process "Google Chrome" to key code 9 using command down'
   ```
4. **Pause 15 seconds** so the image upload finishes and Medium autosaves.
5. **Cloudflare / `403` Gate Rule:** If Medium displays `"Uh oh! Something went wrong uploading the image"`, `"Story could not be saved"`, or `Attention Required! | Cloudflare` (HTTP `403` on `/deltas` or `/_/upload`), **stop immediately** and ask the user to resolve Cloudflare in Chrome. Never attempt to bypass anti-bot challenges.

---

## 5. Mandatory 15-Second Pause After Any Edit / UI Cycle

After **every** edit, paste, image upload, or UI action cycle:
* Wait **15 seconds** before the next UI action (use the `schedule` tool with `DurationSeconds: 15` and end the turn to wait, rather than shell `sleep`).
* Why: Medium's editor debounces `/deltas` autosaves, processes image uploads asynchronously, and rapid automated bursts trigger Cloudflare `403` rate-limit/anti-bot blocks.

---

## 6. Visual Review of Changes (Do NOT Auto-Publish)

Before finishing:
1. Run both `take_screenshot` and `take_snapshot` (`chrome-devtools-mcp`) across the draft (scrolling if needed) and verify against `article.md`:
   - **Title & headings:** Match `article.md` hierarchy; no stray `#`, `##`, or `**` Markdown syntax.
   - **Encoding:** Em-dashes (`—`), middle dots (`·`), curly quotes, and status emojis render cleanly (zero `â€”` or `Â·`).
   - **Code blocks & CLI flags:** All `--flags` appear as `--`, not `—`.
   - **Images:** Both screenshots (e.g., `img/scan-configs.png`, `img/mcp-vuln-audit.png`) are visible and not stuck in upload or error dialogs.
   - **Links & references:** All hyperlinks are clickable and point to live URLs; no `TK` placeholders remain.
2. **NEVER click Publish automatically.** Leave the article saved as a **Medium Draft** (`https://medium.com/p/<id>/edit`), report the draft URL and visual review results to the user (plus the suggested tags from `publishing.md`), and **ask the user to have a look** and publish when ready.
3. Only after the user confirms it is published, record the published URL and date in `<article_dir>/publishing.md`.
