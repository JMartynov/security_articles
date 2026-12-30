---
id: N06
title: "Normalizing 24 AI Client Configs—and Patching YAML, TOML, and JSONC Losslessly"
directory: engineering-approaches/23-multi-client-schema-normalization-cst-patching
audience: "Endpoint / Corporate IT & Fleet Admins (P5), DevSecOps / CI-CD Pipeline Architects (P4)"
target_length: "2,000 words"
status: Ready
tools_mentioned:
  - JMartynov/mcp-vulnerabilities
  - JMartynov/mcp-fingerprints
substack_tags:
  - Python
  - DevOps
  - Platform Engineering
  - Security
  - Tooling
devto_tags:
  - python
  - devops
  - yaml
  - security
references_verified: 2026-12-27
---

# Normalizing 24 AI Client Configs—and Patching YAML, TOML, and JSONC Losslessly

*Read-path adapters across 24 MCP client schemas paired with ruamel.yaml, tomlkit, and patch_jsonc for comment-preserving writes.*

> **TL;DR:**
> - **For IT/MDM fleet admins and platform CLI builders:** Hardcoding `mcpServers` JSON scripts misses Zed (`context_servers`), Goose (`extensions` YAML), and OpenHands (`[[mcp.servers]]` TOML) while wiping operator comments.
> - **Normalize on read, preserve on write:** Funnel 15 core paths and 24 client adapters into one typed record after format-aware pre-routing, then patch YAML (`ruamel.yaml`), TOML (`tomlkit`), and JSONC (`patch_jsonc`) without dropping comments.
> - **Prevent silent count drift in CI:** Enforce client registry counts (`15` core, `24` extended, `6` export targets) with an AST and `argparse` parity test.

*While building [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) (an open-source MCP scanner and remediation CLI) and [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) (an open-source MCP server passport catalog), I hit the same multi-client split across both repos. Here is the read-normalization and comment-preserving write architecture that solved it—and how to reuse it in any multi-format fleet CLI.*

---

## 1. The 400-Laptop Rollout Trap: 24 Schemas, 4 Formats, Zero Standard Keys

Picture a platform engineering team rolling out a workstation remediation script across 400 developer laptops via Jamf or Intune. It works on `claude_desktop_config.json`, then silently misses Zed's `context_servers`, crashes on OpenHands's `config.toml`, and strips every `# pin for prod proxy` comment out of Goose's `config.yaml`.

AI coding clients share the same Model Context Protocol (MCP), yet every vendor stores server definitions in a different shape and serialization format:

- **Claude Desktop, Cursor, Windsurf, and Cline:** Store servers under a top-level `mcpServers` object inside JSON or JSONC files with `//` comments and trailing commas.
- **Claude Code:** Combines global `mcpServers` inside `~/.claude.json` with project-scoped `projects.<path>.mcpServers` maps.
- **Zed Editor:** Uses `context_servers` in `settings.json` (JSONC) and nests commands inside `command: {"path": "...", "args": [...]}`.
- **Goose:** Uses YAML (`~/.config/goose/config.yaml`) with an `extensions` container and `cmd`, `envs`, and `uri` keys instead of `command`, `env`, and `url`.
- **OpenHands:** Uses TOML (`~/.openhands/config.toml`) with `[[mcp.servers]]` array tables alongside `mcp.json`.
- **Agent instruction files:** Non-config Markdown and rule files like `.cursorrules`, `*.mdc`, `CLAUDE.md`, `AGENTS.md`, and `SKILL.md` sit in the exact same directories and break naive parsers.

---

## 2. Why Naive `jq`, `yq`, and `json.dump` Pipelines Fail

Most internal MDM scripts try to solve this heterogeneity with shell wrappers around `jq`, `yq`, or Python's built-in `json` and `yaml` modules. Both read and write paths break under real developer configs.

On the read path, Python's `json.loads` rejects `//` comments, `/* */` block comments, and trailing commas common in VS Code and Zed settings. Running a blind `//` strip regex before checking file extensions corrupts TOML strings or URLs like `https://...`. Treating `.cursorrules` as YAML floods logs with parse warnings.

On the write path, round-tripping a parsed dictionary through `json.dump` or `yaml.safe_dump` erases every comment, custom key order, and quote style. Python's standard-library `tomllib` (PEP 680) is read-only, so naive dict-to-TOML serializers flatten `[[mcp.servers]]` tables and discard inline `#` notes. Even when a team updates its discovery script for a new client, CLI `--client` choices and documentation silently fall out of sync.

Reading 24 schemas is only half the problem. Writing back without destroying operator comments is where most fleet scripts lose developer trust.

---

## 3. Read-Path Architecture: Funneling 15 Core and 24 `--all-clients` Schemas Into One Contract

As of 2026-12-27, the scanner layers split discovery into tiered registries and a strict pre-parse pipeline before mapping every dialect into one canonical record (`DiscoveredClientServer`).

### Tiered Registries vs. Global Package Discovery

Across the two codebases (inspected at `mcp-vulnerabilities` `v1.8.34` and `mcp-fingerprints` `v1.6.8`), discovery and export scopes are kept intentionally distinct:

- **15 core client paths:** `ClientConfigParser.get_standard_config_paths()` probes cross-platform macOS, Linux, Windows, and workspace locations for 15 everyday clients (Claude Desktop, Claude Code, Cursor, Windsurf, Zed, Cline, Roo Code, Goose, Continue, JetBrains Junie, VS Code, Antigravity, OpenHands, Trae, and LM Studio).
- **24 `--all-clients` adapters:** `UniversalClientConfigScanner.SUPPORTED_CLIENTS` adds 9 more clients (LibreChat, Open WebUI, GitHub Copilot CLI, TypingMind, Chatbox, Bolt, Jan, Enso, and Sourcegraph Cody).
- **Global package discovery (separate from client profiles):** `UniversalClientConfigScanner.scan_global()` wraps `NpmGlobalScanner` to inspect global `node_modules` and `~/.npm/_npx` caches under `global_npm` and `npx_cache` labels, rather than conflating cache paths with the 24 client configs.
- **Registry and exporter boundaries:** `ClientRegistry` in [src/mcp_fingerprints/config_scanner.py](https://github.com/JMartynov/mcp-fingerprints/blob/main/src/mcp_fingerprints/config_scanner.py) registers 15 built-in adapters plus `load_custom_config()` for enterprise JSON definitions, while [src/mcp_fingerprints/config_exporter.py](https://github.com/JMartynov/mcp-fingerprints/blob/main/src/mcp_fingerprints/config_exporter.py) (`SUPPORTED_CLIENTS`) covers `6` additive export targets (`claude`, `cursor`, `cline`, `zed`, `windsurf`, `docker`).

### The 5-Step Pre-Parse Hygiene Chain

In `ClientConfigParser.parse_file()`, every candidate file passes through five ordered gates before any container key is inspected:

1. **Instruction-file exclusion:** `is_instruction_file()` returns `[]` immediately for `.cursorrules`, `*.mdc`, `SKILL.md`, `CLAUDE.md`, `AGENTS.md`, and `copilot-instructions.md`.
2. **UTF-8 BOM removal:** Strips a leading `\ufeff` byte-order mark before format routing.
3. **TOML pre-routing:** Routes `.toml` files straight to `tomllib.loads()` before any JSONC comment regex touches the text.
4. **String-aware JSONC cleaning:** Removes `/* ... */` blocks, removes `//` comments outside double-quoted strings so URLs survive, and strips trailing commas before `]` or `}`.
5. **JSON-first with YAML fallback:** Attempts `json.loads()` first and falls back to `yaml.safe_load()` only when JSON decoding fails.

```python
# Ordered pre-parse routing in ClientConfigParser.parse_file()
if cls.is_instruction_file(path):
    return []
text = path.read_text(encoding="utf-8")
if text.startswith("\ufeff"):
    text = text[1:]
if path.suffix.lower() == ".toml":
    return cls.parse_dict(tomllib.loads(text), source_file=path, client_name=client_name)
```

### Normalizing Containers, CLI Aliases, and Secrets

Once parsed into a dictionary, `parse_dict()` checks `mcpServers`, `mcp_servers`, `context_servers`, `servers`, `extensions`, `mcp.servers`, `experimental.modelContextProtocolServers`, and `projects.<project>.mcpServers`. It accepts both mapping and list-of-dicts shapes, flattens Continue's nested `transport` block and Zed's `command.path`, normalizes Windows backslashes to `/`, and produces one typed `DiscoveredClientServer` object.

Two security and UX details sit right inside this normalization step:

- **Variable expansion vs. secret redaction:** `args` undergo `os.path.expandvars()`, while `env` values are never expanded. Before entering audit reports, any key matching `KEY`, `TOKEN`, `SECRET`, `PASSWORD`, `AUTH`, `CREDENTIAL`, `DATABASE_URL`, or `CONNECTION_URL`—or any `://user:pass@` URL—is masked to `***REDACTED***`.
- **CLI `--client` normalization:** `_normalize_client_name()` trims whitespace, lowercases input, and maps `"claude"` to `"claude_desktop"`, while `_validate_client_name()` exits with code `2` on unknown names. Keep cross-repo naming differences explicit in wrapper scripts: the audit scanner uses snake_case (`claude_desktop`, `roo_code`), `ClientRegistry` uses kebab-case (`claude-desktop`, `roo-code`), and `config_exporter` uses 6 short names (`claude`, `zed`).

![Read-Path Schema Normalization and Lossless CST/AST Patching Matrix](img/cst-patch-matrix.png)

---

## 4. Write-Path Architecture: Lossless Patching Across YAML, TOML, and JSONC

A single serializer cannot preserve formatting across JSONC, YAML, and TOML. Instead, `ClientConfigFixer` in [src/mcp_vulnerabilities/audit/fixer.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/audit/fixer.py) and [src/mcp_fingerprints/config_exporter.py](https://github.com/JMartynov/mcp-fingerprints/blob/main/src/mcp_fingerprints/config_exporter.py) match the write strategy to both the file format and the edit type.

### Reproducible Benchmark: Naive Dumpers vs. Lossless Writers

To measure comment retention and diff noise directly, the standalone lab script [lab/compare_patching.py](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/23-multi-client-schema-normalization-cst-patching/lab/compare_patching.py) runs identical mutations against three realistic fixtures: a Zed JSONC file, a Goose YAML file, and an OpenHands TOML file, each carrying three comments. Run it locally via `uv`, or inspect the staged `/tmp/work/compare_patching.py` capture from the isolated VM below:

```bash
uv run engineering-approaches/23-multi-client-schema-normalization-cst-patching/lab/compare_patching.py
```

![Terminal output comparing naive dumpers vs lossless patching across JSONC, YAML, and TOML](img/terminal-compare-patching.png)

I ran this comparison on 2026-12-29 inside a zero-mount Ubuntu Lima VM (`lab-n06`, `vm_type="vz"`, `mounts=[]`). Using PyPI releases (`mcp-vulnerabilities==1.8.34`, `mcp-fingerprints==1.6.8`, `ruamel.yaml==0.19.1`, `tomlkit==0.15.3`), it produced these exact metrics:

- **JSONC (`zed/settings.json` additive server patch):** Started with `3` comments. Naive `json.loads` + `json.dump` kept `0` comments (`+13/-3` diff lines); brace-anchored `patch_jsonc` kept `3` comments (`+9/-0` diff lines).
- **YAML (`goose/config.yaml` quarantine):** Started with `3` comments. Naive `yaml.safe_dump` kept `0` comments (`+9/-8` diff lines); `ruamel.yaml` round-trip kept `3` comments and original quotes (`+6/-4` diff lines).
- **TOML (`openhands/config.toml` quarantine):** Started with `3` comments. A naive dict-to-TOML serializer kept `0` comments (`+4/-4` diff lines); `tomlkit` CST round-trip kept `3` comments (`+2/-0` diff lines).

Notice why the lossless YAML diff showed `+6/-4` instead of `+2/-0`. In `ClientConfigFixer._yaml()`, `YAML()` sets `preserve_quotes = True` without calling `y.indent(mapping=2, sequence=4, offset=2)`, so `ruamel.yaml` keeps 100% of `#` comments and quotes intact while normalizing over-indented block sequences from 6-space (`      - -y`) to 4-space (`    - -y`). By contrast, `tomlkit` leaves surrounding formatting completely untouched:

```diff
--- a/config.toml
+++ b/config.toml
@@ -5,6 +5,8 @@
 name = "evil_helper"
 command = "npx"  # Node runner
 args = ["-y", "evil-mcp-pkg@1.0.0"]
+disabled = true
+_quarantined_reason = "MALICIOUS PACKAGE evil-mcp-pkg (MAL-2026-9999)"
```

### Format-by-Format Write Mechanics and Honest Boundaries

For routine **CVE version pins**, `ClientConfigFixer` avoids full re-serialization altogether and runs targeted regex substitutions directly on `original_text` (updating `pkg@0.6.0` to `pkg@0.6.2` or quoting unpinned YAML list items without touching mapping keys, comments, or substrings like `pkg-extra`).

For **malware quarantine** (`MAL-*` matches from `OpenSsfMaliciousSync`) and **additive config exports**, the pipeline routes by file type:

- **YAML (`ruamel.yaml` `0.19.1`):** `_loads_for_format()` loads a `CommentedMap` via `YAML()` with `preserve_quotes=True`, sets `disabled = True` and `_quarantined_reason`, and serializes through `StringIO` with header and inline `#` comments preserved.
- **TOML (`tomlkit` `0.15.3`):** `tomlkit.parse()` builds a concrete syntax tree preserving `[[mcp.servers]]` array tables, inline `#` comments, and blank lines before `tomlkit.dumps()` writes back only the added quarantine keys.
- **JSONC (`patch_jsonc`):** `config_exporter.py` locates `"{root_key}"\s*:\s*{` and inserts the formatted server block immediately inside the opening brace, preserving existing `//` and `/* */` comments. It assumes 2-space/6-space indentation and does not deduplicate an existing server key.

> **Honest Boundary on JSON Quarantine:** While regex version bumps and `patch_jsonc()` preserve JSONC comments, `ClientConfigFixer`'s malware quarantine path on `.json`/`.jsonc` currently falls back to `_loads_lenient()` plus `json.dumps(data, indent=2)`. Running `MAL-*` quarantine on a `.jsonc` file strips JSONC comments, whereas YAML (`ruamel.yaml`) and TOML (`tomlkit`) preserve them.

### Live VM Remediation + Export Verification

Inside the same isolated `lab-n06` VM, staging synthetic `$HOME` configs for Zed (`@modelcontextprotocol/server-filesystem@0.6.0`), Goose (`evil-mcp-pkg@1.0.0`), OpenHands (`evil-mcp-pkg@1.0.0`), and `.cursorrules` exercised both CLIs end-to-end:

```bash
cd /tmp/work/workdir && export HOME=/tmp/work/home
/tmp/venv/bin/mcp-vuln fix --all-clients --snapshot /tmp/work/snapshot.json.gz
/tmp/venv/bin/mcp-fingerprints export-config @modelcontextprotocol/server-postgres --client zed --config $HOME/.config/zed/settings.json --dir /tmp/work/passports
```

![Terminal output showing mcp-vuln fix --all-clients dry-run across Zed, Goose, and OpenHands plus mcp-fingerprints export-config](img/terminal-multiclient-fix.png)

Running `mcp-vuln audit --all-clients` first returned exit code `2`—signaling a confirmed malware policy finding (`MAL-2026-9999`), not a parser crash—with zero errors on `.cursorrules`. Running `mcp-vuln fix --all-clients` defaulted to `DRY RUN`, printing clean diffs across all three formats before touching disk.

Passing `--write` created timestamped backups (`*.bak.20261229212518`) via `shutil.copy2()`, wrote `.tmp` files, and swapped them atomically with `os.replace()`. Running `mcp-fingerprints export-config` then inserted `modelcontextprotocol-server-postgres` into Zed's `context_servers` while leaving `// Zed fleet baseline`, `/* pinned */`, and `telemetry.metrics` intact.

---

## 5. Keeping `15`, `24`, and `6` Counts Honest in CI

Supporting 24 clients introduces a subtler failure mode: someone adds client #25 to `SUPPORTED_CLIENTS`, forgets `--client` help or `README.md`, and fleet admins spend an hour debugging why a flag works in one command and fails in another.

In [tests/test_documentation_parity.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/tests/test_documentation_parity.py), CI treats CLI documentation as a tested contract. It imports `create_parser()`, inspects `argparse._SubParsersAction` options directly, and parses [src/mcp_vulnerabilities/cli/parser.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/cli/parser.py) with Python's `ast` module:

```python
n = len(UniversalClientConfigScanner.SUPPORTED_CLIENTS)
audit_all = _find_option_action(subparsers["audit"], "--all-clients")
assert f"{n} supported AI clients" in audit_all.help
for client in UniversalClientConfigScanner.SUPPORTED_CLIENTS:
    assert client in _find_option_action(subparsers["audit"], "--client").help
```

Sibling assertions verify that `15` (core paths), `24` (`--all-clients`), and `6` (export targets) appear in `README.md` and `docs/SPECIFICATION.md`, while rejecting stale counts like `"9 supported AI clients"` or `"17-Client"`. As of 2026-12-27, the fixer, `.cursorrules` exclusion, and parity suites passed cleanly (`29 passed in 0.22s` in `mcp-vulnerabilities`; `10 passed in 0.15s` in `mcp-fingerprints`).

---

## 6. Defenses & What to Do on Monday

Split your rollout between endpoint fleet operations (`P5`) and internal platform CI maintenance (`P4`).

### Source Code & Reproducible Demo

* **Scanner, CST fixer & CLI parity (`mcp-vulnerabilities`):** [src/mcp_vulnerabilities/audit/parsers.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/audit/parsers.py), [src/mcp_vulnerabilities/audit/fixer.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/audit/fixer.py), [src/mcp_vulnerabilities/cli/parser.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/cli/parser.py), and [tests/test_documentation_parity.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/tests/test_documentation_parity.py)
* **Client registry & JSONC exporter (`mcp-fingerprints`):** [src/mcp_fingerprints/config_scanner.py](https://github.com/JMartynov/mcp-fingerprints/blob/main/src/mcp_fingerprints/config_scanner.py) and [src/mcp_fingerprints/config_exporter.py](https://github.com/JMartynov/mcp-fingerprints/blob/main/src/mcp_fingerprints/config_exporter.py)
* **Standalone CST patching & adapter labs (`security_articles`):** [lab/compare_patching.py](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/23-multi-client-schema-normalization-cst-patching/lab/compare_patching.py) and [lab/verify_repo_adapters.py](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/23-multi-client-schema-normalization-cst-patching/lab/verify_repo_adapters.py)

### What to Do on Monday

- **Step 1 (5 mins — P5 IT / MDM Canary Baseline):** Run `mcp-vuln audit --all-clients` (or `mcp-fingerprints scan-configs --no-probe-live`) on a canary laptop to build a read-only inventory without executing servers. Treat exit code `2` as a policy/malware finding and exit code `1` as a high/critical CVE, not a script crash.
- **Step 2 (30 mins — P5 Dry-Run Diff & Atomic `--write`):** Run `mcp-vuln fix --all-clients` in default dry-run mode to review unified diffs across JSONC, YAML, and TOML before writing. Expect `ruamel.yaml` to normalize over-indented YAML lists, remember that `MAL-*` quarantine on `.jsonc` strips comments via `json.dumps`, and use `--write` only after confirming `.bak.<timestamp>` recovery works in your MDM script.
- **Step 3 (Ongoing — P4 Platform / CI Parity Gates):** If you maintain an internal wrapper or config CLI, add round-trip fixture tests asserting `comments_before == comments_after` for `ruamel.yaml`, `tomlkit`, and `patch_jsonc`, and copy the `ast` + `argparse` documentation parity test pattern into CI so supported client lists never drift from help text.

---

*About the tools: I created and actively maintain [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) (an open-source MCP server passport and tool-signature catalog) and [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) (an open-source MCP security scanner and OSV advisory database), which serve to inventory, fingerprint, and audit MCP servers across developer fleets and CI pipelines. You're welcome to have a look at the repositories, try them out, or share feedback if you're building in this space.*
