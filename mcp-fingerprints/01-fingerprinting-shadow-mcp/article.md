---
id: 01
title: "Fingerprinting Shadow MCP: How to Audit 14+ AI Agents Across Your Developer Fleet"
directory: mcp-fingerprints/01-fingerprinting-shadow-mcp
audience: "SecOps, IT admins"
target_length: "1,800 words."
status: Ready
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
references_verified: 2026-12-08
---

# Fingerprinting Shadow MCP: How to Audit 14+ AI Agents Across Your Developer Fleet

> **TL;DR** — Engineers wire local `npx -y` and `uvx` MCP servers into a dozen per-user AI client dotfiles that MDM and SCA scanners never inspect. This guide maps where 15 major AI clients store MCP configs across macOS, Linux, and Windows, shows how to build a safe read-only fleet inventory without launching untrusted servers, and gives you a Monday rollout plan for Jamf, Intune, or FleetDM.

## The Shadow MCP Blind Spot

Imagine an endpoint engineer rolling out an approved AI IDE baseline through Jamf and FleetDM, only to run into the same surprise across every engineering squad. Developers have already wired `npx -y` and `uvx` MCP servers into `~/.cursor/mcp.json`, `~/.claude.json`, and `~/Library/Application Support/Claude/claude_desktop_config.json` weeks before IT published a policy. On a typical developer laptop, half a dozen forgotten MCP servers can accumulate across multiple editors before anyone notices.

Traditional endpoint and AppSec tooling misses all of this. Jamf inventory tracks `.app` bundles and Homebrew formulas. Dependabot and Trivy scan repository lockfiles. None of them crawl 15 per-user AI client dotfiles or flag plaintext `AWS_*` and `GITHUB_TOKEN` credentials sitting inside `stdio` server `env` blocks.

---

## 1. Why Shadow MCP Matters to Endpoint & SecOps Teams

Every local `stdio` MCP server is an unreviewed binary or script running directly under the developer's OS account. When Cursor, Claude Desktop, or Zed launches a server, that child process inherits its declared `env` block and can read local files or network sockets with the user's privileges.

Three operational blind spots make shadow MCP urgent for IT and SecOps:

- **Zero central visibility:** A developer might install an MCP server in Cursor on Monday, test another in Claude Code on Tuesday, and forget a third in Zed's `context_servers` block.
- **Plaintext credentials in dotfiles:** Tutorials routinely instruct engineers to paste `GITHUB_PERSONAL_ACCESS_TOKEN`, `AWS_SECRET_ACCESS_KEY`, or database URLs directly into JSON config files.
- **Unpinned packages & silent CVEs:** Configs like `npx -y mcp-server-sqlite` or pinned legacy builds like `@modelcontextprotocol/server-filesystem@0.6.2` pull or run code with known path-traversal vulnerabilities (`CVE-2025-53109`, `CVE-2025-53110`).

During a zero-day disclosure, SecOps needs one answer fast: *which laptops ran package X at version Y last week?* Without a host-level inventory, you are guessing.

---

## 2. Where 15 AI Clients Hide Their MCP Configs

Before picking any scanner, you need a map. Across macOS, Linux, and Windows, AI clients store MCP definitions in different directories and schemas (`mcpServers`, `context_servers`, `extensions`, or nested `projects`).

1. **Claude Desktop** — **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`; **Linux:** `~/.config/claude-desktop/config.json`; **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`; **Key:** `mcpServers`
2. **Claude Code** — **All OS:** `~/.claude.json`, `<cwd>/.mcp.json`; **Key:** `mcpServers` + `projects`
3. **Cursor** — **All OS:** `~/.cursor/mcp.json`, `<cwd>/.cursor/mcp.json`; **Key:** `mcpServers`
4. **Windsurf** — **All OS:** `~/.codeium/windsurf/mcp_config.json`; **Key:** `mcpServers`
5. **Zed** — **macOS / Linux:** `~/.config/zed/settings.json`; **Windows:** `%LOCALAPPDATA%\Zed\settings.json`; **Key:** `context_servers`
6. **Cline** — **macOS:** `~/Library/Application Support/Code/User/globalStorage/saoudrizwan.claude-dev/settings/cline_mcp_settings.json`; **Linux:** `~/.config/Code/User/globalStorage/saoudrizwan.claude-dev/settings/cline_mcp_settings.json`; **Windows:** `%APPDATA%\Code\...\saoudrizwan.claude-dev\...\cline_mcp_settings.json`; **Key:** `mcpServers`
7. **Roo Code** — **macOS:** `~/Library/Application Support/Code/User/globalStorage/rooveterinaryinc.roo-cline/settings/cline_mcp_settings.json`; **Linux:** `~/.config/Code/User/globalStorage/rooveterinaryinc.roo-cline/settings/cline_mcp_settings.json`; **Windows:** `%APPDATA%\Code\...\rooveterinaryinc.roo-cline\...\cline_mcp_settings.json`; **Key:** `mcpServers`
8. **Goose** — **macOS / Linux:** `~/.config/goose/config.yaml`; **Windows:** `%LOCALAPPDATA%\goose\config.yaml`; **Key:** `extensions` (YAML)
9. **Continue** — **All OS:** `~/.continue/config.json`; **Key:** `mcpServers`
10. **JetBrains Junie** — **All OS:** `<cwd>/.idea/mcp.json`; **Key:** `mcpServers`
11. **VS Code / Copilot** — **macOS:** `~/Library/Application Support/Code/User/globalStorage/github.copilot/mcp.json`; **Linux:** `~/.config/Code/User/globalStorage/github.copilot/mcp.json`; **Windows:** `%APPDATA%\Code\User\globalStorage\github.copilot\mcp.json`; **Key:** `mcpServers` / `servers`
12. **Antigravity** — **All OS:** `~/.gemini/config/mcp_config.json`; **Key:** `mcpServers`
13. **OpenHands** — **All OS:** `~/.openhands/mcp.json`; **Key:** `mcpServers`
14. **Trae** — **All OS:** `~/.trae/mcp.json`; **Key:** `mcpServers`
15. **LM Studio** — **All OS:** `~/.lmstudio/mcp.json`; **Key:** `mcpServers`

A simple `find` or osquery rule checking only `mcp.json` misses Zed (`settings.json`), Goose (`config.yaml`), and Claude Desktop (`claude_desktop_config.json`). You also need to inspect `~/.npm/_npx` and global `npm` caches to catch packages developers ran once and left behind.

---

## 3. Building a Safe, Read-Only Fleet Inventory

When auditing developer endpoints, **never execute untrusted MCP servers during discovery**. A live probe spawns `stdio` commands on every laptop in your fleet. Always run static config parsing first.

To automate this across 15 clients with no API key, you can use [`mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) (`v1.4.33`). As of `2026-12-08`, `passports.json.gz` holds **6,675 passports**. I tested this workflow in an isolated, zero-mount Ubuntu 24.04 Lima VM. The lab included shadow configs for Cursor, Claude Code, Claude Desktop, Windsurf, Zed, and `~/.mycorp-ai/mcp.json`.

### Avoiding the `$HOME` Double-Count

Run your sweep from `/tmp` rather than `$HOME`:

```bash
(cd /tmp && mcp-fingerprints scan-configs --no-probe-live --scan-global)
```

Why `/tmp`? Because Cursor checks both `~/.cursor/mcp.json` and `<cwd>/.cursor/mcp.json`. Running from `$HOME` in the Ubuntu lab scanned `~/.cursor/mcp.json` twice. That produced 8 rows instead of 6. Switching to `/tmp` deduplicated the output.

![mcp-fingerprints scan-configs output](img/scan-configs.png)

### Extending Coverage & Handling Real Caveats

Every tool has sharp edges you should know before deploying it to 500 laptops:

1. **Redacting `env` in baselines:** `--save-baseline /tmp/baseline.json` writes `snapshot_version: "1.0.0"` with raw `env` values, including `AKIA...` and `ghp_...` tokens. Always scrub `env` locally with `jq` before shipping baselines to S3 or your SIEM:
   ```bash
   jq '(.servers[]?.env) |= with_entries(.value = "***REDACTED***")' /tmp/baseline.json > /tmp/baseline-redacted.json
   ```
2. **Custom internal clients:** Persist scan defaults (`clients`, `concurrency`, `default_dir`) in `~/.mcp_fingerprints.toml`. In `v1.4.33`, `--custom-clients` did not surface `~/.mycorp-ai/mcp.json` during auto-scan. Pass `--path ~/.mycorp-ai/mcp.json` explicitly for custom corporate configs.
3. **Linux Claude Desktop path differences:** On Linux, `mcp-fingerprints` checks `~/.config/claude-desktop/config.json`, whereas some setups use `~/.config/Claude/claude_desktop_config.json`.

---

## 4. Turning the Inventory into a Vulnerability & Drift Report

An inventory alone only tells SecOps *what* exists. Pairing it with [`mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities) (`v1.7.76`, **973 OSV 1.6.0 advisories** as of `2026-12-08`) turns raw config paths into actionable CVE triage.

In the Ubuntu 24.04 lab, the PyPI wheel shipped without a local advisory database, so I fetched `vulnerabilities.json.gz` first:

```bash
curl -fsSL -o ~/vulnerabilities.json.gz https://raw.githubusercontent.com/JMartynov/mcp-vulnerabilities/main/vulnerabilities.json.gz
mcp-vuln audit --all-clients
```

Three things happened immediately:
1. It auto-downloaded `passports.json.gz` to correlate unpinned packages.
2. It resolved an unpinned `mcp-server-sqlite` entry in Zed to version `2025.4.25` via passport fingerprinting.
3. It flagged **6 CRITICAL/HIGH findings** on `@modelcontextprotocol/server-filesystem@0.6.2` (including `CVE-2025-53109` / `GHSA-q66q-fx2p-7w4m` and `CVE-2025-53110` / `GHSA-hc55-p739-j48w`, both patched in `2025.7.1`) and masked all `env` secrets as `***REDACTED***`.

![mcp-vuln audit output](img/mcp-vuln-audit.png)

---

## 5. How Alternative Scanners Compare

Different MCP scanners answer different questions. Content scanners inspect tool descriptions and agent skills with YARA or LLMs. Identity and OSV scanners tell you which package and CVE sit on disk.

- **Auto-discover client configs**
  - `mcp-fingerprints`: ✅ 15 clients
  - `mcp-vuln`: ✅ `audit --all-clients`
  - `Snyk Agent Scan`: ✅ many agents + skills
  - `Cisco MCP Scanner`: ✅ `known-configs`
  - `MCP-Shield`: 🟡 a few paths
- **Works with no account / API key**
  - `mcp-fingerprints`: ✅
  - `mcp-vuln`: ✅
  - `Snyk Agent Scan`: ⚠️ needs `SNYK_TOKEN`
  - `Cisco MCP Scanner`: ✅ core; keys optional for LLM/VT
  - `MCP-Shield`: ✅ (Claude key optional)
- **Fully offline / air-gapped**
  - `mcp-fingerprints`: ✅ `passports.json.gz`
  - `mcp-vuln`: ✅ `export-airgap`, `--offline`
  - `Snyk Agent Scan`: ➖ uses Snyk API
  - `Cisco MCP Scanner`: ✅ static/offline JSON
  - `MCP-Shield`: 🟡
- **Scans without starting servers**
  - `mcp-fingerprints`: ✅ `--no-probe-live`
  - `mcp-vuln`: ✅ config + OSV match
  - `Snyk Agent Scan`: 🟡 consent prompt
  - `Cisco MCP Scanner`: ✅ static mode
  - `MCP-Shield`: ➖
- **Server identity (package/version)**
  - `mcp-fingerprints`: ✅ tri-layer matching
  - `mcp-vuln`: ✅ `identify --correlate`
  - `Snyk Agent Scan`: ➖
  - `Cisco MCP Scanner`: ➖
  - `MCP-Shield`: ➖
- **Known-CVE matching for MCP**
  - `mcp-fingerprints`: ➖ (by design)
  - `mcp-vuln`: ✅ OSV 1.6 DB
  - `Snyk Agent Scan`: 🟡 general vulns
  - `Cisco MCP Scanner`: 🟡 Python deps (`pip-audit`)
  - `MCP-Shield`: ➖
- **Prompt-injection in descriptions**
  - `mcp-fingerprints`: 🟡 control-byte sanitizer
  - `mcp-vuln`: 🟡 `probe --analyzers`
  - `Snyk Agent Scan`: ✅ core feature
  - `Cisco MCP Scanner`: ✅ YARA + LLM + API
  - `MCP-Shield`: ✅
- **Agent skills scanning**
  - `mcp-fingerprints`: ➖
  - `mcp-vuln`: ➖
  - `Snyk Agent Scan`: ✅
  - `Cisco MCP Scanner`: ➖
  - `MCP-Shield`: ➖

**Honest trade-off:** Snyk Agent Scan and Cisco MCP Scanner excel at semantic analysis using YARA rules and LLM inspection. Our tools focus on **offline, zero-account inventory, server identity, and OSV CVE matching**. For high-assurance fleets, run both a content scanner and an identity/CVE check.

---

## 6. Try It Yourself (2-Command Workstation Lab)

Run this read-only check on your own macOS or Linux workstation without touching any live servers:

```bash
pip install mcp-fingerprints mcp-vulnerabilities
(cd /tmp && mcp-fingerprints scan-configs --no-probe-live --scan-global --format table)
```

On PEP 668 hosts (such as modern Ubuntu or Homebrew Python), use `pipx` or `uvx` instead of system `pip`. If you also want to check custom corporate paths, append `--path ~/.mycorp-ai/mcp.json`.

---

## 7. Defenses & What to Do on Monday

Move from zero visibility to enforced MDM baselines in three steps:

1. **Step 1 (5 mins — Baseline / Audit):**
   Run `(cd /tmp && mcp-fingerprints scan-configs --no-probe-live --scan-global --format json)` on a reference engineering MacBook or Ubuntu host. Confirm which of the 15 clients are active without executing a single MCP server.
2. **Step 2 (30 mins — Lock / Policy):**
   Save a baseline with `--save-baseline`, scrub `env` secrets with `jq`, and run `mcp-vuln audit --all-clients` (with `vulnerabilities.json.gz`). Quarantine unpinned `npx -y` servers and upgrade `@modelcontextprotocol/server-filesystem` to `>= 2025.7.1`.
3. **Step 3 (Ongoing — Enforcement):**
   Schedule a weekly Jamf Extension Attribute, Intune proactive remediation, or FleetDM osquery script running `--no-probe-live` from `/tmp`. Alert SecOps on `--fail-on-drift` (exit code `2`) or `mcp-vuln audit --all-clients --format json` findings when new OSV advisories drop.

---

## References

1. [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) — Open-source MCP server passport & tool signature knowledge base (`v1.4.33`, 6,675 passports as of `2026-12-08`).
2. [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) — Open-source OSV 1.6.0 MCP vulnerability advisory database (`v1.7.76`, 973 advisories as of `2026-12-08`).
3. [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) — Model Context Protocol Reference Servers.
4. [microsoft/vscode](https://github.com/microsoft/vscode) — Visual Studio Code (Copilot MCP configuration).
5. [snyk/agent-scan](https://github.com/snyk/agent-scan) — Security scanner for AI agents, MCP servers, and agent skills.
6. [GHSA-q66q-fx2p-7w4m / CVE-2025-53109](https://github.com/advisories/GHSA-q66q-fx2p-7w4m) & [GHSA-hc55-p739-j48w / CVE-2025-53110](https://github.com/advisories/GHSA-hc55-p739-j48w) — `@modelcontextprotocol/server-filesystem` path validation bypass advisories (patched in `2025.7.1`).

---

*Disclosure: I maintain [mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) and [mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities). Contributions and issues welcome.*
