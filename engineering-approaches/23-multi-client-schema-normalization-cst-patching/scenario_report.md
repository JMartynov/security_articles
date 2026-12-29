# Scenario Report — Article #N06

**Executed:** `2026-12-29` inside an isolated zero-mount `labrunner` Lima VM (`LimaSpec(name="lab-n06", arch="aarch64", vm_type="vz", mounts=[], ephemeral=True)`)
**Packages Installed From PyPI (`/tmp/venv`):**
- `mcp-vulnerabilities==1.8.34`
- `mcp-fingerprints==1.6.8`
- `ruamel.yaml==0.19.1`
- `tomlkit==0.15.3`

---

## 1. Staged Synthetic Home & Fixtures (`/tmp/work`)

No host filesystems were mounted (`mounts=[]`). All fixtures were pushed over SFTP via `ArtifactBridge`:

- `$HOME/.config/zed/settings.json` — JSONC (`context_servers.filesystem` pinned at `@modelcontextprotocol/server-filesystem@0.6.0`, `//` header & section comments, `/* pinned */` inline comment, trailing comma, unrelated `telemetry` block).
- `$HOME/.config/goose/config.yaml` — YAML (`extensions.evil_helper` referencing `evil-mcp-pkg@1.0.0` + `extensions.filesystem` at `0.6.2`, `#` header & inline `# Node runner` / `# Clean server` comments, quoted strings).
- `$HOME/.openhands/config.toml` — TOML (`[[mcp.servers]]` array of tables with `evil_helper` and `filesystem`, `#` header & inline `# Node runner` / `# Clean server` comments).
- `$HOME/.cursorrules` — Agent instruction prose with intentionally invalid YAML syntax (`[broken: yaml`) to verify `ClientConfigParser.is_instruction_file()` exclusion.
- `/tmp/work/snapshot.json.gz` — Synthetic OSV 1.6 advisory (`GHSA-demo-fs-062`, fixed `0.6.2` for `@modelcontextprotocol/server-filesystem`).
- `/tmp/work/workdir/data/malicious_packages.json` — Synthetic `MAL-2026-9999` malware record for `evil-mcp-pkg`.
- `/tmp/work/passports/server-postgres.json` — Synthetic passport for `@modelcontextprotocol/server-postgres` (`0.6.2`, `purl: pkg:npm/%40modelcontextprotocol/server-postgres`, `toolset_canonical_hash: sha256:demo`).

---

## 2. Exact Commands Executed & Observed Outputs

### A. Standalone Comparison (`compare_patching.py`)

Command:
```bash
/tmp/venv/bin/python /tmp/work/compare_patching.py
```

Observed output:
```text
=== Normalized Read Contract (3 Dialects -> 1 Schema) ===
  [zed(jsonc)] filesystem: cmd=npx args=['-y', '@modelcontextprotocol/server-filesystem@0.6.0', '/workspace'] env_keys=[]
  [goose(yaml)] evil_helper: cmd=npx args=['-y', 'evil-mcp-pkg@1.0.0'] env_keys=['ENV_TIER']
  [goose(yaml)] filesystem: cmd=npx args=['-y', '@modelcontextprotocol/server-filesystem@0.6.2'] env_keys=[]
  [openhands(toml)] evil_helper: cmd=npx args=['-y', 'evil-mcp-pkg@1.0.0'] env_keys=[]
  [openhands(toml)] filesystem: cmd=npx args=['-y', '@modelcontextprotocol/server-filesystem@0.6.2'] env_keys=[]

=== Write-Path Comment & Diff Comparison ===
  JSONC | comments_before=3 | naive: comments=0 (+13/-3 lines) | lossless: comments=3 (+9/-0 lines)
  YAML  | comments_before=3 | naive: comments=0 (+9/-8 lines) | lossless: comments=3 (+6/-4 lines)
  TOML  | comments_before=3 | naive: comments=0 (+4/-4 lines) | lossless: comments=3 (+2/-0 lines)
```

### B. Live PyPI Adapter & CST Verification (`verify_repo_adapters.py`)

Command:
```bash
/tmp/venv/bin/python /tmp/work/verify_repo_adapters.py
```

Observed output:
```text
mcp-fingerprints ClientRegistry built-ins: 15
mcp-fingerprints config_exporter SUPPORTED_CLIENTS (6): ('claude', 'cursor', 'cline', 'zed', 'windsurf', 'docker')
mcp-vulnerabilities UniversalClientConfigScanner.SUPPORTED_CLIENTS (24): claude_desktop, claude_code, cursor, windsurf, zed, cline, roo_code, goose, continue, jetbrains_junie, vscode, antigravity, openhands, trae, lm_studio, librechat, openwebui, copilot_cli, typingmind, chatbox, bolt, jan, enso, sourcegraph_cody
CLI --client normalization samples: 'Claude' -> 'claude_desktop', '  ZED  ' -> 'zed'

Read-path normalization results:
  zed: server=fs pkg=@modelcontextprotocol/server-filesystem ver=0.6.0 eco=npm cmd=npx
  goose: server=evil_srv pkg=evil-mcp-pkg ver=1.0.0 eco=npm cmd=npx
  openhands: server=evil_srv pkg=evil-mcp-pkg ver=1.0.0 eco=npm cmd=npx
  .cursorrules excluded: True

ZedExporter.patch_config comment preserved: True
ClientConfigFixer YAML quarantine: success header_kept= True inline_kept= True
ClientConfigFixer TOML quarantine: success header_kept= True inline_kept= True
ClientConfigFixer JSONC version bump: success header_kept= True bumped= True
```

### C. `mcp-vuln audit --all-clients` (Malware Gate Exit Code `2`)

Command:
```bash
cd /tmp/work/workdir && HOME=/tmp/work/home /tmp/venv/bin/mcp-vuln audit --all-clients --snapshot /tmp/work/snapshot.json.gz
```

Observed exit code: **`2`** (`CRITICAL ALERT: MALICIOUS SUPPLY CHAIN PACKAGE DETECTED` for `evil-mcp-pkg` / `MAL-2026-9999` across Goose YAML and OpenHands TOML; zero parse errors on `.cursorrules`).

### D. `mcp-vuln fix --all-clients` (Dry-Run Default, Then `--write` + Backups)

Commands:
```bash
cd /tmp/work/workdir && HOME=/tmp/work/home /tmp/venv/bin/mcp-vuln fix --all-clients --snapshot /tmp/work/snapshot.json.gz
cd /tmp/work/workdir && HOME=/tmp/work/home /tmp/venv/bin/mcp-vuln fix --all-clients --write --snapshot /tmp/work/snapshot.json.gz
```

Observed dry-run summary:
```text
======================================================================
 MCP CLIENT CONFIG REMEDIATION
======================================================================

Client: zed
Config: /tmp/work/home/.config/zed/settings.json
Server: filesystem (@modelcontextprotocol/server-filesystem)
  Old version: 0.6.0
  New version: 0.6.2
----------------------------------------------------------------------
DRY RUN: No files were modified.

Client: goose
Config: /tmp/work/home/.config/goose/config.yaml
Server: evil_helper (evil-mcp-pkg)
  Old version: 1.0.0
  New version: QUARANTINED
----------------------------------------------------------------------
DRY RUN: No files were modified.

Client: openhands
Config: /tmp/work/home/.openhands/config.toml
Server: evil_helper (evil-mcp-pkg)
  Old version: 1.0.0
  New version: QUARANTINED
----------------------------------------------------------------------
DRY RUN: No files were modified.
```

Observed `--write` backups created via atomic backup + `os.replace`:
```text
/tmp/work/home/.config/goose/config.yaml.bak.20261229212518
/tmp/work/home/.config/zed/settings.json.bak.20261229212518
/tmp/work/home/.openhands/config.toml.bak.20261229212518
```

### E. `mcp-fingerprints export-config` (Additive JSONC Patch on Zed)

Command:
```bash
cd /tmp/work/workdir && HOME=/tmp/work/home /tmp/venv/bin/mcp-fingerprints export-config @modelcontextprotocol/server-postgres --client zed --config /tmp/work/home/.config/zed/settings.json --dir /tmp/work/passports
```

Observed output:
```text
Patched configuration into /tmp/work/home/.config/zed/settings.json
```

### F. Verified Post-Patch Config Contents (100% Comments Preserved)

- **Zed JSONC (`settings.json`):** Preserved `// Zed fleet baseline: keep telemetry disabled`, `/* pinned */`, `// Managed by IT MDM`, and `telemetry.metrics: false`, while bumping `@modelcontextprotocol/server-filesystem@0.6.0` → `@0.6.2` and inserting `modelcontextprotocol-server-postgres` under `context_servers`.
- **Goose YAML (`config.yaml`):** Preserved `# Goose fleet baseline (IT managed)`, `# Node runner`, `# Clean server`, and quote styles (`'evil-mcp-pkg@1.0.0'` vs `"@modelcontextprotocol/server-filesystem@0.6.2"`), while adding `disabled: true` and `_quarantined_reason: MALICIOUS PACKAGE evil-mcp-pkg (MAL-2026-9999)` via `ruamel.yaml`.
- **OpenHands TOML (`config.toml`):** Preserved `# OpenHands fleet baseline (IT managed)`, `# Node runner`, `# Clean server`, and `[[mcp.servers]]` array tables, while adding `disabled = true` and `_quarantined_reason = "MALICIOUS PACKAGE evil-mcp-pkg (MAL-2026-9999)"` via `tomlkit`.

---

## 3. Terminal Screenshots Captured in `img/`

- [`img/terminal-compare-patching.png`](img/terminal-compare-patching.png) ([SVG](img/terminal-compare-patching.svg)) — Shows exact command `/tmp/venv/bin/python /tmp/work/compare_patching.py | head -n 12`, normalized 3-dialect read output, and naive vs. lossless comment/diff counts.
- [`img/terminal-multiclient-fix.png`](img/terminal-multiclient-fix.png) ([SVG](img/terminal-multiclient-fix.svg)) — Shows `mcp-vuln fix --all-clients --snapshot /tmp/work/snapshot.json.gz` dry-run remediation across Zed (JSONC), Goose (YAML), and OpenHands (TOML), followed directly by `/tmp/venv/bin/mcp-fingerprints export-config @modelcontextprotocol/server-postgres --client zed --config $HOME/.config/zed/settings.json --dir /tmp/work/passports`.

---

## 4. Cleanup Verification

- Ephemeral Lima VM `lab-n06` deleted; `limactl list` confirmed empty (`No instance found`).
- Temporary driver script and `/tmp/lab_n06_stage` removed.
