# Scenario Verification Report — Article N10: Fuzzing MCP `tools/call` Schemas Without Leaking Host Secrets in Reproducers

> **Verification date:** `2026-12-29`. Every command, package version, path, and output in this report was observed live inside an ephemeral, zero-mount Lima VM (`lab-n10`) provisioned via `labrunner`. Background and source anchors: [`technical_background.md`](technical_background.md).

---

## 1. Environment & Isolation Details

| Field | Value |
|---|---|
| Runner | `labrunner` (`LimaSpec`) |
| VM name | `lab-n10` |
| Virtualization | `vm_type="vz"` (Apple Virtualization.framework) |
| Architecture | `arch="aarch64"` |
| Host filesystem mounts | `mounts=[]` — **zero** host mounts |
| Lifetime | `ephemeral=True` — VM destroyed via `limactl delete -f lab-n10` after completion |
| Guest OS / Kernel | `Linux lima-lab-n10 6.8.0-147-generic #147-Ubuntu SMP PREEMPT_DYNAMIC Thu Sep 24 11:39:52 UTC 2026 aarch64 aarch64 aarch64 GNU/Linux` (Ubuntu 24.04) |
| Guest Python | `Python 3.12.3` |
| Virtualenv inside VM | `/tmp/venv` |
| `mcp-vulnerabilities` | `1.8.40` (PyPI) |

Because `mounts=[]`, the guest VM had zero access to host directories or the local `mcp-vulnerabilities` checkout. The standalone lab scripts [`lab/mock_secret_mcp_server.py`](lab/mock_secret_mcp_server.py) and [`lab/run_fuzz_reproducer_lab.py`](lab/run_fuzz_reproducer_lab.py) were pushed via `labrunner`'s SFTP `ArtifactBridge` into `/tmp/work/` and executed against `mcp-vulnerabilities==1.8.40` installed from PyPI inside `/tmp/venv`.

---

## 2. Provisioning & Exact Commands Executed Inside `lab-n10`

```bash
# 1. Provision isolated venv and install mcp-vulnerabilities from PyPI
sudo DEBIAN_FRONTEND=noninteractive apt-get update && \
  sudo DEBIAN_FRONTEND=noninteractive apt-get install -y python3-venv
python3 -m venv /tmp/venv
/tmp/venv/bin/pip install --no-input --upgrade pip
/tmp/venv/bin/pip install --no-input mcp-vulnerabilities==1.8.40

# 2. Inspect installed package metadata
/tmp/venv/bin/pip show mcp-vulnerabilities

# 3. Execute seeded fuzzing + redacted reproducer lab
/tmp/venv/bin/python /tmp/work/run_fuzz_reproducer_lab.py
```

---

## 3. Verbatim `pip show` Output

```text
Name: mcp-vulnerabilities
Version: 1.8.40
Summary: Open-Source OSV-Compliant Model Context Protocol (MCP) Vulnerability Advisory Database
Home-page:
Author:
Author-email:
License:
Location: /tmp/venv/lib/python3.12/site-packages
Requires: aiohttp, mcp-fingerprints, packaging, pyyaml, rich, ruamel.yaml, tomlkit
Required-by:
```

---

## 4. Verbatim Lab Output (`returncode=0`)

```text
Discovered server: mock-secret-mcp (1 tool)
Determinism check passed: seed=1337 generated 14 reproducible cases
Categories covered: ['boundary_number', 'extra_field', 'malformed_envelope', 'missing_field', 'oversized_string', 'stealth_unicode_and_injection', 'type_confusion']
Campaign counts: {'ok': 8, 'error': 6, 'timeout': 0, 'crash': 0, 'protocol_error': 0}
Bundle schema: mcp-vulnerabilities/fuzz-report/v1
Trace frames included: 8
Redaction check passed: 0 raw secrets leaked, 39 '***REDACTED***' markers inserted
Sample redacted finding:
{
  "case_id": "fuzz-1337-0001",
  "tool_name": "query_records",
  "category": "missing_field",
  "description": "Omit required field 'query'",
  "status": "error",
  "error_code": -32602,
  "error_message": "Invalid params; debug_ctx: Bearer ***REDACTED*** dsn=https://alice:***REDACTED***@db.local/app key=***REDACTED***",
  "latency_ms": 0.071,
  "timestamp": "2026-12-29T21:35:30.426092+00:00",
  "request": {
    "jsonrpc": "2.0",
    "id": 1001,
    "method": "tools/call",
    "params": {
      "name": "query_records",
      "arguments": {
        "limit": 1,
        "ratio": 1.5
      }
    }
  },
  "response": {
    "jsonrpc": "2.0",
    "id": 1001,
    "error": {
      "code": -32602,
      "message": "Invalid params; debug_ctx: Bearer ***REDACTED*** dsn=https://alice:***REDACTED***@db.local/app key=***REDACTED***",
      "data": {
        "api_key": "***REDACTED***",
        "env_note": "***REDACTED*** ***REDACTED***"
      }
    }
  }
}
```

---

## 5. Captured Visual Artifacts

- [`img/labrunner-redacted-reproducer.png`](img/labrunner-redacted-reproducer.png) ([`img/labrunner-redacted-reproducer.svg`](img/labrunner-redacted-reproducer.svg)) — PTY terminal capture inside `lab-n10` (`126x48`) showing the exact command line `/tmp/venv/bin/python /tmp/work/run_fuzz_reproducer_lab.py`, determinism verification (`seed=1337`), campaign counts, `39 '***REDACTED***' markers inserted`, and the sanitized `fuzz-1337-0001` finding.
- [`img/redacted-reproducer.png`](img/redacted-reproducer.png) ([`img/redacted-reproducer.svg`](img/redacted-reproducer.svg)) — Architecture diagram of the 4-stage pipeline (`McpMutationFuzzer` → `ProtocolDebugSession` → `Secret Redaction Gate` → `build_reproducer_bundle`).
