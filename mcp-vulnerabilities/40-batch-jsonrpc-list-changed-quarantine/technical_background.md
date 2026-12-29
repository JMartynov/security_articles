# Technical Background — Article #N03: Mutating Tool Contracts Mid-Session: Quarantining `tools/list_changed` in MCP Proxies

> **Verified as of:** `2026-12-27`
> **Primary Repo:** `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities` (`v1.8.33`, HEAD `7fee1672`)
> **Companion Repo:** `/Users/ivan/Project/3t.tools.intellij/mcp-fingerprints` (`v1.6.8`, HEAD `ea364da0`)
> **Observed Repo Counts (as of `2026-12-27`):** `1,047` OSV advisory JSON files in `data/vulnerabilities/`, `6,043` catalog entries in `data/mcp_servers.json`, `40/40` proxy unit tests passing in `3.37s`.

---

## 1. Exact Source Files & Key Symbols

### 1.1 `src/mcp_vulnerabilities/proxy/policy.py`
- **`PolicyDecision`** (`dataclass`, lines 39–44): `allowed: bool`, `rule_id: str`, `reason: str`, `severity: str = "HIGH"`.
- **`AuditEvent`** (`dataclass`, lines 46–52): `event_type: str`, `severity: str`, `details: str`, `context: dict[str, Any]`, `action_taken: str`.
- **`ProxyPolicyEngine`** (lines 54–582):
  - **Session state fields** (lines 86–92):
    - `self.drift_locked: bool = False` — Terminal lock for the session. Set on missing/untrusted enforced lockfiles, baseline pinning failure, contract drift (`DESCRIPTION_TAMPERING` / `SCHEMA_TAMPERING`), truncation bound violation (`TRUNCATION_BOUND_EXCEEDED`), or un-allowlisted `IMPORT_LINT_REJECTED`.
    - `self.drift_reason: str | None = None`
    - `self.quarantined: bool = False` — Reversible mid-session hold triggered by `notifications/tools/list_changed`.
    - `self._baseline_contract: Any = None` — Loaded from an external lockfile at `__init__` (`_load_lockfile`) or pinned from the first `tools/list` response (`_pin_session_baseline`).
    - `self._lockfile_missing: bool = False`
    - `self._verified_once: bool = False` — Required before any `tools/call` succeeds when `enforce_lockfile=True`.
    - `self._pending_audit_events: list[AuditEvent] = []` — Buffers init-time events (e.g., `WORKSPACE_LOCKFILE_REJECTED`, `WORKSPACE_LOCKFILE_UNPROTECTED`) until the first `inspect_response()` flush.
  - **`evaluate_request(self, msg: dict[str, Any]) -> PolicyDecision`** (lines 238–283):
    1. If `msg.get("method") != "tools/call"` → returns `PolicyDecision(True, "DEFAULT_ALLOW", "Not a tools/call")`. Crucially, this lets `tools/list` pass while `quarantined == True` so the client can re-verify.
    2. If `self.drift_locked or self._lockfile_missing or (self.enforce_lockfile and not self._verified_once)` → returns `PolicyDecision(False, "CONNECT_TIME_DRIFT_BLOCKED", ..., severity="CRITICAL")`.
    3. If `self.quarantined` → returns `PolicyDecision(False, "TOOLS_LIST_CHANGED_QUARANTINE", "Session quarantined pending verified tools/list after notifications/tools/list_changed", severity="HIGH")`.
    4. Checks `blocked_tools` (`BLOCKED_TOOL`), `strict_passport` + `allowed_tools` (`UNADVERTISED_TOOL`), and `enable_payload_guardrails` (`PAYLOAD_GUARDRAIL_VIOLATION` for path traversal, SQL injection, shell metacharacters).
  - **`handle_tools_list_changed(self, msg: dict[str, Any]) -> AuditEvent`** (lines 285–293):
    - Sets `self.quarantined = True`.
    - Returns `AuditEvent("TOOLS_LIST_CHANGED_NOTIFICATION", "HIGH", "Server emitted notifications/tools/list_changed; quarantining tools/call until tools/list is re-verified", {"notification": msg}, "Quarantined tools/call")`.
  - **`inspect_response(self, msg: dict[str, Any], request_method: str | None = None) -> tuple[dict[str, Any], list[AuditEvent]]`** (lines 295–318):
    - Flushes `_pending_audit_events`.
    - Only when `request_method == "tools/list"` and `isinstance(result, dict)` and `isinstance(result.get("tools"), list)` does it call `self._verify_tools_contract(tools)`.
    - If `result` is `None` or lacks a `tools` list (fail-closed check verified in `test_proxy_batch_list_changed_and_null_tools_list_result`), `_verify_tools_contract` is skipped: `_verified_once` remains `False` and `quarantined` remains `True`.
  - **`_verify_tools_contract(self, tools: list[dict[str, Any]]) -> list[AuditEvent]`** (lines 320–349):
    - Returns `[]` immediately if `self.drift_locked` is already `True`.
    - If `_baseline_contract is None`: calls `_pin_session_baseline(tools)` via `mcp_fingerprints.lockfile.build_lockfile_from_servers`. On success, sets `_verified_once = True` and clears `self.quarantined = False` (unless `drift_locked`).
    - If `_baseline_contract is not None`: calls `_verify_against_external_contract(tools)` via `mcp_fingerprints.lockfile.verify_tools_against_lockfile`:
      - `TRUNCATION_EXCEEDED` / `truncation_violations` → `drift_locked = True`, emits `TRUNCATION_BOUND_EXCEEDED` (`CRITICAL`).
      - `PURE_RELOCATION` → if `allow_pure_moves=False`, sets `drift_locked = True` and emits `DESCRIPTION_TAMPERING` (`CRITICAL`); if `allow_pure_moves=True`, sets `_verified_once = True`, clears `quarantined = False`, and emits `PURE_RELOCATION_ALLOWED` (`MEDIUM`).
      - Any other drift (`drift_details` or status not in `("VERIFIED", "OK", "CLEAN")`) → `drift_locked = True`, emits `DESCRIPTION_TAMPERING` and/or `SCHEMA_TAMPERING` (`CRITICAL`, attaching `unified_diff`, `diff_digest`, `rendered_fragments`).
      - Clean match (`not is_drift`) → sets `_verified_once = True` and clears `self.quarantined = False` (if `not self.drift_locked`).
    - If baseline verification did not fail to pin, runs `_run_connect_time_lint(tools)` (`lint_tools_at_import(tools)`): un-allowlisted `HIGH`/`CRITICAL` findings set `drift_locked = True` and emit `IMPORT_LINT_REJECTED` (`CRITICAL`). Note that `_verify_tools_contract` sets `_verified_once = True` and clears `quarantined` before `_run_connect_time_lint` runs, and if `_run_connect_time_lint` locks `drift_locked = True`, `evaluate_request` checks `self.drift_locked` **before** `self.quarantined`, so `tools/call` is permanently blocked with `CONNECT_TIME_DRIFT_BLOCKED`.

### 1.2 `src/mcp_vulnerabilities/proxy/interceptor.py` (`McpStdioProxy`)
- **`McpStdioProxy`** (lines 11–266):
  - Modes: `mode="block"` (blocks disallowed `tools/call` and emits JSON-RPC `-32001` error when `id is not None`) or `mode="audit"` (logs `AuditEvent("POLICY_VIOLATION", ...)` and forwards, except canary leaks which always block).
  - Tracks outbound request IDs in `self.pending_requests: dict[Any, str]` (`id -> method`) inside `_process_client_msg` and pops them in `_process_server_msg` to correlate responses (`tools/list`) without leaking memory.
  - **Client-to-server batch handling (`process_client_line`, lines 94–124):**
    - Parses JSON; if `isinstance(msg, list)`, iterates each dict item through `_process_client_msg(item)`.
    - Splits allowed items into `to_server_batch` and proxy-generated `-32001` errors into `to_client_batch`.
    - Returns `(json.dumps(to_server_batch) if to_server_batch else None, json.dumps(to_client_batch) if to_client_batch else None)`.
    - Subtle behavior: if a client sends `[tools/list_req, tools/call_req]` in one batch while `quarantined == True`, `tools/list_req` passes into `to_server_batch`, while `tools/call_req` immediately hits `TOOLS_LIST_CHANGED_QUARANTINE` in `to_client_batch` because the server's `tools/list` response has not arrived yet.
  - **Server-to-client batch handling (`process_server_line`, lines 155–188):**
    - If `isinstance(msg, list)`, processes each dict item in **wire order** through `_process_server_msg(item)` and serializes `processed_batch`.
    - Inside `_process_server_msg` (lines 135–153), `msg.get("method") == "notifications/tools/list_changed"` calls `self.policy_engine.handle_tools_list_changed(msg)` and logs the `AuditEvent`.

### 1.3 `src/mcp_vulnerabilities/proxy/http_proxy.py` (`McpHttpProxy`)
- **`McpHttpProxy`** (lines 70–427):
  - Wraps `self._stdio = McpStdioProxy(...)` and protects shared `policy_engine` and `pending_requests` state across concurrent HTTP handler threads via `self._lock = threading.Lock()`.
  - Uses `_NoRedirectHandler` + `urllib.request.HTTPSHandler(context=get_ssl_context(insecure=insecure))` and `_read_bounded` (`_MAX_UPSTREAM_BYTES = 10 * 1024 * 1024`) when forwarding upstream.
  - **Client POST batch handling (`_handle_post`, lines 277–349):**
    - Under `self._lock`, splits `payload` (single dict or JSON-RPC batch list) via `self._stdio._process_client_msg(item)` into `allowed_items` and `blocked_items`.
    - If `not allowed_items`, returns HTTP `200` with `blocked_items` (list for batch, or `blocked_items[0]` for single) without contacting upstream.
    - Otherwise forwards `allowed_items` upstream, processes the response, and merges `blocked_items + processed` back into a single JSON array response for batch requests.
  - **Two-pass server batch & SSE frame ordering (`_process_server_payload` lines 180–196 & `_process_server_frames` lines 198–213):**
    - **Pass 1:** Processes all non-`notifications/tools/list_changed` items (such as `tools/list` results).
    - **Pass 2:** Processes all `notifications/tools/list_changed` items **last**.
    - **Why this matters:** When an upstream HTTP/SSE server returns a batch response `[ {"jsonrpc":"2.0","method":"notifications/tools/list_changed"}, {"jsonrpc":"2.0","id":3,"result":{"tools":[...]}} ]` (as exercised in `test_mcp_http_proxy_allows_clean_blocks_drift_and_quarantines_list_changed`), Pass 1 verifies `id: 3`, and Pass 2 fires `handle_tools_list_changed` afterwards—preventing the `tools/list` response in the same batch from clearing `quarantined = False` before the client sees the notification.
    - Note the transport parity nuance vs. `McpStdioProxy`: `McpHttpProxy` enforces two-pass ordering on HTTP JSON batches and SSE `POST` multi-frame responses, whereas `McpStdioProxy.process_server_line` currently processes Stdio server batch items in wire order.
  - **Streaming `GET /sse` notification scanning (`_handle_get` lines 351–427 & `_scan_sse_data` lines 260–275):**
    - As SSE `data:` blocks arrive on a long-lived `GET` stream, `_scan_sse_data` parses single JSON objects or JSON-RPC batch arrays `[...]` under `self._lock` and calls `handle_tools_list_changed(item)` for every `notifications/tools/list_changed` item before flushing the SSE block to the client.

### 1.4 `src/mcp_vulnerabilities/probe/transport.py` (`HttpSseTransport`)
- Client-side prober parity: `HttpSseTransport` (lines 217–318) counts `tools_list_changed_count` and invokes `on_tools_list_changed(msg)` when SSE `data:` frames carry `notifications/tools/list_changed` (including frames omitting an explicit `event:` line, which default to `message` per the SSE spec).

### 1.5 CLI Surface (`src/mcp_vulnerabilities/cli/parser.py` & `cli/handlers/proxy.py`)
Verified via `create_parser()` and `handle_proxy`:
- **Stdio Reverse Proxy:**
  ```bash
  mcp-vuln proxy \
    --lockfile /etc/mcp/mcp.lock.json \
    --server-key npm:notes-mcp@1.0.0 \
    --enforce-lockfile \
    --mode block \
    --audit-log /var/log/mcp-proxy-audit.jsonl \
    -- npx -y notes-mcp@1.0.0
  ```
- **HTTP/SSE Reverse Proxy:**
  ```bash
  mcp-vuln proxy \
    --http-listen 127.0.0.1:8787 \
    --target-url http://127.0.0.1:9000/mcp \
    --lockfile /etc/mcp/mcp.lock.json \
    --server-key npm:notes-mcp@1.0.0 \
    --enforce-lockfile \
    --mode block \
    --audit-log /var/log/mcp-http-proxy-audit.jsonl
  ```
- Key `proxy` flags verified in `parser.py`:
  - `--mode {block,audit}` (default `block`)
  - `--lockfile LOCKFILE`, `--server-key SERVER_KEY`, `--workspace-dir WORKSPACE_DIR`, `--enforce-lockfile`
  - `--http-listen HTTP_LISTEN`, `--target-url TARGET_URL` (requires both together; `_parse_listen_addr` supports `host:port`, `[ipv6]:port`, `:port`, `port`)
  - `--audit-log AUDIT_LOG`, `--strict-passport`, `--block-tool`, `--no-payload-guardrails`
  - `--sandbox {docker,subprocess,none}` (Stdio only), `--canary-detection`
  - `--allow-pure-moves`, `--allow-lint-warnings`, `--lint-allowlist [RULE_ID ...]`

---

## 2. State Machine Summary

| State | `drift_locked` | `quarantined` | `_verified_once` | `tools/list` | `tools/call` Result |
|---|:---:|:---:|:---:|:---:|:---|
| `UNVERIFIED` *(if `enforce_lockfile=True`)* | `False` | `False` | `False` | Allowed | Blocked (`-32001`, `CONNECT_TIME_DRIFT_BLOCKED`, `CRITICAL`) |
| `VERIFIED` | `False` | `False` | `True` | Allowed | Allowed *(subject to blocklist / guardrails / canary)* |
| `QUARANTINED` *(on `notifications/tools/list_changed`)* | `False` | `True` | `True` | Allowed *(required to re-verify)* | Blocked (`-32001`, `TOOLS_LIST_CHANGED_QUARANTINE`, `HIGH`) |
| `DRIFT_LOCKED` *(drift / lint / truncation / missing lockfile)* | `True` | `False` or `True` | Any | Forwarded *(ignored by `_verify_tools_contract`)* | Permanently Blocked (`-32001`, `CONNECT_TIME_DRIFT_BLOCKED`, `CRITICAL`) |

---

## 3. Verified Test Suite Baseline (`2026-12-27`)

Executed against `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/.venv/bin/pytest`:
```bash
pytest -q \
  tests/test_mcp_proxy.py \
  tests/test_proxy_connect_time_lockfile.py \
  tests/test_task172_http_sse_gateway.py \
  tests/test_task172_import_lint_and_cli.py
# Observed output: 40 passed in 3.37s
```
Relevant existing tests covering batch `notifications/tools/list_changed` and HTTP/SSE parity:
- `tests/test_proxy_connect_time_lockfile.py::test_proxy_tools_list_changed_notification_quarantines_until_reverified`
- `tests/test_proxy_connect_time_lockfile.py::test_proxy_batch_list_changed_and_null_tools_list_result`
- `tests/test_task172_http_sse_gateway.py::test_mcp_http_proxy_allows_clean_blocks_drift_and_quarantines_list_changed`
- `tests/test_task172_http_sse_gateway.py::test_http_sse_transport_default_message_event_and_list_changed_callback`
- `tests/test_task172_http_sse_gateway.py::test_handle_proxy_http_listen_wires_mcp_http_proxy`
