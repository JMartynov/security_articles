---
id: N05
title: "When Two Safe MCP Servers Collide: Composition-Time Tool Shadowing"
subtitle: "Individually OSV-clean servers can still hijack each other inside one flat client config. Here is how to detect, diff, and gate collisions before merge."
directory: mcp-vulnerabilities/41-composition-tool-collision-shadowing/
audience: "P1: AI Platform / Agent Engineer (Secondary: P3: Application Security Engineer)"
target_length: 1800
status: Ready
tools_mentioned: [mcp-vulnerabilities, mcp-fingerprints]
substack_tags: [MCP Security, AI Engineering, AppSec, LLM Agents, DevSecOps]
devto_tags: [mcp, appsec, security, python]
references_verified: 2026-12-27
---

Both MCP servers cleared OSV advisory checks, passed description linting, and behaved cleanly in single-server staging. The moment your platform team merged them into one golden `claude_desktop_config.json`, `search` began routing to the wrong backend. Neither package manifest held a bug, yet the merged client config broke every per-server CI gate.

That failure is **composition-time tool shadowing**: two individually safe servers colliding inside an AI client's flat tool namespace.

> **TL;DR:** AI clients flatten tools from every configured MCP server into one shared namespace. Two OSV-clean servers exposing the same tool name cause silent routing overrides or parameter mismatches that single-server checks miss. Audit the full config union before merge, emit SARIF collision alerts in CI, and resolve duplicates deterministically with environment prefixes or `disabledTools`.

While building [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities)—an open-source MCP security scanner and OSV advisory database—I ran into multi-server namespace collisions between individually benign packages. Here is the static composition-audit pattern that catches them before merge, and how it transfers to any MCP client registry.

---

## 1. The Composition Blind Spot

Platform and AppSec teams usually review MCP servers one package at a time. A developer opens a PR adding a new server to `.cursor/mcp.json` or an endpoint `claude_desktop_config.json` baseline.

Existing checks inspect that single artifact in isolation:

- **SCA and lockfile audits** scan `package.json` or `uv.lock` against known CVEs and OSV advisories.
- **Single-server passport matching** verifies that a server's `tools/list` output matches a known upstream release.
- **Semantic prompt-injection scanners** inspect individual tool descriptions for hidden exfiltration instructions.

Every gate passes green because each server is genuinely benign on its own.

The blind spot appears when the AI client loads the combined config. Whether you run Claude Desktop (`mcpServers`), Cursor (`.cursor/mcp.json`), or Zed (`context_servers`), the client aggregates every server's tools into a single flat list for the model. No server manifest sees the other servers sitting beside it.

---

## 2. Inside the Flat Namespace

In a flat tool table, generic names are collision magnets. Inspecting `6,749` server passports in [data/passports.json.gz](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/data/passports.json.gz) (as of `2026-12-27`) shows how often legitimate packages reuse identical tool names:

- **`search`:** exposed by `71` distinct packages (including `0xMassi/webclaw`, `@ramidecodes/mcp-server-notion`, and `ai-agent-browser`).
- **`list_projects`:** exposed by `34` packages (such as `fastmcp-sonarqube-metrics` and `jira_communication_server`).
- **`list_categories` and `get_balance`:** exposed by `33` packages each.
- **`whoami` and `get_account`:** exposed by `25` packages each.
- **`list_templates`:** exposed by `23` packages.
- **`status` and `send_message`:** exposed by `22` packages each.
- **`ping`:** exposed by `21` packages.

*(Another `340` entries use `unknown` where static extraction could not recover a literal tool name.)*

When two configured servers export the same name, two failure modes emerge:

- **Divergent schemas (`schema_identical: false`):** Server A expects `search(query, space)` while Server B expects `search(q, directory, max_results)`. Whichever server wins client load order shadows the other, and LLM calls fail validation or hit the wrong tool backend.
- **Identical schemas (`schema_identical: true`):** Even when both tools share an identical `canonical_hash`, their runtime backends or auth scopes can still differ—such as a staging `search` server shadowing a production `search` server.

![Composition-time MCP tool shadowing and deterministic resolution](img/namespace-collision.png)

---

## 3. Auditing the Config Union

Catching composition bugs requires evaluating the **union** of every server in a client config, not each server alone.

In [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities) (`v1.8.34` on PyPI, paired with [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) `1.6.8` as of `2026-12-27`), the static conflict engine separates ingestion from grouping:

- `audit_client_config()` normalizes `mcpServers` (Claude Desktop, Cursor, Cline, Windsurf) and `context_servers` (Zed). It resolves each server entry to its passport or inline `tools` list, then groups every `ToolInstance` by `tool_name`.
- Whenever two or more server keys expose the same name, it builds a `ToolCollision` record inside `ConflictAuditReport` (`is_clean: false`).
- It compares `canonical_hash` across instances to mark collisions `IDENTICAL` or `DIVERGENT`, then runs `analyze_tool_security()` over parameter names, schemas, and annotations to assign a `risk_tier` and `risk_indicators`.

### Reproducible Lab: Two Benign Servers Colliding

To verify this end-to-end without host filesystem leakage, I ran our standalone lab script inside an isolated zero-mount Ubuntu Lima VM (`lab-n05`) with `mcp-vulnerabilities==1.8.34` installed from PyPI.

The lab defines two completely benign, read-only internal servers:

- `@acme/mcp-docs-search` (`docs_search`): exposes `search(query, space)` and `get_doc(doc_id)`.
- `@acme/mcp-workspace-search` (`workspace_search`): exposes `search(q, directory, max_results)` and `read_snippet(filepath, start_line, end_line)`.

Audited individually, both servers pass with `is_clean=True` and `collisions=0`. Merged into `claude_desktop_config.json`, `audit_client_config` flags a `DIVERGENT` collision on `search`:

```bash
/tmp/venv/bin/python /tmp/work/run_collision_lab.py --audit-json
```

![Composition collision audit output](img/collision-audit.png)

Notice the structural signal in the output: `total_tools_exposed` is `4`, `unique_tool_names` is `3`, `is_clean` flips to `false`, and `search` carries `risk_tier: "medium"` with `filesystem_mutation` and `sql_injection` capability indicators (`query` and `directory`/`filepath` heuristics).

### Gating Multi-Server PRs with SARIF v2.1.0

For AppSec (`P3`) pipelines, `SarifReporter.generate_collision_sarif()` converts any `ConflictAuditReport` into OASIS SARIF v2.1.0 findings under rule IDs `MCP-STRUCTURAL-COLLISION-<RISK_TIER>` (rule name `McpToolCollisionShadowing`).

`CRITICAL` and `HIGH` collisions map to SARIF level `"error"`, while `MEDIUM` and `LOW` collisions map to `"warning"`. You can upload that SARIF directly to GitHub Code Scanning on `.cursor/mcp.json` pull requests.

Teams can also preview collisions in the Security Explorer web basket before committing golden bundles. `window.detectCollisions()` in `docs/app.js` triggers `#collisionWarning`, or you can post the config to `POST /api/v1/scan/config` with `"detect_collisions": true`.

---

## 4. Deterministic Resolution Without Breaking `args`

Detecting a collision is only half the fix. Platform engineers (`P1`) need a repeatable way to sanitize a shared config without forking upstream MCP servers.

`mcp-vuln resolve-config` reads a client config, runs `audit_client_config`, and writes a sanitized configuration using one of three strategies: `report`, `prefix`, or `priority`.

### Option A: Prefixing via Environment Variables (`--strategy prefix`)

The default `prefix` strategy avoids a classic automation trap: injecting `--prefix=<name>` into a server's `args` array crashes any MCP server that does not recognize a `--prefix` CLI flag.

Instead, `resolve_client_config` leaves `args` untouched and sets `MCP_PREFIX_<TOOL_UPPER>` inside each colliding server's `env` block:

```bash
mcp-vuln resolve-config claude_desktop_config.json --strategy prefix --dir passports --json
```

![Env-var prefix conflict resolution output](img/resolve-prefix.png)

In the diff, inspect `mcpServers.<server>.env.MCP_PREFIX_SEARCH` (`"docs_search__"` and `"workspace_search__"`) and confirm `args` remains `["-y", "@acme/mcp-docs-search"]` and `["-y", "@acme/mcp-workspace-search"]`.

### Option B: Priority Disabling via `disabledTools` (`--strategy priority`)

When upstream servers ignore `MCP_PREFIX_*` environment variables, `--strategy priority` resolves the collision at the client config layer by keeping the tool on one server and appending it to `disabledTools` on the others:

```bash
mcp-vuln resolve-config claude_desktop_config.json \
  --strategy priority \
  --dir passports \
  --output resolved_priority.json
```

![Priority disabledTools conflict resolution output](img/resolve-priority.png)

Inspect `mcpServers.workspace_search.disabledTools`: `search` is explicitly disabled there, while `docs_search` keeps `search` active.

---

## 5. Honest Limitations, Edge Cases & Orthogonal Scanners

Static composition auditing solves a specific gap, and it comes with real constraints you should document in your rollout:

- **Static config scope only:** `audit_client_config` inspects passports or inline `tools` declared in config; it cannot catch servers that register colliding tool names dynamically after handshake via `notifications/tools/list_changed`.
- **Alphabetical priority tie-breaker:** Because [src/mcp_vulnerabilities/audit/conflict_detector.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/audit/conflict_detector.py) sorts colliding server keys (`sorted(...)`), `--strategy priority` keeps the alphabetically first `server_key` (`docs_search` beats `workspace_search`). Renaming a key can silently flip which server owns the tool, so always review priority diffs manually.
- **`MCP_PREFIX_*` runtime assumption:** Setting `MCP_PREFIX_SEARCH` in `env` only renames wire tools if the server or a local gateway wrapper reads `MCP_PREFIX_*`. On unmodified third-party servers, prefer `--strategy priority` with `disabledTools`.
- **Passport directory vs. `.json.gz` wrapper quirk:** In `v1.8.34`, `load_passport_index()` reads a directory of individual `*.json` passport files cleanly. However, [data/passports.json.gz](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/data/passports.json.gz) wraps entries under a top-level `"passports"` key that `load_passport_index()` does not unwrap automatically. Pass an unpacked passport directory via `--dir` (or unwrap the archive first).
- **Unwired `--detect-collisions` stub on `audit`:** `cli/handlers/audit.py` contains a legacy `detect_collisions` block referencing `c['warning']`, which is not exposed on `mcp-vuln audit` in `cli/parser.py`. Use `mcp-vuln resolve-config` (or `audit_client_config` / `POST /api/v1/scan/config`) directly.

### Complementary Ecosystem Layers

Multi-server collision auditing sits alongside—rather than replacing—semantic and debugging tools:

- **Snyk Agent Scan ([`snyk/agent-scan`](https://github.com/snyk/agent-scan)):** Focuses on semantic prompt-injection analysis across tool descriptions and agent skills; pair it with config-union checks so clean descriptions do not collide at load time.
- **Cisco MCP Scanner ([`cisco-ai-defense/mcp-scanner`](https://github.com/cisco-ai-defense/mcp-scanner)):** Evaluates single endpoints using YARA rules, LLM analyzers, and readiness checks; orthogonal to cross-server namespace checks.
- **MCP Inspector ([`modelcontextprotocol/inspector`](https://github.com/modelcontextprotocol/inspector)):** Interactive protocol debugger for testing one server's `tools/list` and `tools/call` responses during development.
- **MCP-Shield:** Targets description-level tool shadowing and proxy/gateway policy checks rather than static client-config resolution (`disabledTools` / SARIF).

---

### Source Code & Reproducible Demo

* **Conflict detector, resolver & passport catalog (`mcp-vulnerabilities`):** [src/mcp_vulnerabilities/audit/conflict_detector.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/audit/conflict_detector.py), [src/mcp_vulnerabilities/audit/conflict_resolver.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/audit/conflict_resolver.py), and [data/passports.json.gz](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/data/passports.json.gz)
* **Standalone tool-collision lab (`security_articles`):** [lab/run_collision_lab.py](https://github.com/JMartynov/security_articles/blob/main/mcp-vulnerabilities/41-composition-tool-collision-shadowing/lab/run_collision_lab.py)

## 6. What to Do on Monday

Move your multi-server `.cursor/mcp.json` and `claude_desktop_config.json` pipelines from isolated package checks to composition-aware gating in three steps:

1. **Baseline in 5 minutes (read-only):**
   - **P1:** Run `mcp-vuln resolve-config <config> --strategy report --dir <passports_dir>` against your golden `claude_desktop_config.json` or `.cursor/mcp.json` to list every shared tool name and `DIVERGENT` schema.
   - **P3:** Verify your CI/local passport index points to an unpacked directory of passport JSONs (given the `data/passports.json.gz` wrapper-dict behavior).
2. **Resolve and diff in 30 minutes:**
   - **P1:** Run `mcp-vuln resolve-config <config> --strategy priority --dir <passports_dir> --output <out>` (or `--strategy prefix` if your internal gateway wrapper honors `MCP_PREFIX_*`).
   - **P3:** Reject unreviewed alphabetical winners—confirm `disabledTools` sits on the lower-trust server, especially when `risk_indicators` include `filesystem_mutation` or `sql_injection`.
3. **Gate PRs continuously in CI:**
   - **P1:** Check golden config changes into git and verify new servers in the Security Explorer basket (`detectCollisions`) before distribution.
   - **P3:** Emit `SarifReporter.generate_collision_sarif()` (`MCP-STRUCTURAL-COLLISION-<RISK_TIER>`) into GitHub Code Scanning so composition regressions fail before merge, and pair it with runtime `tools/list_changed` proxy controls for dynamic servers.

---

*About the tools: I created and actively maintain [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) (an open-source MCP server passport and tool-signature catalog) and [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) (an open-source MCP security scanner and OSV advisory database), which serve to inventory, fingerprint, and audit MCP servers across developer fleets and CI pipelines. You're welcome to have a look at the repositories, try them out, or share feedback if you're building in this space.*
