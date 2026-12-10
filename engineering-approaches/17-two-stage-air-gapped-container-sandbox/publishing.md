# Publishing — Article E17: Two-Stage Air-Gapped Containers for Safely Inspecting Untrusted Repositories

- **Article ID:** `E17`
- **Primary Platform:** `Substack`
- **Secondary Platforms:** `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Status:** `Planned`
- **Draft Title:** `Two-Stage Air-Gapped Containers for Safely Inspecting Untrusted Repositories`
- **Substack Subtitle (<= 255 chars):** `A scanner container with network access and default capabilities is an exfiltration path. Here is how a two-stage design separates fetching from inspecting.`
- **Tags (Dev.to, max 4, `^[a-z0-9]+$`):** `docker`, `sandbox`, `security`, `containers`
- **Canonical URL:** Substack is canonical.

---

## 1. Substack Pre-Publication Checklist

- [ ] Subtitle `<= 255` chars — recount after every edit.
- [ ] No GFM pipe tables; the driver comparison is a bullet list or fenced block.
- [ ] Docker commands in fenced blocks; confirm `--` flags and line continuations survived paste.
- [ ] No nested `<a><code>…</code></a>`.
- [ ] Every `ThreatLevel` or capability claim cites `scenario_report.md` §4 — no recalled values.
- [ ] If canary paths appear, contents stay redacted.
- [ ] Hypothetical framing ("Picture a red teamer…") preserved; no invented engagement story.
- [ ] Images at 2x with alt text per `img/README.md`.
- [ ] Mobile-width preview checked (wide run-command blocks are the usual breakage).
- [ ] Scheduled send, not immediate publish.

## 2. Secondary Platform Notes

- **Medium:** `render_medium.py`; the stage-by-stage sections must avoid nested lists.
- **Dev.to:** title `<= 128` chars; tags as listed.
- **HN / Reddit:** HN title `<= 80` chars — candidate: `Your container is not a sandbox for code you just downloaded`; Reddit may keep tables.
- **Social:** LinkedIn `<= 3,000` chars; X `<= 280` per post, max 2 hashtags.

## 3. Submission Tracker

| Platform | Status | Date | URL |
|:---|:---|:---|:---|
| Substack | `Not started` | — | — |
| Medium | `Not started` | — | — |
| Dev.to | `Not started` | — | — |
| HN / Reddit | `Not started` | — | — |
| LinkedIn / X | `Not started` | — | — |

## 4. Step 8 Review Log

| Iteration | Date | Reviewer | Blocking findings | Resolution |
|:---|:---|:---|:---|:---|
| — | — | Step 8 pass over `article.md` + `img/*.png` | — | — |

> Step 8 requires a completed `article.md`. This folder intentionally has none.
