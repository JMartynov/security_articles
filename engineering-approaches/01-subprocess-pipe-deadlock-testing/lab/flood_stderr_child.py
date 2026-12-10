#!/usr/bin/env python3
"""Standalone child process that floods stderr before answering on stdout."""

import argparse
import json
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Flood stderr then serve one JSON-RPC line.")
    parser.add_argument("--bytes", type=int, default=256 * 1024, help="Stderr flood size in bytes.")
    args = parser.parse_args()

    sys.stderr.write("A" * args.bytes + "\n")
    sys.stderr.flush()

    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        req = json.loads(line)
        resp = {"jsonrpc": "2.0", "id": req.get("id", 1), "result": {"status": "ok"}}
        sys.stdout.write(json.dumps(resp) + "\n")
        sys.stdout.flush()
        break
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
