# Lab — E14: Post-Release Hash Drift / Tamper Detection

Planned laboratory. No scripts or observed outputs exist yet.

## Reproduction Commands (planned)

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -e /path/to/mcp-fingerprints==1.4.34
pip install -e /path/to/mcp-vulnerabilities==1.7.79 pytest

python lab/make_baseline.py --server lab/fixtures/server --out lab/out/baseline.passports.json
python lab/mutate_same_version.py --baseline lab/fixtures/server --case description_edit --out lab/out/mutated
python lab/webhook_sink.py --port 8765 &
python lab/run_drift_audit.py --baseline lab/out/baseline.passports.json \
    --observed lab/out/mutated --webhook http://127.0.0.1:8765/drift
```

## Script Plan

- `lab/fixtures/server/` — minimal MCP server with two tools for passport generation.
- `lab/make_baseline.py` — produces the approved passport set via `load_passports_map`.
- `lab/mutate_same_version.py` — applies exactly one same-version mutation (`description_edit`, `tool_added`, `schema_loosened`, `tool_removed`) without touching the version field.
- `lab/run_drift_audit.py` — calls `compare_passports_for_drift`, `format_drift_report`, `dispatch_drift_webhook`, then `SupplyChainTamperDetector.verify_server_integrity`.
- `lab/webhook_sink.py` — loopback receiver that writes payloads to `lab/out/webhook.jsonl`.
- `lab/observed_outputs.md` — comparison output, rendered reports, and captured webhook payloads.

## Ground Rules

- Loopback networking only; never republish or mutate a real upstream package.
- Record package versions and an `as of 2026-12-10` timestamp with every result.
