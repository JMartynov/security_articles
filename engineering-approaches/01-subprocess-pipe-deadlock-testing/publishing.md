# Publishing — Article #E01

## 1. Metadata

| Field | Value |
|:---|:---|
| Article ID | `#E01` |
| Working Title | *Testing Subprocess Pipe Deadlocks: A Pytest Harness for MCP Stdio Transports* |
| Slug | `01-subprocess-pipe-deadlock-testing` |
| Subtitle | *Reproducing a stdio pipe deadlock in pytest with a real subprocess, bounded stderr draining, and deterministic sentinel-framed reads.* |
| Subtitle length | **134 / 255** chars (verified) |
| Tags (Dev.to) | `pytest`, `python`, `testing`, `concurrency` |
| Repo anchor | `JMartynov/mcp-vulnerabilities` |
| Primary Platform | `Substack` |
| Status | `Planned` |

## 2. Platform Targets

- **Medium** — canonical long-form, no pipe tables, converted with `scripts/publish/render_medium.py`.
- **Substack** — subtitle within 255 chars; no tables; no `<a><code>` links; no language-tagged `text` fences.
- **Dev.to** — title <= 128 chars; max 4 lowercase alphanumeric tags.
- **Hacker News / Reddit** — HN title <= 80 chars; Reddit thread links the lab scripts.
- **LinkedIn / X** — one-post summary each; X <= 280 chars.

## 3. Pre-Publication Checklist

- [ ] Subtitle re-counted at **134** chars.
- [ ] No Markdown pipe tables in the Medium/Substack render.
- [ ] No `<a><code>...</code></a>` constructs.
- [ ] No language-tagged `text` fences.
- [ ] Every metric in the article traces to `scenario_report.md` / `lab/observed_outputs.md`.
- [ ] `TransportTimeoutError`, `StdioTransport`, `_SENTINEL` spelled exactly as in code.
- [ ] No first-person anecdote; any scenario framed as hypothetical or cited.
- [ ] Promoted-repo mentions <= 3.

## 4. Step 8 Review Log

| Round | Reviewer | Focus | Outcome |
|:---:|:---|:---|:---|
| — | — | Pending draft | Not started |
