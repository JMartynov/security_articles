# Images — Article #E09: Collision Filtering Diagrams

- **Status:** `Planned` — no assets rendered yet.
- **Format rule:** every figure ships as both `.png` (for Substack, Medium, Dev.to upload) and `.svg` (source of truth, diffable in git).
- **Naming rule:** `F<N>-<slug>.svg` and `F<N>-<slug>.png`.

---

## F1 — `F1-acronym-collision-space.svg`

- **Purpose:** show why `MCP` is a pathological search key by placing the five collision families and the genuine Model Context Protocol token in a single field.
- **Content:** a central node labelled `mcp`; radial branches to Microchip `mcp2221`, Microchip `mcp2515`, Unisys ClearPath MCP, McAfee `mcp`, TI `wilink`, and `Model Context Protocol`.
- **Annotation:** a dashed callout reading `[RE-VERIFY] exclusion entries quoted verbatim from LEGACY_EXCLUSIONS` — remove the callout only after source is read.
- **Alt text:** "Diagram showing the four-character token mcp branching into five unrelated hardware and mainframe product families alongside the Model Context Protocol."
- **Sizing:** 1200x700, transparent background, 2px strokes for legibility on Substack.

## F2 — `F2-two-stage-gate.svg`

- **Purpose:** the article's central architecture figure.
- **Content:** left-to-right flow: `multi-feed ingestion` then `stage 1: negative exclusions` then `stage 2: structural relevance` then `advisory store`; a downward branch from each stage to `rejection log (rule attribution)`.
- **Annotation:** label the two stages with the verified symbol names `McpRelevanceFilter` and `is_relevant`, and mark the call-order question with a dashed `[RE-VERIFY]` badge until §7 question 3 of `technical_background.md` is resolved.
- **Alt text:** "Two-stage filtering pipeline with a named exclusion stage and a structural relevance stage, each emitting attributed rejections to a log."
- **Sizing:** 1400x600.

## F3 — `F3-rejection-attribution.png`

- **Purpose:** a real terminal screenshot, not a mock-up.
- **Content:** the fixed-width output of `lab/run_e09_collision_audit.py` showing identifier, label, decision, and rule columns, with the summary block visible.
- **Provenance:** must be captured from `lab/observed_outputs.md` generation, never hand-typed.
- **Alt text:** "Terminal output listing filtered advisories with the exclusion rule that rejected each one."
- **Sizing:** crop to the log columns; monospace, default light theme for Substack contrast.

## Housekeeping

- Keep `img/` limited to these three figures unless a fourth carries a distinct claim.
- No figure may contain a number that is absent from `lab/observed_outputs.md`.
- Re-export both formats whenever the underlying source file changes, so the pair never diverges.
