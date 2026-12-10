# Images — E14: Post-Release Hash Drift / Tamper Detection

Planned assets. `.png` for publication, matching `.svg` as the editable source.

## Diagrams

1. `drift-audit-pipeline.svg` / `.png` — stored passport set -> `load_passports_map` -> `compare_passports_for_drift` -> `DriftAuditReport` / `TamperIncident` -> `format_drift_report` + `dispatch_drift_webhook` -> `verify_server_integrity`. 1600x900.
2. `version-vs-digest.svg` / `.png` — two columns contrasting "version unchanged" with "digest changed"; caption-only, no table markup.

## Terminal Screenshots

3. `drift-incident.png` — classified incident output for the description-edit case, with the digest delta visible.
4. `webhook-payload.png` — captured JSON payload from the loopback sink.
5. `compliance-report.png` — `to_compliance_report` excerpt showing the audit-ready narrative.

## Specs

- 14 pt monospace, dark theme, 2x Retina, cropped to relevant lines.
- Digests truncated and clearly marked synthetic; no live registry identifiers.
- Alt text written for each asset before Substack upload.
