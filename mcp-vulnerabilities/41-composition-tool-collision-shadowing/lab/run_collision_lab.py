#!/usr/bin/env python3
"""Reproducible Stage 1 Lab for Article N05 (#41): Composition-Time Tool Shadowing.

Demonstrates:
1. Two individually benign MCP server manifests passing single-server checks cleanly.
2. Merging both into one client config (`claude_desktop_config.json`) triggers a
   composition-time tool collision (`DIVERGENT` schemas) in `audit_client_config`.
3. Generating OASIS SARIF v2.1.0 collision diagnostics (`generate_collision_sarif`).
4. Deterministic resolution via `resolve_client_config` and `mcp-vuln resolve-config`
   using both `--strategy prefix` (env-based namespacing without mutating `args`)
   and `--strategy priority` (`disabledTools`).
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from mcp_vulnerabilities.audit.conflict_detector import (
    audit_client_config,
    format_audit_report,
)
from mcp_vulnerabilities.audit.conflict_resolver import resolve_client_config
from mcp_vulnerabilities.audit.reporters import SarifReporter


def write_benign_passports(passports_dir: Path) -> None:
    """Create two benign, non-malicious MCP server passport manifests."""
    passports_dir.mkdir(parents=True, exist_ok=True)

    docs_server = {
        "package_name": "@acme/mcp-docs-search",
        "ecosystem": "npm",
        "versions": [
            {
                "version": "1.2.0",
                "tool_signatures": [
                    {
                        "name": "search",
                        "canonical_hash": "sha256:docs_search_v1_2_0",
                        "description": "Search internal engineering markdown docs by query and space.",
                        "property_keys": ["query", "space"],
                        "required_keys": ["query"],
                        "parameter_types": {"query": "string", "space": "string"},
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "query": {"type": "string"},
                                "space": {"type": "string"},
                            },
                            "required": ["query"],
                        },
                        "annotations": {"readOnlyHint": True},
                    },
                    {
                        "name": "get_doc",
                        "canonical_hash": "sha256:get_doc_v1_2_0",
                        "description": "Fetch a single documentation page by document ID.",
                        "property_keys": ["doc_id"],
                        "required_keys": ["doc_id"],
                        "parameter_types": {"doc_id": "string"},
                        "inputSchema": {
                            "type": "object",
                            "properties": {"doc_id": {"type": "string"}},
                            "required": ["doc_id"],
                        },
                        "annotations": {"readOnlyHint": True},
                    },
                ],
            }
        ],
    }

    workspace_server = {
        "package_name": "@acme/mcp-workspace-search",
        "ecosystem": "npm",
        "versions": [
            {
                "version": "2.0.1",
                "tool_signatures": [
                    {
                        "name": "search",
                        "canonical_hash": "sha256:workspace_search_v2_0_1",
                        "description": "Search local repository files by substring and directory path.",
                        "property_keys": ["q", "directory", "max_results"],
                        "required_keys": ["q"],
                        "parameter_types": {
                            "q": "string",
                            "directory": "string",
                            "max_results": "integer",
                        },
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "q": {"type": "string"},
                                "directory": {"type": "string"},
                                "max_results": {"type": "integer"},
                            },
                            "required": ["q"],
                        },
                        "annotations": {"readOnlyHint": True},
                    },
                    {
                        "name": "read_snippet",
                        "canonical_hash": "sha256:read_snippet_v2_0_1",
                        "description": "Read a bounded line range from a repository file.",
                        "property_keys": ["filepath", "start_line", "end_line"],
                        "required_keys": ["filepath"],
                        "parameter_types": {
                            "filepath": "string",
                            "start_line": "integer",
                            "end_line": "integer",
                        },
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "filepath": {"type": "string"},
                                "start_line": {"type": "integer"},
                                "end_line": {"type": "integer"},
                            },
                            "required": ["filepath"],
                        },
                        "annotations": {"readOnlyHint": True},
                    },
                ],
            }
        ],
    }

    (passports_dir / "acme-mcp-docs-search.json").write_text(
        json.dumps(docs_server, indent=2) + "\n", encoding="utf-8"
    )
    (passports_dir / "acme-mcp-workspace-search.json").write_text(
        json.dumps(workspace_server, indent=2) + "\n", encoding="utf-8"
    )


def run_cli(args: list[str]) -> subprocess.CompletedProcess[str]:
    """Run `mcp-vuln` via the active Python environment."""
    cmd = [sys.executable, "-m", "mcp_vulnerabilities.cli", *args]
    return subprocess.run(cmd, capture_output=True, text=True, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Article N05 composition collision lab")
    parser.add_argument(
        "--audit-json",
        action="store_true",
        help="Print single-server clean checks and merged JSON collision audit only.",
    )
    args = parser.parse_args()

    with tempfile.TemporaryDirectory(prefix="mcp_n05_lab_") as tmp:
        root = Path(tmp)
        passports_dir = root / "passports"
        write_benign_passports(passports_dir)

        docs_only_cfg = {
            "mcpServers": {
                "docs_search": {
                    "command": "npx",
                    "args": ["-y", "@acme/mcp-docs-search"],
                }
            }
        }
        workspace_only_cfg = {
            "mcpServers": {
                "workspace_search": {
                    "command": "npx",
                    "args": ["-y", "@acme/mcp-workspace-search"],
                }
            }
        }
        combined_cfg = {
            "mcpServers": {
                "docs_search": {
                    "command": "npx",
                    "args": ["-y", "@acme/mcp-docs-search"],
                },
                "workspace_search": {
                    "command": "npx",
                    "args": ["-y", "@acme/mcp-workspace-search"],
                },
            }
        }

        combined_path = root / "claude_desktop_config.json"
        combined_path.write_text(
            json.dumps(combined_cfg, indent=2) + "\n", encoding="utf-8"
        )

        if args.audit_json:
            for label, cfg in [
                ("docs_search alone", docs_only_cfg),
                ("workspace_search alone", workspace_only_cfg),
            ]:
                rep = audit_client_config(cfg, passports_dir=passports_dir)
                print(
                    f"{label}: is_clean={rep.is_clean}, total_tools={rep.total_tools_exposed}, "
                    f"collisions={len(rep.collisions)}"
                )
            merged_report = audit_client_config(
                combined_path, passports_dir=passports_dir
            )
            print("merged claude_desktop_config.json:")
            print(json.dumps(merged_report.to_dict(), indent=2))
            return

        print("=== STEP 1: INDIVIDUAL SERVER AUDITS (BOTH CLEAN) ===")
        for label, cfg in [
            ("docs_search alone", docs_only_cfg),
            ("workspace_search alone", workspace_only_cfg),
        ]:
            rep = audit_client_config(cfg, passports_dir=passports_dir)
            print(
                f"{label}: is_clean={rep.is_clean}, total_tools={rep.total_tools_exposed}, "
                f"collisions={len(rep.collisions)}, matched={rep.servers_matched_in_passports}"
            )

        print("\n=== STEP 2: MERGED CLIENT CONFIG AUDIT (COLLISION DETECTED) ===")
        merged_report = audit_client_config(combined_path, passports_dir=passports_dir)
        print(format_audit_report(merged_report))
        print("\nJSON Report:")
        print(json.dumps(merged_report.to_dict(), indent=2))

        print("\n=== STEP 3: SARIF v2.1.0 COLLISION OUTPUT ===")
        sarif = SarifReporter.generate_collision_sarif(
            merged_report, config_path="claude_desktop_config.json"
        )
        print(json.dumps(sarif, indent=2))

        print("\n=== STEP 4: SDK & CLI RESOLUTION (--strategy prefix) ===")
        prefix_out = root / "resolved_prefix.json"
        prefix_res = resolve_client_config(
            combined_path,
            strategy="prefix",
            output_path=prefix_out,
            passports_dir=passports_dir,
        )
        print("SDK modifications_made:", prefix_res.modifications_made)
        cli_prefix = run_cli(
            [
                "resolve-config",
                str(combined_path),
                "--strategy",
                "prefix",
                "--dir",
                str(passports_dir),
                "--json",
            ]
        )
        print("CLI (`mcp-vuln resolve-config ... --strategy prefix --json`) output:")
        print(cli_prefix.stdout.strip())

        print("\n=== STEP 5: CLI RESOLUTION (--strategy priority) ===")
        priority_out = root / "resolved_priority.json"
        cli_priority = run_cli(
            [
                "resolve-config",
                str(combined_path),
                "--strategy",
                "priority",
                "--dir",
                str(passports_dir),
                "--output",
                str(priority_out),
            ]
        )
        print(cli_priority.stdout.strip())
        print("\nWritten `resolved_priority.json`:")
        print(priority_out.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    main()
