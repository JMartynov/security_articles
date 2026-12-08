# Plan — Article #01: Fingerprinting Shadow MCP: How to Audit 14+ AI Agents Across Your Developer Fleet

- **Article ID:** `#01`
- **Directory:** `mcp-fingerprints/01-fingerprinting-shadow-mcp/`
- **Target Audience:** `P5: Endpoint / Corporate IT & Fleet Admin` *(Secondary: `P6: SecOps / SOC & Incident Responder`)* — SecOps, IT admins
- **Target Length:** 1,800 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P5: Endpoint / Corporate IT & Fleet Admin` *(Secondary: `P6: SecOps / SOC & Incident Responder`)*
- **Kind of People & Stack:** IT/MDM admins managing Jamf, Intune, and FleetDM baselines on developer macOS/Linux/Windows laptops, plus the SOC analysts triaging alerts from those hosts. Configs are scattered across Cursor, Claude Desktop, Claude Code, Windsurf, Zed, and other AI clients (14+).
- **Working Scenario:** While rolling out an approved AI IDE baseline, you discover engineers already wired `npx -y` / `uvx` MCP servers into a dozen per-client dotfiles.
- **Active Task / Goal:** Produce a complete, auditable inventory of every MCP server on the fleet this week — and hand SecOps something they can query during an incident.
- **Current Workflow & Day-to-Day Progress:** Configs live at a dozen client-specific paths and are checked by hand, if at all. The per-client path table and inventory workflow in this article replace that ad-hoc crawl with a repeatable sweep.
- **Pain Points & Core Blind Spot:** Shadow MCP — unreviewed third-party code running under the user's account with plaintext PATs (`AWS_*`, `SSH_*`, GitHub tokens) — stays invisible because no tool reads every client's config directory.
- **How This Article Resolves It:** A per-client config-path table, an inventory built with `mcp-fingerprints scan-configs --no-probe-live --scan-global`, and coverage extended via `~/.mcp_fingerprints.toml` (`load_user_config`), directory-wide `scan-configs`, and `--custom-clients`; the fleet-wide report is grounded in the catalog (as of 2026-12-08, 6,666–6,702 passports).
- **Concrete Before → After:**
  - **Before:** Engineers have installed unapproved local MCP servers across 14+ AI clients; there is no inventory, no visibility, and no policy to point at.
  - **After:** One command yields a fleet inventory and report, and MDM policy suggestions are grounded in observed reality instead of assumptions.

---

## 1. Core Idea & Value for Readers

Developers install MCP servers in Cursor, Claude Desktop, Claude Code, Windsurf, Zed, and others, and the configs end up scattered across a dozen dotfiles. Nobody has the full inventory.

## 2. Opening Hook

> "I counted the MCP servers on my own laptop. I'd forgotten about seven of them."

## 3. Section-by-Section Outline

1. Where each client keeps its config (table of paths)
2. why shadow MCP matters (unreviewed code running under your user account)
3. building an inventory
4. turning it into a fleet-wide report (as of 2026-12-08 the catalog holds 6,666–6,702 passports)
5. extending coverage with `~/.mcp_fingerprints.toml` (`load_user_config`), directory-wide `scan-configs`, and `--custom-clients`
6. policy suggestions.

## 4. Soft Tool Tie-In (FIELD + LAB)

- **Format:** `FIELD + LAB`
- **Angle:** Open with the author's own laptop audit, done with `mcp-fingerprints scan-configs --no-probe-live --scan-global`. Show how `~/.mcp_fingerprints.toml` (`load_user_config`), directory scanning, and `--custom-clients` extend coverage to internal clients. Readers get a 2-command lab.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/servers, microsoft/vscode, snyk/agent-scan.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`technical_background.md`](technical_background.md) — Fresh technical dossier from live repositories.
- [`scenario_report.md`](scenario_report.md) — Verified `labrunner` scenario report, commands, and raw outputs.
- [`lab/`](lab/README.md) — Ready-to-run `labrunner` scenario script and full verbatim observed outputs.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Draft article (`Ready`).
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
