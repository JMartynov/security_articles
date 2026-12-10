# Lab — Article #E03

Fault-injection harness for the sync state machine. Scripts are specified here and added with the draft.

## 1. Script Plan

| Script | Purpose |
|:---|:---|
| `seed_state.py` | Writes a known `SyncState` with a handful of `SourceCheckpoint` values. |
| `inject_truncated_gzip.py` | Serves a gzip feed cut mid-stream and asserts the checkpoint does not advance. |
| `inject_deep_jsonrpc.py` | Sends a 1,500-deep JSON-RPC payload and asserts no unhandled `RecursionError`. |
| `inject_thread_contention.py` | Drives `update_checkpoint` from five threads and diffs the final state against the expected set. |
| `inject_corrupt_bak.py` | Corrupts the persisted state file and asserts `.corrupt.bak` quarantine plus fail-closed load. |
| `inject_broken_pipe.py` | Closes the downstream reader mid-write and asserts the error surfaces. |
| `torn_read_check.py` | Runs a concurrent reader against `atomic_save_json` for N iterations and counts torn reads. |

## 2. Commands

```bash
python lab/seed_state.py --out /tmp/mcp-state
pytest tests/test_acceptance_chaos_hardening.py -v --timeout=60
python lab/torn_read_check.py --iterations 10000 --out /tmp/mcp-state
```

## 3. Expected Artefacts

- `observed_outputs.md` — per-test pass/fail, iteration counts, and checkpoint diffs.
- State-machine diagram source for `img/`.

## 4. Guardrails

- Use isolated temp directories; never touch a real checkpoint path.
- Pin iteration counts for any atomicity claim.
- Record OS and filesystem, since rename/fsync semantics are platform-specific.
