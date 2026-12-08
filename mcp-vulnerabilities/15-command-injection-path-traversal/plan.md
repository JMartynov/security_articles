# Plan — Article #15: Command Injection & Path Traversal via Unsanitized STDIO Transports

- **Article ID:** `#15`
- **Directory:** `mcp-vulnerabilities/15-command-injection-path-traversal/`
- **Target Audience:** Vulnerability researchers
- **Target Length:** 2,000 words.
- **Companion Article:** None
- **Promoted Repos (Strict Limit):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) & [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)

---

## 1. Core Idea & Value for Readers

Classic CWE-77, CWE-78, and CWE-22 bugs, now reachable through an LLM's arguments.

## 2. Opening Hook

> A one-line tool handler, and the prompt that turns it into RCE.

## 3. Section-by-Section Outline

1. Vulnerable patterns (`shell=True`, `exec`, unchecked `path.join`)
2. why an LLM makes a good fuzzer
3. real advisories
4. fixed versions of the patterns
5. reachability analysis — `CompositeRiskScorer.calculate_trust_score` (`scoring.py`) weights unreachable vulnerabilities separately, over `973` OSV 1.6 advisories (as of `2026-12-08`).

## 4. Soft Tool Tie-In (DATA + LAB)

- **Format:** `DATA + LAB`
- **Angle:** CWE breakdown from the mcp-vulnerabilities DB (`973` advisories, as of `2026-12-08`); `mcp-vuln audit-transitive --reachable-only` and `mcp-vuln lookup <CVE>`, with trust scores from `CompositeRiskScorer.calculate_trust_score` (`scoring.py`).
- **Rule Check:** Mention `mcp-fingerprints` / `mcp-vulnerabilities` at most 2–3 times; keep ~90% of the article tool-agnostic and immediately useful. Always include the disclosure footer.

## 5. GitHub Repositories & Standards to Reference

- **Promoted Tools:**
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References (compare/cite only):**
  - modelcontextprotocol/servers (filesystem server advisories, e.g. CVE-2025-53109; verify the details first), punkpeye/mcp-remote (CVE-2025-6514).

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`comparison.md`](comparison.md) — Pre-selected comparison matrix against parallel tools for this topic.
- [`article.md`](article.md) — Pre-populated draft template ready for writing.
- [`publishing.md`](publishing.md) — Publishing metadata, target platforms, submission logs, and checklist.
