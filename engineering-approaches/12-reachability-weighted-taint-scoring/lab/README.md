# Lab — E12: Reachability-Weighted Taint Scoring

Planned laboratory. No scripts or observed outputs exist yet.

## Reproduction Commands (planned)

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -e /path/to/mcp-vulnerabilities==1.7.79 pytest

python lab/run_reachability.py --corpus lab/corpus --out lab/out/reachability.json
python lab/run_taint.py --corpus lab/corpus --out lab/out/taint.json
python lab/score_ranking.py --reachability lab/out/reachability.json \
    --taint lab/out/taint.json --labels lab/corpus/expected.json
```

## Script Plan

- `lab/corpus/` — four synthetic servers (A–D) plus `expected.json` labelled verdicts.
- `lab/run_reachability.py` — drives `AstReachabilityAnalyzer.analyze_directory` and dumps `evaluate_package` results.
- `lab/run_taint.py` — drives `McpToolAstVisitor` and dumps tool-boundary findings.
- `lab/score_ranking.py` — applies `CompositeRiskScorer.calculate_composite_score` and `calculate_trust_score`, then emits the ranked list and label-agreement summary.
- `lab/observed_outputs.md` — bullet-list tables of verdicts, scores, and ranking deltas.

## Ground Rules

- Label expectations are written **before** running the analyzer; mismatches are reported, not retuned away.
- Every metric carries the package version and an `as of 2026-12-10` timestamp.
