# Technical Background — Article N05 (#41): Composition-Time Tool Shadowing

> **Verification date:** All codebase facts, counts, and behaviors below were inspected directly from local repositories and snapshots on `2026-12-27`. Re-verify before publication per [`AGENT.md`](../../AGENT.md).

Editorial context: [`plan.md`](plan.md) (`P1` primary, `P3` secondary) and [`comparison.md`](comparison.md). Every file path, symbol, CLI flag, and count below was observed directly in `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities` on `2026-12-27`.

---

## 1. Repository & Snapshot Baseline (verified 2026-12-27)

| Item | Verified Value | Source |
|---|---|---|
| `mcp-vulnerabilities` version | `1.8.33` | `pyproject.toml` |
| Recent `mcp-vulnerabilities` commits | `7fee1672` (`2026-12-27`, wave31 hardening), `bad7d173` (`2026-12-27`, wave30) | `git log -n 5` |
| `mcp-fingerprints` installed in `.venv` | `1.6.0` | `.venv/lib/python3.14/site-packages/mcp_fingerprints` |
| OSV 1.6.0 advisory snapshot | `1,045` advisories (`version: "1.0.0"`, `schema_version: "1.6.0"`) | `vulnerabilities.json.gz` |
| Web explorer catalog index | `6,946` servers | `docs/data/mcp_catalog_index.json` |
| Bundled passport snapshot | `6,749` passports (`version: "1.0.0"`) | `data/passports.json.gz` |

### Real-World Tool Name Collision Prevalence (`data/passports.json.gz`, verified 2026-12-27)

Across the `6,749` indexed passports in `data/passports.json.gz` (inspecting each package's `versions[0].tool_signatures`), generic tool names recur across dozens of unrelated, benign servers:

| Tool Name | Distinct Packages Exposing Name | Sample Packages |
|---|---:|---|
| `search` | `71` | `0xMassi/webclaw`, `@ramidecodes/mcp-server-notion`, `A1-x-Tech/mcp-google-custom-search`, `ai-agent-browser`, `CoderDayton/semantic-cache-mcp` |
| `list_projects` | `34` | `fastmcp-sonarqube-metrics`, `Daghis/teamcity-mcp`, `Dinoctor/dinoctor-mcp`, `jira_communication_server` |
| `list_categories` | `33` | `AgentBase1/mcp-server`, `BotHireAgent/BotHireMCPServer`, `BuyWhere/buywhere-mcp` |
| `get_balance` | `33` | `@omniology/mcp-server`, `@waiaas/mcp`, `A1-x-Tech/mcp-avito-ads` |
| `whoami` | `25` | `AkaciaNL/basicdeploy-mcp`, `DFM-Finance/dfm-agent`, `Hashlock-Tech/hashlock-mcp` |
| `get_account` | `25` | `AkaciaNL/basicdeploy-mcp`, `@theyahia/vk-ads-mcp`, `FlashAlpha/options-analytics` |
| `list_templates` | `23` | `posthive`, `Groundmail/groundmail-mcp`, `ParalonCloud/paralon-mcp` |
| `status` | `22` | `@gravitykit/help-scout-mcp`, `Dinoctor/dinoctor-mcp`, `FileScopeMCP` |
| `send_message` | `22` | `@wasapi/mcp-server`, `A1-x-Tech/mcp-google-chat`, `A1-x-Tech/mcp-google-gmail`, `linkedin-mcp-server` |
| `ping` | `21` | `13bm/GhidraMCP`, `@ask-llm/gemini-mcp`, `Daghis/teamcity-mcp` |

*(Note: `unknown` also appears on `340` entries where static extraction could not recover a literal tool name.)*

---

## 2. Multi-Server Conflict Detection Engine (`src/mcp_vulnerabilities/audit/conflict_detector.py`)

Also re-exported for backward compatibility in `src/mcp_vulnerabilities/fingerprints/conflict_detector.py`.

### 2.1 Core Data Models

- **`ToolInstance`** (dataclass):
  - `tool_name: str`, `server_key: str`, `package_name: str`, `description: str`, `canonical_hash: str`
  - `property_keys: list[str]`, `required_keys: list[str]`, `parameter_types: dict[str, str]`
  - `risk_tier: str`, `risk_score: float`, `risk_indicators: list[str]`
- **`ToolCollision`** (dataclass):
  - `tool_name: str`, `servers: list[str]`, `packages: list[str]`
  - `schema_identical: bool`, `risk_tier: str`, `risk_indicators: list[str]`
  - `divergence_details: str | None = None`
- **`ConflictAuditReport`** (dataclass):
  - `servers_configured: list[str]`, `servers_matched_in_passports: list[str]`
  - `total_tools_exposed: int`, `unique_tool_names: int`
  - `collisions: list[ToolCollision]`, `has_critical_conflicts: bool = False`, `is_clean: bool = True`
  - `to_dict() -> dict[str, Any]`

### 2.2 Config Normalization & Passport Resolution

1. **`audit_client_config(config_data: dict[str, Any] | str | Path, passports_dir: Path | str = "data/fingerprints") -> ConflictAuditReport`**:
   - Accepts a `dict` or a JSON config file path (`str | Path`, raising `FileNotFoundError` if missing).
   - Extracts the server map across multiple client schemas:
     - `raw_conf["mcpServers"]` (Claude Desktop, Cursor, Cline, Windsurf)
     - `raw_conf["context_servers"]` (Zed)
     - Top-level `dict` entries containing `"command"` or `"url"`
2. **`extract_package_from_server_config(server_conf, server_key) -> str`**:
   - Handles both list/string `command` + `args` and Zed's dict `command` (`{"path": ..., "args": [...]}`).
   - Scans `args` for scoped npm packages (`arg.startswith("@") and "/" in arg`) or non-flag, non-script-extension tokens (skipping `-*`, `.js`, `.ts`, `.py`, `.json`); falls back to `server_key`.
3. **`load_passport_index(passports_dir) -> dict[str, dict[str, Any]]`**:
   - Indexes JSON files in `passports_dir` (`rglob("*.json")`, skipping `sync_state.json`, `index.json`, `.passport_index.pickle`) under lowercase `package_name`, sanitized `safe_name` (`@` stripped, `/` and `_` -> `-`), and `base_name` (`pkg.split("/")[-1]`).
   - If `passports_dir` is not matched or empty, falls back to `data/passports.json.gz`.
   - When `passport` is matched, reads `versions[0].tool_signatures`; otherwise falls back to inline `s_conf.get("tools", [])`.
4. **Collision Detection & Risk Scoring**:
   - Groups `ToolInstance` objects by `tool_name`. Whenever `len({inst.server_key for inst in instances}) > 1`:
     - Sorts exposing server keys: `servers_exposing = sorted(list({inst.server_key for inst in instances}))`.
     - Computes `schema_identical = bool(first_hash) and all(inst.canonical_hash == first_hash for inst in instances)`.
     - Sets `divergence_details` if `not schema_identical`.
     - Scores each instance via `analyze_tool_security(t)` (`src/mcp_vulnerabilities/analyzers/capability_classifier.py`)—walking `tool_name`, `description`, `properties`, nested `inputSchema`/`outputSchema` (`_walk_schema_metadata`), and `annotations` (`destructiveHint`, `openWorldHint`, `readOnlyHint`)—and takes the highest `risk_score` / `risk_tier` (`critical` >= 7.0, `high` >= 5.0, `medium` >= 2.5, `low` < 2.5) and union of `risk_indicators`.
     - Sets `has_critical_conflicts = True` when any collision has `risk_tier in ("critical", "high")`.
5. **Formatting & Compatibility Wrapper**:
   - `format_audit_report(report: ConflictAuditReport) -> str` renders the CLI summary (`CLEAN`, `COLLISIONS DETECTED`, or `CRITICAL CONFLICTS DETECTED` with `IDENTICAL` vs `DIVERGENT` per collision).
   - `ConflictDetector.detect_conflicts(config_data=None, servers=None) -> list[dict[str, Any]]` wraps `audit_client_config(config_data or {})` for API/legacy callers.

---

## 3. Automated Conflict Resolver (`src/mcp_vulnerabilities/audit/conflict_resolver.py`)

Also re-exported in `src/mcp_vulnerabilities/fingerprints/conflict_resolver.py`.

- **`ResolveResult`** (dataclass):
  - `original_config: dict[str, Any]`
  - `resolved_config: dict[str, Any]`
  - `strategy_used: str`
  - `modifications_made: list[str]`
  - `audit_report: Any` (`ConflictAuditReport`)
- **`resolve_client_config(config_path: Path | str, strategy: str = "prefix", output_path: Path | str | None = None, passports_dir: Path | str = "data/fingerprints") -> ResolveResult`**:
  - Supports `mcpServers` and `context_servers`.
  - Runs `audit_client_config(original_config, passports_dir=passports_dir)` first; clean configs pass through unmodified.
  - **`strategy="report"`**: No mutations to `resolved_config`; returns `modifications_made = []` alongside `audit_report`.
  - **`strategy="prefix"`** (default): For each collision and each colliding `server`:
    - Sets `s_conf.setdefault("env", {})` and writes `MCP_PREFIX_<TOOL_NAME_UPPER> = "<server>__"`.
    - Ensures `disabledTools` list exists (`if "disabledTools" not in s_conf: s_conf["disabledTools"] = []`).
    - **Key invariant (`AC-105.1`, verified in `tests/unit/test_conflict_resolver.py`):** Does **not** inject `--prefix=` flags into `s_conf["args"]`, avoiding broken server startup on servers without a `--prefix` CLI option.
  - **`strategy="priority"`**: Keeps the tool enabled on `collision.servers[0]` (the first server alphabetically, because `ConflictDetector` stores `sorted(...)`) and appends `collision.tool_name` to `s_conf["disabledTools"]` on `collision.servers[1:]`.
  - If `output_path` is provided, writes `json.dumps(resolved_config, indent=2) + "\n"`.

---

## 4. CLI, SARIF Reporter, API, and Web Basket Integration

### 4.1 CLI `resolve-config` (`src/mcp_vulnerabilities/cli/parser.py` & `cli/handlers/audit.py`)

```bash
mcp-vuln resolve-config <config_file> \
  [--strategy {prefix,priority,report}] \
  [--output <sanitized_config_path>] \
  [--dir <passports_dir>] \
  [--json]
```

- `--strategy` defaults to `prefix`.
- `--dir` defaults to `data/fingerprints`.
- `--json` prints `result.resolved_config` as formatted JSON; otherwise prints the `MCP CONFLICT RESOLUTION REPORT` header, strategy, modification list, and preview (when `--output` is omitted).

### 4.2 SARIF v2.1.0 Collision Rules (`src/mcp_vulnerabilities/audit/reporters.py`)

- `SarifReporter.generate_collision_sarif(report, config_path="mcp_client_config.json") -> Dict[str, Any]`
  - Emits rule IDs `MCP-STRUCTURAL-COLLISION-<RISK_TIER>` (e.g., `MCP-STRUCTURAL-COLLISION-CRITICAL`, `MCP-STRUCTURAL-COLLISION-MEDIUM`) with rule name `McpToolCollisionShadowing`.
  - Maps `CRITICAL`/`HIGH` to SARIF level `"error"` and lower tiers to `"warning"`.
  - Verified by `tests/test_sarif_collisions.py`.

### 4.3 REST API & Web Security Explorer Basket

- **HTTP API (`src/mcp_vulnerabilities/api/routes.py`):** `POST /api/v1/scan/config` accepts `{"config": ..., "detect_collisions": true}` and invokes `ConflictDetector(server.fingerprint_matcher).detect_conflicts(...)`, returning `{"tool": ..., "servers": [...]}` entries under `collisions`.
- **Web Explorer (`docs/app.js`, `docs/updates.js`, `docs/index.html`):**
  - `window.detectCollisions()` (in `docs/app.js` lines 3046–3077 and `docs/updates.js` lines 1182–1217) aggregates `tools_sample` across `selectedServers` in the Config Basket (`#config-basket-drawer`), detects tools appearing in more than one selected server, and populates `#collisionWarning` (`docs/index.html` line 423).
  - Verified by `tests/test_web_basket_collision.py`.

---

## 5. Verified Unit Test Baseline & Honest Limitations

### 5.1 Local Test Verification (`2026-12-27`)

Running `pytest` on the conflict-related test suites in `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities`:

```text
tests/test_conflict_detector.py tests/test_conflict_resolver.py tests/unit/test_conflict_resolver.py tests/test_sarif_collisions.py tests/test_web_basket_collision.py
-> 18 passed in 0.13s
```

### 5.2 Honest Limitations & Edge Cases Observed in Code

1. **Static config scope only:** `audit_client_config` inspects passport signatures or inline `tools` declared in config; it does not catch servers that dynamically register colliding tool names at runtime via `notifications/tools/list_changed`.
2. **Compressed passport wrapper behavior (`load_passport_index`):** When passed a `.json.gz` file whose root JSON is a wrapper object (`{"version": ..., "total_passports": 6749, "passports": {...}}` as in `data/passports.json.gz`), `load_passport_index` executes `index.update(data)` directly rather than unwrapping `data["passports"]` (unlike a list `.json.gz` or a directory of individual `*.json` passport files). Passing a directory of JSON passport files (or inline `tools`) resolves cleanly.
3. **Alphabetical priority tie-breaker:** Because `audit_client_config` sets `servers = sorted(...)`, `--strategy priority` preserves the alphabetically first `server_key`, not necessarily the top key in JSON file order.
4. **CLI `audit` handler mismatch:** `cli/handlers/audit.py` contains a `getattr(args, "detect_collisions", False)` block reading `c['warning']`, whereas `cli/parser.py` does not expose `--detect-collisions` on `audit` and `ConflictDetector.detect_conflicts` returns `tool_name` / `divergence_details` rather than `warning`. Use `resolve_client_config` / `mcp-vuln resolve-config` or `audit_client_config` directly.
5. **`--strategy prefix` assumption:** `MCP_PREFIX_<TOOL>` env vars avoid breaking server startup with invalid `--prefix=` CLI flags, but require the target MCP server or client wrapper to honor `MCP_PREFIX_*` environment variables (otherwise use `--strategy priority` with `disabledTools`).
