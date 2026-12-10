# Lab — E13: Bot Mention and Cross-Repo Guardrails

Planned laboratory. No scripts or observed outputs exist yet.

## Reproduction Commands (planned)

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install mcp-fingerprints==1.4.34
pip install -e /path/to/mcp-vulnerabilities==1.7.79 pytest

python lab/run_mention_guard.py --corpus lab/corpus/cases.jsonl
python lab/run_provenance_guard.py --tree lab/fixtures/tree
python lab/check_idempotence.py --corpus lab/corpus/cases.jsonl
```

## Script Plan

- `lab/corpus/cases.jsonl` — one `{id, text, expected}` record per adversarial case.
- `lab/run_mention_guard.py` — calls `find_usernames` and `find_cross_repo_close_refs` per case and emits a hit matrix as bullet lists.
- `lab/run_provenance_guard.py` — calls `find_at_mentions`, `check_at_mentions_directory`, `check_cross_references`, and `sanitize_at_mentions` over a fixture directory, recording `_SKIP_FILES` effects.
- `lab/check_idempotence.py` — asserts `sanitize_at_mentions` is a no-op on already-sanitized text.
- `lab/observed_outputs.md` — before/after diffs per case plus the hit lists.

## Ground Rules

- Offline only: no GitHub API calls, no real user handles.
- Pinned versions and an `as of 2026-12-10` timestamp accompany every recorded result.
