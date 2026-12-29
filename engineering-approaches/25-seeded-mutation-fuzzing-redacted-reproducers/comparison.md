# Competitive & Approach Comparison — Article N10: Fuzzing MCP `tools/call` Schemas Without Leaking Host Secrets in Reproducers

This file documents the verified comparison matrix for **Article N10** (`engineering-approaches/25-seeded-mutation-fuzzing-redacted-reproducers/`).

- **Promoted Repos (strict limit, max 2–3 mentions):** [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities) · [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
- **Verification Basis:** Local repository inspection of `mcp-vulnerabilities` (`v1.8.40`, commit `ca16124c`) and public tool capabilities as of `2026-12-29`. Re-verify external repo statuses before publication per [`AGENT.md`](../../AGENT.md).
- **Legend:** ✅ supported / enforced · 🟡 partial / conditional · ➖ not covered · ⚠️ caveat

---

## 1. MCP `tools/call` Fuzzing & Reproducer Export Approaches

**Story for N10:** "Ad-hoc scripts aren't deterministic; interactive inspectors don't fuzz schemas; static scanners don't exercise runtime `tools/call` handlers; and raw trace dumps leak host secrets. Seeded schema mutation + ordered frame correlation + recursive redaction closes the loop."

| Approach / Tool | Schema-Aware `tools/call` Mutations | Deterministic Replay (`seed`) | Ordered Frame & Stale-ID Correlation | Linear-Time PEM & Token Redaction | Bounded Memory / Timeout Guards | Works Offline on Local `stdio` / `http` |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **Ad-hoc `curl` / Python scripts** | 🟡 manual payloads | ❌ unless hand-seeded | ➖ raw stdout only | ❌ dumps raw headers/keys | 🟡 ad-hoc | ✅ |
| **Interactive MCP Inspector (`modelcontextprotocol/inspector`)** | ➖ manual UI calls | ➖ manual clicks | 🟡 live UI log | ❌ displays raw payloads | ➖ manual | ✅ |
| **Static / manifest MCP scanners (`snyk/agent-scan`, `cisco-ai-defense/mcp-scanner`)** | ➖ static / description checks | ➖ | ➖ no runtime trace | ➖ | ➖ | 🟡 Cisco offline; Snyk uses API |
| **Generic HTTP fuzzers (`ffuf`, `nuclei`)** | ➖ unaware of JSON-RPC `inputSchema` | 🟡 depends on wordlist | ❌ no JSON-RPC `id` state | ❌ raw HTTP dumps | ✅ rate/timeout flags | 🟡 HTTP only (no `stdio`) |
| **`mcp-vulnerabilities` (`McpMutationFuzzer` + `ProtocolDebugSession`)** | ✅ 7 categories (`_wrong_type_value`, boundary, stealth) | ✅ `random.Random(seed)` + `fuzz-<seed>-<idx>` | ✅ `ProtocolTraceFrame` + `_rpc_ids_equal` | ✅ `sanitize_payload` + `_redact_pem_blocks` | ✅ clamped (`500` cases, `65536` chars, `30s`) | ✅ `stdio`, `sse`, `streamable_http` |

---

## 2. Honest Trade-Offs & Limitations (Required by `AGENT.md` §4)

1. **Key-name and regex redaction can miss custom secrets:** `_is_secret_key` and `_INLINE_SECRET_PATTERNS` catch standard keys (`token`, `secret`, `password`, `api_key`, `authorization`, `x-mcp-bridge-token`) and common prefixes (`sk-`, `ghp_`, `github_pat_`, `AKIA`, `AIza`, `xox[baprs]-`, `Bearer`, `://user:pass@`). Custom vendor tokens or high-entropy secrets embedded in unstructured prose without a matching prefix are not automatically redacted.
2. **Shallow schema-guided mutation (not coverage-guided):** `McpMutationFuzzer` mutates top-level `inputSchema.properties` and JSON-RPC envelopes up to `HARD_MAX_CASES = 500`. It does not instrument target server bytecode for coverage-guided fuzzing or deeply mutate nested multi-level `anyOf`/`$ref` sub-objects.
3. **Key-value depth cap (`_depth > 20`):** `sanitize_payload` stops recursing at depth 20 (`"<max_depth>"`) to prevent stack exhaustion on pathological payloads, which truncates deeply nested structures in exported bundles.
4. **In-memory trace ring buffer (`max_frames`):** `ProtocolDebugSession` caps stored frames at `max(10, min(max_frames, 5000))` via `collections.deque`, so long campaigns drop older frames unless streamed via `on_frame`.

---

## 3. One-Glance Decision Guide (for Readers)

- **Need to manually step through a single MCP handshake in a browser UI?** Use `modelcontextprotocol/inspector`.
- **Need to statically audit tool descriptions for prompt injection before runtime?** Use `snyk/agent-scan` or `cisco-ai-defense/mcp-scanner`.
- **Need to fuzz `tools/call` handlers deterministically and export a redacted reproducer bundle safe for GitHub issues?** Use `McpMutationFuzzer` + `ProtocolDebugSession` + `build_reproducer_bundle`.
