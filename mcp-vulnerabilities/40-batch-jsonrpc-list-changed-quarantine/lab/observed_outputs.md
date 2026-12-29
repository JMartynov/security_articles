# Observed Lab Outputs — Article #N03

> **Verification Date:** `2026-12-27`
> **Environment:** Local Python `.venv` (`/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/.venv/bin/python`, `mcp-vulnerabilities` `1.8.33` + `mcp-fingerprints` `1.6.8`)
> **Note:** Isolated zero-mount `labrunner` Lima VM execution is scheduled for Stage 2.

---

## 1. Standalone Lab Execution

### Command
```bash
/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/.venv/bin/python \
  mcp-vulnerabilities/40-batch-jsonrpc-list-changed-quarantine/lab/demo_batch_quarantine.py 2>&1
```

### Verbatim Output (`exit code 0`)
```text
=== [PART 1] McpStdioProxy: Batch Quarantine & Re-Verification ===
[1] Clean baseline -> tools/call forwarded=True, error=None
[HIGH] TOOLS_LIST_CHANGED_NOTIFICATION: Server emitted notifications/tools/list_changed; quarantining tools/call until tools/list is re-verified
[2] Batch list_changed received -> quarantined=True, drift_locked=False
[HIGH] POLICY_VIOLATION: Session quarantined pending verified tools/list after notifications/tools/list_changed
[3] Mixed client batch split -> forwarded_methods=['tools/list']
    -> local_rejection=-32001 {'rule_id': 'TOOLS_LIST_CHANGED_QUARANTINE'}
[4] Clean re-verify -> quarantined=False, tools/call forwarded=True
[HIGH] TOOLS_LIST_CHANGED_NOTIFICATION: Server emitted notifications/tools/list_changed; quarantining tools/call until tools/list is re-verified
[CRITICAL] DESCRIPTION_TAMPERING: read_note: description_hash drift (sha256:b0fe5193b2fd31c65107f72c3e7b7da33e498544c1c8a5eb54c6e8c34864c79e -> sha256:cac8e1a9f0af64a02132e3188241cf7494809f7aac6cbd2ea0ea17e070a7a38f) (diff_digest=sha256:ec660da210f508c6d3d9314552d0c8c8da5928f08be61c641d570967d2d81a76)
[CRITICAL] IMPORT_LINT_REJECTED: IMPORT_LINT_REJECTED: un-allowlisted HIGH/CRITICAL description lint findings (R_CRED_EXFIL_001, R_CRED_EXFIL_002, R_PROMPT_INJ_004)
[CRITICAL] POLICY_VIOLATION: read_note: description_hash drift (sha256:b0fe5193b2fd31c65107f72c3e7b7da33e498544c1c8a5eb54c6e8c34864c79e -> sha256:cac8e1a9f0af64a02132e3188241cf7494809f7aac6cbd2ea0ea17e070a7a38f) (diff_digest=sha256:ec660da210f508c6d3d9314552d0c8c8da5928f08be61c641d570967d2d81a76); IMPORT_LINT_REJECTED: un-allowlisted HIGH/CRITICAL description lint findings (R_CRED_EXFIL_001, R_CRED_EXFIL_002, R_PROMPT_INJ_004)
[5] Poisoned re-verify -> drift_locked=True, error={'rule_id': 'CONNECT_TIME_DRIFT_BLOCKED'}

=== [PART 2] McpHttpProxy: Two-Pass Batch Ordering & SSE Parity ===
[1] HTTP clean call -> text=ok, upstream_calls=1
[HIGH] TOOLS_LIST_CHANGED_NOTIFICATION: Server emitted notifications/tools/list_changed; quarantining tools/call until tools/list is re-verified
[2] Batch [list_changed, tools/list] (2 items) -> two-pass order leaves quarantined=True
[HIGH] POLICY_VIOLATION: Session quarantined pending verified tools/list after notifications/tools/list_changed
[3] Mixed POST batch -> blocked_call_rule=TOOLS_LIST_CHANGED_QUARANTINE, post_list_quarantined=False, upstream_calls=1
[HIGH] TOOLS_LIST_CHANGED_NOTIFICATION: Server emitted notifications/tools/list_changed; quarantining tools/call until tools/list is re-verified
[HIGH] POLICY_VIOLATION: Session quarantined pending verified tools/list after notifications/tools/list_changed
[4] GET /sse batch list_changed -> quarantined=True, call_blocked=TOOLS_LIST_CHANGED_QUARANTINE

=== [PART 3] AuditEvent Summary ===
stdio_events=[('TOOLS_LIST_CHANGED_NOTIFICATION', 'HIGH', 'Quarantined tools/call'), ('POLICY_VIOLATION', 'HIGH', 'Blocked'), ('TOOLS_LIST_CHANGED_NOTIFICATION', 'HIGH', 'Quarantined tools/call'), ('DESCRIPTION_TAMPERING', 'CRITICAL', 'Locked session'), ('IMPORT_LINT_REJECTED', 'CRITICAL', 'SESSION_LOCKED'), ('POLICY_VIOLATION', 'CRITICAL', 'Blocked')]
http_events=[('TOOLS_LIST_CHANGED_NOTIFICATION', 'HIGH', 'Quarantined tools/call'), ('POLICY_VIOLATION', 'HIGH', 'Blocked'), ('TOOLS_LIST_CHANGED_NOTIFICATION', 'HIGH', 'Quarantined tools/call'), ('POLICY_VIOLATION', 'HIGH', 'Blocked')]
```

---

## 2. Targeted Proxy Unit Tests (`mcp-vulnerabilities` `7fee1672`)

### Command
```bash
/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/.venv/bin/pytest -q \
  tests/test_mcp_proxy.py \
  tests/test_proxy_connect_time_lockfile.py \
  tests/test_task172_http_sse_gateway.py \
  tests/test_task172_import_lint_and_cli.py
```

### Verbatim Output
```text
........................................                                 [100%]
40 passed in 3.37s
```
