# Technical Background — Article E19

- **Article ID:** `E19`
- **Baseline:** `mcp-fingerprints==1.4.34`, `mcp-vulnerabilities==1.7.79` (`as of 2026-12-10`)
- **Rule:** the model surface below is verified by symbol name; field-level detail must be read from source before being described.

---

## 1. Verified Source Anchors

| Repo | Version | Path | Symbols | Layer |
|:---|:---|:---|:---|:---|
| `JMartynov/mcp-fingerprints` | `1.4.34` | `src/mcp_fingerprints/models.py` | `SIGSTORE_PROVENANCE_KEYS`, `normalize_purl`, `ParameterMetadata`, `ToolContractSignature`, `PromptSignature`, `ResourceSignature`, `VersionFingerprint`, `ServerPackageSpec`, `FingerprintMatchResult` | Immutable contract + canonical identity |
| `JMartynov/mcp-vulnerabilities` | `1.7.79` | `src/mcp_vulnerabilities/fingerprints/correlator.py` | `VulnerabilityCorrelator.from_paths`, `.correlate_package`, `.generate_remediation_command`, `.correlate_all` | Mutable assessment join |

## 2. The Frozen Layer

- **`ParameterMetadata`** — per-parameter shape of a tool input. Changes here are semantic contract changes.
- **`ToolContractSignature`** — the hashed contract for a tool. Everything that could alter tool behaviour belongs here; nothing that reflects today's risk does.
- **`PromptSignature` / `ResourceSignature`** — the same discipline applied to prompts and resources, which are equally part of the surface an agent depends on.
- **`VersionFingerprint`** — the per-version aggregate. Stability of this object is what makes "has this version changed?" answerable.
- **`ServerPackageSpec`** — the package coordinates. This is the join surface to the assessment layer.
- **`FingerprintMatchResult`** — the outcome of matching an observed contract against known ones. It must not be destabilized by enrichment.
- **`SIGSTORE_PROVENANCE_KEYS`** — the fixed set of provenance keys. A fixed set is the point: adding an arbitrary key must be a deliberate, reviewable change rather than a side effect of enrichment.
- **`normalize_purl`** — canonical identity. PURLs have case, namespace, and qualifier subtleties; normalization is what makes dedupe and joins trustworthy.

## 3. The Mutable Layer

`VulnerabilityCorrelator`:

- `from_paths` — constructs the correlator from on-disk data paths, keeping the data source explicit.
- `correlate_package` — joins one package identity to its current assessments.
- `correlate_all` — bulk join.
- `generate_remediation_command` — emits an actionable upgrade command. Crucially this is *derived output*, recomputed as advisories change; storing it in the immutable record is exactly the entanglement this article argues against.

## 4. Metrics To Capture (do not publish until measured)

| Metric | How to obtain | Status |
|:---|:---|:---|
| Number of stored fingerprints in a sample dataset | Count records in the fixture used in `lab/` | `pending capture` |
| Fraction of records whose digest changes after an enrichment-only edit (before design) | Apply the entangled-model variant in `lab/02-digest-stability.py` | `pending capture` |
| Same fraction after layer separation | Same script, separated variant | `pending capture` |
| Read-time join cost per package | Time `correlate_package` over N packages | `pending capture` |
| PURL normalization collision/edge cases observed | Feed adversarial PURL inputs through `normalize_purl` | `pending capture` |

## 5. Explicitly Not Claimed
- That every field currently in the models is correctly classified (that is a review exercise, and the article should describe the classification rule, not assert a verdict per field).
- That read-time joins are free; the trade-off section must report measured cost.
- Any record counts prior to fixture capture.

## 6. Re-Verification Checklist (before drafting)
1. `git -C mcp-fingerprints show v1.4.34:src/mcp_fingerprints/models.py`
2. `git -C mcp-vulnerabilities show v1.7.79:src/mcp_vulnerabilities/fingerprints/correlator.py`
3. Record the literal contents of `SIGSTORE_PROVENANCE_KEYS`.
4. Confirm `normalize_purl` behaviour on: uppercase, missing version, `pkg:npm/%40scope/name`, and qualifier ordering.
