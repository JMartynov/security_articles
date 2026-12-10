# Lab — Article #E10: Drift Experiment Harness

- **Status:** `Planned` — the script below is specified, not implemented.
- **Runs against:** `JMartynov/mcp-vulnerabilities` at a pinned commit, using temporary worktrees.
- **Outputs:** `lab/observed_outputs.md` (raw pytest output per drift case) plus the screenshots referenced by `img/README.md`.

---

## 1. Script

Planned file: `lab/run_e10_drift_experiment.py`

Planned responsibilities:

- Create an isolated worktree from the pinned commit for each mutation so the base checkout stays clean.
- Apply one mutation per case: rename a flag, add an undocumented subcommand, change a documented exit code, and update the README but not the specification for an exit code.
- Run the two test modules with `-v` and capture full stdout.
- Extract the failing test identifiers and the assertion messages.
- Emit a summary with failing-test count and attribution quality per case.

`[RE-VERIFY]` The mutation targets depend on what `IMPL_PATH` actually points at and how `get_actual_commands_and_flags` traverses the tree. Both must be read from source before the harness is written.

## 2. Layout

```bash
lab/
  run_e10_drift_experiment.py
  observed_outputs.md
  cases/
    case1-renamed-flag.md
    case2-undocumented-subcommand.md
    case3-changed-exit-code.md
    case4-readme-only-update.md
```

Each case file records the exact diff applied, so a reader can reproduce the failure without trusting the summary.

## 3. Reproduction Commands

```bash
git -C ../mcp-vulnerabilities checkout <pinned-sha>
python -m venv .venv && source .venv/bin/activate
pip install -e ../mcp-vulnerabilities
python -m pytest tests/test_documentation_parity.py tests/test_acceptance_invariants.py -v
python lab/run_e10_drift_experiment.py --out lab/observed_outputs.md --keep
```

`--keep` retains the mutated worktrees for inspection; the default removes them.

## 4. Success Criteria

- Clean checkout produces zero failures.
- Each of the three primary drift classes produces at least one failing test.
- At least one failing assertion message names the offending symbol rather than a bare `assert set() == set()`.
- The asymmetry case (case 4) is reported with its actual outcome, including a silent pass.

## 5. Guardrails

- Never leave the pinned checkout mutated.
- Do not hand-write pytest output; capture it.
- If a drift class produces no failure, that is a finding to report, not a case to delete.
- Do not quote a timing figure without naming the machine and the run count.
