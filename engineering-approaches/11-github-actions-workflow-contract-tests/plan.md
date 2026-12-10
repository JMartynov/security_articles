# Plan — Article E11: Testing GitHub Actions Workflows as Code: Permissions, Step Order, and Swallowed Errors

- **Article ID:** `E11`
- **Track & Directory:** `engineering-approaches/11-github-actions-workflow-contract-tests/`
- **Target Audience:** `P4: DevSecOps / CI-CD Pipeline Architect` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Target Length:** `~2,200 words`
- **Target Platforms:** `Substack` (primary), `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `mcp-vulnerabilities` `1.7.79` -> `tests/test_workflow_contracts.py`, `tests/test_ci_workflows.py`, `.github/workflows/`; `mcp-fingerprints` `1.4.34` -> `tests/test_ci_pipeline.py`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P4: DevSecOps / CI-CD Pipeline Architect`
- **Kind of People & Stack:** Platform and CI engineers who own GitHub Actions across several repositories — `pytest`, `actionlint`, `PyYAML`, scheduled sync jobs, release pipelines, PAT/OIDC dispatch secrets.
- **Working Scenario:** Consider a platform team copying a release workflow between repositories. A `|| true` is appended to a validation step and a `pull-requests: write` scope is added "just in case".
- **Active Task / Goal:** Modify a scheduled cross-repo sync workflow this week without weakening the release gate or silently disabling a downstream job.
- **Current Workflow & Day-to-Day Progress:** `actionlint` proves the YAML parses and reviewers scan the diff by hand; progress stalls on semantic questions the linter cannot answer.
- **Pain Points & Core Blind Spot:** Syntax checks ignore step ordering, permission scope, concurrency groups, job timeouts, and swallowed `|| true` failures — so a green pipeline can mean nothing actually ran.
- **How This Article Resolves It:** Parse every workflow into a Python dict and assert invariants in `pytest`: which events dispatch what, which jobs hold which scopes, where `|| true` may appear, and which step must precede which.
- **Concrete Before -> After:**
  - **Before:** Permission creep and a swallowed validation step reach production CI because review skimmed the diff.
  - **After:** The pull request fails a contract test that names the exact workflow, job, and offending step.

## 1. Core Idea & Value for Readers

Treat workflow YAML as a typed artifact: load it, walk jobs and steps, and assert the contracts your linter cannot express. Any team whose CI is itself production code gets the same payoff — machine-checked intent instead of reviewer vigilance.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "A harmless-looking `|| true` or an extra permission scope in a workflow YAML file can silently weaken your CI pipeline."

- **Framing Check:** Third-person/hypothetical only. Do not invent first-person anecdotes ("I once saw a workflow..."). Any real incident or advisory must be cited with a verified URL at draft time.

## 3. Section-by-Section Outline

1. **Failure mode:** YAML that parses is not YAML that enforces anything.
2. **Why naive fixes fail:** `actionlint`, CODEOWNERS, and review discipline stop at syntax and intent.
3. **Core mechanism:** `_load_workflow` -> dict, then contract assertions on events, permissions, concurrency, timeouts, step order, and `|| true` placement, mirroring `tests/test_workflow_contracts.py`, `tests/test_ci_workflows.py`, and `tests/test_ci_pipeline.py`.
4. **Trade-offs and edge cases:** coupled tests, refactor churn, reusable workflows, `workflow_call` inputs, and keeping assertions readable.
5. **Takeaways:** five contract tests to add first, and where they belong.

## 4. Multi-Platform Formatting Pre-Check

- **Substack (primary):** subtitle `<= 255` chars; no Markdown pipe tables (use bullet lists or bold-label lines); no `<a><code>...</code></a>` links; no `language-text` fenced blocks — tag every fence (`yaml`, `python`, `bash`).
- **Medium:** no pipe tables, no nested lists; convert through `scripts/publish/render_medium.py`.
- **Dev.to:** title `<= 128` chars; max 4 lowercase alphanumeric tags.
- **HN / Reddit:** HN title `<= 80` chars; Reddit accepts fenced code — keep fences tagged.
- **LinkedIn / X:** LinkedIn `<= 3,000` chars; X `<= 280` chars per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference

- **Promoted repos (max 3 mentions each):** `JMartynov/mcp-fingerprints`, `JMartynov/mcp-vulnerabilities`
- **External:** GitHub Actions workflow syntax (`on`, `permissions`, `concurrency`, `workflow_call`), GitHub OIDC documentation, `actionlint`.

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `technical_background.md` — Verified workflow-contract anchors and symbols.
- `scenario_report.md` — Planned reproduction scenario and expected metrics.
- `lab/` — Reproduction commands and script plan.
- `img/` — Diagram and screenshot specifications (`.png` + `.svg`).
- `publishing.md` — Substack metadata, checklist, and review log.
