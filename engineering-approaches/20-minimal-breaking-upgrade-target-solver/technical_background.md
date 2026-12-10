# Technical Background — Article E20

- **Article ID:** `E20`
- **Baseline:** `mcp-vulnerabilities==1.7.79` (`as of 2026-12-10`)
- **Rule:** symbols verified; behaviour of range parsing must be read from source and exercised in `lab/` before any claim is published.

---

## 1. Verified Source Anchors

| Repo | Version | Path | Symbols |
|:---|:---|:---|:---|
| `JMartynov/mcp-vulnerabilities` | `1.7.79` | `src/mcp_vulnerabilities/catalog.py` | `normalize_version`, `compute_remediation_target`, `generate_upgrade_command`, `_parse_sort_version`, `TombstoneRecord`, `ServerRecord`, `McpCatalogState`, `ToolSecurityAssessment`, `VersionSecurityRecord`, `UnifiedMcpSecurityRecord`, `load_passport_data`, `_load_passports` |
| `JMartynov/mcp-vulnerabilities` | `1.7.79` | `src/mcp_vulnerabilities/cvss.py` | `calculate_cvss_v3_score`, `score_to_severity`, `extract_advisory_severity` |

## 2. The Solver Chain

1. **`normalize_version`** — canonical form so that `1.2`, `1.2.0`, and `v1.2.0` do not sort or compare as three different things.
2. **`_parse_sort_version`** — total order over version strings that tolerates inputs that are not strict semver. The article must state the ordering rule it actually implements (read it, do not guess) and treat non-semver ordering as a documented approximation.
3. **`compute_remediation_target`** — the decision function: given a current version and the advisory ranges (a union of disjoint intervals with possible exclusions), return the smallest version that is outside every vulnerable range.
4. **`generate_upgrade_command`** — renders the target as an actionable pinned command, which is what makes the recommendation adoptable in one paste.

## 3. The Data Model Around It

- `VersionSecurityRecord` — per-version security state.
- `UnifiedMcpSecurityRecord` — the joined server-level view the console/CLI consumes.
- `ServerRecord`, `TombstoneRecord` — live and retired servers; tombstones matter because "latest" may point at a withdrawn release.
- `ToolSecurityAssessment` — tool-level risk contribution.
- `McpCatalogState` — the loaded catalog state the solver operates against.
- `load_passport_data`, `_load_passports` — passport ingestion; passports are one source of the version facts the solver trusts.

## 4. Severity Context

- `calculate_cvss_v3_score` — numeric scoring of a vector.
- `score_to_severity` — banding from score to severity label.
- `extract_advisory_severity` — the severity actually attached to the advisory, which may disagree with the computed score.

Article angle: severity decides whether the "minimal but awkward" target is acceptable, or whether a larger jump is worth the disruption. Present the disagreement case honestly rather than resolving it silently.

## 5. Metrics To Capture (do not publish until measured)

| Metric | How to obtain | Status |
|:---|:---|:---|
| Share of real advisories where a same-major target exists | Run solver over a pinned advisory snapshot | `pending capture` |
| Share where only a major bump exits the range | Same run, bucketed | `pending capture` |
| Share with no safe version at all | Same run, bucketed | `pending capture` |
| Count of discontinuities (intervals) per advisory | From parsed ranges in the fixture | `pending capture` |
| Ordering surprises for non-semver strings | `lab/02-ordering-cases.py` output | `pending capture` |

Every figure must name the advisory snapshot id and the `as of 2026-12-10` baseline.

## 6. Explicitly Not Claimed
- That the minimal target is always the *best* operational choice — it minimizes version delta, not migration risk.
- That the ordering of pre-release and non-semver strings matches the ecosystem's resolver exactly.
- Any distributional statistic before the snapshot is captured.

## 7. Re-Verification Checklist (before drafting)
1. `git -C mcp-vulnerabilities show v1.7.79:src/mcp_vulnerabilities/catalog.py`
2. `git -C mcp-vulnerabilities show v1.7.79:src/mcp_vulnerabilities/cvss.py`
3. Record `compute_remediation_target`'s exact inputs/outputs and its behaviour when no safe version exists.
4. Record how exclusions (`>`/`<` with exclusions, or `not` events) are represented.
