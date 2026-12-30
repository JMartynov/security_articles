---
id: N09
title: "Writing a Zero-Dependency LSP Server in Python: Framing, UTF-16 Offsets, Diagnostics"
subtitle: "Pure-stdlib Content-Length framing, UTF-16 surrogate-pair offset math, and comment-safe quick fixes for AI config files in Python."
directory: engineering-approaches/24-pure-stdlib-lsp-server-ai-configs
audience: "P8: Open-Source MCP Server Maintainer (Secondary: P2: Product / Feature Developer)"
target_length: "~1,900 words"
status: Ready
tools_mentioned:
  - JMartynov/mcp-vulnerabilities
  - JMartynov/mcp-fingerprints
substack_tags:
  - Python
  - Language Server Protocol
  - DevSecOps
  - Software Engineering
  - Developer Tools
devto_tags:
  - python
  - lsp
  - devsecops
  - showdev
references_verified: 2026-12-29
---

# Writing a Zero-Dependency LSP Server in Python: Framing, UTF-16 Offsets, Diagnostics

**TL;DR:** You can add real-time editor squiggles and quick fixes to any Python CLI linter in `444` lines of pure stdlib. The secret is getting three protocol invariants right: exact-byte `Content-Length` reads, UTF-16 surrogate-pair offset math, and `stdout` stream isolation.

> While building [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities)—an open-source MCP security scanner and OSV advisory database—I wanted Cursor and VS Code users to see vulnerable server pins as they type without doubling our CLI dependency tree. Here is the pure-stdlib LSP pattern that worked, and how it transfers to any Python config linter.

Imagine an open-source maintainer adding an `--lsp` subcommand to a Python CLI linter. They want `uvx` and `pipx` users to see inline squiggles and a one-click `Upgrade` quick fix while editing `.cursor/mcp.json` or `claude_desktop_config.json`. Pulling in `pygls`, `lsprotocol`, and `attrs` doubles the install footprint and slows down cold starts for CI users who never open an IDE. So the maintainer writes a quick stdio loop instead.

Five minutes into testing, a single emoji (`🚀`) in a server key shifts every diagnostic underline one column to the right. Worse, a stray `print()` call corrupts the binary JSON-RPC stream. Cursor silently shows an empty Problems panel instead of a Python traceback.

You do not need `pygls` to avoid these bugs—just three small, isolated stdlib modules.

---

## 1. The 444-Line Pure-Stdlib Boundary

The Language Server Protocol (LSP 3.17) over `--stdio` does not require an async framework when your server is a request-response config linter. In `mcp-vulnerabilities` (`v1.8.40`, as of `2026-12-29`), the protocol layer is split cleanly from the domain analyzer:

* **[src/mcp_vulnerabilities/lsp/transport.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/lsp/transport.py) (`105` lines · Pure Stdlib):** Reads and writes `Content-Length` framed JSON-RPC 2.0 messages over binary streams.
* **[src/mcp_vulnerabilities/lsp/server.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/lsp/server.py) (`282` lines · Pure Stdlib):** Runs the synchronous `McpConfigLspServer` loop, tracks open documents, and maps UTF-16 positions to Python string offsets.
* **[src/mcp_vulnerabilities/cli/handlers/lsp.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/cli/handlers/lsp.py) (`57` lines · Pure Stdlib):** Redirects Python `sys.stdout` and `logging` to `sys.stderr` so binary LSP frames on `stdout` stay clean.
* **[src/mcp_vulnerabilities/lsp/diagnostics.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/lsp/diagnostics.py) (`947` lines · Reuses Existing CLI Deps):** Masks comments and computes diagnostics and quick-fix `TextEdit` ranges using `pyyaml`, `packaging`, and `ClientConfigFixer` (`ruamel.yaml`, `tomlkit`) already shipped by the CLI.

That `444`-line transport and server core (`105 + 282 + 57`) has zero third-party imports. It also runs directly against in-memory `io.BytesIO` buffers in unit tests, with no sockets or subprocesses required.

![Architecture diagram of the pure-stdlib LSP stdio pipeline](img/stdlib-lsp-framing.png)

Start at the bottom of the stack: reading a complete JSON-RPC frame off a noisy OS pipe.

---

## 2. `Content-Length` Framing and Pipe Short Reads

Every LSP message on `stdin` or `stdout` starts with ASCII headers ending in `\r\n\r\n`, followed by an exact byte count of UTF-8 JSON. A naive server calls `stream.read(content_length)` once and trusts the OS pipe to deliver every byte. Under real editor load, pipes fragment reads. A single short read tears the JSON payload and desynchronizes every frame after it.

`transport.py` prevents torn frames with `_read_exact()` and strict header validation:

* **Exact-byte loop:** `_read_exact(stream, size)` loops `stream.read(remaining)` until all `size` bytes arrive or EOF hits.
* **Header hygiene:** `read_message()` lowercases header names, tolerates bare `\n` alongside `\r\n`, and ignores `Content-Type` (assuming UTF-8 per LSP 3.17 defaults).
* **Hard bounds:** Rejects missing, negative, non-integer, duplicate, or oversized (`> 16 MiB` `MAX_CONTENT_LENGTH`) headers before allocating payload buffers.
* **Distinct JSON-RPC errors:** Malformed framing or bad JSON raises `ValueError` (mapped to `-32700` Parse error), while valid non-object JSON like `[]` raises `InvalidRequestError` (`-32600` Invalid Request).

```python
def _read_exact(stream: BinaryIO, size: int) -> bytes:
    """Reads up to ``size`` bytes from ``stream``, handling short reads."""
    if size == 0:
        return b""
    chunks: list[bytes] = []
    remaining = size
    while remaining > 0:
        chunk = stream.read(remaining)
        if not chunk:
            break
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)
```

Notice one subtle recovery trade-off. In `McpConfigLspServer.run()`, catching `ValueError` sends `-32700` and keeps looping, which works for isolated bad JSON payloads. If a real pipe ever loses byte framing mid-stream, however, closing the connection is safer than trying to resynchronize.

We verified this framing behavior inside an isolated zero-mount Ubuntu `24.04.5 LTS` Lima VM (`Python 3.12.3`) using a standalone pure-stdlib script, [lab/demo_framing_and_utf16.py](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/24-pure-stdlib-lsp-server-ai-configs/lab/demo_framing_and_utf16.py):

```bash
python3 /tmp/work/demo_framing_and_utf16.py
```

The script sends a `90`-byte frame (`22`-byte header plus `68`-byte UTF-8 JSON body) through a mock pipe capped at `3` bytes per `read()` call. `_read_exact()` reassembles the `68`-byte body across `23` short `read()` calls (`22 * 3 + 2`), decodes `"🚀 mcp"` intact, and rejects both `[]` (`InvalidRequestError`) and duplicate `Content-Length` headers.

![Ubuntu 24.04.5 LTS terminal output proving 23 short reads and exact UTF-16 slicing](img/labrunner-framing-utf16.png)

Once the frame decodes into a Python `dict`, the next silent bug is where the editor thinks each character lives.

---

## 3. UTF-16 Surrogate Pairs and the `U+2028` Line-Break Trap

LSP 3.17 defines `Position.character` in **UTF-16 code units** by default (`positionEncoding: "utf-16"`). Python 3 strings, however, index by **Unicode codepoints**.

For ASCII text, codepoints and UTF-16 units match `1:1`. Add an emoji like `"🚀"` (`U+1F680`), and they diverge. Python counts `len("🚀")` as **`1`** codepoint, while UTF-16 encodes it as a **`2`**-unit surrogate pair.

If your server computes `character` offsets with Python `str` indexing, every diagnostic range and incremental `didChange` edit after `"🚀"` drifts left by one column. To stay aligned with Cursor and VS Code, `server.py` converts incoming LSP positions with `_position_to_offset()`, advancing `utf16_pos` by `2` whenever `ord(ch) > 0xFFFF`:

```python
def _position_to_offset(text: str, line: int, character: int) -> int:
    """Converts a 0-indexed LSP (line, utf-16 character) position to a string offset."""
    if line < 0:
        return 0
    if character < 0:
        character = 0
    lines = _split_lines_keepends(text)
    if line >= len(lines):
        return len(text)
    offset = sum(len(ln) for ln in lines[:line])
    line_body = lines[line].rstrip("\r\n")
    utf16_pos = 0
    col = 0
    while col < len(line_body) and utf16_pos < character:
        ch = line_body[col]
        utf16_pos += 2 if ord(ch) > 0xFFFF else 1
        col += 1
    return offset + col
```

Look closely at two defensive details in that function:

* **Strict line splitting:** `_split_lines_keepends()` splits only on `\r\n`, `\r`, or `\n` (`_LINE_BREAK_RE`), never Python's `str.splitlines()`. Standard `splitlines()` splits on `U+2028` (Line Separator) and `\v`, which JSON strings allow unescaped, silently shifting line numbers.
* **Clamping and inverted ranges:** Characters past end-of-line clamp cleanly to `len(line_body)`. In `_apply_content_changes()`, if a client ever sends `start_offset > end_offset`, the server swaps them instead of duplicating text.

In the bottom half of the `labrunner-framing-utf16.png` screenshot above, a config has `U+2028` on line `0` and `"🚀"` before `@demo/vulnerable-mcp@1.0.0` on line `1`. Naive `splitlines()` + codepoint indexing slices `'able-'` (wrong line and wrong column). `_position_to_offset()` lands on `'1.0.0'` and patches the line cleanly to `1.2.0`. *(Note: the framing demo uses a two-line snippet with a `U+2028` break so `line=1`, while the live stdio demo below checks a single-line config at `line=0`.)*

Exact offsets mean nothing if a stray `print()` corrupts the pipe—or a quick fix wipes out a user's comments.

---

## 4. `stdout` Isolation and Comment-Safe Quick Fixes

When Cursor spawns `mcp-vuln lsp --stdio`, `stdout` becomes a binary protocol wire. Any `print()` statement or `logging.StreamHandler(sys.stdout)` from a dependency writes raw text between `Content-Length` headers and breaks the session.

`cli/handlers/lsp.py` locks down `stdout` in three steps before starting `McpConfigLspServer`:

1. `_configure_stderr_logging()` moves any root `logging` handler pointing at `sys.stdout` over to `sys.stderr`.
2. `raw_out = sys.stdout.buffer` saves the underlying binary output stream for `write_message()`.
3. `sys.stdout = sys.stderr` inside a `try ... finally` block redirects all Python `print()` calls to `stderr`.

*(Honest OS-level caveat: redirecting `sys.stdout` catches Python code, not C extensions or child processes writing directly to file descriptor `1` via `os.write(1, ...)`. If you embed native C libraries that log to FD `1`, duplicate FD `1` with `os.dup()` for `raw_out` and `os.dup2()` FD `2` onto FD `1`.)*

On the diagnostic side, `diagnostics.py` avoids false-positive squiggles and destructive rewrites across JSONC, YAML, and TOML:

* **Comment masking (`_mask_comments`):** Blanks `//`, `/* ... */`, and `#` comments with spaces while keeping `\r` and `\n` intact, preserving `1:1` character offsets.
* **Entry-scoped version bumps:** Searches only inside the vulnerable server's block (including `mcpServers`, `extensions`, `mcp_servers`, and Claude Code `projects.<path>.mcpServers`) with trailing version boundaries so `1.0` never collides with `1.0.2`.
* **Two quick-fix actions:** Offers surgical `Upgrade` / `Pin` `TextEdit` patches as preferred (`isPreferred: True`) when a fixed version exists, and falls back to `ClientConfigFixer` quarantine (`disabled: true`) for unpatched advisories.

We verified the full end-to-end JSON-RPC lifecycle against `mcp-vulnerabilities==1.8.40` installed from PyPI inside the `lab-n09` Lima VM:

```bash
PATH=/tmp/venv/bin:$PATH /tmp/venv/bin/python /tmp/work/demo_live_lsp_stdio.py
```

The script spawns `mcp-vuln lsp --stdio` over real pipes and walks a config containing `"🚀"` through a full session:

* **Open & diagnose:** `initialize` + `didOpen` flags `@demo/vulnerable-mcp@1.0.0` with `GHSA-demo-0001` at UTF-16 range `51..77`.
* **Quick-fix & re-check:** `codeAction` returns `Upgrade @demo/vulnerable-mcp to 1.2.0`. An incremental `didChange` clears diagnostics to `[]`, and `shutdown` + `exit` returns `exit_code=0` with `stderr=''`.

![Live mcp-vuln lsp --stdio handshake, diagnostic, quick-fix, and clean shutdown in Ubuntu 24.04.5 LTS](img/labrunner-live-lsp-stdio.png)

* **Unit-test suite:** In `mcp-vulnerabilities` (`v1.8.40`, `ca16124c`), [tests/test_lsp_diagnostics.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/tests/test_lsp_diagnostics.py) passes `28 passed in 0.30s` across framing, `U+2028`, malformed JSON/YAML/TOML resilience, and `handle_lsp` stream isolation.

That `444`-line core covers stdio linting end to end, which makes the next question obvious: what do you give up?

---

## 5. Honest Trade-Offs: Stdlib vs. `pygls` and `python-lsp-server`

Choosing pure stdlib over [`openlawlibrary/pygls`](https://github.com/openlawlibrary/pygls) or [`python-lsp/python-lsp-server`](https://github.com/python-lsp/python-lsp-server) is an architectural trade-off, not a universal win.

**Use this pure-stdlib pattern when:**
* You already ship a Python CLI (`pipx` / `uvx`) and want an `lsp --stdio` mode without adding `attrs`, `cattrs`, or `lsprotocol`.
* Your analysis is fast, synchronous, and stateless per document (config linters, schema validators, policy gates).
* You want deterministic unit tests using `io.BytesIO` streams with zero event-loop setup.

**Reach for `pygls` or `python-lsp-server` when:**
* You need async concurrency, request cancellation (`$/cancelRequest`), or `$/progress` streaming for slow background indexing.
* You want generated typed Pydantic/`attrs` models for dozens of LSP 3.17 methods, workspace folders, or dynamic capability registration.
* You need built-in TCP or WebSocket transports beyond `--stdio`.

If your linter is request-response over stdio, the trade-off holds. Here is how to ship it on Monday.

---

### Source Code & Reproducible Demo

* **Pure-stdlib LSP modules (`mcp-vulnerabilities`):** [src/mcp_vulnerabilities/lsp/transport.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/lsp/transport.py), [src/mcp_vulnerabilities/lsp/server.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/lsp/server.py), [src/mcp_vulnerabilities/cli/handlers/lsp.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/cli/handlers/lsp.py), [src/mcp_vulnerabilities/lsp/diagnostics.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/lsp/diagnostics.py), and [tests/test_lsp_diagnostics.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/tests/test_lsp_diagnostics.py)
* **Standalone LSP framing & stdio labs (`security_articles`):** [lab/demo_framing_and_utf16.py](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/24-pure-stdlib-lsp-server-ai-configs/lab/demo_framing_and_utf16.py) and [lab/demo_live_lsp_stdio.py](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/24-pure-stdlib-lsp-server-ai-configs/lab/demo_live_lsp_stdio.py)

### What to Do on Monday

* **Step 1 (5 mins — Smoke-test stdio and `stderr`):** Pipe an `initialize` → `shutdown` → `exit` sequence into `mcp-vuln lsp --stdio` (or run [lab/demo_live_lsp_stdio.py](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/24-pure-stdlib-lsp-server-ai-configs/lab/demo_live_lsp_stdio.py)) and confirm `stdout` contains only valid `Content-Length` JSON-RPC frames while logs stay on `stderr`.
* **Step 2 (30 mins — Wire the `444`-line pattern into your CLI):** Copy `transport.py`, `server.py`, and the `sys.stdout.buffer` isolation guard into your CLI's `lsp` subcommand, and verify your formatter/fixer never calls `print()`.
* **Step 3 (Ongoing — Lock the three invariants in CI):** Add unit tests for `3`-byte chunked pipe reads, `U+2028` inside JSON strings, and non-BMP emoji (`U+1F680`) before a flagged package range, then confirm your Cursor or VS Code Output panel connects with zero framing errors.

---

*About the tools: I created and actively maintain [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) (an open-source MCP server passport and tool-signature catalog) and [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) (an open-source MCP security scanner and OSV advisory database), which serve to inventory, fingerprint, and audit MCP servers across developer fleets and CI pipelines. You're welcome to have a look at the repositories, try them out, or share feedback if you're building in this space.*
