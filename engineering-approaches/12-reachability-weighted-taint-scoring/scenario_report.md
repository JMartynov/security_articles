# Scenario Report — E12: Reachability-Weighted Taint Scoring

Status: **Planned** — all numbers below are *expected* targets, not observed results.

## 1. Environment (planned)

- Python `3.11`, `venv`, `pytest`.
- `mcp-vulnerabilities==1.7.79` (editable checkout).
- Lab corpus of synthetic MCP servers (Python plus one JS/TS server) placed under `lab/corpus/`, each with a hand-labelled expected verdict file.

## 2. Corpus Composition (planned)

- Server A: imports the vulnerable package and passes user input into an MCP tool — expected *reachable + tainted*.
- Server B: imports the vulnerable package but never crosses a tool boundary — expected *reachable, untainted*.
- Server C: lists the package in dependencies but never imports it — expected *unreachable*.
- Server D: dynamic import edge case — expected *unknown*, documented as a known limitation rather than forced into a bucket.

## 3. Reproduction Outline (planned)

1. Run `AstReachabilityAnalyzer.analyze_directory` over each corpus server and record `evaluate_package` verdicts.
2. Run `McpToolAstVisitor` over the same trees and record tool-boundary taint findings.
3. Feed both signals into `CompositeRiskScorer.calculate_composite_score` and `calculate_trust_score`.
4. Compare ranked order and score deltas against the labelled expectations.

## 4. Expected Metrics to Capture

- **Ranking separation:** expected mean composite score for reachable+tainted strictly greater than reachable+untainted, which is strictly greater than unreachable.
- **Floor retention:** expected 0 findings dropped — unreachable packages still reported at a capped minimum.
- **Label agreement:** expected >= 3 of 4 corpus servers classified as labelled; Server D recorded as an explicit limitation.
- **Runtime:** expected sub-second per server for these small trees (to be measured).
- **Noise compression:** expected shortlist size reduction when ranking is applied vs flat severity (target expressed as a ratio, measured not assumed).

## 5. Planned Artifacts

- `lab/observed_outputs.md` — per-server verdicts, scores, and ranking tables rendered as bullet lists.
- `img/` — scoring-pipeline diagram and terminal capture of the ranked output.
