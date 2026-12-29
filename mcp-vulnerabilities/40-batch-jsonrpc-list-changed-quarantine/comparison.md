# Competitive Comparison — Article #N03: Mutating Tool Contracts Mid-Session: Quarantining `tools/list_changed` in MCP Proxies

This file provides the verified competitive comparison matrix tailored for **Article #N03**.

- **Promoted Repos (only these two):** [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities) · [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
- **Verification Basis:** Local `mcp-vulnerabilities` (`v1.8.33`, commit `7fee1672`) and `mcp-fingerprints` (`v1.6.8`, commit `ea364da0`) verified `2026-12-27`; parallel external tool baselines from [`comparison.md` (#11 / #22)](../../mcp-fingerprints/22-out-of-band-integrity-vs-inline-proxies/comparison.md) (verified `2026-12-08`, re-check before final publication per `AGENT.md`).
- **Legend:** ✅ documented / verified · 🟡 partial / different approach · ➖ not documented · ⚠️ caveat

---

## Inline Proxy Quarantine & Mid-Session Contract Enforcement

**Story for P1 / P9:** "Startup checks leave a runtime gap when `notifications/tools/list_changed` fires mid-session—compare inline contract quarantine vs. scan-time pinning vs. container gateways."

| Capability | `mcp-vuln proxy` | `mcp-fingerprints` | Docker MCP Gateway | Snyk Agent Scan | Cisco MCP Scanner | MCP Inspector |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| Runtime position | Inline reverse proxy (`Stdio` & `HTTP/SSE`) | Out-of-band lockfile / hashing engine | Inline container gateway | Scan-time / pinning | Scan-time | Dev / debug UI |
| `notifications/tools/list_changed` mid-session quarantine | ✅ `QUARANTINED` state blocks `tools/call` (`-32001`) | ➖ (provides `verify_tools_against_lockfile`) | ➖ | 🟡 tool pinning (scan-time) | ➖ | 🟡 logs / refreshes UI |
| JSON-RPC batch array (`[...]`) request splitting | ✅ filters `tools/call` out of mixed batches | ➖ | ⚠️ transport-dependent | ➖ | ➖ | ➖ |
| Two-pass server batch ordering (`HTTP/SSE`) | ✅ defers `list_changed` after `tools/list` results | ➖ | ➖ | ➖ | ➖ | ➖ |
| Dual-hash pinning (`description_hash` + `canonical_hash`) | ✅ via `mcp-fingerprints` lockfile | ✅ core engine | ➖ | 🟡 pinning | ➖ | ➖ |
| Connect-time & re-verification import linting | ✅ `IMPORT_LINT_REJECTED` | ➖ | ➖ | ✅ scan findings | ✅ scan findings | ➖ |
| Per-server container isolation | 🟡 `--sandbox docker\|subprocess` (Stdio) | ➖ | ✅ per-server containers | ➖ | ✅ PyPI in Docker | ➖ |
| Audit log of quarantine & tamper events | ✅ JSONL `AuditEvent` stream | ➖ | ✅ gateway logs | 🟡 scan reports | 🟡 scan reports | ➖ |

---

## Honest Takeaways & Scope Caveats

1. **Container isolation vs. inline contract FSM:** `docker/mcp-gateway` provides a more mature per-server container isolation boundary and OAuth story; recommend it when strong OS/container isolation is the primary goal, and position `mcp-vuln proxy` as a lightweight pure-Python JSON-RPC policy boundary (Stdio and HTTP/SSE) that works with or without Docker.
2. **Contract drift vs. data-plane payloads:** Quarantining `notifications/tools/list_changed` and hashing `tools/list` catches **control-plane contract mutations** (changed descriptions, nested parameter injections, widened schemas, truncation anomalies). It does **not** detect a malicious runtime response returned under an unchanged tool schema (unless caught by payload guardrails or `--canary-detection`).
3. **Stdio vs. HTTP/SSE batch parity nuance:** In `McpHttpProxy`, server-side JSON-RPC batches and SSE frames use two-pass ordering (non-notifications first, `notifications/tools/list_changed` last) so a single batch cannot clear its own quarantine. In `McpStdioProxy`, `process_server_line` currently processes server batch elements sequentially in wire order—document this exact implementation difference honestly rather than overclaiming identical ordering in both classes.
4. **Platform note:** Substack and Medium do not support Markdown pipe tables—render this matrix as a PNG or concise bulleted list when preparing `article.md` for Substack/Medium.
