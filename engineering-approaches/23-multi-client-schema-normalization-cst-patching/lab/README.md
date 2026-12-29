# Lab — Article #N06

Reproducible scripts demonstrating read-path schema normalization across heterogeneous AI client configs and naive vs. lossless CST/AST patching across JSONC, YAML, and TOML.

## 1. Scripts

| Script | Purpose |
|:---|:---|
| `compare_patching.py` | Standalone PEP 723 script comparing naive (`json.dump`, `yaml.safe_dump`, naive TOML) vs. lossless (`patch_jsonc_add`, `ruamel.yaml`, `tomlkit`) mutations across Zed JSONC, Goose YAML, and OpenHands TOML fixtures. |
| `verify_repo_adapters.py` | Exercises the live `mcp-vulnerabilities` (`ClientConfigParser`, `UniversalClientConfigScanner`, `ClientConfigFixer`, `_normalize_client_name`) and `mcp-fingerprints` (`ClientRegistry`, `ZedExporter.patch_config`) implementations directly. |

## 2. Commands

```bash
# Standalone comparison (no repo checkout required)
uv run engineering-approaches/23-multi-client-schema-normalization-cst-patching/lab/compare_patching.py

# Live repository adapter & CST patcher verification
cd /Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities && \
PYTHONPATH=src:/Users/ivan/Project/3t.tools.intellij/mcp-fingerprints/src \
uv run python /Users/ivan/.gemini/antigravity/scratch/security_articles/engineering-approaches/23-multi-client-schema-normalization-cst-patching/lab/verify_repo_adapters.py
```

## 3. Artefacts

- `observed_outputs.md` — verbatim local command transcripts captured on `2026-12-27`.
- Stage 2 `labrunner` verification will re-run the PyPI packages inside an isolated zero-mount Lima VM (`vm_type="vz"`, `mounts=[]`) and save `scenario_report.md` + terminal PNG.
