# Reproducible Lab — Article N07

This directory contains the offline-reproducible verification scripts for **Article N07** (*Stop Triaging AI Tools by Raw CVSS: Fusing CISA KEV, EPSS, and OpenSSF Malware*).

## Files

- [`triage_comparison_demo.py`](triage_comparison_demo.py) — Side-by-side comparison of naive raw CVSS ordering vs. fused OpenSSF `MAL-*` quarantine + CISA KEV override + FIRST EPSS composite scoring (`CVSS * 0.70 + EPSS * 3.0`), plus live `mcp_vulnerabilities` SDK & `ClientConfigFixer` dry-run verification.
- [`observed_outputs.md`](observed_outputs.md) — Exact verbatim stdout observed locally (and Stage 2 `labrunner` VM output will be recorded in `../scenario_report.md`).

## Run Locally

```bash
# Standalone (or inside mcp-vulnerabilities .venv for live SDK verification)
python3 lab/triage_comparison_demo.py
```
