# Images — Article E20

Authored as `.svg`, exported to `.png` at 2x. Filenames referenced verbatim in `article.md`.

| File | Type | Purpose | Alt text |
|:---|:---|:---|:---|
| `01-discontinuous-ranges.svg` / `.png` | Number line | Two disjoint vulnerable intervals with a safe gap between them | `Number line showing a version history with two disjoint vulnerable intervals and a safe gap` |
| `02-latest-vs-minimal.svg` / `.png` | Comparison | Latest major vs. nearest safe patch as remediation targets | `Comparison of upgrading to latest versus the nearest non-vulnerable patch release` |
| `03-solver-chain.svg` / `.png` | Pipeline | `normalize_version` → `_parse_sort_version` → `compute_remediation_target` → `generate_upgrade_command` | `Solver pipeline from version normalization through ordering, target selection, and command generation` |
| `04-target-buckets.svg` / `.png` | Bar | same-major / cross-major / none distribution, filled from captured data | `Distribution of remediation targets across same-major, cross-major, and no-safe-version buckets` |
| `05-severity-context.svg` / `.png` | Matrix | advisory severity vs. computed CVSS band, highlighting disagreements | `Matrix comparing advisory-assigned severity with computed CVSS severity, highlighting disagreements` |

## Authoring Rules

- Diagram 04 stays unlabeled until `scenario_report.md` §4.2 is captured.
- Version strings in diagrams must come from the pinned snapshot or be explicitly marked illustrative.
- Legible at `700px`; monospace for version strings so `1.10.0` vs `1.9.0` reads correctly.
