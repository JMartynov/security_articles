# Plan — Article #19: Lossless Configuration Injection: Hardening JSONC Agent Configs Against Malicious Overwrites

- **Article ID:** `#19`
- **Directory:** `mcp-vulnerabilities/19-lossless-configuration-injection/`
- **Target Audience:** `P5: Endpoint / Corporate IT & Fleet Admin` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Target Length:** 1,200 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P5: Endpoint / Corporate IT & Fleet Admin` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Kind of People & Stack:** IT/MDM admins (Jamf, Intune, FleetDM) pushing `claude_desktop_config.json` / `.cursor/mcp.json` baselines to managed Macs and Linux laptops, plus the internal CLI builders who write the patch script that lands those baselines. Fleet fixtures are JSONC with `// comments`, trailing commas, and pinned `env` keys.
- **Working Scenario:** An admin's MDM baseline carries `// DO NOT REMOVE: env allowlist` and inline version pins. A patch tool round-trips the file through `json.dump`; the comment and the pins vanish, and the workstation is silently back on the permissive default.
- **Active Task / Goal:** Push the next config baseline that adds one key to `mcp.json` while leaving every comment, pin, key order, and `env` restriction byte-identical across the fleet.
- **Current Workflow & Day-to-Day Progress:** Baselines are hand-edited and re-uploaded to MDM; the diff is reviewed by eye; there is no round-trip test, so regressions surface as helpdesk tickets from individual laptops.
- **Pain Points & Core Blind Spot:** "It parsed fine" is mistaken for "it's unchanged." Comments, inline pins, and `env` allowlists are not data to `json` — they vanish silently, which quietly undoes the hardening IT pushed.
- **How This Article Resolves It:** Teaches node-preserving JSONC patching (comment/trailing-comma aware parse, minimal targeted edit, verbatim re-emit) and shows the before/after diff, with `mcp-fingerprints export-config` presented as one lossless patcher that keeps comments and pins intact.
- **Concrete Before → After:**
  - **Before:** The patch script rewrites the baseline via `json.dump`; ~2 tickets a month about a dropped `env` allowlist; every config diff is unreviewable noise.
  - **After:** The patch diff shows exactly one added key, comment and pins intact; a CI fixture test asserts zero unrelated diff, and the dropped-allowlist ticket class disappears.

---

## 1. Core Idea & Value for Readers

Configs are part of the security boundary. Tools that rewrite them can quietly delete comments, pins, or `env` restrictions.

## 2. Opening Hook

> "An 'installer' rewrote my `mcp.json`. My `// DO NOT REMOVE: env allowlist` comment vanished, and the allowlist went with it."

## 3. Section-by-Section Outline

1. Why JSONC matters
2. risks of round-tripping through `json.dump`
3. patching that preserves comments and formatting
4. protecting configs (git-tracked, read-only, diff alerts).

## 4. Soft Tool Tie-In (SNIPPET)

- **Format:** `SNIPPET`
- **Angle:** `mcp-fingerprints export-config` as the example of a lossless patcher.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - microsoft/vscode (JSONC conventions).

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
