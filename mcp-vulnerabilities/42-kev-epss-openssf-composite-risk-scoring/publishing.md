# Publishing & Metadata — Article N07: Stop Triaging AI Tools by Raw CVSS: Fusing CISA KEV, EPSS, and OpenSSF Malware

## 1. Editorial Metadata

| Field | Value |
|:---|:---|
| **Article ID** | `N07` *(Candidate `#8` / Wave 7)* |
| **Title** | Stop Triaging AI Tools by Raw CVSS: Fusing CISA KEV, EPSS, and OpenSSF Malware |
| **Folder** | `mcp-vulnerabilities/42-kev-epss-openssf-composite-risk-scoring/` |
| **Draft File** | [`article.md`](article.md) |
| **Plan File** | [`plan.md`](plan.md) |
| **Technical Background** | [`technical_background.md`](technical_background.md) |
| **Comparison File** | [`comparison.md`](comparison.md) |
| **Scenario Report** | [`scenario_report.md`](scenario_report.md) |
| **Primary Persona** | `P6: SecOps / SOC & Incident Responder` |
| **Secondary Persona** | `P10: GRC / AI Governance Lead & CISO` |
| **Target Word Count** | `~1,800 words` *(actual: `2,015` words incl. YAML frontmatter)* |
| **Current Status** | `Ready` (`Planned` → `Draft` → `Review` → `Ready` → `Published`) |
| **Canonical URL (Primary: Medium)** | `-` *(Set upon Medium publication before cross-posting)* |
| **Tags / Keywords** | `secops`, `cybersecurity`, `threat-intelligence`, `appsec`, `mcp` |
| **Substack Tags (5)** | `SecOps`, `Threat Intelligence`, `AI Security`, `Vulnerability Management`, `AppSec` |
| **Dev.to Tags (max 4, `^[a-z0-9]+$`)** | `secops`, `cybersecurity`, `appsec`, `python` |

---

## 2. Platform Distribution & Submission Tracker

| Platform | Role | Status | Publication Date | Published URL | Notes / Platform Guardrails |
|:---|:---|:---:|:---:|:---|:---|
| **Medium** | **Primary Home** | Planned | - | - | Convert Markdown tables to PNG or flat lists via `scripts/publish/render_medium.py`; set canonical source here first |
| **Substack** | Cross-post #1 | Planned | - | - | Subtitle `<= 255` chars; no Markdown pipe tables; no `<a><code>` links; set `canonical_url` to Medium URL |
| **Dev.to** | Cross-post #2 | Planned | - | - | Title `<= 128` chars; 4 alphanumeric tags; set `canonical_url` to Medium URL |
| **Reddit (`r/cybersecurity`)** | Community (`1x` only) | Planned | - | - | **No inline PNG uploads** (link GitHub `blob/main/...` if needed); strict `<= 1 post/week`; `< 10%` self-promo; problem-first framing |
| **Hacker News** | Skipped | Skipped | - | - | Excluded per Wave 7 matrix (triage weighting topic fits SecOps/Medium/Substack/r/cybersecurity) |
| **LinkedIn** | Social | Planned | - | - | `<= 3,000` chars; attach `img/kev-epss-mal-fusion.png` |
| **X (Twitter)** | Social | Planned | - | - | `<= 280` chars, max 2 hashtags (`#SecOps #ThreatIntel`), attach `img/kev-epss-mal-fusion.png` |

### Pre-Staged Social Copy

- **X (`<= 280` chars):** `Stop sorting AI tool queues by raw CVSS alone: fuse CISA KEV active exploitation, EPSS probability, and OpenSSF MAL-* quarantine floors into one deterministic triage order. #SecOps #ThreatIntel` *(193 chars)*

---

## 3. Pre-Publication Quality Checklist (per `AGENT.md`)

- [x] Hook and TL;DR are in the first 150 words (third-person/hypothetical SecOps framing)
- [x] Top Author Origin Note directly after TL;DR linking `JMartynov/mcp-vulnerabilities`
- [x] Follows [`plan.md`](plan.md) outline and P6/P10 Persona & Problem-Fit Card
- [x] Persona Swap Self-Audit Gate passes (swapping to `P2` or `P5` breaks 50%+ of hook/examples/checklist)
- [x] Every CLI command, scoring weight, and code symbol verified against `mcp-vulnerabilities` (`v1.8.33` / PyPI `1.8.34`)
- [x] `scenario_report.md` and `img/*.png` generated inside isolated `labrunner` Lima VM (`lab-n07`) and cleaned up
- [x] Only `JMartynov/mcp-vulnerabilities` and `JMartynov/mcp-fingerprints` promoted (`<= 3` mentions)
- [x] Parallel tools (`Grype`, `Trivy`, `Snyk Agent Scan`, `Cisco MCP Scanner`) named fairly per [`comparison.md`](comparison.md)
- [x] Feed limitations and current code caveats stated honestly
- [x] Counts carry `"as of YYYY-MM-DD"` qualifier (`2026-12-27`)
- [x] Extended Bottom Invitation Footer present at the bottom of `article.md`
- [x] Zero pipe tables in Medium/Substack rendered payloads

---

## 4. Stage 2 & Step 8 Review Log

### Step 3 (`labrunner` VM `lab-n07`) — Verified `2026-12-29`
- Executed in isolated zero-mount Lima VM (`LimaSpec(name="lab-n07", arch="aarch64", vm_type="vz", mounts=[], ephemeral=True)`) with `mcp-vulnerabilities==1.8.34` and `mcp-fingerprints==1.6.13` from PyPI.
- Verified `lab/triage_comparison_demo.py`, `mcp-vuln audit` exit code `2` on `MAL-2026-5477`, `mcp-vuln fix --write` quarantine fields (`"disabled": true`, `"_quarantined_reason"`), and `mcp-vuln audit --min-epss 0.10 --format sarif`. Full logs in [`scenario_report.md`](scenario_report.md).

### Step 4 (3 Pre-Draft Gemini Rounds, Model: `Авто` / Auto) — `2026-12-29`
- **Round 1 (Fact-Check):** Locked `1,045` OSV / `1,047` JSON files, `428` CVSS `>= 7.0`, `2` KEV, `2` `MAL-*` vs `1` `quarantined_malicious_servers.json` scope, `float(cvss_score)` missing-EPSS fallback, CVSS vector precedence (`7.1` vs `7.2`), and `VulnerabilityMatcher._evaluate_vulnerability` bare-`audit` `is_cisa_kev` caveat.
- **Round 2 (P6/P10 Persona Fit):** Added GRC/BOD/SOC 2/ISO 42001 stake to opening hook and split Monday checklist across P6 containment and P10 audit evidence.
- **Round 3 (Style & Structure):** Locked ~1,800-word budget, zero pipe tables, single-level lists, monospace formula formatting.

### Step 8 Final Gemini Review (3 Separate Rounds, Model: `Авто` / Auto) — `2026-12-29`
- **Round 1 (Reader Value, Hook & Structure) — Attempt 1:** `VERDICT: APPROVED`. Applied non-blocking split on Section 1 opening paragraph and tightened Top Origin Note (`AGENT.md` §2 preserved).
- **Round 2 (Readability, Style & Flow) — Attempt 1:** `VERDICT: APPROVED`. Applied non-blocking sentence splits on Section 5 (`is_cisa_kev` caveat) and Section 6 (Step 3 P10 evidence loop).
- **Round 3 (Technical Accuracy, Screenshots & Compliance) — Attempt 1 → Attempt 2:** `VERDICT: CHANGES_REQUIRED` on Attempt 1 (flagged `triage-lab-output.png` bottom padding, `Gate` precedence clarity vs numeric `Composite`, `epss-sarif-audit.png` `[SAFE]`/`"1.0.0"` details, and Section 3 Gate 1 caption caveat). Re-captured `img/triage-lab-output.{svg,png}` (`1028x866`) in `lab-n07` with `G0`/`G1`/`G2` labels, updated `article.md`, `scenario_report.md`, and `lab/observed_outputs.md`, re-attached PNG via canvas paste, and received **`VERDICT: APPROVED`** on Attempt 2.
- **Attached Screenshots Verified:** `img/kev-epss-mal-fusion.png` (`1600x900`), `img/triage-lab-output.png` (`1028x866`), `img/mal-audit-exit2.png` (`920x308`), `img/mal-fix-quarantine.png` (`920x668`), `img/epss-sarif-audit.png` (`1028x848`).
