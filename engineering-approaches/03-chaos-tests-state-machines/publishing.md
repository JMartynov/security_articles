# Publishing — Article #E03

## 1. Metadata

| Field | Value |
|:---|:---|
| Article ID | `#E03` |
| Working Title | *Chaos Tests as State Machines: Hardening MCP Sync Against Truncated Gzip, Deep JSON-RPC, and Corrupt Checkpoints* |
| Slug | `03-chaos-tests-state-machines` |
| Subtitle | *Five chaos tests for SyncStateManager: truncated gzip, 1,500-deep JSON-RPC, 5-thread lock contention, .corrupt.bak recovery, and broken pipes.* |
| Subtitle length | **142 / 255** chars (verified) |
| Tags (Dev.to) | `python`, `testing`, `resilience`, `json` |
| Repo anchor | `JMartynov/mcp-vulnerabilities` |
| Dev.to title | Must be trimmed to `<= 128` chars at staging time |
| Primary Platform | `Substack` |
| Status | `Planned` |

## 2. Platform Targets

- **Medium** — long-form; `render_medium.py`; no pipe tables.
- **Substack** — subtitle within 255 chars; no tables; no `<a><code>` links; no language-tagged `text` fences.
- **Dev.to** — title trimmed to `<= 128` chars; max 4 lowercase tags.
- **HN / Reddit** — HN title `<= 80` chars; Reddit links the lab scripts.
- **LinkedIn / X** — one summary each; X `<= 280` chars.

## 3. Pre-Publication Checklist

- [ ] Subtitle re-counted at **142** chars.
- [ ] Dev.to title trimmed to `<= 128` chars.
- [ ] Every chaos-test outcome labelled `observed` and traced to `lab/observed_outputs.md`.
- [ ] `SyncStateManager`, `SourceCheckpoint`, `SyncState`, `atomic_save_json` spelled exactly.
- [ ] No claim of universal atomicity without iteration counts.
- [ ] No pipe tables in the Medium/Substack render; no `<a><code>` links.
- [ ] Promoted-repo mentions `<= 3`.

## 4. Step 8 Review Log

| Round | Reviewer | Focus | Outcome |
|:---:|:---|:---|:---|
| — | — | Pending draft | Not started |
