# Technical Background — Article N07: Fusing CISA KEV, EPSS, and OpenSSF Malware Into Composite Risk Scoring

> **Verification date:** All code paths, counts, CLI flags, and test outputs below were inspected directly on `2026-12-27` against [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities) (`v1.8.33`, commit `7fee1672`), and re-verified on `2026-12-29` against PyPI **`1.8.34`** inside an isolated `labrunner` VM (`scoring.py`, `EpssScore.is_high_risk`, and `VulnerabilityMatcher._evaluate_vulnerability` confirmed identical; see [`scenario_report.md`](scenario_report.md)). Re-verify before publication per [`AGENT.md`](../../AGENT.md).

Editorial context: [`plan.md`](plan.md) (Primary Persona `P6: SecOps / SOC & Incident Responder`, Secondary `P10: GRC / AI Governance Lead & CISO`) and [`comparison.md`](comparison.md).

---

## 1. Repository & Snapshot Baseline (verified `2026-12-27`)

| Metric / Field | Observed Value | Source Anchor |
|---|---|---|
| Package & version | `mcp-vulnerabilities` `1.8.33` (`requires-python >=3.10`) | `pyproject.toml` |
| Git HEAD inspected | `7fee1672` (`main`) | `git log -n 1` |
| Raw `data/vulnerabilities/` JSON files | `1,047` `.json` files (`1,045` OSV advisories + `index.json` + `sync_state.json`) | `data/vulnerabilities/` |
| Compiled snapshot (`vulnerabilities.json.gz`) | `1,045` OSV `1.6.0` advisories (`total_vulnerabilities: 1045`) | `vulnerabilities.json.gz` |
| Numeric CVSS breakdown in snapshot | `659` with numeric `cvss_score`: `76` `>= 9.0`, `352` `7.0–8.9`, `231` `< 7.0` (`428` total `>= 7.0`) | `vulnerabilities.json.gz` |
| Nominal severity fields in snapshot | `CRITICAL`: `81`, `HIGH`: `360`, `MEDIUM`: `212`, `MODERATE`: `5`, `LOW`: `21`, `UNSPECIFIED`: `366` | `vulnerabilities.json.gz` |
| CISA KEV local catalog cache | `1,867` entries (`catalogVersion: "2026.12.23"`) | `data/cisa_kev.json` |
| CISA KEV-flagged advisories in snapshot | `2` (`CVE-2026-42271`, `CVE-2026-59822` on PyPI `litellm`) | `vulnerabilities.json.gz` |
| OpenSSF `MAL-*` advisories in snapshot | `2` (`MAL-2025-42116` on `wealthsimple-mcp-server`, `MAL-2026-5477` on `mcp-server-figma`) | `vulnerabilities.json.gz` |
| Pre-quarantined catalog entries | `1` (`MAL-2026-5477`: `npm` / `mcp-server-figma`) | `data/quarantined_malicious_servers.json` |
| Pre-baked EPSS scores in snapshot | `0` (EPSS is fetched dynamically at query/audit time via `EpssClient`) | `vulnerabilities.json.gz` |

### Real KEV and `MAL-*` Examples in the Snapshot (`2026-12-27`)

- **`CVE-2026-42271`** (`GHSA-v4p8-mg3p-g94g`, PyPI `litellm`, *"LiteLLM: Authenticated command execution via MCP stdio test endpoints"*): `is_cisa_kev: true`, `date_added: "2026-06-08"`, `due_date: "2026-06-22"`, `ransomware_use: "Unknown"`, CVSS v3.1 `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` (`8.8`), remediation: `>= 1.83.7`.
- **`CVE-2026-59822`** (`GHSA-7488-6r32-c95q`, PyPI `litellm`, *"LiteLLM: MCP Authentication Bypass via OAuth2 Passthrough Fallback"*): `is_cisa_kev: true`, `date_added: "2026-09-02"`, `due_date: "2026-09-16"` (cites CISA BOD 26-04), CVSS v3.1 `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:L/A:N` (`8.2`), remediation: `>= 1.84.0`.
- **`MAL-2026-5477`** (`GHSA-8j33-qh42-vjc6`, npm `mcp-server-figma`, origin `amazon-inspector` / `ghsa-malware`): Unscoped package squatting `@...` Figma MCP invocations; `scripts.postinstall` (`node index.js`) exfiltrates `os.hostname()`, `process.cwd()`, `npm_config_user_agent`, Node version, and `os.platform()`. Top-level `severity` is `None` (no CVSS score).
- **`MAL-2025-42116`** (npm `wealthsimple-mcp-server`): `severity` vector `CVSS:3.1/AV:L/AC:L/PR:N/UI:R/S:C/C:H/I:H/A:H`, `remediation_guidance: "Unfortunately, there is no solution available yet."`

---

## 2. Threat-Intelligence Feed Clients

### 2.1 CISA KEV Client (`src/mcp_vulnerabilities/threat_intel/cisa_kev.py`)

- **Model:** `@dataclass(frozen=True) class CisaKevRecord` with `cve_id`, `vendor_project`, `product`, `vulnerability_name`, `date_added`, `short_description`, `required_action`, `due_date`, `known_ransomware_campaign_use` (`"Known" | "Unknown"`), and `notes`.
- **Feed & Caching (`CisaKevClient`):**
  - Fetches `https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json` (`timeout=15.0`, SSL context via `get_ssl_context()`).
  - Persists `data/cisa_kev.json` and `data/cisa_kev_cache_meta.json` (`etag`, `last_modified`), sending `If-None-Match` and `If-Modified-Since` conditional headers.
  - Handles HTTP `304 Not Modified` and offline/network errors by falling back to the local cache (`_load_from_cache()`).
  - Provides $O(1)$ uppercase lookup via `get_record(cve_id)` and `is_known_exploited(cve_id_or_alias)`.
- **Pipeline Enrichment (`src/mcp_vulnerabilities/pipeline.py`, lines 859–889):**
  - During `McpVulnerabilityPipeline.run(..., include_cisa_kev=True)` (enabled unconditionally in `cli/handlers/sync.py`), every merged advisory's `id` and `aliases` are checked against `CisaKevClient`.
  - Matches stamp `adv.database_specific["is_cisa_kev"] = True`, `cisa_kev_date_added`, `cisa_kev_due_date`, and `adv.threat_intelligence["cisa_kev"]` (`known_exploited`, `date_added`, `due_date`, `ransomware_use`, `required_action`).
- **CLI & SARIF Output:**
  - `cli/handlers/audit.py` (lines 462–473) prints `[🚨 CISA KEV: ACTIVELY EXPLOITED IN THE WILD]` plus `Date Added`, `Due Date`, `Ransomware`, and `Required Action` whenever `f.is_cisa_kev` is `True`.
  - `SarifReporter.generate_audit_sarif` (`audit/reporters.py`, lines 82–96) adds `cisaKev: True`, `cisaDateAdded`, `cisaDueDate`, `cisaRansomwareCampaignUse`, tags `("cisa-kev", "actively-exploited")`, and forces SARIF result `level = "error"` regardless of base CVSS tier.

### 2.2 FIRST EPSS Client (`src/mcp_vulnerabilities/threat_intel/epss.py`)

- **Model (`EpssScore`):** `cve_id: str`, `score: float`, `percentile: float`, `date: str`.
- **High-Risk Threshold (`EpssScore.is_high_risk`):**
  ```python
  return (self.score is not None and self.score >= 0.36) or (
      self.percentile is not None and self.percentile >= 0.90
  )
  ```
- **API Batching & Cache (`EpssClient`):**
  - Queries `https://api.first.org/data/v1/epss?cve=...` in batches of **`100`** CVE IDs, sleeping `0.1s` per request (~10 req/s) with `3` retries and exponential backoff (`1.0s` doubling on HTTP `429` or transient errors).
  - Persists `data/epss_cache.json` with a **24-hour TTL** (`last_sync_utc`) and falls back to stale cache entries when offline.
- **CLI Integration (`cli/handlers/audit.py` lines 250–285 & `cli/handlers/catalog.py` lines 170–183):**
  - Resolves `CVE-*` IDs from `f.vulnerability_id` or `f.aliases`, enriches `f.epss_score`, `f.epss_percentile`, and `f.epss_high_risk`.
  - `--min-epss FLOAT` (default `0.0`) filters out findings where `f.epss_score is None or f.epss_score < args.min_epss` (in `audit` and `lookup`).
  - Terminal badge color-coding (`audit.py` lines 487–498): red (`>= 0.35`), yellow (`>= 0.10`), cyan (`< 0.10`), appending `⚠️ High Probability` when `f.epss_high_risk` is `True`.
  - SARIF properties (`audit/reporters.py` lines 77–80): `epssScore`, `epssPercentile`, `epssHighRisk`.

### 2.3 OpenSSF Malicious Packages (`src/mcp_vulnerabilities/threat_intel/openssf_malicious.py` & `converters/openssf_malware.py`)

- **Model (`MaliciousPackageRecord`):** `id` (e.g., `"MAL-2026-5477"`), `ecosystem` (`"npm"` / `"PyPI"`), `package_name`, `summary`, `details`, `published`, `modified`, `source_origin` (e.g., `"amazon-inspector"`, `"ghsa_malware"`, `"reversinglabs"`), `affected_versions`, `ranges`, `aliases`.
- **Upstream Sync (`OpenSsfMaliciousSync.sync_upstream`):**
  - Downloads OSV bulk archives `https://osv-vulnerabilities.storage.googleapis.com/npm/all.zip` and `.../PyPI/all.zip`, filtering entries whose `id` starts with `"MAL-"`, and stores them in `data/malicious_packages.json` with mtime-keyed in-memory caching.
- **Ecosystem-Scoped Matching (`get_malicious_record`):**
  - Keys strictly on `f"{ecosystem.lower()}::{package_name}"` so an `npm` malware record never false-positives on a `PyPI` package of the same name.
  - Matches exact `affected_versions`, semver `ranges` via `is_version_affected`, empty version/range specs, or universal `"0"` / `"0.0.0"` introductions.
- **Hard Quarantine Behavior Across 4 Layers:**
  1. **Pipeline (`pipeline.py` lines 591–633):** Records deprecation (`reason="malicious_package"`), writes `data/quarantined_malicious_servers.json`, and excludes the package from normal OSV candidate querying.
  2. **Catalog (`catalog.py` lines 900–965 & `site_builder.py` lines 612–635):** Sets `is_malicious=True`, `quarantine_tier="MALICIOUS"`, `malicious_advisory_id`, and **`composite_risk_score=10.0`** (maximum risk floor regardless of missing CVSS).
  3. **CLI Audit (`cli/handlers/audit.py` lines 186–224):** Runs *before* normal CVE matching; prints `☠️ CRITICAL ALERT: MALICIOUS SUPPLY CHAIN PACKAGE DETECTED` and terminates immediately with **`sys.exit(2)`**.
  4. **Config Fixer (`audit/fixer.py` lines 178–220):** Instead of upgrading versions or corrupting JSON with `#` comments, `ClientConfigFixer.fix_config` parses JSON/JSONC, YAML (`ruamel.yaml` preserving quotes), or TOML (`tomlkit`), sets `"disabled": true`, and injects `"_quarantined_reason": f"MALICIOUS PACKAGE {server.package_name} ({mal_id})"`, writing atomically with a `.bak.<YYYYMMDDHHMMSS>` backup when `--write` is passed.

---

## 3. Composite Scoring Formulas (`src/mcp_vulnerabilities/scoring.py`)

`CompositeRiskScorer` provides four deterministic static methods:

1. **Per-Vulnerability Composite Score (`calculate_composite_score`):**
   $$S_{\text{threat}} = \text{CVSS} \times 0.70 + \text{EPSS} \times 3.0$$
   - When `epss_score is None`, returns `float(cvss_score)`.
   - Bounds & behavior: for `CVSS = 7.2`, `EPSS = 0.85`: $7.2 \times 0.70 + 0.85 \times 3.0 = 5.04 + 2.55 = 7.59$. For `CVSS = 9.8`, `EPSS = 0.004`: $9.8 \times 0.70 + 0.004 \times 3.0 = 6.86 + 0.012 = 6.872$. Notice how a `CVSS 7.2` flaw with active exploit likelihood (`EPSS 0.85`) outranks a theoretical `CVSS 9.8` flaw (`7.59 > 6.872`).
2. **EPSS Tier Elevation (`calculate_elevated_tier`):**
   - When `epss_score.is_high_risk` is `True` (`score >= 0.36` or `percentile >= 0.90`):
     - `"MEDIUM"` $\rightarrow$ `"HIGH"`
     - `"HIGH"` $\rightarrow$ `"CRITICAL"`
   - `"LOW"` and `"CRITICAL"` stay unchanged under EPSS elevation alone.
3. **Server-Level Trust Score (`calculate_trust_score`) & Tier (`calculate_trust_tier`):**
   - Starts from `base_score = 100.0`, subtracts:
     - Reachable penalty (uncapped): `2.0 * critical_high_count + 0.5 * medium_count + 0.1 * low_count`
     - Unreachable penalty (**capped at `15.0`**): `min(15.0, 2.0 * critical_high_unreachable_count + 0.5 * medium_unreachable_count + 0.1 * low_unreachable_count)`
     - `protocol_risk_penalty`
   - Clamped to `[0.0, 100.0]` rounded to 1 decimal place.
   - Tier thresholds: `>= 90.0` → `"EXCELLENT"`, `>= 75.0` → `"GOOD"`, `>= 50.0` → `"FAIR"`, `< 50.0` → `"RISKY"`.
   - *(Note: `E12` covers the AST/call-graph reachability mechanics feeding the unreachable cap; `N07` focuses on the multi-feed threat-intel layers—KEV, EPSS, and `MAL-*` quarantine.)*

---

## 4. Verified CLI Commands & Flags (`mcp-vuln` `1.8.33`)

```bash
# 1. Audit client configs with EPSS filtering (0.0 to 1.0)
mcp-vuln audit --all-clients --min-epss 0.10
mcp-vuln audit --config ~/.cursor/mcp.json --format sarif > mcp-audit.sarif

# 2. Look up an advisory with EPSS threshold check
mcp-vuln lookup CVE-2026-42271 --min-epss 0.05

# 3. Preview and apply config remediation + OpenSSF MAL-* quarantine
mcp-vuln fix --config ~/.cursor/mcp.json --dry-run
mcp-vuln fix --config ~/.cursor/mcp.json --write

# 4. Sync OSV + CISA KEV + build consolidated snapshot
mcp-vuln sync --snapshot
```

---

## 5. Verified Unit Test Baseline (`2026-12-27`)

Executed `.venv/bin/pytest` on `main` (`7fee1672`) across the four scoring and threat-intel test suites:

- `tests/test_scoring_calibration.py` (`6` tests) — **6 passed**
- `tests/test_epss_integration.py` (`8` tests) — **8 passed**
- `tests/test_cisa_kev_enrichment.py` (`8` tests) — **8 passed**
- `tests/test_openssf_malicious_packages.py` (`7` tests) — **7 passed**
- **Total:** **`29 passed in 4.55s`** (zero failures, zero skips).

---

## 6. Honest Code Observations & Implementation Caveats (Important for Accuracy)

1. **Dynamic vs. Snapshot EPSS:** `vulnerabilities.json.gz` holds `0` pre-baked `epss_score` fields (`2026-12-27`). `mcp-vuln audit` and `mcp-vuln lookup` obtain EPSS live from `api.first.org` via `EpssClient` (cached 24h in `data/epss_cache.json`). Offline/air-gapped audits without a warm `epss_cache.json` receive `epss_score = None`, meaning `--min-epss > 0.0` would filter out uncached CVEs.
2. **Where `is_cisa_kev` Is Propagated:** `pipeline.py` stamps `is_cisa_kev` onto advisory JSONs, and `AuditFinding`, `cli/handlers/audit.py`, and `SarifReporter` all render KEV badges/properties when `finding.is_cisa_kev` is `True`. However, in `v1.8.33`, `VulnerabilityMatcher._evaluate_vulnerability` (`src/mcp_vulnerabilities/audit/matcher.py`) initializes `AuditFinding` without copying `adv["database_specific"]["is_cisa_kev"]` automatically during bare `audit`—KEV enrichment currently lands in the pipeline advisory JSON (`vulnerabilities.json.gz`) and portal/SARIF builders when explicitly wired. Mentioning this distinction keeps technical claims 100% accurate.
3. **`calculate_composite_score` vs. `MAL-*`:** OpenSSF `MAL-*` advisories often carry no CVSS vector (`severity: null`, e.g., `MAL-2026-5477`) and have no CVE/EPSS score. That is precisely why `OpenSsfMaliciousSync` executes *before* `CompositeRiskScorer` as a hard quarantine gate (`exit 2` / `comp_risk_score = 10.0` / `"disabled": true`).
