# Scenario Report — Article N08: Injection-Safe MCP Install Recipes

> **Executed:** `2026-12-29`  
> **Sandbox:** `labrunner` zero-mount Lima VM (`LimaSpec(name="lab-n08", arch="aarch64", vm_type="vz", mounts=[], ephemeral=True)`)  
> **PyPI Package Verified:** `mcp-vulnerabilities==1.8.40` (installed into `/tmp/venv` inside Ubuntu 24.04 guest)

---

## 1. Environment & Commands Executed Inside `lab-n08`

1. Provisioned `python3-venv` and installed `mcp-vulnerabilities==1.8.40` directly from PyPI inside the isolated zero-mount VM:
   ```bash
   sudo DEBIAN_FRONTEND=noninteractive apt-get update -qq && \
     sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq python3-venv
   python3 -m venv /tmp/venv && \
     /tmp/venv/bin/pip install --quiet --no-input mcp-vulnerabilities==1.8.40
   ```
   - `INSTALL_RC: 0`
   - `PYPI_INSTALLED_VERSION: 1.8.40`

2. Pushed [`lab/demo_safe_recipes.py`](lab/demo_safe_recipes.py) to `/tmp/work/demo_safe_recipes.py` via `ArtifactBridge` and executed it:
   ```bash
   /tmp/venv/bin/python /tmp/work/demo_safe_recipes.py
   ```
   - `DEMO_RC: 0`

3. Captured two publication-ready terminal screenshots via `labrunner` PTY (`cols=118, rows=32`):
   - [`img/lab-recipes-blocked.svg`](img/lab-recipes-blocked.svg) / [`img/lab-recipes-blocked.png`](img/lab-recipes-blocked.png)
   - [`img/lab-recipes-safe.svg`](img/lab-recipes-safe.svg) / [`img/lab-recipes-safe.png`](img/lab-recipes-safe.png)

4. Verified cleanup: deleted temporary runner script and confirmed `limactl list` returned no active or leftover VMs (`No instance found.`).

---

## 2. Full Raw Output Observed in `lab-n08`

```text
=== 1. Shell Metacharacter & Injection Rejection ===
[BLOCKED] (npm, '$(id)', '1.0.0') -> Package name contains disallowed shell or control characters: '$(id)'
[BLOCKED] (npm, 'pkg\nmalicious', '1.0.0') -> Package name contains disallowed shell or control characters: 'pkg\nmalicious'
[BLOCKED] (pypi, 'pkg;rm -rf /', '1.0.0') -> Package name contains disallowed shell or control characters: 'pkg;rm -rf /'
[BLOCKED] (pypi, '--option-injection', '1.0.0') -> Package name must not start with '-': '--option-injection'
[BLOCKED] (npm, 'acme-mcp', '1.0.0$(evil)') -> Version contains disallowed shell or control characters: '1.0.0$(evil)'
[BLOCKED] (npm, '<script>alert(1)</script>', '1.0.0') -> Package name contains disallowed shell or control characters: '<script>alert(1)</script>'
[BLOCKED] env placeholder -> Invalid environment variable placeholder for API_KEY: '$(cat /etc/passwd)'

=== 2. Unpinned Floating & Wildcard Version Refusal ===
[BLOCKED] (npm, @acme/mcp-server, 'latest') -> Unpinned floating version 'latest' is not allowed; specify an exact version.
[BLOCKED] (pypi, mcp-server-sqlite, '1.x.0') -> Wildcard version '1.x.0' is not allowed; specify an exact version.
[BLOCKED] (docker, mcp/server-fetch, '1.0-nightly') -> Floating Docker tag '1.0-nightly' is not allowed; specify an exact tag or digest.

=== 3. Vulnerable-Version Policy Gate ===
[WARN] status=vulnerable_with_fix is_safe=False cli_command=None advisory_ids=('CVE-2025-0001',)
       warning: Version 1.0.0 of @acme/mcp-db is affected by known vulnerabilities (CVE-2025-0001). Do not install this version; upgrade to 1.2.4.
       recommended_cli: npx -y @acme/mcp-db@1.2.4
[WARN] status=vulnerable_no_fix is_safe=False cli_command=None
[BLOCKED] downgrade -> recommended_safe_version '1.2.0' must not be lower than vulnerable version '1.10.0'.

=== 4. Pinned Multi-Ecosystem Recipes & HTML-Escaped Portal Output ===
[npm] cli=npx -y @modelcontextprotocol/server-filesystem@0.6.2 | runtime_cmd=npx
[pypi] cli=uvx mcp-server-sqlite==2025.1.14 | runtime_cmd=uvx
[docker] cli=docker run -i --rm mcp/server-fetch@sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa | runtime_cmd=docker
[go] cli=go install github.com/org/repo/v2@v2.1.0 | runtime_cmd=repo

Claude Desktop snippet (pypi):
{
  "mcpServers": {
    "mcp-server-sqlite": {
      "command": "uvx",
      "args": [
        "mcp-server-sqlite==2025.1.14"
      ],
      "env": {
        "API_TOKEN": "<YOUR_API_TOKEN>",
        "DB_PATH": "<YOUR_DB_PATH>"
      }
    }
  }
}

HTML-escaped CLI: uvx mcp-server-sqlite==2025.1.14
HTML-escaped XSS: &lt;script&gt;&quot;x&#x27;&amp;y&lt;/script&gt;
```

---

## 3. Terminal Screenshots Captured

1. `img/lab-recipes-blocked.png` (`lab-recipes-blocked.svg`) — Shows `$ /tmp/venv/bin/python /tmp/work/demo_safe_recipes.py | sed -n "1,24p"` blocking shell metacharacters, newlines, `--option` flags, XSS payloads, floating/wildcard tags, and semver downgrades while suppressing `cli_command` on vulnerable releases.
2. `img/lab-recipes-safe.png` (`lab-recipes-safe.svg`) — Shows `$ /tmp/venv/bin/python /tmp/work/demo_safe_recipes.py | tail -n 23` emitting pinned `npm`, `pypi`, `docker` (`sha256:` digest), and `go` (`/v2` binary name) recipes, valid `claude_desktop` JSON config, and `escape_for_html` XSS neutralization.
