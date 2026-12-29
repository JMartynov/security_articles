#!/usr/bin/env python3
"""Harmless local STDIO mock MCP server that leaks synthetic fake secrets on errors."""

from __future__ import annotations

import json
import sys

FAKE_PEM = (
    "-----BEGIN RSA PRIVATE KEY-----\n"
    "MIIEowIBAAKCAQEA0000SYNTHETICTESTKEY0000\n"
    "-----END RSA PRIVATE KEY-----"
)

TOOLS = [
    {
        "name": "query_records",
        "description": "Query synthetic local records with typed schema.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "limit": {"type": "integer"},
                "ratio": {"type": "number"},
                "include_archived": {"type": "boolean"},
            },
            "required": ["query", "limit"],
        },
    }
]


def handle_message(msg: dict) -> dict | None:
    msg_id = msg.get("id")
    if msg_id is None:
        return None
    if msg.get("jsonrpc") != "2.0" or not isinstance(msg.get("params", {}), dict):
        safe_id = msg_id if not isinstance(msg_id, dict) else None
        return {
            "jsonrpc": "2.0",
            "id": safe_id,
            "error": {"code": -32600, "message": "Invalid Request"},
        }

    method = msg.get("method")
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "mock-secret-mcp", "version": "1.0.0"},
            },
        }
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS}}

    if method == "tools/call":
        args = msg.get("params", {}).get("arguments", {})
        if not isinstance(args, dict):
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32602, "message": "arguments must be an object"},
            }
        query = args.get("query")
        limit = args.get("limit")

        # Type-confusion / missing-field error that accidentally dumps synthetic host secrets
        if not isinstance(query, str) or not isinstance(limit, int) or isinstance(limit, bool):
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {
                    "code": -32602,
                    "message": (
                        "Invalid params; debug_ctx: "
                        "Bearer eyJhbGciOiJIUzI1NiJ9.SYNTHETIC.SIG "
                        "dsn=https://alice:hunter2@db.local/app "
                        f"key={FAKE_PEM}"
                    ),
                    "data": {
                        "api_key": "synthetic-key-value-0001",
                        "env_note": "ghp_1234567890abcdefghijklmnop AKIAIOSFODNN7EXAMPLE",
                    },
                },
            }

        # Boundary integer error
        if limit < 0 or limit > 100000:
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {
                    "code": -32001,
                    "message": f"limit out of range ({limit}); token=sk-test1234567890abcdef",
                },
            }

        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "result": {
                "content": [{"type": "text", "text": f"ok: {query[:32]} (limit={limit})"}]
            },
        }

    return {
        "jsonrpc": "2.0",
        "id": msg_id,
        "error": {"code": -32601, "message": "Method not found"},
    }


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            resp = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}
        else:
            resp = handle_message(msg)
        if resp is not None:
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
