# Plan — Article #E01: Testing Subprocess Pipe Deadlocks: A Pytest Harness for MCP Stdio Transports

- **Article ID:** `#E01`
- **Track & Directory:** `engineering-approaches/01-subprocess-pipe-deadlock-testing/`
- **Target Audience:** `P1` — Tool, SDK & framework builders *(Secondary: `P4` — CI/CD & DevSecOps automation)*
- **Target Length:** `~2,000 words`
- **Target Platforms:** `Medium`, `Substack`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `mcp-vulnerabilities` — `src/mcp_vulnerabilities/probe/transport.py`, `tests/test_acceptance_transport_deadlock.py`
- **Approved Score:** `37 / 40`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1` — Tool, SDK & framework builders who maintain MCP clients, runtimes, and CI harnesses.
- **Kind of People & Stack:** Python and TypeScript maintainers who subclass `BaseTransport`, spawn child processes with `subprocess`, read stdout/stderr over OS pipes, and gate pull requests on pytest in CI.
- **Working Scenario:** A platform team ships an MCP probe CLI. Their CI job hangs indefinitely on one runner and passes on another; the difference is a chatty server that writes megabytes to stderr before responding on stdout.
- **Active Task / Goal:** Prove, in a deterministic test, that the transport drains stderr and stdout concurrently so a full pipe buffer can never block the read loop.
- **Current Workflow & Pain Points:** The team mocks the subprocess, so the regression only appears in production. A naive `communicate()` call serialises the streams and deadlocks once the pipe buffer fills.
- **How This Article Resolves It:** A two-tier harness — a fast mocked-deadlock case plus a live, unmocked subprocess test (`test_live_stdio_unmocked_stderr_flood_deadlock`) that floods stderr while asserting sentinel-framed reads still complete within a bounded timeout.
- **Concrete Before → After:**
  - **Before:** CI hangs at 90% for many minutes, or a production probe stalls until the runner is killed.
  - **After:** A fast pytest case reproduces the deadlock deterministically, and the threaded drain design keeps stdout reads flowing under an adversarial stderr flood.

---

## 1. Core Idea & Value for Readers

OS pipe buffers are finite. Any MCP stdio transport that reads stdout and stderr on one thread will deadlock the moment the child fills the buffer you are not draining. The transferable pattern is to formalise that race — mock it cheaply, then prove the fix with a real subprocess, a sentinel frame delimiter, and a hard timeout.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Consider a platform team whose MCP probe passes locally and hangs in CI. The server is fine; the harness reads stdout while stderr fills the pipe buffer, and the process waits forever on a write nobody is draining."

- **Framing Check:** Hypothetical team, no first-person anecdote. The failure mode is a documented OS-level property (blocking writes on full pipes), not an invented incident.

## 3. Section-by-Section Outline

1. **The failure mode** — why `Popen` plus a single `communicate()` call deadlocks under an stderr flood, and why mocks cannot catch it.
2. **Why naive fixes fail** — `stderr=subprocess.DEVNULL`, unbounded buffering, and read-order guesses each move the problem rather than remove it.
3. **The two-tier harness** — `MOCK_STDIO_DEADLOCK_CODE` for a fast deterministic case; `test_live_stdio_unmocked_stderr_flood_deadlock` for the real subprocess; `_SENTINEL` framing; `StdioTransport.start`/`stop`/`send`/`receive` with `_drain_stderr` and `_drain_stdout` threads and a bounded `last_stderr_lines` ring buffer.
4. **Trade-offs and verification** — thread lifecycle on `stop`, `TransportError`/`TransportTimeoutError` semantics, platform pipe behaviour, and why `HttpSseTransport` sidesteps the class of bug.
5. **Monday-morning checklist** — add a live flood test, bound the stderr ring buffer, assert sentinel-delimited frames, and fail fast on `TransportTimeoutError`.

## 4. Multi-Platform Formatting Pre-Check

- **Medium (`medium-publish`):** No Markdown pipe tables; no nested `<ul>`/`<ol>`; no `<pre><code>` assumptions without `render_medium.py` conversion; avoid `>=` and short `<li>` traps.
- **Substack (`substack-publish`):** Subtitle `<= 255` chars (verified: **134**); no Markdown pipe tables; no `<a><code>...</code></a>` links; no language-tagged `text` fences — use plain fences or inline code.
- **Dev.to (`devto-publish`):** Title `<= 128` chars; max 4 lowercase alphanumeric tags (`pytest`, `python`, `testing`, `concurrency`).
- **HN / Reddit (`hn-reddit-publish`):** HN title `<= 80` chars; Reddit supports GFM tables and fenced code.
- **Social (`social-publish`):** LinkedIn `<= 3,000` chars; X `<= 280` chars per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference

- **Source / Promoted Repos (<= 3 mentions):** `JMartynov/mcp-vulnerabilities` (transport + acceptance test).
- **External References / Standards:** Python `subprocess` documentation on blocking pipe reads; POSIX `PIPE_BUF` semantics; `pytest-timeout`; MCP stdio transport (JSON-RPC 2.0 over newline-delimited stdio).

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `technical_background.md` — Verified dossier of transport symbols and test anchors.
- `scenario_report.md` — Reproducible lab setup, commands, and planned metrics.
- `lab/` — Runnable reproduction scripts and `observed_outputs.md`.
- `img/` — Diagrams and terminal captures (`.png` + `.svg`).
- `publishing.md` — Platform metadata, submission tracker, and Step 8 review log.
