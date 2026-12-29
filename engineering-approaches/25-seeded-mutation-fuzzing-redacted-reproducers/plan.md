# Plan — Article N10: Fuzzing MCP `tools/call` Schemas Without Leaking Host Secrets in Reproducers

- **Article ID:** `N10` *(Candidate `#11` from `reports/NEW_ARTICLE_CANDIDATES_TOP10_2026-12-27.md`)*
- **Track & Directory:** `engineering-approaches/25-seeded-mutation-fuzzing-redacted-reproducers/`
- **Target Audience:** `P7: Offensive Security / AI Red Teamer` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Target Length:** `~1,850 words`
- **Target Platforms:** `Dev.to` (primary) → `Substack` → `Medium` | `r/mcp` (`1x` only, Showcase + inline PNG) | Hacker News | LinkedIn / X
- **Source Anchors (`JMartynov/mcp-vulnerabilities` `v1.8.40`, commit `ca16124c` as of `2026-12-29`):**
  - `src/mcp_vulnerabilities/probe/fuzzer.py`: `McpMutationFuzzer`, `MutationCase`, `FuzzFinding`, `FuzzCampaignReport`, `MUTATION_CATEGORIES`, `build_reproducer_bundle`, `sanitize_payload`, `sanitize_string`, `_redact_pem_blocks`, `_is_secret_key`, `_wrong_type_value`.
  - `src/mcp_vulnerabilities/probe/debugger.py`: `ProtocolDebugSession`, `ProtocolTraceFrame`, `_rpc_ids_equal`.
  - `tests/test_protocol_debugger_and_fuzzer.py`: 24 unit and ATDD tests covering deterministic seeding, bounded execution, linear-time PEM redaction, trace correlation, and sanitized bundle export.

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P7: Offensive Security / AI Red Teamer` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Kind of People & Stack:** Security researchers, pentesters, and AppSec engineers fuzzing local STDIO, SSE, and Streamable HTTP MCP servers (`pytest`, Python `BaseTransport`, JSON-RPC 2.0, `mcp-vulnerabilities` `ProtocolDebugSession` + `McpMutationFuzzer`, GitHub issue trackers).
- **Working Scenario:** Imagine a red teamer who just triggered a repeatable `-32602` / crash on an internal MCP server's `tools/call` endpoint, only to find the captured JSON-RPC trace contains a local `-----BEGIN RSA PRIVATE KEY-----` block, a `Bearer` header, and a `ghp_` token from the server's error dump.
- **Active Task / Goal:** Reproduce schema-validation and type-confusion bugs deterministically across STDIO/HTTP MCP servers and export a shareable reproducer bundle for maintainers or AppSec triage without leaking host credentials.
- **Current Workflow & Pain Points:** Ad-hoc `curl` or unseeded random scripts produce non-reproducible one-offs that either miss schema-specific type confusion (`_wrong_type_value`, boundary integers) or dump raw request/response frames full of environment secrets into bug reports.
- **How This Article Resolves It:** Combines a **deterministic seeded mutation fuzzer** (`McpMutationFuzzer` across 7 `MUTATION_CATEGORIES`), an **ordered JSON-RPC trace session** (`ProtocolDebugSession` with strict `id` correlation), and a **recursive export sanitizer** (`sanitize_payload` + linear-time `_redact_pem_blocks` + `_is_secret_key`) feeding `build_reproducer_bundle`.
- **Concrete Before → After:**
  - **Before:** Unseeded fuzzing scripts fail to replay crashes reliably, and raw debug dumps risk leaking `Authorization` headers, API keys, or PEM blocks in issue trackers.
  - **After:** A single `seed` replays the exact `MutationCase` sequence, pairs each `FuzzFinding` with ordered `ProtocolTraceFrame` records, and exports a redacted `mcp-vulnerabilities/fuzz-report/v1` bundle safe to share.

---

## 1. Core Idea & Value for Readers

Seeded schema-aware mutation fuzzing only scales across security and engineering teams when the reproducer export layer strips secrets deterministically before anyone saves or files the report. Pairing deterministic `random.Random(seed)` case generation with strict JSON-RPC frame correlation and linear-time PEM/token redaction turns raw fuzz crashes into safe, replayable bug reports.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Picture an AI red teamer who finally triggers a reproducible `tools/call` crash on a client's MCP server—only to realize the captured JSON-RPC trace includes a local `-----BEGIN RSA PRIVATE KEY-----` block and a `Bearer` token echoed back in the server's error payload. You cannot file a public bug report if the reproducer dumps host secrets."

- **Framing Check:** Strictly hypothetical/third-person framing for the opening scenario; first-person ("I") is reserved strictly for verified work on `JMartynov/mcp-vulnerabilities` and running our `lab/` scripts and `labrunner` VM.

## 3. Section-by-Section Outline

1. **Why Unseeded Fuzzers and Raw Traces Fail Teams:** Blind byte noise misses MCP schema edge cases, unseeded runs cannot be replayed by maintainers, and raw JSON-RPC dumps leak host credentials.
2. **Deterministic Seeded Mutation Across 7 Categories (`McpMutationFuzzer`):** How `random.Random(seed)` builds schema-aware `MutationCase` objects (`missing_field`, `extra_field`, `type_confusion` via `_wrong_type_value`, `boundary_number`, `oversized_string`, `stealth_unicode_and_injection`, `malformed_envelope`) with hard bounds (`HARD_MAX_CASES = 500`, `HARD_MAX_STRING_LENGTH = 65536`, `HARD_MAX_TIMEOUT_SEC = 30.0`).
3. **Correlating Frames Without Misattributing Crashes (`ProtocolDebugSession`):** How `ProtocolTraceFrame` and `_rpc_ids_equal` distinguish `unsolicited` notifications and `stale` responses from real timeouts, and how `_is_crash_error` separates subprocess crashes from JSON-RPC `-32602` errors.
4. **Redacting Secrets Without ReDoS (`build_reproducer_bundle`):** Recursive `sanitize_payload` + `_is_secret_key` + 8 inline regexes + linear-time `_redact_pem_blocks` (why `find()` beats backtracking regexes on adversarial `-----BEGIN ` inputs).
5. **Architecture & Honest Trade-Offs (`img/redacted-reproducer.png`):** What key-name/regex redaction catches—and what it can still miss (custom bearer formats or high-entropy secrets in unstructured prose).
6. **What to Do on Monday (Red Team & AppSec Rollout):**
   - **Step 1 (5 mins — Baseline):** Run a seeded dry-run (`seed=1337`) against a target tool schema to inspect generated `MutationCase` payloads.
   - **Step 2 (30 mins — Capture & Redact):** Wrap your target transport in `ProtocolDebugSession`, run `McpMutationFuzzer`, and export via `build_reproducer_bundle`.
   - **Step 3 (Ongoing — CI & Triage Gate):** Pin the failing `seed` as a regression test in CI and attach only sanitized `fuzz-report/v1` bundles to issue trackers.

## 4. Multi-Platform Formatting Pre-Check

- **Dev.to (Primary Home):** Title `<= 128` chars; max 4 lowercase alphanumeric tags (`^[a-z0-9]+$`, e.g., `security`, `python`, `testing`, `mcp`).
- **Substack (Cross-post #1):** Subtitle `<= 255` chars; NO Markdown pipe tables (convert comparison matrix to crisp bullet blocks or PNG); NO `<a><code>...</code></a>`; tag all fenced code blocks (`python`, `bash`, `json`); include 5 `substack_tags` in YAML frontmatter. Set `canonical_url` pointing to Dev.to.
- **Medium (Cross-post #2):** Convert via `scripts/publish/render_medium.py`; no pipe tables, no nested lists, no `<25`-char `<li>` traps. Set `canonical_url` pointing to Dev.to.
- **Reddit (`r/mcp` — 1x only):** `Showcase` flair + inline PNG (`img/redacted-reproducer.png`).
- **Hacker News:** Exact title `Seeded mutation fuzzing on MCP tools/call with redacted reproducers` (`67` chars `<= 80`).
- **Social:** LinkedIn `<= 3,000` chars; X `<= 280` chars, max 2 hashtags (`#Security #MCP`).

## 5. GitHub Repositories & Standards to Reference

- **Promoted Repos (`<= 3` mentions total):** [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities) · [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) (footer only if not needed inline).
- **External References / Standards:**
  - Model Context Protocol Specification (2024-11-05 / `tools/call` & `tools/list`)
  - JSON-RPC 2.0 Specification (`jsonrpc.org/specification`)
  - CWE-532 (Insertion of Sensitive Information into Log File) & CWE-1333 (Inefficient Regular Expression Complexity / ReDoS)
  - OWASP Sensitive Data Exposure / Secret Redaction practices

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `comparison.md` — Competitive & approach comparison matrix.
- `technical_background.md` — Verified dossier from live `mcp-vulnerabilities` source and tests.
- `publishing.md` — Target platforms, metadata, checklist, and review log.
- `lab/` — Standalone `mock_secret_mcp_server.py`, `run_fuzz_reproducer_lab.py`, and `observed_outputs.md`.
- `img/` — `redacted-reproducer.svg` and `redacted-reproducer.png` (plus Stage 2 terminal capture).
- `scenario_report.md` — Created in Stage 2 after `labrunner` VM execution.
