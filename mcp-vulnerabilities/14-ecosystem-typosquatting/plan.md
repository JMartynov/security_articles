# Plan — Article #14: Ecosystem Typosquatting in MCP Registries: Lessons from 5,000+ Cataloged Servers

- **Article ID:** `#14`
- **Directory:** `mcp-vulnerabilities/14-ecosystem-typosquatting/`
- **Target Audience:** `P2: Product / Feature Developer` (Primary), `P5: Endpoint / Corporate IT & Fleet Admin` (Secondary)
- **Target Length:** 1,800 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P2: Product / Feature Developer` *(Secondary: `P5: Endpoint / Corporate IT & Fleet Admin`)*
- **Kind of People & Stack:** Full-stack developers wiring `npx -y` / `uvx` stdio servers into Cursor and Claude Desktop from README snippets, plus the Jamf/Intune admins who turn those servers into an approved allowlist. Configs live in `.cursor/mcp.json` and `claude_desktop_config.json`.
- **Working Scenario:** A developer installs `mcp-server-postgress`, one keystroke off the canonical package. It is a different owner's code, and it runs locally with the developer's shell environment.
- **Active Task / Goal:** Ship the sprint's feature with real MCP packages, and give IT a pinned list of approved install targets that stays enforceable.
- **Current Workflow & Day-to-Day Progress:** Packages are picked by search rank and README copy-paste; the fleet admin keeps an allowlist in a wiki and refreshes it only when someone asks.
- **Pain Points & Core Blind Spot:** Edit-distance, homoglyph, and scope-confusion names plus AI-hallucinated package names route developers to attacker-controlled servers. Nobody enumerates collisions, so the first signal is an infected workstation.
- **How This Article Resolves It:** Collision-detection methods and catalog evidence, plus a `mcp-vuln audit-typosquat --config …` lab that checks the servers actually present in a developer's config. Flagged entries carry OpenSSF quarantine output (`"disabled": true` + `"_quarantined_reason"` in `audit/fixer.py`) that IT can pin as a deny entry.
- **Concrete Before → After:**
  - **Before:** Typo installs land on developer laptops and IT hears about them from a helpdesk ticket weeks later.
  - **After:** A repeatable collision scan across npm/PyPI/crates surfaces lookalikes, and a quarantine artifact documents each flagged entry for the fleet allowlist.

---

## 1. Core Idea & Value for Readers

Lookalike package names across npm, PyPI, and crates, plus AI-hallucinated package names.

## 2. Opening Hook

> "My editor autocompleted `npx -y mcp-server-postgress`. The real package has one less `s`, and the wrong one runs with my AWS keys."

**Then the fleet view:** the admin's allowlist said `mcp-server-postgres`. Nobody checked the spelling.

## 3. Section-by-Section Outline

1. Methods (edit distance, homoglyphs, scope confusion)
2. findings from the catalog data (`6,860` catalog entries in `docs/data/mcp_catalog_index.json`; `6,381` in `data/mcp_servers.json`; `973` OSV 1.6 advisories — as of `2026-12-08`)
3. slopsquatting via hallucinated names
4. defenses, including OpenSSF malware quarantine via `"disabled": true` + `"_quarantined_reason"` in `audit/fixer.py`.

## 4. Soft Tool Tie-In (DATA + LAB)

- **Format:** `DATA + LAB`
- **Angle:** Name-collision data from the mcp-fingerprints catalog (`6,860` entries, as of `2026-12-08`); `mcp-vuln audit-typosquat --config .cursor/mcp.json` as the reader lab, with OpenSSF quarantine output surfaced from `audit/fixer.py` for the IT allowlist.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/registry, modelcontextprotocol/servers.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
