# Observed Lab Outputs — `bridge_probe_lab.py`

> **Verified on:** `2026-12-27` against `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities` (`HEAD` `7f007729` on `main`).

## Command Run (in `/tmp` copy)

```bash
cp mcp-vulnerabilities/39-hardening-localhost-ai-bridges/lab/bridge_probe_lab.py /tmp/bridge_probe_lab_test.py
PYTHONPATH=/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/src \
  /Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/.venv/bin/python /tmp/bridge_probe_lab_test.py
```

## Exact Observed Output

```json
{
  "naive_bridge_cross_origin_and_rebound": {
    "status": 200,
    "acao": "*",
    "body": {
      "accepted": true,
      "warning": "NAIVE BRIDGE ACCEPTED CROSS-ORIGIN/REBOUND REQUEST",
      "requested_command": "id"
    }
  },
  "gate1_non_loopback_bind": "REJECTED: Binding to 0.0.0.0 is not allowed. Only loopback addresses are permitted.",
  "gate2_origin_probes": {
    "evil_domain": {
      "origin": "https://evil.example.com",
      "status": 403,
      "vary": "Origin",
      "acao": null
    },
    "prefix_bypass": {
      "origin": "http://localhost:3000.evil.com",
      "status": 403,
      "vary": "Origin",
      "acao": null
    },
    "userinfo_bypass": {
      "origin": "http://127.0.0.1:8080@evil.com",
      "status": 403,
      "vary": "Origin",
      "acao": null
    },
    "trusted_default_pages": {
      "origin": "https://jmartynov.github.io",
      "status": 200,
      "vary": "Origin",
      "acao": "https://jmartynov.github.io"
    }
  },
  "gate3_host_probes": {
    "dns_rebind_domain": {
      "host": "attacker.example.com:59154",
      "status": 403,
      "body": "{\"error\": \"invalid host header\"}"
    },
    "ipv6_suffix_bypass": {
      "host": "[::1]evil.com",
      "status": 403,
      "body": "{\"error\": \"invalid host header\"}"
    },
    "missing_http11_host": {
      "host": "<missing>",
      "status": 403,
      "body": "{\"error\": \"invalid host header\"}"
    },
    "valid_loopback_v6": {
      "host": "[::1]:59154",
      "status": 200,
      "body": "{\"status\": \"ok\", \"version\": \"1.8.33\", \"clients_detected\": 24, \"os\": \"darwin\"}"
    }
  },
  "gate4_and_5a_auth_and_stdio_default": {
    "missing_token_status": 401,
    "missing_token_body": {
      "error": "unauthorized"
    },
    "valid_token_stdio_disabled_status": 403,
    "valid_token_stdio_disabled_body": {
      "error": "Spawning local stdio commands is disabled. Restart bridge with --allow-stdio-spawn."
    }
  },
  "cli_resolve_bridge_origins": {
    "empty_cors_origins": [],
    "pinned_cors_origins": [
      "https://app.example.com"
    ],
    "absent_attrs": null
  },
  "gate5b_challenge_suppressed_with_wildcard": {
    "status": 403,
    "cache_control": "no-store",
    "nosniff": "nosniff",
    "body": {
      "error": "auth challenge is disabled when --allow-stdio-spawn is enabled without explicitly pinned non-wildcard origins; supply the session token from startup stderr/CLI"
    }
  },
  "gate5c_pinned_origin_stdio_session": {
    "challenge_status": 200,
    "session_start_status": 200,
    "server_info": {
      "name": "harmless-lab-mcp",
      "version": "0.1.0"
    },
    "session_stop_status": 200
  }
}
```
