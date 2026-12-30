---
id: N10
title: "Fuzzing MCP tools/call Schemas Without Leaking Host Secrets in Reproducers"
directory: engineering-approaches/25-seeded-mutation-fuzzing-redacted-reproducers
audience: "P7: Offensive Security / AI Red Teamer (Secondary: P3: Application Security Engineer)"
target_length: "~1,850 words"
status: Ready
tools_mentioned:
  - JMartynov/mcp-vulnerabilities
  - JMartynov/mcp-fingerprints
substack_tags:
  - appsec
  - fuzzing
  - python
  - mcp-security
  - red-team
devto_tags:
  - security
  - python
  - testing
  - mcp
references_verified: 2026-12-29
---

# Fuzzing MCP `tools/call` Schemas Without Leaking Host Secrets in Reproducers

**TL;DR:**
- Unseeded fuzzing scripts fail to replay `tools/call` crashes reliably, while raw JSON-RPC dumps leak local tokens and PEM keys.
- Pairing a seeded schema fuzzer (`McpMutationFuzzer`), strict JSON-RPC frame correlation (`ProtocolDebugSession`), and linear-time redaction (`build_reproducer_bundle`) turns crashes into safe, replayable bug reports.
- Every finding exports as a sanitized `mcp-vulnerabilities/fuzz-report/v1` bundle ready for `pytest` regression gates and public issue trackers.

> *Author's Note: While building [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities)—an open-source MCP security scanner and OSV advisory database—I ran into a triage bottleneck: fuzzing `tools/call` handlers surfaced error dumps laced with local tokens and PEM blocks. Below is the seeded, redacted reproducer pipeline that held up in practice, and how it transfers to any JSON-RPC 2.0 test harness.*

Imagine an AI red teamer who finally triggers a repeatable `-32602` error or subprocess crash on an internal MCP server's `tools/call` endpoint. They open the captured JSON-RPC trace to file a bug report, only to find a `-----BEGIN RSA PRIVATE KEY-----` block, a `Bearer` header, and a `ghp_` token echoed in the server's error payload. Because the ad-hoc Python script was unseeded, they cannot guarantee the exact mutation sequence will fire twice—and they cannot attach the raw trace to a GitHub issue without burning credentials.

---

## 1. Why Unseeded Fuzzers and Raw Traces Fail Teams

Most MCP testing workflows break at the handoff between offensive discovery and AppSec remediation.

An interactive client like [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector) lets engineers step through handshakes manually, yet it does not fuzz `inputSchema` boundaries automatically. Static manifest scanners such as [snyk/agent-scan](https://github.com/snyk/agent-scan) and [cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner) inspect tool descriptions before runtime, yet they never exercise live `tools/call` parameter parsers.

To fill that gap, security engineers often reach for quick `curl` loops or unseeded Python scripts. Those scripts fail in two predictable ways:

- **Non-deterministic failures:** Without a fixed seed, a `type_confusion` or `boundary_number` bug that crashes a `stdio` server on Friday disappears when an engineer reruns the script on Monday.
- **Unredacted trace dumps:** Saving raw `stdout` or HTTP responses to disk captures environment secrets, session headers (`Mcp-Session-Id`), and database DSNs alongside the crash.

![Seeded MCP tools/call Fuzzing and Redacted Reproducer Pipeline](img/redacted-reproducer.png)

*Figure 1: Four-stage pipeline from deterministic `McpMutationFuzzer` generation through `ProtocolDebugSession` correlation and linear-time redaction into a shareable `fuzz-report/v1` bundle.*

---

## 2. Deterministic Seeded Mutation Across 7 Categories

Consider a `query_records` tool expecting `query: string` and `limit: integer`. Sending random bytes fails at the JSON parser before reaching the tool handler. Targeting top-level `inputSchema.properties` and JSON-RPC envelopes reaches handler logic while keeping every case replayable.

```python
from mcp_vulnerabilities.probe import McpMutationFuzzer

f1 = McpMutationFuzzer(seed=1337, max_cases=14, max_string_length=256)
f2 = McpMutationFuzzer(seed=1337, max_cases=14, max_string_length=256)

cases_a = f1.generate_cases(tools)
cases_b = f2.generate_cases(tools)
assert [c.to_dict(sanitized=False) for c in cases_a] == [c.to_dict(sanitized=False) for c in cases_b]
```

In [src/mcp_vulnerabilities/probe/fuzzer.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/probe/fuzzer.py) (as of `2026-12-29`, `v1.8.40`), `McpMutationFuzzer` uses a local `random.Random(self.seed)` instance instead of mutating global RNG state. It clamps bounds (`HARD_MAX_CASES = 500`, `HARD_MAX_STRING_LENGTH = 65536`, `HARD_MAX_TIMEOUT_SEC = 30.0`) so campaigns cannot exhaust memory or hang CI.

Across any discovered tool schema, `generate_cases()` builds deterministic `MutationCase` payloads across seven `MUTATION_CATEGORIES`:

- **`missing_field`:** Drops each property listed in `inputSchema.required` from the baseline arguments.
- **`extra_field`:** Injects unexpected keys such as `__unexpected_field__`, `__proto__`, `constructor`, or `extra_number`.
- **`type_confusion`:** Substitutes mismatched JSON types via `_wrong_type_value()` (e.g., `12345` for a `string`, or `"not-an-int"` for an `integer`).
- **`boundary_number`:** Samples extreme values (`0`, `-1`, `2147483647`, `-2147483648`, `9007199254740992`, `1e308`, `1e-308`).
- **`oversized_string`:** Pads string arguments to `max_string_length` characters (default `4096`, capped at `65536`).
- **`stealth_unicode_and_injection`:** Tests zero-width spaces (`\u200b`), bidi overrides (`\u202e`), null bytes (`\x00`), Cyrillic homoglyphs (`p\u0430ss`), and `[PROMPT_INJECTION_TEST_MARKER]`.
- **`malformed_envelope`:** Sends invalid JSON-RPC 2.0 envelopes (`"jsonrpc": "1.0"`, string `params`, missing `method`, or an object `id`).

After shuffling candidates with `rng.shuffle(candidates)`, the fuzzer slices up to `max_cases`. It reindexes each case as `fuzz-<seed>-<idx:04d>` with integer `id` `1000 + idx`, so sharing `seed=1337` replays the exact same sequence.

---

## 3. Correlating Frames Without Misattributing Crashes

Suppose a server emits an unsolicited progress notification right before a `stdio` pipe breaks on `id: 1004`. A naive harness that zips outbound requests with the next inbound line blames the wrong `MutationCase`. Worse, Python evaluates `True == 1` as `True`, so a boolean `id` can falsely match integer `1`.

`ProtocolDebugSession` in [src/mcp_vulnerabilities/probe/debugger.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/probe/debugger.py) prevents both errors across `StdioTransport`, `StreamableHttpTransport`, and `HttpSseTransport`:

- **Strict ID matching (`_rpc_ids_equal`):** Checks `type(expected) is type(actual)` before comparing values. Booleans never collide with integers.
- **Unsolicited and stale tagging:** Records non-matching frames as `direction="event"` with `correlation="unsolicited"` or `correlation="stale"`. It stores them in a bounded `collections.deque` (`max_frames` clamped to `[10, 5000]`) and keeps waiting until the matching `id` arrives or `TransportTimeoutError` fires.
- **Crash vs. validation bucketing:** `McpMutationFuzzer.run()` separates JSON-RPC error objects (`status="error"`, e.g., `-32602`) from transport disconnects. `_is_crash_error` maps `"exited unexpectedly"`, `"broken pipe"`, `"eof"`, and `"reset by peer"` to `status="crash"`.

Wrapping the transport in `try ... finally` guarantees `transport.stop()` runs even if `transport.start()` raises mid-setup. No orphaned `stdio` child processes linger after a failed run.

---

## 4. Redacting Secrets Without ReDoS

Suppose a crashing `tools/call` response dumps `dsn=https://alice:hunter2@db.local/app` alongside an inline RSA key. Before writing anything to disk, `build_reproducer_bundle(report, trace_frames)` calls `report.to_sanitized_dict()` and passes every frame through `sanitize_payload(obj, _depth=0)`.

Redaction runs in three layers:

1. **Key-name matching (`_is_secret_key`):** Case-insensitively matches keys containing `token`, `secret`, `password`, `api_key`, `authorization`, `bearer`, `cookie`, `credential`, `private_key`, `x-mcp-bridge-token`, or `mcp-session-id` (plus exact `key`, `auth`, `api`, or `*_key`/`*_auth` suffixes). Matched values are replaced wholesale with `"***REDACTED***"`.
2. **Inline pattern scrubbing (`_INLINE_SECRET_PATTERNS`):** Applies eight compiled regexes to string values. They redact `Bearer` tokens, `sk-`, `gh[pousr]_`, `github_pat_`, `AKIA`, `AIza`, `xox[baprs]-`, and `://user:pass@` URL credentials.
3. **Linear-time PEM block redaction (`_redact_pem_blocks`):** Scans for `"-----BEGIN "` ... `"PRIVATE KEY-----"` and matching `"-----END <label>-----"` markers using `str.find()` in $O(n)$ time.

Multi-line regexes like `-----BEGIN .*?PRIVATE KEY-----.*?-----END .*?-----` can trigger catastrophic backtracking (ReDoS, CWE-1333) on unclosed `"-----BEGIN "` prefixes. Using `str.find()` keeps scrubbing linear even on `"-----BEGIN " * 5000`, as verified in [tests/test_protocol_debugger_and_fuzzer.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/tests/test_protocol_debugger_and_fuzzer.py).

To prevent stack exhaustion on deeply nested payloads, `sanitize_payload` fails closed at `_depth > 20`. It returns `"<max_depth>"` instead of falling back to `repr()`.

---

## 5. Proof in the Lab, Tool Comparisons, and Honest Trade-Offs

To verify the pipeline end-to-end without relying on a local checkout, I ran a standalone lab inside an isolated, zero-mount Ubuntu Lima VM (`lab-n10`) with `mcp-vulnerabilities==1.8.40` installed from PyPI. A harmless local `stdio` mock server ([lab/mock_secret_mcp_server.py](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/25-seeded-mutation-fuzzing-redacted-reproducers/lab/mock_secret_mcp_server.py)) intentionally echoed synthetic secrets—a fake `RSA PRIVATE KEY`, `Bearer` token, `https://alice:hunter2@db.local/app` DSN, `api_key`, `ghp_`, `AKIA`, and `sk-` strings—whenever mutated `tools/call` inputs triggered validation errors.

```bash
/tmp/venv/bin/python /tmp/work/run_fuzz_reproducer_lab.py
```

![Terminal output of run_fuzz_reproducer_lab.py inside isolated Lima VM lab-n10](img/labrunner-redacted-reproducer.png)

*Figure 2: Isolated `lab-n10` VM execution (`mcp-vulnerabilities==1.8.40`, `seed=1337`) showing 14 deterministic cases across all 7 categories, 8 trace frames, 0 raw synthetic secrets leaked, and 39 `'***REDACTED***'` markers inserted in the exported `fuzz-report/v1` finding.*

### Where This Fits Among Existing MCP Tools

- **[modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector):** Ideal for interactive manual debugging of a single MCP server in a browser UI; does not generate seeded schema mutations or redact exported traces.
- **[snyk/agent-scan](https://github.com/snyk/agent-scan) and [cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner):** Strong for static manifest auditing and prompt-injection checks on tool metadata; they do not fuzz live `tools/call` handlers or correlate `ProtocolTraceFrame` sequences.
- **[JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) (`McpMutationFuzzer` + `ProtocolDebugSession`):** Bridges live `stdio`, `sse`, and `streamable_http` fuzzing with deterministic `seed` replay and automated redaction before export.

### Honest Limitations

- **Pattern and key-name redaction is defense-in-depth, not a complete DLP boundary:** Custom vendor token prefixes or high-entropy secrets embedded inside unstructured prose without matching `_is_secret_key` or `_INLINE_SECRET_PATTERNS` are not automatically scrubbed. Conversely, suffix rules (`*_key`, `api`) can over-redact benign fields like `public_key` or `api_version`.
- **Shallow schema mutation:** `McpMutationFuzzer` mutates top-level `inputSchema.properties` and JSON-RPC envelopes up to `500` cases; it is not a coverage-guided fuzzer and does not synthesize deep recursive `$ref` graphs.
- **Ring-buffer and path caveats:** `ProtocolDebugSession` retains at most `5,000` frames in memory unless streamed via `on_frame`, and exported bundles can still contain non-secret internal hostnames or local file paths inside tool arguments.

---

### Source Code & Reproducible Demo

* **Fuzzer, debugger & unit tests (`mcp-vulnerabilities`):** [src/mcp_vulnerabilities/probe/fuzzer.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/probe/fuzzer.py), [src/mcp_vulnerabilities/probe/debugger.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/probe/debugger.py), and [tests/test_protocol_debugger_and_fuzzer.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/tests/test_protocol_debugger_and_fuzzer.py)
* **Standalone fuzzing & redaction lab (`security_articles`):** [lab/mock_secret_mcp_server.py](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/25-seeded-mutation-fuzzing-redacted-reproducers/lab/mock_secret_mcp_server.py) and [lab/run_fuzz_reproducer_lab.py](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/25-seeded-mutation-fuzzing-redacted-reproducers/lab/run_fuzz_reproducer_lab.py)

## 6. Defenses & What to Do on Monday

- **Step 1 (5 mins — Stop the Bleed):** Inspect your most recent MCP crash log or GitHub issue attachment for unredacted `Authorization: Bearer` headers, `ghp_`/`sk-` tokens, URL credentials, or PEM blocks before sharing another reproducer.
- **Step 2 (30 mins — Lock the Repro):** Wrap your target `StdioTransport` or `StreamableHttpTransport` in `ProtocolDebugSession` and run `McpMutationFuzzer(seed=1337)` against `session.tools`. Export the bundle exclusively through `build_reproducer_bundle(report, trace_frames=session.get_frames(sanitized=True))`.
- **Step 3 (Ongoing — CI Regression Gate):** Pin every confirmed crash `seed` in a `pytest` regression test. Require sanitized `mcp-vulnerabilities/fuzz-report/v1` bundles for any runtime finding handed to AppSec or server maintainers.

---

> *About the tools: I created and actively maintain [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) (an open-source MCP server passport and tool-signature catalog) and [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) (an open-source MCP security scanner and OSV advisory database), which serve to inventory, fingerprint, and audit MCP servers across developer fleets and CI pipelines. You're welcome to have a look at the repositories, try them out, or share feedback if you're building in this space.*
