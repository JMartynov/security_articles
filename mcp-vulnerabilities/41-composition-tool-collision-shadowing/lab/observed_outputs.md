# Observed Outputs — Article N05 (#41) Stage 1 Lab

**Executed:** `2026-12-27`  
**Environment:** `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/.venv/bin/python` (`mcp-vulnerabilities` `1.8.33`, `mcp-fingerprints` `1.6.0`)  
**Command:**
```bash
/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/.venv/bin/python lab/run_collision_lab.py
```

## Raw Output

```text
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
