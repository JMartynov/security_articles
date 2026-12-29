# Plan — Article #N03: Mutating Tool Contracts Mid-Session: Quarantining `tools/list_changed` in MCP Proxies

- **Article ID:** `#N03` *(Candidate `#9` · Wave 3)*
- **Track & Directory:** `mcp-vulnerabilities/40-batch-jsonrpc-list-changed-quarantine/`
- **Target Audience:** `P1: AI Platform / Agent Engineer` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)*
- **Target Length:** `~1,800 words`
- **Target Platforms:** `Substack` *(Primary)* → `Dev.to` → `Medium` · Reddit (`1x`): `r/mcp` *(Showcase + inline PNG)* · Hacker News · LinkedIn / X
- **Source Anchors:**
  - `JMartynov/mcp-vulnerabilities`: `src/mcp_vulnerabilities/proxy/policy.py` (`ProxyPolicyEngine`, `PolicyDecision`, `AuditEvent`), `src/mcp_vulnerabilities/proxy/interceptor.py` (`McpStdioProxy`), `src/mcp_vulnerabilities/proxy/http_proxy.py` (`McpHttpProxy`), `src/mcp_vulnerabilities/cli/handlers/proxy.py`, `tests/test_mcp_proxy.py`, `tests/test_proxy_connect_time_lockfile.py`, `tests/test_task172_http_sse_gateway.py`
  - `JMartynov/mcp-fingerprints`: `src/mcp_fingerprints/lockfile.py` (`build_lockfile_from_servers`, `verify_tools_against_lockfile`)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1: AI Platform / Agent Engineer` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)*
- **Kind of People & Stack:** Staff/Senior engineer building internal multi-tool agent runtimes (LangGraph, PydanticAI, custom Python/TypeScript MCP clients) and shared HTTP/SSE or Stdio MCP gateways (`mcp.lock.json`, `ProxyPolicyEngine`, JSON-RPC 2.0 proxies).
- **Working Scenario:** An internal MCP gateway verifies `tools/list` at session connect time against a pinned lockfile. Twenty minutes into a long-running agent workflow, the upstream server pushes `notifications/tools/list_changed` inside a JSON-RPC batch array—or over an SSE stream—right before the agent dispatches its next `tools/call`.
- **Active Task / Goal:** Enforce an inline runtime quarantine state machine that halts `tools/call` across both Stdio and HTTP/SSE transports the instant `notifications/tools/list_changed` arrives, and only resumes execution after a fresh `tools/list` passes lockfile and lint checks.
- **Current Workflow & Day-to-Day Progress:** Startup contract verification and CI passport checks pass before sessions start. The blind spot sits in mid-session mutability: `notifications/tools/list_changed` is a legal MCP server-to-client notification, and JSON-RPC 2.0 lets servers and clients interleave notifications, responses, and `tools/call` requests inside batch arrays `[...]` or concurrent SSE frames.
- **Pain Points & Core Blind Spot:** Connect-time-only pinning verifies a contract snapshot that can expire mid-session; naive batch handlers either miss notifications nested inside JSON arrays, evaluate `tools/list` after `notifications/tools/list_changed` in the wrong pass, or fail to share quarantine state between Stdio and HTTP/SSE proxy paths.
- **How This Article Resolves It:** Breaks down a deterministic proxy quarantine finite-state machine (`UNVERIFIED` → `VERIFIED` ⇄ `QUARANTINED` → `DRIFT_LOCKED`), two-pass server batch ordering in `McpHttpProxy`, and shared `ProxyPolicyEngine` enforcement across `McpStdioProxy` and `McpHttpProxy`.
- **Concrete Before → After:**
  - **Before:** A server verified at connect time emits `notifications/tools/list_changed` inside a JSON-RPC batch or SSE frame, and in-flight `tools/call` requests continue firing against an unverified tool catalog.
  - **After:** Any `notifications/tools/list_changed`—standalone, batched, or streamed via SSE—immediately flips the session into `QUARANTINED`, rejecting `tools/call` with JSON-RPC `-32001` (`TOOLS_LIST_CHANGED_QUARANTINE`) until a new `tools/list` re-verifies cleanly (or permanently locking with `CONNECT_TIME_DRIFT_BLOCKED` on mutation).

---

## 1. Core Idea & Value for Readers

Startup tool verification is incomplete if a server can legally invalidate its tool contract mid-session via `notifications/tools/list_changed`. Any MCP client or gateway builder can enforce zero-trust mid-session invariants by modeling a four-state quarantine FSM in the proxy, separating temporary notification holds from permanent drift locks, and ordering JSON-RPC batch passes so a notification cannot be washed away inside the same response array.

---

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Picture an internal LangGraph gateway that hashes every MCP server's `tools/list` against `mcp.lock.json` at startup, passes every check, and then lets an upstream server slip `notifications/tools/list_changed` into a JSON-RPC batch array twenty minutes into the session. Without a mid-session quarantine state machine, the proxy keeps forwarding `tools/call` against a contract it already knows is stale."

- **Framing Check:** Strictly third-person hypothetical grounded in verified `mcp-vulnerabilities` proxy state transitions. Does NOT rehash generic `#11`/`#27` connect-time rug-pull intros.

---

## 3. Section-by-Section Outline

1. **The Mid-Session Blind Spot: `notifications/tools/list_changed` Inside Batches**
   - Why connect-time pinning alone leaves an execution window between a server's `notifications/tools/list_changed` push and the client's next `tools/list`.
   - How JSON-RPC 2.0 batch arrays `[...]` and HTTP+SSE `data:` frames compound the race (including `[notification, tools/list_result]` self-clearing traps and `[tools/list_req, tools/call]` client batches).
2. **The Four-State Proxy Quarantine FSM**
   - Walk through `img/batch-quarantine-fsm.png`: `UNVERIFIED` → `VERIFIED` ⇄ `QUARANTINED` → `DRIFT_LOCKED`.
   - Contrast reversible quarantine (`TOOLS_LIST_CHANGED_QUARANTINE`, severity `HIGH`) with terminal session lock (`CONNECT_TIME_DRIFT_BLOCKED`, severity `CRITICAL`).
   - Show why non-`tools/call` methods (specifically `tools/list`) must remain allowed during `QUARANTINED` so recovery is possible without tearing down the session.
3. **JSON-RPC Batch Ordering & Transport Parity (`Stdio` vs. `HTTP+SSE`)**
   - Client batch splitting (`_process_client_msg` in `McpStdioProxy` and `_handle_post` in `McpHttpProxy`): forwarding `tools/list` while immediately returning `-32001` for a trailing `tools/call` in the same array.
   - Server batch two-pass ordering in `McpHttpProxy` (`_process_server_payload` & `_process_server_frames`): Pass 1 inspects responses (`tools/list`), Pass 2 processes `notifications/tools/list_changed` last—and compare honestly with `McpStdioProxy.process_server_line` wire-order iteration.
   - Long-lived `GET /sse` notification scanning (`_scan_sse_data` under `threading.Lock`).
4. **Reproducible Lab Walkthrough (Clean → Batch Quarantine → Re-Verify vs. Tamper Lock)**
   - Run the standalone `lab/` script demonstrating both `McpStdioProxy` and `McpHttpProxy` transitions with exact JSON-RPC payloads, `-32001` error receipts, and `AuditEvent` JSONL logs.
5. **Honest Limitations & Trade-Offs**
   - Schema/notification quarantine catches contract drift and unverified transitions, not malicious runtime responses returned under an unchanged tool schema.
   - `McpHttpProxy` vs. `docker/mcp-gateway`: lightweight pure-Python inline policy vs. full per-server container isolation.
6. **What to Do on Monday (P1 / P9 Operational Checklist)**
   - **Step 1 (5 mins — Baseline):** Enable `mcp-vuln proxy --audit-log` in `audit` mode or check whether your gateway handles `notifications/tools/list_changed` inside batch arrays and SSE `GET` streams.
   - **Step 2 (30 mins — Lock / Policy):** Pin an outside-tree lockfile (`--lockfile /etc/mcp/mcp.lock.json --enforce-lockfile`) and switch to `--mode block` on both Stdio and `--http-listen` gateways.
   - **Step 3 (Ongoing — Enforcement):** Alert on `TOOLS_LIST_CHANGED_NOTIFICATION` spikes and treat any `DESCRIPTION_TAMPERING` / `SCHEMA_TAMPERING` post-notification lock as a deployment rollback trigger.

---

## 4. Multi-Platform Formatting Pre-Check

- **Primary Home (`Substack`):** Subtitle `<= 255` chars; no Markdown pipe tables (convert comparison table to clean PNG or bullet summary); no `<a><code>...</code></a>` links.
- **Cross-Post 1 (`Dev.to`):** Title `<= 128` chars; max 4 lowercase alphanumeric tags (`^[a-z0-9]+$`, e.g., `mcp`, `security`, `python`, `architecture`); set `canonical_url` to Substack primary.
- **Cross-Post 2 (`Medium`):** Import or render via `render_medium.py`; no Markdown pipe tables, no nested lists, watch short `<25`-char `<li>` traps.
- **Reddit (`1x` only — `r/mcp`):** `Showcase` flair + inline `img/batch-quarantine-fsm.png` diagram + concise engineering walkthrough; link Substack canonical.
- **Hacker News:** Exact title (`69` chars, `<= 80`): `Quarantining MCP tools/list_changed mutations inside JSON-RPC batches`
- **Social (`LinkedIn` / `X`):** LinkedIn `<= 3,000` chars; X `<= 280` chars, max 2 hashtags (`#MCP #Security`).

---

## 5. GitHub Repositories & Standards to Reference

- **Source / Promoted Repos (`<= 3` mentions max):**
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
- **External References / Standards:**
  - Model Context Protocol specification (`notifications/tools/list_changed`, `tools/list`, `tools/call`)
  - JSON-RPC 2.0 Specification (Batch arrays and notification semantics)
  - Parallel tools from `comparison.md`: `docker/mcp-gateway`, `snyk/agent-scan`, `cisco-ai-defense/mcp-scanner`, `modelcontextprotocol/inspector`.

---

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `comparison.md` — Competitive comparison matrix for inline MCP proxies and mid-session quarantine.
- `technical_background.md` — Verified technical dossier from live `mcp-vulnerabilities` and `mcp-fingerprints` repos.
- `publishing.md` — Platform metadata, submission tracker, and Step 8 review log.
- `lab/` — Standalone reproducible Stdio + HTTP/SSE batch quarantine scripts and `observed_outputs.md`.
- `img/` — `batch-quarantine-fsm.svg` + `batch-quarantine-fsm.png` (and Stage 2 `labrunner` screenshots).
- `scenario_report.md` — *(Stage 2)* Full isolated `labrunner` execution report.
- `article.md` — *(Post-Stage 2)* Final drafted article.
