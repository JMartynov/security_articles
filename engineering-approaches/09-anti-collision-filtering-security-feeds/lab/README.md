# Lab — Article #E09: Collision Audit Harness

- **Status:** `Planned` — the script below is specified, not implemented.
- **Runs against:** `JMartynov/mcp-vulnerabilities` at a pinned commit.
- **Outputs:** `lab/observed_outputs.md` (raw stdout) and the rejection-attribution screenshot referenced by `img/README.md`.

---

## 1. Script

Planned file: `lab/run_e09_collision_audit.py`

Planned responsibilities:

- Load every advisory JSON from `lab/fixtures/`.
- Read `lab/fixtures/manifest.json` for the positive/negative label of each record.
- Call the relevance gate once per record and capture the decision plus the rule that caused a rejection.
- Emit a fixed-width line per record: identifier, label, decision, rule.
- Emit a summary block with per-family rejection counts, false-negative count, and median filter-only wall-clock.
- Never touch the network in the default mode; a `--online` flag exists but is not used for the published figures.

`[RE-VERIFY]` The import path and call signature depend on the real `McpRelevanceFilter` constructor and `is_relevant` signature. Both must be read from source before the script is written.

## 2. Fixtures

Planned layout:

```bash
lab/fixtures/
  manifest.json
  positive/          # genuine Model Context Protocol advisories
  negative-microchip-mcp2221/
  negative-microchip-mcp2515/
  negative-unisys-clearpath/
  negative-mcafee/
  negative-ti-wilink/
```

Each record is a single JSON file. The manifest maps filename to label and, for negatives, to the expected family. That mapping is what makes the attribution count computable rather than impressionistic.

## 3. Reproduction Commands

```bash
git -C ../mcp-vulnerabilities checkout <pinned-sha>
python -m venv .venv && source .venv/bin/activate
pip install -e ../mcp-vulnerabilities
python lab/run_e09_collision_audit.py --fixtures lab/fixtures --out lab/observed_outputs.md
```

Record the pinned SHA, the corpus size, and the class balance at the top of `observed_outputs.md` before any measurement is quoted in the article.

## 4. Success Criteria

- Every rejected record is attributed to a named rule.
- The false-negative count is reported as-is, including a non-zero result.
- The five per-family counts sum to the total rejection count.
- Timing is reported as median and p95 over five runs, not as a single best-case sample.

## 5. Guardrails

- Do not invent fixture content to reach a round number.
- Do not present corpus precision as production precision.
- If a family has no reproducible fixture, drop the claim rather than asserting the count.
- If the network is required for a step, mark that step unexercised in `scenario_report.md` §8.
