# Publishing — Article #N09

## 1. Metadata

| Field | Value |
|:---|:---|
| Article ID | `#N09` *(Wave 9 · Candidate `#1`)* |
| Title | *Writing a Zero-Dependency LSP Server in Python: Framing, UTF-16 Offsets, Diagnostics* |
| Slug | `24-pure-stdlib-lsp-server-ai-configs` |
| Subtitle | *Pure-stdlib Content-Length framing, UTF-16 surrogate-pair offset math, and comment-safe quick fixes for AI config files in Python.* |
| Subtitle length | **130 / 255** chars (verified) |
| Primary Platform | `Dev.to` |
| Dev.to Tags | `python`, `lsp`, `devsecops`, `showdev` *(4 lowercase alphanumeric tags)* |
| Cross-Post Order | `Dev.to` → `Substack` → `Medium` |
| Substack Tags (5) | `Python`, `Language Server Protocol`, `DevSecOps`, `Software Engineering`, `Developer Tools` |
| Reddit Target (`1x`) | `r/devops` *(requires top personal affiliation disclaimer + self-contained walkthrough + inline PNG)* |
| Hacker News Title | `Show HN: Pure-stdlib Python LSP server for AI configs with UTF-16 offsets` *(73 / 80 chars)* |
| Repo Anchors | `JMartynov/mcp-vulnerabilities` (`v1.8.40`, `ca16124c`) + `JMartynov/mcp-fingerprints` *(footer)* |
| Status | `Ready` *(Stage 2A `labrunner` + Stage 2B authoring & Step 8 3-round Gemini review `APPROVED`)* |

---

## 2. Image Alt Text

- `img/stdlib-lsp-framing.png` — *Architecture diagram showing the pure-stdlib LSP stdio pipeline: Content-Length exact-byte framing in transport.py, UTF-16 surrogate-pair offset math and incremental sync in server.py, stdout-to-stderr isolation in cli/handlers/lsp.py, and comment-masked diagnostics and quick-fix edits in diagnostics.py.*
- `img/labrunner-framing-utf16.png` — *Ubuntu 24.04.5 LTS Lima VM terminal capture showing demo_framing_and_utf16.py reassembling 23 short pipe reads, rejecting non-dict JSON and duplicate headers, and slicing exact UTF-16 offsets across emoji and U+2028 line breaks.*
- `img/labrunner-live-lsp-stdio.png` — *Ubuntu 24.04.5 LTS Lima VM terminal capture showing demo_live_lsp_stdio.py running mcp-vuln lsp --stdio (1.8.40 from PyPI) through initialize, didOpen diagnostics, Upgrade quick-fix codeAction, incremental didChange, and clean shutdown/exit.*

---

## 3. Platform Targets & Guardrails

- **Dev.to (Primary):** Title `<= 128` chars (`82` chars); 4 tags (`python`, `lsp`, `devsecops`, `showdev`); set canonical URL on Dev.to before cross-posting.
- **Substack:** Subtitle `<= 255` chars (`130` chars); convert Markdown pipe tables to PNGs or flat bullet lists; no `<a><code>...</code></a>`; no `text` fence tags.
- **Medium:** Convert via `scripts/publish/render_medium.py`; no Markdown pipe tables or nested lists.
- **Reddit (`r/devops`):** Strictly `1x` community post; include top personal affiliation disclaimer linking `JMartynov/mcp-vulnerabilities`; keep the post self-contained with `img/stdlib-lsp-framing.png` inline.
- **Hacker News (`Show HN`):** Exact title `Show HN: Pure-stdlib Python LSP server for AI configs with UTF-16 offsets` (`73` chars `<= 80`).
- **Social (`LinkedIn / X`):**
  - LinkedIn (`<= 3,000` chars): Summarize pure-stdlib `Content-Length` framing, UTF-16 surrogate-pair offset math, and `stdout` isolation for `mcp-vuln lsp --stdio`.
  - X (`<= 280` chars, max 2 hashtags): *Zero-dep Content-Length framing and UTF-16 surrogate math for real-time config diagnostics.* `#Python #DX` (`103` chars).

---

## 4. Pre-Publication Checklist

- [x] Subtitle verified at `130 / 255` chars; Dev.to title verified at `82 / 128` chars; HN title verified at `73 / 80` chars; Dev.to tags verified (`4` lowercase alphanumeric tags).
- [x] Live code anchors (`v1.8.40`, `ca16124c`) inspected and documented in `technical_background.md`; `pytest tests/test_lsp_diagnostics.py` verified (`28 passed in 0.30s`).
- [x] `img/stdlib-lsp-framing.svg` rendered to `img/stdlib-lsp-framing.png` and visually inspected.
- [x] Standalone `lab/` scripts tested locally with outputs captured in `lab/observed_outputs.md`.
- [x] **Stage 2A (`labrunner`):** Executed inside isolated zero-mount Ubuntu `24.04.5 LTS` Lima VM `lab-n09` (`vm_type="vz"`, `mounts=[]`, `ephemeral=True`); verified `mcp-vulnerabilities==1.8.40` from PyPI (`mcp-vuln 1.8.40`), captured `labrunner-framing-utf16.{svg,png}` and `labrunner-live-lsp-stdio.{svg,png}`, wrote `scenario_report.md`, and deleted `lab-n09` (`limactl list` empty).
- [x] **Stage 2B (Authoring & Step 8 Gemini Review):** `article.md` drafted (`1,907` words, Top Origin Note + Extended Bottom Invitation Footer, 5 `substack_tags`, 4 lowercase `devto_tags`, zero pipe tables), Step 4 (3 pre-draft rounds) and Step 8 Rounds 1, 2, and 3 (with all 3 PNGs attached via in-browser `<canvas>` `toBlob("image/png")` -> `ClipboardEvent("paste")`) all `VERDICT: APPROVED`.

---

## 5. Stage 2 `labrunner` Execution Plan

1. **Provision Scratch `labrunner`:** Clone `https://github.com/JMartynov/labrunner.git` into a temporary `/tmp` or scratch directory (never commit `labrunner` into `security_articles`).
2. **Zero-Mount Lima VM:** Create an ephemeral VM via `LimaSpec(vm_type="vz", mounts=[])`.
3. **Install & Verify Inside Guest:**
   - Install `mcp-vulnerabilities==1.8.40` from PyPI inside a clean venv (`/tmp/venv`).
   - Run `lab/demo_framing_and_utf16.py` (pure-stdlib short-read framing + UTF-16 surrogate-pair offset precision on emoji/`U+2028` config).
   - Run `lab/demo_live_lsp_stdio.py` spawning `mcp-vuln lsp --stdio` over real `subprocess.Popen` pipes, sending framed `initialize`, `initialized`, `textDocument/didOpen` (with an emoji in a sibling key + vulnerable `@demo/vulnerable-mcp@1.0.0` or real advisory package), `textDocument/codeAction`, incremental `textDocument/didChange`, `shutdown`, and `exit`.
4. **Capture Terminal Evidence:** Render terminal SVG/PNG screenshots into `img/` (showing exact CLI/Python commands on or right above the screenshot) and write `scenario_report.md`.
5. **Cleanup:** Run `limactl delete -f <vm_name>` and remove all temporary `labrunner` clones/scratch directories immediately after saving `scenario_report.md` and `img/` assets.

---

## 6. Step 8 Review Log

| Round | Reviewer | Focus | Outcome |
|:---:|:---|:---|:---|
| Step 4 (1–3) | Gemini (`Auto` / `pageId 25`) | Fact-check (`444`-line pure-stdlib boundary vs. `947`-line `diagnostics.py`, `68`-byte body = `23` reads, FD-1 caveat), `P8`/`P2` Persona Swap Test, 7-section pacing & zero-table polish | `LOCKED` |
| Step 8 R1 (Attempt 1) | Gemini (`Auto` / `pageId 26`) | Reader value, `P8`/`P2` hook, structure, Monday checklist | `VERDICT: APPROVED` (`3` `NON-BLOCKING` fixes applied) |
| Step 8 R2 (Attempt 1) | Gemini (`Auto` / `pageId 26`) | Sentence length (`12–20` words), active voice, scannability | `VERDICT: APPROVED` (`3` `NON-BLOCKING` micro-edits applied) |
| Step 8 R3 (Attempt 1) | Gemini (`Auto` / `pageId 26` + 3 PNGs) | Visual inspection (`stdlib-lsp-framing.png`, `labrunner-framing-utf16.png`, `labrunner-live-lsp-stdio.png`), CLI usage, repo ground truth (`v1.8.40`, `ca16124c`), `AGENT.md` §4–§6 compliance | `VERDICT: APPROVED` (`1` `NON-BLOCKING` `line=1` vs `line=0` note applied) |
