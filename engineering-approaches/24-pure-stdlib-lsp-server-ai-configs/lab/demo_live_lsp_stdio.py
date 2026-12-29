#!/usr/bin/env python3
"""Live subprocess lab: full JSON-RPC 2.0 handshake against `mcp-vuln lsp --stdio`.

Spawns the real CLI in a subprocess, sends Content-Length framed LSP messages:
  initialize -> initialized -> didOpen (with emoji before target) ->
  codeAction -> incremental didChange -> shutdown -> exit
and prints the verified diagnostics, UTF-16 ranges, and clean exit code.
"""

from __future__ import annotations

import gzip
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, BinaryIO


def write_frame(stream: BinaryIO, payload: dict[str, Any]) -> None:
    body = json.dumps(payload, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    stream.write(f"Content-Length: {len(body)}\r\n\r\n".encode("ascii") + body)
    stream.flush()


def read_frame(stream: BinaryIO) -> dict[str, Any] | None:
    headers: dict[str, str] = {}
    while True:
        raw_line = stream.readline()
        if not raw_line:
            return None if not headers else (_ for _ in ()).throw(EOFError("Unexpected EOF"))
        if raw_line in (b"\r\n", b"\n"):
            break
        name, value = raw_line.decode("ascii").rstrip("\r\n").split(":", 1)
        headers[name.strip().lower()] = value.strip()
    length = int(headers["content-length"])
    chunks: list[bytes] = []
    remaining = length
    while remaining > 0:
        chunk = stream.read(remaining)
        if not chunk:
            raise EOFError(f"Short read: expected {length}")
        chunks.append(chunk)
        remaining -= len(chunk)
    return json.loads(b"".join(chunks).decode("utf-8"))


def _resolve_cli_cmd(snapshot_path: Path) -> list[str]:
    cli = shutil.which("mcp-vuln")
    if cli:
        return [cli, "lsp", "--stdio", "--snapshot", str(snapshot_path)]
    return [sys.executable, "-m", "mcp_vulnerabilities.cli", "lsp", "--stdio", "--snapshot", str(snapshot_path)]


def main() -> None:
    advisory_snapshot = [
        {
            "id": "GHSA-demo-0001",
            "aliases": ["CVE-2025-99999"],
            "summary": "Demo command injection in @demo/vulnerable-mcp",
            "severity": [
                {
                    "type": "CVSS_V3",
                    "score": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H",
                }
            ],
            "affected": [
                {
                    "package": {"ecosystem": "npm", "name": "@demo/vulnerable-mcp"},
                    "ranges": [
                        {
                            "type": "SEMVER",
                            "events": [{"introduced": "0"}, {"fixed": "1.2.0"}],
                        }
                    ],
                }
            ],
        }
    ]

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        snap = tmp_dir / "advisories.json.gz"
        with gzip.open(snap, "wt", encoding="utf-8") as fh:
            json.dump(advisory_snapshot, fh)

        uri = (tmp_dir / "claude_desktop_config.json").as_uri()
        # Emoji "🚀" precedes the vulnerable package on line 0 (2 UTF-16 units vs 1 str char)
        doc_v1 = '{"mcpServers":{"🚀":{"command":"npx","args":["-y","@demo/vulnerable-mcp@1.0.0"]}}}'

        cmd = _resolve_cli_cmd(snap)
        env = os.environ.copy()
        proc = subprocess.Popen(
            cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=env,
        )
        assert proc.stdin and proc.stdout

        write_frame(proc.stdin, {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
        init_res = read_frame(proc.stdout)
        print("1. initialize:", json.dumps(init_res["result"]["capabilities"], separators=(",", ":")))

        write_frame(proc.stdin, {"jsonrpc": "2.0", "method": "initialized", "params": {}})
        write_frame(
            proc.stdin,
            {
                "jsonrpc": "2.0",
                "method": "textDocument/didOpen",
                "params": {"textDocument": {"uri": uri, "languageId": "json", "version": 1, "text": doc_v1}},
            },
        )
        open_diag = read_frame(proc.stdout)
        diag = open_diag["params"]["diagnostics"][0]
        print(f"2. didOpen diagnostic: code={diag['code']} severity={diag['severity']} range={diag['range']}")

        write_frame(
            proc.stdin,
            {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "textDocument/codeAction",
                "params": {"textDocument": {"uri": uri}, "range": diag["range"], "context": {"diagnostics": [diag]}},
            },
        )
        actions = read_frame(proc.stdout)["result"]
        upgrade = actions[0]
        edit = upgrade["edit"]["changes"][uri][0]
        print(f"3. codeAction[0]: title={upgrade['title']!r} isPreferred={upgrade['isPreferred']} edit={edit}")

        # Apply the exact UTF-16 TextEdit incrementally via didChange
        write_frame(
            proc.stdin,
            {
                "jsonrpc": "2.0",
                "method": "textDocument/didChange",
                "params": {
                    "textDocument": {"uri": uri, "version": 2},
                    "contentChanges": [{"range": edit["range"], "text": edit["newText"]}],
                },
            },
        )
        clean_diag = read_frame(proc.stdout)
        print(f"4. didChange diagnostics after quick-fix: {clean_diag['params']['diagnostics']}")

        write_frame(proc.stdin, {"jsonrpc": "2.0", "id": 3, "method": "shutdown"})
        shut_res = read_frame(proc.stdout)
        write_frame(proc.stdin, {"jsonrpc": "2.0", "method": "exit"})
        proc.stdin.close()
        rc = proc.wait(timeout=5)
        stderr_out = proc.stderr.read().decode("utf-8", errors="replace").strip() if proc.stderr else ""
        print(f"5. shutdown={shut_res['result']} exit_code={rc} stderr={stderr_out!r}")


if __name__ == "__main__":
    main()
