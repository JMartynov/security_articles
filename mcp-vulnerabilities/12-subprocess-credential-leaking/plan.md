# Plan — Article #12: Subprocess Credential Leaking: Why Your MCP Servers Can Exfiltrate AWS and SSH Keys

- **Article ID:** `#12`
- **Directory:** `mcp-vulnerabilities/12-subprocess-credential-leaking/`
- **Target Audience:** Cloud security
- **Target Length:** 1,400 words.
- **Companion Article:** Article #28
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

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
