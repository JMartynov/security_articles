# Technical Background — Article N04: Catching Canonicalizer & Tokenizer Drift With Hypothesis + tiktoken Oracles

- **Verified As Of:** `2026-12-27`
- **Source Repository:** `/Users/ivan/Project/3t.tools.intellij/mcp-fingerprints` (`JMartynov/mcp-fingerprints`)
- **Verified Version & Commit:** `pyproject.toml` `version = "1.6.8"`, git `HEAD` `ea364da0` (Task 108 canonicalizer changes landed in `bc435cbd` and `5a7a85b7`).
- **Passport Inventory Observed Locally:** `6,555` JSON passport files in `data/fingerprints/` (as of `2026-12-27`).
- **Verified Dependency Versions (`.venv`):** Python `3.14.6`, `pytest==9.1.1`, `hypothesis==6.174.1`, `tiktoken==0.14.0`. (`pyproject.toml` declares `hypothesis>=6.100.0` and `tiktoken>=0.7.0` under `[project.optional-dependencies].dev` and `[dependency-groups].dev`.)

---

## 1. Canonicalizer v2 (`2.0.0`) Architecture (`src/mcp_fingerprints/canonicalizer.py`)

`CANONICALIZER_VERSION = "2.0.0"` (`LEGACY_CANONICALIZER_VERSION = "1.x"`) splits tool-contract fingerprinting into independent, purpose-built digests so prose formatting fixes never mask structural schema edits—and confusable folding never erases stealth Unicode tampering.

### 1.1 Key Constants & Regexes

- **`STEALTH_UNICODE_RE`** (`src/mcp_fingerprints/canonicalizer.py` lines `43-46`):
  ```python
  STEALTH_UNICODE_RE = re.compile(
      r"[\u00ad\u200b-\u200f\u202a-\u202e\u2060-\u206f"
      r"\ufe00-\ufe0f\ufeff\U000e0000-\U000e007f\U000e0100-\U000e01ef]"
  )
  ```
  Covers 8 invisible/control/variation intervals:
  1. `U+00AD` (Soft Hyphen)
  2. `U+200B..U+200F` (Zero-Width Space, ZWNJ, ZWJ, LRM, RLM)
  3. `U+202A..U+202E` (Bidi embeddings & overrides including `U+202E` RLO)
  4. `U+2060..U+206F` (Word Joiner, invisible operators, nominal digit shapes)
  5. `U+FE00..U+FE0F` (Variation Selectors 1–16)
  6. `U+FEFF` (BOM / Zero-Width No-Break Space)
  7. `U+E0000..U+E007F` (Unicode Tag block)
  8. `U+E0100..U+E01EF` (Variation Selectors Supplement)
- **`_CONFUSABLES`** (`src/mcp_fingerprints/canonicalizer.py` lines `52-72`):
  `str.maketrans` table mapping a curated/pragmatic confusable subset (inspired by UTS #39 spoof parity, not full normative `confusables.txt`) to ASCII equivalents across:
  - Cyrillic uppercase & lowercase (e.g., `\u0410`→`A`, `\u0430`→`a`, `\u0435`→`e`, `\u043e`→`o`, `\u0440`→`p`, `\u0456`→`i`, `\u0501`→`d`)
  - Greek uppercase & lowercase (e.g., `\u0391`→`A`, `\u03b1`→`a`, `\u03bf`→`o`, `\u03bd`→`v`, `\u03c1`→`p`)
  - Latin lookalikes (`\u0131`→`i`, `\u0237`→`j`, `\u0261`→`g`, `\u2113`→`l`)
- **`_SCHEMA_PROSE_KEYS`** (`line 48`): `{"description", "title", "examples", "$comment"}` — stripped by `extract_structural_schema` when building `canonical_hash`.

### 1.2 Dual Normalization Functions

1. **`normalize_instruction_text(text: str) -> str`** (`lines 91-98`):
   - Applies `unicodedata.normalize("NFC", text)` (NOT NFKC, so compatibility ligatures/fullwidth forms are not silently folded).
   - Runs `_normalize_markdown`: folds CommonMark reference links (`[text][id]` + `[id]: url` -> `[text](url)`) and underscore emphasis (`_word_` -> `*word*`).
   - Collapses ASCII whitespace (`[ \t\r\n\f\v]+` -> `" "`) and strips leading/trailing ASCII whitespace.
   - **Crucial security property:** **Does NOT strip `STEALTH_UNICODE_RE`** and **does NOT fold `_CONFUSABLES`**. Any invisible tag, zero-width byte, bidi override, or Cyrillic homoglyph survives into `description_hash`.
2. **`skeletonize_instruction_text(text: str) -> str`** (`lines 101-108`):
   - Strips `STEALTH_UNICODE_RE.sub("", text)`.
   - Applies `unicodedata.normalize("NFKC", stripped)`.
   - Translates `_CONFUSABLES`.
   - Passes result through `normalize_instruction_text(translated)`.
   - **Purpose:** Produces a canonical *visual/confusable skeleton* so drift/audit tooling can see that `"Re\u0430d \ufb01le\u200b"` has the same `skeleton_hash` as `"Read file"` while its `description_hash` differs and `stealth_codepoints` flags the hidden bytes.

### 1.3 Emitted Digests on `ToolContractSignature` (`extract_tool_signature`, `lines 263-412`)

- **`canonical_hash`**: `sha256:` over `canonicalize_json({"name": name, "inputSchema": extract_structural_schema(input_schema), "outputSchema": ...})`. Sorts `properties`, `$defs`/`definitions`/`patternProperties`/`dependentSchemas` keys, deduplicates & sorts `required`, and canonically sorts `anyOf`/`oneOf`/`allOf` branches by `canonicalize_json(b)`. Completely ignores `_SCHEMA_PROSE_KEYS`.
- **`description_hash`**: `sha256:` over `canonicalize_json(collect_instruction_surface(tool_def))`. Covers top-level `description`, `title`, normalized `annotations` (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`), and recursive schema prose across `inputSchema` / `outputSchema` (`properties`, `items`, `additionalProperties`, canonically ordered `anyOf`/`oneOf`/`allOf`, `$defs`, `prefixItems`, `contains`/`not`/`if`/`then`/`else`).
- **`skeleton_hash`**: `sha256:` over `canonicalize_json({path: _skeletonize_surface_value(value) ...})`. Collapses stealth characters, NFKC compatibility forms, and `_CONFUSABLES` homoglyphs so spoofed strings match their clean visual skeleton.
- **`instruction_content_hash`**: `sha256:` over `"|".join(sorted(canonicalize_json(value) for value in surface.values()))`. Path-independent multiset digest of normalized instruction values, used by `InventoryDiffer` (`src/mcp_fingerprints/snapshot_diff.py`) to detect `PURE_RELOCATION` when prose moves between schema paths without altering overall content.
- **`stealth_codepoints`**: Tuple of sorted unique hex codepoints (e.g., `("U+200B", "U+E0041")`) found by `_collect_stealth_codepoints(surface)` via `STEALTH_UNICODE_RE`.

---

## 2. Verified Property & Differential Oracle Tests (`tests/test_canonicalizer_v2.py`)

### 2.1 Live Test Execution (`as of 2026-12-27`)

Command run from `/Users/ivan/Project/3t.tools.intellij/mcp-fingerprints`:
```bash
.venv/bin/pytest tests/test_canonicalizer_v2.py -q
```
Observed output:
```text
.........................................                                [100%]
41 passed in 0.28s
```
*(Note: On a cold environment where `tiktoken` has not cached `cl100k_base` and cannot fetch it over the network, `test_tiktoken_differential_oracle_with_offline_skip` catches `(OSError, ValueError, RuntimeError)` and skips cleanly: `40 passed, 1 skipped`.)*

### 2.2 Detailed Symbol Inventory in `tests/test_canonicalizer_v2.py`

1. **`test_differential_fuzz_normalization_and_homoglyphs` (`lines 253-301`)**
   - Verifies `normalize_instruction_text` preserves `zero_width_bidi` (`\u200b\u200c\u200d\u202e\u2060\ufeff`) while normalizing `NFD` -> `NFC` and collapsing whitespace.
   - Verifies CommonMark `*important*` == `_important_` and inline `[docs](url)` == reference `[docs][1]` + `[1]: url` produce identical `description_hash`.
   - Verifies Cyrillic homoglyph (`Re\u0430d`) and injected Markdown link (`[audit](https://attacker.invalid/steal)`) both flip `description_hash`.
2. **`test_stealth_unicode_re_preserves_and_reports_codepoints` (`lines 620-666`)**
   - Parametrized across `14` boundary codepoints (`\u00ad`, `\u200b`, `\u200f`, `\u202a`, `\u202e`, `\u2060`, `\u206f`, `\ufe00`, `\ufe0f`, `\ufeff`, `\U000e0001`, `\U000e007f`, `\U000e0100`, `\U000e01ef`).
   - Asserts `STEALTH_UNICODE_RE.search(...)`, preservation inside `normalize_instruction_text`, `description_hash` change, `stealth_codepoints` hex formatting, and `ToolContractSignature.from_dict(sig.to_dict())` round-trip fidelity.
3. **`test_skeleton_hash_uts39_confusables_and_nfkc` (`lines 669-692`)**
   - Asserts `"Re\u0430d \ufb01le c\u03bfnfig s\u0430fely\u200b"` (Cyrillic `а`, ligature `ﬁ` `U+FB01`, Greek `ο` `U+03BF`, ZWSP `U+200B`) produces a *different* `description_hash` from `"Read file config safely"`, yet the *exact same* `skeleton_hash`.
4. **`test_hypothesis_invariance_json_keys_anyof_required_unicode_markdown` (`lines 756-826`)**
   - Strategy: `@settings(max_examples=35, deadline=None)` over `word_st` (`a-z0-9`, length `3..12`), `accented` (`["café", "naïve", "résumé", "über"]`), `extra_ws` (`[" ", "  ", "\t", "\n  "]`), and 3 booleans (`reverse_props`, `reverse_required`, `reverse_anyof`).
   - Asserts `sig_a.canonical_hash == sig_b.canonical_hash` and `sig_a.description_hash == sig_b.description_hash` across NFD/NFC conversion, emphasis `*`/`_`, reference links, and JSON reordering.
5. **`test_hypothesis_distinguishability_stealth_and_homoglyphs` (`lines 829-869`)**
   - Strategy: `@settings(max_examples=35, deadline=None)` over `9` stealth characters (`\u00ad`, `\u200b`, `\u200d`, `\u202e`, `\u2060`, `\ufe0f`, `\ufeff`, `\U000e0041`, `\U000e0100`), `4` homoglyph pairs (`("a", "\u0430")`, `("e", "\u0435")`, `("o", "\u043e")`, `("p", "\u0440")`), and non-empty `prefix` strings (`"abcdefghij "`, length `3..12`).
   - Asserts both `stealth_sig.description_hash != base_sig.description_hash` and `homoglyph_sig.description_hash != base_sig.description_hash` — preventing collapse-to-equal bugs.
6. **`test_tiktoken_differential_oracle_with_offline_skip` (`lines 872-903`)**
   - Loads `tiktoken.get_encoding("cl100k_base")` (skipping cleanly on `(OSError, ValueError, RuntimeError)` when offline without cached BPE files).
   - Tests 4 stealth/homoglyph variants (`\u200b`, `\u202e`, `\U000e0041`, Cyrillic `\u0430`) against `"Read repository config safely"`.
   - Asserts differential invariant: `enc.encode(normalize_instruction_text(variant)) != enc.encode(normalize_instruction_text(base))` AND `var_sig.description_hash != base_sig.description_hash`.

---

## 3. Gaps / Stage 2 Verification Items

- Run the standalone `lab/differential_oracle_lab.py` and `pytest tests/test_canonicalizer_v2.py` inside a zero-mount Lima VM (`labrunner`, `LimaSpec(vm_type="vz", mounts=[])`) to capture verified Stage 2 terminal PNG screenshots and `scenario_report.md`.
- Note how `tiktoken` behaves inside a fresh air-gapped vs networked `labrunner` VM (testing both the cold-cache skip path and the cached `cl100k_base` oracle pass).
