# Technical Background — Article #E01

**Verified:** `as of 2026-12-10` against `JMartynov/mcp-vulnerabilities`.
**Scope:** Read-only dossier of the stdio transport and its acceptance test. No line numbers or timings are asserted without a qualifier.

---

## 1. Repository & Module Map

| Symbol Area | Path |
|:---|:---|
| Transport implementations | `src/mcp_vulnerabilities/probe/transport.py` |
| Deadlock acceptance tests | `tests/test_acceptance_transport_deadlock.py` |

## 2. Transport Class Hierarchy

- **`BaseTransport`** — abstract contract implemented by every probe transport. Defines the `start`, `stop`, `send`, and `receive` lifecycle that callers rely on.
- **`StdioTransport`** — concrete transport that spawns a child process and speaks newline-delimited JSON-RPC over its `stdin`/`stdout` pipes.
  - `start()` — launches the subprocess and starts the reader threads.
  - `stop()` — tears down the threads and reaps the process.
  - `send(payload)` — writes a framed JSON-RPC message to the child's stdin.
  - `receive()` — returns the next framed message, enforcing a timeout.
  - `_drain_stdout` — background reader that pulls stdout bytes into the frame parser.
  - `_drain_stderr` — background reader that continuously drains stderr so the child never blocks on a full stderr pipe.
  - `last_stderr_lines` — bounded ring buffer of the most recent stderr lines, used for diagnostics when a probe fails.
- **`HttpSseTransport`** — HTTP/SSE transport. It does not own OS pipes, so the deadlock class described here does not apply; it is referenced as the contrast case.

## 3. Error Surface

- **`TransportError`** — base error raised for transport-level failures (process exit, malformed framing, unreachable endpoint).
- **`TransportTimeoutError`** — raised when `receive()` exhausts its deadline before a complete frame arrives.

A correct `StdioTransport` fails fast with `TransportTimeoutError` instead of blocking forever when the child stops speaking.

## 4. Framing: `_SENTINEL`

`_SENTINEL` is the frame delimiter used to detect message boundaries on the wire. Tests assert on sentinel-delimited frames rather than partial line reads, which avoids flaky assertions when a payload is split across one or more `read()` calls.

## 5. Acceptance Tests

| Test Symbol | What It Proves |
|:---|:---|
| `MOCK_STDIO_DEADLOCK_CODE` | A self-contained Python script string injected as the fake child. The mock writes to stderr in a loop while the transport reads stdout, reproducing the deadlock shape without spawning real workloads. |
| `test_live_stdio_unmocked_stderr_flood_deadlock` | Spawns a real subprocess with no transport-level mocks, floods stderr past the OS pipe buffer, and asserts that a sentinel-framed response still arrives within the timeout. |

The pair is deliberate: the mocked case runs quickly on every commit, and the live case proves the drain threads behave under the real kernel.

## 6. Why the Deadlock Happens

A pipe holds a bounded amount of unread data (commonly 64 KB on Linux and macOS). If the transport reads only stdout while the child keeps writing to stderr, the child blocks on its stderr `write()` once the buffer is full. The child never reaches its stdout `write()`, the parent never sees a frame, and both sides wait. Draining both streams on independent threads — `_drain_stdout` and `_drain_stderr` — removes the circular wait.

## 7. Facts to Re-Verify Before Publication

- The exact exception inheritance of `TransportTimeoutError` (confirm it derives from `TransportError`).
- Whether `receive()` exposes a configurable timeout parameter or uses a module-level default.
- The precise default size of the `last_stderr_lines` ring buffer.
- Whether `HttpSseTransport` shares the `BaseTransport` lifecycle unchanged.
