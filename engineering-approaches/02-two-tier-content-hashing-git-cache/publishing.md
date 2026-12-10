# Publishing — Article #E02

## 1. Metadata

| Field | Value |
|:---|:---|
| Article ID | `#E02` |
| Working Title | *Two-Tier Content Hashing: A Git-Stat-Keyed Cache for MCP Passport Validation* |
| Slug | `02-two-tier-content-hashing-git-cache` |
| Subtitle | *Streaming 64KB SHA-256 digests and pruning a two-tier Passport cache keyed on git st_mtime_ns and st_size, avoiding full rehash passes.* |
| Subtitle length | **135 / 255** chars (verified) |
| Tags (Dev.to) | `python`, `hashing`, `performance`, `git` |
| Repo anchor | `JMartynov/mcp-fingerprints` |
| Primary Platform | `Substack` |
| Status | `Planned` |

## 2. Platform Targets

- **Medium** — long-form; `render_medium.py` conversion; no pipe tables.
- **Substack** — subtitle within 255 chars; no tables; no `<a><code>` links; no language-tagged `text` fences.
- **Dev.to** — title <= 128 chars; max 4 lowercase tags.
- **HN / Reddit** — HN title <= 80 chars; Reddit links the lab scripts.
- **LinkedIn / X** — one summary each; X <= 280 chars.

## 3. Pre-Publication Checklist

- [ ] Subtitle re-counted at **135** chars.
- [ ] Every timing labelled `observed` and traced to `lab/observed_outputs.md`.
- [ ] Corpus size reported as measured, not assumed.
- [ ] `PassportCacheEngine` and `PassportSchemaValidator` method names spelled exactly.
- [ ] `SHA256_PATTERN` and `PURL_PATTERN` described as structural guards only.
- [ ] No `<a><code>...</code></a>`; no pipe tables in the Medium/Substack render.
- [ ] Promoted-repo mentions <= 3.

## 4. Step 8 Review Log

| Round | Reviewer | Focus | Outcome |
|:---:|:---|:---|:---|
| — | — | Pending draft | Not started |
