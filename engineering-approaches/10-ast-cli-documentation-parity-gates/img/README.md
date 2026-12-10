# Images — Article #E10: Parity Gate Diagrams

- **Status:** `Planned` — no assets rendered yet.
- **Format rule:** every figure ships as both `.png` (for Substack, Medium, Dev.to upload) and `.svg` (source of truth, diffable in git).
- **Naming rule:** `F<N>-<slug>.svg` and `F<N>-<slug>.png`.

---

## F1 — `F1-ast-extraction-pipeline.svg`

- **Purpose:** show the direction of truth — source code to extracted sets to documentation assertions.
- **Content:** four boxes left to right: `parser module source`, `ast.parse + walk`, `normalised sets (subcommands, flags, exit codes, env vars)`, `assertions against README.md and docs/SPECIFICATION.md`. A dashed feedback arrow from the assertion box back to the parser labelled `fail CI on mismatch`.
- **Annotation:** a dashed `[RE-VERIFY]` badge on the traversal box until the real node-walking strategy in `get_actual_commands_and_flags` is confirmed.
- **Alt text:** "Pipeline diagram from CLI parser source through AST extraction into normalised sets asserted against README and specification files, with a failure path back to the parser."
- **Sizing:** 1400x600.

## F2 — `F2-drift-failure.png`

- **Purpose:** evidence, not illustration.
- **Content:** an unedited terminal capture of a real pytest failure for the renamed-flag case, including the assertion message that names the offending flag.
- **Provenance:** must be cropped from the `lab/observed_outputs.md` generation run; never reconstructed by hand.
- **Alt text:** "Terminal screenshot of a failing documentation parity test naming an undocumented CLI flag."
- **Sizing:** crop to the failure block; default light theme for Substack contrast.

## F3 — `F3-parity-coverage.svg`

- **Purpose:** make the coverage asymmetry visible, because it is the article's most honest and most useful finding.
- **Content:** a two-column matrix rendered as layout, not as a pipe table — rows are subcommands, flags, exit codes, and environment variables; columns are README.md and docs/SPECIFICATION.md; each cell shows a checked or unchecked mark reflecting measured behaviour.
- **Annotation:** the source for each mark is `scenario_report.md` case 4; until that probe runs, both columns carry a `[RE-VERIFY]` badge.
- **Alt text:** "Coverage matrix showing that subcommands are checked against both README and specification while flags, exit codes, and environment variables are checked against the README only."
- **Sizing:** 1200x700.

## Housekeeping

- Keep `img/` limited to these three figures unless a fourth carries a distinct claim.
- No figure may contain a count that is absent from `lab/observed_outputs.md`.
- Re-export both formats whenever the underlying source file changes, so the pair never diverges.
