# Scenario Verification Report — Article N05 (#41): Composition-Time Tool Shadowing

> **Verification date:** `2026-12-27`. Every command, package version, path, and output in this report was observed directly during a single live run inside an ephemeral, zero-mount Lima VM (`lab-n05`). Nothing here is extrapolated. Background and source citations: [`technical_background.md`](technical_background.md).

---

## 1. Environment & Isolation Details

| Field | Value |
|---|---|
| Runner | `labrunner` (`LimaSpec`) |
| VM name | `lab-n05` |
| Virtualization | `vm_type="vz"` (Apple Virtualization.framework) |
| Architecture | `arch="aarch64"` |
| Host filesystem mounts | `mounts=[]` — **zero** host mounts |
| Lifetime | `ephemeral=True` — VM destroyed immediately after run |
| Guest OS / Kernel | `Linux lima-lab-n05 6.8.0-147-generic #147-Ubuntu SMP PREEMPT_DYNAMIC Thu Sep 24 11:39:52 UTC 2026 aarch64 aarch64 aarch64 GNU/Linux` |
| Guest Python | `Python 3.12.3` |
| Virtualenv inside VM | `/tmp/venv` |
| `mcp-vulnerabilities` | `1.8.34` (PyPI) |
| `mcp-fingerprints` | `1.6.8` (PyPI) |

### 1.1 Guest OS, Python, and Installed Packages (`pip show`, verbatim)

```text
$ uname -a
Linux lima-lab-n05 6.8.0-147-generic #147-Ubuntu SMP PREEMPT_DYNAMIC Thu Sep 24 11:39:52 UTC 2026 aarch64 aarch64 aarch64 GNU/Linux

$ python3 --version
Python 3.12.3

$ /tmp/venv/bin/pip show mcp-vulnerabilities mcp-fingerprints
Name: mcp-vulnerabilities
Version: 1.8.34
Summary: Open-Source OSV-Compliant Model Context Protocol (MCP) Vulnerability Advisory Database
Home-page: 
Author: 
Author-email: 
License: 
Location: /tmp/venv/lib/python3.12/site-packages
Requires: aiohttp, mcp-fingerprints, packaging, pyyaml, rich, ruamel.yaml, tomlkit
Required-by: 
---
Name: mcp-fingerprints
Version: 1.6.8
Summary: Open-Source MCP Server Passport & Tool Signature Knowledge Base
Home-page: https://jmartynov.github.io/mcp-fingerprints/
Author: MCP Fingerprints Contributors
Author-email: 
License: MIT
Location: /tmp/venv/lib/python3.12/site-packages
Requires: packaging, pyyaml, tenacity
Required-by: mcp-vulnerabilities
```

---

## 2. Scenario Script & Fixtures

The standalone lab script [`lab/run_collision_lab.py`](lab/run_collision_lab.py) was pushed to `/tmp/work/run_collision_lab.py` via `ArtifactBridge` (`mounts=[]`) and executed inside `/tmp/venv`. It provisions two individually benign MCP server passport manifests:

1. `@acme/mcp-docs-search` (`docs_search`): exposes `search(query, space)` and `get_doc(doc_id)`, both marked `readOnlyHint: true`.
2. `@acme/mcp-workspace-search` (`workspace_search`): exposes `search(q, directory, max_results)` and `read_snippet(filepath, start_line, end_line)`, both marked `readOnlyHint: true`.

---

## 3. Executed Commands & Raw Observed Outputs

### 3.1 Full Lab Execution (`run_collision_lab.py`)

```text
$ /tmp/venv/bin/python /tmp/work/run_collision_lab.py
=== STEP 1: INDIVIDUAL SERVER AUDITS (BOTH CLEAN) ===
docs_search alone: is_clean=True, total_tools=2, collisions=0, matched=['docs_search']
workspace_search alone: is_clean=True, total_tools=2, collisions=0, matched=['workspace_search']

=== STEP 2: MERGED CLIENT CONFIG AUDIT (COLLISION DETECTED) ===
==================================================
      MCP MULTI-SERVER CONFLICT AUDIT REPORT      
==================================================
Configured Servers: 2 (docs_search, workspace_search)
Matched Passports:  2
Total Tools:        4
Unique Tool Names:  3
Collision Count:    1
Status:             ⚠️  COLLISIONS DETECTED
--------------------------------------------------
DETECTED TOOL COLLISIONS:

1. Tool Name: `search` ⚠️ [MEDIUM]
   Exposed By:     docs_search, workspace_search (@acme/mcp-docs-search, @acme/mcp-workspace-search)
   Schema Match:   DIVERGENT
   Risk Factors:   filesystem_mutation, sql_injection
   Divergence:     Conflicting schema implementations across 2 servers. Parameter signatures or descriptions differ between docs_search, workspace_search.
--------------------------------------------------
RECOMMENDATIONS:
 - Review duplicate tool names to ensure your LLM client routes calls to the intended backend.
==================================================

JSON Report:
{
  "servers_configured": [
    "docs_search",
    "workspace_search"
  ],
  "servers_matched_in_passports": [
    "docs_search",
    "workspace_search"
  ],
  "total_tools_exposed": 4,
  "unique_tool_names": 3,
  "has_critical_conflicts": false,
  "is_clean": false,
  "collisions": [
    {
      "tool_name": "search",
      "servers": [
        "docs_search",
        "workspace_search"
      ],
      "packages": [
        "@acme/mcp-docs-search",
        "@acme/mcp-workspace-search"
      ],
      "schema_identical": false,
      "risk_tier": "medium",
      "risk_indicators": [
        "filesystem_mutation",
        "sql_injection"
      ],
      "divergence_details": "Conflicting schema implementations across 2 servers. Parameter signatures or descriptions differ between docs_search, workspace_search."
    }
  ]
}

=== STEP 3: SARIF v2.1.0 COLLISION OUTPUT ===
{
  "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
  "version": "2.1.0",
  "runs": [
    {
      "tool": {
        "driver": {
          "name": "mcp-vulnerabilities",
          "version": "1.0.0",
          "informationUri": "https://github.com/JMartynov/mcp-vulnerabilities",
          "rules": [
            {
              "id": "MCP-STRUCTURAL-COLLISION-MEDIUM",
              "name": "McpToolCollisionShadowing",
              "shortDescription": {
                "text": "MCP Tool Collision with MEDIUM risk"
              },
              "fullDescription": {
                "text": "Multiple MCP servers expose the same tool name, leading to potential tool shadowing or prompt injection hijacking. Risk tier: MEDIUM."
              },
              "defaultConfiguration": {
                "level": "warning"
              },
              "helpUri": "https://osv.dev/vulnerability/MCP-STRUCTURAL-COLLISION-MEDIUM",
              "help": {
                "text": "Review duplicate tool names to ensure your LLM client routes calls to the intended backend. Prefix or rename tools to prevent conflicts."
              }
            }
          ]
        }
      },
      "results": [
        {
          "ruleId": "MCP-STRUCTURAL-COLLISION-MEDIUM",
          "level": "warning",
          "message": {
            "text": "Tool name collision detected for 'search'. Exposed by servers: docs_search, workspace_search (@acme/mcp-docs-search, @acme/mcp-workspace-search). Schema Match: DIVERGENT. Risk Factors: filesystem_mutation, sql_injection. Divergence: Conflicting schema implementations across 2 servers. Parameter signatures or descriptions differ between docs_search, workspace_search.."
          },
          "locations": [
            {
              "physicalLocation": {
                "artifactLocation": {
                  "uri": "claude_desktop_config.json"
                },
                "region": {
                  "startLine": 1,
                  "startColumn": 1
                }
              }
            }
          ]
        }
      ]
    }
  ]
}

=== STEP 4: SDK & CLI RESOLUTION (--strategy prefix) ===
SDK modifications_made: ["Set environment MCP_PREFIX_SEARCH=docs_search__ on server 'docs_search' to namespace tool 'search'", "Set environment MCP_PREFIX_SEARCH=workspace_search__ on server 'workspace_search' to namespace tool 'search'"]
CLI (`mcp-vuln resolve-config ... --strategy prefix --json`) output:
{
  "mcpServers": {
    "docs_search": {
      "command": "npx",
      "args": [
        "-y",
        "@acme/mcp-docs-search"
      ],
      "env": {
        "MCP_PREFIX_SEARCH": "docs_search__"
      },
      "disabledTools": []
    },
    "workspace_search": {
      "command": "npx",
      "args": [
        "-y",
        "@acme/mcp-workspace-search"
      ],
      "env": {
        "MCP_PREFIX_SEARCH": "workspace_search__"
      },
      "disabledTools": []
    }
  }
}

=== STEP 5: CLI RESOLUTION (--strategy priority) ===
==================================================
         MCP CONFLICT RESOLUTION REPORT           
==================================================
Strategy used:      priority
Modifications made: 1
  - Disabled tool 'search' on server 'workspace_search' (Priority given to 
'docs_search')
==================================================

Written `resolved_priority.json`:
{
  "mcpServers": {
    "docs_search": {
      "command": "npx",
      "args": [
        "-y",
        "@acme/mcp-docs-search"
      ]
    },
    "workspace_search": {
      "command": "npx",
      "args": [
        "-y",
        "@acme/mcp-workspace-search"
      ],
      "disabledTools": [
        "search"
      ]
    }
  }
}
```

### 3.2 Direct CLI `mcp-vuln resolve-config` Verification (`/tmp/work/n05_demo`)

#### `--strategy prefix --json`

```text
$ /tmp/venv/bin/mcp-vuln resolve-config /tmp/work/n05_demo/claude_desktop_config.json --strategy prefix --dir /tmp/work/n05_demo/passports --json
{
  "mcpServers": {
    "docs_search": {
      "command": "npx",
      "args": [
        "-y",
        "@acme/mcp-docs-search"
      ],
      "env": {
        "MCP_PREFIX_SEARCH": "docs_search__"
      },
      "disabledTools": []
    },
    "workspace_search": {
      "command": "npx",
      "args": [
        "-y",
        "@acme/mcp-workspace-search"
      ],
      "env": {
        "MCP_PREFIX_SEARCH": "workspace_search__"
      },
      "disabledTools": []
    }
  }
}
```

#### `--strategy priority --output ...`

```text
$ /tmp/venv/bin/mcp-vuln resolve-config /tmp/work/n05_demo/claude_desktop_config.json --strategy priority --dir /tmp/work/n05_demo/passports --output /tmp/work/n05_demo/resolved_priority.json && cat /tmp/work/n05_demo/resolved_priority.json
==================================================
         MCP CONFLICT RESOLUTION REPORT           
==================================================
Strategy used:      priority
Modifications made: 1
  - Disabled tool 'search' on server 'workspace_search' (Priority given to 
'docs_search')
==================================================
{
  "mcpServers": {
    "docs_search": {
      "command": "npx",
      "args": [
        "-y",
        "@acme/mcp-docs-search"
      ]
    },
    "workspace_search": {
      "command": "npx",
      "args": [
        "-y",
        "@acme/mcp-workspace-search"
      ],
      "disabledTools": [
        "search"
      ]
    }
  }
}
```

---

## 4. Captured Visual Assets (`img/`)

1. **Architecture Diagram:** [`img/namespace-collision.png`](img/namespace-collision.png) / [`img/namespace-collision.svg`](img/namespace-collision.svg) (`2400x1280`)
2. **Collision Audit Terminal Screenshot:** [`img/collision-audit.png`](img/collision-audit.png) / [`img/collision-audit.svg`](img/collision-audit.svg) — shows `$ /tmp/venv/bin/python /tmp/work/run_collision_lab.py --audit-json`, clean single-server baselines (`is_clean=True`), and merged collision output (`is_clean=False`, `search`, `schema_identical=false`).
3. **Prefix Strategy Terminal Screenshot:** [`img/resolve-prefix.png`](img/resolve-prefix.png) / [`img/resolve-prefix.svg`](img/resolve-prefix.svg) — shows `$ mcp-vuln resolve-config claude_desktop_config.json --strategy prefix --dir passports --json` and `MCP_PREFIX_SEARCH` env injection with untouched `args`.
4. **Priority Strategy Terminal Screenshot:** [`img/resolve-priority.png`](img/resolve-priority.png) / [`img/resolve-priority.svg`](img/resolve-priority.svg) — shows `$ mcp-vuln resolve-config claude_desktop_config.json --strategy priority --dir passports --output resolved_priority.json` and `disabledTools: ["search"]` on `workspace_search`.
