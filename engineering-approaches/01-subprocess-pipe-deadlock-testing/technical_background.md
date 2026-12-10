# Technical Background — Article #E01

**Verified:** `as of 2026-12-10` against `JMartynov/mcp-vulnerabilities` and `JMartynov/mcp-fingerprints`.
**Scope:** Verified dossier of stdio/SSE transports, 256KB stderr flood deadlock tests, 10MB line-cap enforcement, and broken-pipe / EOF recovery.

---

## 1. Repository & Module Map

| Symbol Area | Repo & Path |
|:---|:---|
| Transport implementations (`StdioTransport`, `HttpSseTransport`) | `mcp-vulnerabilities`: `src/mcp_vulnerabilities/probe/transport.py` |
| Deadlock acceptance tests (`MOCK_STDIO_DEADLOCK_CODE`) | `mcp-vulnerabilities`: `tests/test_acceptance_transport_deadlock.py` |
| Transport hardening & timeout tests | `mcp-vulnerabilities`: `tests/test_probe_transport_hardening.py`, `tests/audit/test_audit_task62.py` |
| Broken-pipe & malformed RPC chaos tests | `mcp-vulnerabilities`: `tests/test_acceptance_chaos_hardening.py`, `src/mcp_vulnerabilities/proxy/interceptor.py` |
| 10MB line-cap prober & sandbox reader | `mcp-fingerprints`: `src/mcp_fingerprints/prober.py`, `src/mcp_fingerprints/runtime_sandbox.py` |
| 10MB buffer-cap fault-injection test | `mcp-fingerprints`: `tests/test_fault_injection.py` |

## 2. Transport Class Hierarchy (`mcp-vulnerabilities/probe/transport.py`)

- **`BaseTransport(ABC)`** — abstract contract defining `start() -> None`, `stop() -> None`, `send(message: Dict[str, Any]) -> None`, and `receive(timeout: float = 5.0) -> Dict[str, Any]`.
- **`StdioTransport(BaseTransport)`** — concrete transport spawning `subprocess.Popen(..., stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1)`.
  - `stderr_buffer` — `collections.deque[str]` with `maxlen=100` (bounded 100-line ring buffer).
  - `last_stderr_lines` (`@property`) — returns `list(self.stderr_buffer)`.
  - `_drain_stderr()` — daemon thread reading `iter(self.process.stderr.readline, "")` and appending `line.rstrip()` to `self.stderr_buffer`.
  - `_drain_stdout()` — daemon thread reading `iter(self.process.stdout.readline, "")`, skipping blank lines, parsing JSON with `json.loads(line_str)`, and pushing `(parsed, None)` onto `self._stdout_queue` (`queue.Queue`). Non-JSON lines are appended to `self.stderr_buffer` prefixed with `"stdout noise: "`. On EOF, puts `(None, None)`.
  - `start()` — launches the child process and starts `_stderr_thread` and `_stdout_thread` as daemon threads.
  - `stop()` — calls `terminate()`, waits `timeout=2.0`, falls back to `kill()` on `subprocess.TimeoutExpired`, closes `stderr`/`stdin`/`stdout`, sets `self.process = None`, and pushes `(None, None)` onto `self._stdout_queue`.
  - `send(message)` — writes `json.dumps(message) + "\n"` to `stdin` and flushes.
  - `receive(timeout: float = 5.0)` — calls `self._stdout_queue.get(timeout=timeout)`. On `queue.Empty`, calls `self.stop()` (auto-teardown) and raises `TransportTimeoutError`. On `msg is None`, raises `TransportError`.
- **`HttpSseTransport(BaseTransport)`** — HTTP/SSE transport (`timeout: float = 5.0` default). Uses `_SENTINEL = object()` queued onto `self.queue` during `stop()` so blocked `receive()` calls unblock immediately and raise `TransportError("SSE stream closed unexpectedly.")`.

## 3. Error Surface

- **`TransportError(Exception)`** — base transport error.
- **`TransportTimeoutError(TransportError)`** — raised when `receive()` exceeds `timeout` (triggers `self.stop()` in `StdioTransport`).
- **`TransportAuthError(TransportError)`** — raised on HTTP 401/403 in `HttpSseTransport`.
- **`TransportProtocolError(TransportError)`** — raised when `HttpSseTransport` times out waiting for the initial `endpoint` SSE event.

## 4. 256KB Pipe Deadlock, 10MB Line Cap, and Broken-Pipe Handling

1. **256KB Stderr Flood (`mcp-vulnerabilities`):**
   - `MOCK_STDIO_DEADLOCK_CODE` writes `"A" * 1024 * 256 + "\n"` (256 KB) to `sys.stderr` and flushes before reading `sys.stdin`.
   - `test_live_stdio_unmocked_stderr_flood_deadlock` spawns a real subprocess via `StdioTransport`, calls `McpProbeClient(transport).connect_and_discover(timeout=5.0)`, and asserts `len(transport.last_stderr_lines) > 0` and `"A" * 100 in transport.last_stderr_lines[-1]`.
2. **10MB Line Cap (`mcp-fingerprints`):**
   - `McpStdioProber._read_jsonrpc_response` (`src/mcp_fingerprints/prober.py`) sets `max_bytes = 10 * 1024 * 1024`, reads via `process.stdout.readline(max_bytes)`, and calls `process.kill()` returning `None` if `len(line) >= max_bytes`.
   - `enqueue_output(out, q, max_bytes=10 * 1024 * 1024)` (`src/mcp_fingerprints/runtime_sandbox.py`) stops reading when `total_bytes > max_bytes`.
   - `test_stdio_prober_buffer_cap_limit` (`tests/test_fault_injection.py`) injects `b"a" * (10 * 1024 * 1024 + 1)` and asserts `result is None` and `mock_process.kill.assert_called_once()`.
   - *Verified boundary note:* `StdioTransport._drain_stdout` in `mcp-vulnerabilities` currently calls `readline("")` without a `max_bytes` cap, whereas `mcp-fingerprints` enforces the 10 MB cap.
3. **Broken Pipes & Unexpected EOF (`mcp-vulnerabilities`):**
   - `McpStdioProxy.run_stdio` (`src/mcp_vulnerabilities/proxy/interceptor.py`) catches `except (BrokenPipeError, IOError): break` around `stdout.write` and `proc.stdin.write`.
   - `test_unexpected_eof_broken_pipe_recovery` (`tests/test_acceptance_chaos_hardening.py`) closes `proxy.stdin` immediately and asserts clean exit (`returncode in [0, 1, 2]`) within `timeout=2`.
