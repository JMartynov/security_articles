# Technical Background — E13: Bot Mention and Cross-Repo Guardrails

Verified anchors `as of 2026-12-10`. Regex behaviour must be confirmed by execution; do not describe pattern internals beyond their verified names.

## 1. Package Versions

- `mcp-fingerprints==1.4.34` — standalone mention/cross-repo guard script and its workflow.
- `mcp-vulnerabilities==1.7.79` — provenance-level mention sanitization and cross-reference validation.

## 2. Guard Script — `mcp-fingerprints` `1.4.34`, `scripts/mention_guard.py`

Patterns:

- `_EMAIL_RE` — email-shaped tokens that must not be misread as handles.
- `_SCOPED_TOKEN_RE` — scoped/qualified token forms (e.g. `scope@token`) excluded from mention detection.
- `_MENTION_RE` — user/team mention detection.
- `_CROSS_REPO_CLOSE_RE` — cross-repository closing keyword detection.

Functions:

- `find_usernames(text)` — enumerate candidate usernames.
- `find_cross_repo_close_refs(text)` — enumerate cross-repo close references.

Enforced by `.github/workflows/check-cross-refs.yml` in the same repository.

## 3. Provenance Layer — `mcp-vulnerabilities` `1.7.79`, `src/mcp_vulnerabilities/provenance.py`

Constants:

- `_URL_SCHEME_REGEX` — URL scheme recognition, used to avoid treating URLs as mentions.
- `_AT_MENTION_RE` — mention pattern used by the provenance validators.
- `_SKIP_FILES` — files excluded from directory-level checks.
- `MAX_SYNC_DELTA_CHARS` — size bound for sync delta processing.

Functions:

- `resolve_provenance_urls` — resolve provenance links.
- `find_at_mentions` — locate mentions in text.
- `validate_advisory_provenance`, `validate_osv_aliases_related` — advisory-level validation.
- `check_cross_references` — cross-reference validation.
- `check_at_mentions_directory` — directory-wide mention scan using `_SKIP_FILES`.
- `sanitize_at_mentions` — rewrite/escape mentions rather than delete content.

Enforced by `.github/workflows/check-cross-refs.yml` in the same repository.

## 4. Design Points Supported by the Anchors

- Two-layer defence: a standalone regex guard (`mention_guard.py`) plus provenance-aware validation (`provenance.py`) with file-level skips.
- `sanitize_at_mentions` implies escaping over deletion, preserving advisory text.
- Both repositories run the same workflow name, so the pattern is genuinely cross-repository rather than one-off.

## 5. Gaps to Verify Before Drafting

- Exact escaping form produced by `sanitize_at_mentions`.
- Contents of `_SKIP_FILES` and how `MAX_SYNC_DELTA_CHARS` is enforced.
- Workflow trigger set, required permissions, and whether it runs on `pull_request` and `push`.
- Measured false-positive rate of `_MENTION_RE` against the lab corpus (`as of 2026-12-10`).
