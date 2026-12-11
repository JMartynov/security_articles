---
name: substack-publish
description: Create, validate, and stage Substack article drafts in Chrome via chrome-devtools-mcp using sanitized HTML chunks and in-browser PNG clipboard paste, without publishing or emailing subscribers.
---

# Substack Publishing Skill (Chrome Draft Workflow)

Use this skill when creating, validating, and staging an article from `security_articles` as a **Substack Draft** in the user's open Chrome browser (`chrome-devtools-mcp`).

**CRITICAL SAFETY RULE:** **NEVER** click **Continue**, **Publish**, or **Send to everyone** automatically. Always stop at the saved **Draft** state (`● Saved`), run visual + DOM validation, and present the draft URL to the user for manual review and publishing.

---

## 1. Platform Formatting Rules & Constraints
* **Editor Engine:** Substack uses a TipTap / `.ProseMirror` rich-text editor (`https://<pub>.substack.com/publish/post?type=newsletter`), with separate `textarea[placeholder="Title"]` and `textarea[placeholder="Add a subtitle…"]` inputs.
* **Tables:** **Not supported** (dropped completely). Convert tables to flat bulleted lists or render them to PNGs.
* **Code Blocks:** Multi-line `<pre><code class="language-python">` / `language-bash` blocks are preserved, **except** `class="language-text"` can be misparsed as LaTeX math—strip `language-text` classes before inserting.
* **Links + Inline Code Quirk:** Substack drops `<a>` links that wrap `<code>` (`<a href="..."><code>foo</code></a>`). Keep link text as plain text outside `<code>`.
* **Top Origin Note & Bottom Invitation Footer:** Verify both are present per `AGENT.md` §2 & §4 and that both `JMartynov/mcp-fingerprints` and `JMartynov/mcp-vulnerabilities` links survive insertion.
* **Limits:** Subtitle must be **strictly `<= 255` characters** (exceeding breaks draft save); up to 5 tags.
* **Canonical URL:** Set manually under **Settings → SEO Options → Canonical URL**.

---

## 2. Chrome Browser Automation Workflow (Draft Only)

1. **Validate Metadata & Export Locally:**
   ```bash
   python3 scripts/publish/render_substack.py --article <category>/<NN-slug>/article.md
   ```
   Confirm `subtitle <= 255` chars, zero Markdown pipe tables, zero `language-text` fences, and zero `<a><code>` wrappers.

2. **Open New Article Draft in Chrome (`chrome-devtools-mcp`):**
   - Run `list_pages` to find the logged-in Substack dashboard tab (`https://<pub>.substack.com/publish/home`).
   - Select the page (`select_page`), click **Create** → **Article** (or navigate to `https://<pub>.substack.com/publish/post?type=newsletter`).

3. **Fill Title & Subtitle:**
   - Use `fill` on `textarea[placeholder="Title"]` and `textarea[placeholder="Add a subtitle…"]`.

4. **Insert Body Chunks & PNG Images in Order:**
   - Split `article.md` at `![...](img/*.png)` image markers into alternating **sanitized HTML chunks** and **PNG images**.
   - **Zero inter-tag newlines (`>\n<` → `><`):** Never include literal `\n` characters between HTML block tags (`</p>\n<p>`, `</p>\n<ul>`, `</blockquote>\n<p>`) when calling `document.execCommand("insertHTML", false, html)`—TipTap/ProseMirror converts every inter-tag newline into an empty `<p><img class="ProseMirror-separator"><br></p>` spacer, creating large vertical gaps.
   - **Single `<blockquote>` only (no nested double orange bars):** Insert `<blockquote>...</blockquote>` cleanly (without wrapping subsequent paragraphs) and verify in the DOM that `pm.querySelectorAll("blockquote blockquote").length === 0`. If TipTap wraps an outer `<blockquote>`, unwrap it immediately.
   - Before each insertion, collapse the selection to the end of `.ProseMirror`.
   - **HTML Chunks:** Insert via `document.execCommand("insertHTML", false, html)` inside `.ProseMirror` (with all blocks joined by `""`).
   - **PNG Images:** Do **not** use `chrome-devtools-mcp` `upload_file` (blocked outside configured workspace roots). Instead, render the `.svg` (or PNG) onto an in-browser `<canvas>` → `canvas.toBlob(..., "image/png")` → `new File([blob], name, { type: "image/png" })` → `ClipboardEvent("paste", { bubbles: true, cancelable: true, clipboardData: dt })` on `.ProseMirror`. Wait ~2s for Substack CDN upload (`substackcdn.com`), then move selection to the end of `.ProseMirror` before the next `insertHTML`.
   - **Post-Insert Empty-Paragraph Cleanup:** Remove any empty `<p>` spacers left by ProseMirror (`p.textContent.trim() === "" && !p.querySelector("img:not(.ProseMirror-separator)")`) and dispatch an `input` event so Substack autosaves minimal paragraph spacing.

5. **Validate Draft (DOM Audit + Visual Check):**
   - Run `evaluate_script` to verify:
     - Top-left save indicator reads `Saved`.
     - `pm.querySelectorAll("blockquote blockquote").length === 0` (single orange bar only).
     - Zero empty `<p>` spacer nodes (`p.textContent.trim() === "" && !p.querySelector("img:not(.ProseMirror-separator)")`).
     - All `<h2>` headings (`1..N`) are present in exact order with zero duplicates.
     - All `<pre>` code blocks and `<a>` links are intact.
     - All uploaded `substackcdn.com` `<img>` elements have `complete === true && naturalWidth > 0`.
   - Run `take_screenshot` on both the `TL;DR` area and a list/code section, and inspect with `read_file` to confirm single-bar `blockquote`, minimal paragraph gaps, inline code pills, and clean typography.

6. **Record Draft URL & Stop (or Proceed to Next-Page Tags Setup):**
   - Record the draft URL (`https://<pub>.substack.com/publish/post/<id>`) in `<category>/<NN-slug>/publishing.md` with status `Draft Staged (Substack)`.
   - If the user asks to fill in the **next page** (the **Publish** dialog opened by **Continue**), follow §3 below—still **never** clicking **Send to everyone now**.

---

## 3. Next Page: Publish Dialog (Tags, Audience & Delivery Settings)

When the user opens (or asks you to fill) the **Publish** dialog next to the draft (`dialog "Publish"`):

1. **Select 5 High-Value Tags (`substack_tags`):**
   - Read the 5 `substack_tags` from `article.md` YAML frontmatter (choosing broad discovery tags + specific technical tags, max 5).
   - Click `combobox "Select or create tags"` inside the **Publish** dialog.
   - Insert each tag **sequentially** (`type_text` → `press_key` `Enter`) so none are dropped by fast concurrent input.
   - Press `Escape` to close the autocomplete dropdown and verify via `take_screenshot` that all 5 tag chips are visible.
2. **Verify Audience, Comments & Delivery:**
   - Confirm **Who can see your full post** (`Everyone` unless specified), **Who can comment** (`Everyone`), and **Delivery** (`Send via email and the Substack app`) match the user's intent.
3. **Never Click `Send to everyone now`:**
   - Leave the **Publish** dialog open and ready for the user's final click. Ask the user to review the tags and publish manually.
