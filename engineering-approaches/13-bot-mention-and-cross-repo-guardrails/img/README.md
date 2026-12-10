# Images — E13: Bot Mention and Cross-Repo Guardrails

Planned assets. `.png` for publication, matching `.svg` as the editable source.

## Diagrams

1. `guard-pipeline.svg` / `.png` — generated text -> `mention_guard.py` (`find_usernames`, `find_cross_repo_close_refs`) -> `provenance.py` (`check_at_mentions_directory`, `sanitize_at_mentions`) -> posted output. 1600x900, labels >= 24 px.
2. `side-effects.svg` / `.png` — two panels contrasting notify/close side effects versus escaped output (no tables; panel captions only).

## Terminal Screenshots

3. `guard-failure.png` — `check-cross-refs` workflow failing on the cross-repo close case, with the offending line visible.
4. `sanitize-diff.png` — before/after diff showing mentions escaped and content preserved.
5. `idempotence-run.png` — second sanitization pass producing no changes.

## Specs

- 14 pt monospace, dark theme, 2x Retina; crop to the relevant lines.
- All handles in screenshots are placeholders; no real users or repository paths.
- Alt text prepared for each asset before Substack upload.
