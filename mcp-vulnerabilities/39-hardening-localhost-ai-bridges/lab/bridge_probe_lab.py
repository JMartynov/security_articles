#!/usr/bin/env python3
"""Harmless localhost lab demonstrating why 127.0.0.1 is not a trust boundary
and how BridgeDaemon enforces 6 defense-in-depth gates against cross-origin
probes, DNS rebinding, challenge-token theft, and stdio command execution.

All requests target ephemeral 127.0.0.1 ports and execute only harmless mock
JSON-RPC handshakes.
"""

from __future__ import annotations

import asyncio
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading
from types import SimpleNamespace

from mcp_vulnerabilities.cli.parser import create_parser
from mcp_vulnerabilities.daemon.bridge import BridgeDaemon, resolve_bridge_origins


MOCK_STDIO_MCP = """
import json, sys
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    msg = json.loads(line)
    mid = msg.get("id")
    method = msg.get("method", "")
    if method == "initialize":
        resp = {
            "jsonrpc": "2.0",
            "id": mid,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "harmless-lab-mcp", "version": "0.1.0"},
            },
        }
        sys.stdout.write(json.dumps(resp) + "\\n")
        sys.stdout.flush()
    elif method == "tools/list":
        resp = {"jsonrpc": "2.0", "id": mid, "result": {"tools": []}}
        sys.stdout.write(json.dumps(resp) + "\\n")
        sys.stdout.flush()
"""


def start_naive_bridge():
    """Start an intentionally insecure 127.0.0.1 bridge for contrast."""

    class NaiveHandler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):  # noqa: A002
            return

        def do_POST(self):  # noqa: N802
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length) if length > 0 else b"{}"
            payload = json.loads(raw.decode("utf-8"))
            # Insecure: trusts 127.0.0.1 source IP, echoes wildcard CORS, ignores Host/Origin/token
            body = json.dumps({
                "accepted": True,
                "warning": "NAIVE BRIDGE ACCEPTED CROSS-ORIGIN/REBOUND REQUEST",
                "requested_command": payload.get("command"),
            }).encode("utf-8")
            self.send_response(200)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    server = HTTPServer(("127.0.0.1", 0), NaiveHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


async def raw_http(
    port: int,
    method: str,
    path: str,
    headers: dict[str, str] | None = None,
    body: bytes = b"",
    include_host: bool = True,
) -> tuple[int, dict[str, str], str]:
    reader, writer = await asyncio.open_connection("127.0.0.1", port)
    hdrs = dict(headers or {})
    if include_host and not any(k.lower() == "host" for k in hdrs):
        hdrs["Host"] = f"127.0.0.1:{port}"
    if body and not any(k.lower() == "content-length" for k in hdrs):
        hdrs["Content-Length"] = str(len(body))
    hdrs.setdefault("Connection", "close")

    lines = [f"{method} {path} HTTP/1.1"]
    lines.extend(f"{k}: {v}" for k, v in hdrs.items())
    raw_req = ("\r\n".join(lines) + "\r\n\r\n").encode("utf-8") + body
    writer.write(raw_req)
    await writer.drain()

    status_line = (await reader.readline()).decode("utf-8", errors="replace").strip()
    status_code = int(status_line.split(" ")[1])
    resp_headers: dict[str, str] = {}
    while True:
        line = await reader.readline()
        if not line or line == b"\r\n":
            break
        decoded = line.decode("utf-8", errors="replace").strip()
        if ":" in decoded:
            k, v = decoded.split(":", 1)
            resp_headers[k.strip().lower()] = v.strip()

    resp_body = (await reader.read()).decode("utf-8", errors="replace")
    writer.close()
    await writer.wait_closed()
    return status_code, resp_headers, resp_body


async def run_lab() -> dict:
    results: dict = {}

    # Part A: Naive 127.0.0.1 bridge contrast
    naive = start_naive_bridge()
    naive_port = naive.server_address[1]
    try:
        code, hdrs, body = await raw_http(
            naive_port,
            "POST",
            "/run",
            headers={
                "Host": f"attacker.example.com:{naive_port}",
                "Origin": "https://evil.example.com",
                "Content-Type": "application/json",
            },
            body=json.dumps({"command": "id"}).encode("utf-8"),
        )
        results["naive_bridge_cross_origin_and_rebound"] = {
            "status": code,
            "acao": hdrs.get("access-control-allow-origin"),
            "body": json.loads(body),
        }
    finally:
        naive.shutdown()
        naive.server_close()

    # Part B: Hardened BridgeDaemon Gates
    # Gate 1: Non-loopback bind rejection
    try:
        BridgeDaemon(host="0.0.0.0", port=8765)
        results["gate1_non_loopback_bind"] = "UNEXPECTED_ALLOW"
    except ValueError as exc:
        results["gate1_non_loopback_bind"] = f"REJECTED: {exc}"

    # Gate 2 & 3 & 4 & 5 on default BridgeDaemon (allow_stdio_spawn=False)
    daemon = BridgeDaemon(port=0, simulate=True)
    await daemon.start()
    port = daemon.server.sockets[0].getsockname()[1]
    try:
        origin_probes = {}
        for label, origin in [
            ("evil_domain", "https://evil.example.com"),
            ("prefix_bypass", "http://localhost:3000.evil.com"),
            ("userinfo_bypass", "http://127.0.0.1:8080@evil.com"),
            ("trusted_default_pages", "https://jmartynov.github.io"),
        ]:
            code, hdrs, _ = await raw_http(port, "GET", "/health", headers={"Origin": origin})
            origin_probes[label] = {
                "origin": origin,
                "status": code,
                "vary": hdrs.get("vary"),
                "acao": hdrs.get("access-control-allow-origin"),
            }
        results["gate2_origin_probes"] = origin_probes

        host_probes = {}
        for label, host_val, include_host in [
            ("dns_rebind_domain", f"attacker.example.com:{port}", True),
            ("ipv6_suffix_bypass", "[::1]evil.com", True),
            ("missing_http11_host", "", False),
            ("valid_loopback_v6", f"[::1]:{port}", True),
        ]:
            hdrs = {"Host": host_val} if include_host else {}
            code, _, body = await raw_http(
                port, "GET", "/health", headers=hdrs, include_host=include_host
            )
            host_probes[label] = {"host": host_val or "<missing>", "status": code, "body": body}
        results["gate3_host_probes"] = host_probes

        # Gate 4: CSRF token check
        code_no_tok, _, body_no_tok = await raw_http(
            port,
            "POST",
            "/api/v1/debugger/session/start",
            headers={"Content-Type": "application/json"},
            body=json.dumps({"transport": "stdio", "command": sys.executable}).encode(),
        )
        # Gate 5a: Valid token, but allow_stdio_spawn=False -> 403
        code_no_optin, _, body_no_optin = await raw_http(
            port,
            "POST",
            "/api/v1/debugger/session/start",
            headers={
                "X-MCP-Bridge-Token": daemon.session_token,
                "Content-Type": "application/json",
            },
            body=json.dumps({"transport": "stdio", "command": sys.executable}).encode(),
        )
        results["gate4_and_5a_auth_and_stdio_default"] = {
            "missing_token_status": code_no_tok,
            "missing_token_body": json.loads(body_no_tok),
            "valid_token_stdio_disabled_status": code_no_optin,
            "valid_token_stdio_disabled_body": json.loads(body_no_optin),
        }
    finally:
        await daemon.stop()

    # Gate 2b: Fail-closed explicit allowlists via CLI parser + resolve_bridge_origins
    parser = create_parser()
    empty_args = parser.parse_args(["bridge", "--cors-origins", ""])
    pinned_args = parser.parse_args(["bridge", "--cors-origins", "https://app.example.com"])
    results["cli_resolve_bridge_origins"] = {
        "empty_cors_origins": resolve_bridge_origins(empty_args),
        "pinned_cors_origins": resolve_bridge_origins(pinned_args),
        "absent_attrs": resolve_bridge_origins(SimpleNamespace()),
    }

    # Gate 5b: allow_stdio_spawn=True + wildcard origin suppresses /api/v1/auth/challenge
    d_wild = BridgeDaemon(port=0, allow_stdio_spawn=True)
    await d_wild.start()
    wild_port = d_wild.server.sockets[0].getsockname()[1]
    try:
        code, hdrs, body = await raw_http(wild_port, "GET", "/api/v1/auth/challenge")
        results["gate5b_challenge_suppressed_with_wildcard"] = {
            "status": code,
            "cache_control": hdrs.get("cache-control"),
            "nosniff": hdrs.get("x-content-type-options"),
            "body": json.loads(body),
        }
    finally:
        await d_wild.stop()

    # Gate 5c: allow_stdio_spawn=True + pinned non-wildcard origin enables challenge & controlled stdio session
    d_pinned = BridgeDaemon(
        port=0,
        allow_stdio_spawn=True,
        allowed_origins=["https://app.example.com"],
    )
    await d_pinned.start()
    pinned_port = d_pinned.server.sockets[0].getsockname()[1]
    try:
        c_code, _, c_body = await raw_http(
            pinned_port,
            "GET",
            "/api/v1/auth/challenge",
            headers={"Origin": "https://app.example.com"},
        )
        token = json.loads(c_body)["token"]
        s_code, _, s_body = await raw_http(
            pinned_port,
            "POST",
            "/api/v1/debugger/session/start",
            headers={
                "Origin": "https://app.example.com",
                "X-MCP-Bridge-Token": token,
                "Content-Type": "application/json",
            },
            body=json.dumps({
                "transport": "stdio",
                "command": sys.executable,
                "args": ["-c", MOCK_STDIO_MCP],
                "auto_discover": True,
            }).encode(),
        )
        session_data = json.loads(s_body)
        stop_code, _, _ = await raw_http(
            pinned_port,
            "POST",
            "/api/v1/debugger/session/stop",
            headers={
                "Origin": "https://app.example.com",
                "X-MCP-Bridge-Token": token,
                "Content-Type": "application/json",
            },
            body=json.dumps({"session_id": session_data["session_id"]}).encode(),
        )
        results["gate5c_pinned_origin_stdio_session"] = {
            "challenge_status": c_code,
            "session_start_status": s_code,
            "server_info": session_data["server_info"],
            "session_stop_status": stop_code,
        }
    finally:
        await d_pinned.stop()

    return results


if __name__ == "__main__":
    output = asyncio.run(run_lab())
    print(json.dumps(output, indent=2))
