# Competitive & Architectural Comparison — Article #N09

**Topic:** Building a lightweight `Content-Length` JSON-RPC 2.0 LSP server in Python for config diagnostics and quick fixes.  
**Verification Basis:** Live inspection of `JMartynov/mcp-vulnerabilities` (`v1.8.40`, `ca16124c`), LSP 3.17 specification, and public Python LSP ecosystem (`pygls`, `python-lsp-server`) as of `2026-12-29`.  
**Legend:** `Yes` = built-in/verified · `Partial` = conditional or limited · `No` = absent

---

## 1. Python Approaches for Adding Editor Diagnostics to a CLI

**Story:** Maintainers who already have a working Python config analyzer face a choice: pull in a full async LSP framework, write a custom editor plugin per IDE, or add ~400 lines of stdlib stdio framing directly to their CLI.

| Capability | Pure-Stdlib `lsp --stdio` (`mcp-vulnerabilities/lsp`) | `pygls` + `lsprotocol` | `python-lsp-server` (`pylsp`) | Subprocess CLI-on-Save Wrapper (per-IDE extension) |
|---|:---:|:---:|:---:|:---:|
| Zero extra dependencies for transport & server loop | Yes (`transport.py` + `server.py`) | No (`lsprotocol`, `cattrs`, `attrs`) | No (pluggy, jedi, ujson, etc.) | Depends on extension host (Node/TS) |
| Works in any LSP-capable editor (VS Code, Cursor, Neovim, Zed) | Yes | Yes | Yes | No (must maintain per-IDE plugin) |
| Real-time diagnostics on `didChange` (before save) | Yes (`change: 2` incremental) | Yes | Yes | Usually on-save only |
| Ships as a subcommand of an existing CLI (`mcp-vuln lsp --stdio`) | Yes | Yes | Typically standalone daemon | No |
| Handles async cancellation (`$/cancelRequest`) & `$/progress` | No (single-threaded blocking loop) | Yes (`asyncio`) | Yes (threaded/JSON-RPC) | N/A |
| Lines of transport + server code to own | ~387 lines (`105 + 282`) | ~0 (delegated to framework) | ~0 (plugin hook only) | High (per-editor boilerplate) |

**Honest takeaways:**
- `mcp-vulnerabilities/lsp` intentionally trades off async request multiplexing, cancellation tokens, and progress notifications in exchange for zero transport dependencies and deterministic synchronous testing (`io.BytesIO` in-memory streams).
- Note the boundary inside `mcp-vulnerabilities`: `transport.py` (`105` lines), `server.py` (`282` lines), and `cli/handlers/lsp.py` (`57` lines) are 100% pure Python stdlib, whereas `diagnostics.py` (`947` lines) reuses `pyyaml`, `packaging`, and `ClientConfigFixer` (`ruamel.yaml`, `tomlkit`) already required by the CLI's audit/fix engine.

---

## 2. Protocol & Offset Correctness: Naive Scripts vs. Hardened Implementation

**Story:** Most hand-rolled stdio JSON-RPC scripts work on small ASCII fixtures and fail silently on chunked pipes, emoji, or `U+2028` line separators.

| Invariant / Edge Case | `mcp-vulnerabilities/lsp` Behavior | Naive Hand-Rolled Python LSP | Failure Mode When Naive |
|---|---|---|---|
| Pipe short reads (`read(n) < n`) | `_read_exact()` loops until `n` bytes or EOF | Single `stream.read(n)` call | Torn JSON payload; stream desyncs on next frame |
| Oversized or duplicate `Content-Length` | Rejects `> 16 MiB` (`MAX_CONTENT_LENGTH`), negative, or duplicate headers | Unbounded `read(n)` or last-header-wins | Memory DoS or header-smuggling desync |
| Valid JSON that isn't an object (`[]`, `"hi"`) | Raises `InvalidRequestError` → JSON-RPC `-32600` (`Invalid Request`) | Crashes or returns `-32700` (`Parse error`) | Violates JSON-RPC 2.0 error semantics |
| Stray `print()` or `logging` on `stdout` | `raw_out = sys.stdout.buffer; sys.stdout = sys.stderr` + `_configure_stderr_logging()` | Writes text directly into `stdout` pipe | Corrupts `Content-Length` framing; client drops server |
| Emoji / non-BMP characters (`U+1F680` `🚀`) | `_position_to_offset` & `_utf16_len` count UTF-16 code units (`+2` for `> 0xFFFF`) | Python `str` index (`+1` per codepoint) | Editor squiggles and quick-fix edits shift off-column |
| Line splitting (`\r\n`, `\r`, `\n` vs `U+2028`) | `_split_lines_keepends` splits strictly on `\r\n \| \r \| \n` | `str.splitlines(keepends=True)` | `U+2028` / `\v` splits lines, desyncing line numbers |
| Inverted incremental range (`start > end`) | Clamps `start_offset, end_offset = end_offset, start_offset` | Slices `text[:start] + new + text[end:]` | Duplicates text between `end` and `start` |
| Comments in JSONC / YAML / TOML | `_mask_comments` blanks comments with spaces (1:1 offsets) | Regex search on raw text | Quick-fix bumps a commented-out version string |
