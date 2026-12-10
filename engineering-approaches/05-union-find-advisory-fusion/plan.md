# Plan — Article #E05: Merging Multi-Source Advisories with Union-Find Aliasing, Severity Arbitration, and Range Unions

- **Article ID:** `#E05`
- **Track & Directory:** `engineering-approaches/05-union-find-advisory-fusion/`
- **Target Audience:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P6: SecOps / SOC & Incident Responder`)*
- **Target Length:** `~2,400 words`
- **Target Platforms:** `Substack` (primary), `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `JMartynov/mcp-vulnerabilities` — `src/mcp_vulnerabilities/graph/alias_graph.py` (`CanonicalAliasGraph`), `src/mcp_vulnerabilities/dedup/fusion.py` (`AdvisoryFusionEngine`), `src/mcp_vulnerabilities/dedup/url_normalizer.py` (`normalize_url`, `deduplicate_references`)
- **Category:** Vulnerability Research & Defense
- **Score:** `35/40`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P3: Application Security (AppSec) Engineer`
- **Secondary Persona:** `P6: SecOps / SOC & Incident Responder`
- **Kind of People & Stack:** AppSec engineers who own the vulnerability ingestion pipeline behind a scanner or SBOM tool. They consume OSV, GHSA, NVD, PyPA, and vendor feeds; they write Python; they answer to a board asking "how many unique vulnerabilities are we actually exposed to?"
- **Working Scenario:** A dependency scanner reports three findings against one package version. The upstream feeds disagree: one calls it `CVE-2026-#####`, another `GHSA-xxxx-xxxx-xxxx`, a third uses a vendor-specific alias. The severity labels conflict — `HIGH` in one feed, `MODERATE` in another — and the affected-version ranges are expressed differently (one as a `RangeSpec` list, one as a single `fixed` boundary). Naively counting distinct feed rows inflates the exposure number and pages a team for the same bug three times.
- **Active Task / Goal:** Collapse the fragmented feeds into one deterministic record per real vulnerability, with a stable canonical ID, a defensible severity, and a mathematically correct union of affected ranges.
- **Current Workflow & Pain Points:** Deduplicate by string equality on `id` → misses every alias. Deduplicate by best-effort regex on package name → over-merges distinct bugs. Take "max severity" across feeds → mislabels when one feed has partial CVSS metadata and another has an authoritative score. Concatenate ranges → produces overlapping, redundant version bounds that downstream tools have to re-parse.
- **How This Article Resolves It:** `CanonicalAliasGraph` (Disjoint-Set Union-Find) merges every alias-connected component; `AdvisoryFusionEngine.fuse_cluster` selects a canonical ID by precedence (`CVE > GHSA > MAL > PYSEC > GLAD`), arbitrates severity, calls `_merge_affected_packages` to fold package entries, and `_union_ranges` to compute interval unions over `RangeSpec`s — with `_is_valid_version` guarding boundary arithmetic. `normalize_url` / `deduplicate_references` strip tracking parameters so identical advisory links collapse to one reference.
- **Concrete Before → After:**
  - **Before:** Three feed rows for one real bug; inflated counts; contradictory severities; overlapping version intervals; duplicate reference URLs differing only by `?utm_source=…`.
  - **After:** One fused record per real vulnerability; a canonical ID chosen by documented precedence; a single severity label with the arbitration rule stated; a minimal, non-overlapping interval set; deduplicated references.

---

## 1. Core Idea & Value for Readers

The transferable pattern is **treat advisory identity as a graph problem, not a string problem**. Aliases are edges; vulnerabilities are connected components; Union-Find is the right data structure because it is near-linear and handles the "this alias arrived after I already merged those two clusters" case gracefully. Everything downstream — canonical-ID selection, severity arbitration, interval union — becomes a deterministic, testable operation on a resolved component instead of a pile of heuristic regexes.

---

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Imagine an AppSec engineer preparing a quarterly exposure report who discovers that one real vulnerability is reported three times under three different identifiers, with two different severity labels and overlapping version ranges. The tool is not lying — it is faithfully echoing three upstream feeds that never agreed on what to call the same bug."

- **Framing Check:** Keep this as an explicit hypothetical ("Imagine an AppSec engineer…") or cite a real, verifiable multi-feed disagreement with a URL. Do **not** invent a first-person anecdote ("I once saw a bug counted four times…") for an event that did not happen to the author. Do not invent CVE/GHSA identifiers — any example ID must be either a real published advisory (with URL) or an obviously synthetic placeholder.

---

## 3. Section-by-Section Outline

1. **The problem: advisory identity is a graph.** Why `id` equality is wrong, why alias lists are partial and arrive out of order, and why the merge order must not affect the output.
2. **Why the naive fixes fail.** Max-severity arbitration, regex keying, and range concatenation — each fails on a concrete, defensible input.
3. **The architecture.** `CanonicalAliasGraph._ensure` / `add_alias` / `add_aliases` / `find` / `union` / `get_cluster` / `get_all_clusters` for the merge; then `AdvisoryFusionEngine.fuse_cluster` → `_merge_affected_packages` → `_union_ranges` → `_is_valid_version` for the fusion; then `normalize_url` / `deduplicate_references` for the reference layer. State the canonical-ID precedence explicitly and the severity arbitration rule explicitly.
4. **Trade-offs, edge cases, and verification.** Order-independence; the "alias arrives in a later batch" case; what happens when two clusters should have been one but no alias links them (accept, do not over-merge); how `fuse_all` composes `fuse_cluster` across the whole batch.
5. **Takeaways / Monday-morning checklist.** A five-step retrofit: model aliases as edges, pick a canonical-ID precedence and write it down, define the severity rule before you need it, implement interval union properly, and dedupe references last.

---

## 4. Multi-Platform Formatting Pre-Check

- **Substack (`substack-publish`, PRIMARY):**
  - Subtitle `<= 255` characters (draft: **147 chars** — verified).
  - **No Markdown pipe tables** — despite this being a natural place for one, the Substack version must use prose bullets or a fenced block for the precedence order and severity-arbitration rules.
  - **No `<a><code>…</code></a>`** link-wrapped code spans. If you want to show an advisory identifier, put the identifier in plain code and the URL on its own line, or in a Substack link card.
  - **No `language-text` fenced blocks.**
  - No raw `<pre><code>` reliance.
  - **Identifier hygiene:** every real advisory ID quoted in prose must have a linkable source; synthetic examples must be visibly synthetic.
- **Medium (`medium-publish`):** No pipe tables; no nested lists; `render_medium.py` before staging.
- **Dev.to (`devto-publish`):** Title `<= 128` chars (draft title is **93 chars** — ok); tags `^[a-z0-9]+$`, max 4 (planned: `security`, `osv`, `appsec`, `python`).
- **HN / Reddit (`hn-reddit-publish`):** HN title `<= 80` chars — use a shortened variant; Reddit may carry the GFM table version.
- **Social (`social-publish`):** LinkedIn `<= 3,000`; X `<= 280` per post, max 2 hashtags.

---

## 5. GitHub Repositories & Standards to Reference

- **Source repo (one mention):** `JMartynov/mcp-vulnerabilities`.
- **Adjacent repo (optional):** `JMartynov/mcp-fingerprints` — only if the article leans on the fingerprint/passport side for package identity.
- **External references / standards:**
  - OSV schema (`aliases`, `affected`, `ranges`) — the input shape the fusion engine consumes.
  - GHSA advisory format and CVE Program identifier semantics.
  - Disjoint-Set (Union-Find) with union-by-rank and path compression — the algorithmic basis.
  - RFC 3986 §6 normalization — the basis for `normalize_url`.
  - Semantic Versioning — the version-comparison assumption behind `_is_valid_version`. **[RE-VERIFY the exact comparison library or implementation before asserting SemVer 2.0.0 compliance for non-standard versions.]**

---

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `technical_background.md` — Verified symbol dossier from `mcp-vulnerabilities`.
- `scenario_report.md` — Reproducible lab outline and metrics to capture.
- `lab/README.md` — Reproduction commands and script plan.
- `img/README.md` — Diagram and screenshot specifications.
- `publishing.md` — Substack metadata, checklist, and status.
