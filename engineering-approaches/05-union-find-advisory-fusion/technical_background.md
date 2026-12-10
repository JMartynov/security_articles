# Technical Background — Article #E05

**Topic:** Merging Multi-Source Advisories with Union-Find Aliasing, Severity Arbitration, and Range Unions
**Source repository:** `JMartynov/mcp-vulnerabilities`
**Dossier compiled:** `2026-12-10`
**Verification policy:** Every symbol named below is quoted from the listed source file. Any count, timing, or merged-record statistic that is not read verbatim from a committed test or fixture is marked **[PLANNED — measure during lab run]**. No advisory identifier (CVE, GHSA, MAL, PYSEC, GLAD) may be invented in the drafted article.

---

## 1. Problem Statement

Multi-source vulnerability ingestion produces *near-duplicates*: the same underlying vulnerability described by several feeds under different identifiers, with partial alias lists, conflicting severity labels, and overlapping version ranges. The engineering question is not "how do we dedupe strings?" but "how do we resolve *identity* deterministically, so that the merged output does not depend on feed arrival order?"

---

## 2. Layer 1 — Identity as a Graph

Verified symbols in `src/mcp_vulnerabilities/graph/alias_graph.py`, class `CanonicalAliasGraph`:

| Symbol | Role |
|:---|:---|
| `_ensure` | Interns a node; makes sure the identifier exists in the structure before any edge is added. |
| `add_alias` | Adds one alias edge between a record and an identifier. |
| `add_aliases` | Bulk form of `add_alias`. |
| `find` | Find with the Disjoint-Set representative semantics (path compression expected — **[RE-VERIFY whether path compression is implemented]**). |
| `union` | Merge two components. |
| `get_cluster` | Return the full set of identifiers in the component containing a given identifier. |
| `get_all_clusters` | Enumerate all disjoint components. |

**The claim the article can defend:** identity resolution is order-independent because Union-Find's `union` is commutative on components. Feed arrival order changes the *representative* chosen internally, but `get_cluster` and `get_all_clusters` return the same partition.

**Do not claim** union-by-rank or path-compression complexity bounds unless the source file implements them — this must be re-verified before it appears in prose.

---

## 3. Layer 2 — Fusing a Resolved Cluster

Verified symbols in `src/mcp_vulnerabilities/dedup/fusion.py`, class `AdvisoryFusionEngine`:

| Symbol | Role |
|:---|:---|
| `fuse_cluster` | Takes the members of one resolved cluster and produces one fused record. |
| `fuse_all` | Composes `fuse_cluster` across all clusters. |
| `_merge_affected_packages` | Folds the per-feed `affected` package lists into one deduplicated list. |
| `_union_ranges` | Computes the union of `RangeSpec` sets — this is interval union, not concatenation. |
| `_is_valid_version` | Guards the boundary arithmetic used by `_union_ranges`. |

**Canonical-ID precedence** (stated in the article as the documented rule): `CVE > GHSA > MAL > PYSEC > GLAD`. **[RE-VERIFY the exact ordering and the exact tie-break behavior against the source — the article must quote the implemented precedence, not an assumed one.]**

**Severity arbitration** must be described as the implementation actually behaves. If the engine takes the maximum severity across feeds, say so; if it prefers a specific feed's label, say so. Do **not** invent a "most authoritative feed wins" rule unless the source does that.

**Why `_union_ranges` matters editorially:** the interesting engineering content is that `fixed` / `introduced` boundaries form intervals that must be merged mathematically, and that `_is_valid_version` exists because a malformed version string must not silently collapse an interval.

---

## 4. Layer 3 — Reference Deduplication

Verified symbols in `src/mcp_vulnerabilities/dedup/url_normalizer.py`:

- `normalize_url` — canonicalises a reference URL (scheme/host casing, tracking-parameter stripping). The article must state only the normalizations that are actually performed; the exact parameter blocklist is **[RE-VERIFY]**.
- `deduplicate_references` — collapses the reference list after normalization.

**Editorial point:** this layer is unglamorous but it is what turns "eleven references for one advisory, nine of them the same URL with different `utm_*` tags" into a short, citable list. It is also the layer most likely to accidentally *drop* a genuinely distinct reference if normalization is too aggressive — call that trade-off out explicitly.

---

## 5. What the Article Must Not Claim

- **No invented advisory IDs.** Every quoted CVE/GHSA/MAL/PYSEC/GLAD identifier must be either real (with a linkable source) or visibly synthetic (`CVE-YYYY-NNNNN` as a literal placeholder that cannot be mistaken for real).
- **No invented dedup ratios.** "Merged 5,000 rows into 2,000 records" must come from a lab run against a pinned input set. Until then: **[PLANNED — measure during lab run]**.
- **No invented severity mapping.** State exactly what the code does.
- **No implied SemVer 2.0.0 compliance** for `_is_valid_version` unless verified.

---

## 6. Facts to Re-Verify Before Publication

1. The literal canonical-ID precedence tuple in `fuse_cluster`, including tie-break behavior when two identifiers of the same class collide.
2. The literal severity arbitration rule (max, feed precedence, CVSS score comparison, or something else).
3. Whether `_union_ranges` operates on `RangeSpec` objects, version strings, or both, and whether it merges adjacent intervals or only overlapping ones.
4. The exact failure mode of `_is_valid_version` on a non-SemVer version string (raise, return `False`, or coerce).
5. The exact normalizations performed by `normalize_url` (parameter blocklist, scheme downgrade, trailing slash).
6. Whether `CanonicalAliasGraph` implements union-by-rank and path compression.
7. Whether `get_all_clusters` returns clusters as sets, lists, or fused records.

---

## 7. Acceptance Criteria for the Drafted Article

- [ ] Every symbol named in prose exists in the named file.
- [ ] The canonical-ID precedence is quoted from the implementation, not paraphrased from memory.
- [ ] The severity arbitration rule is stated as implemented.
- [ ] Every advisory identifier is real (with a link) or visibly synthetic.
- [ ] Every merge statistic carries an input-set description and `as of YYYY-MM-DD`.
- [ ] Substack rendering verified: no pipe tables, no `<a><code>…</code></a>`, no `language-text` fences.
- [ ] The `mcp-vulnerabilities` mention count is `<= 3`.
