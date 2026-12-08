# Plan — Article #09: Autonomous Tool Passport Generation for Internal Enterprise Microservices

- **Article ID:** `#09`
- **Directory:** `mcp-fingerprints/09-autonomous-passport-generation/`
- **Target Audience:** `P1: AI Platform / Agent Engineer` (Secondary: `P8: Open-Source MCP Server Maintainer`)
- **Target Length:** 1,400 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1: AI Platform / Agent Engineer` *(Secondary: `P8: Open-Source MCP Server Maintainer`)*
- **Kind of People & Stack:** Staff engineer owning the internal agent platform (LangGraph/PydanticAI, custom MCP client + private registry), a `passports/` directory in the platform repo, `~/.mcp_fingerprints.toml` on the build runner, and 12–40 internal MCP microservices written in Python/TypeScript that will never appear in a public catalog.
- **Working Scenario:** A new internal MCP server (`billing-ops-mcp`) ships to staging, and the platform team needs a pinned passport before agents are allowed to load it — but there is no upstream entry to copy a hash from.
- **Active Task / Goal:** Produce owned, versioned passports for every internal MCP server this sprint and wire them into the agent loader as a pinning baseline.
- **Current Workflow & Day-to-Day Progress:** Someone hand-copies the README tool list into a spreadsheet, pastes a schema snippet into a wiki page, and asks the server owner to "ping us when the tools change." Progress is real but the artifact rots the moment the server redeploys.
- **Pain Points & Core Blind Spot:** There is no machine-generated baseline, so schema drift, renamed tools, and new destructive operations land silently; onboarding is blocked on manual review and every incident starts with "which version did the agent actually load?"
- **How This Article Resolves It:** Builds the passport from the live server with `scan-configs --auto --auto-passport` and `generate_auto_passport()` in `mcp-fingerprints`, and from source with `PassportBuilder.build_from_source` in `mcp-vulnerabilities`, then commits the results to git as an internal catalog with ownership metadata and drift diffs.
- **Concrete Before → After:**
  - **Before:** 2–3 hours of manual spreadsheet work per internal server, stale within a week, no diffable baseline.
  - **After:** One command per server generates a committed passport, and a `--fail-on-drift` check turns any post-deploy schema change into a reviewable PR.

---

## 1. Core Idea & Value for Readers

Your internal MCP servers will never appear in a public catalog. Write passports for them yourself.

## 2. Opening Hook

> "Public registries know about public servers. Who's keeping track of yours?"

## 3. Section-by-Section Outline

1. What a passport contains
2. generating one from a live probe
3. storing passports in git as an internal catalog
4. baselining and drift
5. ownership metadata.

## 4. Soft Tool Tie-In (LAB)

- **Format:** `LAB`
- **Angle:** `scan-configs --auto --auto-passport` and `generate_auto_passport()` for `mcp-fingerprints`; `PassportBuilder.build_from_source` for `mcp-vulnerabilities`.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/registry (the public counterpart).

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
