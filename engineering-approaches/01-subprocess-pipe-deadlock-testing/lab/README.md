# Lab — Article #E01

Reproduction harness for the stdio pipe deadlock. Nothing here is executed at plan time; the scripts are specified and will be added alongside the draft.

## 1. Script Plan

| Script | Purpose |
|:---|:---|
| `flood_stderr_child.py` | A standalone child process that writes a large stderr blob then emits one sentinel-framed JSON-RPC response on stdout. |
| `run_mocked_deadlock.py` | Wraps `MOCK_STDIO_DEADLOCK_CODE` in a minimal `pytest` invocation for the fast tier. |
| `run_live_flood.py` | Invokes `test_live_stdio_unmocked_stderr_flood_deadlock` with a hard `--timeout`. |
| `run_single_threaded_control.py` | Same as above but with a reader that never drains stderr, to demonstrate the hang. |

## 2. Commands

```bash
python lab/flood_stderr_child.py --bytes 4194304
pytest tests/test_acceptance_transport_deadlock.py -k test_live_stdio_unmocked_stderr_flood_deadlock -v --timeout=30
pytest tests/test_acceptance_transport_deadlock.py -k MOCK_STDIO_DEADLOCK_CODE -v
```

## 3. Expected Artefacts

- `observed_outputs.md` — captured transcripts, with timings marked *observed* once run.
- Terminal captures for `img/`.

## 4. Guardrails

- Never commit real secrets or network calls; the child process is local-only.
- Pin the `--timeout` so a regression fails loudly instead of hanging CI.
- Record OS and Python version alongside every measurement.
