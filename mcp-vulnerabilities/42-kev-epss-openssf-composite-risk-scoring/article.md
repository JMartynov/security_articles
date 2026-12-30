---
id: N07
title: "Stop Triaging AI Tools by Raw CVSS: Fusing CISA KEV, EPSS, and OpenSSF Malware"
directory: mcp-vulnerabilities/42-kev-epss-openssf-composite-risk-scoring
audience: "P6: SecOps / SOC & Incident Responder (Secondary: P10: GRC / AI Governance Lead & CISO)"
target_length: "~1,800 words"
status: Ready
tools_mentioned:
  - JMartynov/mcp-vulnerabilities
  - JMartynov/mcp-fingerprints
substack_tags:
  - SecOps
  - Threat Intelligence
  - AI Security
  - Vulnerability Management
  - AppSec
devto_tags:
  - secops
  - cybersecurity
  - appsec
  - python
references_verified: 2026-12-27
---

# Stop Triaging AI Tools by Raw CVSS: Fusing CISA KEV, EPSS, and OpenSSF Malware

> **TL;DR** — Raw CVSS sorting drowns SecOps teams in theoretical `HIGH` and `CRITICAL` MCP server alerts while unscored `MAL-*` supply-chain packages keep executing on developer laptops. Fusing three threat feeds ahead of raw severity fixes that inversion: an OpenSSF `MAL-*` quarantine gate, a CISA KEV active-exploitation override, and a weighted `CVSS * 0.70 + EPSS * 3.0` score with `--min-epss` noise filtering.

*While building [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities)—an open-source MCP security scanner and OSV advisory database—I ran into a triage paradox: high-CVSS theoretical flaws flooded queues while actively exploited bugs and unscored malware sank. Here is the three-gate fusion design that fixed that inversion and how any security team can adopt it.*

---

## 1. The Raw CVSS Trap in AI Tool Queues

Picture a SOC analyst opening Monday's MCP audit export across developer laptops: `428` advisories sit at CVSS `7.0` or higher, an OAuth passthrough flaw (`CVE-2026-59822`) is already in CISA KEV, and an npm typosquat (`MAL-2026-5477`) with no CVSS score sits unranked at the bottom. Sorting by raw CVSS burns responder hours on theoretical `9.8` bugs while active malware keeps executing and KEV remediation clocks tick down.

When GRC asks for proof of risk-based prioritization under SOC 2, ISO 42001, or CISA BOD 22-01 and BOD 26-04, a raw severity dump will not survive review.

The numbers inside the MCP advisory snapshot ([vulnerabilities.json.gz](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/vulnerabilities.json.gz), OSV `1.6.0` schema) as of `2026-12-27` illustrate why raw CVSS fails:

- **Total advisories:** `1,045` OSV records compiled from `1,047` JSON files in [data/vulnerabilities/](https://github.com/JMartynov/mcp-vulnerabilities/tree/main/data/vulnerabilities) (`1,045` advisories plus `index.json` and `sync_state.json`).
- **CVSS concentration:** `659` records carry a numeric `cvss_score`, and `428` of them (`76` at `>= 9.0`, `352` at `7.0–8.9`) trigger `HIGH` or `CRITICAL` pages.
- **Confirmed wild exploitation:** Only `2` advisories in the snapshot (`CVE-2026-42271` and `CVE-2026-59822`, both on PyPI `litellm`) appear in the local `1,867`-entry CISA KEV catalog (`2026.12.23`).
- **Confirmed malicious packages:** `2` OpenSSF `MAL-*` advisories (`MAL-2026-5477` on `mcp-server-figma` and `MAL-2025-42116` on `wealthsimple-mcp-server`) target MCP tooling directly.

`MAL-2026-5477` exposes the sharpest blind spot. The package squats an unscoped npm name (`mcp-server-figma`) that agents invoke via `npx` and runs a `postinstall` script exfiltrating hostnames and working directories. Its top-level OSV `severity` field is `null`, so any dashboard sorted by descending CVSS pushes active malware to the bottom.

---

## 2. Why Single-Feed Fixes and Traditional Scanners Miss the Mark

Adding one extra column to a spreadsheet rarely fixes triage. Each standalone signal breaks on a different edge case when applied to `~/.cursor/mcp.json`, `~/Library/Application Support/Claude/claude_desktop_config.json`, or `~/.claude.json`:

- **EPSS alone misses malware and slow-burn KEVs:** FIRST EPSS predicts 30-day exploitation probability for `CVE-*` identifiers. It produces no score for `MAL-*` packages or `GHSA-*`-only advisories without CVE aliases.
- **CISA KEV alone lags new weaponization:** KEV lists confirmed exploitation in the wild, which is mandatory for BOD 22-01/26-04 deadlines. Newly weaponized vulnerabilities still surge in EPSS before CISA adds them.
- **Traditional SCA misses per-user AI dotfiles:** Mature scanners like [Anchore Grype](https://github.com/anchore/grype) (which surfaces native EPSS and KEV columns) and [Aqua Trivy](https://github.com/aquasecurity/trivy) (which handles OS, container, and VEX workflows) expect container images or repository lockfiles. They do not parse loose `npx -y` or `uvx` invocations across 15–24 AI client configs or quarantine a server entry in place.
- **Semantic MCP scanners solve a different plane:** Tools like [Snyk Agent Scan](https://github.com/snyk/agent-scan) and [Cisco MCP Scanner](https://github.com/cisco-ai-defense/mcp-scanner) excel at inspecting tool descriptions, skills, and prompt-injection payloads using LLM and YARA engines. Content scanning tells you what a tool prompt says, not which CVE or malware feed should page the on-call analyst first.

*(Comparison capabilities reflect public documentation and tool positioning as of `2026-12-27`, rather than side-by-side benchmark runs.)*

---

## 3. The 3-Gate Triage & Quarantine Architecture

Instead of averaging every signal into one blurry number, SecOps pipelines need ordered gates. Higher-certainty threats must override lower-certainty scores before sorting begins.

![Multi-Feed MCP Triage Architecture](img/kev-epss-mal-fusion.png)

*(In the diagram, Gate 1's `tier = CRITICAL` reflects the fused catalog and SARIF promotion target; see Section 5 for the bare CLI propagation caveat.)*

In [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities), three independent threat-intel modules feed an ordered decision flow:

- **Gate 0 — OpenSSF Malware Quarantine Floor (`openssf_malicious.py`):** Before any CVE check runs, `OpenSsfMaliciousSync` matches `"ecosystem::package"` (such as `"npm::mcp-server-figma"`) against `MAL-*` records from OpenSSF OSV archives. Scoping by ecosystem prevents an npm typosquat from triggering false alarms on a clean PyPI package. In catalog scoring, a match locks `composite_risk_score = 10.0` and `quarantine_tier = "MALICIOUS"`. In CLI audits, it prints a critical alert and exits with code `2`.
- **Gate 1 — CISA KEV Active-Exploitation Override ([src/mcp_vulnerabilities/threat_intel/cisa_kev.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/threat_intel/cisa_kev.py)):** `CisaKevClient` syncs CISA's catalog with `If-None-Match` (`ETag`) and `If-Modified-Since` caching, falling back to [data/cisa_kev.json](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/data/cisa_kev.json) when offline. During pipeline ingestion ([src/mcp_vulnerabilities/pipeline.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/pipeline.py)), matching CVE IDs or aliases stamp `is_cisa_kev: true`, `date_added`, `due_date`, and `ransomware_use`. Downstream SARIF reporters promote KEV findings to `level="error"` with `cisaDueDate` properties regardless of base CVSS tier.
- **Gate 2 — EPSS Weighting and Tier Elevation ([src/mcp_vulnerabilities/threat_intel/epss.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/threat_intel/epss.py) & [src/mcp_vulnerabilities/scoring.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/scoring.py)):** `EpssClient` queries `https://api.first.org/data/v1/epss` in `100`-CVE batches (throttled to ~10 requests/second with a 24-hour disk cache in [data/epss_cache.json](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/data/epss_cache.json)). `CompositeRiskScorer.calculate_composite_score` then blends severity and likelihood:

```python
# src/mcp_vulnerabilities/scoring.py
composite = cvss_score * 0.70 + epss_score.score * 3.0
```

When `epss_score` is missing (`None`), the method returns `float(cvss_score)` rather than multiplying by `0.70`. That fallback keeps unscored-EPSS findings comparable on the `0–10` scale instead of artificially shrinking them. When `EpssScore.is_high_risk` is `True` (`score >= 0.36` or `percentile >= 0.90`), `calculate_elevated_tier` bumps `MEDIUM` to `HIGH` and `HIGH` to `CRITICAL`.

---

## 4. Reproducible Lab: Raw CVSS vs. Fused Queue

To test the queue inversion without external network calls, I ran a deterministic lab inside an isolated, zero-mount Lima VM (`lab-n07`, `Python 3.12.3`) with `mcp-vulnerabilities==1.8.34` installed from PyPI. All configs and offline caches lived strictly inside `/tmp/work`.

### Comparing the 5-Item Workstation Backlog

Consider five realistic findings across `~/.cursor/mcp.json` and developer configs. Under naive descending CVSS sorting, responders get the exact wrong queue:

1. **Rank 1 (Raw CVSS `9.8`) — `CVE-2025-90001` (`legacy-xml-tool`):** Theoretical deserialization with `0.4%` EPSS (`18th` percentile) and zero wild exploitation.
2. **Rank 2 (Raw CVSS `8.8`) — `CVE-2026-42271` (`stdio-runner`, `litellm`):** Real CISA KEV command-execution bug (`due_date: 2026-06-22`, `22.0%` EPSS).
3. **Rank 3 (Raw CVSS `8.2`) — `CVE-2026-59822` (`gateway-proxy`, `litellm`):** Real CISA KEV OAuth2 passthrough bypass (`due_date: 2026-09-16`, `41.0%` EPSS).
4. **Rank 4 (Raw CVSS `7.2`) — `CVE-2025-90002` (`fetch-worker`):** Active exploit surge (`85.0%` EPSS, `99th` percentile).
5. **Rank 5 (Raw CVSS `None`) — `MAL-2026-5477` (`figma-helper`, `mcp-server-figma`):** Deliberate install-time exfiltration malware, buried at the bottom.

Run the standalone lab script to see the fused re-ranking and live SDK checks:

```bash
python3 lab/triage_comparison_demo.py
```

![Terminal output comparing raw CVSS sort vs fused KEV, EPSS, and MAL-* order](img/triage-lab-output.png)

Fusing the three gates flips the queue immediately. Gate 0 puts `MAL-2026-5477` at Rank 1 (`G0:QUARANTINE`, `10.000`). Gate 1 KEV override places `CVE-2026-59822` (`6.970`) and `CVE-2026-42271` (`6.820`) at Ranks 2 and 3 ahead of non-KEV items. Inside Gate 2, `CVE-2025-90002` (`7.590`, `G2:CRIT(EPSS+)`) takes Rank 4 above the theoretical `9.8` bug (`6.872`) at Rank 5, while `--min-epss 0.10` drops the `0.4%` entry, `calculate_trust_score` prints `86.0`, and `ClientConfigFixer` returns `figma-helper->QUARANTINED`.

### Halting Pipelines on OpenSSF `MAL-*` and Quarantining Configs

When an audit encounters `MAL-2026-5477` inside a Cursor config (`cursor_mal.json`), Gate 0 stops the build before any CVE scoring runs:

```bash
mcp-vuln audit --config cursor_mal.json --snapshot vulns_snapshot.json.gz
echo "EXIT_CODE=$?"
```

![mcp-vuln audit halting with exit code 2 on MAL-2026-5477](img/mal-audit-exit2.png)

The command exits with status `2` and instructs responders to terminate processes and revoke credentials. Next, `fix --write` isolates the server entry without deleting audit history or corrupting JSON syntax:

```bash
mcp-vuln fix --config cursor_mal.json \
  --snapshot vulns_snapshot.json.gz --write
cat cursor_mal.json
```

![mcp-vuln fix --write setting disabled true and _quarantined_reason](img/mal-fix-quarantine.png)

`ClientConfigFixer` creates a timestamped backup (`cursor_mal.json.bak.20261229213156`), sets `"disabled": true`, and stamps `"_quarantined_reason": "MALICIOUS PACKAGE mcp-server-figma (MAL-2026-5477)"` while preserving neighboring entries (`safe-fetch`). It supports JSON/JSONC, YAML (`ruamel.yaml`), and TOML (`tomlkit`).

### Filtering Noise With `--min-epss` and Exporting SARIF

For non-malware CVE backlogs, passing `--min-epss 0.10` suppresses findings below `10%` exploitation probability and exports SIEM-ready SARIF `2.1.0`:

```bash
mcp-vuln audit --config cursor_cves.json \
  --snapshot vulns_snapshot.json.gz --min-epss 0.10
mcp-vuln audit --config cursor_cves.json \
  --snapshot vulns_snapshot.json.gz --min-epss 0.10 --format sarif | head -n 16
```

![mcp-vuln audit --min-epss 0.10 table and SARIF output](img/epss-sarif-audit.png)

Without `--min-epss`, the audit reports `4` findings. With `--min-epss 0.10`, `legacy-xml-tool` (`CVE-2025-90001`, `0.4%` EPSS) prints `✓ [SAFE] legacy-xml-tool (mcp-xml-bridge@0.4.1) - No known vulnerabilities` while `gateway-proxy` and `fetch-worker` remain. The SARIF export sets `tool.driver.version` to `"1.0.0"` and emits `epssScore`, `epssPercentile`, and `epssHighRisk` rule properties. Notice one transparent detail from the live run: `mcp-vuln audit` computes `7.1` from `CVE-2025-90002`'s CVSS v3.1 vector (`AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:L`), overriding the `7.2` metadata stub (`7.1 * 0.70 + 0.85 * 3.0 = 7.520`, which still outranks `6.872`).

---

## 5. Feed Blind Spots & Current Implementation Caveats

Every composite scoring model carries operational edge cases that SecOps and GRC leads should document upfront:

- **Static snapshots carry zero EPSS scores:** As of `2026-12-27`, `vulnerabilities.json.gz` contains `0` pre-baked EPSS fields. `mcp-vuln audit` fetches EPSS live from `api.first.org` into `data/epss_cache.json`. On air-gapped hosts without a warm `epss_cache.json`, `--min-epss > 0.0` filters out uncached CVEs because `epss_score` is `None`.
- **`is_cisa_kev` propagation gap in bare CLI audits:** `pipeline.py` stamps `is_cisa_kev` into `vulnerabilities.json.gz`, and `SarifReporter` promotes those findings to `level="error"`. However, in both `1.8.33` and `1.8.34`, `VulnerabilityMatcher._evaluate_vulnerability` does not auto-copy `is_cisa_kev` onto `AuditFinding`, so SIEM consumers should cross-join `vulnerabilities.json.gz`.
- **Snapshot `MAL-*` vs. quarantine list scope:** Two `MAL-*` advisories sit in `data/vulnerabilities/` (`MAL-2026-5477` and `MAL-2025-42116`), whereas `data/quarantined_malicious_servers.json` tracks only `MAL-2026-5477` because it matched the discovered server catalog during pipeline sync while `MAL-2025-42116` entered via OSV advisory ingestion.
- **GHSA-only advisories and floating specs:** Advisories without `CVE-*` aliases receive no EPSS score and fall back to `float(cvss_score)`. Unpinned specs (`npx -y pkg` without `@version`) match all ranges conservatively as unconfirmed warnings.
- **Secret hygiene in `.bak` quarantine backups:** `fix --write` preserves the pre-patch file in a timestamped `.bak` copy. If client configs hold plaintext `GITHUB_TOKEN` or `AWS_*` keys, restrict backup file permissions or purge backups after verification.

---

### Source Code & Reproducible Demo

* **Composite scorer & threat-intel feeds (`mcp-vulnerabilities`):** [src/mcp_vulnerabilities/scoring.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/scoring.py), [src/mcp_vulnerabilities/pipeline.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/pipeline.py), [src/mcp_vulnerabilities/threat_intel/cisa_kev.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/threat_intel/cisa_kev.py), [src/mcp_vulnerabilities/threat_intel/epss.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/threat_intel/epss.py), and [src/mcp_vulnerabilities/threat_intel/openssf_malicious.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/threat_intel/openssf_malicious.py)
* **Advisory & threat-intel snapshots (`mcp-vulnerabilities`):** [vulnerabilities.json.gz](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/vulnerabilities.json.gz), [data/cisa_kev.json](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/data/cisa_kev.json), [data/epss_cache.json](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/data/epss_cache.json), and [data/quarantined_malicious_servers.json](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/data/quarantined_malicious_servers.json)
* **Standalone triage comparison lab (`security_articles`):** [lab/triage_comparison_demo.py](https://github.com/JMartynov/security_articles/blob/main/mcp-vulnerabilities/42-kev-epss-openssf-composite-risk-scoring/lab/triage_comparison_demo.py)

## 6. What to Do on Monday (SecOps & GRC Runbook)

1. **Step 1 — P6 5-Minute Triage Baseline (Read-Only):** Run two passes on endpoint configs: an unfiltered pass (or Gate 0 check) so exit code `2` pages immediately on any `MAL-*` package, and an exploit-weighted pass (`mcp-vuln audit --all-clients --min-epss 0.10 --format json`) to isolate high-likelihood CVEs across `~/.cursor/mcp.json`, `claude_desktop_config.json`, and `~/.claude.json`.
2. **Step 2 — P6 30-Minute Containment & Quarantine:** Preview changes with `mcp-vuln fix --all-clients --dry-run` before running `--write`. When `MAL-*` entries trigger quarantine (`"disabled": true`, `"_quarantined_reason"`), terminate running MCP subprocesses, rotate local credentials, and scrub plaintext tokens from `.bak` files.
3. **Step 3 — P10 Ongoing Evidence & SLA Loop:** Route `mcp-vuln audit --all-clients --min-epss 0.10 --format sarif` into your SIEM or GitHub Code Scanning, and cross-join `is_cisa_kev` and `due_date` from `vulnerabilities.json.gz`. Archive weekly JSON/SARIF exports alongside `cisa_kev.json` (`2026.12.23`) and `epss_cache.json` timestamps as reproducible proof for BOD 22-01, BOD 26-04, SOC 2, and ISO 42001 audits.

---

*About the tools: I created and actively maintain [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) (an open-source MCP server passport and tool-signature catalog) and [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) (an open-source MCP security scanner and OSV advisory database), which serve to inventory, fingerprint, and audit MCP servers across developer fleets and CI pipelines. You're welcome to have a look at the repositories, try them out, or share feedback if you're building in this space.*

---

## References

1. [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) — `scoring.py`, `threat_intel/{cisa_kev,epss,openssf_malicious}.py`, `audit/fixer.py`, `cli/handlers/audit.py` (`v1.8.33`/`v1.8.34`).
2. [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) & Binding Operational Directives `BOD 22-01` / `BOD 26-04`.
3. [FIRST Exploit Prediction Scoring System (EPSS)](https://www.first.org/epss/) & API (`https://api.first.org/data/v1/epss`).
4. [OpenSSF Malicious Packages Repository](https://github.com/ossf/malicious-packages) & [OSV Schema 1.6.0](https://ossf.github.io/osv-schema/).
5. [OASIS SARIF v2.1.0 Specification](https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.html).
6. [Anchore Grype](https://github.com/anchore/grype), [Aqua Trivy](https://github.com/aquasecurity/trivy), [Snyk Agent Scan](https://github.com/snyk/agent-scan), and [Cisco MCP Scanner](https://github.com/cisco-ai-defense/mcp-scanner).
