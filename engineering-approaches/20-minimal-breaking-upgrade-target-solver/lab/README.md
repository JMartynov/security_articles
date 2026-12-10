# Lab — Article E20: Minimal-Breaking Upgrade Targets

Verifies the solver on a pinned advisory snapshot and on hand-built edge cases.

- **Baseline:** `mcp-vulnerabilities==1.7.79` (`as of 2026-12-10`)
- **Snapshot discipline:** every output header records advisory snapshot id and checksum.

---

## Fixtures

### `ranges.json`
Hand-authored edge cases, each with an expected outcome:
- single interval
- union of two intervals
- interval with an exclusion
- open lower bound (`>=0`-style)
- non-semver version strings
- target version is tombstoned
- no safe version exists

## Scripts

### `01-normalize-ordering.py`
Prints `normalize_version` output and `_parse_sort_version` ordering for every fixture string, including pre-releases and non-semver. The ordering surprises become the article's edge-case subsection.

### `02-solve-targets.py`
Runs `compute_remediation_target` across the pinned snapshot and the fixture.
- Output columns: `package`, `current`, `vulnerable_ranges`, `target`, `bucket` (`same-major` / `cross-major` / `none`).
- Fails if any chosen target still satisfies a vulnerable range — that is a correctness assertion, not a warning.

### `03-emit-commands.py`
Prints `generate_upgrade_command` output for the first N results, verbatim, so quoted commands in the article are real.

### `04-severity-context.py`
Prints `extract_advisory_severity`, `calculate_cvss_v3_score`, `score_to_severity` side by side and marks disagreements.

### `05-tombstone-check.py`
Cross-references chosen targets against `TombstoneRecord` entries; a target that points at a withdrawn release is reported, never silently fixed.

## Conventions

- `python3 lab/02-solve-targets.py` twice must produce identical output; otherwise the capture is invalid.
- No script rewrites catalog data; all runs are read-only against the snapshot.
- Failures are recorded, not patched around.
