---
name: gemini-chrome-devtools
description: Interact with Google Gemini (gemini.google.com) via chrome-devtools-mcp on macOS, including attaching PNG screenshots and pasting large prompts without reading big files into LLM context, plus timeouts and prompt-building recommendations.
---

# Gemini + `chrome-devtools-mcp` Interaction Skill

Use this skill whenever automating **Google Gemini** (`https://gemini.google.com/app/...` or `https://gemini.google.com/notebook/...`) through `chrome-devtools-mcp` on macOS, especially when attaching images or submitting large multi-section prompts (such as Step 8 article reviews).

---

## 1. Core Rule: Zero Big-File Context Bloat

**NEVER** base64-encode images and read them through `read_file` or pass them in `evaluate_script` arguments. It wastes tokens, hits output limits, and is slow.

Instead, transfer both **images** and **large prompts** via the **macOS system clipboard** + **Chrome focus** + **layout-independent `Cmd+V`** (`key code 9`).

### Why Alternative Attachment Methods Fail on `gemini.google.com`
* **`chrome-devtools-mcp` `upload_file`:** Fails with `not within any of the configured workspace roots` when `chrome-devtools-mcp` is launched via `--autoConnect` with `cwd=/`.
* **`fetch("http://127.0.0.1:...")` in `evaluate_script`:** Blocked by Gemini's `Content-Security-Policy` (`connect-src`).
* **`window.open` + `postMessage`:** Blocked by Gemini's `Cross-Origin-Opener-Policy` (severs `window.opener`).
* **`chrome-devtools-mcp` `press_key` (`Meta+v`):** Synthetic CDP key events do not read the macOS OS clipboard.
* **`navigator.clipboard.read()`:** Triggers a Chrome permission prompt and stalls `evaluate_script` until the 3-minute MCP timeout (`context deadline exceeded`).

---

## 2. Step-by-Step Workflow (macOS)

### Step 0: User-Side Chrome & `chrome-devtools-mcp` Startup (Pre-Flight)
If `list_pages` fails with `Could not find DevToolsActivePort ... Unexpected server response: 404`:
1. **Enable remote debugging in the target Chrome window:** Open a tab to `chrome://inspect/#remote-debugging` and check **Allow remote debugging for this browser instance** (Chrome prints the bound address, e.g. `Server running at: [::1]:9222`).
2. **Avoid `--autoConnect` conflicts:** If multiple Chrome processes run (e.g. regular Chrome plus `--user-data-dir=/Users/ivan/chrome-automation --remote-debugging-port=9222`) or a stale `~/Library/Application Support/Google/Chrome/DevToolsActivePort` points to an old UUID, `--autoConnect` fails with `404`.
3. **Connect directly via `--browserUrl`:** In both `~/.gemini/config/mcp_config.json` and `~/.gemini/antigravity/mcp_config.json`, use camelCase **`--browserUrl`** (not `--browser-url`) matching Chrome's bound host/port, e.g. `"--browserUrl=http://[::1]:9222"`.
4. **Reload the MCP server from the Antigravity Desktop App:** Config edits do **not** hot-reload running `stdio` MCP servers, and the Desktop App has **no `/mcp` slash command** (`/mcp` is CLI-only in `agy`). Ask the user to open **Plugins → Installed → MCP Servers** (or `... → MCP Servers → Manage MCP Servers`) and click **Refresh** on `chrome-devtools-mcp` (or restart the Antigravity desktop app).

### Step 1: Select or Open the Gemini Tab & Verify Model
1. Call `list_pages` (or `new_page` with `https://gemini.google.com/app` so unrelated user tabs remain untouched), then `select_page` on the target `pageId`.
2. Call `take_snapshot` (`pageId`) and locate:
   * Prompt textbox `uid` (e.g., `textbox "Введите запрос для Gemini"` or `"Enter a prompt here"`).
   * Model selector button (ensure `Авто` / `Auto` is active).

### Step 2: Attach PNG Screenshots via Native Clipboard + `Cmd+V` (or In-Browser `<canvas>` Paste)
For each PNG file:
1. Put the PNG onto the macOS clipboard and activate Google Chrome:
   ```bash
   osascript \
     -e 'set the clipboard to (read (POSIX file "/ABS/PATH/TO/image.png") as «class PNGf»)' \
     -e 'tell application "Google Chrome" to activate'
   ```
2. Focus the Gemini prompt textbox via `chrome-devtools-mcp` `click` (`pageId`, `uid` of the textbox) **while Chrome is active**.
3. Send layout-independent `Cmd+V` (key code `9` = physical `V`, works even on Russian/non-Latin keyboard layouts):
   ```bash
   osascript -e 'tell application "System Events" to tell process "Google Chrome" to key code 9 using command down'
   ```
4. **Dual-Chrome / `-1712` Fallback (In-Browser `<canvas>` SVG → PNG `ClipboardEvent`):** When multiple Chrome instances run on macOS and `osascript` `key code 9` misses the target window (`attached === 0`), render each `.svg` visual onto an in-browser `<canvas>` inside `evaluate_script`, call `canvas.toBlob(..., "image/png")`, wrap in `new File([blob], name, { type: "image/png" })`, add to `DataTransfer`, and dispatch `new ClipboardEvent("paste", { bubbles: true, cancelable: true, clipboardData: dt })` directly onto `.ql-editor` (zero base64 context bloat).
5. Verify the attachment count via `evaluate_script` (wait ~1s for upload chip to render):
   ```javascript
   () => new Promise(r => setTimeout(() => r({
     attached: document.querySelectorAll('button[aria-label*="Удалить"], button[aria-label*="Remove"]').length
   }), 1000))
   ```

### Step 3: Paste Large Prompts (`pbcopy` + `Cmd+V` or In-Tab `ClipboardEvent`)
Do **not** pass huge multi-kilobyte prompts through `fill` (which can truncate or mangle newlines/markdown).
* **Primary Method (`pbcopy` + `Cmd+V`):** Pipe from Python to `pbcopy`, activate Chrome, click textbox `uid`, and send `key code 9 using command down` (verify `textLen > 0` before sending):
  ```bash
  python3 build_prompt.py | pbcopy && osascript -e 'tell application "Google Chrome" to activate'
  ```
* **Multi-Window Safe In-Tab Method (when multiple Chrome processes run on macOS):** `osascript` `activate` + `key code 9` can target another Chrome window (`textLen: 1`). For plain-text prompts, inject via `ClipboardEvent("paste")` directly onto the focused editor inside `evaluate_script` (assemble lines with `[...].join("\n")` to avoid unescaped backticks inside JS template literals):
  ```javascript
  async () => {
    const el = document.querySelector('[aria-label="Введите запрос для Gemini"], [aria-label*="Enter a prompt"]');
    if (!el) return { error: "no_editor" };
    el.focus();
    const text = ["line 1", "line 2"].join("\n");
    const dt = new DataTransfer();
    dt.setData("text/plain", text);
    el.dispatchEvent(new ClipboardEvent("paste", { bubbles: true, cancelable: true, clipboardData: dt }));
    await new Promise(r => setTimeout(r, 400));
    if ((el.innerText || "").trim().length < 20) {
      document.execCommand("insertText", false, text);
      await new Promise(r => setTimeout(r, 400));
    }
    const send = document.querySelector('button[aria-label*="Отправить"], button[aria-label*="Send"]');
    return { textLen: (el.innerText || "").length, sendDisabled: send?.disabled || send?.getAttribute("aria-disabled") };
  }
  ```
* Always verify `textLen`, `attached`, `mode`, and `sendDisabled` in-tab before clicking Send:
```javascript
() => {
  const send = document.querySelector('button[aria-label*="Отправить"], button[aria-label*="Send"]');
  if (!send || send.disabled || send.getAttribute("aria-disabled") === "true") return { error: "not_ready" };
  send.click();
  return { clicked: true };
}
```

---

## 3. Timeouts & Waiting for Gemini Responses

* **MCP Tool Timeout:** `chrome-devtools-mcp` tool calls time out after **3 minutes** (`context deadline exceeded`). Never run `evaluate_script` that blocks indefinitely (e.g., waiting on permission dialogs).
* **`wait_for` Pitfall:** **Never** use `wait_for` on a string that already exists in your prompt (such as `"VERDICT:"`), because `wait_for` matches the prompt in the DOM and returns immediately!
* **Recommended Wait Pattern (Non-Polling):**
  1. Use `schedule` (`DurationSeconds: 25`–`45` for long reviews with image attachments) and end your turn cleanly instead of polling in a loop.
  2. When woken up, run one `evaluate_script` to check generation status and extract the last response:
     ```javascript
     () => {
       const stopBtn = document.querySelector('button[aria-label*="Остановить"], button[aria-label*="Stop"]');
       const msgs = [...document.querySelectorAll('message-content, model-response, .model-response-text, .markdown')];
       const last = msgs[msgs.length - 1];
       return {
         isGenerating: !!stopBtn,
         msgCount: msgs.length,
         lastText: last?.innerText || ""
       };
     }
     ```
  3. If `isGenerating` is still `true`, `schedule` another `20`–`30` seconds and wait.

---

## 4. Recommendations for Building Review Prompts

1. **State Iteration & Delta Upfront:** Open with the exact iteration (e.g., `Iteration 2 of max 3`) and a bullet list of concrete changes made since the previous iteration so Gemini does not re-flag resolved items.
2. **Enforce Triage Tags:** Require Gemini to classify every finding so downstream agents can route fixes deterministically:
   * `[GEMINI_FIXABLE]` — prose, clarity, formatting, or persona alignment edits.
   * `[APP_STEP_BACK -> Step 2|3|5]` — factual, lab, or screenshot mismatches requiring pipeline re-runs.
3. **Require a Machine-Parseable Verdict Line:** Ask for a standalone final line (`VERDICT: APPROVED` or `VERDICT: CHANGES_REQUIRED`).
4. **List Attached Images Explicitly:** Include exact filenames and pixel dimensions (e.g., `img/scan-configs.png (1055x272)`) in a dedicated `## Attached Screenshots` section so Gemini cross-checks the visual attachments against the prose.
5. **Separate Context Blocks Clearly:** Use `---` horizontal rules between `plan.md`, `technical_background.md`, `scenario_report.md`, and `article.md` so long prompts remain easy for the model to parse.
