# Scenario Report — Article N01: Why 127.0.0.1 Is Not a Trust Boundary: Locking Down Localhost AI Bridges

> **Verified on:** `2026-12-27` inside an isolated zero-mount Lima VM (`lab-n01`) using [`JMartynov/labrunner`](https://github.com/JMartynov/labrunner).

---

## 1. Isolated Environment & Package Resolution

| Property | Verified Value |
|---|---|
| **Lima VM Spec** | `LimaSpec(name="lab-n01", arch="aarch64", vm_type="vz", mounts=[], ephemeral=True)` |
| **Guest OS Kernel** | `Linux lima-lab-n01 6.8.0-147-generic #147-Ubuntu SMP PREEMPT_DYNAMIC Thu Sep 24 11:39:52 UTC 2026 aarch64` |
| **Guest Python** | `Python 3.12.3` inside `/tmp/venv` |
| **PyPI Check (`mcp-vulnerabilities`)** | `1.8.33` (`hasattr(BridgeDaemon, '_is_valid_host') == False`, `hasattr(BridgeDaemon, '_challenge_allowed') == False`) |
| **Reinstalled Package Under Test** | `mcp-vulnerabilities==1.8.33` from `git+https://github.com/JMartynov/mcp-vulnerabilities.git@main` (`commit_id: 7f007729ce856c393e6bb8a05119f207a3c2f4b0`) |
| **Dependency Installed** | `mcp-fingerprints-1.6.8`, `aiohttp-3.14.5`, `rich-15.0.0`, `pyyaml-6.0.5`, `ruamel.yaml-0.19.1`, `tomlkit-0.15.3` |

> **Version note:** PyPI `1.8.33` already ships `--allowed-origin`, `_is_valid_origin` (`_explicit_origins`), and `resolve_bridge_origins`, whereas post-`v1.8.33` `main` (`7f007729`) adds `_is_valid_host`, `_parse_origin`, `allow_stdio_spawn`, and `_challenge_allowed`. The scenario explicitly checked PyPI first (`1.8.33 False False`) and then installed `@main` (`7f007729ce856c393e6bb8a05119f207a3c2f4b0`) inside `/tmp/venv` to verify all six gates end-to-end.

---

## 2. Reproducible Scenario Scripts

- Scenario orchestrator: [`lab/run_n01_scenario.py`](lab/run_n01_scenario.py)
- Loopback probe suite: [`lab/bridge_probe_lab.py`](lab/bridge_probe_lab.py)
- Full raw JSON transcript: [`lab/scenario_outputs.json`](lab/scenario_outputs.json)

---

## 3. Exact Commands & Observed Outputs

### 3.1 CLI Version, Help & Non-Loopback Bind Rejection

```bash
$ /tmp/venv/bin/mcp-vuln --version
mcp-vuln 1.8.33

$ /tmp/venv/bin/mcp-vuln bridge --help
usage: mcp-vuln bridge [-h] [--port PORT] [--host HOST]
                       [--cors-origins CORS_ORIGINS] [--simulate]
                       [--allowed-origin ALLOWED_ORIGIN] [--no-auth]
                       [--open-browser]

options:
  -h, --help            show this help message and exit
  --port PORT           Local TCP port to bind.
  --host HOST           Host address to bind.
  --cors-origins CORS_ORIGINS
                        Comma-separated list of allowed CORS origins.
  --simulate, --mock    Run in simulated demonstration mode emitting synthetic
                        progress events.
  --allowed-origin ALLOWED_ORIGIN
                        Additional CORS allowed origin URL.
  --no-auth             Disable session token requirement (for local testing).
  --open-browser        Automatically open docs/index.html in default browser
                        on launch.

$ /tmp/venv/bin/mcp-vuln bridge --host 0.0.0.0
Security error: Bridge daemon must bind to loopback address (127.0.0.1 or ::1).
[exit code: 2]
```

### 3.2 Live Bridge Process & `curl` Cross-Origin / DNS Rebinding / Challenge Probes

```text
$ mcp-vuln bridge --host 0.0.0.0
Security error: Bridge daemon must bind to loopback address (127.0.0.1 or ::1).
[exit code: 2]

$ python -m mcp_vulnerabilities.daemon.bridge --port 18765 --allow-stdio-spawn &
$ curl -s -i http://127.0.0.1:18765/api/v1/auth/challenge | head -n 6
HTTP/1.1 403 Forbidden
Content-Length: 172
Content-Type: application/json
Connection: close
Vary: Origin
X-Content-Type-Options: nosniff

$ python -m mcp_vulnerabilities.daemon.bridge --port 18766 --allow-stdio-spawn --allowed-origins https://app.example.com &
$ curl -s -o /dev/null -w 'prefix_spoof=%{http_code}\n' -H 'Origin: http://localhost:3000.evil.com' http://127.0.0.1:18766/health
prefix_spoof=403
$ curl -s -o /dev/null -w 'dns_rebind=%{http_code}\n' -H 'Host: evil.com:18766' http://127.0.0.1:18766/health
dns_rebind=403
$ curl -s -o /dev/null -w 'pinned_origin_challenge=%{http_code}\n' -H 'Origin: https://app.example.com' http://127.0.0.1:18766/api/v1/auth/challenge
pinned_origin_challenge=200
```

### 3.3 Full Loopback Probe Output (`/tmp/venv/bin/python /tmp/work/bridge_probe_lab.py`)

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
      "host": "attacker.example.com:41889",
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
      "host": "[::1]:41889",
      "status": 200,
      "body": "{\"status\": \"ok\", \"version\": \"1.8.33\", \"clients_detected\": 24, \"os\": \"linux\"}"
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

---

## 4. Captured Terminal Screenshots & Diagram Assets

1. **Live CLI & `curl` Guardrail Probes:** [`img/bridge-cli-guardrails.png`](img/bridge-cli-guardrails.png) ([`img/bridge-cli-guardrails.svg`](img/bridge-cli-guardrails.svg))
   - Command rendered on screenshot: `bash /tmp/work/live_curl_demo.sh` (explicitly printing `$ mcp-vuln bridge --host 0.0.0.0`, `$ python -m mcp_vulnerabilities.daemon.bridge ...`, and all `$ curl ...` invocations).
2. **Six-Gate Probe Summary:** [`img/bridge-probe-lab.png`](img/bridge-probe-lab.png) ([`img/bridge-probe-lab.svg`](img/bridge-probe-lab.svg))
   - Command rendered on screenshot: `$ /tmp/venv/bin/python /tmp/work/bridge_probe_lab.py`.
3. **Architecture Diagram:** [`img/bridge-origin-gate.png`](img/bridge-origin-gate.png) ([`img/bridge-origin-gate.svg`](img/bridge-origin-gate.svg))

---

## 5. Mandatory Cleanup Verification

- Temporary staging directory `/tmp/lab-n01-stage` removed.
- Ephemeral VM `lab-n01` deleted (`limactl delete -f lab-n01`).
- `limactl list` verified: `No instance found`.
