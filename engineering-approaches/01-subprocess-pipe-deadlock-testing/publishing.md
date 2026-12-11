# Publishing — Article #E01

## 1. Metadata

| Field | Value |
|:---|:---|
| Article ID | `#E01` |
| Title | *Testing Python Streaming Subprocesses Against 256KB Pipe Deadlocks, 10MB Lines, and Broken Pipes* |
| Slug | `01-subprocess-pipe-deadlock-testing` |
| Subtitle | *Reproducing a stdio pipe deadlock in pytest with a real subprocess, bounded stderr draining, and deterministic teardown.* |
| Subtitle length | **121 / 255** chars (verified) |
| Tags (Dev.to) | `pytest`, `python`, `testing`, `concurrency` |
| Tags (Substack) | `python`, `Software Engineering`, `Concurrency`, `testing`, `DevOps` |
| Repo anchor | `JMartynov/mcp-vulnerabilities` + `JMartynov/mcp-fingerprints` |
| Primary Platform | `Substack` |
| Substack Post ID | `228861287` |
| Substack Draft URL | `https://imartynov.substack.com/publish/post/228861287` |
| Substack Dashboard URL | `https://imartynov.substack.com/publish/posts/detail/228861287/share-center` |
| Published URL | `https://imartynov.substack.com/p/testing-python-streaming-subprocesses` |
| Share URL | `https://imartynov.substack.com/p/testing-python-streaming-subprocesses?r=4rg7k6&utm_campaign=post&utm_medium=web&showWelcomeOnShare=true` |
| Published At | `2026-12-11 12:50` (local) |
| Status | `Published (Substack)` |

## 2. Image Alt Text

- `img/deadlock-topology.png` — *Diagram of a parent test harness blocked on stdout.readline while the child subprocess blocks on stderr.write because the OS stderr pipe buffer is full.*
- `img/drain-threads.png` — *Architecture diagram showing concurrent _drain_stdout and _drain_stderr daemon threads, _stdout_queue with timeout auto-stop, a 10MB single-line cap, BrokenPipeError loop exit, and a 100-line stderr ring buffer.*
- `img/pytest-two-tier.png` — *Three-tier pytest matrix showing Tier 1 fault injection (0.05s), Tier 2 live kernel pipes (0.49s flood and 0.13s thread reuse), and Tier 3 EOF and timeout chaos (0.35s to 1.02s).*
- `img/terminal-before-after.png` — *Terminal capture showing single-threaded DEADLOCK_TIMEOUT at 2.0048s vs dual-thread pass in 0.0887s, plus 13 passed in mcp-vulnerabilities and 1 passed in mcp-fingerprints.*

## 3. Platform Targets

- **Substack** — **Published** (`2026-12-11 12:50`) at `https://imartynov.substack.com/p/testing-python-streaming-subprocesses` (Post ID `228861287`, 5 tags: `python`, `Software Engineering`, `Concurrency`, `testing`, `DevOps`; 4 PNG diagrams uploaded to `substackcdn.com`; staged via Chrome draft workflow and sent via Substack Publish dialog).
- **Medium** — canonical long-form, no pipe tables, converted with `scripts/publish/render_medium.py`.
- **Dev.to** — title <= 128 chars; max 4 lowercase alphanumeric tags.
- **Hacker News / Reddit** — HN title <= 80 chars; Reddit native text post drafted in [`reddit.md`](reddit.md) and staged as a **Draft** in `r/Python` (Flair: `Discussion`, Draft URL: `https://www.reddit.com/r/Python/submit/?draft=49051e1a-f583-11f1-af39-baeee5dcab0f`, not submitted).
- **LinkedIn / X** — one-post summary each; X <= 280 chars.

## 4. Pre-Publication Checklist

- [x] Subtitle re-counted at **121 / 255** chars.
- [x] No Markdown pipe tables in `article.md` / Substack render.
- [x] No `<a><code>...</code></a>` constructs.
- [x] No language-tagged `text` fences.
- [x] Every metric in `article.md` traces to `scenario_report.md` and `lab/observed_outputs.md`.
- [x] `TransportTimeoutError`, `StdioTransport`, `_SENTINEL`, `McpStdioProber`, `McpStdioProxy` spelled exactly as in code.
- [x] No fabricated first-person anecdote; third-person hypothetical framing used.
- [x] Top origin note and extended bottom invitation footer present (per `AGENT.md` §2 & §4).
- [x] Promoted-repo mentions <= 3 (`JMartynov/mcp-vulnerabilities` and `JMartynov/mcp-fingerprints`).

## 5. Step 8 Review Log

| Round | Reviewer | Focus | Outcome |
|:---:|:---|:---|:---|
| 1 | Gemini (`Auto` + 4 PNGs) | Prose, 4 attached PNGs, Substack constraints | `CHANGES_REQUIRED` (align Tier 2/3 prose with `pytest-two-tier.png`; tighten Opening/Section 1) |
| 2 | Gemini (`Auto`) | Verify Tier 2/3 alignment & Opening rewrite | `VERDICT: APPROVED` |
| 1 (Reddit) | Gemini (`Auto` + 4 refreshed PNGs) | `reddit.md` + 4 PNGs, anti-ban tone, isolated repro & source links | `VERDICT: APPROVED` (2 non-blocking polishes applied) |
