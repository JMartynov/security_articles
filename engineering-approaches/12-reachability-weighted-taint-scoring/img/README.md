# Images — E12: Reachability-Weighted Taint Scoring

Planned assets. `.png` for publication, matching `.svg` as the editable source.

## Diagrams

1. `scoring-pipeline.svg` / `.png` — left-to-right flow: source tree -> `AstReachabilityAnalyzer` (import graph, `_run_dfs`) and `McpToolAstVisitor` (taint) -> `CompositeRiskScorer` -> ranked output. 1600x900.
2. `weighting-curve.svg` / `.png` — illustrative curve showing capped floor for unreachable packages and full weight for reachable+tainted. Axis labels >= 22 px, no embedded data tables.

## Terminal Screenshots

3. `ranked-output.png` — ranked findings list for the four-server corpus, annotated to show reachable+tainted at top and unreachable capped at the floor.
4. `label-agreement.png` — comparison of predicted vs labelled verdicts for servers A–D.

## Specs

- Terminal captures: 14 pt monospace, dark theme, 2x Retina, cropped to relevant lines.
- No secrets or absolute home-directory paths in captures.
- Alt text drafted for each asset before Substack upload.
