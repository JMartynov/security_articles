# Lab — Article E19: Frozen Contracts vs. Mutable Risk

Demonstrates the digest churn caused by entanglement and its absence after separation.

- **Baseline:** `mcp-fingerprints==1.4.34`, `mcp-vulnerabilities==1.7.79` (`as of 2026-12-10`)
- **Fixture discipline:** the package fixture and advisory snapshot are pinned; checksums recorded in every output header.

---

## Scripts

### `01-purl-normalize.py`
Runs adversarial inputs through `normalize_purl` and prints input → canonical.
- Cases: uppercase, missing version, `pkg:npm/%40scope/name`, qualifier reordering, duplicated qualifiers, trailing slash.
- Output is the raw table; no dedupe summary, so reviewers can see individual surprises.

### `02-digest-stability.py`
Two variants over the same fixture:
- `--variant entangled`: risk fields live inside the record; applying an enrichment-only change recomputes stored digests.
- `--variant separated`: risk is joined at read time by `VulnerabilityCorrelator`; stored digests are unchanged.
- Prints, per record, `id`, `digest_before`, `digest_after`, `changed`.

### `03-join-cost.py`
Times `correlate_package` and `correlate_all` over N packages (`--packages`).
- Reports raw per-call timings, plus the fixture and advisory snapshot ids.
- Deliberately does not report an average alone; the distribution matters for the trade-off discussion.

### `04-provenance-keys.py`
Prints `SIGSTORE_PROVENANCE_KEYS` and flags any key that appears risk-shaped (e.g. names containing `severity`, `score`, `advisory`). This is a review aid, not an assertion — the article should present it as a checklist.

### `05-migration-sketch.py`
Reads an entangled fixture and emits records in the separated shape plus a sidecar assessment file, demonstrating that the split is expressible without changing identity.

## Conventions

- No wall-clock, hostname, or environment value may enter a digest input.
- Determinism check: two consecutive runs must match byte-for-byte; otherwise the capture is discarded.
