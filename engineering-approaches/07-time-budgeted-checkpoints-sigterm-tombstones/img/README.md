# Images — Article #E07

**Status:** `Planned` — specifications only; no assets produced yet.
**Convention:** every figure ships as `.svg` (source, committed) plus `.png` (2x raster for platforms that reject SVG).

---

## 1. Figure Inventory

| ID | File | Type | Purpose |
|---|---|---|---|
| `F1` | `img/F1-signal-flush-sequence.svg` / `.png` | Sequence diagram | `SIGTERM` → cooperative unwind → atomic flush → exit `0` |
| `F2` | `img/F2-checkpoint-state-machine.svg` / `.png` | State diagram | Lifecycle of the checkpoint file across runs |
| `F3` | `img/F3-budget-vs-progress.svg` / `.png` | Line chart | Elapsed monotonic time vs. pages completed, budget line, kill point |
| `F4` | `img/F4-tombstone-lifecycle.svg` / `.png` | State diagram | Record states: active → tombstoned → (optional) reactivated |
| `F5` | `img/F5-inverted-index-power.svg` / `.png` | Diagram | Index construction: shared `lookup()` fan-out into 5 indices and merge/rank |

`F5` documents `FingerprintFastIndex`'s construction path and is shared verbatim with article `#E08`; the authoritative spec lives in `engineering-approaches/08-order-independent-hashing-fuzzy-matching/img/README.md` §3.

---

## 2. `F1` — Signal Flush Sequence

Participants (left to right): `Orchestrator`, `PassportSynchronizer`, `CheckpointSyncMixin`, `Filesystem`.

Message order:

1. `Orchestrator → PassportSynchronizer`: `SIGTERM`
2. `PassportSynchronizer → CheckpointSyncMixin`: `_handle_signal(signum, frame)`
3. `CheckpointSyncMixin → CheckpointSyncMixin`: set stop flag *(self-call, dashed)*
4. `PassportSynchronizer → PassportSynchronizer`: unwind `run_sync_pipeline` loop *(self-call, dashed)*
5. `CheckpointSyncMixin → Filesystem`: `mkstemp()` → `write()` → `os.replace()`
6. `CheckpointSyncMixin → Filesystem`: *(optional)* `fsync()` — dashed, annotated `[RE-VERIFY]`
7. `PassportSynchronizer → Orchestrator`: `exit(0)`

Annotations on the canvas: "handler does no I/O beyond the flush", "budget consumed by retries does not reset", "exit 0 = succeeded within budget."

**Style:** monospace participant names, thin `1.5px` strokes, `#0b7285` for the signal path, `#c92a2a` for the filesystem write, grey for self-calls.

---

## 3. `F2` — Checkpoint State Machine

States: `Absent` → `Present (cursor=N, stages={…})` → `Cleared`.

Transitions:

- `Absent → Present` on first `_save_checkpoint`
- `Present → Present'` on every subsequent save; label the edge `os.replace (atomic)`
- `Present → Cleared` on `_clear_checkpoint` after a full pass
- `Absent → Absent` on a run that fails before the first stage — annotate "no state invented for work never started"

Add a side note box: *a `SIGKILL` at any point leaves the state unchanged from the last `os.replace`.*

---

## 4. `F3` — Budget vs. Progress

- X axis: elapsed wall time (s), `0`–`ceil(budget × 1.3)`.
- Y axis: pages completed (`0`–`N`).
- Solid line: observed progress from `lab/observed_outputs.md`.
- Dashed vertical: budget line at `SYNC_BUDGET_S`.
- Dotted vertical: simulated CI ceiling (`budget + headroom`).
- Marked point: `SIGTERM` injection at `k` pages.
- Second, shorter solid line inset or overlaid: run 2 starting at the checkpointed cursor, showing the tail completing inside the new budget.

**Data source:** must be generated from an actual `lab/` run, not sketched. If `observed_outputs.md` is empty, `F3` is not produced — publish the article without it rather than fabricate a curve.

---

## 5. `F4` — Tombstone Lifecycle

States: `Active` → `Archived (404)` / `Unpublished (410)` → *(optional)* `Active` on a later `200`.

Edge annotations: `is_archived = true` + `observed_at`; `is_unpublished = true` + `observed_at`; and a red-dashed edge from `Active` labelled `500/timeout/budget stop → NO TRANSITION` to make the failure mode visually explicit.

The `404`/`410` → flag mapping is `[RE-VERIFY]`; draw both flags generically until confirmed against `synchronizer.py`.

---

## 6. Capture & Export

- Author SVGs by hand (or Excalidraw → SVG export); do not screenshot a terminal for anything that is a diagram.
- Export PNG at 2x with transparent background, width `1600px`.
- Keep palette limited to `#0b7285`, `#c92a2a`, `#495057`, `#f1f3f5`.
- Every figure carries a caption in `article.md` and an `alt` text describing the mechanism, not the filename.
