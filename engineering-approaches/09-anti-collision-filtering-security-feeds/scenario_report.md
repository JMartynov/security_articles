# Scenario Report — Article #E09: Collision Audit Against a Curated Advisory Corpus

- **Status:** `Planned` — no commands have been executed against a live corpus yet.
- **Date:** `2026-12-10`
- **Article:** `engineering-approaches/09-anti-collision-filtering-security-feeds/`

---

## 1. Environment

- macOS arm64 (authoring machine) and Ubuntu 22.04 (CI parity run).
- Python 3.11 or newer, virtual environment managed by `uv` or `venv`.
- `JMartynov/mcp-vulnerabilities` checked out at a pinned commit; the commit SHA must be recorded in `lab/observed_outputs.md` before any numbers are quoted.
- Network access to OSV.dev, NVD, and the GitHub Advisory Database — or a recorded offline fixture set if rate limits interfere.

## 2. Objective

Produce three defensible numbers and one attribution log:

1. Which known collision family each rejected advisory belongs to.
2. How many genuinely MCP-relevant advisories the combined gate drops (false negatives).
3. How much wall-clock time the filter stage adds to ingestion.
4. A rejection log showing rule-level attribution rather than a bare count.

## 3. Corpus Construction

- Assemble a fixture corpus of roughly 200 advisory records as JSON files under `lab/fixtures/`.
- Seed the positive class with real MCP-relevant records: `mcp`-prefixed npm packages, PyPI packages whose names begin with `mcp-`, and OSV records naming a Model Context Protocol server.
- Seed the negative class with records drawn from the five collision families: Microchip `mcp2221`, Microchip `mcp2515`, Unisys ClearPath MCP, McAfee `mcp`, TI `wilink`.
- Keep the manifest (`lab/fixtures/manifest.json`) explicit about which records are labelled positive and which negative, so the false-negative count is computable.
- `[RE-VERIFY]` Corpus size and class balance are provisional. If real fixtures are scarce, shrink the corpus and state the smaller size rather than inflating it.

## 4. Steps

1. Install dependencies and confirm the test suite passes at the pinned commit.
2. Run the fixture corpus through the relevance gate only, bypassing network I/O.
3. Emit one line per record with the record identifier, the label, the decision, and the rule that fired.
4. Run the same corpus through the full pipeline entry point and record `PipelineResult` counters.
5. Repeat the filter-only run five times and take the median for the timing figure.

## 5. Commands (Expected Shape)

```bash
git -C ../mcp-vulnerabilities checkout <pinned-sha>
python -m venv .venv && source .venv/bin/activate
pip install -e ../mcp-vulnerabilities
python lab/run_e09_collision_audit.py --fixtures lab/fixtures --out lab/observed_outputs.md
```

The exact module path for the script is fixed by `lab/README.md`; the flags above are the planned interface.

## 6. Metrics to Capture

- **Attribution coverage:** rejected records for which a named rule fired, divided by total rejected records. Target: every rejection attributable.
- **False negatives:** labelled-positive records rejected by the gate. Target: zero, and any non-zero value becomes a stated limitation of the article.
- **Per-family rejection counts:** five integers, one per collision family.
- **Filter-stage cost:** median and p95 wall-clock for the filter-only pass over the corpus.
- **Pipeline counters:** the accepted/rejected/total triple from `PipelineResult`, recorded verbatim.

## 7. Expected Outputs

- `lab/observed_outputs.md` — raw stdout, the pinned commit SHA, corpus size, class balance, and the five integer counts.
- `img/F3-rejection-attribution.png` — screenshot of the rejection log, one line per record, showing the rule column.
- A short paragraph in `article.md` stating corpus size, class balance, and the measured false-negative count `as of 2026-12-10`.

## 8. Threats to Validity

- A hand-built corpus reflects the author's labelling, not the real-world distribution. Say so.
- Offline fixtures cannot exercise rate limiting, auth failures, or TLS interception — so `_get_ssl_context` behaviour must be discussed separately and honestly marked as unexercised.
- Exclusion rules tuned against this corpus will look artificially strong; the article must not present corpus-derived precision as production precision.

## 9. Status and Next Actions

- Populate `lab/fixtures/` and the manifest.
- Write `lab/run_e09_collision_audit.py` with an offline mode that never reaches the network by default.
- Resolve every `[RE-VERIFY]` in `technical_background.md` §7 before drafting `article.md`.
