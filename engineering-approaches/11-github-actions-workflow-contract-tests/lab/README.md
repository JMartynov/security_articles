# Lab — E11: Workflow Contract Tests

Planned laboratory. No scripts or observed outputs exist yet.

## Reproduction Commands (planned)

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -e /path/to/mcp-vulnerabilities==1.7.79 pytest PyYAML
pip install mcp-fingerprints==1.4.34

# Baseline: pinned fixtures, unmodified
cp -R lab/fixtures/. .github/workflows/
pytest -q tests/test_workflow_contracts.py tests/test_ci_workflows.py tests/test_ci_pipeline.py

# Single regression
python lab/inject_regressions.py --case swallowed_error
pytest -q tests/test_workflow_contracts.py
```

## Script Plan

- `lab/fixtures/sync.yml`, `release.yml`, `daily-web-audit.yml` — minimal workflow fixtures mirroring the contract-relevant structure.
- `lab/inject_regressions.py` — applies exactly one named regression (`swallowed_error`, `permission_creep`, `step_order`, `concurrency_collapse`, `missing_timeout`, `downstream_dispatch`) and restores from a pristine copy.
- `lab/run_matrix.py` — loops over all cases, records pass/fail, and writes `observed_outputs.md`.
- `lab/observed_outputs.md` — raw `pytest -q` transcripts, one section per regression case.

## Ground Rules

- Never edit the upstream repository's real `.github/workflows/` — operate on the sandbox copy only.
- Record versions and `as of 2026-12-10` timestamps with every measurement.
