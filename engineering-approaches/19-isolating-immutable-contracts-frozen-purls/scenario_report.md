# Scenario Report — Article E19

- **Article ID:** `E19`
- **Scenario:** Show digest churn caused by an enrichment-only field in an entangled model, then show it disappear once risk lives in a read-time join keyed by normalized PURL.
- **Baseline:** `mcp-fingerprints==1.4.34`, `mcp-vulnerabilities==1.7.79` (`as of 2026-12-10`)
- **Status:** `Planned` — outputs to be captured by running `lab/`

---

## 1. Environment

```text
Python:     record `python3 --version`
Packages:   mcp-fingerprints==1.4.34, mcp-vulnerabilities==1.7.79
Fixture:    a fixed sample of MCP server packages + one advisory snapshot (pin both)
Determinism: two consecutive runs must produce identical digests; otherwise stop
```

## 2. Prerequisites

- Fixture is pinned and stored outside the repos; record its checksum.
- Advisory snapshot pinned; record its identifier.
- No wall-clock or environment values may enter any digest input (verify before trusting results).

## 3. Reproduction Steps

### 3.1 Normalize identities
```bash
python3 lab/01-purl-normalize.py
```
Feeds adversarial PURL inputs through `normalize_purl` and prints input → canonical form. Includes case, missing version, npm scope encoding, and qualifier reordering.

### 3.2 Digest stability, entangled design
```bash
python3 lab/02-digest-stability.py --variant entangled
```
Adds an enrichment-only field (e.g. a severity value) to the record and recomputes digests over the whole fixture.

### 3.3 Digest stability, separated design
```bash
python3 lab/02-digest-stability.py --variant separated
```
Risk is joined at read time via `VulnerabilityCorrelator`; the stored contract is untouched.

### 3.4 Read-time join cost
```bash
python3 lab/03-join-cost.py --packages 1000
```
Times `correlate_package` / `correlate_all` over the fixture.

## 4. Raw Outputs

> Paste verbatim. Include fixture checksum and advisory snapshot id above each block.

### 4.1 PURL normalization results (step 3.1)
```text
(output pending capture)
```

### 4.2 Entangled-variant digest churn (step 3.2)
```text
(output pending capture)
```

### 4.3 Separated-variant digest stability (step 3.3)
```text
(output pending capture)
```

### 4.4 Join cost (step 3.4)
```text
(output pending capture)
```

## 5. Observations

Required after capture:
- The exact count of records whose digest changed under enrichment in the entangled variant.
- Confirmation that the separated variant produced zero digest changes for the same enrichment.
- Measured join cost, so the trade-off section can state it rather than hand-wave.
- Any PURL input where normalization was surprising — those become the edge-case subsection.

## 6. What Would Falsify This Article

- Digest churn in the separated variant.
- A case where the read-time join cannot reproduce a stored assessment (i.e. the join loses information the stored model carried).
- Join cost high enough to make the separation impractical at realistic registry sizes.
