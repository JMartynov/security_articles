# Competitive Comparison — Article #02: Deterministic Tool Hashing: Preventing Order-Dependence Flaws in Agent Schema Verification

This file provides the verified competitive comparison table(s) tailored for **Article #02**.

- **Promoted Repos (only these two):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **Verification Basis:** Public READMEs as of `2026-12-08`. Re-verify before publication per [`AGENT.md`](../../AGENT.md).
- **Legend:** ✅ documented · 🟡 partial / different approach · ➖ not documented in README · ⚠️ caveat

---

## 2. Tool Integrity, Rug Pulls & Drift

**Use in:** #02, #11, #13, #23, #25, #27 · **Story:** "detecting *change* needs a trustworthy *baseline*."

| Capability | mcp-fingerprints | mcp-vuln | Snyk Agent Scan | Cisco MCP Scanner | MCP-Shield |
|---|:---:|:---:|:---:|:---:|:---:|
| Order-invariant canonical tool hash | ✅ `canonical_hash`, `toolset_canonical_hash` | ➖ | ➖ | ➖ | ➖ |
| Separate **description** hash (catches text-only rug pulls) | ✅ `description_hash` | ➖ | ➖ | ➖ | ➖ |
| Public catalog of known-good hashes per version | ✅ 6,666 passports | 🟡 consumes passports (`correlate`) | ➖ | ➖ | ➖ |
| Same-version tamper severity (CRITICAL / HIGH / MEDIUM) | ✅ `detect-drift` | ➖ | ➖ | ➖ | ➖ |
| Workstation baseline + CI fail on drift | ✅ `scan-configs --save-baseline / --diff --fail-on-drift` | ✅ `audit --save-baseline / --diff --fail-on-drift` | ➖ | ➖ | ➖ |
| Continuous drift monitor daemon | ➖ | ✅ `monitor` | 🟡 background/fleet mode | ➖ | ➖ |
| Bait-and-switch probing (different client IDs) | ➖ | ➖ | ➖ | ➖ | ✅ `--identify-as` |
| Signed feed provenance | ➖ | ✅ `verify-feed` (Sigstore) | ✅ signed release checksums (binary) | ➖ | ➖ |

**Honest takeaways:**
- This is the **strongest differentiator**. No other tool here documents canonical tool hashing, a public hash catalog, or same-version tamper classification.
- Credit MCP-Shield's `--identify-as` in #08. It's the only documented bait-and-switch probe, and neither of our tools has one.

---
