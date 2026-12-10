# Scenario Report — Article E20

- **Article ID:** `E20`
- **Scenario:** Compute minimal non-vulnerable upgrade targets across a pinned advisory snapshot, and verify the emitted command is exactly the recommendation.
- **Baseline:** `mcp-vulnerabilities==1.7.79` (`as of 2026-12-10`)
- **Advisory snapshot:** record exact identifier and checksum
- **Status:** `Planned` — outputs to be captured by running `lab/`

---

## 1. Environment

```text
Python:        record `python3 --version`
Package:       mcp-vulnerabilities==1.7.79
Catalog data:  pinned snapshot (record id + checksum)
Determinism:   solver output must be identical across two runs
```

## 2. Prerequisites

- Catalog snapshot loaded via `load_passport_data` / `_load_passports`; record the record counts.
- A fixture of hand-chosen edge cases recorded in `lab/ranges.json` (single interval, union, exclusion, open lower bound, non-semver, tombstoned version, no safe version).

## 3. Reproduction Steps

### 3.1 Version normalization and ordering
```bash
python3 lab/01-normalize-ordering.py
```
Prints normalized forms and the `_parse_sort_version` ordering for the fixture strings, including the deliberately awkward ones.

### 3.2 Solve for minimal targets
```bash
python3 lab/02-solve-targets.py --snapshot <id>
```
For each advisory in the snapshot: current pinned version, vulnerable ranges, chosen target, and whether the target is same-major, cross-major, or nonexistent.

### 3.3 Emit the command
```bash
python3 lab/03-emit-commands.py --snapshot <id> --limit 10
```
Prints `generate_upgrade_command` output verbatim so the article can quote a real recommendation.

### 3.4 Severity cross-check
```bash
python3 lab/04-severity-context.py --snapshot <id>
```
Prints `extract_advisory_severity`, `calculate_cvss_v3_score`, and `score_to_severity` side by side and flags disagreements.

## 4. Raw Outputs

> Paste verbatim. Include snapshot id and checksum above each block.

### 4.1 Normalization and ordering (step 3.1)
```text
(output pending capture)
```

### 4.2 Target distribution (step 3.2)
```text
(output pending capture)
```

### 4.3 Emitted upgrade commands (step 3.3)
```text
(output pending capture)
```

### 4.4 Severity disagreements (step 3.4)
```text
(output pending capture)
```

## 5. Observations

Required after capture:
- The share of advisories with a same-major minimal target (the article's practical payoff).
- Whether any advisory produced a "minimum" that a human would consider strange, and why (documented ordering approximation vs. bug).
- How tombstones were handled when latest was withdrawn.
- Severity disagreement cases, presented as trade-off material rather than resolved by fiat.

## 6. What Would Falsify This Article

- `compute_remediation_target` returning a target that still falls inside a vulnerable range.
- Non-deterministic output across identical runs.
- A large class of advisories where minimal targets are so frequently cross-major that the packaging advice is indistinguishable from "upgrade to latest".
- `generate_upgrade_command` output that does not match the chosen target.
