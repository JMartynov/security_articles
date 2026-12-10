# Images — Article #E05

All visuals ship as **`.png` (raster, for Substack)** and **`.svg` (vector, for the repo and Dev.to)**. Every image must have descriptive alt text recorded here and repeated in the article.

---

## 1. `img/hero.png` / `img/hero.svg`

- **Dimensions:** `1600 x 900` (16:9 PNG); SVG viewBox `0 0 1600 900`.
- **Must show:** Three ragged "feed" columns on the left, each labelled with a source class (generic `Feed A`, `Feed B`, `Feed C` — not brand names), each containing identifier chips. In the centre, a graph of nodes and alias edges with two connected components visibly highlighted. On the right, two polished "fused record" cards, each showing a canonical ID placeholder (`CVE-YYYY-NNNNN` — visibly synthetic), one severity label, and a small interval bar.
- **Alt text:** "Diagram: three fragmented advisory feeds on the left merging through an alias graph into two fused records on the right, each with one canonical identifier and one severity."
- **Must NOT show:** any real CVE or GHSA identifier, any invented dedup counts.

## 2. `img/union-find.png` / `img/union-find.svg`

- **Dimensions:** `1400 x 700`.
- **Must show:** Three states of the same alias graph, left to right: **(1) three isolated nodes**, **(2) two nodes merged by `union`**, **(3) all three in one component after a later `add_alias`**. Below state 3, print the result of `get_cluster()` as a set. Caption: "order of `add_alias` calls does not change the final partition".
- **Alt text:** "Diagram: three stages of Disjoint-Set merging showing that an alias arriving later still produces the same final component."
- **Must NOT show:** any claim about union-by-rank or path-compression complexity unless verified in the source.

## 3. `img/range-union.png` / `img/range-union.svg`

- **Dimensions:** `1400 x 500`.
- **Must show:** Two horizontal version-number axes stacked vertically. Top axis: two overlapping intervals from two feeds, drawn in different accent colours. Bottom axis: the single unioned interval produced by `_union_ranges`. A small third interval to the right on both axes is *disjoint* and must remain separate on the bottom axis — this is the visual proof that union is not concatenation.
- **Alt text:** "Diagram: two overlapping version-range intervals from separate feeds merged into one interval, with a disjoint third interval left untouched."
- **Must NOT show:** invented version numbers presented as real advisories.

## 4. `img/severity-arbitration.png` / `img/severity-arbitration.svg`

- **Dimensions:** `1200 x 600`.
- **Must show:** Two feed cards on the left with *different* severity labels (`HIGH` vs `MODERATE`) and partial metadata. An arrow into a single fused card on the right with the arbitrated label. The arrow must be labelled with the **actual implemented rule** — **[RE-VERIFY the rule before drawing this asset; the label is the whole point of the diagram]**.
- **Alt text:** "Diagram: two conflicting severity labels from separate feeds resolved into one label by the fusion engine's arbitration rule."
- **Must NOT show:** a fabricated arbitration rule.

## 5. `img/benchmark-terminal.png`

- **Dimensions:** `1600 x 900` (PNG only).
- **Must show:** Verbatim terminal output from the lab run of `run_fusion_scenario.py` — input count, output count, wall-clock — with the pinned commit SHA visible in the same screenshot.
- **Alt text:** "Terminal screenshot showing input row count, output fused record count, and elapsed time for the advisory fusion lab run."
- **Must NOT show:** any number absent from `lab/observed_outputs.md`.

---

## Style & Accessibility Rules

- Colour palette: three distinct accents for the three feeds; a single neutral accent for the fused output. Do not rely on colour alone — each feed carries a text label.
- Minimum font size in diagrams: 14 px at native resolution; 16 px in terminal screenshots.
- Contrast: body text against background at least 4.5:1.
- Every `.png` has a matching `.svg` except `benchmark-terminal.png`.
- Filenames lowercase, hyphenated, stable after publication.
