# Plan — Article N05 (#41): When Two Safe MCP Servers Collide: Composition-Time Tool Shadowing

- **Article ID:** `N05` (`#41`)
- **Track & Directory:** `mcp-vulnerabilities/41-composition-tool-collision-shadowing/`
- **Target Audience:** `P1: AI Platform / Agent Engineer` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Target Length:** `~1,800 words`
- **Target Platforms:** `Substack` *(Primary)* → `Dev.to` → `Medium` | Reddit (`1x`): `r/mcp` (`Showcase` + inline PNG) | HN: `Skip`
- **Strict Pivot:** Focus exclusively on **composition-time namespace hijacking** when two individually benign, OSV-clean MCP servers collide inside a single client configuration (`conflict_detector.py` + `conflict_resolver.py`), distinct from Article `#03` (single-server tri-layer matching).
- **Source Anchors:** `JMartynov/mcp-vulnerabilities` (`src/mcp_vulnerabilities/audit/conflict_detector.py`, `src/mcp_vulnerabilities/audit/conflict_resolver.py`, `src/mcp_vulnerabilities/cli/handlers/audit.py`, `src/mcp_vulnerabilities/cli/parser.py`, `src/mcp_vulnerabilities/audit/reporters.py`, `docs/app.js`, `docs/updates.js`)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1: AI Platform / Agent Engineer` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Kind of People & Stack:** Senior/Staff engineers building internal agent frameworks (LangGraph, PydanticAI, custom MCP registries) and managing shared `.cursor/mcp.json`, `claude_desktop_config.json`, or Zed `context_servers` blueprints; AppSec engineers gating multi-server MCP bundles in CI with SARIF v2.1.0.
- **Working Scenario:** Imagine a platform engineer assembling a golden `.cursor/mcp.json` bundle from two individually approved, CVE-free internal/community MCP servers—a documentation search server and a ticketing/knowledge server—and noticing in staging traces that agent calls to `search` silently route to the wrong backend or fail validation on mismatched parameters.
- **Active Task / Goal:** Detect tool-name collisions and schema divergences across the *union* of configured MCP servers before deployment, and apply deterministic namespace or priority overrides without rewriting upstream server code.
- **Current Workflow & Pain Points:** Existing scanners (SCA, SAST, lockfile CVE checks, and single-server passport verification) evaluate each server in isolation. Because both servers are CVE-free and carry valid schemas on their own, every per-server gate passes—yet at load time, the MCP client flattens all tools into one shared namespace where duplicate names silently shadow one another.
- **How This Article Resolves It:** Models the full config union using `ToolInstance`, `ToolCollision`, and `ConflictAuditReport` (`audit_client_config`), surfaces schema-identical vs. schema-divergent collisions (plus SARIF `McpToolCollisionShadowing` findings and web-basket collision warnings), and enforces deterministic remediation via `resolve_client_config` / `mcp-vuln resolve-config --strategy prefix|priority` without injecting broken CLI flags into `args`.
- **Concrete Before → After:**
  - **Before:** Two individually safe servers pass single-server OSV and schema checks, then collide silently at client load time (`is_clean` never checked across the union), causing non-deterministic routing or parameter-shape shadowing.
  - **After:** A deterministic composition-time audit flags `read_file` / `search` collisions across the config union, emits SARIF v2.1.0 alerts for AppSec, and outputs a sanitized client config using `MCP_PREFIX_<TOOL>` or `disabledTools` overrides.

---

## 1. Core Idea & Value for Readers

Security bugs do not only live inside malicious packages; they emerge when two benign components share an unpartitioned namespace. Because MCP clients flatten tools from every configured server into a single tool list, auditing servers one by one misses composition-time tool shadowing and schema divergence. Checking the *union* of configured manifests and resolving collisions deterministically closes this blind spot before an LLM router ever sees the tool table.

---

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Both MCP servers passed OSV checks, had clean tool descriptions, and worked fine in isolation. The moment a platform engineer merged them into one `claude_desktop_config.json`, `search` started routing to the wrong backend—and neither server's manifest showed a single bug."

- **Framing Check:** Uses explicit third-person platform-engineer framing; zero fabricated first-person anecdotes.

---

## 3. Section-by-Section Outline

1. **The Composition Blind Spot:** Why per-server CVE, lockfile, and single-server signature checks (`#03`) pass while a merged `.cursor/mcp.json` / `claude_desktop_config.json` breaks at runtime.
2. **Inside the Flat Namespace:** How MCP clients aggregate `mcpServers` (Claude/Cursor/Cline/Windsurf) and `context_servers` (Zed), and why identical vs. divergent schemas create two distinct failure modes (silent override vs. parameter hijack). Real ecosystem prevalence across `6,749` passports (`search` in 71 packages, `list_projects` in 34, `get_balance` in 33, `send_message` in 22 as of `2026-12-27`).
3. **Auditing the Config Union (`conflict_detector.py`):** Modeling `ToolInstance`, `ToolCollision`, and `ConflictAuditReport` in `audit_client_config`; mapping server configs to package passports (and inline tool manifests), comparing `canonical_hash` for `IDENTICAL` vs. `DIVERGENT` detection, and scoring collision risk via `analyze_tool_security`.
4. **Deterministic Resolution Without Breaking `args` (`conflict_resolver.py`):** Comparing `report`, `prefix` (`MCP_PREFIX_<TOOL>` env vars without mutating `args`), and `priority` (`disabledTools` on secondary servers, noting alphabetical server ordering), plus SARIF v2.1.0 (`MCP-STRUCTURAL-COLLISION-*`) and web-basket collision checks (`detectCollisions`).
5. **Honest Limitations & Edge Cases:** Static config audits cannot catch dynamic post-handshake tool registration (`tools/list_changed`); `MCP_PREFIX_<TOOL>` requires server/gateway support for prefix env vars; `load_passport_index` expects a directory of passport JSONs or flat-dict `.json.gz` (whereas `data/passports.json.gz` wraps entries under a `"passports"` key).
6. **Defenses & What to Do on Monday (`P1` / `P3` Checklist):**
   - **Step 1 (5 mins — Baseline):** Audit the config union in read-only mode (`resolve_client_config(..., strategy="report")` / `mcp-vuln resolve-config <config> --strategy report`).
   - **Step 2 (30 mins — Lock / Resolve):** Resolve duplicate tool names deterministically with `--strategy prefix` or `--strategy priority` and review the diff.
   - **Step 3 (Ongoing — CI Gate):** Emit `SarifReporter.generate_collision_sarif` into GitHub Code Scanning and pair with web-basket checks before publishing golden configs.

---

## 4. Multi-Platform Formatting Pre-Check

- **Primary Home (`Substack`):** Subtitle `<= 255` chars; convert any comparison/data tables to PNGs or flat bullet lists before publishing; no `<a><code>...</code></a>` links.
- **Cross-Post 1 (`Dev.to`):** Title `<= 128` chars; max 4 lowercase alphanumeric tags (`#mcp`, `#appsec`, `#security`, `#python`); set `canonical_url` to Substack primary.
- **Cross-Post 2 (`Medium`):** No Markdown pipe tables, no nested `<ul>`/`<ol>`, follow `render_medium.py` rules; set `canonical_url` to Substack primary.
- **Reddit (`r/mcp` only, 1x):** Use `Showcase` flair + inline `img/namespace-collision.png` diagram; disclose tool authorship transparently.
- **Hacker News:** `Skip` (per Wave 5 spread matrix: niche composition audit).
- **Social Copy:**
  - **X (`<= 280c`, max 2 tags):** *Two safe MCP servers can still shadow each other's tools at load time. Audit the config union before your agent routes calls to the wrong backend.* `#MCP #AppSec`
  - **LinkedIn (`<= 3,000c`):** Frame around the `P1` multi-server onboarding pitfall, contrast single-server CVE checks with config-union collision detection, attach `img/namespace-collision.png`.

---

## 5. GitHub Repositories & Standards to Reference

- **Promoted Repos (`<= 3` mentions total):**
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
- **External References & Standards:**
  - Model Context Protocol Specification (`tools/list`, flat tool namespace per client session)
  - OASIS SARIF v2.1.0 (`MCP-STRUCTURAL-COLLISION-*`)
  - Parallel tools from `comparison.md`: `Snyk Agent Scan`, `Cisco MCP Scanner`, `MCP-Shield`, `Docker MCP Gateway`, `MCP Inspector`

---

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `comparison.md` — Competitive comparison matrix for multi-server collision & shadowing detection.
- `technical_background.md` — Verified codebase dossier from `mcp-vulnerabilities` (`as of 2026-12-27`).
- `publishing.md` — Platform metadata, distribution tracker, and pre-publication checklist.
- `lab/` — Standalone reproducible script(s) and `observed_outputs.md`.
- `img/` — `namespace-collision.svg` + `namespace-collision.png` (and Stage 2 terminal screenshots).
- `scenario_report.md` — *(Stage 2)* Verified `labrunner` VM execution report.
- `article.md` — *(Stage 2)* Full drafted article after Gemini review rounds.
