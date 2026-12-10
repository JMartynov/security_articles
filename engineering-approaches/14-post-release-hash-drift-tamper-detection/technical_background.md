# Technical Background — E14: Post-Release Hash Drift / Tamper Detection

Verified anchors `as of 2026-12-10`. Exact incident enum values and report fields must be read from source before being quoted.

## 1. Package Versions

- `mcp-fingerprints==1.4.34` — passport drift detection, audit reporting, webhook dispatch.
- `mcp-vulnerabilities==1.7.79` — supply-chain tamper verification and compliance-shaped reporting.

## 2. Drift Detection — `mcp-fingerprints` `1.4.34`, `src/mcp_fingerprints/drift_detector.py`

Data structures:

- `TamperIncident` — a single detected drift/tamper record.
- `DriftAuditReport` — aggregate audit result over a passport set.

Functions:

- `load_passports_map` — load stored passports into a comparable mapping.
- `compare_passports_for_drift` — compare stored vs observed digests and classify differences.
- `format_drift_report` — human-readable rendering.
- `dispatch_drift_webhook` — outbound alerting.
- `extract_package_from_server_config` — recover the package identity from a server configuration entry.

## 3. Tamper Verification — `mcp-vulnerabilities` `1.7.79`, `src/mcp_vulnerabilities/audit/tamper_detector.py`

- `TamperReport` with `to_compliance_report` and `to_dict` — dual output: compliance narrative and machine-readable dict.
- `SupplyChainTamperDetector.verify_server_integrity` — per-server integrity verification entry point.

## 4. Design Points Supported by the Anchors

- Separation of comparison (`compare_passports_for_drift`) from presentation (`format_drift_report`) and notification (`dispatch_drift_webhook`) makes the audit testable without network calls.
- `to_compliance_report` implies audit-ready evidence output, tying drift detection to governance workflows.
- `extract_package_from_server_config` implies the audit spans multiple client configurations, not a single lockfile.

## 5. Gaps to Verify Before Drafting

- Concrete `TamperIncident` classification fields and the resulting incident taxonomy.
- Whether `compare_passports_for_drift` covers removals, additions, and reordering — or digests only.
- Webhook retry/failure semantics in `dispatch_drift_webhook`.
- Any configured tolerance for legitimate republishes.
- Measured detection latency of a scheduled drift audit (`as of 2026-12-10`).
