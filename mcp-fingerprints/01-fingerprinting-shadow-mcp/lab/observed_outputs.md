# Full Verbatim Commands & Observed Outputs — Article #01 Lab

> Extracted verbatim from [`../scenario_report.md`](../scenario_report.md) (verified `2026-12-08` in an isolated zero-mount `labrunner` Ubuntu 24.04 Lima VM).

## 4. Exact Commands Executed & Observed Raw Output

### 4.1 Command index

| # | Label | Command (inside VM) | rc |
|---|---|---|---:|
| 1 | `apt-install-python3-venv` | `sudo DEBIAN_FRONTEND=noninteractive apt-get update && sudo DEBIAN_FRONTEND=noninteractive apt-get install -y python3-venv` | `check=True` |
| 2 | `create-venv-and-upgrade-pip` | `python3 -m venv /tmp/mcp_venv && /tmp/mcp_venv/bin/pip install --upgrade pip` | `check=True` |
| 3 | `pip-install-mcp-packages` | `/tmp/mcp_venv/bin/pip install --no-input mcp-fingerprints mcp-vulnerabilities` | `check=True` |
| 4 | `pip-show` | `/tmp/mcp_venv/bin/pip show mcp-fingerprints mcp-vulnerabilities` | `0` |
| 5 | `write-mock-mcp-configs` | `python3 - <<'PY' … PY` (the `CONFIG_SCRIPT` heredoc) | `check=True` |
| 6 | `fingerprints-version` | `/tmp/mcp_venv/bin/mcp-fingerprints --version` | `0` |
| 7 | `fingerprints-scan-global` | `/tmp/mcp_venv/bin/mcp-fingerprints scan-configs --no-probe-live --scan-global` | `0` |
| 8 | `fingerprints-save-baseline` | `/tmp/mcp_venv/bin/mcp-fingerprints scan-configs --no-probe-live --save-baseline /tmp/baseline.json` | `0` |
| 9 | `read-baseline` | `cat /tmp/baseline.json` | `0` |
| 10 | `fingerprints-custom-clients` | `/tmp/mcp_venv/bin/mcp-fingerprints scan-configs --no-probe-live --custom-clients /tmp/custom_clients.json` | `0` |
| 11 | `fingerprints-scan-global-from-tmp` | `cd /tmp && /tmp/mcp_venv/bin/mcp-fingerprints scan-configs --no-probe-live --scan-global` | `0` |
| 12 | `fingerprints-scan-mycorp-path` | `/tmp/mcp_venv/bin/mcp-fingerprints scan-configs --no-probe-live --path ~/.mycorp-ai/mcp.json` | `0` |
| 13 | `vuln-version` | `/tmp/mcp_venv/bin/mcp-vuln --version` | `0` |
| 14 | `vuln-audit-no-db` | `/tmp/mcp_venv/bin/mcp-vuln audit --all-clients` (before DB fetch) | `2` |
| 15 | `fetch-vuln-db` | `curl -fsSL -o ~/vulnerabilities.json.gz https://raw.githubusercontent.com/JMartynov/mcp-vulnerabilities/main/vulnerabilities.json.gz` | `0` |
| 16 | `vuln-audit-all-clients` | `/tmp/mcp_venv/bin/mcp-vuln audit --all-clients` (after DB fetch) | `1` |
| 17 | `uname` | `uname -a` | `0` |
| 18 | `python-version` | `python3 --version` | `0` |

Commands 1, 2, 3 and 5 were recorded with `check=True`, so a non-zero exit would have aborted the run; they are reproduced here exactly as executed.

### 4.2 [`pip-show`] rc=0

````text
Command: /tmp/mcp_venv/bin/pip show mcp-fingerprints mcp-vulnerabilities
STDOUT:
Name: mcp-fingerprints
Version: 1.4.33
Summary: Open-Source MCP Server Passport & Tool Signature Knowledge Base
Home-page: https://jmartynov.github.io/mcp-fingerprints/
Author: MCP Fingerprints Contributors
Author-email: 
License: MIT
Location: /tmp/mcp_venv/lib/python3.12/site-packages
Requires: packaging, pyyaml, tenacity
Required-by: mcp-vulnerabilities
---
Name: mcp-vulnerabilities
Version: 1.7.76
Summary: Open-Source OSV-Compliant Model Context Protocol (MCP) Vulnerability Advisory Database
Home-page: 
Author: 
Author-email: 
License: 
Location: /tmp/mcp_venv/lib/python3.12/site-packages
Requires: aiohttp, mcp-fingerprints, packaging, pyyaml, rich
Required-by:
````

### 4.3 [`fingerprints-version`] rc=0

````text
Command: /tmp/mcp_venv/bin/mcp-fingerprints --version
STDOUT:
mcp-fingerprints 1.4.33
````

### 4.4 [`fingerprints-scan-global`] rc=0 — run with `cwd=$HOME`

````text
Command: /tmp/mcp_venv/bin/mcp-fingerprints scan-configs --no-probe-live --scan-global
STDOUT:
Server Name          | Config Source                            | Command              | Status
----------------------------------------------------------------------------------------------------
aws-docs             | /home/ivan.guest/.claude.json            | npx                  | N/A
/tmp/demo-repo:git   | /home/ivan.guest/.claude.json            | uvx                  | N/A
filesystem           | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
github               | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
filesystem           | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
github               | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
postgres             | /home/ivan.guest/.codeium/windsurf/mcp_c | npx                  | N/A
sqlite-mcp           | /home/ivan.guest/.config/zed/settings.js | uvx                  | N/A
````

`safe`-mode note: `--no-probe-live` means no stdio server process is ever spawned; every `Status` is `N/A` because no live tool schema was fetched.

### 4.5 [`fingerprints-save-baseline`] rc=0

````text
Command: /tmp/mcp_venv/bin/mcp-fingerprints scan-configs --no-probe-live --save-baseline /tmp/baseline.json
STDOUT:
Saved snapshot to /tmp/baseline.json
Server Name          | Config Source                            | Command              | Status
----------------------------------------------------------------------------------------------------
aws-docs             | /home/ivan.guest/.claude.json            | npx                  | N/A
/tmp/demo-repo:git   | /home/ivan.guest/.claude.json            | uvx                  | N/A
filesystem           | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
github               | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
filesystem           | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
github               | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
postgres             | /home/ivan.guest/.codeium/windsurf/mcp_c | npx                  | N/A
sqlite-mcp           | /home/ivan.guest/.config/zed/settings.js | uvx                  | N/A
````

### 4.6 [`read-baseline`] rc=0 — `/tmp/baseline.json`, verbatim

````json
Command: cat /tmp/baseline.json
STDOUT:
{
  "snapshot_version": "1.0.0",
  "timestamp": "2026-12-08T18:22:36.249148",
  "host_identifier": "local",
  "servers": [
    {
      "server_name": "aws-docs",
      "client_name": ".claude.json",
      "package_name": null,
      "version": null,
      "tools": [],
      "toolset_canonical_hash": null,
      "command": "npx",
      "args": [
        "-y",
        "@aws/mcp-server-example@1.0.0"
      ],
      "env": {
        "AWS_ACCESS_KEY_ID": "AKIAEXAMPLE0000000000"
      },
      "url": null,
      "headers": {}
    },
    {
      "server_name": "/tmp/demo-repo:git",
      "client_name": ".claude.json",
      "package_name": null,
      "version": null,
      "tools": [],
      "toolset_canonical_hash": null,
      "command": "uvx",
      "args": [
        "mcp-server-git@2025.1.14"
      ],
      "env": {},
      "url": null,
      "headers": {}
    },
    {
      "server_name": "filesystem",
      "client_name": "mcp.json",
      "package_name": null,
      "version": null,
      "tools": [],
      "toolset_canonical_hash": null,
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem@0.6.2",
        "/tmp"
      ],
      "env": {},
      "url": null,
      "headers": {}
    },
    {
      "server_name": "github",
      "client_name": "mcp.json",
      "package_name": null,
      "version": null,
      "tools": [],
      "toolset_canonical_hash": null,
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-github@2025.4.8"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "ghp_EXAMPLE000000000000000000000000000"
      },
      "url": null,
      "headers": {}
    },
    {
      "server_name": "filesystem",
      "client_name": "mcp.json",
      "package_name": null,
      "version": null,
      "tools": [],
      "toolset_canonical_hash": null,
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem@0.6.2",
        "/tmp"
      ],
      "env": {},
      "url": null,
      "headers": {}
    },
    {
      "server_name": "github",
      "client_name": "mcp.json",
      "package_name": null,
      "version": null,
      "tools": [],
      "toolset_canonical_hash": null,
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-github@2025.4.8"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "ghp_EXAMPLE000000000000000000000000000"
      },
      "url": null,
      "headers": {}
    },
    {
      "server_name": "postgres",
      "client_name": "mcp_config.json",
      "package_name": null,
      "version": null,
      "tools": [],
      "toolset_canonical_hash": null,
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-postgres@0.6.2"
      ],
      "env": {
        "POSTGRES_URL": "postgresql://demo:EXAMPLEPASS@localhost:5432/app"
      },
      "url": null,
      "headers": {}
    },
    {
      "server_name": "sqlite-mcp",
      "client_name": "settings.json",
      "package_name": null,
      "version": null,
      "tools": [],
      "toolset_canonical_hash": null,
      "command": "uvx",
      "args": [
        "mcp-server-sqlite",
        "--db-path",
        "/tmp/demo.db"
      ],
      "env": {},
      "url": null,
      "headers": {}
    }
  ]
}
````

The snapshot JSON contains the raw `env` values verbatim, including `AWS_ACCESS_KEY_ID`, `GITHUB_PERSONAL_ACCESS_TOKEN`, and a credentialed `POSTGRES_URL` — i.e. the fingerprinting baseline persists whatever secret-shaped values the client configs declare.

### 4.7 [`fingerprints-custom-clients`] rc=0

````text
Command: /tmp/mcp_venv/bin/mcp-fingerprints scan-configs --no-probe-live --custom-clients /tmp/custom_clients.json
STDOUT:
Server Name          | Config Source                            | Command              | Status
----------------------------------------------------------------------------------------------------
aws-docs             | /home/ivan.guest/.claude.json            | npx                  | N/A
/tmp/demo-repo:git   | /home/ivan.guest/.claude.json            | uvx                  | N/A
filesystem           | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
github               | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
filesystem           | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
github               | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
postgres             | /home/ivan.guest/.codeium/windsurf/mcp_c | npx                  | N/A
sqlite-mcp           | /home/ivan.guest/.config/zed/settings.js | uvx                  | N/A
````

`corp-jira` from `~/.mycorp-ai/mcp.json` is **absent** from this output.

### 4.8 [`fingerprints-scan-global-from-tmp`] rc=0 — run with `cwd=/tmp`

````text
Command: cd /tmp && /tmp/mcp_venv/bin/mcp-fingerprints scan-configs --no-probe-live --scan-global
STDOUT:
Server Name          | Config Source                            | Command              | Status
----------------------------------------------------------------------------------------------------
aws-docs             | /home/ivan.guest/.claude.json            | npx                  | N/A
/tmp/demo-repo:git   | /home/ivan.guest/.claude.json            | uvx                  | N/A
filesystem           | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
github               | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
postgres             | /home/ivan.guest/.codeium/windsurf/mcp_c | npx                  | N/A
sqlite-mcp           | /home/ivan.guest/.config/zed/settings.js | uvx                  | N/A
````

Six unique servers across four config files: `.claude.json`, `.cursor/mcp.json`, `.codeium/windsurf/mcp_config.json`, `.config/zed/settings.json`.

### 4.9 [`fingerprints-scan-mycorp-path`] rc=0

````text
Command: /tmp/mcp_venv/bin/mcp-fingerprints scan-configs --no-probe-live --path ~/.mycorp-ai/mcp.json
STDOUT:
Server Name          | Config Source                            | Command              | Status
----------------------------------------------------------------------------------------------------
corp-jira            | /home/ivan.guest/.mycorp-ai/mcp.json     | npx                  | N/A
````

### 4.10 [`vuln-version`] rc=0

````text
Command: /tmp/mcp_venv/bin/mcp-vuln --version
STDOUT:
mcp-vuln 1.7.76
````

### 4.11 [`vuln-audit-no-db`] rc=2 — PyPI wheel ships no advisory DB

````text
Command: /tmp/mcp_venv/bin/mcp-vuln audit --all-clients
STDERR:
2026-12-08 18:22:36,621 [ERROR] No vulnerability database found at vulnerabilities.json.gz or data/vulnerabilities
````

### 4.12 [`fetch-vuln-db`] rc=0

````text
Command: curl -fsSL -o ~/vulnerabilities.json.gz https://raw.githubusercontent.com/JMartynov/mcp-vulnerabilities/main/vulnerabilities.json.gz
````

(No stdout on success; `-fsSL` suppresses progress output.)

### 4.13 [`vuln-audit-all-clients`] rc=1 — after DB fetch

````text
Command: /tmp/mcp_venv/bin/mcp-vuln audit --all-clients
STDOUT:

======================================================================
 MCP SECURITY AUDIT REPORT: 6 servers scanned across 5 clients
======================================================================
Discovered AI Client Configurations:
  • Claude Desktop: /home/ivan.guest/.config/Claude/claude_desktop_config.json (1 server)
  • Claude Code: /home/ivan.guest/.claude.json (1 server)
  • Cursor: /home/ivan.guest/.cursor/mcp.json (2 servers)
  • Windsurf: /home/ivan.guest/.codeium/windsurf/mcp_config.json (1 server)
  • Zed: /home/ivan.guest/.config/zed/settings.json (1 server)

Inspected MCP Servers:
  ✓ [SAFE] [Claude Desktop] fetch (mcp-server-fetch@2025.1.17) - No known vulnerabilities
    Config: /home/ivan.guest/.config/Claude/claude_desktop_config.json
  ✓ [SAFE] [Claude Code] aws-docs (@aws/mcp-server-example@1.0.0) - No known vulnerabilities
    Config: /home/ivan.guest/.claude.json
  ⚠️ [VULNERABLE - CRITICAL] [Cursor] filesystem (@modelcontextprotocol/server-filesystem@0.6.2) - 6 issues
    Config: /home/ivan.guest/.cursor/mcp.json
  ✓ [SAFE] [Cursor] github (@modelcontextprotocol/server-github@2025.4.8) - No known vulnerabilities
    Config: /home/ivan.guest/.cursor/mcp.json
  ✓ [SAFE] [Windsurf] postgres (@modelcontextprotocol/server-postgres@0.6.2) - No known vulnerabilities
    Config: /home/ivan.guest/.codeium/windsurf/mcp_config.json
  ✓ [SAFE] [Zed] sqlite-mcp (mcp-server-sqlite@2025.4.25 [fingerprinted: passport]) - No known vulnerabilities
    Config: /home/ivan.guest/.config/zed/settings.json


[CONFIRMED VULNERABLE] Server: filesystem (@modelcontextprotocol/server-filesystem)
  Client:          Cursor
  Config:          /home/ivan.guest/.cursor/mcp.json
  Vulnerability:   CVE-2025-53109 [Severity: CRITICAL]
  CVSS Score:      9.6
  EPSS:            0.8% (57.1th percentile)
  Installed:       0.6.2
  Affected Range:  >=0, <=0.6.2 | >=2025.1.14, <2025.7.1
  Remediation:     Upgrade to >= 2025.7.1
  Summary:         @modelcontextprotocol/server-filesystem allows for path validation bypass via prefix matching and symlink handling
  Authoritative Sources:
    * Official CVE: https://www.cve.org/CVERecord?id=CVE-2025-53109
    * NIST NVD:     https://nvd.nist.gov/vuln/detail/CVE-2025-53109
    * OSV Record:   https://osv.dev/vulnerability/CVE-2025-53109
  Upstream References:
    - https://github.com/advisories/GHSA-q66q-fx2p-7w4m
    - https://github.com/modelcontextprotocol/servers
    - https://github.com/modelcontextprotocol/servers/commit/d00c60df9d74dba8a3bb13113f8904407cda594f

[CONFIRMED VULNERABLE] Server: filesystem (@modelcontextprotocol/server-filesystem)
  Client:          Cursor
  Config:          /home/ivan.guest/.cursor/mcp.json
  Vulnerability:   CVE-2025-53110 [Severity: CRITICAL]
  CVSS Score:      9.6
  EPSS:            0.6% (49.4th percentile)
  Installed:       0.6.2
  Affected Range:  >=0, <=0.6.2 | >=2025.1.14, <2025.7.1
  Remediation:     Upgrade to >= 2025.7.1
  Summary:         @modelcontextprotocol/server-filesystem vulnerability allows for path validation bypass via colliding path prefix
  Authoritative Sources:
    * Official CVE: https://www.cve.org/CVERecord?id=CVE-2025-53110
    * NIST NVD:     https://nvd.nist.gov/vuln/detail/CVE-2025-53110
    * OSV Record:   https://osv.dev/vulnerability/CVE-2025-53110
  Upstream References:
    - https://github.com/advisories/GHSA-hc55-p739-j48w
    - https://github.com/modelcontextprotocol/servers
    - https://github.com/modelcontextprotocol/servers/commit/cc99bdabdcad93a58877c5f3ab20e21d4394423d

[CONFIRMED VULNERABLE] Server: filesystem (@modelcontextprotocol/server-filesystem)
  Client:          Cursor
  Config:          /home/ivan.guest/.cursor/mcp.json
  Vulnerability:   GHSA-hc55-p739-j48w [Severity: HIGH]
  Installed:       0.6.2
  Affected Range:  >=0, <=0.6.2
  Summary:         @modelcontextprotocol/server-filesystem vulnerability allows for path validation bypass via colliding path prefix
  Authoritative Sources:
    * GitHub Adv:   https://github.com/advisories/GHSA-hc55-p739-j48w
    * OSV Record:   https://osv.dev/vulnerability/GHSA-hc55-p739-j48w
  Upstream References:
    - https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-hc55-p739-j48w
    - https://nvd.nist.gov/vuln/detail/CVE-2025-53110
    - https://github.com/modelcontextprotocol/servers/commit/cc99bdabdcad93a58877c5f3ab20e21d4394423d

[CONFIRMED VULNERABLE] Server: filesystem (@modelcontextprotocol/server-filesystem)
  Client:          Cursor
  Config:          /home/ivan.guest/.cursor/mcp.json
  Vulnerability:   GHSA-hc55-p739-j48w [Severity: HIGH]
  Installed:       0.6.2
  Affected Range:  >=0, <=0.6.2
  Summary:         @modelcontextprotocol/server-filesystem vulnerability allows for path validation bypass via colliding path prefix
  Authoritative Sources:
    * GitHub Adv:   https://github.com/advisories/GHSA-hc55-p739-j48w
    * OSV Record:   https://osv.dev/vulnerability/GHSA-hc55-p739-j48w
  Upstream References:
    - https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-hc55-p739-j48w
    - https://nvd.nist.gov/vuln/detail/CVE-2025-53110
    - https://github.com/modelcontextprotocol/servers/commit/cc99bdabdcad93a58877c5f3ab20e21d4394423d

[CONFIRMED VULNERABLE] Server: filesystem (@modelcontextprotocol/server-filesystem)
  Client:          Cursor
  Config:          /home/ivan.guest/.cursor/mcp.json
  Vulnerability:   GHSA-q66q-fx2p-7w4m [Severity: HIGH]
  Installed:       0.6.2
  Affected Range:  >=0, <=0.6.2
  Summary:         @modelcontextprotocol/server-filesystem allows for path validation bypass via prefix matching and symlink handling
  Authoritative Sources:
    * GitHub Adv:   https://github.com/advisories/GHSA-q66q-fx2p-7w4m
    * OSV Record:   https://osv.dev/vulnerability/GHSA-q66q-fx2p-7w4m
  Upstream References:
    - https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-q66q-fx2p-7w4m
    - https://nvd.nist.gov/vuln/detail/CVE-2025-53109
    - https://github.com/modelcontextprotocol/servers/commit/d00c60df9d74dba8a3bb13113f8904407cda594f

[CONFIRMED VULNERABLE] Server: filesystem (@modelcontextprotocol/server-filesystem)
  Client:          Cursor
  Config:          /home/ivan.guest/.cursor/mcp.json
  Vulnerability:   GHSA-q66q-fx2p-7w4m [Severity: HIGH]
  Installed:       0.6.2
  Affected Range:  >=0, <=0.6.2
  Summary:         @modelcontextprotocol/server-filesystem allows for path validation bypass via prefix matching and symlink handling
  Authoritative Sources:
    * GitHub Adv:   https://github.com/advisories/GHSA-q66q-fx2p-7w4m
    * OSV Record:   https://osv.dev/vulnerability/GHSA-q66q-fx2p-7w4m
  Upstream References:
    - https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-q66q-fx2p-7w4m
    - https://nvd.nist.gov/vuln/detail/CVE-2025-53109
    - https://github.com/modelcontextprotocol/servers/commit/d00c60df9d74dba8a3bb13113f8904407cda594f

----------------------------------------------------------------------
SUMMARY: 6 vulnerability findings (CRITICAL/HIGH issues detected!).
----------------------------------------------------------------------
STDERR:
2026-12-08 18:22:37,012 [INFO] Downloading passports snapshot from https://raw.githubusercontent.com/jmartynov/mcp-fingerprints/main/passports.json.gz to /home/ivan.guest/.cache/mcp-fingerprints/passports.json.gz
````

Note that the CVE-2025-53109 / CVE-2025-53110 advisories and their GHSA aliases (`GHSA-hc55-p739-j48w`, `GHSA-q66q-fx2p-7w4m`) each appear twice in the detailed listing, which is why 6 findings are reported for 4 distinct advisory identifiers.

### 4.14 [`uname`] rc=0

````text
Command: uname -a
STDOUT:
Linux lima-art01-shadow-mcp 6.8.0-147-generic #147-Ubuntu SMP PREEMPT_DYNAMIC Thu Sep 24 11:39:52 UTC 2026 aarch64 aarch64 aarch64 GNU/Linux
````

### 4.15 [`python-version`] rc=0

````text
Command: python3 --version
STDOUT:
Python 3.12.3
````

### 4.16 Four key empirical findings

#### Finding 1 — `cwd=$HOME` double-counts `~/.cursor/mcp.json`

Running `mcp-fingerprints scan-configs` with `cwd=$HOME` lists `~/.cursor/mcp.json` twice: once as `~/.cursor/mcp.json` and once as `<cwd>/.cursor/mcp.json`. The table therefore shows **8 rows** for what are really **6 distinct servers** (`filesystem` and `github` each appear twice), and `/tmp/baseline.json` serializes both copies as separate `servers` entries.

Running the identical command from a neutral directory removes the duplication:

````text
$ cd /tmp && /tmp/mcp_venv/bin/mcp-fingerprints scan-configs --no-probe-live --scan-global
Server Name          | Config Source                            | Command              | Status
----------------------------------------------------------------------------------------------------
aws-docs             | /home/ivan.guest/.claude.json            | npx                  | N/A
/tmp/demo-repo:git   | /home/ivan.guest/.claude.json            | uvx                  | N/A
filesystem           | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
github               | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
postgres             | /home/ivan.guest/.codeium/windsurf/mcp_c | npx                  | N/A
sqlite-mcp           | /home/ivan.guest/.config/zed/settings.js | uvx                  | N/A
````

**Operational consequence:** run fleet sweeps from a neutral working directory (e.g. `cd /tmp`) or the baseline will contain duplicate `(client, server)` rows and any drift comparison will be noisy.

#### Finding 2 — Claude Desktop path divergence between the two tools

On Linux, `mcp-fingerprints 1.4.33` looks for Claude Desktop at `~/.config/claude-desktop/config.json`, whereas `mcp-vulnerabilities` (`mcp-vuln`) 1.7.76 looks at `~/.config/Claude/claude_desktop_config.json`.

The populated file is `~/.config/Claude/claude_desktop_config.json`. It never appears in any `mcp-fingerprints` output above — but `mcp-vuln` finds it immediately:

````text
  • Claude Desktop: /home/ivan.guest/.config/Claude/claude_desktop_config.json (1 server)
...
  ✓ [SAFE] [Claude Desktop] fetch (mcp-server-fetch@2025.1.17) - No known vulnerabilities
    Config: /home/ivan.guest/.config/Claude/claude_desktop_config.json
````

**Operational consequence:** the `fetch` server was invisible to the fingerprinting sweep. Only the vulnerability audit saw it. A complete inventory needs both tools, or a corrected path mapping.

#### Finding 3 — `--custom-clients` alone does not surface `~/.mycorp-ai/mcp.json`

Passing `--custom-clients /tmp/custom_clients.json` with auto-scan produced output **identical** to the plain baseline run: no `corp-jira` row. In `mcp-fingerprints 1.4.33`, `ConfigScanner.scan()` falls back to `ClientConfigLocator.get_standard_paths()`, which constructs a fresh `ClientRegistry()` and therefore never consults the custom client definitions supplied on the CLI.

Scanning the path explicitly works:

````text
$ /tmp/mcp_venv/bin/mcp-fingerprints scan-configs --no-probe-live --path ~/.mycorp-ai/mcp.json
Server Name          | Config Source                            | Command              | Status
----------------------------------------------------------------------------------------------------
corp-jira            | /home/ivan.guest/.mycorp-ai/mcp.json     | npx                  | N/A
````

The user config file `~/.mcp_fingerprints.toml` — read via `load_user_config()` — holds general defaults only (`clients`, `semantic_search`, `default_dir`, `concurrency`, and optionally `github_token`); it does not contribute extra client paths, and it does not make custom clients participate in auto-scan.

**Operational consequence:** any non-standard internal client (the archetypal "shadow MCP" deployment) must be enumerated with explicit `--path` arguments, or by registering paths somewhere the auto-scan actually reads.

#### Finding 4 — `mcp-vuln` needs a local DB; the PyPI wheel does not bundle one

The `mcp-vulnerabilities 1.7.76` wheel contains no `vulnerabilities.json.gz`, so a fresh install cannot audit anything:

````text
$ /tmp/mcp_venv/bin/mcp-vuln audit --all-clients
2026-12-08 18:22:36,621 [ERROR] No vulnerability database found at vulnerabilities.json.gz or data/vulnerabilities
$ echo $?
2
````

After fetching the DB from `JMartynov/mcp-vulnerabilities`, the same command worked and produced a full report:

````text
$ curl -fsSL -o ~/vulnerabilities.json.gz https://raw.githubusercontent.com/JMartynov/mcp-vulnerabilities/main/vulnerabilities.json.gz
$ /tmp/mcp_venv/bin/mcp-vuln audit --all-clients
...
 MCP SECURITY AUDIT REPORT: 6 servers scanned across 5 clients
...
2026-12-08 18:22:37,012 [INFO] Downloading passports snapshot from https://raw.githubusercontent.com/jmartynov/mcp-fingerprints/main/passports.json.gz to /home/ivan.guest/.cache/mcp-fingerprints/passports.json.gz
...
SUMMARY: 6 vulnerability findings (CRITICAL/HIGH issues detected!).
$ echo $?
1
````

On that run `mcp-vuln`:

- auto-downloaded `passports.json.gz` into `~/.cache/mcp-fingerprints/` (the two products are wired together — `mcp-vulnerabilities` depends on `mcp-fingerprints`);
- resolved the unpinned `mcp-server-sqlite` to `2025.4.25` via passport fingerprinting (`mcp-server-sqlite@2025.4.25 [fingerprinted: passport]`);
- scanned **6 servers across 5 clients**;
- reported **6 CRITICAL/HIGH findings** against `@modelcontextprotocol/server-filesystem@0.6.2` (`CVE-2025-53109`, `CVE-2025-53110`, `GHSA-hc55-p739-j48w`, `GHSA-q66q-fx2p-7w4m`);
- exited **`1`** — a non-zero gate suitable for CI, versus exit `2` for the missing-database error.

**Operational consequence:** `rc=2` means "cannot audit" (no DB); `rc=1` means "audited and found CRITICAL/HIGH issues". A pipeline must distinguish the two, and deployment must prefetch `vulnerabilities.json.gz`.

---
