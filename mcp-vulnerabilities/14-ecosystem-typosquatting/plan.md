# Plan — Article #14: Ecosystem Typosquatting in MCP Registries: Lessons from 5,000+ Cataloged Servers

- **Article ID:** `#14`
- **Directory:** `mcp-vulnerabilities/14-ecosystem-typosquatting/`
- **Target Audience:** `P8: Open-Source MCP Server Maintainer` (Primary), `P3: Application Security (AppSec) Engineer` (Secondary)
- **Target Length:** 1,800 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P8: Open-Source MCP Server Maintainer` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Kind of People & Stack:** OSS maintainer publishing `mcp-server-*` packages on npm/PyPI/crates.io, juggling releases, README install snippets, and enterprise security-review questionnaires from adopting teams.
- **Working Scenario:** An enterprise user asks whether `mcp-server-postgress` is legit; it is not the maintainer's package, but the name is close enough that an LLM or a hurried developer installs it.
- **Active Task / Goal:** Ship the next release and give adopting teams evidence that the canonical package is the real one, without slowing their review.
- **Current Workflow & Day-to-Day Progress:** Manual issue triage and "please use the official name" replies; no systematic enumeration of lookalikes across registries.
- **Pain Points & Core Blind Spot:** Edit-distance, homoglyph, and scope-confusion names plus AI-hallucinated package names divert users to attacker-controlled servers, and the maintainer has no fast way to find them.
- **How This Article Resolves It:** Collision-detection methods and catalog evidence, plus `mcp-vuln audit-typosquat --config …` as a maintainer lab, with OpenSSF quarantine output (`"disabled": true` + `"_quarantined_reason"` in `audit/fixer.py`) for flagged entries.
- **Concrete Before → After:**
  - **Before:** Typo installs reach users; the maintainer hears about them from bug reports weeks later.
  - **After:** A repeatable collision scan across npm/PyPI/crates surfaces lookalikes, and a quarantine artifact documents each flagged entry for reviewers.

---

## 1. Core Idea & Value for Readers

Lookalike package names across npm, PyPI, and crates, plus AI-hallucinated package names.

## 2. Opening Hook

> "An LLM suggested installing `mcp-server-postgress`. Does that package exist, and who owns it?"

## 3. Section-by-Section Outline

1. Methods (edit distance, homoglyphs, scope confusion)
2. findings from the catalog data (`6,860` catalog entries in `docs/data/mcp_catalog_index.json`; `6,381` in `data/mcp_servers.json`; `973` OSV 1.6 advisories — as of `2026-12-08`)
3. slopsquatting via hallucinated names
4. defenses, including OpenSSF malware quarantine via `"disabled": true` + `"_quarantined_reason"` in `audit/fixer.py`.

## 4. Soft Tool Tie-In (DATA + LAB)

- **Format:** `DATA + LAB`
- **Angle:** Name-collision data from the mcp-fingerprints catalog (`6,860` entries, as of `2026-12-08`); `mcp-vuln audit-typosquat --config …` as the reader lab, with OpenSSF quarantine output surfaced from `audit/fixer.py`.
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
