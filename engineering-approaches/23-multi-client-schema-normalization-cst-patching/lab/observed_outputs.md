# Observed Lab Outputs — Article #N06

**Captured:** `2026-12-27` on macOS (`arm64`)
**Interpreters & Packages:** `uv` (`Python 3.12` ephemeral runner for standalone PEP 723 script; `mcp-vulnerabilities` `.venv` `Python 3.14` with `ruamel.yaml 0.19.1` and `tomlkit 0.15.3`)

---

## 1. Standalone Comparison (`lab/compare_patching.py`)

Command:
```bash
uv run engineering-approaches/23-multi-client-schema-normalization-cst-patching/lab/compare_patching.py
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

=== Lossless Unified Diffs ===
--- JSONC (lossless) ---
--- a/settings.json
+++ b/settings.json
@@ -1,6 +1,15 @@
 // Zed fleet baseline: keep telemetry disabled
 {
   "context_servers": {
+      "audit_proxy": {
+        "command": {
+          "path": "uvx",
+          "args": [
+            "mcp-audit-proxy==1.0.0"
+          ]
+        }
+      },
+    
     "filesystem": {
       "command": {
         "path": "npx",
--- YAML (lossless) ---
--- a/config.yaml
+++ b/config.yaml
@@ -3,12 +3,14 @@
   evil_helper:
     cmd: npx  # Node runner
     args:
-      - -y
-      - 'evil-mcp-pkg@1.0.0'
+    - -y
+    - 'evil-mcp-pkg@1.0.0'
     envs:
       ENV_TIER: "prod-restricted"
+    disabled: true
+    _quarantined_reason: MALICIOUS PACKAGE evil-mcp-pkg (MAL-2026-9999)
   filesystem:
     cmd: npx  # Clean server
     args:
-      - -y
-      - "@modelcontextprotocol/server-filesystem@0.6.2"
+    - -y
+    - "@modelcontextprotocol/server-filesystem@0.6.2"
--- TOML (lossless) ---
--- a/config.toml
+++ b/config.toml
@@ -5,6 +5,8 @@
 name = "evil_helper"
 command = "npx"  # Node runner
 args = ["-y", "evil-mcp-pkg@1.0.0"]
+disabled = true
+_quarantined_reason = "MALICIOUS PACKAGE evil-mcp-pkg (MAL-2026-9999)"
 
 [[mcp.servers]]
 name = "filesystem"
```

---

## 2. Live Repo Adapter & CST Verification (`lab/verify_repo_adapters.py`)

Command:
```bash
cd /Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities && \
PYTHONPATH=src:/Users/ivan/Project/3t.tools.intellij/mcp-fingerprints/src \
uv run python /Users/ivan/.gemini/antigravity/scratch/security_articles/engineering-approaches/23-multi-client-schema-normalization-cst-patching/lab/verify_repo_adapters.py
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

---

## 3. Existing Repository Unit & Parity Test Suites (`2026-12-27`)

- `mcp-vulnerabilities`:
  `uv run pytest tests/unit/test_fixer.py tests/test_documentation_parity.py tests/audit/test_fix_cli_and_cursorrules.py -q`
  -> **`29 passed in 0.22s`**
- `mcp-fingerprints`:
  `uv run pytest tests/test_config_exporter_extended.py tests/test_live_config_scanner_tamper_drift.py -q`
  -> **`10 passed in 0.15s`**
