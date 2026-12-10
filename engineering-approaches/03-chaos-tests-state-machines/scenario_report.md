# Scenario Report — Article #E03

**Status:** `Planned` — all failure-injection outcomes are targets until the lab scripts run.
**Qualifier:** Replace every *planned* cell with captured evidence in `lab/observed_outputs.md`.

---

## 1. Environment

| Component | Value |
|:---|:---|
| OS | macOS 15 (arm64); Ubuntu 24.04 CI runner |
| Python | 3.12 |
| Repo | `JMartynov/mcp-vulnerabilities` @ `as of 2026-12-10` |
| Modules | `src/mcp_vulnerabilities/state.py` |
| Tests | `tests/test_acceptance_chaos_hardening.py` |

## 2. Reproduction Commands

```bash
pytest tests/test_acceptance_chaos_hardening.py -v
pytest tests/test_acceptance_chaos_hardening.py -k truncated_gzip -v
pytest tests/test_acceptance_chaos_hardening.py -k deep_jsonrpc -v
pytest tests/test_acceptance_chaos_hardening.py -k lock_contention -v
pytest tests/test_acceptance_chaos_hardening.py -k corrupt_bak -v
pytest tests/test_acceptance_chaos_hardening.py -k broken_pipe -v
```

## 3. Planned Measurements

| Metric | Target | Method |
|:---|:---|:---|
| Truncated gzip outcome | *planned* explicit error, checkpoint unchanged | Assert on checkpoint diff |
| 1,500-deep JSON-RPC | *planned* no unhandled `RecursionError` | Test assertion |
| 5-thread contention | *planned* no lost updates | Post-run checkpoint equality |
| `.corrupt.bak` created | *planned* one quarantined file | Filesystem assertion |
| Broken-pipe surfaced | *planned* error raised | Exception assertion |
| `atomic_save_json` torn-read check | *planned* zero torn reads across N iterations | Concurrent reader loop |

## 4. Crash-Injection Procedure

1. Seed `SyncStateManager` with a known `SyncState`.
2. Interrupt `save` at the temp-file stage and confirm the target path is untouched.
3. Corrupt the persisted file and confirm `load` quarantines to `.corrupt.bak`.
4. Rerun the sync and confirm the checkpoint is either the last known-good value or the run fails closed — never a fabricated advance.

## 5. Guardrails

- Use a scratch directory per run; never mutate the developer's real state path.
- Report iteration counts for the torn-read check; do not claim "always atomic" without a number.
