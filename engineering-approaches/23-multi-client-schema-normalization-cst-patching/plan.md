# Plan — Article #N06: Normalizing 24 AI Client Configs—and Patching YAML, TOML, and JSONC Losslessly

- **Article ID:** `#N06` *(Candidate `#27 + #3`, Wave 6)*
- **Track & Directory:** `engineering-approaches/23-multi-client-schema-normalization-cst-patching/`
- **Target Audience:** `P5: Endpoint / Corporate IT & Fleet Admin` *(Secondary: `P4: DevSecOps / CI-CD Pipeline Architect`)*
- **Target Length:** `~2,000 words`
- **Target Platforms:** `Medium` *(Primary)* → `Dev.to` → `Substack` · Reddit (`1x`): `r/devops` *(top affiliation disclaimer + self-contained + PNG)* · HN: `Skip` · LinkedIn / X
- **Source Anchors:**
  - `mcp-vulnerabilities`: `src/mcp_vulnerabilities/audit/parsers.py`, `src/mcp_vulnerabilities/audit/fixer.py`, `src/mcp_vulnerabilities/cli/handlers/audit.py`, `tests/test_documentation_parity.py`
  - `mcp-fingerprints`: `src/mcp_fingerprints/config_scanner.py`, `src/mcp_fingerprints/config_exporter.py`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P5: Endpoint / Corporate IT & Fleet Admin` *(Secondary: `P4: DevSecOps / CI-CD Pipeline Architect`)*
- **Kind of People & Stack:** Corporate IT/MDM admins (Jamf, Intune, FleetDM) and internal platform CLI builders managing macOS/Linux/Windows developer fleets running Claude Desktop/Code, Cursor, Zed (`settings.json`), Goose (`config.yaml`), OpenHands (`config.toml`), Continue, LibreChat, and VS Code.
- **Working Scenario:** An IT engineering team ships a remediation script to pin vulnerable MCP packages and disable a flagged dependency across developer laptops. Half the fleet runs JSONC with `//` comments and `context_servers` (Zed); the rest run YAML (`extensions` in Goose) or TOML (`[[mcp.servers]]` in OpenHands). A naive `json.dump` / `yaml.safe_dump` / `tomllib` rewrite either crashes on `.toml` and trailing commas or silently wipes every hand-curated comment and pin override.
- **Active Task / Goal:** Build one read-path adapter layer that normalizes 15 core / 24 `--all-clients` schemas into a single internal contract, paired with a write path that patches JSONC, YAML, and TOML without dropping comments or unrelated keys.
- **Current Workflow & Day-to-Day Progress:** Fleet scripts treat every config as plain JSON under `mcpServers`. Whenever a new AI client lands on developer laptops (Zed's `command.path`, Goose's `cmd`/`envs`/`uri`, OpenHands's `[[mcp.servers]]`), the script misses it—or mangles developer comments when trying to write back.
- **Pain Points & Core Blind Spot:** Read fragmentation and destructive serialization are two halves of the same bug. Normalizing reads without format-aware CST/AST writers loses developer trust via noisy diffs; preserving comments for JSONC alone leaves YAML and TOML clients unmanaged or corrupted.
- **How This Article Resolves It:** Separates the pipeline into (1) a normalized read contract (`DiscoveredClientServer` / `ClientRegistry` adapters, instruction-file exclusions, `.toml` pre-routing before JSONC comment stripping, CLI `--client` normalization), and (2) format-specific lossless write paths (`ruamel.yaml` with `preserve_quotes=True` for YAML, `tomlkit` CST round-tripping for TOML, and surgical `patch_jsonc` / targeted regex pinning for JSONC), verified by AST documentation-parity tests.
- **Concrete Before → After:**
  - **Before:** Remediation skips Zed, Goose, and OpenHands configs or strips 100% of comments via `json.dump` / `yaml.safe_dump`, producing noisy multi-screen diffs and broken developer overrides.
  - **After:** One normalized inventory spans 15 core paths and 24 `--all-clients` adapters; YAML, TOML, and JSONC patches emit minimal 1–3 line diffs with comments and unrelated keys preserved intact, backed by atomic `.bak.<timestamp>` backups and parity gates.

---

## 1. Core Idea & Value for Readers

Any multi-client tool—whether for AI agent configs, linters, or dotfile managers—hits the same architectural split: **normalize aggressively on read, serialize conservatively on write**. On read, funnel diverse schemas (`mcpServers`, `context_servers`, `extensions`, `[[mcp.servers]]`, dict vs. list) into one typed dataclass after format-aware pre-routing. On write, never round-trip human-edited YAML, TOML, or JSONC through lossy `safe_dump`/`json.dump`; use CST/AST round-trip parsers (`ruamel.yaml`, `tomlkit`) or surgical token injection (`patch_jsonc`) and enforce client-count parity in CI.

## 2. Strict Pivot vs. Article `#19`

- **Article `#19`** (`mcp-vulnerabilities/19-lossless-configuration-injection/`): Security-focused `SNIPPET` post about JSONC-only overwrites dropping `// DO NOT REMOVE: env allowlist` comments in `mcp.json`.
- **Article `#N06` (This Article):** Engineering-approaches deep dive on **heterogeneous multi-client read normalization** (15 core / 24 `--all-clients` schemas, kebab-case vs. snake-case CLI alias resolution, `.cursorrules` instruction-file exclusion, `.toml` pre-routing) **plus cross-format CST/AST write preservation** across **YAML (`ruamel.yaml`), TOML (`tomlkit`), and JSONC (`patch_jsonc`)**, including honest boundaries where JSON quarantine still falls back to `json.dumps`.

## 3. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Picture a platform engineering team rolling out a workstation remediation script across 400 developer laptops. It works on `claude_desktop_config.json`, then silently misses Zed's `context_servers`, crashes on OpenHands's `config.toml`, and strips every `# pin for prod proxy` comment out of Goose's `config.yaml`."

- **Framing Check:** Explicit hypothetical third-party scenario grounded in real format differences across the 24 supported AI client schemas; zero fabricated first-person anecdotes.

## 4. Section-by-Section Outline

1. **The Multi-Client Trap: 24 Schemas, 4 File Formats, Zero Standard Keys** — Contrast `mcpServers` (Claude/Cursor), `projects.<path>.mcpServers` (Claude Code), `context_servers` with nested `command.path` (Zed), `extensions` with `cmd`/`envs`/`uri` (Goose), and `[[mcp.servers]]` TOML arrays (OpenHands), plus non-config instruction files (`.cursorrules`, `SKILL.md`, `CLAUDE.md`).
2. **Why Naive Read + Write Pipelines Fail** — Two failure modes: (a) stripping JSONC `//` comments blindly before checking `.toml` or inside quoted strings, and (b) round-tripping parsed dicts back through `json.dump` or `yaml.safe_dump`, wiping 100% of comments, quotes, and ordering.
3. **Read-Path Architecture: Funneling 15 Core and 24 `--all-clients` Schemas Into One Contract** —
   - `ClientConfigParser.get_standard_config_paths()` (15 core) vs. `UniversalClientConfigScanner.SUPPORTED_CLIENTS` (24 clients) and `ClientRegistry` (15 built-ins + custom JSON registry).
   - Format dispatch order: `is_instruction_file()` gate → UTF-8 BOM strip → `.toml` pre-route (`tomllib`) → string-aware JSONC comment/trailing-comma stripping → `json.loads` / `yaml.safe_load` fallback → `parse_dict()` container unification → secret redaction (`***REDACTED***`).
   - CLI `--client` normalization (`_normalize_client_name`, `"claude"` → `"claude_desktop"`) and cross-repo naming gap (kebab-case in `mcp-fingerprints` vs. snake-case in `mcp-vulnerabilities`).
4. **Write-Path Architecture: CST/AST Preservation Across YAML, TOML, and JSONC** —
   - Show the visual architecture (`img/cst-patch-matrix.png`) and verified `lab/` diff outputs:
     - **YAML:** `ruamel.yaml` (`YAML()` with `preserve_quotes=True`) for comment-preserving quarantine writes.
     - **TOML:** `tomlkit.parse` / `tomlkit.dumps` CST round-tripping for `[[mcp.servers]]`.
     - **JSONC:** `patch_jsonc` brace-relative string injection for additive config exports (`config_exporter.py`), plus regex version-pinning with atomic `.bak.<timestamp>` + `os.replace` (`ClientConfigFixer`).
   - **Honest Boundaries:** Explain why `ClientConfigFixer` quarantine on `.json` still uses `_loads_lenient` + `json.dumps` (stripping JSONC comments on malware quarantine), why `patch_jsonc` assumes 2-space indentation, and how `tests/test_documentation_parity.py` prevents `15`/`24`/`6` client-count drift in CI.
5. **Defenses & What to Do on Monday (P5 / P4 Operational Checklist)** —
   - **Step 1 (5 mins — Read-Only Discovery):** `mcp-vuln audit --all-clients` (or `mcp-fingerprints scan-configs --no-probe-live`) across fleet baselines.
   - **Step 2 (30 mins — Dry-Run Diff Verification):** `mcp-vuln fix --all-clients` (defaults to `--dry-run`) to inspect unified diffs without touching disk.
   - **Step 3 (Ongoing — CI Parity & Round-Trip Tests):** Gate PRs on comment-preservation round-trip fixtures + AST help/docs parity assertions (`test_documentation_parity.py`).

## 5. Multi-Platform Formatting Pre-Check

- **Medium (`medium-publish`, Primary):** No Markdown pipe tables (render tables as bulleted summaries or PNG screenshots), no nested `<ul>`/`<ol>`, avoid `>=` and short `<25`-char `<li>` items, convert via `scripts/publish/render_medium.py` before staging.
- **Dev.to (`devto-publish`):** Title `<= 128` chars (`81` chars verified); max 4 lowercase alphanumeric tags (`python`, `devops`, `yaml`, `security`); set `canonical_url` to Medium post URL.
- **Substack (`substack-publish`):** Subtitle `<= 255` chars; no Markdown pipe tables; no `<a><code>...</code></a>` links; 5 `substack_tags` in frontmatter; set canonical URL to Medium post.
- **Reddit (`1x` `r/devops`):** Top personal affiliation disclaimer (*"Disclosure: I maintain the open-source `mcp-vulnerabilities` and `mcp-fingerprints` repos referenced here."*), self-contained technical post with inline `img/cst-patch-matrix.png`, GFM tables allowed on Reddit.
- **Hacker News:** `Skip` (per Wave 6 distribution plan).
- **Social (`social-publish`):** LinkedIn `<= 3,000` chars; X `<= 280` chars, max 2 hashtags (`#PlatformEng #Python`).

## 6. GitHub Repositories & Standards to Reference

- **Promoted Repos (`<= 3` mentions max in article body + footer):**
  - `JMartynov/mcp-vulnerabilities` (`v1.8.33`, `7fee1672`)
  - `JMartynov/mcp-fingerprints` (`v1.6.8`, `ea364da0`)
- **External Libraries & Standards:**
  - `ruamel.yaml` (round-trip YAML CST/comment-preserving parser)
  - `python-poetry/tomlkit` (style-preserving TOML 1.1.0 library)
  - Python stdlib `tomllib` (PEP 680) and `yaml/pyyaml` (`yaml.safe_dump` baseline contrast)
  - `snyk/agent-scan` & `docker/mcp-gateway` (for `comparison.md` context)

## 7. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `comparison.md` — Competitive & library comparison matrix (multi-client normalization + lossless patching).
- `technical_background.md` — Verified dossier of live adapters, CST libraries, CLI normalization, and test counts (`as of 2026-12-27`).
- `publishing.md` — Target platforms, frontmatter contract, pre-pub checklist, and Step 8 review log.
- `lab/` — Standalone reproducible Python scripts comparing naive vs. lossless patching across JSONC, YAML, and TOML, plus `observed_outputs.md`.
- `img/` — `cst-patch-matrix.svg` and rendered `cst-patch-matrix.png`.
