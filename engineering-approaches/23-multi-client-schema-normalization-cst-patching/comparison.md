# Competitive & Library Comparison — Article #N06

**Verification Basis:** Live repository inspection (`mcp-vulnerabilities` `v1.8.33` / `7fee1672`, `mcp-fingerprints` `v1.6.8` / `ea364da0`) and public documentation (`ruamel.yaml`, `tomlkit`, `snyk/agent-scan`, `docker/mcp-gateway`) as of `2026-12-27`. Re-verify before final publication.

**Legend:** ✅ supported · 🟡 partial / caveat · ➖ not supported

---

## 1. Multi-Client MCP Config Discovery & Remediation Approaches

| Capability | `mcp-vulnerabilities` (`parsers.py` / `fixer.py`) | `mcp-fingerprints` (`config_scanner.py` / `config_exporter.py`) | `snyk/agent-scan` *(formerly `mcp-scan`)* | `docker/mcp-gateway` (`docker mcp client`) |
|:---|:---:|:---:|:---:|:---:|
| Core client auto-discovery | ✅ 15 core paths (`get_standard_config_paths`) | ✅ 15 built-ins (`ClientRegistry`) + custom JSON | ✅ Major clients (Claude, Cursor, Windsurf, Gemini CLI) | ✅ `connect` across supported clients |
| Extended `--all-clients` coverage | ✅ 24 clients (`SUPPORTED_CLIENTS`) + global npm/npx | 🟡 15 built-ins + `scan-global` | 🟡 Focus on core desktop/IDE clients | 🟡 Focused gateway client list |
| Format coverage on read | ✅ JSON, JSONC, YAML, TOML | ✅ JSON, JSONC, YAML (no TOML in `ConfigScanner`) | ✅ Client JSON/YAML configs | 🟡 Gateway-managed client entries |
| Schema normalization across dialects | ✅ `mcpServers`, `context_servers`, `extensions`, `mcp.servers`, `projects.*` | ✅ `parse_claude_code`, `parse_zed`, `parse_vscode`, `parse_goose`, `parse_continue` | ✅ Normalizes client server lists for scanning | 🟡 Rewrites client to point at gateway container |
| Instruction-file exclusion (`.cursorrules`, `CLAUDE.md`) | ✅ `is_instruction_file()` gate | ➖ Only scans config filenames | ✅ Scans skills/instructions separately (`--no-skills`) | ➖ N/A |
| Secret redaction on parse | ✅ Redacts `KEY`/`TOKEN`/`SECRET`/creds in `env` | ➖ Stores raw `env` in report dict | ➖ Inspects locally / sends metadata per scan mode | ➖ N/A |
| Lossless comment-preserving config write | ✅ YAML (`ruamel.yaml`), TOML (`tomlkit`), regex pinning ⚠️ | ✅ JSONC (`patch_jsonc` on `export-config`) | ➖ Read/audit scanner only | 🟡 CLI manages gateway bridge entry |

⚠️ **Honest Boundary:** In `mcp-vulnerabilities`, `ClientConfigFixer` preserves comments during version bumps (regex) and during YAML/TOML malware quarantine (`ruamel.yaml` / `tomlkit`), while `.json` quarantine currently falls back to `_loads_lenient` + `json.dumps` (stripping JSONC comments on quarantine). Meanwhile, `mcp-fingerprints`'s `patch_jsonc` preserves JSONC comments on additive `export-config`, but does not write YAML or TOML.

---

## 2. Comment-Preserving Patching Strategies by Format

| Strategy / Library | JSONC (`//`, `/* */`, trailing commas) | YAML (`#` comments, quotes) | TOML (`#` comments, `[[arrays]]`) | Key Failure Mode When Misused |
|:---|:---:|:---:|:---:|:---|
| `json.loads` + `json.dump` | ➖ Fails on comments; strips if pre-cleaned | ➖ N/A | ➖ N/A | Erases 100% of comments, trailing commas, and custom whitespace |
| `yaml.safe_load` + `yaml.safe_dump` | 🟡 Strips comments if used on JSONC | ➖ Strips 100% of `#` comments | ➖ N/A | Drops inline security notes and normalizes quotes/booleans (`on`/`off`) |
| Python stdlib `tomllib` | ➖ N/A | ➖ N/A | 🟡 Read-only (no `dump` in stdlib) | Cannot serialize back; naive dict-to-TOML flattens `[[mcp.servers]]` and loses comments |
| Surgical regex / `patch_jsonc` | ✅ Preserves comments & indentation | 🟡 Safe for targeted single-token pins (`- pkg`) | 🟡 Safe for targeted version string bumps | Structural edits (inserting nested keys) require rigid indentation assumptions |
| `ruamel.yaml` (`YAML()`, `preserve_quotes=True`) | ➖ Not a JSONC parser | ✅ Preserves header/inline `#` comments, quotes, key order | ➖ N/A | Slightly slower than C `SafeLoader`; mutated nodes must keep round-trip types |
| `tomlkit` (`parse` / `dumps`) | ➖ N/A | ➖ N/A | ✅ CST preserves comments, whitespace, `[[array.tables]]` | Key deletion or table type replacement can drop attached trivia if misused |

**Note for Medium & Substack Conversion:** Medium and Substack do not support Markdown pipe tables. When drafting `article.md`, convert these comparisons into flat bulleted takeaways and reference `img/cst-patch-matrix.png` directly; keep the Markdown tables in `comparison.md` and `reddit.md` (`r/devops` supports GFM tables).
