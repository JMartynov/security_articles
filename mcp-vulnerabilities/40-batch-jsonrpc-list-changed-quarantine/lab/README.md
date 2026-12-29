# Lab — Article #N03: Quarantining `tools/list_changed` Inside JSON-RPC Batches

This directory contains the standalone reproducible verification script for **Article #N03** ([`../plan.md`](../plan.md)).

## Files

- [`demo_batch_quarantine.py`](demo_batch_quarantine.py) — Standalone Python script exercising both `McpStdioProxy` and `McpHttpProxy` with `ProxyPolicyEngine(enforce_lockfile=True)`.
- [`run_n03_labrunner.py`](run_n03_labrunner.py) — Zero-mount `labrunner` (`LimaSpec(name="lab-n03", vm_type="vz", mounts=[])`) orchestrator installing PyPI `mcp-vulnerabilities==1.8.34` and `mcp-fingerprints==1.6.8`, executing `demo_batch_quarantine.py` and live `mcp-vuln proxy` CLI flows (Stdio & HTTP/SSE), and capturing terminal SVG/PNG screenshots in `../img/`.
- [`scenario_outputs.json`](scenario_outputs.json) — Full raw JSON outputs from the `2026-12-27` `lab-n03` run.
- [`observed_outputs.md`](observed_outputs.md) — Exact commands and verbatim observed outputs from running the standalone lab locally.
- [`../scenario_report.md`](../scenario_report.md) — Complete Stage 2 `labrunner` verification report.

## Running Locally

```bash
python3 demo_batch_quarantine.py
```

*(Uses only Python stdlib + `mcp-vulnerabilities` / `mcp-fingerprints`. Binds exclusively to `127.0.0.1` ephemeral ports with harmless mock tools.)*
