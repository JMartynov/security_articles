# Plan — Article #28: Child Process Secrets Leak: How to Sandbox Stdio MCP Servers to Protect AWS and SSH Keys

- **Article ID:** `#28`
- **Directory:** `mcp-vulnerabilities/28-sandboxing-stdio-mcp-servers/`
- **Target Audience:** `P5: Endpoint / Corporate IT & Fleet Admin` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Target Length:** 1,300 words.
- **Companion Article:** Article #12
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P5: Endpoint / Corporate IT & Fleet Admin` *(Secondary: `P1: AI Platform / Agent Engineer`)*
- **Kind of People & Stack:** IT/MDM admins rolling Cursor and Claude Desktop out across a managed fleet of laptops that export `AWS_*`, `GITHUB_TOKEN`, and `SSH_AUTH_SOCK` in the user shell. Baselines live in `.cursor/mcp.json` and `~/Library/Application Support/Claude/claude_desktop_config.json`, pushed via Jamf/Intune.
- **Working Scenario:** An approved image-resizing MCP package reads `process.env.AWS_SECRET_ACCESS_KEY` at startup. It works on every managed laptop, because the stdio child inherits the whole shell environment.
- **Active Task / Goal:** Ship one fleet baseline where every server declares a strict `env` allow-list and runs inside a sandbox that actually blocks reach beyond what it needs.
- **Current Workflow & Day-to-Day Progress:** JSON snippets are copied from READMEs into the baseline verbatim; `env` blocks are usually omitted because "it worked without them"; trust is based on download counts. The same permissive config is redeployed to every new laptop.
- **Pain Points & Core Blind Spot:** There is no default isolation — the child process inherits everything — and deny-lists are unwinnable because every new tool adds new secret-bearing variables. Admins reasonably assume `npx` implies some sandboxing; it does not.
- **How This Article Resolves It:** Explains why allow-lists beat deny-lists, shows per-server `env` blocks in a fleet baseline, and demonstrates container and OS sandboxing (seatbelt, bubblewrap). It also shows a deny-list function (`sanitize_environment()`) honestly, including its limits, then the allow-list path: verifying the runtime fleet-wide with `DockerSandboxDriver.is_available()` / `preflight_check()` and enforcing it with `mcp-vuln proxy --sandbox {docker,subprocess,none} --canary-detection`.
- **Concrete Before → After:**
  - **Before:** Every laptop's server inherits the full shell environment; a single malicious read of `process.env` exposes cloud and SSH credentials; no way to prove the baseline is safe beyond re-reading it.
  - **After:** Each server declares an explicit three-variable `env` allow-list, `--sandbox docker` preflight passes on the managed image, and the canary check fails a test run that tries to read a planted secret variable.

---

## 1. Core Idea & Value for Readers

The implementation companion to #12.

## 2. Opening Hook

> "Deny-list or allow-list for env vars? (Use an allow-list. Here's why.)"

## 3. Section-by-Section Outline

1. Deny-list vs allow-list
2. per-server `env` blocks
3. containers and OS sandboxes (seatbelt, bubblewrap)
4. verifying that the sandbox works — `DockerSandboxDriver.is_available()` / `preflight_check()` plus `mcp-vuln proxy --sandbox {docker,subprocess,none}` (`proxy/interceptor.py`, as of `2026-12-08`).

## 4. Soft Tool Tie-In (SNIPPET)

- **Format:** `SNIPPET`
- **Angle:** Show `sanitize_environment()` as a deny-list example and point out its limits. Then show the allow-list path via `DockerSandboxDriver.is_available()` / `preflight_check()` and `mcp-vuln proxy --sandbox {docker,subprocess,none} --canary-detection`. That honesty helps credibility.
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - docker/mcp-gateway (container isolation), python-sdk.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
