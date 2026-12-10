# Scenario Report — Article #E01

**Status:** `Verified` — all measurements below were executed and observed on `2026-12-10`.

---

## 1. Environment

| Component | Value |
|:---|:---|
| OS | macOS 27.2.1 (`arm64`) |
| Python | 3.15.2 (standalone lab), 3.14.6 (`.venv` pytest) |
| Test runner | `pytest` 9.2.0 (`mcp-vulnerabilities`), `pytest` 9.1.1 (`mcp-fingerprints`) |
| Repos under test | `JMartynov/mcp-vulnerabilities` and `JMartynov/mcp-fingerprints` @ `2026-12-10` |
| Transport module | `src/mcp_vulnerabilities/probe/transport.py` |
| Acceptance & chaos tests | `tests/test_acceptance_transport_deadlock.py`, `tests/test_acceptance_chaos_hardening.py`, `tests/test_probe_transport_hardening.py` |
| 10MB line-cap test | `mcp-fingerprints/tests/test_fault_injection.py::test_stdio_prober_buffer_cap_limit` |

## 2. Reproduction Commands

```bash
# Standalone before/after control experiment
python3 engineering-approaches/01-subprocess-pipe-deadlock-testing/lab/run_control_vs_drained.py

# Live 256KB stderr flood, thread reuse, timeout teardown, and broken-pipe recovery
cd /Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities && \
  .venv/bin/pytest tests/test_acceptance_transport_deadlock.py tests/test_probe_transport_hardening.py tests/test_acceptance_chaos_hardening.py tests/audit/test_audit_task62.py -v --durations=0

# 10MB single-line cap enforcement
cd /Users/ivan/Project/3t.tools.intellij/mcp-fingerprints && \
  .venv/bin/pytest tests/test_fault_injection.py -k test_stdio_prober_buffer_cap_limit -v --durations=0
```

## 3. Observed Measurements

| Metric | Observed Result | Source |
|:---|:---|:---|
| Single-threaded control (256 KB stderr flood) | `DEADLOCK_TIMEOUT` at `2.0048s` | `lab/run_control_vs_drained.py` |
| Dual-thread drained control (256 KB stderr flood) | `PASSED` in `0.0887s` (`262144` bytes captured) | `lab/run_control_vs_drained.py` |
| Live unmocked 256 KB flood acceptance test | `PASSED` in `0.49s` | `test_live_stdio_unmocked_stderr_flood_deadlock` |
| Persistent reader thread reuse check | `PASSED` in `0.13s` | `test_stdio_transport_persistent_reader_thread` |
| Timeout auto-teardown (`sleep(100)`, `0.5s` budget) | `PASSED` in `1.02s` | `test_scenario1_timeout_teardown` |
| Unexpected EOF / broken-pipe recovery | `PASSED` in `0.35s` | `test_unexpected_eof_broken_pipe_recovery` |
| 10 MB line-cap fault-injection (`10*1024*1024 + 1` bytes) | `PASSED` in `0.05s` | `test_stdio_prober_buffer_cap_limit` |

## 4. Control Experiment Summary

Running `lab/run_control_vs_drained.py` demonstrates the exact OS pipe deadlock: without a dedicated stderr drain thread, a `262,144`-byte (`256 KB`) stderr write stalls the child before it reads `stdin`, causing the parent to hit its `2.0048s` timeout. Enabling concurrent `_drain_stderr` and `_drain_stdout` daemon threads drops the runtime to `0.0887s` while retaining the stderr tail in a `collections.deque(maxlen=100)` ring buffer. Full raw transcripts are stored in `lab/observed_outputs.md`.
