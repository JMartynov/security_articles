# Plan — Article #E10: Using AST Tests to Fail CI Whenever CLI Flags, Subcommands, or Exit Codes Drift from Docs

- **Article ID:** `#E10` (Engineering Approaches Track)
- **Track & Directory:** `engineering-approaches/10-ast-cli-documentation-parity-gates/`
- **Target Audience:** `P4: DevSecOps / CI-CD Pipeline Architect` *(Secondary: `P8: Open-Source MCP Server Maintainer`)*
- **Target Length:** `~1,900 words`
- **Target Platforms:** `Substack` (primary), then `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `JMartynov/mcp-vulnerabilities` — `tests/test_documentation_parity.py`, `tests/test_acceptance_invariants.py`
- **Composite Score:** `33 / 40` (Transferable / Novel / Hard-won / Reader-payoff)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P4: DevSecOps / CI-CD Pipeline Architect`
- **Kind of People & Stack:** Pipeline architects maintaining a Python CLI distributed to other teams — `argparse` or `click` parsers, pytest in GitHub Actions, a `README.md` with usage blocks, a `docs/SPECIFICATION.md` treated as a contract, and downstream automation that shells out to the tool and parses its exit codes.
- **Working Scenario:** Consider a platform team that ships a security CLI used by twelve downstream pipelines. A flag is renamed in one release. The `README.md` still documents the old spelling, `docs/SPECIFICATION.md` still promises the old exit codes, and the breakage surfaces three weeks later as a red pipeline in a team that has never spoken to the CLI maintainers. Nobody wrote the wrong doc maliciously; the doc simply stopped being maintained alongside the parser.
- **Active Task / Goal:** Make documentation drift a build failure at the moment the parser changes, not an incident three weeks later — without asking maintainers to run a documentation generator or hand-edit a manifest.
- **Current Workflow & Pain Points:** The usual answers are a docs linter (checks prose, not parity), a `--help` snapshot test (drifts silently and is regenerated without review), or a hand-maintained list of flags to check (rots, and misses subcommands added later).
- **How This Article Resolves It:** Parse the CLI source with Python's `ast` module inside pytest, extract the real subcommands, flags, exit codes, and environment variables from the parser construction, then assert that each extracted item is present in the documentation files — so the parser is the source of truth and the test fails on any mismatch.
- **Concrete Before → After:**
  - **Before:** a renamed flag ships; docs keep the old name; a downstream pipeline breaks three weeks later; the postmortem action item is "remember to update the README."
  - **After:** the rename commit fails CI with a message naming the missing flag and the file that should document it; the fix ships in the same pull request as the change.

---

## 1. Core Idea & Value for Readers

Documentation parity is a structural property, not a writing habit. If a parser's subcommands, flags, exit codes, and environment variables can be extracted programmatically from source with the standard library's `ast` module, then the same extraction can be asserted against the documentation in a test. The transferable pattern is using the code as the single source of truth and turning every documented-behaviour file into a checked artefact. It applies to any CLI in any language with an AST-accessible parser, and to any documentation that automates against a public interface.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Imagine a platform team that renames one flag. The README keeps the old spelling, the specification keeps the old exit codes, and the breakage lands three weeks later in a pipeline owned by a team they have never met."

- **Framing Check:** Explicitly hypothetical. No invented first-person count, no fabricated incident, no claim of authorship experience. Any concrete number in the final draft must come from a diff or CI run reproduced in `scenario_report.md`, or carry an `as of 2026-12-10` qualifier.

## 3. Section-by-Section Outline

1. **The drift problem** — why documentation diverges from a parser, and why the divergence is invisible until a consumer breaks.
2. **Why the obvious fixes fail** — prose linters do not know what the parser declares; `--help` snapshots are regenerated without review; hand-maintained flag lists rot.
3. **Extracting the truth with `ast`** — walking the module that builds the parser, collecting subcommands, option strings, exit-code returns, and environment-variable reads, and normalising them into comparable sets.
4. **Asserting parity across two documents** — one test per invariant, per file; naming the missing symbol in the failure message so the fix is obvious.
5. **Acceptance invariants as a second gate** — subcommand help, version output, JSON schema compliance, exit-code guarantees, and config discovery checked as behaviour rather than as text.
6. **Trade-offs and taxonomy** — what `ast` cannot see (dynamic parser construction, decorator-injected options, runtime-registered subcommands), and how to fail loudly rather than silently skip.
7. **Takeaways / Monday-morning checklist** — extract, normalise, assert per invariant, name the offender in the message, and treat a skip as a failure.

## 4. Multi-Platform Formatting Pre-Check

- **Substack (`substack-publish`, primary):** Subtitle at or under 255 chars — drafted at `135`. No pipe tables. No `<a><code>...</code></a>`. Code fences only for the `ast` extraction snippet and the pytest assertion.
- **Medium (`medium-publish`):** No pipe tables, no nested `<ul>`/`<ol>`, no `<pre><code>` assumptions without `render_medium.py` conversion. The four-parity-test list must be prose or long bullets, never a tight short-`<li>` block.
- **Dev.to (`devto-publish`):** Title at or under 128 chars — current draft is 89. Tags `^[a-z0-9]+$`, max 4: `python`, `testing`, `devops`, `cicd`.
- **HN / Reddit (`hn-reddit-publish`):** HN title at or under 80 chars — the 89-char article title needs an HN variant; Reddit supports GFM tables but the body should still avoid them for consistency.
- **Social (`social-publish`):** LinkedIn at or under 3,000 chars; X at or under 280 chars per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference

- **Source Repo (`<= 3` mentions max):** `JMartynov/mcp-vulnerabilities`
- **External References:** Python `ast` module documentation, pytest documentation, JSON Schema (for the output-schema invariant), the CLI's own `docs/SPECIFICATION.md`

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `technical_background.md` — Verified anchors in both test modules, plus unresolved implementation questions.
- `scenario_report.md` — Reproducible drift scenario and expected CI output.
- `lab/README.md` — Reproduction commands and script plan.
- `lab/` — Drift harness and `observed_outputs.md` (to be populated).
- `img/` — Diagram and screenshot specs (`F1`–`F3`).
- `publishing.md` — Substack metadata, frontmatter contract, and review log.
