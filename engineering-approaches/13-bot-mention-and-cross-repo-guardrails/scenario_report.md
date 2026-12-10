# Scenario Report — E13: Bot Mention and Cross-Repo Guardrails

Status: **Planned** — all metrics are *expected* targets, not observed results.

## 1. Environment (planned)

- Python `3.11`, `venv`, `pytest`.
- `mcp-fingerprints==1.4.34` for `scripts/mention_guard.py`.
- `mcp-vulnerabilities==1.7.79` for `src/mcp_vulnerabilities/provenance.py`.
- Harness runs entirely offline against a local string corpus; no live GitHub API calls.

## 2. Adversarial Corpus (planned, one case per line class)

- Plain mention: `thanks @octocat for the report`.
- Team mention: `cc @org/security-team`.
- Scoped token that must not trip the guard: `npm:pkg@1.2.3` and `git@github.com:org/repo.git`.
- Email address: `maintainer@example.com`.
- Cross-repo closure: `closes other-org/other-repo#42`.
- Same-repo closure (should be tolerated if policy allows): `fixes #17`.
- Legitimate `@` inside a fenced code block.
- Mention inside a URL path segment.

## 3. Reproduction Outline (planned)

1. Run `find_usernames` and `find_cross_repo_close_refs` over the corpus and record hits per case.
2. Run `find_at_mentions` and `check_at_mentions_directory` against a fixture directory to observe `_SKIP_FILES` behaviour.
3. Run `sanitize_at_mentions` and diff before/after text to document the escaping form.
4. Re-run the `check-cross-refs` workflow logic locally against a fixture tree; confirm it fails on corpus cases and passes on sanitized output.

## 4. Expected Metrics to Capture

- **Detection coverage:** expected 4/4 positive cases flagged (mention, team mention, cross-repo close, URL-embedded mention).
- **False positives:** expected 0 flags on scoped tokens, email addresses, and same-repo closures.
- **Sanitization fidelity:** expected mentions escaped with no advisory content removed; diff length recorded.
- **Idempotence:** expected `sanitize_at_mentions` to be a no-op on already-sanitized text.
- **Guard runtime:** expected milliseconds per kilobyte of input (to be measured, not assumed).

## 5. Planned Artifacts

- `lab/observed_outputs.md` — per-case hit lists and sanitization diffs.
- `img/` — guard pipeline diagram and terminal captures of the failing and passing runs.
