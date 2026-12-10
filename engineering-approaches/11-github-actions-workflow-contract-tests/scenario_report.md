# Scenario Report — E11: Workflow Contract Tests

Status: **Planned** — no observed outputs recorded yet. All metrics below are *expected* targets to capture during lab execution.

## 1. Environment (planned)

- macOS arm64 or Ubuntu 22.04 runner, Python `3.11`, `venv`.
- `mcp-vulnerabilities==1.7.79` (editable checkout), `mcp-fingerprints==1.4.34`, `pytest`, `PyYAML`.
- Sandbox repository containing three workflow files: `sync.yml`, `release.yml`, `daily-web-audit.yml`.

## 2. Reproduction Outline (planned)

1. Copy the pinned workflow fixtures from `lab/fixtures/` into `.github/workflows/` of the sandbox repo.
2. Run the baseline contract suite; expect all tests to pass.
3. Inject one regression at a time with `lab/inject_regressions.py`:
   - append `|| true` to the validation step;
   - widen `permissions:` with `pull-requests: write`;
   - swap step order (PR creation before OSV bucket export);
   - collapse two `concurrency` groups into one;
   - remove a `timeout-minutes` entry;
   - add a dispatch edge from the sync workflow to a downstream workflow.
4. Re-run the suite after each injection and record pass/fail plus the failure message.

## 3. Expected Metrics to Capture

- **Detection matrix:** one row per injected regression, one column per test module (`test_workflow_contracts.py`, `test_ci_workflows.py`, `test_ci_pipeline.py`) — expected 6/6 regressions detected by at least one test.
- **Failure message quality:** each failure names the workflow file and job; expected >= 5 of 6 messages actionable without opening the YAML.
- **Baseline false positives:** expected 0 failures on the unmodified fixture set.
- **Suite runtime:** expected < 10 s for the three modules combined (to be measured, not assumed).
- **Review-time delta:** expected reduction in manual diff review on the sync-workflow PR template (qualitative, from reviewer notes).

## 4. Planned Artifacts

- `lab/observed_outputs.md` — raw `pytest -q` output per injection step.
- `img/` — detection matrix diagram and one terminal screenshot per injection class.
