# Observed Lab Outputs — Article #E01

**Captured:** `2026-12-10` on macOS `27.2.1` (`arm64`)
**Interpreters:** System `Python 3.15.2` (standalone lab scripts); `.venv` `Python 3.14.6` (`pytest 9.2.0` / `pytest 9.1.1`)

---

## 1. Standalone Control Experiment (`lab/run_control_vs_drained.py`)

Command:
```bash
python3 engineering-approaches/01-subprocess-pipe-deadlock-testing/lab/run_control_vs_drained.py
```

Observed output:
```text
{"mode": "single_threaded", "status": "DEADLOCK_TIMEOUT", "elapsed_s": 2.0048}
{"mode": "dual_thread_drained", "status": "PASSED", "elapsed_s": 0.0887, "stderr_lines": 1, "stderr_bytes_last_line": 262144, "response": {"jsonrpc": "2.0", "id": 1, "result": {"status": "ok"}}}
```

## 2. `mcp-vulnerabilities` Acceptance & Chaos Suite

Command:
```bash
cd /Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities && \
  .venv/bin/pytest \
  tests/test_acceptance_transport_deadlock.py \
  tests/test_probe_transport_hardening.py \
  tests/test_acceptance_chaos_hardening.py \
  tests/audit/test_audit_task62.py \
  -v --durations=0
```

Observed summary (`13 passed in 3.00s`):
```text
tests/test_acceptance_transport_deadlock.py::test_live_stdio_unmocked_stderr_flood_deadlock PASSED [  7%]
tests/test_probe_transport_hardening.py::test_stdio_transport_persistent_reader_thread PASSED [ 15%]
tests/test_probe_transport_hardening.py::test_http_sse_transport_queue_and_sentinel PASSED [ 23%]
tests/test_acceptance_chaos_hardening.py::test_unexpected_eof_broken_pipe_recovery PASSED [ 61%]
tests/audit/test_audit_task62.py::test_scenario1_stdio_noise_filtering PASSED [ 69%]
tests/audit/test_audit_task62.py::test_scenario2_sse_network_failures PASSED [ 76%]
tests/audit/test_audit_task62.py::test_scenario1_timeout_teardown PASSED [100%]

1.02s call     tests/audit/test_audit_task62.py::test_scenario1_timeout_teardown
0.52s call     tests/audit/test_audit_task62.py::test_scenario2_sse_network_failures
0.49s call     tests/test_acceptance_transport_deadlock.py::test_live_stdio_unmocked_stderr_flood_deadlock
0.35s call     tests/test_acceptance_chaos_hardening.py::test_unexpected_eof_broken_pipe_recovery
0.34s call     tests/test_acceptance_chaos_hardening.py::test_malformed_rpc_frame_handling
0.13s call     tests/test_probe_transport_hardening.py::test_stdio_transport_persistent_reader_thread
0.03s call     tests/audit/test_audit_task62.py::test_scenario1_stdio_noise_filtering
============================== 13 passed in 3.00s ==============================
```

## 3. `mcp-fingerprints` 10MB Line-Cap Fault-Injection Test

Command:
```bash
cd /Users/ivan/Project/3t.tools.intellij/mcp-fingerprints && \
  .venv/bin/pytest tests/test_fault_injection.py -k test_stdio_prober_buffer_cap_limit -v --durations=0
```

Observed output:
```text
tests/test_fault_injection.py::test_stdio_prober_buffer_cap_limit PASSED [100%]
======================= 1 passed, 3 deselected in 0.05s ========================
```
