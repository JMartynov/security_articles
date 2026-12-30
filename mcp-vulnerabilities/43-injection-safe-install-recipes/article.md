---
id: N08
title: "Stop Turning MCP Catalog Entries Into Shell RCE: Safe Install Recipes in Python"
directory: mcp-vulnerabilities/43-injection-safe-install-recipes/
audience: "P3: Application Security (AppSec) Engineer (Secondary: P8: Open-Source MCP Server Maintainer)"
target_length: "~1,800 words"
status: Ready
tools_mentioned:
  - JMartynov/mcp-vulnerabilities
  - snyk/agent-scan
  - cisco-ai-defense/mcp-scanner
  - modelcontextprotocol/inspector
substack_tags:
  - AppSec
  - DevSecOps
  - Python
  - Model Context Protocol
  - Supply Chain Security
devto_tags:
  - appsec
  - devsecops
  - python
  - mcp
references_verified: 2026-12-29
---

# Stop Turning MCP Catalog Entries Into Shell RCE: Safe Install Recipes in Python

Rendering copy-pasteable install snippets in an internal MCP catalog feels like a simple formatting task. It stops being simple the moment an untrusted `package_name` or `version` sneaks in `$(...)`, a newline, or a floating `latest` tag. Worse, keeping the install button enabled on a CVE-affected release turns your own security portal into the delivery mechanism for the vulnerable version.

**TL;DR:** Any registry portal, advisory UI, or README generator that interpolates package metadata into `npx -y`, `uvx`, `docker run`, or `.cursor/mcp.json` sits on a trust boundary. Separately validating characters, ecosystem grammars, version pinning, and vulnerability status *before* formatting shell, JSON, and HTML sinks blocks shell metacharacter injection, flag injection, and unsafe copy-paste installs across six ecosystems.

*Author Origin Note: While building [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities)—an open-source MCP security scanner, catalog explorer, and OSV advisory database—I ran into the exact problem of rendering copy-pasteable install commands and client JSON configs for thousands of untrusted packages. Here is the layered validation and policy-gating pattern that worked, and how you can drop it into your own internal portal or package docs.*

---

## 1. Why Catalog-to-Shell Snippets Are an Underestimated RCE Surface

Picture an AppSec engineer reviewing a new internal MCP registry portal. The portal ingests package metadata from npm, PyPI, Cargo, Go, Maven, and Docker, then renders a one-click `npx -y` or `uvx` install command alongside a `claude_desktop_config.json` or `.cursor/mcp.json` snippet.

On the surface, it looks like harmless string formatting:

```python
# Unsafe: direct interpolation of untrusted catalog metadata
cmd = f"npx -y {pkg}@{ver}"
```

That one-line template hides two distinct failure modes:

- **Shell and HTML injection:** An untrusted `package_name` or `version` containing `$(id)`, `; rm -rf /`, or a raw newline turns a copied snippet into arbitrary command execution. If the portal renders the same string into an HTML `innerHTML` block without escaping, it also opens a cross-site scripting (XSS) path.
- **Policy-blind CVE delivery:** Even with clean characters, rendering `npx -y @acme/mcp-db@1.0.0` on a known-vulnerable release teaches engineers to install the exact version your advisory banner warns them against.

Most teams reach for `shlex.quote()` and call it done.

---

## 2. Why `shlex.quote()` Alone Is Not Enough

Quoting fixes syntax at a single POSIX shell sink. It cannot fix bad inputs or bad policy.

Consider three inputs that sail straight past `shlex.quote()`:

```python
import shlex

# 1. Option-flag injection: shlex.quote("--registry=https://evil.example") -> "--registry=https://evil.example"
pkg = "--option-injection"
cmd_flag = f"npx -y {shlex.quote(pkg)}@1.0.0"

# 2. Floating or compound floating tags: valid shell tokens, zero version pinning
ver = "1.0-nightly"
cmd_float = f"docker run -i --rm {shlex.quote(f'mcp/server-fetch:{ver}')}"

# 3. Vulnerable release: syntactically clean, operationally dangerous
is_vulnerable = True
cmd_vuln = f"npx -y {shlex.quote('@acme/mcp-db@1.0.0')}"
```

Each example exposes a separate gap:

- **Flag injection:** A leading `-` is harmless to `shlex.quote()`—quoting preserves the leading dashes, so `npx`, `pip`, and `docker` still parse it as a CLI flag rather than a package name.
- **Tag drift:** Floating versions (`latest`, `1.x.0`, `1.0-nightly`) pass shell quoting cleanly while pulling unreviewed upstream code on every run.
- **Policy leakage:** Quoting never checks `is_vulnerable`. Your portal still hands the developer a ready-to-copy command for a CVE-affected release.

Quoting fixes syntax at one sink. It cannot fix bad inputs or bad policy.

---

## 3. Layered Architecture for Safe Install Recipes

To close those gaps uniformly, [src/mcp_vulnerabilities/audit/recipes.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/audit/recipes.py) (in `JMartynov/mcp-vulnerabilities`, `v1.8.40` as of `2026-12-29`) separates input validation, vulnerability gating, and sink formatting into four fail-closed stages.

![Four-stage injection-safe MCP install recipe pipeline from untrusted catalog entry through character gate, ecosystem pinning, vulnerability policy gate, and sink-separated formatters](img/safe-recipe-pipeline.png)

### Stage 1: Character and Boundary Gate

Before any ecosystem parser runs, `_reject_forbidden_chars()` rejects empty strings, leading or trailing whitespace, and any character matching `_FORBIDDEN_CHAR_RE`:

- ASCII control characters (`\x00-\x20`, `\x7f`) and whitespace.
- Shell and HTML metacharacters: `; | & $ ` ( ) < > \ ' " * ? [ ] { } ! ~ # % ^ = ,`.

Next, `validate_package_name()` blocks path traversal segments (`..`, `//`) and leading hyphens (`-`) to stop option-flag injection before checking length limits.

### Stage 2: Ecosystem Grammars and Version Pinning

Both internal portal owners (`P3`) and open-source MCP server maintainers (`P8`) deal with more than npm. `SUPPORTED_ECOSYSTEMS` covers six ecosystems (`npm`, `pypi`, `cargo`, `go`, `maven`, `docker`) with alias normalization (`node`, `python`, `crates.io`, `golang`, `oci`, `container`).

- **Package names:** `validate_package_name()` enforces strict per-ecosystem regexes, including optional `@scope/` for npm, `groupId:artifactId` for Maven, and forbidding `:` or `@` inside Docker image names so tags and digests cannot smuggle options.
- **Pinned versions:** `validate_pinned_version()` rejects 21 floating keywords (`_FLOATING_VERSIONS` such as `latest`, `nightly`, `edge`, `main`, `snapshot`), wildcard patterns (`_WILDCARD_VERSION_RE` catching `1.x` and `1.x.0` while allowing `1.2.3-x86_64`), and compound Docker floating tags (`_DOCKER_FLOATING_TAG_RE` catching `1.0-latest` and `1.0-nightly`). Exact `sha256:` 64-hex digests are accepted for Docker.
- **Environment variables and advisory IDs:** `validate_env_vars()` restricts keys to `^[A-Z][A-Z0-9_]{0,63}$` and placeholder values to safe characters (`^[A-Za-z0-9_<>.-]{1,128}$`), while `_validate_advisory_ids()` filters CVE/GHSA/OSV IDs so `<script>` strings never leak into warning banners.

For `P8` maintainers writing README install docs, enforcing pinned versions and Go `/vN` major-version binary naming (`github.com/org/repo/v2` → `repo`) also eliminates "your `npx @latest` snippet broke" issues.

### Stage 3: Vulnerability Policy Gate

`generate_install_recipe()` treats vulnerability status as a hard gate rather than a cosmetic badge:

- **Vulnerable with fix (`status="vulnerable_with_fix"`):** `cli_command`, `alternate_commands`, `client_configs`, and `client_snippets` all stay empty (`None` or `{}`). The function validates `recommended_safe_version`, blocks same-version or `v?X.Y.Z` semver downgrades via `_parse_simple_semver()`, and attaches a separate `recommended_recipe` pointing to the fixed release.
- **Vulnerable with no fix (`status="vulnerable_no_fix"`):** Returns a warning stating no upstream fix exists, with zero copy-pasteable install commands.

### Stage 4: Sink-Separated Formatters and Portal Parity

Only when `is_safe=True` do the sink formatters run:

- **CLI sink:** `_format_shell_command()` joins tokens with `shlex.quote()` across primary and alternate tools (`npx`/`npm`, `uvx`/`pipx`/`pip`, `cargo --locked`, `go install`, `mvn`/`jbang`, `docker run`/`docker pull`).
- **Client JSON sink:** `_build_client_configs()` generates valid JSON objects for `claude_desktop`, `cursor`, `mcp.json` (`{"mcpServers": ...}`), and `vscode` (`{"servers": {"<name>": {"type": "stdio", ...}}}`).
- **HTML sink:** `escape_for_html()` wraps `html.escape(str(value), quote=True)` for portal text and attribute contexts.

In `docs/app.js`, the Web Security Explorer mirrors this pipeline client-side via `buildInstallRecipeData()`, `renderInstallRecipesHtml()`, and `bindInstallRecipeEvents()`, returning `null` if `isVulnerable` is true or any check fails, and escaping every rendered string with `escapeHtml()`.

---

## 4. Lab Verification, Trade-offs, and Honest Limitations

A validator only earns trust when you watch it reject ugly inputs in a clean environment.

To verify the released package cleanly, I ran a standalone script ([lab/demo_safe_recipes.py](https://github.com/JMartynov/security_articles/blob/main/mcp-vulnerabilities/43-injection-safe-install-recipes/lab/demo_safe_recipes.py)) inside an isolated zero-mount Lima VM (`lab-n08`, Ubuntu 24.04, `mounts: []`) with `mcp-vulnerabilities==1.8.40` (matching commit `ca16124c` as of `2026-12-29`) installed directly from PyPI:

```bash
/tmp/venv/bin/python /tmp/work/demo_safe_recipes.py | sed -n "1,24p"
```

The first half of the run exercises injection payloads, floating/wildcard tags, and the vulnerable-version policy gate:

![Terminal output showing shell metacharacter, newline, option-flag, XSS, floating-version, and semver-downgrade rejections in demo_safe_recipes.py](img/lab-recipes-blocked.png)

All seven injection cases—`$(id)`, `pkg\nmalicious`, `pkg;rm -rf /`, `--option-injection`, `1.0.0$(evil)`, `<script>alert(1)</script>`, and `$(cat /etc/passwd)` in an env placeholder—raise `RecipeValidationError` before any command string is built. Vulnerable releases suppress `cli_command=None`, and a `1.10.0 -> 1.2.0` downgrade recommendation is rejected.

The second half (`| tail -n 23`) verifies clean, pinned multi-ecosystem `InstallRecipe` generation (using a synthetic `sha256:aaaa...` digest for the Docker example), the `claude_desktop` JSON snippet (one of the four supported client formats), and HTML escaping:

```bash
/tmp/venv/bin/python /tmp/work/demo_safe_recipes.py | tail -n 23
```

![Terminal output showing pinned npm, pypi, docker sha256 digest, and go v2 recipes plus Claude Desktop JSON and HTML-escaped XSS output](img/lab-recipes-safe.png)

In the local repository (`v1.8.40`, `ca16124c`), running the full recipe test suite passes **75 tests in 0.42s** (as of `2026-12-29`), including a Node.js parity test (`test_app_js_build_install_recipe_data_node_parity`) against `docs/app.js`:

```bash
uv run pytest tests/test_install_recipes.py -v
```

### How This Compares to Adjacent Approaches

Teams often ask whether existing MCP security tools already solve this. As of `2026-12-29`, adjacent open-source tools focus on scanning or debugging rather than multi-ecosystem install-recipe generation:

- **`snyk/agent-scan`:** Audits local MCP client configs and tool descriptions for toxicity, rather than generating pinned registry install snippets.
- **`cisco-ai-defense/mcp-scanner`:** Runs multi-engine static and runtime analysis on MCP servers; it does not emit multi-client install recipes.
- **`modelcontextprotocol/inspector`:** Provides an interactive protocol debugger and test client, not a catalog-to-shell recipe pipeline.

### Honest Limitations

Those boundaries are explicit by design:

- **POSIX shell scope:** `shlex.quote()` targets POSIX shells (`bash`/`zsh`). It does not guarantee safe escaping for Windows `cmd.exe` or PowerShell quoting rules.
- **Character denylist vs. formal grammar:** `_reject_forbidden_chars()` is defense-in-depth paired with per-ecosystem allowlist regexes, not a formal POSIX shell AST proof.
- **Docker custom registry ports:** Forbidding `:` in `validate_package_name()` for Docker blocks custom registry ports like `registry.example.com:5000/img`.
- **Go binary heuristics:** Stripping `/vN` major suffixes works for standard modules (`github.com/org/repo/v2` → `repo`), but can mis-derive binary names for vanity paths or subpackages.
- **Bounded semver ordering:** `_parse_simple_semver()` enforces downgrade checks strictly on `v?X.Y.Z` versions; pre-releases and CalVer tags pass through without ordering comparisons.
- **Env key syntax vs. semantics:** `validate_env_vars()` validates key names and placeholder characters, not semantic risk from variables like `LD_PRELOAD`, `NODE_OPTIONS`, or `PYTHONPATH` if an untrusted catalog supplies arbitrary key names.
- **Pinning vs. artifact integrity:** Pinning `0.6.2` or `sha256:...` stops floating-tag drift, but does not verify upstream tarball signatures without lockfiles or Sigstore verification. Similarly, `html.escape(..., quote=True)` protects text and attribute sinks, not `javascript:` URL schemes.

---

### Source Code & Reproducible Demo

* **Install-recipe validator & unit tests (`mcp-vulnerabilities`):** [src/mcp_vulnerabilities/audit/recipes.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/audit/recipes.py) and [tests/test_install_recipes.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/tests/test_install_recipes.py)
* **Standalone safe-recipes verification lab (`security_articles`):** [lab/demo_safe_recipes.py](https://github.com/JMartynov/security_articles/blob/main/mcp-vulnerabilities/43-injection-safe-install-recipes/lab/demo_safe_recipes.py)

## 5. Defenses and What to Do on Monday

Here is how to put the same guardrails in front of your own MCP catalog or package docs on Monday:

- [ ] **Step 1 (5 mins — Audit):** Grep your internal portal, docs generator, and CI scripts for unpinned `@latest` / `uvx` / `docker run` template strings and raw `innerHTML` or f-string interpolation:
  ```bash
  grep -rnE "npx -y.*\$\{|uvx.*\{|docker run.*latest|innerHTML.*install" src/ docs/
  ```
  Flag Windows `cmd.exe` or PowerShell snippets separately so nobody assumes `shlex.quote()` covers them.

- [ ] **Step 2 (30 mins — Lock):** Route every install snippet through a single typed validator enforcing both **syntax/injection checks** (`_reject_forbidden_chars`, leading `-`, `..`, per-ecosystem regexes, pinned versions) and **policy checks** (`is_vulnerable=True` suppresses `cli_command` and `client_configs` with no "install anyway" fallback).

- [ ] **Step 3 (Ongoing — Enforcement):** Add parametrized negative tests to CI for `$(id)`, newlines, leading-dash flags (`--option-injection`), floating/compound Docker tags (`1.0-latest` rejected, `sha256:<64-hex>` allowed), and semver downgrades. If you also render recipes client-side in JavaScript, add a Node parity test so frontend and backend validators stay locked together.

---

*About the tools: I created and actively maintain [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) (an open-source MCP server passport and tool-signature catalog) and [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) (an open-source MCP security scanner and OSV advisory database), which serve to inventory, fingerprint, and audit MCP servers across developer fleets and CI pipelines. You're welcome to have a look at the repositories, try them out, or share feedback if you're building in this space.*
