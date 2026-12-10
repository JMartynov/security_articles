# Lab — Article #E05

Reproduction harness for *Merging Multi-Source Advisories with Union-Find Aliasing, Severity Arbitration, and Range Unions*.

**Status:** `Planned` — no script committed yet. `observed_outputs.md` is expected but not yet populated.

---

## 1. Prerequisites

- Python 3.12+ in a clean virtualenv.
- A read-only clone of `JMartynov/mcp-vulnerabilities` pinned to a commit SHA.
- A real multi-feed fixture from the repo **or** a synthetic fixture committed to this lab directory and labelled as synthetic in `observed_outputs.md`.

---

## 2. Reproduction Commands

```bash
cd engineering-approaches/05-union-find-advisory-fusion/lab
git clone https://github.com/JMartynov/mcp-vulnerabilities work/mcp-vulnerabilities
cd work/mcp-vulnerabilities && git rev-parse HEAD
```

Record the SHA. Then from the lab directory:

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e work/mcp-vulnerabilities
python ../run_fusion_scenario.py --repo work/mcp-vulnerabilities
```

**[PLANNED — `run_fusion_scenario.py` does not exist yet. The script plan below defines it.]**

---

## 3. Script Plan

### `run_fusion_scenario.py`

1. **Preflight** — print `git rev-parse HEAD` and `git status --porcelain` for the pinned clone.
2. **Fixture load** — load either the in-repo multi-feed fixture or `synth_fixture.json` from this lab directory. Echo the fixture provenance ("repo fixture at <path>" vs "synthetic").
3. **Order independence** — build two `CanonicalAliasGraph` instances, adding aliases in forward order and reverse order. Print the sorted partition from `get_all_clusters()` for both and assert equality.
4. **Cluster inspection** — print the full `get_cluster()` membership for the alias-connected component under test.
5. **Fusion** — run `fuse_cluster` on the resolved component and print:
   - canonical ID selected,
   - severity selected,
   - `_merge_affected_packages` result,
   - `_union_ranges` result.
6. **Range union assertion** — feed two overlapping and one disjoint interval; assert minimal, non-overlapping output.
7. **Reference dedup** — run `normalize_url` on three variants of the same URL with different tracking parameters, then `deduplicate_references`; assert one survivor.
8. **Batch** — run `fuse_all` on the full input; print input row count and output record count.
9. **Postflight** — print `git status --porcelain`; assert the working tree is unchanged.

### `synth_fixture.json`

Two or three advisory-shaped objects sharing an alias edge, deliberately differing in `id`, `aliases`, `severity`, and range representation. Every identifier inside must be visibly synthetic (e.g. `CVE-YYYY-0001`, `GHSA-aaaa-bbbb-cccc`) and the file must carry a top-level `"_synthetic": true` marker.

### `observed_outputs.md`

Not yet written. When populated it must contain, in order:

- Environment block (OS, Python, CPU, RAM).
- Pinned commit SHA.
- Fixture provenance line.
- Order-independence partition output (both orders).
- Canonical ID, severity, package list, range list.
- Reference count before/after.
- `fuse_all` input/output counts and wall-clock.
- Final `git status --porcelain` (must be empty).

---

## 4. Non-Goals

- The harness must **not** patch or modify the pinned clone.
- The harness must **not** introduce any real CVE/GHSA identifier that it did not read from an actual advisory feed.
