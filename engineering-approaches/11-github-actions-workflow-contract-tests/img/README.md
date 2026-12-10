# Images — E11: Workflow Contract Tests

Planned assets. `.png` for publication, matching `.svg` as the editable source.

## Diagrams

1. `contract-layers.svg` / `.png` — three tiers: text assertions (`_workflow_text`), structure assertions (`_load_workflow`, `_job_steps`), and fixture-level pipeline assertions. Size 1600x900, dark-on-light, labels >= 24 px.
2. `regression-detection-matrix.svg` / `.png` — injected regression vs. failing test module grid, rendered as shaded cells (no exported pipe table).

## Terminal Screenshots

3. `pytest-baseline.png` — clean run of the three modules; capture with 14 pt monospace, dark theme, cropped to the summary line.
4. `pytest-swallowed-error.png` — failing assertion for the `|| true` injection; highlight the workflow/job name in the failure message.
5. `diff-permission-creep.png` — GitHub PR diff view showing the widened `permissions:` block with the failing check visible.

## Specs

- Terminal captures: 2x Retina, no blur, secrets and usernames redacted.
- Alt text documented alongside each file before publishing to Substack.
