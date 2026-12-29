# Technical Background — Article #N06

**Verified:** `as of 2026-12-27` against `JMartynov/mcp-vulnerabilities` (`v1.8.33`, commit `7fee1672`) and `JMartynov/mcp-fingerprints` (`v1.6.8`, commit `ea364da0`).
**Scope:** Verified dossier of read-path schema normalization across 15 core / 24 `--all-clients` adapters, CLI `--client` normalization, CST/AST comment-preserving writers (`ruamel.yaml`, `tomlkit`, `patch_jsonc`), and CI documentation-parity gates.

---

## 1. Repository & Module Map

| Area | Repo & Exact File Path | Key Symbols |
|:---|:---|:---|
| Multi-client discovery & normalization (15 core / 24 extended) | `mcp-vulnerabilities`: `src/mcp_vulnerabilities/audit/parsers.py` | `DiscoveredClientServer`, `ClientConfigParser`, `UniversalClientConfigScanner` |
| Comment-preserving remediation & quarantine | `mcp-vulnerabilities`: `src/mcp_vulnerabilities/audit/fixer.py` | `ClientConfigFixer`, `_yaml`, `_loads_for_format`, `_dumps_for_format`, `_server_containers` |
| CLI `--client` normalization & `fix` dispatch | `mcp-vulnerabilities`: `src/mcp_vulnerabilities/cli/handlers/audit.py` | `_normalize_client_name`, `_validate_client_name`, `handle_audit`, `handle_fix` |
| CLI parser help & client counts | `mcp-vulnerabilities`: `src/mcp_vulnerabilities/cli/parser.py` | `create_parser` (`--all-clients`, `--client`) |
| AST / argparse doc parity tests | `mcp-vulnerabilities`: `tests/test_documentation_parity.py` | `test_supported_client_count_parity_in_cli_help`, `test_readme_client_coverage_parity` |
| Fixer & `.cursorrules` regression suites | `mcp-vulnerabilities`: `tests/unit/test_fixer.py`, `tests/audit/test_fix_cli_and_cursorrules.py`, `tests/test_multiclient_autofix_and_hub.py` | `test_quarantine_yaml_config_preserves_comments`, `test_quarantine_toml_config_preserves_comments` |
| Client registry & dialect closures (15 built-ins + custom) | `mcp-fingerprints`: `src/mcp_fingerprints/config_scanner.py` | `ClientRegistry`, `ClientConfigLocator`, `ConfigScanner`, `NpmGlobalScanner` |
| Additive JSONC patching & 6 client exporters | `mcp-fingerprints`: `src/mcp_fingerprints/config_exporter.py` | `SUPPORTED_CLIENTS`, `patch_jsonc`, `ConfigExporter`, `extract_base_config` |
| JSONC patcher unit tests | `mcp-fingerprints`: `tests/test_config_exporter_extended.py`, `tests/test_live_config_scanner_tamper_drift.py` | `test_patch_jsonc_preserves_comments`, `test_patch_jsonc_empty_config` |

---

## 2. Read-Path Schema Normalization (`15` Core vs. `24` `--all-clients`)

### A. `mcp-vulnerabilities` (`src/mcp_vulnerabilities/audit/parsers.py`)

1. **Tiered Client Coverage:**
   - **15 Core Clients (`ClientConfigParser.get_standard_config_paths()`):** Checks platform-specific paths (macOS `Library/Application Support/...`, Linux `~/.config/...`, Windows `%APPDATA%` / `%LOCALAPPDATA%`, plus CWD project files) across 15 clients: `Claude Desktop`, `Claude Code`, `Cursor`, `Windsurf`, `Zed`, `Cline`, `Roo Code`, `Goose`, `Continue`, `JetBrains Junie`, `VS Code`, `Antigravity`, `OpenHands`, `Trae`, and `LM Studio`.
   - **24 Extended Clients (`UniversalClientConfigScanner.SUPPORTED_CLIENTS`):** Adds 9 additional clients (`librechat`, `openwebui`, `copilot_cli`, `typingmind`, `chatbox`, `bolt`, `jan`, `enso`, `sourcegraph_cody`) for `mcp-vuln audit --all-clients` and `mcp-vuln fix --all-clients`.
   - **Global npm / npx Fallback:** `UniversalClientConfigScanner.scan_global()` wraps `NpmGlobalScanner.scan_global_npm()` and `scan_npx_cache()`, normalizing client labels to `"global_npm"` and `"npx_cache"`.
2. **Pre-Parse Hygiene & Format Routing (`ClientConfigParser.parse_file`):**
   - **Instruction File Gate (`is_instruction_file`):** Immediately returns `[]` for `.cursorrules`, `*.mdc`, `skill.md`, `claude.md`, `agents.md`, and `copilot-instructions.md` so prose/Markdown never hits JSON/YAML error logs (verified by `test_cursorrules_excluded_from_json_yaml_parser_and_fixer`).
   - **UTF-8 BOM Strip:** Strips leading `\ufeff` before parsing.
   - **TOML Pre-Routing:** Checks `if path.suffix.lower() == ".toml":` and parses via `tomllib.loads(text)` (Python 3.11+ stdlib `tomllib`, falling back to `tomli>=2.0.0` on 3.10) **before** running JSONC comment/trailing-comma regexes. This avoids corrupting TOML strings or `#` comments.
   - **JSONC Cleaning & Fallback:** Strips `/* ... */` block comments, strips `//` line comments using a string-literal-aware regex (`("(?:\\.|[^"\\])*")|(//.*?\n|//.*?$)` so `https://` inside JSON strings is preserved), strips trailing commas before `]` or `}`, then tries `json.loads` with fallback to `yaml.safe_load`.
3. **Container & Entry Normalization (`parse_dict` + `_parse_server_entry` → `DiscoveredClientServer`):**
   - **Root Container Lookup:** Checks `mcpServers`, `mcp_servers`, `context_servers` (Zed), `servers` (VS Code), `extensions` (Goose), `mcp.servers` (OpenHands), `experimental.modelContextProtocolServers` (legacy Continue), and `projects.<project>.mcpServers` (Claude Code per-project scoping, emitting `<project>:<server>` names). Also handles root-level dicts whose values contain `command`/`args`/`cmd`/`url`.
   - **List vs. Dict Containers:** Accepts both `dict[str, dict]` and `list[dict]` (e.g., Continue `config.yaml` or OpenHands `[[mcp.servers]]` arrays with `name`).
   - **Per-Server Field Normalization:**
     - Flattens nested `conf["transport"]` (Continue).
     - Resolves `command` vs. `cmd`, `url` vs. `uri`, `env` vs. `envs`.
     - Flattens Zed's nested `command: {"path": "...", "args": [...], "env": {...}}` object.
     - Normalizes Windows `\\` path separators in `command` to `/`, expands env vars in `args` via `os.path.expandvars`, and extracts package/version/ecosystem across `npx`/`pnpx`/`bunx` (`npm`), `uvx`/`pipx`/`python`/`python3` (`PyPI`), `node` (`npm`), and `docker` (`Docker`).
     - Redacts sensitive `env` values (`KEY|TOKEN|SECRET|PASSWORD|AUTH|CREDENTIAL|DATABASE_URL|CONNECTION_URL` or `://user:pass@` URLs) to `"***REDACTED***"`.

### B. `mcp-fingerprints` (`src/mcp_fingerprints/config_scanner.py`)

- **`ClientRegistry` (15 Built-in Clients + Custom Configs):** Registers 15 built-ins using kebab-case names (`claude-desktop`, `claude-code`, `cursor`, `windsurf`, `zed`, `cline`, `roo-code`, `goose`, `continue`, `junie`, `vscode`, `antigravity`, `openhands`, `trae`, `lmstudio`) plus `load_custom_config(custom_clients_path)` for user JSON definitions.
- **Dedicated Adapter Closures:**
  - `parse_standard` (`mcpServers`),
  - `parse_claude_code` (`mcpServers` + `projects.<proj>.mcpServers`),
  - `parse_zed` (`context_servers` → maps `command.path` to `command`),
  - `parse_vscode` (`mcpServers` or `servers`, dict or list, nested `command.command`),
  - `parse_goose` (`extensions` → maps `cmd`, `envs`, `uri`),
  - `parse_continue` (`mcpServers` as list or dict).
- **Cross-Repo Boundary Observation:** `mcp-fingerprints` `ConfigScanner.scan_file()` handles JSON/JSONC (`^\s*//.*$`) and YAML (`pyyaml`), whereas `mcp-vulnerabilities` `ClientConfigParser.parse_file()` adds inline `//` + `/* */` + trailing-comma JSONC cleaning and `.toml` support (`tomllib`).

---

## 3. CLI `--client` Normalization & Naming Parity

- **In `mcp-vulnerabilities/src/mcp_vulnerabilities/cli/handlers/audit.py`:**
  - `_normalize_client_name(client: str) -> str`: runs `client.strip().lower()` and maps `"claude"` → `"claude_desktop"`.
  - `_validate_client_name(client: str) -> str`: validates against `UniversalClientConfigScanner.SUPPORTED_CLIENTS` (24 snake-case names); prints supported clients + alias hint to `stderr` and exits with code `2` on unknown input.
  - Note that `UniversalClientConfigScanner.get_client_paths(client_name)` also accepts both `"claude"` and `"claude_desktop"`.
- **In `mcp-fingerprints/src/mcp_fingerprints/cli.py` & `config_exporter.py`:**
  - `export-config` uses `choices=["claude", "cursor", "cline", "zed", "windsurf", "docker"]` (`6` targets in `config_exporter.SUPPORTED_CLIENTS`) and supports `--target` as an alias for `--client`.
  - `ClientRegistry` uses kebab-case (`claude-desktop`, `claude-code`, `roo-code`), while `mcp-vulnerabilities` uses snake-case (`claude_desktop`, `claude_code`, `roo_code`, `jetbrains_junie`, `lm_studio`). Documenting this cross-repo naming boundary prevents silent flag mismatches when bridging the two tools.

---

## 4. Write-Path Architecture: CST/AST & Surgical Patching

Verified library versions in `mcp-vulnerabilities` (`pyproject.toml` & `.venv`, `2026-12-27`):
- `ruamel.yaml`: `0.19.1` (`>=0.18.0` declared)
- `tomlkit`: `0.15.3` (`>=0.12.0` declared)
- `pyyaml`: `>=6.0` (used for read fallback; **not** used for comment-preserving writes)

### A. `ClientConfigFixer` (`mcp-vulnerabilities/src/mcp_vulnerabilities/audit/fixer.py`)

Uses two distinct write strategies:

1. **Version-Pinning & Bumping (Non-Malware CVEs):**
   - Performs targeted regex replacement directly on `original_text` so **every** JSONC, YAML, and TOML comment, trailing comma, quote style, and key order remains untouched:
     - Pinned packages: replaces `({pkg}@){old}` (npm), `({pkg}(?:==|>=|<=|>|<|~=|@)){old}` (PyPI), `({pkg}:){old}` (Docker).
     - Unpinned packages: replaces `"{pkg}"` (not followed by `:`), `'{pkg}'`, and YAML list items `(?m)^([ \t]*-[ \t]+){pkg}(?=[ \t]*(?:#.*)?$)` without touching mapping keys, `#` comments, or substring matches (`other-pkg`, `pkg-extra`).
   - Dry-run is the **default** (`dry_run=True` unless `--write` is passed; passing both `--dry-run` and `--write` exits with code `2`).
   - Writes create an atomic backup (`<file>.bak.<YYYYMMDDHHMMSS>` via `shutil.copy2`) and commit via `<file>.tmp` + `os.replace()`.
2. **Malicious-Package Quarantine (`MAL-*` via `OpenSsfMaliciousSync`):**
   - Detects format via `_detect_format()` (`.yaml`/`.yml` → `"yaml"`, `.toml` → `"toml"`, otherwise `"json"`).
   - Loads CST/AST via `_loads_for_format()`:
     - **YAML:** `YAML()` with `y.preserve_quotes = True` (`ruamel.yaml` round-trip CommentedMap/CommentedSeq) — preserves header `#` comments, inline `#` comments, quotes, and ordering.
     - **TOML:** `tomlkit.parse(text)` — preserves `#` comments, `[mcp]` / `[[mcp.servers]]` table layout, and inline comments.
     - **JSON:** `_loads_lenient(text)` (strips `/* */`, `//` not preceded by `:`, and trailing commas).
   - Mutates the matching server dict via `_find_server_entry(data, server.server_name)` (`_server_containers` handles `mcpServers`, `servers`, `mcp_servers`, `context_servers`, `extensions`, `mcp.servers`, `projects.<proj>.mcpServers`, and list items), setting `entry["disabled"] = True` and `entry["_quarantined_reason"] = f"MALICIOUS PACKAGE {server.package_name} ({mal_id})"` — explicitly **no** `# QUARANTINED:` comment injection inside JSON.
   - Serializes via `_dumps_for_format()`: `ruamel.yaml` (`StringIO`), `tomlkit.dumps(data)`, or `json.dumps(data, indent=2) + "\n"`.
   - **Verified Honest Boundary:** On `.json`/`.jsonc` configs, the malware quarantine path calls `json.dumps`, which strips JSONC comments—unlike regex version-pinning or `mcp-fingerprints`'s `patch_jsonc`.

### B. `patch_jsonc` (`mcp-fingerprints/src/mcp_fingerprints/config_exporter.py`)

- **Additive Comment-Preserving JSONC Injection:**
  - `extract_base_config(passport)` normalizes a passport's connection into a neutral dict (`stdio` or `sse`/`streamable-http`/`http`), and each `ConfigExporter` subclass transforms it to target dialect (`ZedExporter` wraps `{"command": {"path", "args", "env"}}` under `context_servers`; `ClineExporter` injects `disabled: false, autoApprove: []`).
  - `patch_jsonc(config_str, root_key, server_name, server_config)` finds `"{root_key}"\s*:\s*{` via regex and inserts the serialized server entry immediately after the opening `{` (with comma handling for non-empty vs. empty blocks), or appends `"{root_key}": { ... }` before the final `}` (inserting a leading comma only if needed).
  - **Verified Honest Boundary:** Preserves `//` and `/* */` comments and trailing commas elsewhere in the file, but assumes 2-space / 6-space indentation for inserted blocks and does not deduplicate if `server_name` already exists under `root_key`.

---

## 5. CI Documentation Parity Gates (`tests/test_documentation_parity.py`)

- Parses `src/mcp_vulnerabilities/cli/parser.py` via Python `ast` and inspects `argparse._SubParsersAction` directly (`_get_cli_parser()`, `_find_option_action()`).
- Asserts exact client counts stay synchronized across code, help text, and docs:
  - `len(UniversalClientConfigScanner.SUPPORTED_CLIENTS)` (`24`) in `--all-clients` help for both `audit` and `fix`, and in `docs/SPECIFICATION.md` (`24-client`) and `README.md` (`**24**`).
  - `15` core paths in `audit` help and `README.md` (`**15**`), and `6` export-config clients in `README.md` (`**6**`).
  - Every client name in `SUPPORTED_CLIENTS` appears in `audit --client` help; legacy counts (`9 supported AI clients`, `17-Client`, `Amazon Q Developer`) fail the build.

---

## 6. Verified Local Test Results (`as of 2026-12-27`)

- `mcp-vulnerabilities` (`uv run pytest tests/unit/test_fixer.py tests/test_documentation_parity.py tests/audit/test_fix_cli_and_cursorrules.py -q`): **`29 passed in 0.22s`**
- `mcp-fingerprints` (`uv run pytest tests/test_config_exporter_extended.py tests/test_live_config_scanner_tamper_drift.py -q`): **`10 passed in 0.15s`**
