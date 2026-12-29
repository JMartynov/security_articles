# Technical Background — Article N08: Safe Install Recipes in `mcp-vulnerabilities`

> **Verified as of:** `2026-12-29`  
> **Target Repository:** `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities` (`https://github.com/JMartynov/mcp-vulnerabilities`)  
> **Git Commit / Tag:** `ca16124c` (`v1.8.39-3-gca16124c`), `pyproject.toml` version `1.8.40`, PyPI live version `1.8.40`

---

## 1. Core Module: `src/mcp_vulnerabilities/audit/recipes.py` (575 lines)

The module provides deterministic, injection-safe install command and AI client JSON configuration generation for verified MCP server releases.

### Supported Ecosystems & Clients
- `SUPPORTED_ECOSYSTEMS`: `("npm", "pypi", "cargo", "go", "maven", "docker")` (6 ecosystems)
- `_ECOSYSTEM_ALIASES`: maps `"node"`, `"javascript"`, `"typescript"` → `"npm"`; `"python"`, `"pip"` → `"pypi"`; `"crates"`, `"crates.io"`, `"rust"` → `"cargo"`; `"golang"` → `"go"`; `"java"` → `"maven"`; `"oci"`, `"container"` → `"docker"`.
- `SUPPORTED_CLIENTS`: `("claude_desktop", "cursor", "vscode", "mcp.json")` (4 clients)

### Data Model & Exceptions
- `RecipeValidationError(ValueError)`: raised whenever any input (ecosystem, package name, version, env var, server name, or vulnerable upgrade version) fails safety or pinning validation.
- `InstallRecipe` (`@dataclass(frozen=True)`):
  - Fields: `ecosystem`, `package_name`, `version`, `server_name`, `is_safe`, `status` (`"safe" | "vulnerable_with_fix" | "vulnerable_no_fix"`), `cli_command`, `alternate_commands`, `command`, `args`, `env`, `client_configs`, `client_snippets`, `warning`, `recommended_safe_version`, `recommended_recipe`, `advisory_ids`.
  - `to_dict()` serializes all fields deterministically (including recursive `recommended_recipe.to_dict()`).

### Layered Validation Functions
1. `normalize_ecosystem(ecosystem: str) -> str`
   - Ensures `str`, strips/lowercases, resolves `_ECOSYSTEM_ALIASES`, raises `RecipeValidationError` on unknown values.
2. `_reject_forbidden_chars(value: str, label: str) -> None`
   - Rejects empty strings, leading/trailing whitespace (`value != value.strip()`), and any character matching `_FORBIDDEN_CHAR_RE`:
     `r"[\x00-\x20\x7f;|&$`()<>\\'\"*?\[\]{}!~#%^=,]"`
   - Blocks ASCII control characters (`\x00-\x20`, `\x7f`), whitespace, shell operators (`;`, `|`, `&`, `$`, `` ` ``, `(`, `)`, `<`, `>`, `\`, `'`, `"`, `*`, `?`, `[`, `]`, `{`, `}`, `!`, `~`, `#`, `%`, `^`, `=`, `,`).
3. `validate_package_name(ecosystem: str, package_name: str) -> str`
   - Calls `_reject_forbidden_chars`, rejects `".."` and `"//"` path traversal segments, and rejects leading `"-"` (option-flag injection).
   - Enforces ecosystem-specific regexes and length caps:
     - `npm`: `<= 214` chars, `_NPM_NAME_RE` (supports optional `@scope/`)
     - `pypi`: `<= 128` chars, `_PYPI_NAME_RE`
     - `cargo`: `<= 64` chars, `_CARGO_NAME_RE`
     - `go`: `<= 256` chars, `_GO_NAME_RE`
     - `maven`: `<= 256` chars, `_MAVEN_NAME_RE` (`groupId:artifactId`)
     - `docker`: `<= 255` chars, forbids `:` or `@` in image name (tag/digest must be passed via `version`), forbids trailing `/`, enforces `_DOCKER_IMAGE_RE`
4. `validate_pinned_version(ecosystem: str, version: str) -> str`
   - Calls `_reject_forbidden_chars`, rejects `".."`, rejects `_FLOATING_VERSIONS` (`latest`, `next`, `canary`, `nightly`, `edge`, `dev`, `main`, `master`, `head`, `trunk`, `snapshot`, `beta`, `alpha`, `stable`, `lts`, `current`, `default`, `unpinned`, `unknown`, `none`, `null`), and rejects `_WILDCARD_VERSION_RE` (`(?:^|\.)[xX](?:$|[._+-])`, catching `1.x`, `1.x.0`, `1.x-beta` while allowing `1.2.3-extra` and `1.2.3-x86_64`).
   - For `docker`: accepts `_DOCKER_DIGEST_RE` (`^sha256:[0-9a-f]{64}$`) or `_DOCKER_TAG_RE`, while rejecting compound floating tags via `_DOCKER_FLOATING_TAG_RE` (`1.0-latest`, `latest-amd64`, `1.0-nightly`, `edge-arm64`, `1.0-canary`, `snapshot-20250101`).
   - For `go`: enforces `_GO_VERSION_RE` (`^v?[0-9][A-Za-z0-9._+-]{0,63}$`).
   - For all other ecosystems: enforces `_STRICT_VERSION_RE` (`^[0-9][A-Za-z0-9._+-]{0,63}$`).
5. `validate_env_vars(env_vars)`
   - Keys sorted deterministically; keys must match `_ENV_KEY_RE` (`^[A-Z][A-Z0-9_]{0,63}$`).
   - Sequence inputs map `KEY` → `"<YOUR_KEY>"`; mapping inputs validate placeholders against `_ENV_PLACEHOLDER_RE` (`^[A-Za-z0-9_<>.-]{1,128}$`) and reject `\x00`.
6. `derive_server_name(package_name, explicit_name=None)` & `_validate_advisory_ids(advisory_ids)`
   - Sanitizes derived server keys to `[a-z0-9._-]` (max 64 chars) or validates explicit names against `_reject_forbidden_chars` and `_SERVER_NAME_RE`.
   - Filters advisory IDs against `_ADVISORY_ID_RE` so untrusted IDs (e.g. `<script>...`) never enter `warning`.

### Policy Gate & Sink Formatting
- `generate_install_recipe(...)`:
  - When `is_vulnerable=True`:
    - Never returns `cli_command`, `alternate_commands`, `client_configs`, or `client_snippets`.
    - If `recommended_safe_version` is omitted → returns `status="vulnerable_no_fix"` with `warning`.
    - If `recommended_safe_version` is provided → validates it with `validate_pinned_version`, rejects equality (`safe_ver == ver`), checks `_parse_simple_semver` (`^v?(\d+)\.(\d+)\.(\d+)$`) to reject semver downgrades (`safe_semver < ver_semver`), and recursively builds `recommended_recipe` with `is_vulnerable=False`.
  - When `is_vulnerable=False`:
    - `_build_ecosystem_commands` produces `(primary_cli, alternates, runtime_cmd, runtime_args)`:
      - `npm`: `npx -y <pkg>@<ver>`, alternate `npm install -g <pkg>@<ver>`
      - `pypi`: `uvx <pkg>==<ver>`, alternates `pipx run`, `pip install`
      - `cargo`: `cargo install <pkg> --version <ver> --locked`
      - `go`: `go install <pkg>@v<ver>`, binary name strips `/v[2-9]+` major version suffix (`_GO_MAJOR_VERSION_SUFFIX_RE`) so `github.com/org/repo/v2` → `repo`
      - `maven`: `mvn dependency:get -Dartifact=<pkg>:<ver>`, alternate `jbang <pkg>:<ver>`
      - `docker`: `docker run -i --rm [-e KEY ...] <pkg>:<ver>` (or `@sha256:...`), alternate `docker pull`
    - `_format_shell_command(tokens)` joins tokens with `shlex.quote(tok)`.
    - `_build_client_configs` builds `claude_desktop`, `cursor`, `mcp.json` (`{"mcpServers": ...}`) and `vscode` (`{"servers": {"<name>": {"type": "stdio", ...}}}`), formatted with `json.dumps(..., indent=2, ensure_ascii=False)`.
- `escape_for_html(value: str) -> str`: wraps `html.escape(str(value), quote=True)` for HTML text and attribute contexts.

---

## 2. Web Security Explorer Parity: `docs/app.js` & `docs/style.css`

- `docs/app.js` (lines 2004–2135 and 2672–2910+) mirrors the Python validation and rendering pipeline client-side:
  - Constants: `RECIPE_ECOSYSTEM_ALIASES`, `RECIPE_FLOATING_VERSIONS`, `RECIPE_FORBIDDEN_RE`, `RECIPE_WILDCARD_RE`, `RECIPE_DOCKER_FLOATING_TAG_RE`, `RECIPE_GO_MAJOR_SUFFIX_RE`.
  - `buildInstallRecipeData(ecosystem, packageName, version, envVars = [], isVulnerable = false)` returns `null` if `isVulnerable` is true or any check fails, and formats shell tokens with `recipeFormatShell` / `recipeShellQuote`.
  - `renderInstallRecipesHtml(recipe)` escapes all interpolated values with `escapeHtml(...)` and renders accessible tabs (`role="tablist"`, `role="tab"`, `role="tabpanel"`, `aria-live="polite"`).
  - `bindInstallRecipeEvents(container)` wires keyboard arrow navigation and guarded `copyTextToClipboard(...)`.
- `docs/style.css` defines `.install-recipes-box`, `.install-recipe-tabs`, `.install-recipe-tab`, `.btn-copy-recipe.copied`, and `.sr-only`.

---

## 3. Verification Results (as of `2026-12-29`)

Command executed in `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities`:
```bash
uv run pytest tests/test_install_recipes.py -v
```
- **Result:** `75 passed in 0.42s` across 4 test classes:
  - `TestEcosystemRecipes` (multi-ecosystem pinned CLI & client JSON snippets, Go `/vN` binary names, deterministic sorted serialization)
  - `TestVulnerableVersionGuard` (`vulnerable_with_fix`, `vulnerable_no_fix`, same-version rejection, semver downgrade rejection, non-semver passthrough)
  - `TestSecurityAndValidation` (13 shell-metacharacter/XSS package payloads, 24 unpinned/malicious versions, 12 compound Docker floating tags, malicious env keys/placeholders, advisory ID sanitization, `escape_for_html`)
  - `TestPortalIntegration` (`docs/app.js` accessibility/security markers, `node` parity test `NODE_PARITY_OK` executing `buildInstallRecipeData` & `copyTextToClipboard`, `docs/style.css` class checks)
