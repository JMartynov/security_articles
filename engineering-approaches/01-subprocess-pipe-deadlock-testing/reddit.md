# Reddit Post Draft — Article #E01

- **Primary Target:** `r/Python` (Suggested Flair: `Intermediate` or `Showcase`)
- **Title (98 chars):** `256 KB stderr pipe deadlocks in Python streaming subprocesses (and how we test them in pytest)`
- **Alternate (`r/mcp` — Flair: `Technical / Deep Dive` or `Open Source`):** `Preventing 256 KB stderr pipe deadlocks and 10 MB line spikes in stdio MCP transports`
- **Alternate (`r/ExperiencedDevs` — Flair: `Discussion` or `Architecture`):** `Testing streaming Python subprocesses against 256 KB pipe deadlocks, 10 MB lines, and broken pipes`

---

While building an open-source MCP security scanner ([`mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)), we ran into a classic `subprocess.Popen` trap: unit tests backed by mocks pass, while real child processes that emit noisy startup logs deadlock on OS pipes.

If a child process writes ~256 KB to `stderr` while the parent only reads `stdout`, the OS kernel pipe buffer fills up (often 16 KB–64 KB on macOS and Linux) and blocks the child inside `write()`. Because `unittest.mock` and `io.StringIO` have no kernel pipe buffer, mocks never trigger that circular wait until you run against real OS pipes.

![Circular wait topology: parent blocks on stdout.readline() while child blocks on stderr.write()](img/deadlock-topology.png)
*Figure 1: Circular wait topology — parent blocks on `stdout.readline()` while child blocks on `stderr.write()` once the OS pipe buffer fills. (When posting in Reddit Rich Text editor, drop `img/deadlock-topology.png` here.)*

### Minimal Repro vs. Fixed Script (Copy-Paste & Run)

You can reproduce the hang and verify the fix in two self-contained standard-library snippets (no repo clone required):

**1. Minimal Repro Script (hangs and hits the 2s timeout):**

```python
import queue, subprocess, sys, threading

child = "import sys; sys.stderr.write('A'*262144 + '\\n'); sys.stderr.flush(); print('ok', flush=True)"
proc = subprocess.Popen([sys.executable, "-c", child], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
q = queue.Queue()
threading.Thread(target=lambda: q.put(proc.stdout.readline()), daemon=True).start()
try:
    print("READ:", q.get(timeout=2.0).strip())
except queue.Empty:
    proc.kill()
    proc.wait()
    print("DEADLOCK_TIMEOUT: child blocked in stderr.write(), parent blocked in stdout.readline()")
```

**2. Fixed Script (concurrent `stderr` ring-buffer drain + 10 MB `stdout` line cap):**

```python
import collections, queue, subprocess, sys, threading

MAX_LINE = 10 * 1024 * 1024
child = "import sys; sys.stderr.write('A'*262144 + '\\n'); sys.stderr.flush(); print('ok', flush=True)"
proc = subprocess.Popen([sys.executable, "-c", child], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
stderr_ring, stdout_q = collections.deque(maxlen=100), queue.Queue()

def drain_stderr():
    for line in iter(proc.stderr.readline, ""):
        stderr_ring.append(line.rstrip())

def drain_stdout():
    while (line := proc.stdout.readline(MAX_LINE)):
        if len(line) >= MAX_LINE:
            proc.kill()
            break
        stdout_q.put(line.rstrip())

threading.Thread(target=drain_stderr, daemon=True).start()
threading.Thread(target=drain_stdout, daemon=True).start()
print("PASSED:", stdout_q.get(timeout=5.0), "| stderr_bytes:", len(stderr_ring[-1]))
proc.wait(timeout=2.0)
```

Running both locally prints `DEADLOCK_TIMEOUT: child blocked in stderr.write(), parent blocked in stdout.readline()` for the first script, and `PASSED: ok | stderr_bytes: 262144` for the second.

### Why the Usual Shortcuts Shift the Bug

When a streaming Python subprocess hangs on pipes, three common workarounds each trade the deadlock for a different failure mode:

- **`stderr=subprocess.DEVNULL`:** Prevents the `stderr` pipe from filling, but throws away stack traces and startup errors right when a server crashes.
- **`proc.communicate()`:** Drains `stdout` and `stderr` safely, but waits for EOF—unusable for interactive, line-by-line JSON-RPC transports where the child stays alive across multiple requests.
- **Unbounded `stdout.readline()`:** Exposes the parent process to memory spikes if a buggy or hostile child emits a multi-megabyte line without a newline.

To harden a streaming `stdio` transport, you need concurrent stream draining, a single-line byte cap, and deterministic timeout / `BrokenPipeError` teardown.

### Transport Design: Dual Drainers, Timeouts, and Broken Pipes

1. **Concurrent `stderr` and `stdout` daemon threads:** `StdioTransport` launches the child with `stdin=PIPE`, `stdout=PIPE`, `stderr=PIPE`, `text=True`, and `bufsize=1`. On `start()`, it spawns two daemon reader threads instead of reading on the caller thread:
    - `_drain_stderr` reads `iter(self.process.stderr.readline, "")` and appends stripped lines into a `collections.deque(maxlen=100)` ring buffer. A 256 KB burst never blocks the child's `write()`, and `maxlen=100` bounds diagnostic memory.
    - `_drain_stdout` reads `stdout` lines, parses JSON frames onto `self._stdout_queue`, and routes non-JSON `stdout` noise into `stderr_buffer` with a `"stdout noise: "` prefix so stray logs don't break framing.

```python
def _drain_stderr(self) -> None:
    if not self.process or not self.process.stderr:
        return
    try:
        for line in iter(self.process.stderr.readline, ""):
            if not line:
                break
            self.stderr_buffer.append(line.rstrip())
    except Exception:
        pass
```

2. **Bounded `receive()` and auto-teardown:** `receive(timeout=5.0)` waits on `self._stdout_queue.get(timeout=timeout)`. If `queue.Empty` fires, it immediately runs `self.stop()`—calling `terminate()`, waiting `2.0s`, falling back to `kill()`, and closing all three pipes—before raising `TransportTimeoutError` so timed-out tests never leak child processes. For non-pipe transports (`HttpSseTransport`), `stop()` pushes a module-level `_SENTINEL = object()` marker onto the queue so blocked `receive()` callers wake up immediately and raise `TransportError`.

3. **10 MB single-line cap:** In our companion server-fingerprinting repo ([`mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)), `McpStdioProber` passes `max_bytes = 10 * 1024 * 1024` directly to `process.stdout.readline(max_bytes)` and kills the process immediately if `len(line) >= max_bytes`:

```python
max_bytes = 10 * 1024 * 1024
line = process.stdout.readline(max_bytes)
if len(line) >= max_bytes:
    process.kill()
    return None
```

4. **Clean `BrokenPipeError` exit in proxy loops:** In `McpStdioProxy`, `stdin`/`stdout` forwarding loops catch `(BrokenPipeError, IOError)` and `break` cleanly when a downstream consumer disconnects early or a child crashes mid-frame, instead of spinning or dumping unhandled pipe tracebacks.

![Dual daemon reader architecture showing _drain_stderr, _drain_stdout, 10 MB line cap, _SENTINEL wakeup, and BrokenPipeError exit](img/drain-threads.png)
*Figure 2: Dual daemon reader architecture (`_drain_stderr` -> 100-line `deque`, `_drain_stdout` -> `_stdout_queue`), 10 MB line cap, `_SENTINEL` wakeup, and `BrokenPipeError` exit. (Drop `img/drain-threads.png` here in Reddit Rich Text editor.)*

### Splitting the `pytest` Suite into Three Tiers

Testing all three failure modes with one style didn't work well: live subprocesses are slow for 10 MB byte-allocation loops, while mocks cannot reproduce kernel pipe deadlocks. Splitting the tests into three tiers kept feedback fast:

- **Tier 1 — Fast fault injection (`0.08s`):** Mocks `process.stdout.readline` to return `b"a" * (10 * 1024 * 1024 + 1)` and asserts `result is None` and `mock_process.kill.assert_called_once()` (`test_stdio_prober_buffer_cap_limit`).
- **Tier 2 — Live kernel pipes (`0.07s`):** Spawns an unmocked Python child script that flushes `"A" * 1024 * 256 + "\n"` to `sys.stderr` before entering its `stdin` JSON-RPC loop, exceeding default OS pipe buffers on both macOS and Linux CI runners (`test_live_stdio_unmocked_stderr_flood_deadlock`).
- **Tier 3 — EOF and timeout chaos (`0.34s`–`1.02s`):** Closes `proxy.stdin` immediately to verify `BrokenPipeError` exit (`test_unexpected_eof_broken_pipe_recovery`), and runs a `time.sleep(100)` child against a `0.5s` timeout to confirm `terminate()`/`kill()` cleanup (`test_scenario1_timeout_teardown`).

![Three-tier pytest test matrix covering 10 MB fault injection, 256 KB live kernel pipe floods, and EOF/timeout chaos](img/pytest-two-tier.png)
*Figure 3: Three-tier `pytest` test matrix covering 10 MB fault injection (`0.08s`), 256 KB live kernel pipe floods (`0.07s`), and EOF/timeout chaos (`0.34s`–`1.02s`). (Drop `img/pytest-two-tier.png` here in Reddit Rich Text editor.)*

### Full Source Code & Reproduction

All implementations, `pytest` suites, and the standalone control lab are open source if you want to inspect the full files or run the reproduction locally:

- **Transport (`StdioTransport`, `_drain_stderr`, `_drain_stdout`, `receive`, `stop`, `_SENTINEL`):**
  [`src/mcp_vulnerabilities/probe/transport.py`](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/probe/transport.py)
- **Proxy loop (`McpStdioProxy`, `BrokenPipeError` / `IOError` handling):**
  [`src/mcp_vulnerabilities/proxy/interceptor.py`](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/proxy/interceptor.py)
- **10 MB single-line guard (`McpStdioProber`, `max_bytes = 10 * 1024 * 1024`):**
  [`src/mcp_fingerprints/prober.py`](https://github.com/JMartynov/mcp-fingerprints/blob/main/src/mcp_fingerprints/prober.py)
- **Standalone reproduction lab (`run_control_vs_drained.py` + `flood_stderr_child.py`):**
  [`engineering-approaches/01-subprocess-pipe-deadlock-testing/lab/run_control_vs_drained.py`](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/01-subprocess-pipe-deadlock-testing/lab/run_control_vs_drained.py)
  [`engineering-approaches/01-subprocess-pipe-deadlock-testing/lab/flood_stderr_child.py`](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/01-subprocess-pipe-deadlock-testing/lab/flood_stderr_child.py)

To run the standalone control comparison in an isolated Python runtime from the `security_articles` repo root (equivalent to `python3 -I lab/run_control_vs_drained.py` inside the article directory, as shown in Figure 4):

```bash
python3 -I engineering-approaches/01-subprocess-pipe-deadlock-testing/lab/run_control_vs_drained.py
```

Observed results from the isolated run on macOS (`arm64`, `python3 -I` and isolated `pytest` cache):

- **Single-threaded control (`single_threaded`):** `DEADLOCK_TIMEOUT` at `2.0053s` (parent blocked on `stdout.readline()`, child blocked on `stderr.write()`).
- **Dual-thread drained (`dual_thread_drained`):** `PASSED` in `0.1078s`, capturing `1` line (`262,144` bytes) in the 100-line ring buffer and decoding the JSON-RPC response cleanly.
- **`mcp-vulnerabilities` live + chaos `pytest` suite:** `13 passed in 2.64s` (`test_live_stdio_unmocked_stderr_flood_deadlock` in `0.07s`, `test_stdio_transport_persistent_reader_thread` in `0.13s`, `test_unexpected_eof_broken_pipe_recovery` in `0.34s`, `test_scenario1_timeout_teardown` in `1.02s`).
- **`mcp-fingerprints` line-cap check:** `1 passed, 3 deselected in 0.08s` (`test_stdio_prober_buffer_cap_limit`).

![Terminal output comparing 2.0053s single-threaded DEADLOCK_TIMEOUT against 0.1078s dual-thread pass and pytest suites](img/terminal-before-after.png)
*Figure 4: Isolated environment terminal output comparing the `2.0053s` single-threaded `DEADLOCK_TIMEOUT` against the `0.1078s` dual-thread pass and `pytest` suites. (Drop `img/terminal-before-after.png` here in Reddit Rich Text editor.)*

### Limitations & Open Backlog

- **Unbounded `stdout` drain in `StdioTransport`:** `StdioTransport._drain_stdout` in `mcp-vulnerabilities` still calls `readline("")` without a `max_bytes` argument; porting the 10 MB line cap from `mcp-fingerprints` is still open work.
- **Daemon thread lifetime:** Because `_stderr_thread` and `_stdout_thread` are `daemon=True`, skipping `stop()` or a context manager leaves threads alive until interpreter exit.

For anyone maintaining streaming `stdio` runners in Python: do you stick with daemon reader threads plus explicit timeout teardown, or move straight to `asyncio.create_subprocess_exec` with `StreamReader` limits—and have you hit subtle pipe-buffer or teardown differences on Windows vs. Linux CI runners?
