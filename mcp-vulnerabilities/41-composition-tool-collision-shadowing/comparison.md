# Competitive Comparison — Article N05 (#41): When Two Safe MCP Servers Collide: Composition-Time Tool Shadowing

This file provides the verified competitive comparison table(s) tailored for **Article N05 (`#41`)**.

- **Promoted Repos (only these two):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **Verification Basis:** Public READMEs and `mcp-vulnerabilities` architecture comparisons as of `2026-12-08`, cross-checked against live `mcp-vulnerabilities` source (`v1.8.33`) on `2026-12-27`. Re-verify external READMEs before publication per [`AGENT.md`](../../AGENT.md).
- **Legend:** ✅ documented · 🟡 partial / different approach · ➖ not documented in README · ⚠️ caveat

---

## 1. Composition-Time Multi-Server Collision & Shadowing Detection

**Use in:** N05 (`#41`) · **Story:** "single-server scanners check each server alone; composition-time checks inspect the union that your AI client actually loads."

| Capability | `mcp-vulnerabilities` (`v1.8.33`) | `mcp-fingerprints` (`v1.6.x`) | Snyk Agent Scan | Cisco MCP Scanner | MCP-Shield | Docker MCP Gateway |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **Multi-server config-union collision detection** | ✅ `audit_client_config`, `ConflictDetector` | 🟡 provides tool signatures/hashes consumed by detector | ➖ *(per-server / skills scan)* | ➖ *(single endpoint / static scan)* | ➖ *(per-server analysis)* | 🟡 gateway namespace isolation |
| **Schema divergence check (`IDENTICAL` vs `DIVERGENT`)** | ✅ compares `canonical_hash` across colliding servers | ✅ computes `canonical_hash` per tool | ➖ | ➖ | ➖ | ➖ |
| **Automated deterministic conflict resolution** | ✅ `mcp-vuln resolve-config` (`prefix`, `priority`, `report`) | ➖ | ➖ | ➖ | ➖ | 🟡 container/gateway routing |
| **SARIF v2.1.0 collision rules for CI** | ✅ `SarifReporter.generate_collision_sarif` (`MCP-STRUCTURAL-COLLISION-*`) | ➖ | ➖ | ➖ | ➖ | ➖ |
| **Web config-builder collision warning** | ✅ `detectCollisions()` in Security Explorer basket | ➖ | ➖ | ➖ | ➖ | ➖ |
| **Semantic prompt-injection scanning of descriptions** | 🟡 regex/heuristics (`analyze_tool_security`) | 🟡 control-byte / stealth codepoint checks | ✅ core feature | ✅ YARA + LLM + API | ✅ | ➖ |
| **Runtime container isolation & secret brokering** | 🟡 `proxy --sandbox docker` | ➖ | ➖ | ➖ | ➖ | ✅ core feature |

---

## 2. Honest Takeaways for Article N05

- **Complementary, not mutually exclusive:** Snyk Agent Scan, Cisco MCP Scanner, and MCP-Shield are stronger on semantic LLM/YARA prompt-injection inspection of a *single* server's descriptions; Docker MCP Gateway is built for isolated container execution and secret brokering.
- **Our distinct angle (`N05`):** Even if every individual server passes semantic and CVE checks cleanly, loading two benign servers into one `claude_desktop_config.json` or `.cursor/mcp.json` creates a flat-namespace collision risk. `mcp-vulnerabilities` evaluates the config union (`conflict_detector.py`), distinguishes identical vs. divergent schemas, emits SARIF collision rules, and resolves conflicts deterministically (`conflict_resolver.py`).
- **Honest limitations to state explicitly:**
  - `audit_client_config` is a *static* composition audit over configured passports or inline `tools` manifests; it does not catch servers that register colliding tool names dynamically after handshake via `notifications/tools/list_changed`.
  - `--strategy prefix` writes `MCP_PREFIX_<TOOL>` environment variables rather than mutating CLI `args`, which assumes the server or wrapper honors those environment variables (or that the operator pairs it with `--strategy priority` / `disabledTools`).
