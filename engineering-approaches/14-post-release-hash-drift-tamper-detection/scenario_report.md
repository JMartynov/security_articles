# Scenario Report — E14: Post-Release Hash Drift / Tamper Detection

Status: **Planned** — every measurement below is an *expected* target, not an observed result.

## 1. Environment (planned)

- Python `3.11`, `venv`, `pytest`.
- `mcp-fingerprints==1.4.34`, `mcp-vulnerabilities==1.7.79` (editable checkouts).
- Local webhook receiver (`lab/webhook_sink.py`) bound to loopback; no external network calls.

## 2. Scenario (planned)

1. Generate a baseline passport set for a fixture MCP server and store it as the approved state.
2. Produce four mutated variants that keep the **same version string**:
   - tool description text edited;
   - an added tool;
   - an input schema constraint loosened;
   - a removed tool.
3. Run `compare_passports_for_drift` for each variant against the baseline.
4. Render output with `format_drift_report`, dispatch to the local sink via `dispatch_drift_webhook`, and verify with `SupplyChainTamperDetector.verify_server_integrity`.

## 3. Expected Metrics to Capture

- **Detection coverage:** expected 4/4 same-version mutations classified as incidents; 0 for an unmodified control.
- **Classification precision:** expected distinct incident categories for text edit, addition, schema loosening, and removal (taxonomy recorded from source, not assumed).
- **Report shape:** expected `TamperReport.to_compliance_report` and `to_dict` to describe the same incident set with no missing entries.
- **Alerting:** expected 1 webhook payload per incident batch; payload fields recorded verbatim.
- **Audit runtime:** expected sub-second per server for the fixture set (to be measured).
- **Resolution:** expected `extract_package_from_server_config` to identify the package for all four client-config fixtures.

## 4. Planned Artifacts

- `lab/observed_outputs.md` — baseline vs variant comparisons, rendered drift reports, captured webhook payloads.
- `img/` — drift-audit pipeline diagram and terminal capture of a classified incident.
