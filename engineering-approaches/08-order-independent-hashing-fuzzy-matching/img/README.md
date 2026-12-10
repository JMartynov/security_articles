# Images — Article #E08

**Status:** `Planned` — specifications only; no assets produced yet.
**Convention:** every figure ships as `.svg` (source, committed) plus `.png` (2x raster). Palette restricted to `#0b7285`, `#c92a2a`, `#495057`, `#f1f3f5`.

---

## 1. Figure Inventory

| ID | File | Type | Purpose |
|---|---|---|---|
| `F1` | `img/F1-canonicalization-pipeline.svg` / `.png` | Pipeline diagram | raw toolset → `extract_tool_signature` → `canonicalize_json` → `compute_sha256` → `compute_toolset_canonical_hash` → `build_version_fingerprint` |
| `F2` | `img/F2-permutation-equivalence.svg` / `.png` | Converging-lines diagram | three differently-ordered serialisations → one digest |
| `F3` | `img/F3-five-indices-fanout.svg` / `.png` | Index construction diagram | `register_package` writing into 5 indices; `lookup` / `get_candidate_packages_for_tools` / `find_package_by_hint_or_alias` reading |
| `F4` | `img/F4-three-layer-cascade.svg` / `.png` | Flowchart | layer 1 exact → layer 2 pruned topology → layer 3 capability, with cost axis |
| `F5` | `img/F5-two-invariants-matrix.svg` / `.png` | 2×2 matrix | canonicalisation correct/broken × indexing correct/broken |

---

## 2. `F1` — Canonicalisation Pipeline

Horizontal left-to-right chain of five boxes, each labelled with the exact symbol name in monospace and a one-line role beneath:

1. `extract_tool_signature` — "keep identity-bearing fields"
2. `canonicalize_json` — "recursive key sort"
3. `compute_sha256` — "digest primitive"
4. `compute_toolset_canonical_hash` — "order-independent composition"
5. `build_version_fingerprint` — "bind to package + version"

Above the chain: a faint "volatile input" lane showing `server version`, `transport`, `timestamps` being dropped at box 1, with the arrow terminating in a small trash glyph — the visual argument that the reduction is what buys stability.

Below box 2, a callout: *array-ordering policy is a design decision, not a detail* — dashed, annotated `[RE-VERIFY]` until confirmed.

---

## 3. `F2` — Permutation Equivalence

Three stacked input lanes, each rendering the same three-tool set with different ordering:

- Lane 1: keys alphabetical
- Lane 2: keys reversed
- Lane 3: tools list order shuffled, `required` reversed

All three converge on a single cylinder labelled `sha256:…` with the caption *"one meaning, one digest."*

Beside it, a **negative control** mini-panel: one tool's `description` changed by a single word → different digest. The pair is the whole point: invariance on the left, sensitivity on the right.

---

## 4. `F3` — Five Indices Fan-Out

Left: a package record. Centre: five vertical index columns, numbered `1`–`5`, each with a placeholder key label (`toolset_hash`, `tool_name`, `package_name`, `alias`, `capability`) marked `[RE-VERIFY]` until `index.py` is read.

Arrows from `register_package` fan out to all five columns (write path, solid, `#0b7285`).

Right: three reader boxes — `lookup`, `get_candidate_packages_for_tools`, `find_package_by_hint_or_alias` — each with arrows from only the columns it consults.

Bottom band: a single wide arrow labelled `candidates` feeding into a `FingerprintMatcher` box, visually contrasting "catalogue-scale input" with "handful-scale output."

Annotate `_normalize_key` once across the top: *"same normalisation on write and read"* — this is the failure mode the figure exists to prevent.

---

## 5. `F4` — Three-Layer Cascade

Flowchart with a horizontal cost axis beneath it (`cheap → expensive`).

- Node `L1: exact canonical hash` — smallest box, widest input arrow, label `lookup()`
- Miss arrow → `L2: index-pruned topological similarity`, medium box, label `get_candidate_packages_for_tools()` + weighted Jaccard
- Miss arrow → `L3: capability Jaccard`, largest box, label over smallest incoming candidate set
- Terminal states: `match`, `ranked shortlist`, `unknown`

Include a right-hand side-bar showing the funnel narrowing: `catalog` → `candidates` → `scored set`.

Threshold values are **not** printed on the diagram until `[RE-VERIFY]` resolves; use the word "threshold" generically.

---

## 6. `F5` — Two Invariants Matrix

2×2 grid, rows = indexing correct/broken, columns = canonicalisation correct/broken:

| | Canonicalisation broken | Canonicalisation correct |
|---|---|---|
| **Indexing broken** | "wrong and slow" | "correct but too slow" |
| **Indexing correct** | "fast and confidently wrong" | "intended system" |

Intended-system cell in `#0b7285`; the fast-and-confidently-wrong cell in `#c92a2a`. Caption: *"each invariant fails with a distinct symptom — which is why you can test them separately."*

---

## 7. Capture & Export

- Author diagrams in Excalidraw or equivalent; export SVG as the committed source.
- PNG at 2x, transparent background, width `1600px`.
- Monospace for every symbol name so the figures stay greppable and match the prose.
- Every figure needs alt text describing the mechanism (e.g. *"five index columns written by register_package and read by three query entry points"*), not the filename.
- `F1`–`F5` must be regenerated if any `[RE-VERIFY]` item changes the underlying claim.
