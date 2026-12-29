# Observed Lab Outputs — Article N08 (`lab/demo_safe_recipes.py`)

> **Date:** `2026-12-29`  
> **Target Package:** `mcp-vulnerabilities` `1.8.40` (`ca16124c`)

## 1. Local `lab/demo_safe_recipes.py` Output

Command:
```bash
/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/.venv/bin/python \
  mcp-vulnerabilities/43-injection-safe-install-recipes/lab/demo_safe_recipes.py
```

Raw output:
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

## 2. Unit & Portal Integration Tests (`tests/test_install_recipes.py`)

Command:
```bash
cd /Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities && uv run pytest tests/test_install_recipes.py -v
```

Result: `75 passed in 0.42s` (including `test_app_js_build_install_recipe_data_node_parity` verifying `docs/app.js` parity via Node.js).
