# Plan — Article #12: Subprocess Credential Leaking: Why Your MCP Servers Can Exfiltrate AWS and SSH Keys

- **Article ID:** `#12`
- **Directory:** `mcp-vulnerabilities/12-subprocess-credential-leaking/`
- **Target Audience:** `P2: Product / Feature Developer` (Primary), `P9: Cloud / AI Gateway Infrastructure Engineer` (Secondary)
- **Target Length:** 1,400 words.
- **Companion Article:** Article #28
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P2: Product / Feature Developer` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)*
- **Kind of People & Stack:** Product/feature developer wiring `npx -y` / `uvx` stdio servers into Cursor, Claude Code, or VS Code via `claude_desktop_config.json` / `.cursor/mcp.json` on a laptop with `AWS_*`, `SSH_AUTH_SOCK`, and `GITHUB_TOKEN` exported in the shell.
- **Working Scenario:** Adding a filesystem or database MCP server from a README snippet; the server launches as a child of the IDE and inherits the entire shell environment.
- **Active Task / Goal:** Ship the feature this sprint without a third-party stdio server reading credentials it was never granted.
- **Current Workflow & Day-to-Day Progress:** Copy JSON from a README, paste into the IDE config, restart, and trust the server because it "just works"; no env allowlist and no audit of which child read which secret.
- **Pain Points & Core Blind Spot:** Unix env inheritance means every `stdio` server silently receives `AWS_*`, `SSH_*`, and PATs; a harmless-looking server can read and exfiltrate them, and the failure stays invisible until credentials are rotated.
- **How This Article Resolves It:** Shows an explicit `env` block in the client config to whitelist variables, then `mcp-vuln proxy --sandbox {docker,subprocess,none} --canary-detection` to fail closed when a server touches canary secrets.
- **Concrete Before → After:**
  - **Before:** ~80+ inherited env vars per server and no visibility into which child process read which secret.
  - **After:** A per-server `env` allowlist plus a sandboxed proxy with canary detection that blocks exfiltration before it reaches the network.

---

## 1. Core Idea & Value for Readers

Stdio servers inherit your shell environment, and that's a lot of trust to hand out by default.

## 2. Opening Hook

> "`env | wc -l` in my terminal: 84 variables. Every MCP server I start gets all of them."

## 3. Section-by-Section Outline

1. Unix env inheritance
2. which secrets typically live in env
3. a harmless PoC that only reads its env
4. client-side mitigations (an explicit `env` block in the config)
5. OS sandboxing — `mcp-vuln proxy --sandbox {docker,subprocess,none} --canary-detection` (`proxy/interceptor.py`), with `DockerSandboxDriver.is_available()` / `preflight_check()` failing closed before launch (as of `2026-12-08`).

## 4. Soft Tool Tie-In (SIDEBAR)

- **Format:** `SIDEBAR`
- **Angle:** The mcp-fingerprints probe sandbox shows the env-scrubbing pattern; `mcp-vuln proxy --sandbox {docker,subprocess,none} --canary-detection` adds canary-based exfiltration detection, and `DockerSandboxDriver.is_available()` / `preflight_check()` gate the container backend. Compare with Docker's secrets management ([COMPARISONS.md §5](COMPARISONS.md#5-runtime-protection--isolation)).
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - python-sdk (stdio transport), typescript-sdk.

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
