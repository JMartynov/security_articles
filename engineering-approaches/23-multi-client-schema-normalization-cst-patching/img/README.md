# Images — Article #N06

- `cst-patch-matrix.svg` / `cst-patch-matrix.png` — Architecture diagram showing read-path normalization across 15 core / 24 extended client dialects paired with the naive-vs-lossless write matrix (`patch_jsonc`, `ruamel.yaml`, `tomlkit`) and safety rails.
- `terminal-compare-patching.svg` / `terminal-compare-patching.png` — `labrunner` VM terminal capture running `compare_patching.py` (3-dialect read normalization + naive vs. lossless comment/diff table).
- `terminal-multiclient-fix.svg` / `terminal-multiclient-fix.png` — `labrunner` VM terminal capture running `mcp-vuln fix --all-clients` dry-run across Zed JSONC, Goose YAML, and OpenHands TOML + `mcp-fingerprints export-config --client zed`.
