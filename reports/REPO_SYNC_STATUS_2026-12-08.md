# Repository Sync Status Report (as of 2026-12-08)

This report records the updated state of the two promoted repositories — [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) and [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities) — compared against the `2026-11-07` baseline used when the 32 article plans were originally created.

---

## 1. `JMartynov/mcp-fingerprints` (`v1.3.7` → `v1.4.32`)

- **Latest Tag / Commit:** `v1.4.32` (`cf750065`, `2026-12-07`)
- **Updated Metrics (as of 2026-12-08):**
  - **Passport JSON files (`data/fingerprints/`):** `6,702` (`6,666` in compiled `passports.json.gz`; `6,701` reported in `web/updates/v1.4.32.md`)
  - **Servers with tools:** `4,386` (`69,256` unique tool names; `109,845` total tool signature entries across versions)
  - **Test suite:** `613` collected (`600 passed, 1 skipped` offline; `12` integration tests)
- **Major New Features & Changes:**
  1. **MCP 2.0 (`2026-07-28` / `server/discover`) Protocol Negotiation (`84cd4512`, `1c3045ed`):**
     - `protocol_validator.py`, `detector.py`, `prober.py`, `runtime_sandbox.py`, and `cli.py` (`validate-protocol`) now send `server/discover` (`2026-07-28`) first and fall back automatically to `2025-11-25` and legacy `2024-11-05` on `-32601` / `-32602` errors.
     - `ProbeReport.protocol_version` and `detect` output include the negotiated protocol version.
  2. **Modularized `ast_parser/` Package (`a3e56e07`):**
     - Expanded from a single file into language modules covering **9+ languages/frameworks**: Python, TypeScript/JS, Go, Rust, JVM, .NET, **PHP, Ruby, and Swift**.
  3. **Provenance & PURL Modeling (`7e6257b1`):**
     - `models.py` adds `SIGSTORE_PROVENANCE_KEYS`, `normalize_purl()`, `VersionEntry`, and optional `commit_sha` / `sigstore` fields on `VersionFingerprint` and `ServerPackageSpec`.
  4. **User Config & $O(1)$ Fast Index (`4811c723`):**
     - `~/.mcp_fingerprints.toml` support (`load_user_config()`), `FingerprintFastIndex.lookup(server_id)` (by name, normalized name, PURL, alias, or hash).
  5. **CLI & Demo Enhancements:**
     - `detect --format {json,text}`, `export-config --server-id`, `validate --force`, `scan-configs` directory + `--custom-clients` support, and `demo.sh` interactive sandboxed demo.
     - `web/catalog.json` slimmed to stay under 50 MB (`scripts/generate_web_catalog.py`).

---

## 2. `JMartynov/mcp-vulnerabilities` (`v1.7.2` → `v1.7.75`)

- **Latest Tag / Commit:** `v1.7.75` (`9f7efdc9`, `2026-12-08`)
- **Updated Metrics (as of 2026-12-08):**
  - **OSV 1.6 Advisories (`vulnerabilities.json.gz` / `docs/data/analytics.json`):** `973` (`975` JSON files in `data/vulnerabilities/`)
  - **Server Catalog:** `6,381` in `data/mcp_servers.json` (`6,860` in `docs/data/mcp_catalog_index.json`), `6,666` bundled passports (`data/passports.json.gz`)
  - **Test suite:** `715` test functions across `154` test files
- **Major New Features & Changes:**
  1. **MCP 2.0 (`2026-07-28` / `server/discover`) Protocol Negotiation (`a72afa6`, `c083e20`):**
     - `probe/client.py`, `probe/network_scanner.py`, and `fingerprints/resolver.py` now send `MCP-Protocol-Version: 2026-07-28` / `server/discover` first and fall back to `initialize` (`2024-11-05`) on `-32601` / `-32602`.
  2. **Proxy Sandboxing & Canary Secret Detection (`8cbe9c1`):**
     - `mcp-vuln proxy` gained `--sandbox {docker,subprocess,none}` and `--canary-detection` in `proxy/interceptor.py`.
  3. **Local Passport Builder & Reachability Scoring (`b25f941`):**
     - `PassportBuilder.build_from_source` (`passport/builder.py`) + `CompositeRiskScorer.calculate_trust_score` (`scoring.py`) weighting unreachable vulnerabilities separately.
  4. **CLI Package Decomposition (`1d99374`):**
     - Replaced monolithic `cli.py` with `cli/parser.py` + `cli/handlers/{audit,catalog,daemon,misc,probe,proxy,sync}.py`.
  5. **Attestation, Provenance & Quarantine Hardening (`2a567e6`, `a944efc`):**
     - `provenance.py` cross-reference (`aliases`/`related`) validation and sync delta formatters.
     - `attestation/verifier.py`: optional `sigstore` with deterministic `"sha256-manifest"` fallback.
     - `audit/fixer.py`: OpenSSF malware quarantine via `"disabled": true` + `"_quarantined_reason"`.
     - `discover --prune --prune-archived --prune-deleted --offline-backoff` (`effd61f`).

---

## 3. Impact on `security_articles`

- **Protocol Negotiation Gap Closed:** In `comparison.md` for **#04** and **#30**, both `mcp-fingerprints` and `mcp-vulnerabilities` flip from `⚠️ ➖` to `✅` for `2026-07-28 protocol (server/discover)`.
- **Date & Count Refresh:** All 32 `article.md` and `comparison.md` files updated to `2026-12-08` with current counts (`6,666`–`6,702` passports, `973` OSV advisories, `6,860` cataloged servers).
- **Content Enrichments:** Updated `plan.md` and `article.md` across articles `#01`, `#04`, `#05`, `#06`, `#09`, `#10`, `#12`, `#14`, `#15`, `#20`, `#21`, `#22`, `#24`, `#26`, `#28`, `#30`, `#32` to incorporate the new capabilities.
