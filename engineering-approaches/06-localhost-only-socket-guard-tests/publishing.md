# Publishing — Article #E06

- **Article ID:** `#E06`
- **Track & Directory:** `engineering-approaches/06-localhost-only-socket-guard-tests/`
- **Primary Platform:** `Substack`
- **Status:** `Planned`
- **Secondary Platforms:** Medium, Dev.to, Hacker News / Reddit, LinkedIn / X

---

## Draft Title

> **Stopping Accidental Network Calls in Unit Tests with a Localhost-Only Socket Guard**

- Length: 81 chars (`<= 128` for Dev.to — ok).
- HN variant (`<= 80` chars): `A Localhost-Only Socket Guard for Hermetic Unit Tests` (53 chars).

## Substack Subtitle (verified `<= 255` chars)

> **Enforcing hermetic, fast offline unit tests with an autouse pytest fixture that blocks non-localhost socket.connect calls by default.**

- Length: **133 characters** (verified).
- Contains no pipe `|` characters, no `<a><code>` wrapper, and no `language-text` fence.

---

## Substack Pre-Publication Checklist

- [ ] Subtitle is `<= 255` chars — re-count after any copy edit.
- [ ] **No Markdown pipe tables** anywhere in the body — the before/after comparison is prose bullets or a fenced block.
- [ ] **No `<a><code>…</code></a>`** link-wrapped code spans.
- [ ] **No `language-text` fenced blocks** — every fence carries `python`, `bash`, or is left untagged.
- [ ] No nested `<ul>`/`<ol>`.
- [ ] Every IP address used to demonstrate a blocked connection is drawn from RFC 5737 documentation-reserved space (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`) and labelled as such.
- [ ] The allowlist contents, exception class, and marker name are quoted from `tests/conftest.py`, not paraphrased.
- [ ] The article names at least three egress paths the guard does **not** cover.
- [ ] Every runtime figure carries test count, machine spec, and `as of YYYY-MM-DD`.
- [ ] Hero image present (`img/hero.png`, `img/hero.svg`) with alt text.
- [ ] `mcp-fingerprints` mention count `<= 3`.
- [ ] Canonical URL reserved and recorded below (never auto-publish).

---

## Metadata

| Field | Value |
|:---|:---|
| Canonical URL | `[PLANNED — fill before publication]` |
| Substack publication date | `[PLANNED]` |
| Cross-post to Medium | `[PLANNED]` |
| Cross-post to Dev.to | `[PLANNED]` — tags: `testing`, `pytest`, `python`, `devops` |
| HN / Reddit submission | `[PLANNED]` |
| Social promotion | `[PLANNED]` |

---

## Change Log

| Date | Change |
|:---|:---|
| `2026-12-10` | Initial publishing plan created; status `Planned`. |
