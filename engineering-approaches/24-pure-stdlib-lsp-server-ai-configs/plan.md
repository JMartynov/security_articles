# Plan — Article #N09: Writing a Zero-Dependency LSP Server in Python: Framing, UTF-16 Offsets, Diagnostics

- **Article ID:** `#N09` *(Wave 9 · Candidate `#1`)*
- **Track & Directory:** `engineering-approaches/24-pure-stdlib-lsp-server-ai-configs/`
- **Target Audience:** `P8: Open-Source MCP Server Maintainer` *(Secondary: `P2: Product / Feature Developer`)*
- **Target Length:** `~1,800–2,100 words`
- **Target Platforms:** `Dev.to` (Primary) → `Substack` → `Medium` | `Reddit` (`r/devops`, 1x) | `Hacker News` (`Show HN`) | `LinkedIn / X`
- **Source Anchors:** `JMartynov/mcp-vulnerabilities` (`v1.8.40`, `ca16124c`): `src/mcp_vulnerabilities/lsp/transport.py`, `src/mcp_vulnerabilities/lsp/server.py`, `src/mcp_vulnerabilities/lsp/diagnostics.py`, `src/mcp_vulnerabilities/cli/handlers/lsp.py`, `tests/test_lsp_diagnostics.py`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P8: Open-Source MCP Server Maintainer` *(Secondary: `P2: Product / Feature Developer`)*
- **Kind of People & Stack:** OSS maintainers and developer-tool authors shipping Python CLI tools (`pipx`, `uvx`, `pyproject.toml`) that validate or lint JSON, JSONC, YAML, and TOML configs for VS Code, Cursor, Claude Code, or Windsurf.
- **Working Scenario:** An OSS maintainer wants their security or config-linting CLI to surface real-time inline squiggles and one-click quick fixes inside Cursor and VS Code without forcing every user to install a heavy async LSP framework (`pygls` + `lsprotocol`) or Node.js extension host dependencies.
- **Active Task / Goal:** Expose a `mytool lsp --stdio` subcommand that speaks JSON-RPC 2.0 `Content-Length` framing, handles incremental document edits (`change: 2`), and emits accurate `textDocument/publishDiagnostics` + `textDocument/codeAction` responses.
- **Current Workflow & Pain Points:**
  1. Naive `sys.stdin.read(n)` on a pipe returns short reads under load, tearing `Content-Length` JSON frames and desynchronizing the stream.
  2. Python `str` indexing counts Unicode codepoints (`len("🚀") == 1`), whereas LSP positions count UTF-16 code units (`2` for `"🚀"`), shifting squiggles and quick-fix edits off-column whenever a config contains emoji or non-BMP characters.
  3. Stray `print()` calls or `logging` handlers on `sys.stdout` corrupt the binary JSON-RPC stream, crashing the editor client.
- **How This Article Resolves It:** Walks through the pure-stdlib framing, UTF-16 offset math, incremental sync, stdout-isolation pattern, and comment-masked diagnostic/quick-fix architecture used in `mcp-vuln lsp --stdio`.
- **Concrete Before → After:**
  - **Before:** Users only discover vulnerable or misconfigured MCP server entries during CI or manual CLI runs; naive stdio wrappers break on short pipe reads, stray `stdout` logs, or emoji in server descriptions.
  - **After:** A ~390-line pure-stdlib transport + server loop (`transport.py` + `server.py`) delivers real-time squiggles and surgical version-bump quick fixes across JSON/JSONC/YAML/TOML with zero framework lock-in.

---

## 1. Core Idea & Value for Readers

You do not need an async framework or code-generated protocol dependency tree to add an LSP `--stdio` mode to a Python CLI tool. By isolating `Content-Length` byte framing, UTF-16 code-unit offset math, and `stdout` stream ownership in ~400 lines of pure Python stdlib, any maintainer can turn an existing config analyzer into a real-time editor language server.

---

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Imagine a developer-tool maintainer adding an `--lsp` flag to a Python config linter so Cursor and VS Code users see inline squiggles as they type. Five minutes into testing, a single emoji in a server description shifts every diagnostic underline one column to the right, and a stray `print()` call silently breaks the JSON-RPC pipe."

- **Framing Check:** Uses explicit third-person hypothetical framing (*"Imagine a developer-tool maintainer..."*) paired with real, verifiable protocol invariants from `mcp-vulnerabilities`. Does not invent first-person anecdotes.

---

## 3. Section-by-Section Outline

1. **Hook & Origin Note:** Why editor diagnostics beat post-hoc CLI failures, plus the Top Origin Note grounded in `JMartynov/mcp-vulnerabilities` (`v1.8.40`).
2. **Why Naive Stdio LSP Servers Break:**
   - Short pipe reads (`stream.read(n)` != `n` bytes) vs. `_read_exact` + `MAX_CONTENT_LENGTH` (16 MiB) + `InvalidRequestError` (`-32600` vs. `-32700`).
   - `sys.stdout` pollution (`print()` / `logging` corrupting binary `Content-Length` headers) and the `raw_out = sys.stdout.buffer; sys.stdout = sys.stderr` guard.
   - Python `str` codepoints vs. LSP UTF-16 code units (surrogate pairs) and `splitlines()` splitting on `U+2028` / `\v`.
3. **Architecture of a Pure-Stdlib LSP Server (`transport.py` + `server.py`):**
   - `read_message`, `_read_exact`, `write_message`, and non-crashing error recovery in `McpConfigLspServer.run()`.
   - Lifecycle state machine (`initialize` → `initialized` → `didOpen` / `didChange` / `didSave` / `didClose` → `shutdown` → `exit` exit-code semantics).
   - Incremental sync (`textDocumentSync.change = 2`) with `_apply_content_changes` and `_position_to_offset` UTF-16 math.
4. **Comment-Safe Diagnostics & Surgical Quick Fixes (`diagnostics.py`):**
   - Comment masking (`_mask_comments`) that preserves 1-to-1 character offsets across JSONC, YAML, and TOML.
   - Entry-scoped version-bump edits (`_compute_version_bump_edit`) vs. full-document quarantine fallback (`_compute_quarantine_edit`).
   - Honest dependency boundary: `transport.py`, `server.py`, and `cli/handlers/lsp.py` are pure stdlib, while `diagnostics.py` reuses existing `pyyaml`, `packaging`, and `ClientConfigFixer` (`ruamel.yaml` / `tomlkit`) already in the CLI.
5. **Trade-Offs & When to Use a Framework:**
   - Where pure stdlib shines (stateless/single-client config linters, CLI subcommands) vs. when `pygls` / `python-lsp-server` makes sense (multi-request concurrency, cancellation tokens, `$/progress`, workspace-wide semantic indexing).
6. **What to Do on Monday (P8/P2 Checklist):**
   - Step 1 (5 mins): Run `mcp-vuln lsp --help` or pipe a framed `initialize` + `shutdown` + `exit` probe over stdio.
   - Step 2 (30 mins): Copy the `transport.py` + `_position_to_offset` UTF-16 pattern into your own Python CLI's `lsp --stdio` handler.
   - Step 3 (Ongoing): Wire unit tests for short reads, `U+2028` line breaks, and non-BMP surrogate pairs into CI.

---

## 4. Multi-Platform Formatting Pre-Check

- **Dev.to (Primary):** Title `<= 128` chars (`78` chars); 4 tags: `python`, `lsp`, `devsecops`, `showdev` (`^[a-z0-9]+$`).
- **Substack:** Subtitle `<= 255` chars; convert Markdown pipe tables to PNGs or flat bullet lists; no `<a><code>...</code></a>`.
- **Medium:** Convert via `scripts/publish/render_medium.py`; no Markdown pipe tables or nested lists.
- **Reddit (`r/devops`):** `1x` only; top personal affiliation disclaimer; self-contained walkthrough; inline PNG (`img/stdlib-lsp-framing.png`).
- **Hacker News (`Show HN`):** `Show HN: Pure-stdlib Python LSP server for AI configs with UTF-16 offsets` (`73` chars `<= 80`).
- **Social (`LinkedIn / X`):** LinkedIn `<= 3,000` chars; X `<= 280` chars, max 2 hashtags (`#Python #DX`).

---

## 5. GitHub Repositories & Standards to Reference

- **Source / Promoted Repos (`<= 3` mentions max):** `JMartynov/mcp-vulnerabilities` (primary anchor), `JMartynov/mcp-fingerprints` (Extended Bottom Invitation Footer).
- **External References / Standards:**
  - Language Server Protocol 3.17 Specification (`microsoft.github.io/language-server-protocol/specifications/lsp/3.17/specification/`) — Base Protocol (`Content-Length`), Position (`utf-16`), `TextDocumentSyncKind.Incremental` (`2`).
  - JSON-RPC 2.0 Specification (`www.jsonrpc.org/specification`) — Error codes `-32700`, `-32600`, `-32601`, `-32603`.
  - `openlawlibrary/pygls` & `python-lsp/python-lsp-server` (for honest architectural comparison).

---

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `comparison.md` — Competitive & architectural comparison matrices.
- `technical_background.md` — Verified technical dossier from live `mcp-vulnerabilities` (`v1.8.40`, `ca16124c`).
- `scenario_report.md` — *(Stage 2)* Reproducible `labrunner` VM execution report.
- `lab/` — Runnable reproduction scripts and `observed_outputs.md`.
- `img/` — Architecture diagram (`stdlib-lsp-framing.{svg,png}`) and *(Stage 2)* terminal screenshots.
- `publishing.md` — Platform metadata, submission tracker, Stage 2 plan, and Step 8 review log.
