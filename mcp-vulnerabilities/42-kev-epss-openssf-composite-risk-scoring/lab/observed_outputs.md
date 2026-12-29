# Observed Lab Outputs — Article N07

> **Executed:** `2026-12-27` on macOS (`Python 3.14.6` in `mcp-vulnerabilities/.venv` with `mcp-vulnerabilities 1.8.33`, and standalone `python3`).

## Command Executed

```bash
python3 lab/triage_comparison_demo.py
/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/.venv/bin/python lab/triage_comparison_demo.py
```

## Verbatim Output (`mcp-vulnerabilities` `.venv` Live Run)

```text
=== 1. Naive Raw CVSS Sort (Before) ===
Rank  Advisory         Server           CVSS   Raw Tier     Blind Spot
----------------------------------------------------------------------------------
1     CVE-2025-90001   legacy-xml-tool  9.8    CRITICAL     Low exploit prob (0.4%)
2     CVE-2026-42271   stdio-runner     8.8    HIGH         No active-exploit priority
3     CVE-2026-59822   gateway-proxy    8.2    HIGH         No active-exploit priority
4     CVE-2025-90002   fetch-worker     7.2    HIGH         Underelevated
5     MAL-2026-5477    figma-helper     None   UNSCORED     Sinks to bottom (no CVSS)

=== 2. Fused KEV + EPSS + MAL-* Triage Sort (After) ===
Rank  Advisory         Server           CVSS   EPSS    Gate/Tier          Composite
----------------------------------------------------------------------------------
1     MAL-2026-5477    figma-helper     None   N/A     G0:QUARANTINE      10.000   
2     CVE-2026-59822   gateway-proxy    8.2    41.0%   G1:KEV-CRIT        6.970    
3     CVE-2026-42271   stdio-runner     8.8    22.0%   G1:KEV-CRIT        6.820    
4     CVE-2025-90002   fetch-worker     7.2    85.0%   G2:CRIT(EPSS+)     7.590    
5     CVE-2025-90001   legacy-xml-tool  9.8    0.4%    G2:CRITICAL        6.872    

--min-epss 0.10 (+ Gate 0/1 floor): kept 4/5 items
Queue: MAL-2026-5477[G0] -> CVE-2026-59822[G1] -> CVE-2026-42271[G1] -> CVE-2025-90002[G2]

=== Live mcp_vulnerabilities SDK & Fixer Dry-Run Verification ===
CompositeRiskScorer(CVSS 7.2, EPSS 0.85)  = 7.590 -> elevated tier: CRITICAL
CompositeRiskScorer(CVSS 9.8, EPSS 0.004) = 6.872 (outranked by 7.2+EPSS: True)
CompositeRiskScorer.calculate_trust_score(2 reachable C/H, protocol=10) = 86.0
Quarantining malicious server figma-helper from config.
--- a/mcp.json
+++ b/mcp.json
@@ -5,7 +5,9 @@
       "args": [
         "-y",
         "mcp-server-figma@1.0.0"
-      ]
+      ],
+      "disabled": true,
+      "_quarantined_reason": "MALICIOUS PACKAGE mcp-server-figma (MAL-2026-5477)"
     },
     "safe-fetch": {
       "command": "npx",
@@ -15,4 +17,4 @@
       ]
     }
   }
-}+}

Fixer dry_run: status=dry_run, server=figma-helper->QUARANTINED
```
