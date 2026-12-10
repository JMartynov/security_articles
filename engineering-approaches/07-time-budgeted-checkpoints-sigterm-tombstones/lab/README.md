# Lab — Article #E07

**Status:** `Planned` — scripts are specified but not yet written.
**Goal:** Reproduce the kill-and-resume behaviour of `CheckpointSyncMixin` against a deterministic local stub, and record observed outputs that back every number in the article.

No live network access is permitted in this lab. The GitHub API surface used by `PassportSynchronizer` is replaced by a local stub so runs are deterministic on any machine.

---

## 1. Layout

```text
lab/
├── README.md                 # this file
├── stub_github.py            # deterministic HTTP stub (pages, 404/410/502 injection)
├── run_resume_scenario.py    # orchestrates S1–S10 from scenario_report.md
├── watch_atomicity.py        # polls checkpoint path, records distinct file states
├── inspect_checkpoint.py     # pretty-prints checkpoint contents
└── observed_outputs.md       # raw command output + timings (append-only)
```

---

## 2. Prerequisites

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e /path/to/mcp-fingerprints
python --version   # 3.11+
```

`mcp_fingerprints` is installed from the local checkout of `JMartynov/mcp-fingerprints`; the lab imports `CheckpointSyncMixin` and `PassportSynchronizer` directly.

---

## 3. Reproduction Commands

```bash
# Start the stub upstream (serves 200 records across 20 pages)
python lab/stub_github.py --pages 20 --per-page 10 --port 8787 &

# Start the atomicity watcher against a scratch checkpoint path
python lab/watch_atomicity.py --path /tmp/e07/checkpoint.json --interval-ms 2 &

# S1 — budget stop, cooperative exit
SYNC_BUDGET_S=20 MCP_SYNC_CHECKPOINT=/tmp/e07/checkpoint.json \
  python lab/run_resume_scenario.py --scenario S1 --stub-url http://127.0.0.1:8787

# S2 — SIGTERM after 12 pages, then resume to completion (S4 is evaluated in run 2)
SYNC_BUDGET_S=60 MCP_SYNC_CHECKPOINT=/tmp/e07/checkpoint.json \
  python lab/run_resume_scenario.py --scenario S2 --kill-after-pages 12 \
  --then-resume --stub-url http://127.0.0.1:8787

# S3 — SIGKILL during a checkpoint write
python lab/run_resume_scenario.py --scenario S3 --kill-in-save 50 \
  --stub-url http://127.0.0.1:8787

# S6/S7/S8 — tombstone behaviour for 404 / 410 / 502
python lab/run_resume_scenario.py --scenario S6 --inject-404 page:3 \
  --stub-url http://127.0.0.1:8787
python lab/run_resume_scenario.py --scenario S7 --inject-410 page:5 \
  --stub-url http://127.0.0.1:8787
python lab/run_resume_scenario.py --scenario S8 --inject-502 page:7 --times 3 \
  --stub-url http://127.0.0.1:8787

# Inspect what survived
python lab/inspect_checkpoint.py --path /tmp/e07/checkpoint.json
```

---

## 4. Environment Variables

| Variable | Used by | Meaning |
|---|---|---|
| `SYNC_BUDGET_S` | scenario runner | Budget in seconds, injected below the CI ceiling |
| `MCP_SYNC_CHECKPOINT` | `PassportSynchronizer` | Checkpoint path under test |
| `SYNC_BUDGET_HEADROOM_S` | scenario runner | Seconds reserved for flush before the simulated CI kill |

Variable names other than the checkpoint path are the lab's own; map them to the real configuration surface once `technical_background.md` §7 `[RE-VERIFY]` items are resolved.

---

## 5. Recorded Outputs

Append every run to `observed_outputs.md` in the format defined in `scenario_report.md` §6, including host, date, and `git rev-parse HEAD` of the `mcp-fingerprints` checkout. A result is only citable in `article.md` if it appears there.

---

## 6. Pass Criteria

| Scenario | Pass condition |
|---|---|
| `S1` | exit `0`, checkpoint present, cursor advanced |
| `S2` | exit `0`, checkpoint parseable, no data loss beyond the in-flight page |
| `S3` | watcher observes `<= 2` distinct parseable states, `0` unparseable |
| `S4` | run 2 serves strictly fewer pages than run 1 |
| `S5` | completed stages not re-executed in run 2 |
| `S6`/`S7` | record retained, tombstone flag set, timestamp present, `0` deletions |
| `S8` | record unchanged, `0` tombstones, `0` deletions |
| `S9` | checkpoint file absent after successful completion |
| `S10` | budget decision unchanged under a backwards clock step |

Any failure is reported as a finding, not silently adjusted — a failing scenario is publishable material if described honestly.
