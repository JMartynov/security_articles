# Technical Background — Article #N09: Pure-Stdlib LSP Server for AI Configs

> **Verification Date:** `2026-12-29`  
> **Source Repo:** `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities` (`v1.8.40`, commit `ca16124c`)  
> **Scope:** LSP transport, stdio server loop, UTF-16 offset math, incremental sync, diagnostics, quick-fix code actions, and CLI wiring (Task 175).

---

## 1. Module Layout & Dependency Boundary

| File | Lines | Key Symbols | Runtime Dependencies |
|:---|---:|:---|:---|
| `src/mcp_vulnerabilities/lsp/__init__.py` | `34` | Re-exports `McpConfigLspServer`, `compute_diagnostics`, `compute_code_actions`, `read_message`, `write_message`, severity constants | Pure stdlib |
| `src/mcp_vulnerabilities/lsp/transport.py` | `105` | `MAX_CONTENT_LENGTH`, `InvalidRequestError`, `read_message`, `_read_exact`, `write_message` | Pure stdlib (`json`, `typing`) |
| `src/mcp_vulnerabilities/lsp/server.py` | `282` | `McpConfigLspServer`, `_apply_content_changes`, `_position_to_offset` | Pure stdlib (`logging`, `sys`, `typing`) + `VulnerabilityMatcher` |
| `src/mcp_vulnerabilities/lsp/diagnostics.py` | `947` | `LSP_SOURCE`, `SEVERITY_ERROR/WARNING/INFO`, `_split_lines_keepends`, `_mask_comments`, `_utf16_len`, `_offset_to_position`, `find_server_range`, `compute_diagnostics`, `compute_code_actions`, `_compute_version_bump_edit`, `_compute_quarantine_edit` | Stdlib (`json`, `re`, `sys`, `pathlib`, `urllib.parse`, `tomllib` on 3.11+) + `pyyaml`, `packaging`, `ClientConfigParser`, `ClientConfigFixer`, `VulnerabilityMatcher` |
| `src/mcp_vulnerabilities/cli/handlers/lsp.py` | `57` | `_configure_stderr_logging`, `_load_matcher`, `handle_lsp` | Pure stdlib (`argparse`, `logging`, `sys`, `pathlib`) + `VulnerabilityMatcher` |
| `tests/test_lsp_diagnostics.py` | `938` | `TestTransportFraming`, `TestSeverityMapping`, `TestLspLifecycle`, `TestDiagnostics`, `TestCodeActions`, `TestCliHandler` (`28` tests) | `pytest` |

**Honest dependency boundary:** The protocol layer (`transport.py` + `server.py` + `cli/handlers/lsp.py`, totaling `444` lines) has **zero third-party imports**—it uses only Python's standard library. `diagnostics.py` (`947` lines) reuses the CLI's existing parser/fixer stack (`pyyaml`, `packaging`, `ruamel.yaml`, `tomlkit`) rather than reimplementing YAML/TOML parsing.

---

## 2. `Content-Length` Framing & Error Recovery (`transport.py`)

### Exact-Byte Reading (`_read_exact`)
- Pipes and sockets can return fewer bytes than requested on `stream.read(size)`.
- `_read_exact(stream, size)` loops while `remaining > 0`, appending chunks until `size` bytes are collected or `stream.read(remaining)` returns `b""` (EOF).
- If `len(body) < content_length`, `read_message` raises `ValueError("Unexpected EOF: expected {content_length} bytes, got {len(body)}")`.

### Header Validation & Bounds
- `MAX_CONTENT_LENGTH = 16 * 1024 * 1024` (`16 MiB`) prevents unbounded allocation from a malicious or corrupted header.
- `read_message` returns `None` **only** on clean EOF before any header line is read (`if not raw_line and not headers: return None`).
- Rejects with `ValueError`:
  - Non-ASCII header lines (`raw_line.decode("ascii")`)
  - Header lines without `:`
  - Duplicate `Content-Length` headers (`header_name == "content-length" and "content-length" in headers`)
  - Missing `Content-Length`, non-integer `Content-Length`, negative `Content-Length`, or `content_length > MAX_CONTENT_LENGTH`
  - Invalid UTF-8 or invalid JSON in the body
- Rejects with `InvalidRequestError(ValueError)` when decoded JSON is valid JSON (e.g., `[]` or `"hi"`) but not a `dict`.

### Writing (`write_message`)
- Serializes with compact UTF-8 JSON (`json.dumps(payload, separators=(",", ":"), ensure_ascii=False).encode("utf-8")`).
- Writes `f"Content-Length: {len(body)}\r\n\r\n".encode("ascii")` followed by `body` and `stream.flush()`.

---

## 3. Stdio Server Lifecycle & Non-Crashing Loop (`server.py`)

- `McpConfigLspServer.run()` loops until `self._exit_requested` or clean EOF:
  - `InvalidRequestError` → sends JSON-RPC `-32600` (`Invalid Request`) with `id: None` and continues.
  - `ValueError` → sends JSON-RPC `-32700` (`Parse error`) with `id: None` and continues.
  - `BrokenPipeError` / `OSError` → exits cleanly returning `0` if `shutdown` was requested, else `self._exit_code` (`1`).
  - Unhandled `Exception` inside `handle_message` → sends JSON-RPC `-32603` (`Internal error`) if `"id"` was present.
- Supported methods:
  - `initialize` → advertises `textDocumentSync: {"openClose": True, "change": 2, "save": {"includeText": True}}` (incremental sync) and `codeActionProvider: {"codeActionKinds": ["quickfix"]}`, plus `serverInfo: {"name": "mcp-vulnerabilities-lsp", "version": __version__}`.
  - `initialized` → no-op notification.
  - `textDocument/didOpen`, `textDocument/didChange`, `textDocument/didSave`, `textDocument/didClose` → updates `self._documents[uri] = (text, version)` and publishes `textDocument/publishDiagnostics`.
  - `textDocument/codeAction` → invokes `compute_code_actions` for the requested range/context.
  - `shutdown` → sets `self._shutdown_requested = True`, returns `result: None`; subsequent requests receive `-32600` (`Server is shutting down`).
  - `exit` → sets `self._exit_code = 0 if self._shutdown_requested else 1` and breaks the loop.
  - Unknown method with `"id"` → `-32601` (`Method not found`).

---

## 4. UTF-16 Offset Math & Line-Break Hardening (`server.py` + `diagnostics.py`)

### Why Python `str` Indexing Breaks LSP
- LSP 3.17 defines `Position.character` in **UTF-16 code units** (`utf-16`).
- Python 3 strings index by **Unicode codepoints**: `len("🚀") == 1`, whereas `"🚀"` (`U+1F680 > 0xFFFF`) is a surrogate pair in UTF-16 (`2` code units).
- **Forward conversion (`_position_to_offset` in `server.py`):**
  ```python
  while col < len(line_body) and utf16_pos < character:
      ch = line_body[col]
      utf16_pos += 2 if ord(ch) > 0xFFFF else 1
      col += 1
  ```
- **Reverse conversion (`_utf16_len` & `_offset_to_position` in `diagnostics.py`):**
  ```python
  def _utf16_len(s: str) -> int:
      return len(s.encode("utf-16-le")) // 2
  ```
- **Line-break hardening (`_split_lines_keepends`):** Python's `str.splitlines()` splits on `U+2028` (Line Separator), `U+2029`, `\v`, and `\f`, whereas LSP only splits on `\r\n`, `\r`, and `\n`. `_split_lines_keepends` uses `_LINE_BREAK_RE = re.compile(r"\r\n|\r|\n")` so `U+2028` never desynchronizes line numbers.
- **Inverted incremental ranges:** `_apply_content_changes` swaps `start_offset, end_offset` if `start_offset > end_offset`, preventing duplicated text.

---

## 5. Comment-Safe Diagnostics & Quick-Fix CodeActions (`diagnostics.py`)

- **Comment masking (`_mask_comments`):** Replaces JSONC (`//`, `/*...*/`), YAML (`#`), and TOML (`#`) comments with spaces while preserving `\r` and `\n` (`_blank_preserving_breaks`). Every character offset in `masked` matches `text` 1-to-1, so regexes never match commented-out package versions.
- **Multi-format parsing (`parse_config_text`):** Supports `.json`, `.jsonc`, `.yaml`/`.yml`, and `.toml`, skips instruction files (`ClientConfigParser.is_instruction_file`, e.g., `CLAUDE.md`), and returns `([], fmt)` gracefully on malformed syntax without crashing the LSP loop.
- **Entry-scoped range & version-bump edits:** `_find_server_entry_span` locates the exact server block (including `mcpServers`, `servers`, `mcp_servers`, `context_servers`, `extensions`, `mcp.servers`, and Claude Code `projects.<project>.mcpServers`). `_compute_version_bump_edit` uses trailing version boundaries (`_VER_TRAIL_BOUNDARY = r"(?![A-Za-z0-9._+-])"`) so `1.0` does not match `1.0.2`.
- **Two quick-fix kinds (`compute_code_actions`):**
  1. `Upgrade <pkg> to <safe_version>` / `Pin <pkg> to <safe_version>` (`isPreferred: True` when a safe version exists).
  2. `Disable/quarantine vulnerable server '<name>'` via `ClientConfigFixer` (`isPreferred: True` when no patched version exists, e.g., unpatched advisories).

---

## 6. CLI Stdout Isolation (`cli/handlers/lsp.py`)

- Entry point: `mcp-vuln lsp --stdio` (or `mcp-vulnerabilities lsp --stdio`; `--stdio` defaults to `True`, `--no-stdio` exits `2`).
- Stream safety:
  1. `_configure_stderr_logging()` moves any `logging` handler attached to `sys.stdout` onto `sys.stderr`.
  2. `raw_out = sys.stdout.buffer` captures the underlying binary stream, then `sys.stdout = sys.stderr` inside `try ... finally` so any stray `print()` in dependencies goes to `stderr` instead of corrupting `Content-Length` frames on `stdout`.

---

## 7. Local Verification Results (`2026-12-29`)

Ran `PATH="$PWD/.venv/bin:$PATH" .venv/bin/pytest tests/test_lsp_diagnostics.py -v` in `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities`:
- **`28 passed in 0.30s`** (covers framing, `InvalidRequestError`, severity mapping, lifecycle handshake, `U+2028`/inverted-range hardening, JSON/YAML/TOML diagnostics, malformed config resilience, `didSave`/`didClose`, `CLAUDE.md` ignore, upgrade/pin/quarantine `codeAction`, comment-safe JSONC/YAML/TOML scoping, version-prefix `1.0` vs `1.0.2`, Claude Code `projects` scoping, and `handle_lsp` stdout isolation).
