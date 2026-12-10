# Plan — Article E14: Catching Post-Release Tampering When Tool Digests Change Without a Version Bump

- **Article ID:** `E14`
- **Track & Directory:** `engineering-approaches/14-post-release-hash-drift-tamper-detection/`
- **Target Audience:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P6: SecOps / SOC & Incident Responder`)*
- **Target Length:** `~2,200 words`
- **Target Platforms:** `Substack` (primary), `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `mcp-fingerprints` `1.4.34` -> `src/mcp_fingerprints/drift_detector.py`; `mcp-vulnerabilities` `1.7.79` -> `src/mcp_vulnerabilities/audit/tamper_detector.py`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P3: Application Security (AppSec) Engineer`
- **Kind of People & Stack:** AppSec engineers owning supply-chain review and PR gates — signed passports, SBOMs, CycloneDX/SPDX exports, GitHub Actions scheduled jobs, webhook alerting.
- **Working Scenario:** Consider a team that pinned an MCP server release last quarter. The upstream re-tags the same version with modified tool definitions; every lockfile still reads the identical version string.
- **Active Task / Goal:** Prove this week that approved third-party connectors have not changed since approval — without a manual re-review of every server.
- **Current Workflow & Day-to-Day Progress:** Version pinning and lockfile diffs are treated as tamper evidence; progress stalls because a same-version change produces no diff anywhere in the dependency graph.
- **Pain Points & Core Blind Spot:** Version identity is not content identity — a digest change under a stable version is invisible to lockfiles, SBOM consumers, and advisory matching.
- **How This Article Resolves It:** Compare stored passport digests against freshly observed ones (`compare_passports_for_drift`), classify incidents (`TamperIncident`, `DriftAuditReport`), and escalate through `verify_server_integrity` / `SupplyChainTamperDetector` plus webhook dispatch.
- **Concrete Before -> After:**
  - **Before:** Silent same-version modification is discovered only when an agent behaves unexpectedly.
  - **After:** A scheduled drift audit emits a classified incident and a compliance-shaped report before the next agent run.

## 1. Core Idea & Value for Readers

Pin content, not just versions. A passport digest is a claim about bytes; drift detection turns that claim into a continuous check — the same pattern any team can apply to container digests, tool schemas, or vendored scripts.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "A version number can stay identical on paper while the underlying code or definition behind it silently changes."

- **Framing Check:** Hypothetical/third-person only. Naming a real registry incident requires a verified advisory URL; registry re-tag behaviour is described generically otherwise.

## 3. Section-by-Section Outline

1. **The failure mode:** version-as-identity and why lockfiles cannot see it.
2. **Why naive fixes fail:** checksums in lockfiles cover archives, not server tool surfaces; re-running `npm install` verifies integrity of the wrong artifact.
3. **Core mechanism:** `load_passports_map` -> `compare_passports_for_drift` -> `DriftAuditReport` / `TamperIncident` -> `format_drift_report` and `dispatch_drift_webhook`; escalation via `SupplyChainTamperDetector.verify_server_integrity` and `TamperReport.to_compliance_report`.
4. **Trade-offs and edge cases:** legitimate republishes, `extract_package_from_server_config` resolution, alert fatigue, and webhook failure modes.
5. **Takeaways:** a drift-audit cadence and incident taxonomy you can adopt in an afternoon.

## 4. Multi-Platform Formatting Pre-Check

- **Substack (primary):** subtitle `<= 255` chars; no Markdown pipe tables — incident taxonomy is a bullet list; no `<a><code>...</code></a>` links; no `language-text` fenced blocks — tag fences (`python`, `bash`, `json`).
- **Medium:** no pipe tables, no nested lists; convert via `scripts/publish/render_medium.py`.
- **Dev.to:** title `<= 128` chars; max 4 lowercase alphanumeric tags.
- **HN / Reddit:** HN title `<= 80` chars; Reddit supports fenced code.
- **LinkedIn / X:** LinkedIn `<= 3,000` chars; X `<= 280` chars per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference

- **Promoted repos (max 3 mentions each):** `JMartynov/mcp-fingerprints`, `JMartynov/mcp-vulnerabilities`
- **External:** CycloneDX 1.5, SPDX 2.3, Sigstore/cosign signatures, OSV schema `1.6.0`.

## 6. Local Files in This Article Folder

- `plan.md`, `technical_background.md`, `scenario_report.md`, `publishing.md`
- `lab/` — Same-version tamper harness and capture plan.
- `img/` — Drift-audit pipeline diagram and screenshot specs.
