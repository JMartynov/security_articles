# Observed Lab Outputs — Article N10 (Stage 1 Local Verification)

- **Date:** `2026-12-29`
- **Source Repo:** `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities` (`v1.8.40`, commit `ca16124c`)

## 1. Upstream Unit & ATDD Suite

Command:
```bash
cd /Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities && .venv/bin/pytest tests/test_protocol_debugger_and_fuzzer.py -q
```

Observed output:
```text
........................                                                 [100%]
24 passed in 8.91s
```

## 2. Standalone Redacted Reproducer Lab (`lab/run_fuzz_reproducer_lab.py`)

Command:
```bash
cd /Users/ivan/.gemini/antigravity/scratch/security_articles/engineering-approaches/25-seeded-mutation-fuzzing-redacted-reproducers && /Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/.venv/bin/python lab/run_fuzz_reproducer_lab.py
```

Observed output:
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
  "latency_ms": 0.082,
  "timestamp": "2026-12-29T21:22:23.436680+00:00",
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
