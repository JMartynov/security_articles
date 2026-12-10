# Technical Background — Article #E10

- **Date:** `2026-12-10`
- **Source Repo:** `JMartynov/mcp-vulnerabilities`
- **Verified Anchors:** `tests/test_documentation_parity.py`, `tests/test_acceptance_invariants.py`
- **Verification Standard:** Symbol names below were confirmed in the repository. Behaviour inferred from a name is marked `[RE-VERIFY]` and must be read from source before `article.md` is drafted.

---

## 1. Scope and Provenance

Two test modules, both in the same pytest suite:

- `tests/test_documentation_parity.py` — static extraction of CLI surface from source, asserted against `README.md` and `docs/SPECIFICATION.md`.
- `tests/test_acceptance_invariants.py` — behavioural invariants of the installed CLI: subcommand help, version, JSON output schema, exit codes, config discovery.

The article's claim is narrow: the repository enforces that its documented CLI surface and its actual parser cannot drift apart without a CI failure.

## 2. Verified Anchors

### 2.1 `tests/test_documentation_parity.py`

- **`README_PATH`** — path constant for the top-level `README.md`.
- **`SPEC_PATH`** — path constant for `docs/SPECIFICATION.md`.
- **`IMPL_PATH`** — path constant for the CLI implementation module that builds the parser. `[RE-VERIFY]` the exact file it points at; the article must name the real module, not a guess.
- **`get_actual_commands_and_flags`** — the extraction function. `[RE-VERIFY]` its return shape (set of strings, dict of subcommand to flags, tuple of collections) and whether it reads the file once or walks an AST tree per query.
- **`test_all_subcommands_documented_in_readme_and_spec`** — parity assertion for subcommands across both documents.
- **`test_exit_codes_documented_in_readme`** — parity assertion for exit codes against the README.
- **`test_env_vars_documented_in_readme`** — parity assertion for environment variables against the README.
- **`test_flags_documented_in_readme`** — parity assertion for flags against the README.

Note the asymmetry: exit codes, environment variables, and flags are checked against the README only, while subcommands are checked against both the README and the specification. The article should state that asymmetry plainly rather than imply uniform coverage.

### 2.2 `tests/test_acceptance_invariants.py`

- **`SUBCOMMANDS`** — the expected subcommand list as a module-level constant. `[RE-VERIFY]` whether it is a literal list or derived at import time.
- **`test_cli_subcommand_help_invariants`** — each subcommand's help output satisfies the invariant.
- **`test_cli_version_invariant`** — version output invariant.
- **`test_json_output_schema_compliance`** — machine-readable output conforms to a schema.
- **`test_exit_codes_guarantees`** — exit-code contract enforced behaviourally.
- **`test_config_discovery`** — configuration discovery order enforced.

## 3. How the Extraction Works (Mechanism Narrative)

The pattern the article teaches:

1. Read the parser module as source text and parse it with `ast.parse`.
2. Walk the tree for the call nodes that register subcommands and add option strings.
3. Collect literal string arguments into normalised sets — subcommands, long flags, short flags, environment-variable names, and exit-code integers.
4. Assert those sets against the documentation by searching for each item in the document text.
5. Fail with a message that names the missing item and the file that should contain it.

`[RE-VERIFY]` The exact node types, the handling of `**kwargs` splats, and whether short and long options are separated are all unconfirmed. These details are the difference between a real teaching example and a plausible fiction, so the article must show the actual traversal.

## 4. Why `ast` Rather Than Importing the Parser

Importing the CLI module executes it — decorators fire, environment is read, and a module-level `sys.exit` can terminate the test process. Parsing source avoids all of that and keeps the test hermetic.

`[RE-VERIFY]` Whether the repository actually avoids import for this reason, or imports the parser elsewhere. The article can present the hermeticity argument as engineering reasoning, but must not claim it as the repository's documented rationale without confirmation.

## 5. Known Blind Spots

- Parser construction inside a loop or factory function hides option strings behind non-literal expressions.
- Decorator-injected options (`@cli.command()` styles) may not appear as literal `add_argument` calls.
- Runtime-registered subcommands (plugins, entry points) are invisible to static analysis entirely.
- If a test skips instead of failing when extraction returns an empty set, the gate silently disappears. `[RE-VERIFY]` whether an emptiness guard exists.

## 6. What This Article Can and Cannot Claim

Can claim, once verified:

- Two test modules exist: one for static documentation parity, one for behavioural acceptance invariants.
- Four distinct parity assertions and five distinct behavioural invariants are named above.
- Subcommands are checked against both documentation files; flags, exit codes, and environment variables against the README.

Cannot claim without measurement:

- The number of flags, subcommands, exit codes, or environment variables actually covered.
- That the suite has ever caught a real drift in production.
- Any CI runtime figure for the test modules.

Those require a recorded run in `lab/observed_outputs.md`, labelled `as of 2026-12-10`.

## 7. Open Questions (`[RE-VERIFY]` Before Drafting)

1. What `IMPL_PATH` points at, and whether that module is the only source of parser truth.
2. The signature and return type of `get_actual_commands_and_flags`.
3. Whether extraction uses `ast.walk`, a custom `ast.NodeVisitor`, or a regex fallback.
4. How option strings attached via `**kwargs` or variables are handled.
5. Whether an empty extraction result fails the test rather than vacuously passing.
6. Whether `SUBCOMMANDS` in the invariants module duplicates the parity module's source of truth — duplication here would undercut the article's "single source of truth" framing.
7. Whether the parity tests read the documents as raw text or strip Markdown before searching.

## 8. Benchmark Plan (Planned Targets, Not Measured)

- **Planned:** introduce a deliberate drift (rename one flag, add one subcommand, change one exit code) on a scratch branch.
- **Planned metric:** number of failing tests per introduced drift, and whether the failure message names the offender.
- **Planned metric:** added CI wall-clock for both modules.
- **Planned metric:** coverage counts — flags, subcommands, exit codes, environment variables extracted.
- **Planned artefact:** `lab/observed_outputs.md` with the pytest output for each drift case.
- **Status:** none of the above has been run.

## 9. References

- `JMartynov/mcp-vulnerabilities` — `tests/test_documentation_parity.py`, `tests/test_acceptance_invariants.py`
- Python standard library `ast` module documentation
- pytest documentation
- JSON Schema specification

External URLs must be re-resolved on the publication date before citation.
