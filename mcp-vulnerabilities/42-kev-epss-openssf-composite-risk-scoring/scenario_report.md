# Scenario Verification Report — Article N07: Stop Triaging AI Tools by Raw CVSS: Fusing CISA KEV, EPSS, and OpenSSF Malware

> **Verification date:** `2026-12-29`. Every command, version, exit code, JSON/SARIF payload, and terminal screenshot below was observed during live execution inside an isolated, zero-mount `labrunner` Lima VM (`lab-n07`). Background and repo citations: [`technical_background.md`](technical_background.md).

---

## 1. Environment & Isolation Details

| Field | Value |
|---|---|
| Runner | `labrunner` (`LimaSpec`) |
| VM name | `lab-n07` |
| Virtualization | `vm_type="vz"` (Apple Virtualization.framework) |
| Architecture | `arch="aarch64"` |
| Host filesystem mounts | `mounts=[]` — **zero** host mounts |
| Lifetime | `ephemeral=True` — VM destroyed automatically after run (`limactl list` verified empty) |
| Guest OS / Kernel | `Linux lima-lab-n07 6.8.0-147-generic #147-Ubuntu SMP PREEMPT_DYNAMIC Thu Sep 24 11:39:52 UTC 2026 aarch64 aarch64 aarch64 GNU/Linux` |
| Guest Python | `Python 3.12.3` |
| Virtualenv inside VM | `/tmp/venv` |
| `mcp-vulnerabilities` | `1.8.34` (PyPI) |
| `mcp-fingerprints` | `1.6.13` (PyPI, installed as dependency) |

### 1.1 Installed Package Verification (`pip show`, verbatim)

```text
Name: mcp-vulnerabilities
Version: 1.8.34
Summary: Open-Source OSV-Compliant Model Context Protocol (MCP) Vulnerability Advisory Database
Location: /tmp/venv/lib/python3.12/site-packages
Requires: aiohttp, mcp-fingerprints, packaging, pyyaml, rich, ruamel.yaml, tomlkit
---
Name: mcp-fingerprints
Version: 1.6.13
Summary: Open-Source MCP Server Passport & Tool Signature Knowledge Base
Location: /tmp/venv/lib/python3.12/site-packages
Requires: packaging, pyyaml, tenacity
Required-by: mcp-vulnerabilities
```

### 1.2 `mcp-vulnerabilities` `1.8.33` vs. `1.8.34` Parity Check

Running `inspect.getsource(...)` inside `/tmp/venv` confirmed that `mcp-vulnerabilities==1.8.34` preserves identical formulas and behavior documented in [`technical_background.md`](technical_background.md) (`1.8.33`):
- `CompositeRiskScorer.calculate_composite_score`: `cvss_score * 0.70 + epss_score.score * 3.0`
- `CompositeRiskScorer.calculate_elevated_tier`: `MEDIUM -> HIGH`, `HIGH -> CRITICAL` when `epss_score.is_high_risk` is `True`
- `CompositeRiskScorer.calculate_trust_score`: reachable penalties uncapped (`2.0 * C/H + 0.5 * M + 0.1 * L`), unreachable penalties capped at `15.0`
- `EpssScore.is_high_risk`: `score >= 0.36 or percentile >= 0.90`
- `VulnerabilityMatcher._evaluate_vulnerability`: still constructs `AuditFinding` without copying `adv["database_specific"]["is_cisa_kev"]` automatically during bare `audit` (confirming the Stage 1 caveat still holds in `1.8.34`).

---

## 2. Offline Fixtures Staged Inside `/tmp/work`

All test inputs were generated inside `/tmp/work` via `ArtifactBridge` (`mounts=[]`) so no external network calls were required during `audit` or `fix`:

1. `/tmp/work/data/malicious_packages.json` — OpenSSF `MAL-2026-5477` (`npm`, `mcp-server-figma`, universal range `introduced: "0"`, origin `amazon-inspector`).
2. `/tmp/work/data/epss_cache.json` — Fresh UTC timestamp (`last_sync_utc`) caching 4 CVEs:
   - `CVE-2026-59822`: `score: 0.41`, `percentile: 0.94`
   - `CVE-2026-42271`: `score: 0.22`, `percentile: 0.86`
   - `CVE-2025-90002`: `score: 0.85`, `percentile: 0.99`
   - `CVE-2025-90001`: `score: 0.004`, `percentile: 0.18`
3. `/tmp/work/vulns_snapshot.json.gz` — OSV `1.6.0` gzipped snapshot with 4 advisories (`CVE-2026-59822`, `CVE-2026-42271`, `CVE-2025-90002`, `CVE-2025-90001`). Note: `CVE-2025-90002` carries vector `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:L`, which `mcp_vulnerabilities.cvss.calculate_cvss_v3_score` scores at `7.1` in `mcp-vuln audit`.
4. `/tmp/work/cursor_mal.json` — `figma-helper` (`npx -y mcp-server-figma@1.0.0`) + `safe-fetch` (`npx -y mcp-server-fetch@2025.1.17`).
5. `/tmp/work/cursor_cves.json` — `gateway-proxy` (`uvx litellm==1.83.6`), `fetch-worker` (`npx -y @example/mcp-fetch@1.1.0`), `legacy-xml-tool` (`npx -y mcp-xml-bridge@0.4.1`).

---

## 3. Scenario Execution & Verbatim Outputs

### 3.1 Lab Script (`lab/triage_comparison_demo.py`)

Command executed inside `/tmp/work`:

```bash
/tmp/venv/bin/python triage_comparison_demo.py
```

Screenshot: [`img/triage-lab-output.png`](img/triage-lab-output.png) ([`img/triage-lab-output.svg`](img/triage-lab-output.svg))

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

---

### 3.2 OpenSSF `MAL-*` Audit Gate (Exit Code `2`)

Command executed inside `/tmp/work`:

```bash
mcp-vuln audit --config cursor_mal.json --snapshot vulns_snapshot.json.gz
echo "EXIT_CODE=$?"
```

Screenshot: [`img/mal-audit-exit2.png`](img/mal-audit-exit2.png) ([`img/mal-audit-exit2.svg`](img/mal-audit-exit2.svg))

```text
================================================================================
☠️ CRITICAL ALERT: MALICIOUS SUPPLY CHAIN PACKAGE DETECTED
================================================================================
The following installed package is flagged as deliberate MALWARE by OpenSSF:
  Package:   mcp-server-figma (npm)
  Advisory:  MAL-2026-5477
  Origin:    amazon-inspector
  Details:   Unscoped package squats Figma MCP; postinstall exfiltrates hostname and cwd.
ACTION REQUIRED: Immediately terminate all processes and revoke credentials!
================================================================================
EXIT_CODE=2
```

---

### 3.3 Lossless Quarantine via `mcp-vuln fix --write`

Command executed inside `/tmp/work`:

```bash
mcp-vuln fix --config cursor_mal.json --snapshot vulns_snapshot.json.gz --write
cat cursor_mal.json
```

Screenshot: [`img/mal-fix-quarantine.png`](img/mal-fix-quarantine.png) ([`img/mal-fix-quarantine.svg`](img/mal-fix-quarantine.svg))

Resulting `cursor_mal.json` (verbatim after atomic backup + write):

```json
{
  "mcpServers": {
    "figma-helper": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-server-figma@1.0.0"
      ],
      "disabled": true,
      "_quarantined_reason": "MALICIOUS PACKAGE mcp-server-figma (MAL-2026-5477)"
    },
    "safe-fetch": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-server-fetch@2025.1.17"
      ]
    }
  }
}
```

---

### 3.4 `--min-epss 0.10` Filtering & SARIF Export

Commands executed inside `/tmp/work`:

```bash
mcp-vuln audit --config cursor_cves.json --snapshot vulns_snapshot.json.gz
mcp-vuln audit --config cursor_cves.json --snapshot vulns_snapshot.json.gz --min-epss 0.10
mcp-vuln audit --config cursor_cves.json --snapshot vulns_snapshot.json.gz --min-epss 0.10 --format sarif
```

Screenshot: [`img/epss-sarif-audit.png`](img/epss-sarif-audit.png) ([`img/epss-sarif-audit.svg`](img/epss-sarif-audit.svg))

- **Without `--min-epss` (`rc=1`):** `SUMMARY: 4 vulnerability findings (CRITICAL/HIGH issues detected!).` — includes `legacy-xml-tool` (`CVE-2025-90001`, CVSS `9.8 CRITICAL`, EPSS `0.4%`, `18.0th percentile`).
- **With `--min-epss 0.10` (`rc=1`):** `SUMMARY: 3 vulnerability findings (CRITICAL/HIGH issues detected!).` — `legacy-xml-tool` (`0.4%` EPSS) is filtered out (`✓ [SAFE] legacy-xml-tool (mcp-xml-bridge@0.4.1) - No known vulnerabilities`), while `gateway-proxy` (`CVE-2026-59822` `41.0%` `⚠️ High Probability`, `CVE-2026-42271` `22.0%`) and `fetch-worker` (`CVE-2025-90002` `85.0%` `99.0th percentile ⚠️ High Probability`) remain.
- **With `--min-epss 0.10 --format sarif` (`rc=1`):** Emits valid OASIS SARIF `2.1.0` with `3` rules and `3` results (`CVE-2025-90002` `epssScore: 0.85`, `epssPercentile: 0.99`, `epssHighRisk: true`; `CVE-2026-42271` `epssScore: 0.22`, `epssPercentile: 0.86`, `epssHighRisk: false`; `CVE-2026-59822` `epssScore: 0.41`, `epssPercentile: 0.94`, `epssHighRisk: true`).

---

## 4. Visual Assets Generated in `img/`

| Asset | Purpose | Format |
|---|---|---|
| [`img/kev-epss-mal-fusion.png`](img/kev-epss-mal-fusion.png) | 3-gate multi-feed fusion architecture diagram (`1600x900`) | SVG + PNG |
| [`img/triage-lab-output.png`](img/triage-lab-output.png) | Side-by-side raw CVSS vs. KEV+EPSS+`MAL-*` lab ranking + SDK verification | SVG + PNG |
| [`img/mal-audit-exit2.png`](img/mal-audit-exit2.png) | `mcp-vuln audit` halting with `EXIT_CODE=2` on `MAL-2026-5477` | SVG + PNG |
| [`img/mal-fix-quarantine.png`](img/mal-fix-quarantine.png) | `mcp-vuln fix --write` injecting `"disabled": true` and `"_quarantined_reason"` | SVG + PNG |
| [`img/epss-sarif-audit.png`](img/epss-sarif-audit.png) | `mcp-vuln audit --min-epss 0.10` table + SARIF `2.1.0` rule properties | SVG + PNG |

---

## 5. Cleanup Verification

- Temporary host runner script and JSON capture deleted (`rm -f /tmp/run_n07_labrunner.py /tmp/n07_lab_results.json`).
- Ephemeral VM `lab-n07` deleted (`limactl delete -f lab-n07`); `limactl list` confirmed empty (`No instance found`).
