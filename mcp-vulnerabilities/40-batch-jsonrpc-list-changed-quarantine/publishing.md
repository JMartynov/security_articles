# Publishing & Metadata — Article #N03: Mutating Tool Contracts Mid-Session: Quarantining `tools/list_changed` in MCP Proxies

## 1. Editorial Metadata

| Field | Value |
|:---|:---|
| **Article ID** | `#N03` *(Candidate `#9` · Wave 3)* |
| **Title** | Mutating Tool Contracts Mid-Session: Quarantining `tools/list_changed` in MCP Proxies |
| **Folder** | `mcp-vulnerabilities/40-batch-jsonrpc-list-changed-quarantine/` |
| **Plan File** | [`plan.md`](plan.md) |
| **Technical Background** | [`technical_background.md`](technical_background.md) |
| **Comparison File** | [`comparison.md`](comparison.md) |
| **Primary Audience** | `P1: AI Platform / Agent Engineer` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)* |
| **Target Word Count** | `~1,800 words` |
| **Current Status** | `Published (Dev.to)` (`Planned` → `Draft` → `Review` → `Ready` → `Published`) |
| **Draft File** | [`article.md`](article.md) |
| **Primary Platform** | `Substack` *(canonical)* → `Dev.to` → `Medium` |
| **Substack Tags (5)** | `MCP`, `AI Security`, `Agent Engineering`, `JSON-RPC`, `AppSec` |
| **Dev.to Tags (max 4)** | `mcp`, `security`, `python`, `architecture` |
| **Required Diagram** | `img/batch-quarantine-fsm.svg` → `img/batch-quarantine-fsm.png` |

---

## 2. Platform Distribution & Submission Tracker

| Platform | Status | Publication Date | Published URL | Notes |
|:---|:---:|:---:|:---|:---|
| **Substack** *(Primary)* | Planned | - | - | Canonical home; no Markdown pipe tables; subtitle `<= 255` chars |
| **Dev.to** *(Cross-post)* | Published | 2026-12-30 | https://dev.to/ivan_martynov/mutating-tool-contracts-mid-session-quarantining-toolslistchanged-in-mcp-proxies-3bm | `canonical_url` set to GitHub Pages; AI-assisted disclosure set; tags: `mcp`, `security`, `python`, `architecture` |
| **Medium** *(Cross-post)* | Planned | - | - | Convert tables/code via `render_medium.py`; set canonical URL |
| **Reddit (`r/mcp`)** *(1x)* | Planned | - | - | `Showcase` flair + inline `img/batch-quarantine-fsm.png` |
| **Hacker News** | Planned | - | - | Exact title (`69c`): `Quarantining MCP tools/list_changed mutations inside JSON-RPC batches` |
| **LinkedIn / X** | Planned | - | - | X (`<= 280c`, max 2 tags `#MCP #Security`); LinkedIn (`<= 3,000c`) |

---

## 3. Pre-Publication Quality Checklist (per `AGENT.md`)

- [x] `plan.md`, `comparison.md`, `technical_background.md`, `publishing.md` scaffolded
- [x] `lab/` standalone script verified locally (clean → batch quarantine → re-verify vs. tamper lock)
- [x] `img/batch-quarantine-fsm.svg` and `img/batch-quarantine-fsm.png` generated and visually verified
- [x] Stage 2 `labrunner` zero-mount Lima VM verification completed (`scenario_report.md` + terminal PNGs)
- [x] `article.md` drafted with Top Origin Note, Persona Card adherence, and Extended Bottom Invitation Footer
- [x] Hook and TL;DR in the first 150 words; 3-sentence third-person hook verified
- [x] Persona Swap Self-Audit Gate passed (`P1`/`P9` stack-locked)
- [x] Every CLI command and code snippet verified against live repo (`mcp-vulnerabilities` `1.8.34` PyPI / `1.8.33` repo)
- [x] Only `JMartynov/mcp-vulnerabilities` and `JMartynov/mcp-fingerprints` promoted (`<= 3` mentions)
- [x] Alternative tools named fairly using `comparison.md`; limitations stated honestly
- [x] Step 8 Gemini Review completed (`VERDICT: APPROVED` across Rounds 1, 2, and 3)

---

## 4. Step 4 & Step 8 Gemini Review Log (`2026-12-29`)

### Step 4 — Pre-Draft Rounds (3 Rounds, Fresh Gemini Tab, Model: `Авто` / `Auto`)
- **Round 1 (Fact-Check & Technical Background Alignment):** Locked `ProxyPolicyEngine` state precedence (`drift_locked` before `quarantined`), `McpHttpProxy` shared `threading.Lock` + two-pass ordering vs. `McpStdioProxy` sequential wire order, `mode="audit"` vs. `mode="block"`, `nextCursor` pagination caveat, and control-plane vs. data-plane boundaries.
- **Round 2 (Persona Needs & Problem-Fit):** Passed Persona Swap Test (`P1`/`P9`); added concrete LangGraph/PydanticAI `-32001` retry (`TOOLS_LIST_CHANGED_QUARANTINE`) vs. fail-closed (`CONNECT_TIME_DRIFT_BLOCKED`) handler and side-by-side transport semantics.
- **Round 3 (Style & Structure Polish):** Locked `~1,800`-word Substack/Medium-safe layout (zero Markdown pipe tables; structured bullet lists + 3 embedded PNGs; `<= 3` repo mentions).

### Step 8 — Final Review Rounds (3 Separate Rounds, Fresh Gemini Tab, Model: `Авто` / `Auto`)

| Round | Attempt | Verdict | Attachments Verified | Summary of Applied Fixes |
|:---:|:---:|:---:|:---|:---|
| **Round 1** *(Customer Fit, Hook & Structure)* | 1 of 3 | `VERDICT: APPROVED` | — | Applied 3 `[GEMINI_FIXABLE]` `NON-BLOCKING` tweaks: tightened hook consequence sentence, added JSON-RPC 2.0 batch lead-in, and scoped Monday Step 2 `--mode block` rollout to staging first. |
| **Round 2** *(Readability, Style & Flow)* | 1 of 3 | `VERDICT: APPROVED` | — | Applied 3 `[GEMINI_FIXABLE]` `NON-BLOCKING` sentence splits in Sections 1, 3, and 4 for `12–20` word pacing. |
| **Round 3** *(Technical Accuracy, Screenshots & Compliance)* | 1 of 3 | `VERDICT: CHANGES_REQUIRED` | `batch-quarantine-fsm.png` (`1120x680`), `terminal-batch-quarantine-demo.png` (`1055x470`), `terminal-cli-http-proxy.png` (`1055x416`) | Fixed 3 `NON-BLOCKING` items: matched `/tmp/venv/bin/python /tmp/demo_batch_quarantine.py 2>/dev/null` in Section 4, reconciled abbreviated vs. full `mcp-vuln proxy` flags with `terminal-cli-http-proxy.png`, and updated `img/batch-quarantine-fsm.{svg,png}` subtitle from `v1.8.33` to `v1.8.34`. |
| **Round 3** *(Technical Accuracy, Screenshots & Compliance)* | 2 of 3 | `VERDICT: APPROVED` | `batch-quarantine-fsm.png` (`1120x680`), `terminal-batch-quarantine-demo.png` (`1055x470`), `terminal-cli-http-proxy.png` (`1055x416`) | Zero remaining findings. |
