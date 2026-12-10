# Technical Background — E12: Reachability-Weighted Taint Scoring

Verified anchors `as of 2026-12-10`. Test paths for this feature are **not** part of the verified anchor set; do not cite test counts or coverage figures until confirmed against the repository.

## 1. Package Versions

- `mcp-vulnerabilities==1.7.79` — reachability, ast-taint, and scoring modules.

## 2. Reachability — `src/mcp_vulnerabilities/analyzers/reachability/call_graph.py`

- `DependencyReachability` — per-package reachability record.
- `ReachabilityReport` — aggregate report container.
- `AstReachabilityAnalyzer` methods:
  - `normalize_package_name` — canonical package keying (import name vs distribution name).
  - `analyze_directory` — entry point for a source tree.
  - `_analyze_python_file` — Python import/attribute analysis.
  - `_analyze_js_ts_file` — JS/TS import resolution.
  - `_run_dfs` — traversal from entry points over the import graph.
  - `evaluate_package` — final per-package reachable/unreachable verdict.

## 3. Taint — `src/mcp_vulnerabilities/analyzers/ast_taint/visitor.py`

- `McpToolAstVisitor`:
  - `visit_Module`, `visit_FunctionDef`, `visit_Assign` — AST traversal hooks.
  - `_is_tool_decorator` — detects MCP tool registration decorators.
  - `_get_snippet` — source snippet attached to a finding.
  - `_combine_taints` — merges taint sets from arguments/assignments.
  - `_is_tainted` — taint membership predicate used to record flows.

## 4. Scoring — `src/mcp_vulnerabilities/scoring.py`

- `CompositeRiskScorer`:
  - `calculate_trust_score`, `calculate_trust_tier` — trust-oriented output.
  - `calculate_composite_score`, `calculate_elevated_tier` — combined risk output and escalation band.

## 5. Integration Points to Describe

- Reachability verdict (`evaluate_package`) must be obtained **before** composite scoring so the weight is a documented input, not a post-hoc filter.
- Taint findings from `McpToolAstVisitor` identify the live path; combining reachable + tainted is the intended signal separation.
- The scorer must retain a non-zero floor for unreachable packages — the article's central design claim is capping, not deletion.

## 6. Gaps to Verify Before Drafting

- Exact weighting formula and any configured caps/defaults in `calculate_composite_score`.
- Whether reachability inputs are already wired into `CompositeRiskScorer` or must be composed by the caller.
- JS/TS resolution limitations in `_analyze_js_ts_file` (dynamic `require`, path aliases).
- Measured accuracy of the analyzer on a labelled corpus (`as of 2026-12-10`).
