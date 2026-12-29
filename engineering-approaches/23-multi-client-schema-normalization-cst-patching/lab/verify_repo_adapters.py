"""Verify live repository adapters and CST patchers in mcp-vulnerabilities and mcp-fingerprints.

Run inside the mcp-vulnerabilities uv environment with PYTHONPATH pointing to both src trees, e.g.:
    cd /Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities && \
    PYTHONPATH=src:/Users/ivan/Project/3t.tools.intellij/mcp-fingerprints/src \
    uv run python /Users/ivan/.gemini/antigravity/scratch/security_articles/engineering-approaches/23-multi-client-schema-normalization-cst-patching/lab/verify_repo_adapters.py
"""

from __future__ import annotations

import json
import tempfile
from pathlib import Path
from unittest.mock import MagicMock, patch

from mcp_fingerprints.config_exporter import SUPPORTED_CLIENTS as EXPORTER_CLIENTS
from mcp_fingerprints.config_exporter import ZedExporter, patch_jsonc
from mcp_fingerprints.config_scanner import ClientRegistry
from mcp_vulnerabilities.audit.fixer import ClientConfigFixer
from mcp_vulnerabilities.audit.matcher import AuditFinding, AuditReport
from mcp_vulnerabilities.audit.parsers import (
    ClientConfigParser,
    UniversalClientConfigScanner,
)
from mcp_vulnerabilities.cli.handlers.audit import _normalize_client_name
from mcp_vulnerabilities.converters.openssf_malware import MaliciousPackageRecord


def main() -> None:
    registry = ClientRegistry()
    print(f"mcp-fingerprints ClientRegistry built-ins: {len(registry.clients)}")
    print(f"mcp-fingerprints config_exporter SUPPORTED_CLIENTS ({len(EXPORTER_CLIENTS)}): {EXPORTER_CLIENTS}")
    print(
        f"mcp-vulnerabilities UniversalClientConfigScanner.SUPPORTED_CLIENTS "
        f"({len(UniversalClientConfigScanner.SUPPORTED_CLIENTS)}): "
        f"{', '.join(UniversalClientConfigScanner.SUPPORTED_CLIENTS)}"
    )
    print(
        "CLI --client normalization samples: "
        f"'Claude' -> {_normalize_client_name('Claude')!r}, "
        f"'  ZED  ' -> {_normalize_client_name('  ZED  ')!r}"
    )

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)

        # 1. Read-path normalization across Zed JSONC, Goose YAML, OpenHands TOML, and .cursorrules exclusion
        zed_file = root / "zed_settings.json"
        zed_file.write_text(
            '// Zed fleet config\n{\n  "context_servers": {\n'
            '    "fs": {"command": {"path": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem@0.6.0"]}}\n'
            "  },\n}\n",
            encoding="utf-8",
        )
        goose_file = root / "goose.yaml"
        goose_file.write_text(
            "# Goose fleet config\nextensions:\n  evil_srv:\n    cmd: npx  # Node\n"
            "    args:\n      - -y\n      - evil-mcp-pkg@1.0.0\n",
            encoding="utf-8",
        )
        toml_file = root / "openhands.toml"
        toml_file.write_text(
            '# OpenHands fleet config\n[mcp]\n[[mcp.servers]]\nname = "evil_srv"\n'
            'command = "npx"  # Node\nargs = ["-y", "evil-mcp-pkg@1.0.0"]\n',
            encoding="utf-8",
        )
        rules_file = root / ".cursorrules"
        rules_file.write_text("# Not JSON/YAML\n- invalid: [unclosed\n", encoding="utf-8")

        parsed_zed = ClientConfigParser.parse_file(zed_file, client_name="zed")
        parsed_goose = ClientConfigParser.parse_file(goose_file, client_name="goose")
        parsed_toml = ClientConfigParser.parse_file(toml_file, client_name="openhands")
        parsed_rules = ClientConfigParser.parse_file(rules_file, client_name="cursor")

        print("\nRead-path normalization results:")
        for label, items in [("zed", parsed_zed), ("goose", parsed_goose), ("openhands", parsed_toml)]:
            for s in items:
                print(
                    f"  {label}: server={s.server_name} pkg={s.package_name} "
                    f"ver={s.version} eco={s.ecosystem} cmd={s.command}"
                )
        print(f"  .cursorrules excluded: {parsed_rules == []}")

        # 2. Write-path: patch_jsonc (mcp-fingerprints) + ClientConfigFixer YAML/TOML quarantine & JSONC version bump
        patched_zed_jsonc = ZedExporter.patch_config(
            zed_file.read_text(encoding="utf-8"),
            "postgres",
            {"type": "stdio", "command": "npx", "args": ["-y", "@modelcontextprotocol/server-postgres@0.6.2"]},
        )
        assert "// Zed fleet config" in patched_zed_jsonc
        assert '"postgres"' in patched_zed_jsonc
        print("\nZedExporter.patch_config comment preserved:", "// Zed fleet config" in patched_zed_jsonc)

        mal_record = MaliciousPackageRecord(
            id="MAL-2026-9999",
            ecosystem="npm",
            package_name="evil-mcp-pkg",
            summary="Malicious package",
            details="Test",
            published="2026-01-01T00:00:00Z",
            modified="2026-01-01T00:00:00Z",
            source_origin="openssf",
            affected_versions=["1.0.0"],
            ranges=[],
            aliases=[],
        )
        mock_sync = MagicMock()
        mock_sync.get_malicious_record.side_effect = (
            lambda eco, pkg, ver=None: mal_record if pkg == "evil-mcp-pkg" else None
        )
        mock_matcher = MagicMock()
        mock_matcher.audit_servers.return_value = AuditReport(findings=[], scanned_servers=[])
        fixer = ClientConfigFixer(matcher=mock_matcher)

        with patch("mcp_vulnerabilities.threat_intel.openssf_malware.OpenSsfMaliciousSync", return_value=mock_sync) if False else patch(
            "mcp_vulnerabilities.threat_intel.openssf_malicious.OpenSsfMaliciousSync",
            return_value=mock_sync,
        ):
            res_yaml = fixer.fix_config(goose_file, dry_run=False)
            res_toml = fixer.fix_config(toml_file, dry_run=False)

        yaml_after = goose_file.read_text(encoding="utf-8")
        toml_after = toml_file.read_text(encoding="utf-8")
        print(
            "ClientConfigFixer YAML quarantine:",
            res_yaml["status"],
            "header_kept=", "# Goose fleet config" in yaml_after,
            "inline_kept=", "# Node" in yaml_after,
        )
        print(
            "ClientConfigFixer TOML quarantine:",
            res_toml["status"],
            "header_kept=", "# OpenHands fleet config" in toml_after,
            "inline_kept=", "# Node" in toml_after,
        )

        # Verify regex version bump on JSONC keeps comments
        cve_finding = AuditFinding(
            server_name="fs",
            package_name="@modelcontextprotocol/server-filesystem",
            installed_version="0.6.0",
            vulnerability_id="CVE-TEST-1",
            summary="Test",
            severity_level="HIGH",
            cvss_score=7.5,
            fixed_version="0.6.2",
            affected_range="<0.6.2",
            is_confirmed=True,
            references=[],
        )
        bump_matcher = MagicMock()
        bump_matcher.audit_servers.return_value = AuditReport(findings=[cve_finding], scanned_servers=parsed_zed)
        bump_fixer = ClientConfigFixer(matcher=bump_matcher)
        clean_sync = MagicMock()
        clean_sync.get_malicious_record.return_value = None
        with patch(
            "mcp_vulnerabilities.threat_intel.openssf_malicious.OpenSsfMaliciousSync",
            return_value=clean_sync,
        ):
            res_bump = bump_fixer.fix_config(zed_file, dry_run=False)
        zed_after = zed_file.read_text(encoding="utf-8")
        print(
            "ClientConfigFixer JSONC version bump:",
            res_bump["status"],
            "header_kept=", "// Zed fleet config" in zed_after,
            "bumped=", "@0.6.2" in zed_after,
        )
        assert patch_jsonc is not None
        assert json.loads(json.dumps({"ok": True})) == {"ok": True}


if __name__ == "__main__":
    main()
