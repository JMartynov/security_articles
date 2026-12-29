# Comparison Matrix — Article N08: Safe Install Recipes for MCP Registries

> **Verified as of:** `2026-12-29` · **Baseline:** `JMartynov/mcp-vulnerabilities` (`v1.8.40`, `ca16124c`)

## 1. Install-Snippet Generation Approaches (Pattern Comparison)

| Approach | Shell Metacharacter & Control-Byte Rejection | Rejects Floating / Wildcard Versions | Blocks Unqualified Recipes on Vulnerable Releases | Multi-Client JSON Configs (`claude_desktop`, `cursor`, `vscode`, `mcp.json`) | Portal HTML / XSS Escaping |
|:---|:---|:---|:---|:---|:---|
| **Raw template / f-string interpolation** (`f"npx -y {pkg}@latest"`) | No | No | No | Manual / error-prone | Often missing |
| **`shlex.quote()`-only wrapper** | Quotes shell chars, but allows `--option` flags, `..`, control bytes, and unpinned tags | No | No | Separate unvalidated codepath | Not handled |
| **Static README / markdown snippets** | Manual author review only | Frequently defaults to `@latest` or unpinned `uvx` | Stale once CVEs are disclosed | Usually single-client (`claude_desktop` only) | N/A (static markdown) |
| **Typed Validator + Policy Gate (`mcp-vulnerabilities/audit/recipes.py` + `docs/app.js`)** | Yes (`_reject_forbidden_chars`, leading `-`, `..`/`//`, per-ecosystem regexes) | Yes (`_FLOATING_VERSIONS`, `_WILDCARD_VERSION_RE`, `_DOCKER_FLOATING_TAG_RE`) | Yes (`is_vulnerable=True` suppresses `cli_command` and `client_configs`; semver downgrade check) | Yes (`SUPPORTED_CLIENTS`: 4 clients, deterministic sorted keys) | Yes (`escape_for_html` + `escapeHtml` parity in `docs/app.js`) |

---

## 2. Parallel MCP Security Tools (Where Each Fits)

Per `AGENT.md` §4, parallel tools in the MCP security ecosystem solve adjacent problems rather than registry install-recipe generation:

| Tool / Project | Primary Focus | Generates Pinned Multi-Ecosystem Install Recipes? | Vulnerability-Gated Upgrade Recommendations? | Notes |
|:---|:---|:---|:---|:---|
| **`JMartynov/mcp-vulnerabilities`** (`audit/recipes.py`, `docs/app.js`) | OSV-backed MCP vulnerability DB, drift gates, sandboxed proxy, and Web Security Explorer | Yes (`npm`, `pypi`, `cargo`, `go`, `maven`, `docker`) | Yes (`generate_install_recipe` + `recommended_recipe`) | Does not verify upstream package tarballs/signatures on its own; relies on version/digest pinning and OSV data |
| **`snyk/agent-scan`** | Local MCP config & tool-description security scanner | No | No (focuses on scanning existing configs/tools) | Strong for local IDE config auditing and toxicity checks |
| **`cisco-ai-defense/mcp-scanner`** | Multi-engine MCP server & tool-poisoning scanner | No | No (focuses on static/runtime server analysis) | Strong for YARA/LLM-assisted tool inspection |
| **`modelcontextprotocol/inspector`** | Interactive MCP protocol debugger & test client | No | No | Official developer testing UI; not a catalog recipe generator |
