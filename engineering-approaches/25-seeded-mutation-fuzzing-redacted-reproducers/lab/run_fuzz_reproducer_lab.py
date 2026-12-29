#!/usr/bin/env python3
"""Standalone lab: seeded MCP tools/call fuzzing + redacted reproducer export."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from mcp_vulnerabilities.probe import (
    McpMutationFuzzer,
    ProtocolDebugSession,
    StdioTransport,
    build_reproducer_bundle,
)

SERVER_SCRIPT = Path(__file__).resolve().parent / "mock_secret_mcp_server.py"

SYNTHETIC_SECRET_SUBSTRINGS = (
    "MIIEowIBAAKCAQEA0000SYNTHETICTESTKEY0000",
    "eyJhbGciOiJIUzI1NiJ9.SYNTHETIC.SIG",
    "hunter2",
    "synthetic-key-value-0001",
    "ghp_1234567890abcdefghijklmnop",
    "AKIAIOSFODNN7EXAMPLE",
    "sk-test1234567890abcdef",
    "outbound-secret-token-9999",
)


def main() -> int:
    transport = StdioTransport(sys.executable, [str(SERVER_SCRIPT)])
    session = ProtocolDebugSession(
        transport,
        transport_type="stdio",
        target=f"stdio://{SERVER_SCRIPT.name}",
    )

    session.start()
    try:
        session.initialize_and_discover(timeout=3.0)
        print(f"Discovered server: {session.server_info.get('name')} ({len(session.tools)} tool)")

        # Verify deterministic case generation (same seed -> identical cases; different seed -> different)
        f1 = McpMutationFuzzer(seed=1337, max_cases=14, max_string_length=256, timeout_per_case=2.0)
        f2 = McpMutationFuzzer(seed=1337, max_cases=14, max_string_length=256, timeout_per_case=2.0)
        f_other = McpMutationFuzzer(seed=9999, max_cases=14, max_string_length=256, timeout_per_case=2.0)

        cases_a = f1.generate_cases(session.tools)
        cases_b = f2.generate_cases(session.tools)
        cases_c = f_other.generate_cases(session.tools)
        assert [c.to_dict(sanitized=False) for c in cases_a] == [c.to_dict(sanitized=False) for c in cases_b]
        assert [c.request for c in cases_a] != [c.request for c in cases_c]
        print(f"Determinism check passed: seed=1337 generated {len(cases_a)} reproducible cases")
        print(f"Categories covered: {sorted({c.category for c in cases_a})}")

        # Interactive tools/call carrying a synthetic secret in outbound arguments
        session.send_and_receive(
            {
                "jsonrpc": "2.0",
                "id": session.next_request_id(),
                "method": "tools/call",
                "params": {
                    "name": "query_records",
                    "arguments": {
                        "query": "health",
                        "limit": 5,
                        "api_key": "outbound-secret-token-9999",
                    },
                },
            },
            timeout=3.0,
        )

        # Run seeded fuzzer over the active transport (session owns start/stop)
        report = f1.run(
            session.transport,
            session.tools,
            target=f"stdio://{SERVER_SCRIPT.name}",
            transport_type="stdio",
            start_transport=False,
            stop_transport=False,
        )
        print(f"Campaign counts: {report.counts}")

        bundle = build_reproducer_bundle(
            report,
            trace_frames=session.get_frames(sanitized=True),
        )
    finally:
        session.stop()

    serialized = json.dumps(bundle, indent=2, allow_nan=False)
    for leaked in SYNTHETIC_SECRET_SUBSTRINGS:
        assert leaked not in serialized, f"Secret leaked in reproducer bundle: {leaked}"

    redacted_hits = serialized.count("***REDACTED***")
    print(f"Bundle schema: {bundle['schema']}")
    print(f"Trace frames included: {len(bundle.get('trace_frames', []))}")
    print(f"Redaction check passed: 0 raw secrets leaked, {redacted_hits} '***REDACTED***' markers inserted")

    # Print one redacted error finding as sample output
    sample_error = next((f for f in bundle["findings"] if f["status"] == "error"), None)
    if sample_error is not None:
        print("Sample redacted finding:")
        print(json.dumps(sample_error, indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
