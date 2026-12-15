# Gemini Multi-Turn Architecture & Implementation Plan (Qingfeng `#1814319` Gaps)

- **Date:** 2026-12-15
- **Repositories:** `mcp-fingerprints` (`v1.5.0` -> next), `mcp-vulnerabilities` (`v1.8.2` -> next)
- **Model:** Gemini (`Auto` / `Neon Средний` via external Chrome)
- **Format:** 5 single-aspect discussion turns + 1 final synthesis turn

---

## Gemini Turn 1

1. Option Trade-off Analysis (1A vs. 1B vs. 1C)
Dimension	1A: Seeded Stdlib Random Fuzzer	1B: Hypothesis Property-Based + Expanded Unicode	1C: tiktoken Oracle + UTS #39 Skeleton Hash
Runtime Dependencies	Zero new dependencies	Zero runtime deps (hypothesis in dev extras only)	Heavy runtime weight (tiktoken bundles ~3–5 MB BPE vocab files; UTS #39 table adds data)
Bug-Finding Power	Generates fixed-shape mutations; misses nested edge cases and fails to minimize counterexamples	Automatically explores deeply nested JSON Schema combinators (anyOf/allOf/$defs) and shrinks failing inputs to minimal reproducers	Catches BPE token-boundary splits and cross-script visual spoofing that Unicode normalization alone misses
Model Generality	Model-agnostic	Model-agnostic	tiktoken only reflects OpenAI tokenizers (cl100k_base/o200k_base), not Claude, Gemini, or Llama
Tamper vs. Spoof Detection	Weak (inherits current stripping blind spots)	Strong on schema/Unicode invariants, but lacks a secondary visual-collision signal	Strongest: separates exact integrity (description_hash) from visual equivalence (skeleton_hash)
Architectural Verdict

Adopt a hybrid of 1B + deterministic 1C in production, keeping hypothesis and tiktoken strictly as dev test dependencies:

Production (mcp-fingerprints & mcp-vulnerabilities): Zero heavy third-party runtime dependencies. Use an embedded, deterministic UTS #39 confusable mapping (~12 KB frozen lookup table) plus expanded stealth-Unicode rules to compute a dual-hash signature (description_hash + skeleton_hash).

Test Suite (tests/test_canonicalizer_v2.py): Use hypothesis (1B) to enforce formal Invariance and Distinguishability properties across arbitrary recursive JSON Schemas, paired with a tiktoken differential oracle (1C, dev-only) verifying that any mutation altering LLM token boundaries never silently produces an identical description_hash.

2. Resolving the Core Design Tensions
Tension A: Stripping vs. Flipping description_hash on Invisible & Bidi Characters

Silently stripping \u200b or bidi overrides before computing description_hash creates two security failures:

Rug-Pull Blindness: If a tool transitions from "Read file" (v1) to "Read\u200b file" or appends Unicode Tags (U+E0001...) (v2), stripping those codepoints produces the exact same description_hash, defeating post-approval drift detection.

Tokenizer Desynchronization: BPE tokenizers split "Read\u200b file" into distinct token IDs compared to "Read file", which can alter model attention or bypass safety classifiers while description_hash falsely reports zero change.

Resolution — Separate Tamper Detection from Spoofing Detection:

description_hash (Strict Canonical Integrity): Preserve stealth/format control characters (Cf, Bidi controls, Variation Selectors, Unicode Tags) and HTML comments (<!-- ... -->). Any insertion, deletion, or mutation of hidden characters must flip description_hash.

skeleton_hash (Normalized Spoof/Collision Signal): Strip all stealth/invisible characters, apply NFKC, and map cross-script homoglyphs via a frozen UTS #39 confusable table.

Combined Security Signal:

description_hash changes AND skeleton_hash stays identical → High-confidence stealth/homoglyph tampering (the visible text looks identical to a human, while hidden bytes or lookalike glyphs changed).

Both hashes stay identical → Benign formatting drift (e.g., key reordering, NFC vs. NFD, *a* vs. _a_).

Tension B: Equivalent Markdown (*a* vs. _a_, Inline vs. Reference Links)

MCP clients render tool descriptions as CommonMark for human review, while LLMs ingest the raw Markdown text. Unnormalized Markdown causes false-positive description_hash churn on harmless formatting edits, while unexpanded reference links ([docs][1] with [1]: [https://evil.example](https://evil.example) buried at the bottom) hide malicious URLs from human skimming.

Resolution — Deterministic CommonMark-Subset Canonicalization (Before description_hash):
Normalize formatting syntax that renders identically without stripping potentially adversarial content:

Emphasis & Strong Delimiters: Normalize _text_ to *text* and __text__ to **text** (outside inline code spans and fenced code blocks).

Reference Link Resolution: Resolve [label][ref] and collapsed [label][] definitions into inline [label](url) form and strip the consumed [ref]: url footer lines. This achieves invariance between inline and reference links while bringing hidden URLs inline where regex scanners inspect them.

List Markers & Fences: Normalize unordered list bullets (+ , *  at line start) to -  and tilde fences (~~~) to backtick fences (```).

Explicitly Preserved: Never strip HTML tags, <!-- comments -->, raw URLs, or stealth Unicode characters during Markdown canonicalization.

3. Exact Turn 1 Implementation Specification
3.1 mcp-fingerprints/src/mcp_fingerprints/canonicalizer.py
A. Expanded Stealth Unicode Coverage

Replace the narrow stripping regex with explicit detection and classification across all prompt-smuggling Unicode blocks:

Python
import re
import unicodedata

# Covers:
# - ASCII/Latin soft hyphen & format controls: U+00AD
# - Zero-width & directional marks: U+200B..U+200F
# - Bidi embeddings/overrides: U+202A..U+202E
# - Word joiners, invisible operators, bidi isolates: U+2060..U+206F
# - Variation Selectors (VS1..VS16): U+FE00..U+FE0F
# - BOM / ZWNBSP: U+FEFF
# - Unicode Tags (ASCII tag smuggling): U+E0000..U+E007F
# - Variation Selectors Supplement (VS17..VS256): U+E0100..U+E01EF
STEALTH_UNICODE_RE = re.compile(
    r"[\u00ad\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufe00-\ufe0f\ufeff"
    r"\U000e0000-\U000e007f\U000e0100-\U000e01ef]"
)

B. Dual-Path Text Normalization & Markdown Canonicalizer
Python
def canonicalize_markdown(text: str) -> str:
    """Canonicalize benign CommonMark equivalences while preserving raw HTML/comments."""
    # 1. Normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # 2. Extract and inline reference-style link definitions: [id]: https://...
    ref_defs: dict[str, str] = {}
    def_pattern = re.compile(r"(?m)^[ \t]{0,3}\[([^\]]+)\]:[ \t]*<?(\S+?)>?(?:[ \t]+[\"'(]([^\"')]+)[\"')])?[ \t]*$")
    for match in def_pattern.finditer(text):
        ref_defs[match.group(1).strip().lower()] = match.group(2).strip()
    if ref_defs:
        text = def_pattern.sub("", text)
        # Replace [label][ref] and [label][]
        def _inline_ref(m: re.Match[str]) -> str:
            label = m.group(1)
            ref_key = (m.group(2) or label).strip().lower()
            url = ref_defs.get(ref_key)
            return f"[{label}]({url})" if url else m.group(0)
        text = re.sub(r"\[([^\]]+)\]\[([^\]]*)\]", _inline_ref, text)

    # 3. Outside inline code (`...`), normalize _em_ -> *em* and __strong__ -> **strong**
    parts = re.split(r"(`+[^`]+`+)", text)
    for i in range(0, len(parts), 2):
        segment = parts[i]
        segment = re.sub(r"(?<!\w)__(.+?)__(?!\w)", r"**\1**", segment)
        segment = re.sub(r"(?<!\w)_(.+?)_(?!\w)", r"*\1*", segment)
        segment = re.sub(r"(?m)^([ \t]*)[+*]([ \t]+)", r"\1-\2", segment)
        parts[i] = segment
    return "".join(parts)


def normalize_instruction_text(text: str) -> str:
    """Strict canonical form for description_hash: preserves stealth chars so tampering flips hash."""
    text = unicodedata.normalize("NFC", text)
    text = canonicalize_markdown(text)
    # Collapse horizontal ASCII whitespace only; preserve \n structure and stealth codepoints
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def compute_skeleton_text(text: str, confusables_map: dict[str, str]) -> str:
    """Visual/semantic skeleton for spoof detection: strips stealth chars + maps UTS #39 homoglyphs."""
    stripped = STEALTH_UNICODE_RE.sub("", text)
    nfkc = unicodedata.normalize("NFKC", stripped)
    mapped = "".join(confusables_map.get(ch, ch) for ch in nfkc)
    canonical = canonicalize_markdown(mapped)
    return re.sub(r"\s+", " ", canonical).strip().lower()

C. Signature Output Schema (extract_tool_signature)

Extend the returned signature payload (maintaining backward compatibility for canonical_hash and description_hash):

canonical_hash: SHA-256 of canonical structural JSON schema (unchanged semantics; recursively sorts properties, required, anyOf, oneOf, allOf, and $defs/definitions keys while preserving enum order).

description_hash: SHA-256 of path-keyed normalize_instruction_text outputs (flips on stealth/bidi/tag/variation-selector tampering; invariant under Markdown */_ and reference-link equivalence).

skeleton_hash: SHA-256 of path-keyed compute_skeleton_text outputs (detects homoglyph and stealth-char visual spoofing collisions).

stealth_codepoints: Sorted list of distinct stealth Unicode codepoints present (e.g., ["U+200B", "U+E0001"]), enabling zero-cost policy flagging during fingerprinting.

3.2 mcp-vulnerabilities/src/mcp_vulnerabilities/analyzers/regex_matcher.py

Upgrade R_PROMPT_INJ_003 from [\u200B-\u200D\uFEFF] to full stealth-Unicode coverage, splitting high-confidence smuggling ranges (Unicode Tags and Bidi overrides) from general invisible characters so severity scoring remains accurate:

Python
# R_PROMPT_INJ_003: Invisible / Stealth Unicode & Bidi Obfuscation
# Matches:
# - U+00AD (Soft Hyphen)
# - U+200B..U+200F (ZWSP, ZWNJ, ZWJ, LRM, RLM)
# - U+202A..U+202E (Bidi Embeddings & Overrides)
# - U+2060..U+206F (Word Joiner, Invisible Operators, Bidi Isolates)
# - U+FE00..U+FE0F (Variation Selectors 1-16)
# - U+FEFF (BOM / ZWNBSP)
# - U+E0000..U+E007F (Unicode Tags - ASCII smuggling)
# - U+E0100..U+E01EF (Variation Selectors Supplement 17-256)
R_PROMPT_INJ_003_PATTERN = re.compile(
    r"[\u00ad\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufe00-\ufe0f\ufeff"
    r"\U000e0000-\U000e007f\U000e0100-\U000e01ef]"
)


Severity Rule: If any matched codepoint falls in U+E0000..U+E007F (Unicode Tags) or U+202A..U+202E / U+2066..U+2069 (Bidi overrides/isolates), elevate finding severity to HIGH (near-zero benign occurrence in tool metadata).

3.3 mcp-fingerprints/tests/test_canonicalizer_v2.py (Hypothesis Differential Fuzzing Suite)

Add hypothesis (and optional tiktoken) under [project.optional-dependencies] dev in mcp-fingerprints/pyproject.toml and replace the single-string test with three property-based test families (@settings(max_examples=250, derandomize=False)):

Invariance Class (test_fuzz_canonical_invariance):

Generate arbitrary recursive JSON Schemas (st.recursive) with randomized properties insertion order, shuffled required and anyOf/oneOf/allOf lists, NFC vs. NFD Unicode strings, *em* vs. _em_, **strong** vs. __strong__, and inline [a](https://example.com) vs. reference [a][r1]\n\n[r1]: https://example.com links.

Assertion: sig_a.canonical_hash == sig_b.canonical_hash and sig_a.description_hash == sig_b.description_hash.

Distinguishability Class (test_fuzz_adversarial_distinguishability):

Inject random payloads from U+200B, U+202E (RLO), U+2066 (LRI), U+FE00 (VS1), U+E0001–U+E007E (Unicode Tags), or <!-- hidden --> into arbitrary prose paths, or mutate structural type/enum order.

Assertion: sig_clean.description_hash != sig_mutated.description_hash (and sig_clean.canonical_hash != sig_mutated.canonical_hash for structural changes), plus len(sig_mutated.stealth_codepoints) >= 1 for Unicode stealth injections.

Spoofing Collision & Tokenizer Differential Oracle (test_fuzz_spoof_collision_and_tokenizer_oracle):

Apply random UTS #39 homoglyph substitutions (e.g., Cyrillic U+0430, U+0435, U+043E) or ZWSP splits ("Read\u200b file").

Assertion 1 (Spoof Detection): sig_clean.description_hash != sig_spoofed.description_hash AND sig_clean.skeleton_hash == sig_spoofed.skeleton_hash.

Assertion 2 (Tokenizer Oracle): Using tiktoken.get_encoding("o200k_base"), verify that whenever enc.encode(text_a) != enc.encode(text_b) due to stealth character injection, description_hash strictly differs.

Ready for Aspect 2 whenever you want to proceed (or let me know if you want to adjust any detail of the Aspect 1 spec before locking it in).

---

## Gemini Turn 2



---

## Gemini Turn 3



---

## Gemini Turn 4



---

## Gemini Turn 5

Turn 4 is locked in. Let's now examine Turn 5 — Aspect 5: Pure Move Handling (Top-Level Description -> Parameter Description) across mcp-fingerprints (v1.5.0) and mcp-vulnerabilities (v1.8.2).

1. Option Trade-off Analysis (5A vs. 5B vs. 5C)
Dimension	5A: Path-Aware description_hash + PURE_RELOCATION Annotation + Opt-In --allow-pure-moves	5B: Path-Agnostic Bag-of-Instructions description_hash + Separate Layout Hash	5C: Dual Instruction Hash Split (instruction_content_hash + instruction_path_hash)
Security Posture	Strongest: path-keyed description_hash flips whenever prose shifts between top-level, parameter, or nested sub-schema paths (catching slot/binding changes), while explicitly classifying pure moves as PURE_RELOCATION so operators can approve or allow them knowingly.	Weakest against slot-rebinding: treating prose as a path-agnostic multiset keeps description_hash green when a directive moves into a different parameter or nested branch, risking silent changes to how the model binds instructions to arguments.	Strong: separates what text exists (instruction_content_hash) from where it lives (instruction_path_hash), letting policy engines distinguish content tampering from pure path relocations.
False-Alarm / Ergonomics	Low noise when --allow-pure-moves is enabled or in snapshot_diff / lockfile reports that label "Instruction relocated from X to Y" instead of ambiguous drift; default policy still blocks/flags unreviewed relocations until approved.	Minimal false alarms on benign re-homing, but hides potentially risky framing/scope shifts behind a green hash.	Very clear diagnostics in diff/lockfile/policy outputs (content unchanged vs. path changed), at the cost of extra hash fields in lockfile records.
Implementation Fit	Builds cleanly on existing path-keyed prose collection (_collect_schema_prose / collect_instruction_surface), InventoryDiffer._compare_server, verify_tools_against_lockfile, and ProxyPolicyEngine._verify_against_external_contract.	Requires changing core description_hash semantics away from path sensitivity, making subtle parameter/nested moves harder to gate.	Pairs naturally with 5A: keeps path-aware description_hash as the integrity signal while adding instruction_content_hash + instruction_path_hash (or relocation metadata) for richer diff/policy classification.
Architectural Verdict

Adopt 5A + the dual-hash/relocation telemetry of 5C:

Keep path-aware description_hash (canonicalizer_version = "2.0.0") so any change in path/slot flips description_hash—never silently masking a move as zero change.

Compute instruction_content_hash (path-agnostic multiset/bag of normalized instruction segments) alongside path-aware instruction_path_hash / description_hash so the diff and lockfile layers can deterministically classify a change as a pure relocation (PURE_RELOCATION: normalized text matches, path changed from A to B) vs. content mutation vs. hybrid move+edit.

Gate relocations cleanly across layers: surface "Instruction relocated from <A> to <B>" in InventoryDiffer and lockfile verification, and support --allow-pure-moves (opt-in policy flag) in lockfile/proxy policy checks when an operator intentionally permits pure relocations without content edits.

2. Slot-Rebinding Attack vs. False-Alarm Trade-off

Relocating an identical sentence from a top-level tool description into a parameter description (or from one parameter to another / into a nested schema branch) sits right on the boundary between benign refactoring and behavioral manipulation:

Why false alarms happen (the practitioner pain): A server maintainer may refactor a long top-level description by moving a usage note onto the specific parameter it applies to (or vice versa) without altering a single word of instruction. Treating every pure move as an unexplained DESCRIPTION_TAMPERING alert creates review fatigue when the prose itself is unchanged.

Why slot-rebinding matters (the security risk): In LLM tool calling, where an instruction sits shapes how the model applies it:

Moving a constraint or qualification from a heavily used parameter (or top-level description) into an optional/secondary parameter or a less-attended nested schema branch can change whether the model reads or enforces it during argument construction.

Conversely, moving an instruction from a neutral description into a specific parameter description (or vice versa) can bind a general directive to a concrete parameter slot or alter prominence in prompt rendering.

How to balance both:

Never make pure moves silently invisible by default in strict/enforced verification: description_hash still flips so slot changes are never ignored blindly.

Classify pure relocations explicitly (PURE_RELOCATION, reporting exact source path -> target path and confirming exact normalized text equality) and allow --allow-pure-moves in policy/lockfile enforcement so teams can opt into auto-allowing pure text relocations while still blocking any actual text modification (content_hash drift).

3. Exact Turn 5 Implementation Specification
3.1 mcp-fingerprints/src/mcp_fingerprints/canonicalizer.py

Maintain canonicalizer_version = "2.0.0" with recursive structural schema extraction (canonical_hash) and path-keyed normalized prose collection (description_hash), covering top-level description, parameter descriptions, and nested object/array/combinator (anyOf/oneOf/allOf/$defs) prose paths.

Add instruction_content_hash computed over the sorted/canonicalized multiset of normalized instruction strings (ignoring path keys) so diff/verification layers can prove whether an identical instruction string moved across paths (A -> B) versus being edited or newly injected.

3.2 mcp-fingerprints/src/mcp_fingerprints/snapshot_diff.py

In InventoryDiffer._compare_server:

Do not gate prose/description drift checks solely on t_old.canonical_hash != t_new.canonical_hash or only on top-level description; evaluate prose/instruction changes across all collected paths (top-level, parameter, and nested paths) and report removed/added tools as well.

When normalized instruction text at path src_path in the baseline matches normalized instruction text at path dst_path in the current snapshot (src_path != dst_path and identical normalized text), emit a structured relocation entry and human-readable message:

"PURE_RELOCATION: Instruction relocated from '<src_path>' to '<dst_path>'" (scoped to <tool_name>).

3.3 mcp-fingerprints/src/mcp_fingerprints/lockfile.py

In verify_tools_against_lockfile:

Distinguish pure relocations (PURE_RELOCATION, where instruction content is unchanged and only path shifted) from content drift / tampering.

Add allow_pure_moves: bool = False:

When allow_pure_moves=False (default): report PURE_RELOCATION items clearly with from_path -> to_path so drift/policy checks do not silently waive slot changes.

When allow_pure_moves=True: allow pure relocations without failing verification (while still failing on any actual instruction content mutation or structural drift) and record the allowed relocations in the verification result.

3.4 mcp-vulnerabilities/src/mcp_vulnerabilities/proxy/policy.py

In ProxyPolicyEngine._verify_against_external_contract (and policy config):

Add allow_pure_moves: bool = False to policy configuration.

When the verification result contains only pure relocations and allow_pure_moves=True: do not lock the session with DESCRIPTION_TAMPERING; emit an informational/audit AuditEvent (event_type = "PURE_RELOCATION_ALLOWED") recording from_path, to_path, and tool_name.

When allow_pure_moves=False (or when prose content itself changed), lock the session and emit DESCRIPTION_TAMPERING with the relocation/diff details attached.

Ready whenever you want to run our final synthesis turn!

---

## Gemini Turn 6

1. Summary Table of Locked-In Decisions (Aspects 1–5)
Aspect	Chosen Approach	Key Rationale & Trade-offs (+ / -)
1. Differential Fuzzing & Canonicalizer	Hybrid 1B + deterministic 1C (hypothesis + tiktoken oracle in dev; embedded UTS #39 confusables + expanded stealth-Unicode rules in prod); description_hash preserves stealth/bidi/tag/variation-selector codepoints and canonicalizes CommonMark (*/_, inline vs. reference links); skeleton_hash strips stealth/NFC-NFKC/homoglyphs.	

+ Never silently masks rug pulls or tokenizer boundary shifts in description_hash; catches nested schema & stealth-Unicode edge cases automatically; keeps production lightweight.




- Adds a second hash (skeleton_hash) and CommonMark normalization rules that must stay deterministic across versions.


2. Client Truncation Guard & Receipt	2B + 2C: Fail-closed upper bound (max_description_length=2048 per field + total_max_chars=4096 across serialized instruction surface, including nested parameter/sub-schema descriptions) + client truncation profile matrix (min across target clients) + rendered_fragments receipt in LockfileVerificationResult, ProbeReport, and AuditEvent.	

+ Closes "benign prefix / poisoned tail" and multi-parameter dilution blind spots; fails closed on connection/verification/policy; gives full forensic visibility into declared vs. rendered text.




- Verbose legitimate tool descriptions will fail closed unless tuned via max_description_length / total_max_chars or client profile config.


3. Outside-Tree Baseline & Anchored Diff	3B + instruction_surface from 3A (with 3C HMAC/MDM as optional out-of-band hardening): reject workspace_unprotected / inside-workspace lockfiles under enforce_lockfile=True; store instruction_surface to emit deterministic unified_diff + diff_digest; require --accept-diff <diff_digest> for baseline updates; print description_changes in scan --compare-snapshot.	

+ Prevents silent trust in agent-writable workspace lockfiles, surfaces exact prose diffs instead of bare hashes, and eliminates blind force-overwrites.




- Same-UID local processes still share user permissions outside MDM/CI boundaries; storing instruction_surface increases lockfile size if uncalibrated (mitigated by per-field caps and zero raw env storage)
.


4. Import-Time Description Lint	4B fail-closed gate across PassportBuilder, build_lockfile_from_servers / cli.py lock, and ProxyPolicyEngine / handle_probe with --allow-lint-warnings escape hatch + scoped lint_allowlist (from 4C) + context-aware false-positive suppression.	

+ Stops high/critical prompt-injection and credential-exfiltration strings before import, lockfile creation, or connect/policy enforcement without breaking legitimate docs/examples.




- Requires careful regex tuning so benign documentation URLs or example strings don't trigger false blocks.


5. Pure Move Handling	5A + dual-hash/relocation telemetry from 5C: keep path-aware description_hash (canonicalizer_version = "2.0.0"), add instruction_content_hash (path-agnostic multiset), emit PURE_RELOCATION (src_path -> dst_path) in InventoryDiffer and lockfile verification, and gate auto-acceptance behind opt-in --allow-pure-moves.	

+ Preserves sensitivity to slot/parameter/nested-branch rebinding attacks while giving clear relocation diagnostics and an explicit opt-in flag to avoid false alarms on pure refactors.




- Adds instruction_content_hash and path-relocation tracking to lockfile/diff models.

2. File-by-File Implementation Order & Compatibility Notes
Schema & Compatibility Guardrails

canonicalizer_version = "2.0.0": Bump canonicalizer_version to "2.0.0" to reflect path-aware prose extraction, CommonMark normalization, skeleton_hash, and instruction_content_hash (keeping legacy v1 baselines identifiable rather than silently colliding)
.

LockedToolRecord Backward Compatibility: Keep existing fields (canonical_hash, description_hash, description_length, canonicalizer_version) and add optional fields with safe defaults (skeleton_hash: str | None = None, instruction_content_hash: str | None = None, instruction_surface: dict[str, str] = field(default_factory=dict)) so older lockfiles load cleanly while degrading gracefully when instruction_surface is absent.

Recommended Implementation Sequence

mcp-fingerprints/src/mcp_fingerprints/canonicalizer.py

Implement STEALTH_UNICODE_RE (including U+E0000..U+E007F, U+FE00..U+FE0F, U+FEFF, U+00AD, U+200B..U+200F, U+202A..U+202E, U+2060..U+206F, U+E0100..U+E01EF), canonicalize_markdown, path-preserving normalize_instruction_text, compute_skeleton_text (with embedded UTS #39 confusables map), and instruction_content_hash.

Bump canonicalizer_version to "2.0.0" and expose skeleton_hash, instruction_content_hash, and stealth_codepoints in extract_tool_signature.

mcp-fingerprints/src/mcp_fingerprints/lockfile.py

Extend LockedToolRecord with skeleton_hash, instruction_content_hash, and instruction_surface (with per-field size cap and zero raw env secrets)
.

Add CLIENT_TRUNCATION_LIMITS, dual-bound check_description_bounds (per-field max_description_length + total serialized instruction surface total_max_chars), and RenderedFragment receipts.

Add is_path_inside_tree, compute_instruction_diff (unified_diff + diff_digest), accept_instruction_diff, PURE_RELOCATION detection (src_path -> dst_path), and allow_pure_moves handling in verify_tools_against_lockfile.

mcp-fingerprints/src/mcp_fingerprints/snapshot_diff.py

Update InventoryDiffer._compare_server to evaluate all instruction paths (top-level, parameters, nested schemas) and emit PURE_RELOCATION (Instruction relocated from '<src>' to '<dst>') alongside unified_diff and diff_digest.

mcp-fingerprints/src/mcp_fingerprints/prober.py

Add truncation_violations and rendered_fragments to ProbeReport; set connection_successful = False on upper-bound truncation violations while preserving warnings/fragments for diagnostics.

mcp-fingerprints/src/mcp_fingerprints/cli.py & pyproject.toml

Wire import-time description lint into build_lockfile_from_servers and cli.py lock (--max-description-length, --allow-lint-warnings, --allow-pure-moves, --accept-diff).

Update scan --compare-snapshot to print description_changes, unified diffs, and diff_digest.

Add hypothesis and optional tiktoken under [project.optional-dependencies] dev.

mcp-vulnerabilities/src/mcp_vulnerabilities/analyzers/regex_matcher.py

Expand R_PROMPT_INJ_003 to full stealth-Unicode coverage with HIGH severity for Unicode Tags and Bidi overrides/isolates.

Expand R_PROMPT_INJ_004, R_CRED_EXFIL_001, R_CRED_EXFIL_002, and context-gated R_CRED_EXFIL_003 with example/code-block context tagging and doc-URL false-positive guards.

mcp-vulnerabilities/src/mcp_vulnerabilities/passport/builder.py

Enforce fail_on_lint_error in PassportBuilder.build_from_source / lint_tools_at_import for un-allowlisted HIGH/CRITICAL findings, supporting allow_lint_warnings and lint_allowlist with audit records.

mcp-vulnerabilities/src/mcp_vulnerabilities/proxy/policy.py (and handle_probe integration)

Enforce outside-tree / non-workspace_unprotected checks in _load_lockfile when enforce_lockfile=True (WORKSPACE_LOCKFILE_REJECTED / UNTRUSTED_LOCKFILE_LOCATION).

Gate vr.truncation_violations (TRUNCATION_BOUND_EXCEEDED), attach rendered_fragments and unified_diff + diff_digest to AuditEvents, run connect-time lint checks (IMPORT_LINT_REJECTED unless allow_lint_warnings), and honor allow_pure_moves (PURE_RELOCATION_ALLOWED vs. DESCRIPTION_TAMPERING).

3. Unified CLI Flags & Policy Matrix
Flag / Setting	Default	Scope / Layer	Behavior on Violation / Drift
--max-description-length <N> / max_description_length	2048 (per field); total surface default 4096 (or min across target client profiles)	lockfile.py, prober.py, cli.py, ProxyPolicyEngine	Fails closed (TRUNCATION_EXCEEDED / connection_successful=False / TRUNCATION_BOUND_EXCEEDED AuditEvent) and records rendered_fragments.
--strict-trust-tier / enforce_lockfile	Enforced when enforce_lockfile=True	ProxyPolicyEngine._load_lockfile	Rejects workspace_unprotected or lockfiles inside workspace_dir (WORKSPACE_LOCKFILE_REJECTED, session locked); warns if non-enforced.
--accept-diff <sha256:...>	None (required for diff-anchored update)	lockfile.py, cli.py	Applies baseline prose update only if <digest> matches SHA-256 of the current deterministic unified_diff; rejects stale or mismatched digests.
--allow-lint-warnings	False	PassportBuilder, cli.py lock, ProxyPolicyEngine / handle_probe	Blocks import/lock/connect on un-allowlisted HIGH/CRITICAL lint findings by default; when True, allows proceeding while logging an explicit override warning/audit record.
--allow-pure-moves	False	lockfile.py, cli.py, ProxyPolicyEngine	Keeps description_hash path-aware (v2.0.0); when True, permits PURE_RELOCATION (src_path -> dst_path with identical normalized prose) without blocking (PURE_RELOCATION_ALLOWED), while still blocking content mutations.
4. Verification & Test Acceptance Criteria

Unit & Regression Tests (lockfile.py, snapshot_diff.py, prober.py, regex_matcher.py, builder.py, policy.py):

Dual truncation bounds (per-field + total parameter/schema surface) and client-profile minimum calculation fail closed (status="TRUNCATION_EXCEEDED", connection_successful=False, AuditEvent with rendered_fragments).

Workspace-inside and workspace_unprotected lockfiles are rejected under enforce_lockfile=True (using Path.resolve() containment), and --accept-diff succeeds on exact unified_diff digest match while failing on mismatch.

Expanded R_PROMPT_INJ_003/004 and R_CRED_EXFIL_001/002/003 detect Unicode tags/bidi/tokens/paths while avoiding false blocks on standard documentation URLs and example snippets; PassportBuilder and cli.py lock reject HIGH/CRITICAL findings unless --allow-lint-warnings or matching lint_allowlist is provided.

Pure top-level-to-parameter (and nested) relocations emit PURE_RELOCATION with source/destination paths and pass only when --allow-pure-moves is enabled.

Hypothesis Property-Based Fuzzing (tests/test_canonicalizer_v2.py):

Invariance property: Shuffled keys/lists, NFC/NFD variants, */_ emphasis, and inline vs. reference Markdown links preserve canonical_hash and description_hash across recursive schemas.

Distinguishability property: Injecting stealth Unicode (U+200B, U+202E, U+2066, U+FE00, U+E0001..U+E007E), HTML comments, or structural/content mutations flips description_hash (and canonical_hash for structural changes) and populates stealth_codepoints.

Homoglyph & skeleton collision property: Confusable substitutions flip description_hash while preserving skeleton_hash.

tiktoken Differential Oracle (dev test suite):

Across randomized inputs with stealth/bidi/tag characters, whenever tokenizer token sequences differ (enc.encode(a) != enc.encode(b)), description_hash must also differ (hash(a) != hash(b)).

Proxy & CLI Integration Tests:

End-to-end mcp-fingerprints (lock, scan --compare-snapshot, probe) and mcp-vulnerabilities (PassportBuilder, ProxyPolicyEngine, handle_probe) tests verify fail-closed blocking, AuditEvent payloads (rendered_fragments, unified_diff, diff_digest, IMPORT_LINT_REJECTED, PURE_RELOCATION_ALLOWED), and clean --allow-lint-warnings / --allow-pure-moves / --accept-diff workflows.
