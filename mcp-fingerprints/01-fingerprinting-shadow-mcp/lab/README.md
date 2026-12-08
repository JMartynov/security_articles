# Lab — Article #01: Fingerprinting Shadow MCP

> **Verification date:** `2026-12-08` · **Isolation:** Ephemeral zero-mount `labrunner` Lima VM (`vm_type="vz"`, `mounts=[]`, Ubuntu 24.04 Noble)

This directory contains the ready-to-run `labrunner` scenario script and full verbatim observed outputs for **Article #01** ([`../article.md`](../article.md)).

---

## 1. Files in This Directory

| File | Purpose |
|---|---|
| [`run_article01_scenario.py`](run_article01_scenario.py) | Ready-to-run `labrunner` scenario script (provisions an isolated Ubuntu 24.04 Lima VM, writes 6 harmless mock AI client configs + `~/.mcp_fingerprints.toml`, installs `mcp-fingerprints==1.4.33` & `mcp-vulnerabilities==1.7.76` from PyPI, runs 18 verification commands, and saves terminal screenshots to `../img/`). |
| [`observed_outputs.md`](observed_outputs.md) | Full verbatim quote of all 18 executed commands and raw stdout/stderr outputs from the `2026-12-08` run. |
| [`../scenario_report.md`](../scenario_report.md) | Complete scenario verification report combining environment metadata, the script, outputs, and screenshot references. |
| [`../img/scan-configs.png`](../img/scan-configs.png) | Terminal screenshot of `mcp-fingerprints scan-configs --no-probe-live --scan-global` (plus `.svg`). |
| [`../img/mcp-vuln-audit.png`](../img/mcp-vuln-audit.png) | Terminal screenshot of `mcp-vuln audit --all-clients` (plus `.svg`). |

---

## 2. How to Run the Scenario

> **Prerequisite:** macOS with `limactl` installed (`brew install lima`) and Python 3.11+. Never commit the cloned `labrunner` directory into `security_articles`.

```bash
# 1. Clone labrunner into a temporary directory outside this repo
git clone https://github.com/JMartynov/labrunner.git /tmp/labrunner
python3 -m venv /tmp/labrunner/.venv
/tmp/labrunner/.venv/bin/pip install -e "/tmp/labrunner[screenshots]"

# 2. Run the Article #01 scenario (writes screenshots to ../img/)
/tmp/labrunner/.venv/bin/python mcp-fingerprints/01-fingerprinting-shadow-mcp/lab/run_article01_scenario.py

# 3. Clean up the temporary labrunner clone and verify no Lima VMs remain
rm -rf /tmp/labrunner
limactl list
```

---

## 3. Verbatim Key Output Quotes (Observed `2026-12-08`)

### 3.1 `mcp-fingerprints scan-configs --no-probe-live --scan-global` (`cwd=$HOME` vs `/tmp`)

Run from `$HOME` (note `.cursor/mcp.json` double-counted via `~` and `<cwd>/.cursor/mcp.json`):

```text
Command: /tmp/mcp_venv/bin/mcp-fingerprints scan-configs --no-probe-live --scan-global
STDOUT:
Server Name          | Config Source                            | Command              | Status
----------------------------------------------------------------------------------------------------
aws-docs             | /home/ivan.guest/.claude.json            | npx                  | N/A
/tmp/demo-repo:git   | /home/ivan.guest/.claude.json            | uvx                  | N/A
filesystem           | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
github               | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
filesystem           | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
github               | /home/ivan.guest/.cursor/mcp.json        | npx                  | N/A
postgres             | /home/ivan.guest/.codeium/windsurf/mcp_c | npx                  | N/A
sqlite-mcp           | /home/ivan.guest/.config/zed/settings.js | uvx                  | N/A
```

For all 18 commands (including `cd /tmp` deduplication, `--save-baseline` raw `env` JSON, `--path ~/.mycorp-ai/mcp.json`, and `mcp-vuln audit --all-clients` output), see [`observed_outputs.md`](observed_outputs.md).
