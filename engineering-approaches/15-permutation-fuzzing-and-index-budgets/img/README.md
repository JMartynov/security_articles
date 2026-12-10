# Images — E15: Permutation Fuzzing and Index Budgets

Planned assets. `.png` for publication, matching `.svg` as the editable source.

## Diagrams

1. `determinism-flow.svg` / `.png` — fixture -> N seeded permutations -> canonicalizer (cold/warm cache, ephemeral engine) -> single-digest assertion. 1600x900, labels >= 24 px.
2. `latency-vs-corpus.svg` / `.png` — line chart of p95 lookup latency per layer against corpus size, with the declared budget as a horizontal band. Axis labels >= 22 px; no embedded data grid.

## Terminal Screenshots

3. `permutation-pass.png` — 500-permutation run reporting one distinct digest.
4. `ordering-failure.png` — injected order dependence failing with permutation index and field path visible.
5. `index-budget.png` — budget comparison output showing p50/p95 per layer and the pass/fail verdict.

## Specs

- 14 pt monospace, dark theme, 2x Retina, cropped to relevant lines.
- Chart images exported from the `.svg` source at 2x scale; no rasterized table fallbacks.
- Alt text drafted per asset before Substack upload.
