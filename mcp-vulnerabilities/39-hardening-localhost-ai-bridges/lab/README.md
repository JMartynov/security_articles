# Lab — Hardening Localhost AI Bridges (`bridge_probe_lab.py`)

This lab demonstrates on ephemeral `127.0.0.1` ports why loopback binding alone fails against browser-mediated attacks and how the 6-gate defense-in-depth pattern in `mcp_vulnerabilities.daemon.bridge.BridgeDaemon` blocks each vector.

## What `bridge_probe_lab.py` Tests

1. **Naive Loopback Contrast:** Starts an insecure `127.0.0.1` HTTP server with `Access-Control-Allow-Origin: *` and no `Host`/`Origin`/token validation; confirms a cross-origin + DNS-rebound `POST /run` receives `200 OK`.
2. **Gate 1 (Loopback Bind Invariant):** Confirms `BridgeDaemon(host="0.0.0.0")` raises `ValueError`.
3. **Gate 2 (Strict `Origin` Tuple & Explicit Allowlist):** Rejects `https://evil.example.com`, `http://localhost:3000.evil.com`, and `http://127.0.0.1:8080@evil.com` with `403 Forbidden` + `Vary: Origin`, while allowing `https://jmartynov.github.io` by default; also verifies `resolve_bridge_origins` returns `[]` for `--cors-origins ""` (fail-closed).
4. **Gate 3 (DNS Rebinding `Host` Validation):** Rejects `Host: attacker.example.com:<port>`, `[::1]evil.com`, and missing HTTP/1.1 `Host` headers with `403 Forbidden` (`invalid host header`), while permitting `[::1]:<port>`.
5. **Gate 4 (`X-MCP-Bridge-Token` Auth):** Confirms missing token on `POST /api/v1/debugger/session/start` returns `401 Unauthorized`.
6. **Gate 5 (`allow_stdio_spawn` & `_challenge_allowed`):** Confirms `stdio` spawn fails closed (`403`) by default, `/api/v1/auth/challenge` returns `403` when `allow_stdio_spawn=True` runs with wildcard origins, and pinned non-wildcard origins (`https://app.example.com`) + valid token cleanly execute and tear down a harmless mock MCP `stdio` handshake.

## Running Locally

```bash
python3 /path/to/lab/bridge_probe_lab.py
```

*(Requires `mcp-vulnerabilities` installed or on `PYTHONPATH`.)*
