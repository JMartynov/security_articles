# Technical Background — Article #01: Fingerprinting Shadow MCP

> **Verification date:** All facts below were inspected on `2026-12-08`. Re-verify per [`AGENT.md`](../../AGENT.md) before publication.

Editorial context: [`plan.md`](plan.md) (Persona P5 primary, P6 secondary) and [`comparison.md`](comparison.md). Every path, symbol, flag, and count in this dossier is taken from the verified inspection on `2026-12-08`; nothing here is extrapolated.

---

## 1. Repository & Package Metadata (verified 2026-12-08)

| Field | `JMartynov/mcp-fingerprints` | `JMartynov/mcp-vulnerabilities` |
|---|---|---|
| Description | "Open-Source MCP Server Passport & Tool Signature Knowledge Base" | "Open-Source OSV-Compliant Model Context Protocol (MCP) Vulnerability Advisory Database" |
| Archived | `false` | `false` |
| Stars | `2` | `0` |
| Default branch | `main` | `main` |
| `pushed_at` | `2026-12-08T15:29:07Z` | `2026-12-08T16:35:56Z` |
| Latest PyPI version | `1.4.33` | `1.7.76` |
| `requires_python` | `>=3.10` | `>=3.10` |

**Citation:** GitHub repo metadata + PyPI, inspected `2026-12-08`.

> **Count caveat:** the `mcp-fingerprints` README badges/prose still display earlier counts (`5058+` / `5,446+`). The live `passports.json.gz` snapshot holds **6,675** passports as of `2026-12-08`. Use the snapshot figure, not the badge.

---

## 2. Live Snapshot Contents

### 2.1 `passports.json.gz` (`mcp-fingerprints`)

| Field | Value |
|---|---|
| File size | `23,356,940` bytes |
| `version` | `"1.0.0"` |
| `total_passports` | `6675` |
| Passports with extracted tool signatures | `4,370` |
| `tombstoned` | `0` |

### 2.2 Ecosystem Breakdown (`passports.json.gz`)

| Ecosystem key (as stored) | Count |
|---|---:|
| `generic` | 3,246 |
| `npm` | 1,768 |
| `pypi` | 683 |
| `PyPI` | 4 |
| `github` | 560 |
| `nuget` | 219 |
| `golang` | 119 |
| `go` | 11 |
| `cargo` | 34 |
| `docker` | 29 |
| `maven` | 2 |
| **Sum** | **6,675** |

> Note: `pypi` and `PyPI` appear as distinct keys (683 + 4), and `golang` / `go` likewise (119 + 11). The sum reconciles exactly to `total_passports: 6675`.

### 2.3 `vulnerabilities.json.gz` (`mcp-vulnerabilities`)

| Field | Value |
|---|---|
| `version` | `"1.0.0"` |
| `schema_version` | `"1.6.0"` (OSV 1.6.0) |
| `total_vulnerabilities` | `973` advisories |

---

## 3. `mcp-fingerprints` Public SDK (`src/mcp_fingerprints/__init__.py`)

| Symbol | Signature / Kind |
|---|---|
| `scan_local_configs` | `scan_local_configs(probe_live: bool = True, scan_global: bool = True, custom_clients_path: str | None = None) -> LocalInventoryReport` |
| `scan_config_file` | `scan_config_file(path: str | Path, probe_live: bool = True) -> LocalInventoryReport` |
| `McpIdentifier` | identifier class |
| `identify_stdio(...)` | stdio identification entrypoint |
| `identify_http(...)` | HTTP identification entrypoint |
| `ConfigScanner` | scanner class |
| `LocalInventoryReport` | report model |
| `InventorySnapshot` | snapshot model |
| `compare_snapshots` | snapshot diff function |

**Citation:** `src/mcp_fingerprints/__init__.py`, `2026-12-08`.

---

## 4. User Config: `~/.mcp_fingerprints.toml`

### 4.1 Loader behavior (`src/mcp_fingerprints/wizard.py`)

- `load_user_config(config_path: Path | None = None) -> dict[str, Any]`
  - Reads `~/.mcp_fingerprints.toml` using `tomllib` (Python 3.11+) with a `tomli` fallback.
  - Extracts and **merges** the `[mcp_fingerprints]` table into the top-level dict.
  - Returns `{}` if the file is missing or contains invalid TOML.
- `run_init_wizard()` — backs the CLI `mcp-fingerprints init`. Requires a TTY; prompts for clients (`Claude`, `Cursor`, `Cline`, `Zed`, `Windsurf`) and `semantic_search`; writes the `[mcp_fingerprints]` table to `~/.mcp_fingerprints.toml`.
- CLI startup (`src/mcp_fingerprints/cli.py`, `main()`) calls `user_cfg = load_user_config()` and reads:
  - `default_dir` (defaults to `"data/fingerprints"`)
  - `github_token` (sets `GITHUB_TOKEN` via `os.environ.setdefault`)
  - `concurrency` (defaults to `8`)

### 4.2 Example schema

```toml
[mcp_fingerprints]
clients = ["Claude", "Cursor", "Zed"]
semantic_search = false
default_dir = "data/fingerprints"
concurrency = 8
# github_token = "ghp_..."
```

**Citation:** `src/mcp_fingerprints/wizard.py`, `src/mcp_fingerprints/cli.py`, `2026-12-08`.

---

## 5. CLI `scan-configs` (alias `scan`) — `src/mcp_fingerprints/cli.py`

| Flag | Default | Behavior |
|---|---|---|
| `--auto` / `--no-auto` | `True` | Automatically search standard system paths for known clients. |
| `--path PATH` | — | Scan a specific config file or directory. For a directory, `cli.py` collects sorted `*.json` (excluding `*.tmp`, `baseline.json`, `scan.json`, `custom_clients.json`), `*.yaml`, and `*.yml`, then passes them to `ConfigScanner.scan(...)`. |
| `--probe-live` / `--no-probe-live` | `True` | Launch/connect to declared stdio/HTTP servers to verify live tool schemas, or skip live probing (safe read-only inventory). |
| `--scan-global` / `--no-scan-global` | `True` (CLI) | Scan globally installed npm packages and `~/.npm/_npx` caches via `NpmGlobalScanner`. |
| `--client CLIENT` | — | Filter standard paths to one registered client (see §6). |
| `--config-file CONFIG_FILE` | — | Path to a single config file (alternative to `--path`). |
| `--custom-clients CUSTOM_CLIENTS` | — | Path to custom client definitions JSON loaded by `ClientRegistry.load_custom_config()`. |
| `--auto-passport` | — | Auto-generate `ServerPackageSpec` passports into `data/fingerprints` for newly discovered active servers (`generate_auto_passport`). |
| `--save-baseline SAVE_BASELINE` | — | Save `InventorySnapshot` JSON (help mentions default `mcp-inventory.json`; the supplied value is used as the path). |
| `--compare-snapshot COMPARE_SNAPSHOT` / `--diff DIFF` | — | Compare the current `InventorySnapshot` against a baseline JSON. |
| `--fail-on-drift` | — | Exit with code `2` if added/removed servers or schema drift are detected. |
| `--format {table,json,markdown,summary,detailed}` | `table` | Output format. |
| `--output OUTPUT` | — | Write a JSON report to the given path. |

> **`scan_global` default divergence:** in the Python `ConfigScanner.scan(...)` API, `scan_global` defaults to `False`; in `scan_local_configs(...)` and the CLI `scan-configs`, it defaults to `True`.

> **`--path` directory nuance:** the CLI's directory collection (sorted globbing) is what feeds multiple files to `ConfigScanner.scan(...)`. Calling `ConfigScanner.scan(paths=[dir])` directly in Python instead looks for `dir / ".cursor" / "mcp.json"` inside the directory. Document the CLI path behavior for fleet sweeps.

**Citation:** `src/mcp_fingerprints/cli.py`, `2026-12-08`.

---

## 6. `ClientRegistry` / `ClientConfigLocator` — 15 Built-in Clients (`src/mcp_fingerprints/config_scanner.py`)

`ClientRegistry._register_builtins()` registers **15 built-in AI clients** across macOS (`darwin`), Linux (`linux`), and Windows (`win32`).

| # | Client ID | macOS | Linux | Windows | Parser |
|---|---|---|---|---|---|
| 1 | `claude-desktop` | `~/Library/Application Support/Claude/claude_desktop_config.json` | `~/.config/claude-desktop/config.json` | `%APPDATA%\Claude\claude_desktop_config.json` | `parse_standard` (`mcpServers`) |
| 2 | `claude-code` | `~/.claude.json`, `<cwd>/.mcp.json` | `~/.claude.json`, `<cwd>/.mcp.json` | `~/.claude.json`, `<cwd>/.mcp.json` | `parse_claude_code` (merges root `mcpServers` and `projects.<proj>.mcpServers` keyed as `{proj}:{name}`) |
| 3 | `cursor` | `~/.cursor/mcp.json`, `<cwd>/.cursor/mcp.json` | `~/.cursor/mcp.json`, `<cwd>/.cursor/mcp.json` | `~/.cursor/mcp.json`, `<cwd>/.cursor/mcp.json` | `parse_standard` (`mcpServers`) |
| 4 | `windsurf` | `~/.codeium/windsurf/mcp_config.json` | `~/.codeium/windsurf/mcp_config.json` | `~/.codeium/windsurf/mcp_config.json` | `parse_standard` (`mcpServers`) |
| 5 | `zed` | `~/.config/zed/settings.json` | `~/.config/zed/settings.json` | `%LOCALAPPDATA%\Zed\settings.json` | `parse_zed` (`context_servers.<name>.command.{path,args,env}`) |
| 6 | `cline` | `~/Library/Application Support/Code/User/globalStorage/saoudrizwan.claude-dev/settings/cline_mcp_settings.json` | `~/.config/Code/User/globalStorage/saoudrizwan.claude-dev/settings/cline_mcp_settings.json` | `%APPDATA%\Code\User\globalStorage\saoudrizwan.claude-dev\settings\cline_mcp_settings.json` | `parse_standard` (`mcpServers`) |
| 7 | `roo-code` | `~/Library/Application Support/Code/User/globalStorage/rooveterinaryinc.roo-cline/settings/cline_mcp_settings.json` | `~/.config/Code/User/globalStorage/rooveterinaryinc.roo-cline/settings/cline_mcp_settings.json` | `%APPDATA%\Code\User\globalStorage\rooveterinaryinc.roo-cline\settings\cline_mcp_settings.json` | `parse_standard` (`mcpServers`) |
| 8 | `goose` | `~/.config/goose/config.yaml` | `~/.config/goose/config.yaml` | `%LOCALAPPDATA%\goose\config.yaml` | `parse_goose` (YAML `extensions.<name>.{cmd,args,envs,uri}`) |
| 9 | `continue` | `~/.continue/config.json` | `~/.continue/config.json` | `~/.continue/config.json` | `parse_continue` (`mcpServers` list or dict) |
| 10 | `junie` (JetBrains Junie) | `<cwd>/.idea/mcp.json` | `<cwd>/.idea/mcp.json` | `<cwd>/.idea/mcp.json` | `parse_standard` (`mcpServers`) |
| 11 | `vscode` (VS Code / GitHub Copilot) | `~/Library/Application Support/Code/User/globalStorage/github.copilot/mcp.json` | `~/.config/Code/User/globalStorage/github.copilot/mcp.json` | `%APPDATA%\Code\User\globalStorage\github.copilot\mcp.json` | `parse_vscode` (`mcpServers` or `servers`, dict or list, nested `command` dicts supported) |
| 12 | `antigravity` | `~/.gemini/config/mcp_config.json` | `~/.gemini/config/mcp_config.json` | `~/.gemini/config/mcp_config.json` | `parse_standard` (`mcpServers`) |
| 13 | `openhands` | `~/.openhands/mcp.json` | `~/.openhands/mcp.json` | `~/.openhands/mcp.json` | `parse_standard` (`mcpServers`) |
| 14 | `trae` | `~/.trae/mcp.json` | `~/.trae/mcp.json` | `~/.trae/mcp.json` | `parse_standard` (`mcpServers`) |
| 15 | `lmstudio` (LM Studio) | `~/.lmstudio/mcp.json` | `~/.lmstudio/mcp.json` | `~/.lmstudio/mcp.json` | `parse_standard` (`mcpServers`) |

### 6.1 Accepted `--client` IDs

`claude-desktop`, `claude-code`, `cursor`, `windsurf`, `zed`, `cline`, `roo-code`, `goose`, `continue`, `junie`, `vscode`, `antigravity`, `openhands`, `trae`, `lmstudio`, or a custom client name.

### 6.2 Parsing notes (`ConfigScanner.scan_file`)

- JSONC: strips `^\s*//.*$` lines before parsing.
- YAML: `.yaml` / `.yml` loaded via `pyyaml` (`yaml.safe_load`).

### 6.3 Custom clients via `--custom-clients`

`ClientRegistry.load_custom_config()` expects a JSON object mapping a client name to a `paths` array. Entries support `~` (via `os.path.expanduser`) and environment variables (via `os.path.expandvars`); files are parsed as `mcpServers`.

```json
{
  "internal-ide": {
    "paths": ["~/.internal-ide/mcp.json", "$XDG_CONFIG_HOME/internal-ide/mcp.json"]
  },
  "corp-agent": {
    "paths": ["/opt/corp-agent/config/mcp.json"]
  }
}
```

**Citation:** `src/mcp_fingerprints/config_scanner.py`, `2026-12-08`.

---

## 7. Global npm & npx Cache Discovery (`NpmGlobalScanner`, `src/mcp_fingerprints/config_scanner.py`)

| Method | Behavior |
|---|---|
| `scan_global_npm()` | Runs `npm root -g`; falls back to `/usr/local/lib/node_modules`, `/opt/homebrew/lib/node_modules`, `~/.nvm/versions/node/*/lib/node_modules`, `%APPDATA%\npm\node_modules`. |
| `scan_npx_cache()` | Inspects `~/.npm/_npx/*/node_modules` (macOS/Linux) or `%LOCALAPPDATA%\npm-cache\_npx\*\node_modules` (Windows). |
| `_is_mcp_package(package_json)` | Matches when `dependencies`/`devDependencies` include `@modelcontextprotocol/sdk`, `rmcp`, or `@modelcontextprotocol/server-*`; or `keywords` include `mcp` / `mcp-server` / `modelcontextprotocol`; or a `bin` name contains `"mcp"`. |

**Citation:** `src/mcp_fingerprints/config_scanner.py`, `2026-12-08`.

---

## 8. Live Probing & Credential Sanitization (`src/mcp_fingerprints/prober.py`, `src/mcp_fingerprints/runtime_sandbox.py`)

- With `probe_live=True`, `McpStdioProber` calls `sanitize_environment()` before spawning subprocesses.
- Stripped env prefixes: `AWS_`, `GITHUB_TOKEN`, `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `SSH_`. `PATH` is preserved.
- `--no-probe-live` never executes untrusted local servers — the recommended mode for fleet inventory sweeps and MDM / read-only SecOps audits.

**Citation:** `src/mcp_fingerprints/prober.py`, `src/mcp_fingerprints/runtime_sandbox.py`, `2026-12-08`.

---

## 9. Baseline & Drift Engine (`src/mcp_fingerprints/snapshot_diff.py`)

| Symbol | Role |
|---|---|
| `InventorySnapshot` | serialized inventory state |
| `DiscoveredServer` | per-server record |
| `ServerDriftDetail` | per-server drift detail |
| `DiffResult` | diff result model |
| `InventoryDiffer` | diff engine |
| `compare_snapshots` | snapshot comparison entrypoint |
| `save_inventory_snapshot` | snapshot persistence |

- Servers are keyed by `(client_name, server_name)`.
- Detects: added servers, removed servers, version changes, `toolset_canonical_hash` drift, and per-tool parameter/description/required mutations.

**Citation:** `src/mcp_fingerprints/snapshot_diff.py`, `2026-12-08`.

---

## 10. `mcp-vulnerabilities` Integration (`mcp-vuln`)

### 10.1 `mcp-vuln audit --all-clients`

| Flag | Purpose |
|---|---|
| `--all-clients` | Scan every supported client config. |
| `--client` | Restrict to a specific client. |
| `--global` | Include global/site-wide discovery. |
| `--custom-config` | Custom client config mapping. |
| `--config` | Specific config file. |
| `--package` | Audit a named package directly. |
| `--verify-signatures` | Verify package signatures. |
| `--strict-integrity` | Enforce integrity checks. |
| `--save-baseline` | Persist a baseline. |
| `--diff` / `--diff-baseline` | Diff current findings against a baseline. |
| `--fail-on-drift` | Non-zero exit on drift. |
| `--severity-threshold` | Minimum severity filter. |
| `--min-epss` | Minimum EPSS score filter. |
| `--format {table,json,sarif,cyclonedx,sbom}` | Output format. |

**Citation:** `src/mcp_vulnerabilities/cli/parser.py`, `src/mcp_vulnerabilities/cli/handlers/audit.py`, `2026-12-08`.

### 10.2 `UniversalClientConfigScanner` (`src/mcp_vulnerabilities/audit/parsers.py`)

`SUPPORTED_CLIENTS` defines **24 client IDs**:

`claude_desktop`, `claude_code`, `cursor`, `windsurf`, `zed`, `cline`, `roo_code`, `goose`, `continue`, `jetbrains_junie`, `vscode`, `antigravity`, `openhands`, `trae`, `lm_studio`, `librechat`, `openwebui`, `copilot_cli`, `typingmind`, `chatbox`, `bolt`, `jan`, `enso`, `sourcegraph_cody`.

- `scan_global()` provides global discovery.
- `ClientConfigParser.parse_file()` handles JSON, JSONC (`/* */` and `//` comments, trailing commas, UTF-8 BOM), and YAML.
- Redacts sensitive env keys (`KEY|TOKEN|SECRET|PASSWORD|AUTH|CREDENTIAL|DATABASE_URL|CONNECTION_URL`, or credentialed URLs matching `://user:pass@`) as `***REDACTED***`.
- Extracts package/version from: `npx` / `pnpx` / `bunx` (npm), `uvx` / `pipx` (PyPI), `python` / `python3 -m` (PyPI), `node` (npm), `docker` (Docker).
- Enriches unpinned servers via `FingerprintVersionResolver`, then matches against the **973** OSV 1.6.0 advisories plus OpenSSF Malicious Packages and EPSS scores.

> **Count caveat:** the `mcp-vuln` CLI `--help` text still says "9 supported AI clients" while the code covers **24**. Cite the code count.

**Citation:** `src/mcp_vulnerabilities/audit/parsers.py`, `2026-12-08`.

---

## 11. Competitive Context (per `comparison.md`)

`mcp-fingerprints` + `mcp-vulnerabilities` are **complements** to semantic scanners such as `snyk/agent-scan`:

- `snyk/agent-scan` analyzes tool descriptions and agent skills for prompt injection/malware, requires `SNYK_TOKEN`, and (per the matrix) skips stdio in background mode without consent.
- The promoted pair adds: offline `passports.json.gz` + OSV 1.6.0 correlation, tri-layer server identity, and drift baselines — **without an account or API key**.

Framing rule for the article: recommend running a content scanner *and* an identity/CVE check; they answer different questions.

---

## 12. External Reference Repositories (verified `gh api`, 2026-12-08)

| Repo | Archived | Stars | Description |
|---|---|---:|---|
| `modelcontextprotocol/servers` | `false` | `92,650` | "Model Context Protocol Reference Servers" |
| `microsoft/vscode` | `false` | `195,800` | "Visual Studio Code" |
| `snyk/agent-scan` | `false` | `3,330` | "Security scanner for AI agents, MCP servers and agent skills." |

---

## 13. Quick Reference — What to Cite Where

| Claim in article | Source |
|---|---|
| 15 built-in client config paths | `src/mcp_fingerprints/config_scanner.py` (`ClientRegistry._register_builtins()`) |
| `--no-probe-live` / `--scan-global` behavior | `src/mcp_fingerprints/cli.py` |
| `~/.mcp_fingerprints.toml` schema & `load_user_config` | `src/mcp_fingerprints/wizard.py` |
| Fleet inventory API | `src/mcp_fingerprints/__init__.py` (`scan_local_configs`) |
| npm/npx discovery | `src/mcp_fingerprints/config_scanner.py` (`NpmGlobalScanner`) |
| Drift detection | `src/mcp_fingerprints/snapshot_diff.py` |
| 6,675 passports / 4,370 tool signatures | `passports.json.gz` (`version 1.0.0`), `2026-12-08` |
| 973 OSV 1.6.0 advisories | `vulnerabilities.json.gz` (`version 1.0.0`, `schema_version 1.6.0`), `2026-12-08` |
| 24 supported clients in `mcp-vuln` | `src/mcp_vulnerabilities/audit/parsers.py` (`SUPPORTED_CLIENTS`) |
