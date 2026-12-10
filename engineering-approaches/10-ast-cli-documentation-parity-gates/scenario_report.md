# Scenario Report — Article #E10: Deliberate Drift Against the Parity Gate

- **Status:** `Planned` — no drift experiment has been executed yet.
- **Date:** `2026-12-10`
- **Article:** `engineering-approaches/10-ast-cli-documentation-parity-gates/`

---

## 1. Environment

- macOS arm64 (authoring machine) and Ubuntu 22.04 (CI parity run).
- Python 3.11 or newer, virtual environment managed by `uv` or `venv`.
- `JMartynov/mcp-vulnerabilities` checked out at a pinned commit on a scratch branch; record the SHA in `lab/observed_outputs.md`.
- pytest available from the repository's own test dependencies; no extra plugins required for the base run.

## 2. Objective

Demonstrate, with recorded output, that three classes of CLI drift each produce an immediate, attributable CI failure:

1. A renamed flag.
2. A newly added subcommand that no document mentions.
3. A changed exit code.

And record the cost: how many tests fail per drift, whether the message names the offender, and how much wall-clock the two modules add.

## 3. Steps

1. Run the two test modules on a clean checkout and record the baseline pass output and duration.
2. On a scratch branch, rename one long flag in the parser and leave both documents unchanged. Run the modules. Record which tests fail and the exact assertion message.
3. Reset. Add one new subcommand to the parser without documenting it. Run again. Record the results.
4. Reset. Change one documented exit code in the parser. Run again. Record which test catches it and which document is implicated.
5. Reset. Change a documented exit code in the parser and update the README but not the specification. Record whether the asymmetry between documents shows up as a failure or passes silently.
6. Capture the total added wall-clock for both modules across three runs.

## 4. Commands (Expected Shape)

```bash
git -C ../mcp-vulnerabilities checkout <pinned-sha>
python -m venv .venv && source .venv/bin/activate
pip install -e ../mcp-vulnerabilities
python -m pytest tests/test_documentation_parity.py tests/test_acceptance_invariants.py -v
python lab/run_e10_drift_experiment.py --out lab/observed_outputs.md
```

The drift harness applies each mutation on a temporary worktree so the pinned checkout is never dirtied.

## 5. Metrics to Capture

- **Baseline test count and duration:** both modules, clean checkout, median of three runs.
- **Failing-test count per drift class:** three integers, one per mutation.
- **Attribution quality:** whether the assertion message names the offending flag, subcommand, or exit code. Binary per case, with the raw message quoted.
- **Asymmetry probe:** whether an exit code documented in the README but absent from the specification passes. This is the most valuable measurement in the article, because it tests the gate's real coverage rather than its advertised coverage.
- **False positive rate:** tests that fail on a clean checkout. Target zero.

## 6. Expected Outputs

- `lab/observed_outputs.md` — pinned SHA, baseline output, four drift runs with raw pytest output, and the timing table as bullets.
- `img/F2-drift-failure.png` — screenshot of a real failing assertion, unedited.
- `img/F3-parity-coverage.png` — a rendered view of which document each CLI surface element is checked against, reflecting the measured asymmetry rather than the intended design.

## 7. Threats to Validity

- A drift introduced by the author is not the same as organic drift; the article must not claim the gate has caught a real-world regression unless one is documented.
- Coverage measured on this repository's CLI surface may not generalise to a CLI with dynamic parser construction.
- Timing on a developer laptop is not CI timing; label the environment alongside every duration.

## 8. Status and Next Actions

- Write `lab/run_e10_drift_experiment.py` with worktree isolation and a `--keep` flag for inspection.
- Resolve every `[RE-VERIFY]` in `technical_background.md` §7 before drafting `article.md`.
- If the asymmetry probe reveals that flags, exit codes, and environment variables are unchecked against the specification, the article's framing must say so explicitly rather than describing uniform parity.
