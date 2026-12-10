# Scenario Report — Article #E07

**Status:** `Planned` — no measurements have been taken yet.
**Purpose:** Define a reproducible harness that demonstrates budget-aware resumption, `SIGTERM` checkpoint flushing, atomic write safety, and tombstone durability, so that every numeric claim in `article.md` traces to an observed output.

---

## 1. Scenario Summary

Run a long sync twice: the first invocation is killed by `SIGTERM` part-way through; the second invocation starts fresh, finds the checkpoint, and resumes from the saved cursor instead of repeated work. Between the two runs, the harness asserts that (a) no partial checkpoint file ever exists on disk, and (b) an upstream `404`/`410` produces a tombstone rather than a deletion.

**Third-person framing:** this is a controlled lab scenario, described in the article as *"Consider a pipeline that…"* — never as an incident that happened to the author.

---

## 2. Environment

| Component | Value |
|---|---|
| OS | macOS (arm64) or Linux x86_64 |
| Python | 3.11+ |
| Upstream | Local stub HTTP server (no live GitHub calls) |
| Package under test | `mcp_fingerprints` (editable install from the repo) |
| CI analogue | `timeout-minutes` simulated by an explicit `SIGTERM` after a scripted delay |

The stub server is mandatory: results must be deterministic and must not depend on GitHub rate limits or network conditions.

---

## 3. Harness Design

1. **Stub upstream.** Serves `N = 200` synthetic package records across `P = 20` pages. Supports scripted `404` and `410` responses for a fixed subset, and an optional per-page delay to force budget pressure.
2. **Budget injection.** Set the sync budget below the stub's total runtime so the pipeline stops on budget rather than on completion.
3. **Kill injection.** A wrapper starts the sync in a subprocess and sends `SIGTERM` at a configurable point (either after `t` seconds or after the stub has served `k` pages).
4. **Atomicity watcher.** A concurrent observer polls the checkpoint path at high frequency during the run and records every distinct file state it sees; any unparseable state fails the test.
5. **Second run.** Re-invoke the sync against the same checkpoint path and record where it resumes.

---

## 4. Scenarios

| ID | Scenario | Setup | Assertion |
|---|---|---|---|
| `S1` | Budget stop, cooperative exit | Budget < total runtime; no signals | Process exits `0`, checkpoint present, cursor non-zero |
| `S2` | `SIGTERM` mid-run | `SIGTERM` after `k` pages | Exit `0`; checkpoint parseable; cursor corresponds to `>= k` pages |
| `S3` | Kill during write | `SIGKILL` during `_save_checkpoint` | Checkpoint path contains either pre-write or post-write state, never a partial file |
| `S4` | Resume fidelity | `S2` then re-run to completion | Pages served on run 2 excludes pages confirmed complete in checkpoint |
| `S5` | Stage skipping | `S2` with two stages marked complete | Run 2 does not re-execute completed stages |
| `S6` | Tombstone on `404` | One package returns `404` | Record retained, tombstone flag set, timestamp recorded |
| `S7` | Tombstone on `410` | One package returns `410` | Same as `S6` |
| `S8` | No tombstone on transient | One package returns `502` three times | Record unchanged, no tombstone |
| `S9` | Clear on success | Full run within budget | Checkpoint file removed after completion |
| `S10` | Clock-skew immunity | Host clock stepped backwards during run | Budget decision unaffected (monotonic source) |

---

## 5. Metrics to Capture

| Metric | Unit | How measured | Why it matters |
|---|---|---|---|
| Pages served, run 1 | count | Stub request log | Baseline workload |
| Pages served, run 2 | count | Stub request log | Quantifies resumed work avoided |
| Resume position | page index | Checkpoint content | Correctness of cursor |
| Wall time, run 1 | s | `time.monotonic()` around process | Budget pressure evidence |
| Wall time, run 2 | s | same | Shows short tail run |
| Flush duration | ms | start of `_handle_signal` → `os.replace` return | Justifies budget headroom |
| Checkpoint size | bytes | `stat` on file | Proves state is small (cursor + stage set) |
| Distinct checkpoint states observed | count | Atomicity watcher | `2` (old, new) proves atomicity; `>2` unparseable states fails |
| Tombstones written | count | Catalog diff | Confirms retention |
| Records deleted | count | Catalog diff | Must be `0` |

All durations must be reported as median of `5` runs plus min/max, not a single sample.

---

## 6. Raw Output Format

`lab/observed_outputs.md` accumulates blocks in this shape, one per run, with the host and date recorded:

```text
$ env SYNC_BUDGET_S=20 STUB_PAGES=20 STUB_DELAY_MS=1500 python lab/run_resume_scenario.py --kill-after-pages 12
[run 1] pages_served=12 wall_s=19.94 exit_code=0 checkpoint=present cursor=page:13
[watch] distinct_states=2 parseable=2
[run 2] pages_served=8  wall_s=12.10 exit_code=0 checkpoint=cleared
[assert] S2=PASS S3=PASS S4=PASS S9=PASS
```

---

## 7. What Must NOT Be Claimed

- No percentages such as "95% of work preserved" unless run 1 and run 2 page counts are in `observed_outputs.md`.
- No statement that `fsync` is or is not used until `_save_checkpoint` is read (`[RE-VERIFY]` in `technical_background.md`).
- No claim that the repository's own CI uses this pattern until the workflow file is inspected.
