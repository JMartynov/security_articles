# Technical Background — Article #E07

**Source repository:** `JMartynov/mcp-fingerprints` *(public; Python package `mcp_fingerprints`)*
**Verified as of:** `2026-12-10`
**Verification status:** Symbol names and file paths below are confirmed against the repository. Behavioural descriptions that follow from the symbol contract are marked **[DERIVED]**. Anything that would require reading additional modules or measuring runtime is marked **[RE-VERIFY]** and must not be asserted in `article.md` until checked.

---

## 1. Module Map

Two files carry the entire mechanism described in this article:

| File | Public surface |
|---|---|
| `src/mcp_fingerprints/sync/checkpoint_mixin.py` | module helper `_sync_attr`; class `CheckpointSyncMixin` with `_handle_signal`, `_load_checkpoint`, `_save_checkpoint`, `_clear_checkpoint`, `_mark_stage_completed`, `_is_stage_completed`, `_check_budget`, `run_sync_pipeline` |
| `src/mcp_fingerprints/synchronizer.py` | class `PassportSynchronizer` with `__init__`, `_get_github_headers`, `_fetch_github_api_with_retry`, `main` |

The split is deliberate: `checkpoint_mixin.py` knows nothing about GitHub, passports, or the catalog schema; `synchronizer.py` knows nothing about signals, atomic writes, or budgets. Everything the two share is a lifecycle contract — *load state → run stages → check budget → save or clear state*.

---

## 2. `CheckpointSyncMixin` — Method Contract

`CheckpointSyncMixin` is designed for multiple inheritance: `PassportSynchronizer` composes it with transport concerns so that resumability is a superclass property rather than a copy-pasted block.

### 2.1 `_load_checkpoint`

**[DERIVED]** Reads the checkpoint file (if present) and hydrates instance state: the last processed cursor and the set of completed stages. Must tolerate a missing file, an empty file, and a file whose schema predates the current version — all three are normal on first run and after a format change.

**[RE-VERIFY]** Does it validate a schema version field, and does it raise or silently reset on a version mismatch? This determines whether the article may claim "forward/backward compatible" or must say "resets on mismatch."

### 2.2 `_save_checkpoint`

**[DERIVED]** Serialises the current cursor plus the completed-stage set and writes it atomically: a temporary file created with `mkstemp` in the same directory, populated, `flush`ed/`fsync`ed, then `os.replace`d over the canonical path. This is the property that makes the whole design safe — a `SIGKILL` at any instruction leaves the previous checkpoint intact, and a reader never observes a half-written file.

**[RE-VERIFY]** Whether `fsync` is called before `os.replace`, and whether the temp file is cleaned up in an `except` branch. Both are worth stating precisely because readers will copy this code.

### 2.3 `_clear_checkpoint`

**[DERIVED]** Called only after a full successful pass. Removes the checkpoint file so the next scheduled run starts clean rather than re-entering a stale resume path. Clearing on success — not on every exit — is what distinguishes "finished" from "stopped early."

### 2.4 `_mark_stage_completed` / `_is_stage_completed`

**[DERIVED]** A stage is an independently repeatable unit of work (fetch a page, enrich a batch, persist a shard). Tracking stages rather than a single page number means a resume can skip completed stages even when the cursor moved past them for an unrelated reason. `_is_stage_completed` is the guard the pipeline consults before re-running a stage, giving idempotency at stage granularity.

**[RE-VERIFY]** Whether stage identifiers are strings passed by the caller or an enum defined in the module. The article should describe the concept, not invent the literal identifier format.

### 2.5 `_check_budget`

**[DERIVED]** Compares elapsed monotonic time against the declared budget and returns a decision the pipeline acts on. Using a monotonic clock is the substantive choice: system clock adjustments (NTP step, DST-adjacent timezone misconfiguration on a runner) cannot make a budget appear to run backwards or instantly expire.

**[RE-VERIFY]** Whether it returns `bool`, raises, or returns a remaining-seconds float, and whether the budget is read from an attribute, an environment variable, or a constructor argument.

### 2.6 `_handle_signal`

**[DERIVED]** Registered for `SIGINT` and `SIGTERM`. Sets a cooperative "please stop" flag rather than doing heavy work in the handler, then lets `run_sync_pipeline` unwind at the next safe point, where `_save_checkpoint` runs and the process exits `0`. Exiting `0` is the editorial crux: from the orchestrator's perspective the run *succeeded within budget*, and the checkpoint carries the remainder forward.

**[RE-VERIFY]** Whether the flush happens inside the handler or in the unwind path, and whether a second signal is re-armed to the default handler (so a stuck shutdown can still be killed).

### 2.7 `run_sync_pipeline`

**[DERIVED]** The skeleton that gives the other methods meaning: load checkpoint → iterate stages → skip completed stages → check budget at stage boundaries → save checkpoint → clear on full completion. Every other method in the mixin exists to make one line of this function safe.

---

## 3. `_sync_attr` — Module Helper

**[DERIVED]** A small module-level accessor used to read a sync-related attribute off `self` with a default when the attribute is unset. Its existence tells you the mixin is written to be composed into classes that do not necessarily declare every field, which matters because `PassportSynchronizer.__init__` is the class that actually wires the instance.

**[RE-VERIFY]** Exact signature (`name`, `default`?) and whether it is used to read environment-overridable settings (budget, checkpoint path) or only internal state.

---

## 4. `PassportSynchronizer` — Surrounding Context

| Symbol | Role |
|---|---|

| `__init__` | Wires headers, checkpoint path, budget, and the mixin's state attributes before any transport work happens. |
| `_get_github_headers` | Builds outbound request headers (auth token, `Accept`, `User-Agent`, and — commonly — conditional-request fields). **[RE-VERIFY]** whether `ETag`/`If-None-Match` are set, because that changes the economics of resumption: a resumed run that re-requests unchanged pages can get `304`s cheaply. |
| `_fetch_github_api_with_retry` | Wraps a single HTTP call with retry/backoff. This is the transport-level answer to transients, sitting *below* the budget layer — retries consume budget, they do not reset it. **[RE-VERIFY]** retry count, backoff strategy, and which status codes are retryable vs. terminal (404/410 must be terminal and routed to tombstoning). |
| `main` | Entry point: constructs the synchronizer and installs the signal handlers. **[RE-VERIFY]** whether handler installation happens before or after `_load_checkpoint` — if a signal arrives during load, behaviour differs. |

---

## 5. Tombstones: `is_archived` / `is_unpublished`

The synchronizer mutates records in place. When an upstream fetch returns `404 Not Found` or `410 Gone`, the record is not deleted; it is marked `is_archived` or `is_unpublished`, preserving the record body, the last-known metadata, and the observation time.

Two distinctions this preserves:

1. **Deleted vs. never observed.** A record with `is_unpublished = true` and a timestamp answers "when did we learn it was gone?" A missing row answers nothing.
2. **Gone vs. unfetchable.** A `500`, a timeout, or a budget stop must never produce a tombstone. Only definitive upstream status codes do. **[DERIVED]** The tombstone write should therefore live on the terminal-status branch of `_fetch_github_api_with_retry`'s caller, not in a generic `except` block.

**[RE-VERIFY]** Which of the two flags maps to `404` and which to `410`, and whether un-archiving on a later `200` is implemented. The article must not guess the mapping; if it is not confirmed, describe both flags generically.

---

## 6. Failure Modes the Design Addresses

| Failure | Naive behaviour | Behaviour with the mixin |
|---|---|---|
| `SIGTERM` at 92% | All progress lost | Cursor + stage set flushed, exit `0` |
| Kill during a write | Truncated/partial JSON | Old or new file, never hybrid (`os.replace`) |
| Runner clock skew | Budget miscalculated | Monotonic elapsed time |
| Stage re-entry after partial failure | Duplicate side effects | `_is_stage_completed` guard |
| Upstream `404` | Record deleted, history lost | Tombstoned with timestamp |
| Transient `502` | Record deleted (worst case) | Retried, then left untouched |

---

## 7. Open Questions to Resolve Before Drafting

- **[RE-VERIFY]** Exact budget source (env var vs. constructor vs. attribute) and its default.
- **[RE-VERIFY]** Checkpoint schema: keys, version field, stage identifier type.
- **[RE-VERIFY]** Signal flush location (in-handler vs. cooperative unwind) and double-signal behaviour.
- **[RE-VERIFY]** `404` vs. `410` flag mapping and un-archive support.
- **[RE-VERIFY]** Whether `_fetch_github_api_with_retry` sets conditional-request headers.

**Benchmark targets are planned, not measured.** Any figure of the form "N items per run", "resumes with X% of work preserved", or "flush takes Y ms" must be produced by `lab/` on the reader's machine and reported as an observed output with a date, not asserted as a repository fact.
