# Technical Background — Article N01: Why 127.0.0.1 Is Not a Trust Boundary: Locking Down Localhost AI Bridges

> **Verification date:** All facts, symbols, CLI flags, test counts, and advisories below were inspected directly on `2026-12-27` from `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities` (`HEAD` `7f007729` on `main`, `pyproject.toml` `1.8.33`, PyPI latest `1.8.33`) and `/Users/ivan/Project/3t.tools.intellij/mcp-fingerprints` (`HEAD` `ea364da0` on `main`, `pyproject.toml` `1.6.8`, PyPI latest `1.6.7`).

Editorial context: [`plan.md`](plan.md) (Primary Persona `P3`, Secondary `P9`) and [`comparison.md`](comparison.md).

---

## 1. Repository & Release Context (as of `2026-12-27`)

| Metric | `JMartynov/mcp-vulnerabilities` | `JMartynov/mcp-fingerprints` |
|---|---|---|
| Local `pyproject.toml` version | `1.8.33` | `1.6.8` |
| Latest PyPI release | `1.8.33` | `1.6.7` |
| Local `HEAD` commit | `7f007729` (`2026-12-27`) | `ea364da0` (`2026-12-27`) |
| Advisory JSON count (`data/vulnerabilities/*.json`) | `1,047` (OSV `1.6.0`) | — |
| Cataloged MCP servers (`data/mcp_servers.json`) | `6,043` | — |
| Supported AI clients (`UniversalClientConfigScanner.SUPPORTED_CLIENTS`) | `24` | — |
| Fingerprint files (`data/fingerprints/*.json`) | — | `6,555` |

### Important Release-Boundary Note for Stage 2 (`labrunner`)
- PyPI `1.8.33` already includes the `Origin` hardening commits (`2010a023` `--allowed-origin`, `c66e6855` `_is_valid_origin` / `_explicit_origins`, `80fc822e` `resolve_bridge_origins`).
- Commits after the `v1.8.33` tag on `main` (`bad7d173` Wave 30, `7fee1672` Wave 31, `7f007729` Wave 32) added the debugger/fuzzer endpoints and the extra bridge hardening layers: `allow_stdio_spawn` / `--allow-stdio-spawn`, `_is_valid_host`, `_parse_origin`, `_challenge_allowed`, `MAX_REQUEST_BODY_BYTES`, `_sensitive_headers`, and `sse_heartbeat_interval`.
- Stage 2 `labrunner` should verify the live PyPI version at execution time; if PyPI is still at `1.8.33`, install `git+https://github.com/JMartynov/mcp-vulnerabilities.git@main` inside the isolated `labrunner` VM so all six gates match `main` (`7f007729`).

---

## 2. Verified Implementation in `src/mcp_vulnerabilities/daemon/bridge.py`

File: `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/src/mcp_vulnerabilities/daemon/bridge.py` (`1,157` lines).

### 2.1 Constants & Configuration
- `MAX_REQUEST_BODY_BYTES = 256 * 1024` (`262,144` bytes / 256 KiB)
- `MAX_DEBUG_SESSIONS = 4`
- `MAX_SUBSCRIBERS = 64`
- `MAX_SUBSCRIBER_QUEUE_SIZE = 256`
- `_LOOPBACK_HOSTS = {"127.0.0.1", "localhost", "[::1]"}`
- `_DEBUG_EVENT_TYPES = frozenset({"debugger_frame", "fuzz_progress", "fuzz_complete", "session_started", "session_stopped"})`

### 2.2 Gate 1: Loopback-Only Bind Invariant (`BridgeDaemon.__init__`, `handle_bridge`)
- `BridgeDaemon.__init__` rejects any `host` outside `("127.0.0.1", "::1")` with `ValueError(f"Binding to {host} is not allowed. Only loopback addresses are permitted.")`.
- `cli/handlers/daemon.py:handle_bridge` enforces the same check before importing/running `run_bridge_server`, exiting with code `2` on non-loopback `--host`.
- `BridgeDaemon.__init__` also validates `sse_heartbeat_interval`: non-finite (`nan`, `inf`) or `<= 0` raises `ValueError`.

### 2.3 Gate 2: Strict `Origin` Validation & Explicit Allowlist Isolation
- **`_parse_origin(self, origin: str) -> Optional[tuple[str, str, Optional[int]]]`:**
  - Parses with `urllib.parse.urlparse(origin)`.
  - Rejects anything where `scheme not in ("http", "https")`, `hostname` is empty, `username is not None or password is not None` (blocks `http://127.0.0.1:8080@evil.com`), or any `path`, `params`, `query`, or `fragment` is present.
  - Validates port range `1 <= port <= 65535`.
  - Returns normalized `(scheme.lower(), hostname.lower(), port)`.
- **`_is_valid_origin(self, origin: str) -> bool`:**
  - Rejects malformed `Origin` immediately if `_parse_origin(origin)` is `None`.
  - Checks `self.allowed_origins`:
    - If an entry ends with `":*"`, strips `":*"`, parses via `_parse_origin(ao[:-2])`, and matches `(o_scheme, o_host) == (ao_parts[0], ao_parts[1])` only when the rule itself had no explicit port (`ao_parts[2] is None`).
    - Otherwise matches exact `(o_scheme, o_host, o_port) == ao_parts`.
  - **Fail-closed `_explicit_origins` check:** `self._explicit_origins = allowed_origins is not None`. If `_explicit_origins` is `True` and none of `self.allowed_origins` matched, `_is_valid_origin` returns `False` immediately—so passing `allowed_origins=[]` rejects **all** `Origin` headers, and passing `["https://only.example.com"]` does **not** fall back to `localhost:*`.
  - **Built-in defaults (`allowed_origins is None` only):**
    - `("https", "jmartynov.github.io", None)`
    - `o_scheme == "http"` and `o_host in ("localhost", "127.0.0.1", "::1")` (any port).
- **Enforcement in `handle_client`:**
  - Reads `origin = headers.get("origin")`.
  - If `origin and not self._is_valid_origin(origin)`, immediately returns `403 Forbidden` with `Vary: Origin` and empty body before `Host`, `OPTIONS`, `POST`, `/api/v1/*`, or `/ws/live` handling.
  - `_get_cors_headers(origin)` echoes the validated `origin` (never `*`) alongside `Access-Control-Allow-Methods: GET, POST, OPTIONS`, `Access-Control-Allow-Headers: Content-Type, X-MCP-Bridge-Token`, and `Vary: Origin`.

### 2.4 Gate 3: `Host` Header Validation Against DNS Rebinding (`_is_valid_host`)
- **`_is_valid_host(self, host_header: Optional[str], require: bool = True) -> bool`:**
  - Called in `handle_client` with `require=(http_version == "HTTP/1.1")`.
  - Rejects missing/blank `Host` on `HTTP/1.1` (`403 Forbidden`, `{"error": "invalid host header"}`).
  - Parses bracketed IPv6 (`[::1]` or `[::1]:port`) carefully so trailing garbage like `[::1]evil.com`, empty port `[::1]:`, or non-numeric port `[::1]:abc` returns `False`.
  - Splits `hostname:port` for IPv4/hostnames; rejects multiple colons outside `[...]` or out-of-range ports (`not (1 <= port_num <= 65535)`).
  - Requires `hostname in _LOOPBACK_HOSTS` (`{"127.0.0.1", "localhost", "[::1]"}`).
  - Why it stops DNS rebinding: if `evil.com` resolves via TTL=0 rebinding to `127.0.0.1`, the browser sends `Host: evil.com:8765`, which fails `_is_valid_host` with `403` even when `Origin` is absent (same-origin GET) or matches `evil.com`.

### 2.5 Gate 4: Ephemeral Session Token, Constant-Time Auth & Query-Token Scoping
- `self.session_token = secrets.token_hex(16)` (32 hex chars / 128 bits per daemon instance).
- **`_check_auth(self, headers: dict, query: Optional[dict] = None, allow_query_token: bool = False) -> bool`:**
  - Bypassed only if `self.no_auth` is `True`.
  - Reads `X-MCP-Bridge-Token` header; only falls back to `?token=` when `allow_query_token=True`.
  - Compares UTF-8 bytes with `secrets.compare_digest` (catching `UnicodeEncodeError` cleanly so non-ASCII tokens return `401` instead of crashing).
- **Route Auth Matrix:**
  - **Requires `X-MCP-Bridge-Token` (`allow_query_token=False`):** all `POST` endpoints (`/api/v1/fix`, `/api/v1/debugger/session/start`, `/api/v1/debugger/session/send`, `/api/v1/debugger/session/stop`, `/api/v1/debugger/fuzz`), plus `GET /api/v1/debugger/session/trace`, `GET /api/v1/debugger/session/export`, and `GET /api/v1/debugger/fuzz/export`.
  - **Allows `?token=` query parameter (`allow_query_token=True`):** only `GET /api/v1/debugger/events` (SSE `EventSource` cannot attach custom headers in browsers).
  - **Unauthenticated (gated by `Origin` + `Host` only):** `GET /health`, `GET /api/v1/scan` (env secrets redacted via `_redact_secrets`), `GET /api/v1/drift`, `GET /api/v1/events` (strictly isolated from `_DEBUG_EVENT_TYPES` via separate `self.subscribers` list), `GET /ws/live`, and `GET /api/v1/auth/challenge` (when `_challenge_allowed()` is `True`).
- **`_sensitive_headers`:** adds `Vary: Origin`, `X-Content-Type-Options: nosniff`, and `Cache-Control: no-store` on `/api/v1/auth/challenge` and debugger `GET` responses.

### 2.6 Gate 5: `stdio` Spawn Opt-In & Challenge Suppression (`allow_stdio_spawn`, `_challenge_allowed`)
- **`_build_transport(self, transport_type: str, config: dict[str, Any])`:**
  - Only allows `"stdio"`, `"sse"`, `"streamable_http"`.
  - If `transport_type == "stdio"` and `not self.allow_stdio_spawn`: raises `PermissionError("Spawning local stdio commands is disabled. Restart bridge with --allow-stdio-spawn.")`, returning `403 Forbidden`.
  - For `"sse"` and `"streamable_http"`, requires `http://` or `https://` URL with non-empty `netloc`.
- **`_challenge_allowed(self) -> bool`:**
  - Returns `True` when `not self.allow_stdio_spawn`.
  - When `self.allow_stdio_spawn` is `True`, returns `True` **only** if `self._explicit_origins and bool(self.allowed_origins) and not any("*" in ao for ao in self.allowed_origins)`.
  - Otherwise `GET /api/v1/auth/challenge` returns `403 Forbidden` with `_sensitive_headers` and instructs the operator to copy the token printed to `stderr` (`BridgeDaemon session token: ...`).
  - Security rationale: if `--allow-stdio-spawn` is active alongside default `http://localhost:*` origins, any sibling local dev server (e.g., `http://localhost:3000`) could otherwise fetch `/api/v1/auth/challenge`, obtain `session_token`, and spawn arbitrary local commands.

### 2.7 Gate 6: Payload Bounds, Timeouts & Secret Redaction
- `POST` bodies exceeding `MAX_REQUEST_BODY_BYTES` (`262,144` bytes) return `413 Payload Too Large`; negative or non-integer `Content-Length` returns `400 Bad Request`.
- `_parse_timeout` rejects `NaN`/`Inf` and clamps to `[0.05, HARD_MAX_TIMEOUT_SEC]`.
- `MAX_DEBUG_SESSIONS = 4` (with `_reserved_debug_sessions` accounting to prevent TOCTOU over-allocation during concurrent `start` requests, returning `429 Too Many Requests`).
- `_redact_secrets` masks env keys containing `token`, `key`, `secret`, `password`, `auth`, or `api` with `***REDACTED***`; debugger frames and fuzz exports pass through `sanitize_payload` / `build_reproducer_bundle` (including linear-time PEM redaction).

---

## 3. CLI Flags & Entrypoint Differences (`cli/parser.py` vs `daemon/bridge.py`)

Verified via `.venv/bin/python -m mcp_vulnerabilities.cli bridge --help` and `src/mcp_vulnerabilities/cli/parser.py` lines 150–158:

| Entrypoint | Supported Flags | `resolve_bridge_origins` Behavior | `allow_stdio_spawn` |
|---|---|---|---|
| `mcp-vuln bridge` (`cli/parser.py`) | `--port` (`8765`), `--host` (`127.0.0.1`), `--cors-origins` (default `"https://jmartynov.github.io,http://localhost:*,http://127.0.0.1:*"`), `--simulate` / `--mock`, `--allowed-origin` (`append`, default `[]`), `--no-auth`, `--open-browser` | Preserves order, trims, drops empties, deduplicates across `--cors-origins` + `--allowed-origin`; returns `[]` if `--cors-origins ""` | Always `False` (`getattr(args, 'allow_stdio_spawn', False)`) |
| `python -m mcp_vulnerabilities.daemon.bridge` (`bridge.py:main()`) | `--port` (`8765`), `--simulate`, `--allowed-origins` (default `"https://jmartynov.github.io,http://localhost:*,http://127.0.0.1:*"`), `--no-auth`, `--allow-stdio-spawn`, `--open-browser` | Splits `--allowed-origins` on `,` (`[]` if empty) | Opt-in via `--allow-stdio-spawn`; prints `session_token` to `stderr` |

Note also how `src/mcp_vulnerabilities/api/middleware.py` (`ApiRequestHandler` used by `mcp-vuln serve`) differs from `BridgeDaemon`: `ApiRequestHandler` simply echoes `self.cors_origins` directly into `Access-Control-Allow-Origin` when set, and performs no `Host` check, no `Origin` tuple validation, and no `X-MCP-Bridge-Token` auth—making it suitable for read-only local API serving rather than browser-to-CLI execution.

---

## 4. Verified Test Suite Results (as of `2026-12-27`)

Executed in `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities`:
```bash
.venv/bin/pytest tests/daemon/test_bridge*.py tests/test_protocol_debugger_and_fuzzer.py -v
```
- **Observed result:** `48 passed in 9.51s` (`12` in `tests/daemon/test_bridge.py`, `8` in `tests/daemon/test_bridge_cli_cors.py`, `4` in `tests/daemon/test_bridge_stream.py`, `24` in `tests/test_protocol_debugger_and_fuzzer.py`).

---

## 5. Verified Real-World CVEs in `data/vulnerabilities/` (as of `2026-12-27`)

1. **`CVE-2025-49596`** (`GHSA-7f8r-222p-6f5g`, CVSS `3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:H/A:H`, score `9.4` per NVD/Oligo): `@modelcontextprotocol/inspector < 0.14.1` lacked authentication between the browser client and local proxy (`server/src/index.ts`), letting a malicious webpage launch arbitrary `stdio` MCP commands over localhost / DNS rebinding. Fixed in `0.14.1` (session token + `originValidationMiddleware`).
2. **`CVE-2026-62863`** (`GHSA-qpgh-hp5g-4vwp`, CVSS 3.1 `9.6` CRITICAL, CWE-306 / CWE-942): `gojue/moling < 0.5.0` ran `/sse` and `/message` without auth and with `Access-Control-Allow-Origin: *` via `mcp-go`; a webpage could open a cross-origin `EventSource` to loopback `/sse`, read the `endpoint` `sessionId`, and invoke tools via `/message`. Fixed in `0.5.0`.
3. **`CVE-2026-77363`** (`GHSA-pqh8-4pj7-32xx`, CVSS 3.1 `8.8` HIGH, CWE-1385 / CWE-346): `The-40-Thieves/obsidian-tc < 1.3.1` Streamable HTTP transport did not validate `Host` or `Origin` or enable DNS-rebinding protection when `auth.mode` was `none`. Fixed in `1.3.1`.
4. **`CVE-2026-95855`** (`GHSA-jwj7-74jh-p5c4`, CVSS 4.0 `9.0` CRITICAL, CWE-346 / CWE-918): `CircleCI-Public/mcp-server-circleci < 0.17.0` local HTTP transport omitted `Host` and `Origin` validation, allowing DNS rebinding to invoke tools using the server's CircleCI PAT. Fixed in `0.17.0`.
5. **`CVE-2026-77283`** (`GHSA-mx6p-3fg7-v6pj`, CVSS 4.0 `8.8` HIGH, CWE-350): `es617/obsidian-sync-mcp < 0.5.7` without `MCP_AUTH_TOKEN` lacked `Host`/`Origin` checks on `/mcp`, exposing loopback/LAN endpoints to DNS rebinding and cross-origin requests. Fixed in `0.5.7`.
