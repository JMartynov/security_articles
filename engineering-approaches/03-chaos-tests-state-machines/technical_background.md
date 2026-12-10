# Technical Background — Article #E03

**Verified:** `as of 2026-12-10` against `JMartynov/mcp-vulnerabilities`.
**Scope:** Read-only dossier of the sync state model and the chaos acceptance tests.

---

## 1. Module Map

| Symbol Area | Path |
|:---|:---|
| Sync state & checkpoints | `src/mcp_vulnerabilities/state.py` |
| Chaos acceptance tests | `tests/test_acceptance_chaos_hardening.py` |

## 2. State Records

- **`SourceCheckpoint`** — per-source resume point. Encodes where a given feed was last successfully processed.
- **`SyncState`** — the aggregate record: the set of `SourceCheckpoint` values plus the run-level metadata the sync needs to resume.

Both are plain serialisable records; their correctness depends entirely on how `SyncStateManager` persists and reloads them.

## 3. `SyncStateManager`

| Method | Role |
|:---|:---|
| `load` | Reads persisted state, quarantining a corrupt file to `.corrupt.bak` rather than trusting it. |
| `get_checkpoint` | Returns the `SourceCheckpoint` for a source. |
| `update_checkpoint` | Mutates the in-memory checkpoint for a source. |
| `save` | Persists the aggregate `SyncState` through `atomic_save_json`. |

## 4. `atomic_save_json`

The write is staged: serialise to a temporary file in the same directory, flush, `fsync`, then `os.replace` onto the target path. On POSIX, `rename(2)` within a directory is atomic, so a reader either sees the old file or the new one — never a half-written one.

## 5. The Five Chaos Tests

`tests/test_acceptance_chaos_hardening.py` pins five adversarial inputs.

| # | Chaos Input | Invariant Protected |
|:---:|:---|:---|
| 1 | Truncated gzip feed | The sync fails gracefully and does not advance a checkpoint past unread data. |
| 2 | 1,500-deep JSON-RPC payload | Recursion is bounded or handled; the process does not crash with an unhandled recursion error. |
| 3 | 5-thread lock contention | Concurrent `update_checkpoint` calls do not lose writes or deadlock. |
| 4 | `.corrupt.bak` recovery | A corrupt state file is quarantined and the manager loads a known-good state or fails closed. |
| 5 | Broken pipe on write | A downstream close is surfaced as an error, not swallowed into a silent partial state. |

## 6. Invariants the Article Will Assert

- A checkpoint is only advanced after the corresponding data is durably readable.
- A corrupt state file is never used; it is moved aside, not deleted.
- `save` is atomic: concurrent readers see a complete file.
- `update_checkpoint` is safe under the tested thread contention.

## 7. Facts to Re-Verify Before Publication

- Whether `load` falls back to a previous good state or raises after quarantining.
- The exact mechanism bounding JSON-RPC nesting depth (recursion limit, iterative parser, or explicit depth cap).
- Whether `atomic_save_json` calls `fsync` on the directory as well as the file.
- The precise `.corrupt.bak` naming scheme (single backup vs timestamped).
