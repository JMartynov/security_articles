#!/usr/bin/env python3
"""Standalone reproducible lab for Article N07:
Compares raw CVSS sorting against multi-feed KEV + EPSS + OpenSSF MAL-* triage
and demonstrates lossless config quarantine using mcp-vulnerabilities primitives.

Runs cleanly offline with zero network calls.
"""

from __future__ import annotations

import json
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from unittest.mock import patch


@dataclass(frozen=True)
class TriageItem:
    server_name: str
    package: str
    advisory_id: str
    cvss: float | None
    base_tier: str
    epss: float | None
    epss_percentile: float | None
    is_kev: bool
    is_malware: bool
    kev_due_date: str | None = None
    notes: str = ""

    @property
    def is_epss_high_risk(self) -> bool:
        return (self.epss is not None and self.epss >= 0.36) or (
            self.epss_percentile is not None and self.epss_percentile >= 0.90
        )

    @property
    def composite_score(self) -> float:
        if self.is_malware:
            return 10.0  # Quarantine floor (catalog.py comp_risk_score = 10.0)
        cvss_val = self.cvss if self.cvss is not None else 0.0
        if self.epss is not None:
            return round(cvss_val * 0.70 + self.epss * 3.0, 3)
        return float(cvss_val)

    @property
    def effective_tier(self) -> str:
        if self.is_malware:
            return "G0:QUARANTINE"
        if self.is_kev:
            return "G1:KEV-CRIT"
        tier = self.base_tier
        if self.is_epss_high_risk:
            if tier == "MEDIUM":
                return "G2:HIGH(EPSS+)"
            if tier == "HIGH":
                return "G2:CRIT(EPSS+)"
        return f"G2:{tier}"


SAMPLE_BACKLOG: list[TriageItem] = [
    TriageItem(
        server_name="figma-helper",
        package="npm:mcp-server-figma@1.0.0",
        advisory_id="MAL-2026-5477",
        cvss=None,  # Unscored in OSV JSON; sinks to bottom under raw CVSS sort
        base_tier="UNSCORED",
        epss=None,
        epss_percentile=None,
        is_kev=False,
        is_malware=True,
        notes="OpenSSF MAL-* unscoped squat; postinstall exfiltrates hostname/cwd",
    ),
    TriageItem(
        server_name="gateway-proxy",
        package="pypi:litellm@1.83.6",
        advisory_id="CVE-2026-59822",
        cvss=8.2,
        base_tier="HIGH",
        epss=0.41,
        epss_percentile=0.94,
        is_kev=True,
        is_malware=False,
        kev_due_date="2026-09-16",
        notes="CISA KEV MCP OAuth2 passthrough bypass (BOD 26-04)",
    ),
    TriageItem(
        server_name="legacy-xml-tool",
        package="pypi:mcp-xml-bridge@0.4.1",
        advisory_id="CVE-2025-90001",
        cvss=9.8,
        base_tier="CRITICAL",
        epss=0.004,
        epss_percentile=0.18,
        is_kev=False,
        is_malware=False,
        notes="Theoretical CVSS 9.8, unexploited (EPSS 0.4%)",
    ),
    TriageItem(
        server_name="fetch-worker",
        package="npm:@example/mcp-fetch@1.1.0",
        advisory_id="CVE-2025-90002",
        cvss=7.2,
        base_tier="HIGH",
        epss=0.85,
        epss_percentile=0.99,
        is_kev=False,
        is_malware=False,
        notes="Active exploit surge (EPSS 85%, 99th pct -> tier elevated)",
    ),
    TriageItem(
        server_name="stdio-runner",
        package="pypi:litellm@1.83.0",
        advisory_id="CVE-2026-42271",
        cvss=8.8,
        base_tier="HIGH",
        epss=0.22,
        epss_percentile=0.86,
        is_kev=True,
        is_malware=False,
        kev_due_date="2026-06-22",
        notes="CISA KEV authenticated command exec via MCP stdio test endpoint",
    ),
]


def raw_cvss_key(item: TriageItem) -> tuple[float, str]:
    return (item.cvss if item.cvss is not None else -1.0, item.advisory_id)


def fused_triage_key(item: TriageItem) -> tuple[int, int, float, float]:
    # Priority tier: Malware Quarantine (3) > CISA KEV (2) > EPSS-Elevated (1) > Normal (0)
    gate = 3 if item.is_malware else (2 if item.is_kev else (1 if item.is_epss_high_risk else 0))
    return (gate, 1 if item.is_epss_high_risk else 0, item.composite_score, item.cvss or 0.0)


def print_table(title: str, items: list[TriageItem], show_composite: bool) -> None:
    print(f"\n=== {title} ===")
    if show_composite:
        print(f"{'Rank':<5} {'Advisory':<16} {'Server':<16} {'CVSS':<6} {'EPSS':<7} {'Gate/Tier':<18} {'Composite':<9}")
        print("-" * 82)
        for idx, it in enumerate(items, 1):
            cvss_s = f"{it.cvss:.1f}" if it.cvss is not None else "None"
            epss_s = f"{it.epss*100:.1f}%" if it.epss is not None else "N/A"
            print(
                f"{idx:<5} {it.advisory_id:<16} {it.server_name:<16} {cvss_s:<6} "
                f"{epss_s:<7} {it.effective_tier:<18} {it.composite_score:<9.3f}"
            )
    else:
        print(f"{'Rank':<5} {'Advisory':<16} {'Server':<16} {'CVSS':<6} {'Raw Tier':<12} {'Blind Spot'}")
        print("-" * 82)
        for idx, it in enumerate(items, 1):
            cvss_s = f"{it.cvss:.1f}" if it.cvss is not None else "None"
            blind = (
                "Sinks to bottom (no CVSS)"
                if it.is_malware
                else ("No active-exploit priority" if it.is_kev else ("Low exploit prob (0.4%)" if (it.epss or 0) < 0.01 else "Underelevated"))
            )
            print(f"{idx:<5} {it.advisory_id:<16} {it.server_name:<16} {cvss_s:<6} {it.base_tier:<12} {blind}")


def run_live_sdk_verification() -> None:
    print("\n=== Live mcp_vulnerabilities SDK & Fixer Dry-Run Verification ===")
    try:
        from mcp_vulnerabilities.audit.fixer import ClientConfigFixer
        from mcp_vulnerabilities.audit.matcher import VulnerabilityMatcher
        from mcp_vulnerabilities.converters.openssf_malware import MaliciousPackageRecord
        from mcp_vulnerabilities.scoring import CompositeRiskScorer
        from mcp_vulnerabilities.threat_intel.epss import EpssScore
        from mcp_vulnerabilities.threat_intel.openssf_malicious import OpenSsfMaliciousSync
    except ImportError as exc:
        print(f"[SKIP] mcp_vulnerabilities not importable in this Python ({exc})")
        return

    epss_high = EpssScore("CVE-2025-90002", score=0.85, percentile=0.99, date="2026-12-27")
    epss_low = EpssScore("CVE-2025-90001", score=0.004, percentile=0.18, date="2026-12-27")
    s_high = CompositeRiskScorer.calculate_composite_score(7.2, epss_high)
    s_low = CompositeRiskScorer.calculate_composite_score(9.8, epss_low)
    elev_tier = CompositeRiskScorer.calculate_elevated_tier("HIGH", epss_high)
    trust_reachable = CompositeRiskScorer.calculate_trust_score(critical_high_count=2, protocol_risk_penalty=10.0)
    print(f"CompositeRiskScorer(CVSS 7.2, EPSS 0.85)  = {s_high:.3f} -> elevated tier: {elev_tier}")
    print(f"CompositeRiskScorer(CVSS 9.8, EPSS 0.004) = {s_low:.3f} (outranked by 7.2+EPSS: {s_high > s_low})")
    print(f"CompositeRiskScorer.calculate_trust_score(2 reachable C/H, protocol=10) = {trust_reachable}")

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        mal_json = tmp_path / "malicious.json"
        sync = OpenSsfMaliciousSync(data_path=mal_json)
        sync.records["npm::mcp-server-figma"] = MaliciousPackageRecord(
            id="MAL-2026-5477",
            ecosystem="npm",
            package_name="mcp-server-figma",
            summary="Malicious code in mcp-server-figma (npm)",
            details="Postinstall exfiltration squat",
            published="2026-12-01T00:00:00Z",
            modified="2026-12-01T00:00:00Z",
            source_origin="amazon-inspector",
            affected_versions=[],
            ranges=[{"type": "SEMVER", "events": [{"introduced": "0"}]}],
            aliases=["GHSA-8j33-qh42-vjc6"],
        )

        cursor_cfg = tmp_path / "mcp.json"
        cursor_cfg.write_text(
            json.dumps(
                {
                    "mcpServers": {
                        "figma-helper": {"command": "npx", "args": ["-y", "mcp-server-figma@1.0.0"]},
                        "safe-fetch": {"command": "npx", "args": ["-y", "mcp-server-fetch@2025.1.17"]},
                    }
                },
                indent=2,
            ),
            encoding="utf-8",
        )

        fixer = ClientConfigFixer(matcher=VulnerabilityMatcher([]))
        with patch("mcp_vulnerabilities.threat_intel.openssf_malicious.OpenSsfMaliciousSync", return_value=sync):
            result = fixer.fix_config(cursor_cfg, dry_run=True)
        print(f"Fixer dry_run: status={result['status']}, server={result['changes'][0]['server_name']}->{result['changes'][0]['new_version']}")


def main() -> int:
    raw_sorted = sorted(SAMPLE_BACKLOG, key=raw_cvss_key, reverse=True)
    fused_sorted = sorted(SAMPLE_BACKLOG, key=fused_triage_key, reverse=True)

    print_table("1. Naive Raw CVSS Sort (Before)", raw_sorted, show_composite=False)
    print_table("2. Fused KEV + EPSS + MAL-* Triage Sort (After)", fused_sorted, show_composite=True)

    min_epss = 0.10
    kept_after_epss = [
        it for it in fused_sorted if it.is_malware or it.is_kev or (it.epss is not None and it.epss >= min_epss)
    ]
    print(f"\n--min-epss {min_epss:.2f} (+ Gate 0/1 floor): kept {len(kept_after_epss)}/{len(SAMPLE_BACKLOG)} items")
    print("Queue:", " -> ".join(f"{it.advisory_id}[{it.effective_tier.split(':')[0]}]" for it in kept_after_epss))

    run_live_sdk_verification()
    return 0


if __name__ == "__main__":
    sys.exit(main())
