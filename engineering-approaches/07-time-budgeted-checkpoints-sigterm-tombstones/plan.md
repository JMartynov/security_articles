# Plan — Article #E07: Surviving CI Timeouts with Time-Budgeted Checkpoints, `SIGTERM` Handlers, and Tombstones

- **Article ID:** `#E07`
- **Track & Directory:** `engineering-approaches/07-time-budgeted-checkpoints-sigterm-tombstones/`
- **Target Audience:** `P4: DevSecOps / CI-CD Pipeline Architect` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Target Length:** `~1,900 words`
- **Target Platforms:** `Substack` (primary), `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `JMartynov/mcp-fingerprints` — `src/mcp_fingerprints/sync/checkpoint_mixin.py` (`CheckpointSyncMixin`, `_sync_attr`), `src/mcp_fingerprints/synchronizer.py` (`PassportSynchronizer`)
- **Score:** `34/40` · **Category:** Architecture & Data Engineering

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P4: DevSecOps / CI-CD Pipeline Architect`
- **Kind of People & Stack:** Build/release engineers and platform SREs who own scheduled GitHub Actions jobs, cron-driven data refreshes, and long-running sync workers. Their stack is Python workers, `mkstemp`/`os.replace` file discipline, GitHub Actions `timeout-minutes`, and OS signal semantics.
- **Working Scenario:** A nightly job walks an upstream HTTP API and refreshes a local catalog. The upstream is slow, the runner is capped at a hard timeout, and every kill restarts the job from item zero. On mornings when the run is cut short, the catalog is left in an indeterminate half-updated state and nobody can tell whether an upstream record genuinely disappeared or the run simply never reached it.
- **Active Task / Goal:** Make the sync pipeline resumable within a declared time budget, flush state safely when the orchestrator sends `SIGTERM`, exit with a status that does not turn a partial run into a fake failure — and stop conflating "we did not see it" with "it no longer exists."
- **Current Workflow & Pain Points:** The naive pipeline loops over pages, mutates state in memory, and writes only at the end. A `SIGTERM` at minute 14 of a 15-minute cap discards all progress; `try/finally` cleanup writes a truncated file; a 404 on a single package is handled by `del records[name]`, which silently erases audit history and makes the deletion indistinguishable from a transient fetch failure.
- **How This Article Resolves It:** A mixin layer (`CheckpointSyncMixin`) that owns three concerns orthogonally to the sync logic: (1) a monotonic time budget checked at stage boundaries via `_check_budget`, (2) signal handlers (`_handle_signal`) that atomically flush cursor + completed-stage state on `SIGINT`/`SIGTERM` and exit `0`, and (3) tombstones written into the record (`is_archived`/`is_unpublished`) instead of hard deletes, so 404/410 upstream responses become durable, queryable facts.
- **Concrete Before → After:**
  - **Before:** 15-minute CI cap → job killed at ~92% progress → all page cursors lost → next run re-fetches from page 1 → no record of which upstream items vanished.
  - **After:** Job killed at ~92% progress → handler flushes cursor + completed-stage set via `mkstemp` + `os.replace` → job exits `0` → next run resumes at the saved cursor → 404/410 items are tombstoned with a timestamp instead of deleted.

---

## 1. Core Idea & Value for Readers

Long-running data pipelines are usually written as if they will always run to completion. In CI they will not: every scheduler has a timeout, every orchestrator has a `SIGTERM`. This article treats "the process will be killed" as a first-class design input — a monotonic budget the pipeline measures itself against, a signal handler that turns a kill into a clean checkpoint flush, and tombstone records that keep deletions auditable. The transferable pattern applies to any idempotent crawler, catalog refresh, or ETL job, not just MCP fingerprinting.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Consider a platform team whose nightly catalog refresh is capped at fifteen minutes by CI policy. The job normally finishes in eleven. One Tuesday the upstream API slows down, the run reaches minute fifteen at roughly 92% completion, and the orchestrator sends `SIGTERM`. The process dies mid-loop, the in-memory cursor dies with it, and the next morning's run begins again at page one — still capped at fifteen minutes, still never reaching the tail of the catalog. Three weeks later the team discovers that eleven upstream packages were removed months ago and the catalog still advertises them, because a deletion and a fetch that never happened look identical in the database."

- **Framing Check:** Hypothetical framing only. No first-person anecdote, no invented incident report, no fabricated metrics. Numeric claims in the final article must come from the `lab/` reproduction or be labelled as illustrative. Any real published incident cited must carry a verified URL.

## 3. Section-by-Section Outline

1. **The failure mode: orchestration kills are scheduled, not exceptional**
   - Fixed CI timeouts, `timeout-minutes`, lambda/container ceilings, deploy-time `SIGTERM`.
   - Why `try/finally` is not enough: a truncated write is worse than no write.
   - Why hard deletes destroy the ability to distinguish "gone" from "not seen."
2. **Why naive fixes fail**
   - Persisting on every item: write amplification, and a partial file after kill.
   - Catching `KeyboardInterrupt`: does not cover `SIGTERM` in CI.
   - Restarting from zero: the budget is fixed, so progress never accrues past the cap.
   - Deleting on 404: conflates upstream truth with observation failure.
3. **The mechanism, in three orthogonal layers**
   - **Layer A — budget:** `_check_budget` compares elapsed monotonic time against a declared ceiling and is consulted at stage boundaries inside `run_sync_pipeline`; the budget is a property of the run, not of any individual HTTP call.
   - **Layer B — signals:** `_handle_signal` is registered for `SIGINT` and `SIGTERM`, sets a stop flag so the main loop unwinds cooperatively, calls `_save_checkpoint`, and exits `0`.
   - **Layer C — durable state:** `_save_checkpoint` writes through `mkstemp` + `os.replace` so a kill mid-write leaves either the old file or the new one, never a hybrid; `_load_checkpoint` restores cursor and completed-stage set on the next run; `_clear_checkpoint` runs only after a fully successful pass; `_mark_stage_completed` / `_is_stage_completed` make stage resumption granular rather than all-or-nothing.
   - **Tombstones:** 404/410 responses set `is_archived`/`is_unpublished` on the existing record rather than removing it, with the observation timestamp retained.
   - How `PassportSynchronizer` supplies the surrounding context: `__init__` wiring, `_get_github_headers` for auth/conditional requests, `_fetch_github_api_with_retry` for transport resilience, `main` as the entry point that installs the mixin's handlers.
4. **Trade-offs, edge cases, and verification**
   - Exit `0` on a budget stop is a policy decision — explain the alternative (distinct exit code + `continue-on-error`) so readers can choose deliberately.
   - Checkpoint file is small by design; it stores a cursor and a stage set, never the payloads.
   - Async-signal-safety: real work happens in the cooperative flag path, not inside the handler.
   - Two concurrent runners sharing one checkpoint path — last writer wins; explain the lock or per-run path you would add.
   - The `lab/` scenario kills the process at a scripted percentage and asserts resumption and tombstone durability.
5. **Takeaways / Monday-morning checklist**
   - Declare a budget below the orchestrator's ceiling, with headroom for the flush.
   - Install `SIGINT` + `SIGTERM` handlers; flush state; exit deterministically.
   - Write state atomically (`mkstemp` + `os.replace`) and keep it tiny.
   - Track completed stages, not just a page cursor.
   - Never hard-delete on 404/410 — tombstone and timestamp.

## 4. Multi-Platform Formatting Pre-Check

- **Substack (`substack-publish`):** subtitle `<= 255` chars (draft is 140). No Markdown pipe tables — convert the before/after and budget-vs-progress figures to bullet lists or an image. No `<a><code>...</code></a>` links. Fenced code blocks are fine.
- **Medium (`medium-publish`):** no pipe tables, no nested `<ul>`/`<ol>`, no `<pre><code>` assumptions; run `render_medium.py` and check the generated manifest before staging.
- **Dev.to (`devto-publish`):** title `<= 128` chars (draft working title is over the limit — the Dev.to title must be shortened to e.g. `Surviving CI Timeouts with Time Budgets and SIGTERM Checkpoints`); max 4 tags, lowercase alphanumeric (`python`, `devops`, `cicd`, `architecture`).
- **HN / Reddit (`hn-reddit-publish`):** HN title `<= 80` chars — e.g. `Time-budgeted checkpoints and SIGTERM handlers for resumable sync jobs` (72). Reddit accepts GFM tables and fenced code as-is.
- **Social (`social-publish`):** LinkedIn `<= 3,000` chars; X `<= 280` chars per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference

- **Source / Promoted Repos (<= 3 mentions max):** `JMartynov/mcp-fingerprints`, `JMartynov/mcp-vulnerabilities`.
- **External References / Standards:** POSIX signal semantics (`signal(7)`), `os.replace` atomic-rename guarantee, `tempfile.mkstemp`, `time.monotonic`, GitHub Actions `timeout-minutes` and `jobs.<id>.steps[*].continue-on-error`, Python `signal.signal` restricted-to-main-thread caveat, HTTP `404`/`410` semantics (RFC 9110 §15.5.4–15.5.5).

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `technical_background.md` — Verified symbol dossier from `mcp-fingerprints`.
- `scenario_report.md` — Reproducible kill-at-N% harness and metrics to capture.
- `lab/` — Runnable reproduction scripts and `observed_outputs.md`.
- `img/` — Signal-flush sequence diagram, checkpoint-file state diagram, budget-vs-progress chart.
- `publishing.md` — Substack metadata, pre-publication checklist, and review log.
