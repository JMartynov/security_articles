# Plan — Article #E03: Chaos Tests as State Machines: Hardening MCP Sync Against Truncated Gzip, Deep JSON-RPC, and Corrupt Checkpoints

- **Article ID:** `#E03`
- **Track & Directory:** `engineering-approaches/03-chaos-tests-state-machines/`
- **Target Audience:** `P1` — Tool, SDK & framework builders *(Secondary: `P9` — Security architects & governance)*
- **Target Length:** `~2,000 words`
- **Target Platforms:** `Medium`, `Substack`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `mcp-vulnerabilities` — `src/mcp_vulnerabilities/state.py`, `tests/test_acceptance_chaos_hardening.py`
- **Approved Score:** `36 / 40`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1` — Builders of MCP sync engines and long-running scanners that must resume after crashes.
- **Kind of People & Stack:** Python maintainers persisting checkpoints as JSON, parsing gzip feeds, handling JSON-RPC batches, and running concurrent worker threads.
- **Working Scenario:** A nightly sync job resumes from a checkpoint. A killed process leaves a half-written JSON file; the next run crashes on load, or worse, silently resumes from a stale offset.
- **Active Task / Goal:** Model the sync as an explicit state machine whose transitions are atomic on disk and provably recoverable under adversarial input.
- **Current Workflow & Pain Points:** `json.dump` straight onto the live path; no `.corrupt.bak` fallback; unbounded recursion on deeply nested JSON-RPC; shared mutable state across worker threads.
- **How This Article Resolves It:** `SyncStateManager` (`load`, `get_checkpoint`, `update_checkpoint`, `save`) built on `SyncState` and `SourceCheckpoint`, persisted through `atomic_save_json`, with five chaos tests in `tests/test_acceptance_chaos_hardening.py` pinning truncated gzip, 1,500-deep JSON-RPC, 5-thread lock contention, `.corrupt.bak` recovery, and broken pipes.
- **Concrete Before → After:**
  - **Before:** A crash mid-write leaves an unreadable checkpoint and the next run restarts from zero — or resumes from a lie.
  - **After:** Writes are atomic, corruption is quarantined to `.corrupt.bak`, and the state machine either resumes at a known-good checkpoint or fails closed.

---

## 1. Core Idea & Value for Readers

Crash safety is a state-machine property, not a `try/except`. If every persisted transition is atomic and every corrupted artefact is quarantined rather than trusted, then chaos tests stop being flaky and start being contract tests for your resume logic.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Consider a sync service that resumes from a JSON checkpoint. One `SIGKILL` lands mid-`write()`, and the next boot either refuses to start or, worse, trusts a truncated file and skips a thousand sources."

- **Framing Check:** Hypothetical service; no invented incident. The truncation hazard is a documented property of non-atomic writes.

## 3. Section-by-Section Outline

1. **The failure mode** — non-atomic checkpoint writes and why a partial JSON file is indistinguishable from a valid one at a glance.
2. **Why naive fixes fail** — `json.dump` plus rename without fsync; catching `JSONDecodeError` and continuing with defaults; per-thread locks that do not cover the composite transition.
3. **The state machine** — `SyncState` and `SourceCheckpoint` as explicit records; `SyncStateManager.load`/`get_checkpoint`/`update_checkpoint`/`save`; `atomic_save_json` (temp file + `fsync` + `os.replace`); `.corrupt.bak` quarantine on failed load.
4. **The five chaos tests** — truncated gzip, 1,500-deep JSON-RPC, 5-thread lock contention, `.corrupt.bak` recovery, and broken pipes, each mapped to the invariant it protects.
5. **Monday-morning checklist** — atomic writes, quarantine not delete, bound recursion depth, guard composite transitions, and fail closed on ambiguous state.

## 4. Multi-Platform Formatting Pre-Check

- **Medium (`medium-publish`):** No pipe tables; no nested lists; `render_medium.py` conversion.
- **Substack (`substack-publish`):** Subtitle `<= 255` chars (verified: **142**); no tables; no `<a><code>...</code></a>` links; no language-tagged `text` fences.
- **Dev.to (`devto-publish`):** Title must be shortened to `<= 128` chars at staging time; tags `python`, `testing`, `resilience`, `json`.
- **HN / Reddit (`hn-reddit-publish`):** HN title `<= 80` chars; GFM tables allowed on Reddit.
- **Social (`social-publish`):** LinkedIn `<= 3,000`; X `<= 280` per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference

- **Source / Promoted Repos (<= 3 mentions):** `JMartynov/mcp-vulnerabilities`.
- **External References / Standards:** POSIX `rename(2)` atomicity, `fsync` durability, JSON-RPC 2.0 batch semantics, RFC 1952 (gzip), Python `json` recursion limits.

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `technical_background.md` — Verified dossier of state symbols and chaos tests.
- `scenario_report.md` — Crash-injection lab plan and commands.
- `lab/` — Fault-injection scripts and `observed_outputs.md`.
- `img/` — State-machine and atomic-write diagrams (`.png` + `.svg`).
- `publishing.md` — Platform metadata and review log.
