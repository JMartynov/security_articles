# Technical Background — Article #E08

**Source repository:** `JMartynov/mcp-fingerprints` *(public; Python package `mcp_fingerprints`)*
**Verified as of:** `2026-12-10`
**Verification status:** File paths and symbol names below are confirmed against the repository. Behavioural statements that follow from a symbol's name and the documented mechanism are marked **[DERIVED]**. Anything requiring module inspection or measurement is marked **[RE-VERIFY]** and must not be asserted in `article.md` until checked.

---

## 1. Module Map

| File | Symbols |
|---|---|
| `src/mcp_fingerprints/canonicalizer.py` | `canonicalize_json`, `compute_sha256`, `extract_tool_signature`, `compute_toolset_canonical_hash`, `build_version_fingerprint` |
| `src/mcp_fingerprints/index.py` | `FingerprintFastIndex` — `_normalize_key`, `register_package`, `load_from_directory`, `load_from_snapshot`, `get_candidate_packages_for_tools`, `find_package_by_hint_or_alias`, `lookup` |
| `src/mcp_fingerprints/matcher.py` | `FingerprintMatcher` — `register_package`, `load_from_directory`, `total_packages`, `total_version_signatures` |

Dependency direction is one-way: `canonicalizer` has no knowledge of the index or the matcher; `index` consumes canonical digests; `matcher` composes both. This is what lets the canonical hash be reused outside the matcher (drift gates, SBOM binding) without dragging the catalog with it.

---

## 2. `canonicalizer.py` — Order-Independent Hashing

### 2.1 `canonicalize_json`

**[DERIVED]** Recursively walks a parsed JSON structure and emits a canonical form in which object keys are sorted deterministically, so two dicts with identical members but different insertion order serialise identically. The recursive aspect is the substance: shallow `sort_keys=True` handles only the top level.


**[RE-VERIFY]** Critical questions that change the article's central claim:
- Does it sort arrays, and under what condition? Sorting `required` is safe; sorting a `oneOf` or an enum with meaningful order is not. If arrays are sorted unconditionally, `article.md` must state that limitation explicitly.
- Does it preserve non-ASCII as-is or escape it? Two escaping policies produce two digests for the same string.
- Does it normalise number representation (e.g. `1.0` vs `1`)? This is the difference between a hash that matches RFC 8785 and one that does not.
- Does it return a string or a nested structure?

### 2.2 `compute_sha256`

**[DERIVED]** The single digest primitive: SHA-256 over an already-canonical byte string. Every other hash in the package funnels through this function, which means the canonicalisation policy and the digest are auditable in one place.

**[RE-VERIFY]** Whether it accepts `str` and encodes internally (and with which encoding) or requires `bytes` — relevant because an encoding mismatch is a classic silent-divergence bug.

### 2.3 `extract_tool_signature`

**[DERIVED]** Reduces a full MCP tool definition to the fields that constitute identity: tool `name`, `description`, `inputSchema` (and, per MCP, `outputSchema` where present), plus behaviour annotations such as `readOnlyHint`/`destructiveHint`. The reduction is what makes the digest stable — volatile metadata (server version, transport, timestamps) is excluded.

**[RE-VERIFY]** The exact field allowlist. The article must present it as "identity-bearing fields", not enumerate a list it has not read.

### 2.4 `compute_toolset_canonical_hash`

**[DERIVED]** Composes per-tool signatures into a toolset-level digest. Because a toolset is a set, composition must be order-independent — sorting tool signatures before folding them together. This is where a naive implementation most often reintroduces order sensitivity: hashing each tool correctly, then hashing the resulting list in list order.

**[RE-VERIFY]** Whether composition is concatenation-then-hash or an incremental fold, and whether tool names participate in the ordering key.

### 2.5 `build_version_fingerprint`

**[DERIVED]** Binds a toolset digest to a package identity and version, producing the record the catalog stores. This is the join point between "what the tools are" (semantic) and "which release shipped them" (historical).

**[RE-VERIFY]** Package identifier format (registry + name? purl?) and whether version is required or optional.

---

## 3. `index.py` — Five Inverted Indices

### 3.1 `_normalize_key`

**[DERIVED]** The single normalisation function applied to every index key at both **write** and **query** time. Symmetry is the invariant that matters: if ingest lowercases and query does not, the index silently misses. The article should make this the headline lesson of the index section.

**[RE-VERIFY]** What it normalises — case folding, separator unification (`_` vs `-`), whitespace, scope prefixing, Unicode normalisation (NFKC?).

### 3.2 The five indices

The package maintains **5** inverted indices (per the candidate specification). Their exact partition is **[RE-VERIFY]**; the working hypothesis, to be confirmed by reading `index.py` before drafting, is:

| # | Hypothesis | Query entry point |
|---|---|---|
| 1 | toolset canonical hash → package IDs | `lookup` |
| 2 | individual tool name → package IDs | `get_candidate_packages_for_tools` |
| 3 | package name / registry identifier → package ID | `find_package_by_hint_or_alias` |
| 4 | alias → package ID | `find_package_by_hint_or_alias` |
| 5 | capability / behaviour tag → package IDs | `get_candidate_packages_for_tools` |

The article should describe the *shape* (key → posting list, five orthogonal key spaces, intersect-and-rank on query) and only name the exact partition once confirmed.

### 3.3 `register_package`

**[DERIVED]** The ingest-side writer: given a package record, computes each index key under `_normalize_key` and appends the package ID to the corresponding posting list. Called once per package per load; not on the query path.

**[RE-VERIFY]** Whether duplicate registration is idempotent or produces duplicate postings (which would distort candidate ranking).

### 3.4 `load_from_directory` / `load_from_snapshot`

**[DERIVED]** Two bulk-ingest paths over the same `register_package`: one reading a catalog directory of per-package files (development / local builds), one reading a published snapshot artifact (distribution). Both must converge on identical index state for a given corpus — a difference between them would be a serious correctness bug worth calling out.

**[RE-VERIFY]** Snapshot format (JSON Lines? single JSON? compressed?) and whether loading verifies integrity.

### 3.5 `lookup`

**[DERIVED]** The direct-hit path: exact canonical hash → package. This is the fast path the cascade is built around; the article's latency story depends on it being a dictionary access rather than a scan.

**[RE-VERIFY]** Return type on miss (`None` vs empty list) and whether it can return multiple packages (hash collisions, forked packages sharing a toolset).

### 3.6 `find_package_by_hint_or_alias`

**[DERIVED]** Resolves a human-supplied or registry-supplied identifier to a package ID via the name and alias indices. This is the entry point for "the user typed a package name" and for resolving alternate spellings of the same server.

**[RE-VERIFY]** Precedence between hint and alias on conflict.

### 3.7 `get_candidate_packages_for_tools`

**[DERIVED]** The pruning primitive and the reason `O(N)` scans disappear: given a set of tool names (or signatures), intersect/union the relevant posting lists and return a small candidate set. `matcher.py` then scores only these.

**[RE-VERIFY]** The ranking/truncation policy — is there a cap on candidates returned, and how are multi-tool queries combined (intersection for precision, union with frequency weighting for recall)?

---

## 4. `matcher.py` — Three-Layer Cascade

### 4.1 Lifecycle symbols

| Symbol | Role |
|---|---|
| `register_package` | Feeds the matcher's catalog and the underlying index |
| `load_from_directory` | Bulk load from an on-disk catalog |
| `total_packages` | Reported catalog size — the denominator for any "N packages" claim |
| `total_version_signatures` | Reported signature count — larger than `total_packages` because one package has many versions |

**Rule for `article.md`:** any "N,NNN packages" or "M,MMM signatures" number must come from these accessors at a stated commit and date, not from memory. `total_packages` and `total_version_signatures` are different quantities and must not be used interchangeably.

### 4.2 The cascade

**[DERIVED]** Three layers, strictly ordered by cost:

1. **Exact canonical hash.** `lookup` against the toolset-hash index. Terminates on hit.
2. **Index-pruned topological similarity.** `get_candidate_packages_for_tools` narrows the corpus; each candidate is scored by **weighted Jaccard** over tool topology (shared tool names, and arguably schema-shape overlap). Weights should reflect discriminative power — a ubiquitous tool name is weak evidence, a rare one is strong.
3. **Capability Jaccard.** Broader, cheaper-per-candidate comparison over capability/behaviour tags, used to produce a ranked shortlist or a "no confident match" verdict.

**[RE-VERIFY]**
- The similarity thresholds for layers 2 and 3 (and whether they are module constants).
- Whether layer 2 and 3 both return scores or layer 3 is a tiebreaker only.
- Whether a failure at all three layers returns "unknown" explicitly, or the best-scoring candidate with a confidence value.

The article must present the cascade as *cost-ordered escalation*, not claim specific thresholds until confirmed.

---

## 5. Why the Two Invariants Are Independent

A useful structural point for the article: canonicalisation and indexing fail in different ways and neither fixes the other.

| | Canonicalisation broken | Canonicalisation correct |
|---|---|---|
| **Indexing broken** | Every query is wrong *and* slow | Correct answers, unacceptable latency |
| **Indexing correct** | Fast, confidently wrong answers | The intended system |

The diagonal is what makes the pattern worth writing about: you can unit-test each invariant separately, and a regression in one produces a distinct, diagnosable symptom.

---

## 6. Open Questions to Resolve Before Drafting

- **[RE-VERIFY]** Array-ordering policy in `canonicalize_json` and its documented limitation.
- **[RE-VERIFY]** Number and Unicode normalisation policy; relationship to RFC 8785.
- **[RE-VERIFY]** Tool-signature field allowlist.
- **[RE-VERIFY]** The actual five index key spaces.
- **[RE-VERIFY]** Candidate ranking/truncation in `get_candidate_packages_for_tools`.
- **[RE-VERIFY]** Layer-2/layer-3 thresholds and miss semantics.
- **[RE-VERIFY]** `total_packages` / `total_version_signatures` values at a pinned commit.

**Benchmark targets are planned, not measured.** Any statement of the form "exact hits resolve in X µs", "resolves N% of inputs at layer 1", or "candidates per query is under K" must be produced by `lab/` and recorded in `observed_outputs.md` with a date and commit.
