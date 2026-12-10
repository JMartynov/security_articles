# Technical Background — E11: GitHub Actions Workflow Contract Tests

All symbols below are verified anchors `as of 2026-12-10`. Counts are derived solely from the enumerated symbol lists and must be re-verified against the tagged releases before drafting.

## 1. Package Versions

- `mcp-vulnerabilities==1.7.79` — workflow contract tests and CI workflow tests.
- `mcp-fingerprints==1.4.34` — CI pipeline / passport validation tests.

## 2. `mcp-vulnerabilities` `1.7.79` — `tests/test_workflow_contracts.py`

Helpers and fixtures:

- `REPO_ROOT`, `WORKFLOW_DIR` — resolve the repository root and `.github/workflows/` from the test location.
- `_load_workflow(name)` — load a workflow file as a Python mapping.
- `_workflow_text(name)` — raw text access, used for substring-level assertions.
- `_events(workflow)` — normalize the `on:` block into a comparable form.

Contract tests (9 `as of 2026-12-10`), each named for the invariant it encodes:

- `test_cross_repo_sync_schedule_staggered_to_0500_utc` — cron offset between sync schedules.
- `test_cross_repo_sync_dispatch_payload_contract` — `repository_dispatch` payload shape.
- `test_release_assets_and_ref_dispatches` — release asset list and ref used for dispatch.
- `test_sync_workflows_do_not_dispatch_downstream` — no transitive dispatch chains.
- `test_sync_workflows_use_automation_branch_and_pr` — automation branch plus PR flow.
- `test_sync_workflows_carry_canonical_trailers` — commit trailer convention.
- `test_sync_workflows_use_repo_dispatch_pat_or_github_token` — token selection.
- `test_cross_repo_sync_exports_osv_bucket_before_pr` — ordering of export step vs PR step.
- `test_downstream_triggered_workflows_have_valid_triggers_and_permissions` — trigger/permission sanity for downstream workflows.

## 3. `mcp-vulnerabilities` `1.7.79` — `tests/test_ci_workflows.py`

Constants and helpers:

- `UPDATED_WORKFLOW_TIMEOUTS` — expected `timeout-minutes` per workflow/job.
- `RELEASE_PIPELINE_DISPATCHES` — expected dispatch edges into the release pipeline.
- `BASE_PASSPORTS` — passport fixtures used by the pipeline assertions.
- `_workflow_paths()`, `_job_steps()`, `_step_by_name()`, `_first_else_block()` — traversal primitives for jobs, steps, and conditional fallbacks.

Tests (7 `as of 2026-12-10`):

- `test_workflow_directory_contains_workflows`
- `test_workflow_is_valid_yaml_dict`
- `test_updated_workflow_jobs_define_timeouts`
- `test_sync_workflows_use_distinct_concurrency_groups`
- `test_sync_workflows_dispatch_release_pipeline`
- `test_daily_sync_else_branch_does_not_duplicate_builders`
- `test_daily_web_audit_concurrency_is_cancel_in_progress`

## 4. `mcp-fingerprints` `1.4.34` — `tests/test_ci_pipeline.py`

- `mock_passports_dir` — fixture providing a temporary passports directory.
- `test_validate_passports_valid`
- `test_validate_passports_missing_field`
- `test_validate_passports_bad_tool`
- `test_daily_sync_drift_detection_step` — asserts the drift-detection step exists in the daily sync workflow.

## 5. Why These Anchors Matter

- They demonstrate the full pattern: text-level assertions (`_workflow_text`), structure-level assertions (`_load_workflow`, `_job_steps`), and fixture-level assertions for pipeline steps.
- `|| true` detection is **not** confirmed to be implemented by `_workflow_text`; verify the exact implementation before claiming it.

## 6. Gaps to Verify Before Drafting

- Exact values in `UPDATED_WORKFLOW_TIMEOUTS` and `RELEASE_PIPELINE_DISPATCHES`.
- Whether reusable (`workflow_call`) workflows are covered by any of these tests.
- The precise `|| true` / error-swallowing assertion mechanism, if one exists beyond `_workflow_text`.
- Current CI wall-clock runtime of the three test modules (`as of 2026-12-10`).
