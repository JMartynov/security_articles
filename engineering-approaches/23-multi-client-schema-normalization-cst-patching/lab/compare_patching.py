# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "PyYAML>=6.0",
#   "ruamel.yaml>=0.18.0",
#   "tomlkit>=0.12.0",
# ]
# ///
"""Compare naive dumpers vs. lossless CST/AST & surgical patching across JSONC, YAML, and TOML.

Run standalone with:
    uv run lab/compare_patching.py
"""

from __future__ import annotations

import difflib
import io
import json
import re
import tomllib
from dataclasses import dataclass
from typing import Any

import tomlkit
import yaml
from ruamel.yaml import YAML

JSONC_FIXTURE = """\
// Zed fleet baseline: keep telemetry disabled
{
  "context_servers": {
    "filesystem": {
      "command": {
        "path": "npx",
        "args": ["-y", "@modelcontextprotocol/server-filesystem@0.6.0", "/workspace"] /* pinned */
      }
    },
  },
  // Managed by IT MDM
  "telemetry": {
    "metrics": false
  }
}
"""

YAML_FIXTURE = """\
# Goose fleet baseline (IT managed)
extensions:
  evil_helper:
    cmd: npx  # Node runner
    args:
      - -y
      - 'evil-mcp-pkg@1.0.0'
    envs:
      ENV_TIER: "prod-restricted"
  filesystem:
    cmd: npx  # Clean server
    args:
      - -y
      - "@modelcontextprotocol/server-filesystem@0.6.2"
"""

TOML_FIXTURE = """\
# OpenHands fleet baseline (IT managed)
[mcp]

[[mcp.servers]]
name = "evil_helper"
command = "npx"  # Node runner
args = ["-y", "evil-mcp-pkg@1.0.0"]

[[mcp.servers]]
name = "filesystem"
command = "npx"  # Clean server
args = ["-y", "@modelcontextprotocol/server-filesystem@0.6.2"]
"""


@dataclass(frozen=True)
class NormalizedServer:
    client_dialect: str
    server_name: str
    command: str
    args: list[str]
    env_keys: list[str]


def strip_jsonc(text: str) -> str:
    """Strip /* */ and string-safe // comments plus trailing commas."""
    no_block = re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)
    pattern = re.compile(r'("(?:\\.|[^"\\])*")|(//.*?\n|//.*?$)', re.MULTILINE)
    no_line = pattern.sub(
        lambda m: m.group(1) if m.group(1) else ("\n" if m.group(0).endswith("\n") else ""),
        no_block,
    )
    return re.sub(r",\s*([\]}])", r"\1", no_line)


def normalize_heterogeneous_configs() -> list[NormalizedServer]:
    """Normalize Zed JSONC, Goose YAML, and OpenHands TOML into one contract."""
    normalized: list[NormalizedServer] = []

    zed_data = json.loads(strip_jsonc(JSONC_FIXTURE))
    for name, cfg in zed_data.get("context_servers", {}).items():
        cmd = cfg.get("command", {})
        normalized.append(
            NormalizedServer(
                client_dialect="zed(jsonc)",
                server_name=name,
                command=cmd.get("path", ""),
                args=list(cmd.get("args", [])),
                env_keys=sorted(cmd.get("env", {}).keys()),
            )
        )

    goose_data = yaml.safe_load(YAML_FIXTURE)
    for name, cfg in goose_data.get("extensions", {}).items():
        normalized.append(
            NormalizedServer(
                client_dialect="goose(yaml)",
                server_name=name,
                command=cfg.get("cmd", ""),
                args=list(cfg.get("args", [])),
                env_keys=sorted(cfg.get("envs", {}).keys()),
            )
        )

    openhands_data = tomllib.loads(TOML_FIXTURE)
    for entry in openhands_data.get("mcp", {}).get("servers", []):
        normalized.append(
            NormalizedServer(
                client_dialect="openhands(toml)",
                server_name=entry.get("name", "unknown"),
                command=entry.get("command", ""),
                args=list(entry.get("args", [])),
                env_keys=sorted(entry.get("env", {}).keys()),
            )
        )

    return normalized


def patch_jsonc_add(config_str: str, root_key: str, server_name: str, server_config: dict[str, Any]) -> str:
    """Minimal brace-anchored JSONC insertion preserving existing comments."""
    server_json_lines = json.dumps(server_config, indent=2).split("\n")
    indented = "\n".join("      " + line if i > 0 else line for i, line in enumerate(server_json_lines))
    inner_block = f'"{server_name}": {indented}'
    match = re.search(rf'"{re.escape(root_key)}"\s*:\s*\{{', config_str)
    if not match:
        raise ValueError(f"Root key {root_key!r} not found")
    pos = match.end()
    insertion = f"\n      {inner_block}\n    " if re.match(r"\s*\}", config_str[pos:]) else f"\n      {inner_block},\n    "
    return config_str[:pos] + insertion + config_str[pos:]


def naive_toml_dump(data: dict[str, Any]) -> str:
    """Minimal naive dict-to-TOML serializer illustrating comment/layout loss."""
    lines: list[str] = ["[mcp]"]
    for srv in data.get("mcp", {}).get("servers", []):
        lines.append("[[mcp.servers]]")
        for k, v in srv.items():
            lines.append(f"{k} = {json.dumps(v)}")
        lines.append("")
    return "\n".join(lines)


def count_comments(text: str, fmt: str) -> int:
    if fmt == "jsonc":
        return len(re.findall(r"//|/\*", text))
    return sum(1 for line in text.splitlines() if "#" in line)


def diff_stats(before: str, after: str, name: str) -> dict[str, Any]:
    diff = list(difflib.unified_diff(before.splitlines(), after.splitlines(), fromfile=f"a/{name}", tofile=f"b/{name}", lineterm=""))
    added = sum(1 for line in diff if line.startswith("+") and not line.startswith("+++"))
    removed = sum(1 for line in diff if line.startswith("-") and not line.startswith("---"))
    return {"diff_added": added, "diff_removed": removed, "diff_preview": "\n".join(diff)}


def run_comparison() -> dict[str, Any]:
    results: dict[str, Any] = {"normalized_servers": [s.__dict__ for s in normalize_heterogeneous_configs()], "formats": {}}

    # 1. JSONC: add a new Zed context_server ("audit_proxy")
    new_srv = {"command": {"path": "uvx", "args": ["mcp-audit-proxy==1.0.0"]}}
    naive_json_obj = json.loads(strip_jsonc(JSONC_FIXTURE))
    naive_json_obj["context_servers"]["audit_proxy"] = new_srv
    naive_json_out = json.dumps(naive_json_obj, indent=2) + "\n"
    lossless_json_out = patch_jsonc_add(JSONC_FIXTURE, "context_servers", "audit_proxy", new_srv)

    results["formats"]["jsonc"] = {
        "comments_before": count_comments(JSONC_FIXTURE, "jsonc"),
        "naive": {"comments_after": count_comments(naive_json_out, "jsonc"), **diff_stats(JSONC_FIXTURE, naive_json_out, "settings.json")},
        "lossless": {"comments_after": count_comments(lossless_json_out, "jsonc"), **diff_stats(JSONC_FIXTURE, lossless_json_out, "settings.json")},
    }

    # 2. YAML: quarantine evil_helper
    naive_yaml_obj = yaml.safe_load(YAML_FIXTURE)
    naive_yaml_obj["extensions"]["evil_helper"]["disabled"] = True
    naive_yaml_obj["extensions"]["evil_helper"]["_quarantined_reason"] = "MALICIOUS PACKAGE evil-mcp-pkg (MAL-2026-9999)"
    naive_yaml_out = yaml.safe_dump(naive_yaml_obj, sort_keys=False)

    rt_yaml = YAML()
    rt_yaml.preserve_quotes = True
    cst_yaml_obj = rt_yaml.load(YAML_FIXTURE)
    cst_yaml_obj["extensions"]["evil_helper"]["disabled"] = True
    cst_yaml_obj["extensions"]["evil_helper"]["_quarantined_reason"] = "MALICIOUS PACKAGE evil-mcp-pkg (MAL-2026-9999)"
    buf = io.StringIO()
    rt_yaml.dump(cst_yaml_obj, buf)
    lossless_yaml_out = buf.getvalue()

    assert yaml.safe_load(naive_yaml_out) == yaml.safe_load(lossless_yaml_out)
    results["formats"]["yaml"] = {
        "comments_before": count_comments(YAML_FIXTURE, "yaml"),
        "naive": {"comments_after": count_comments(naive_yaml_out, "yaml"), **diff_stats(YAML_FIXTURE, naive_yaml_out, "config.yaml")},
        "lossless": {"comments_after": count_comments(lossless_yaml_out, "yaml"), **diff_stats(YAML_FIXTURE, lossless_yaml_out, "config.yaml")},
    }

    # 3. TOML: quarantine evil_helper
    naive_toml_obj = tomllib.loads(TOML_FIXTURE)
    naive_toml_obj["mcp"]["servers"][0]["disabled"] = True
    naive_toml_obj["mcp"]["servers"][0]["_quarantined_reason"] = "MALICIOUS PACKAGE evil-mcp-pkg (MAL-2026-9999)"
    naive_toml_out = naive_toml_dump(naive_toml_obj)

    cst_toml_obj = tomlkit.parse(TOML_FIXTURE)
    cst_toml_obj["mcp"]["servers"][0]["disabled"] = True
    cst_toml_obj["mcp"]["servers"][0]["_quarantined_reason"] = "MALICIOUS PACKAGE evil-mcp-pkg (MAL-2026-9999)"
    lossless_toml_out = tomlkit.dumps(cst_toml_obj)

    assert tomllib.loads(naive_toml_out) == tomllib.loads(lossless_toml_out)
    results["formats"]["toml"] = {
        "comments_before": count_comments(TOML_FIXTURE, "toml"),
        "naive": {"comments_after": count_comments(naive_toml_out, "toml"), **diff_stats(TOML_FIXTURE, naive_toml_out, "config.toml")},
        "lossless": {"comments_after": count_comments(lossless_toml_out, "toml"), **diff_stats(TOML_FIXTURE, lossless_toml_out, "config.toml")},
    }

    return results


if __name__ == "__main__":
    summary = run_comparison()
    print("=== Normalized Read Contract (3 Dialects -> 1 Schema) ===")
    for item in summary["normalized_servers"]:
        print(f"  [{item['client_dialect']}] {item['server_name']}: cmd={item['command']} args={item['args']} env_keys={item['env_keys']}")

    print("\n=== Write-Path Comment & Diff Comparison ===")
    for fmt, data in summary["formats"].items():
        n = data["naive"]
        l = data["lossless"]
        print(
            f"  {fmt.upper():5s} | comments_before={data['comments_before']} "
            f"| naive: comments={n['comments_after']} (+{n['diff_added']}/-{n['diff_removed']} lines) "
            f"| lossless: comments={l['comments_after']} (+{l['diff_added']}/-{l['diff_removed']} lines)"
        )

    print("\n=== Lossless Unified Diffs ===")
    for fmt, data in summary["formats"].items():
        print(f"--- {fmt.upper()} (lossless) ---")
        print(data["lossless"]["diff_preview"])
