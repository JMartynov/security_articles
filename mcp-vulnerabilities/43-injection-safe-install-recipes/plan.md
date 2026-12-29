# Plan — Article N08: Stop Turning MCP Catalog Entries Into Shell RCE: Safe Install Recipes in Python

- **Article ID:** `N08` *(Candidate #24 in `reports/NEW_ARTICLE_CANDIDATES_TOP10_2026-12-27.md`)*
- **Track & Directory:** `mcp-vulnerabilities/43-injection-safe-install-recipes/`
- **Target Audience:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P8: Open-Source MCP Server Maintainer`)*
- **Target Length:** `~1,800 words`
- **Target Platforms:** `Dev.to` *(Primary: `#appsec`, `#devsecops`, `#python`, `#mcp`)* → `Substack` → `Medium` | `Reddit` (`1x`: `r/cybersecurity`, no inline PNG, `1x/wk`) | `Hacker News` (`Safe install recipes for MCP registries: stopping shell RCE in docs` — `67c`)
- **Source Anchors:** `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities` (`v1.8.40`, `ca16124c`): `src/mcp_vulnerabilities/audit/recipes.py`, `tests/test_install_recipes.py`, `docs/app.js`, `docs/style.css`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P8: Open-Source MCP Server Maintainer`)*
- **Kind of People & Stack:** Product/AppSec engineer owning PR security reviews, internal MCP catalog/portal generation, and CI gates across Python/TypeScript tooling, `npx`/`uvx`/`docker` install docs, and `.cursor/mcp.json` / `claude_desktop_config.json` / VS Code `servers` configs.
- **Working Scenario:** An engineering team builds an internal MCP registry portal or automated security advisory UI that renders copy-pasteable `npx -y`, `uvx`, and `docker run` install snippets and client JSON configs from upstream package metadata. During review, the AppSec engineer spots two silent failure modes: untrusted `package_name` or `version` strings containing `$(...)` or newlines can turn a copied snippet into shell RCE, and rendering an install command on a known-vulnerable release teaches developers to install the exact version they should be upgrading away from.
- **Active Task / Goal:** Design and ship a deterministic, injection-safe install-recipe generator this week that works uniformly across six ecosystems (`npm`, `pypi`, `cargo`, `go`, `maven`, `docker`), refuses unpinned or vulnerable releases, and keeps CLI/JSON/HTML sinks strictly separated.
- **Current Workflow & Pain Points:** Teams interpolate catalog fields directly into f-strings or template literals (`npx -y ${pkg}@latest`), rely on `shlex.quote()` alone (which still lets `--option` flags, newlines in unquoted contexts, or unpinned `latest` tags slip through), or render install buttons identically for clean and CVE-affected releases.
- **How This Article Resolves It:** Demonstrates the layered validation and policy-gated rendering architecture in `mcp-vulnerabilities/src/mcp_vulnerabilities/audit/recipes.py` (and its JS parity layer in `docs/app.js`): character/control-byte rejection (`_reject_forbidden_chars`), per-ecosystem grammar validation (`validate_package_name`, `validate_pinned_version`, `validate_env_vars`), vulnerability-gated `InstallRecipe` generation (`generate_install_recipe` with semver downgrade protection), and sink-specific escaping (`_format_shell_command`, `_build_client_configs`, `escape_for_html`).
- **Concrete Before → After:**
  - **Before:** Registry docs and security portals interpolate unvalidated package/version metadata into `npx -y pkg@latest` snippets, exposing developers to shell injection, floating-tag drift, and accidental installs of CVE-affected versions.
  - **After:** Every generated CLI command and client JSON config (`claude_desktop`, `cursor`, `vscode`, `mcp.json`) passes strict character, ecosystem, and pinning checks before formatting, and known-vulnerable versions are blocked from emitting unqualified safe recipes.

---

## 1. Core Idea & Value for Readers

Any registry, internal developer portal, or CLI that turns untrusted package metadata into copy-pasteable shell commands and JSON configs sits directly on a trust boundary. Separating strict input validation, vulnerability policy gating, and sink-specific formatting (`shlex.quote`, `json.dumps`, `html.escape`) stops shell RCE, XSS, and unpinned-install drift across six ecosystems without brittle per-template patches.

---

## 2. Opening Hook (2-Sentence Failure Mode, Third-Person / Hypothetical Guardrail)

> Copy-pasting an install snippet from an internal MCP catalog feels harmless until an untrusted `package_name` or `version` sneaks in `$(...)`, a newline, or an unpinned `latest` tag. Worse, emitting a "safe install" button on a CVE-affected release trains developers to install the exact vulnerable version your security portal is supposed to warn them against.

- **Framing Check:** Explicit third-person practitioner framing grounded in real catalog-to-shell failure modes and `mcp-vulnerabilities` `v1.8.40` (`ca16124c`) implementation. Zero fabricated first-person anecdotes.
- **Author Origin Note (after TL;DR in `article.md`):** Grounded in building `JMartynov/mcp-vulnerabilities` (an open-source MCP security scanner, catalog explorer, and OSV advisory database).

---

## 3. Section-by-Section Outline (5 Sections)

1. **Why Catalog-to-Shell Snippets Are an Underestimated RCE Surface:**
   - Walk through what happens when a developer portal or README generator interpolates `ecosystem`, `package_name`, `version`, and `env_vars` into `npx -y`, `uvx`, `docker run`, or `claude_desktop_config.json`.
   - Contrast three distinct failure modes: shell metacharacter / newline injection (`$(id)`, `; rm -rf /`, `--option` flag injection), unpinned floating tags (`latest`, `1.x`, `1.0-nightly`), and policy-blind rendering (showing an install command for a CVE-affected version).
2. **Why `shlex.quote()` Alone Is Not Enough:**
   - Explain why quoting alone still accepts `--option` flags, path traversal (`../`), floating tags (`latest`), and arbitrary control bytes, and why mixing HTML rendering (`innerHTML`) with shell formatting creates secondary XSS bugs.
   - Show why a denylist + allowlist + policy gate must happen *before* any sink formatter runs.
3. **Layered Architecture for Safe Install Recipes (`recipes.py` + `docs/app.js`):**
   - Diagram: `img/safe-recipe-pipeline.svg` / `img/safe-recipe-pipeline.png`.
   - Walk through the four stages in `src/mcp_vulnerabilities/audit/recipes.py`:
     1. **Character & Boundary Gate:** `_reject_forbidden_chars` (`_FORBIDDEN_CHAR_RE` blocking control chars, whitespace, and shell/HTML metacharacters), `..` / `//` / leading `-` checks.
     2. **Per-Ecosystem & Pinning Validation:** `normalize_ecosystem`, `validate_package_name`, `validate_pinned_version` (rejecting `_FLOATING_VERSIONS`, `_WILDCARD_VERSION_RE`, and `_DOCKER_FLOATING_TAG_RE` while allowing `sha256:` digests and non-wildcard `1.2.3-x86_64`), and `validate_env_vars` (`^[A-Z][A-Z0-9_]{0,63}$`).
     3. **Vulnerability Policy Gate:** `generate_install_recipe` returning `status="vulnerable_with_fix"` or `"vulnerable_no_fix"`, blocking `cli_command` and `client_configs` on vulnerable versions, and rejecting semver downgrades (`_parse_simple_semver`) via `RecipeValidationError`.
     4. **Sink-Separated Formatting:** `_format_shell_command` (`shlex.quote`), `_build_ecosystem_commands` (including Go `/vN` major-version binary suffix handling), `_build_client_configs` (`claude_desktop`, `cursor`, `vscode`, `mcp.json`), and `escape_for_html` (`html.escape(..., quote=True)`), mirrored in `docs/app.js` (`buildInstallRecipeData`, `renderInstallRecipesHtml`).
4. **Lab Verification, Comparisons & Honest Limitations:**
   - Reproducible Python lab (`lab/demo_safe_recipes.py`) testing injection payloads, floating tags, vulnerable-version refusal, and multi-ecosystem `InstallRecipe` output, plus `pytest tests/test_install_recipes.py`.
   - Comparison table (`comparison.md`) contrasting naive string interpolation, `shlex.quote`-only wrappers, static README snippets, and `recipes.py` / `docs/app.js` alongside parallel MCP tools.
   - **Honest limitations:** `_reject_forbidden_chars` is defense-in-depth rather than a formal POSIX shell grammar proof; `_parse_simple_semver` only enforces downgrade ordering on strict `v?X.Y.Z` versions (pre-releases and CalVer pass through); pinning a version stops floating-tag drift but does not verify upstream tarball integrity without lockfile/digest/Sigstore verification; Python and JS validators (`recipes.py` vs `docs/app.js`) must be kept in sync via Node parity tests.
5. **Defenses & What to Do on Monday:**
   - **Step 1 (5 mins — Audit):** Grep your internal portal, docs generator, and CI scripts for unpinned `@latest` / `uvx` / `docker run` template strings and raw `innerHTML` / f-string interpolation of package metadata.
   - **Step 2 (30 mins — Lock):** Route all install-snippet generation through a single typed validator (`validate_package_name`, `validate_pinned_version`, `validate_env_vars`) that fails closed with an explicit error and refuses to emit unqualified install commands when `is_vulnerable=True`.
   - **Step 3 (Ongoing — Enforcement):** Add parametrized negative tests for shell metacharacters, floating tags, compound Docker tags (`1.0-latest`), semver downgrades, and Python/JS parity to CI (mirroring `tests/test_install_recipes.py`).

---

## 4. Multi-Platform Formatting Pre-Check

- **Dev.to (Primary Home):** Title `<= 128` chars; max 4 lowercase alphanumeric tags (`appsec`, `devsecops`, `python`, `mcp`); `canonical_url` set here first.
- **Substack (Cross-post #1):** Subtitle `<= 255` chars; convert Markdown comparison table to bullet list or PNG via `render_substack.py`; no `<a><code>...</code></a>`; 5 `substack_tags` in YAML frontmatter; set `canonical_url` to Dev.to.
- **Medium (Cross-post #2):** No Markdown pipe tables (convert via `render_medium.py`); no nested lists; watch `>=` and short `<25`-char `<li>` traps; set `canonical_url` to Dev.to.
- **Reddit (`r/cybersecurity`, 1x only):** Problem-first framing, zero inline PNG uploads (link GitHub `blob/main/...` if referencing image), `< 10%` self-promo, max `1x/week`.
- **Hacker News:** Title `<= 80` chars: `Safe install recipes for MCP registries: stopping shell RCE in docs` (`67` chars).
- **Social:** LinkedIn `<= 3,000` chars; X `<= 280` chars, max 2 hashtags (`#AppSec #DevSecOps`), attach `img/safe-recipe-pipeline.png`.

---

## 5. GitHub Repositories & Standards to Reference

- **Source / Promoted Repos (`<= 3` mentions max):** [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities), [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
- **External References / Standards:** Python `shlex.quote`, `html.escape`, OSV 1.6.0 schema, OCI/Docker digest pinning (`sha256:...`), Go module major-version import path conventions (`/v2+`).

---

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `technical_background.md` — Verified technical dossier from live `mcp-vulnerabilities` (`v1.8.40`, `ca16124c`).
- `comparison.md` — Competitive & approach comparison matrix.
- `scenario_report.md` — Reproducible `labrunner` scenario report and raw outputs (Stage 2).
- `lab/` — Runnable reproduction script (`demo_safe_recipes.py`) and `observed_outputs.md`.
- `img/` — `safe-recipe-pipeline.svg` / `safe-recipe-pipeline.png` and Stage 2 terminal screenshots.
- `publishing.md` — Platform metadata, submission tracker, and Step 8 review log.
