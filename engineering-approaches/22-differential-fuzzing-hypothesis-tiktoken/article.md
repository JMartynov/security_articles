---
id: N04
title: "Catching Canonicalizer & Tokenizer Drift With Hypothesis + tiktoken Oracles"
directory: engineering-approaches/22-differential-fuzzing-hypothesis-tiktoken
audience: "Application Security (AppSec) engineers, Open-Source MCP server maintainers"
target_length: "1,900 words"
status: Ready
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
substack_tags:
  - appsec
  - fuzzing
  - python
  - llm-security
  - testing
devto_tags:
  - python
  - security
  - testing
  - ai
references_verified: 2026-12-27
---

# Catching Canonicalizer & Tokenizer Drift With Hypothesis + tiktoken Oracles

*Pairing Hypothesis invariance and distinguishability properties with a `tiktoken` differential oracle so lossy normalizers never hide invisible bytes behind green CI.*

> **TL;DR:** For **AppSec engineers** and **open-source MCP server maintainers** reviewing schema canonicalizers and lockfiles (`pytest`, `hypothesis`, `tiktoken`, `.cursor/mcp.json`), invariance-only tests miss a classic "collapse-to-equal" bug where over-aggressive normalization strips stealth Unicode bytes before hashing. Splitting structural, instruction-surface, and confusable-skeleton hashes—then testing them with paired Hypothesis properties and a `cl100k_base` differential oracle—catches normalizer-vs-tokenizer drift in under a second in CI.

*While maintaining [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints)—an open-source MCP server passport catalog (`6,555` JSON files as of `2026-12-27`)—I needed CI proof that Canonicalizer v2 (`2.0.0`) resists both false formatting drift and hidden Unicode bytes. Here is the paired Hypothesis and `tiktoken` oracle pattern that worked across Python schema pipelines.*

---

Picture an AppSec engineer signing off on a canonicalizer pull request across dozens of MCP repositories because all 40 golden-file fixtures passed. Two weeks later, a single `U+200B` zero-width space or Cyrillic `а` (`U+0430`) shifts how `tiktoken` tokenizes a tool description—while a naive normalizer collapses the perturbed text into the same digest and hides the mutation. Testing only invariance ("equivalent inputs hash the same") misses that collapse-to-equal trap unless paired with distinguishability properties and a tokenizer oracle.

Where this oracle stops—and where sibling checks take over:

- **PR byte-scrubbing checks:** Inspect raw commit bytes (`C0` controls, ANSI escapes) during diff review, whereas this oracle proves your canonicalizer preserves drift signals.
- **Canonicalizer + tokenizer oracle (this article):** Pairs Hypothesis invariance and distinguishability properties with `cl100k_base` tokenization to catch lossy normalization bugs.
- **Index permutation and latency tests:** Benchmark multi-layer matcher throughput and `500x` topology ordering at scale rather than BPE token divergence.

---

## 1. The Collapse-to-Equal Trap

Run a minimal Hypothesis check against a textbook "clean-up" normalizer first, and the blind spot surfaces immediately:

```text
=== 1. Demonstrating Collapse-to-Equal Bug on Naive Over-Stripper ===
[PASS-DEMO] Hypothesis caught naive collapse bug: Collapse-to-equal! stealth=U+00AD erased by naive_overstripper; hash=sha256:e7cab7149df57eba...
  base     cl100k_base len=4 ids=[4518, 12827, 2242, 21676]
  poisoned cl100k_base len=5 ids=[4518, 16067, 12827, 2242, 21676]
  naive hash equal? True | tiktoken tokens differ? True
```

Why did that happen? Consider a naive normalizer written to quiet noisy whitespace and formatting diffs:

```python
def naive_overstripper(text: str) -> str:
    cleaned = "".join(ch for ch in text if unicodedata.category(ch) != "Cf")
    cleaned = unicodedata.normalize("NFKC", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()
```

Every golden-file invariance test passes on `naive_overstripper`. Reorder JSON keys or add extra spaces, and the output digest stays identical. However, deleting Unicode format characters (`Cf`) and running `NFKC` before hashing erases `U+00AD` (soft hyphen) and `U+200B` (zero-width space).

Meanwhile, `tiktoken` (`cl100k_base`) is lossless over UTF-8. Inserting `U+200B` splits `"Read repository config safely"` from 4 tokens into 5 tokens (`[4518, 16067, 12827, 2242, 21676]`). Your policy gate signs off on an unchanged SHA-256 while the model receives a perturbed token stream.

---

## 2. Splitting the Hash Contract Before Fuzzing It

Before writing property tests, separate three distinct jobs that a single hash cannot serve simultaneously. In [src/mcp_fingerprints/canonicalizer.py](https://github.com/JMartynov/mcp-fingerprints/blob/main/src/mcp_fingerprints/canonicalizer.py) (`CANONICALIZER_VERSION = "2.0.0"`), each tool signature emits separate digests:

- **`canonical_hash` (structural shape only):** `extract_structural_schema()` drops `_SCHEMA_PROSE_KEYS` (`description`, `title`, `examples`, `$comment`), sorts `properties` and `$defs`, deduplicates `required`, and canonically orders `anyOf`/`oneOf`/`allOf` branches. Rewording a docstring never causes false schema drift.
- **`description_hash` (stealth-preserving instruction surface):** `normalize_instruction_text()` runs Unicode `NFC`, folds CommonMark `_word_` to `*word*`, resolves reference links (`[text][id]`) to inline links, and collapses ASCII whitespace. Crucially, it **preserves** `STEALTH_UNICODE_RE` (8 intervals: `U+00AD`, `U+200B-U+200F`, `U+202A-U+202E`, `U+2060-U+206F`, `U+FE00-U+FE0F`, `U+FEFF`, `U+E0000-U+E007F`, `U+E0100-U+E01EF`) and records `stealth_codepoints`.
- **`skeleton_hash` (visual spoof parity):** `skeletonize_instruction_text()` runs an explicit four-step pipeline—strip `STEALTH_UNICODE_RE`, apply `NFKC`, translate a curated Cyrillic/Greek/Latin `_CONFUSABLES` subset inspired by UTS #39, and pass through `normalize_instruction_text()`. Stripping stealth bytes here is intentional so spoofed strings match their clean visual skeleton while `description_hash` still flips.

For open-source MCP maintainers bumping normalizer logic, versioning matters just as much as hashing. Both `snapshot_diff.py` and `drift_detector.py` inspect `canonicalizer_version` (`1.x` vs `2.0.0`) so upgrading canonicalizers across releases does not flood downstream lockfile users with false tamper alerts.

![Differential Oracle Fuzzing: Canonicalizer v2 vs. tiktoken](img/oracle-drift-map.png)

---

## 3. Paired Hypothesis Invariance and Distinguishability Strategies

Once the hash contract is split, never write an invariance `@given` test alone. Pair every invariance property with an explicit distinguishability property in [tests/test_canonicalizer_v2.py](https://github.com/JMartynov/mcp-fingerprints/blob/main/tests/test_canonicalizer_v2.py):

```python
@settings(max_examples=35, deadline=None)
@given(
    word=st.text(alphabet="abcdefghijklmnopqrstuvwxyz0123456789", min_size=3, max_size=10),
    accented=st.sampled_from(["café", "naïve", "résumé", "über"]),
    extra_ws=st.sampled_from([" ", "  ", "\t", "\n  "]),
    reverse_props=st.booleans(),
    reverse_required=st.booleans(),
    reverse_anyof=st.booleans(),
)
def _prop_invariance(word, accented, extra_ws, reverse_props, reverse_required, reverse_anyof):
    d1 = f"Check *{word}* in {accented} [guide](https://example.com/{word})"
    d2 = (
        f"Check{extra_ws}_{word}_{extra_ws}in{extra_ws}{unicodedata.normalize('NFD', accented)}"
        f"{extra_ws}[guide][ref]\n\n[ref]: https://example.com/{word}"
    )
    sig_a = extract_tool_signature(make_tool(d1, reverse=False))
    sig_b = extract_tool_signature(make_tool(d2, reverse=(reverse_props or reverse_required or reverse_anyof)))
    assert sig_a.canonical_hash == sig_b.canonical_hash
    assert sig_a.description_hash == sig_b.description_hash
```

The companion test `test_hypothesis_distinguishability_stealth_and_homoglyphs` enforces the opposite guarantee:

- **Stealth codepoint sampling:** Draws from 9 representative stealth bytes (`\u00ad`, `\u200b`, `\u200d`, `\u202e`, `\u2060`, `\ufe0f`, `\ufeff`, `\U000e0041`, `\U000e0100`) and asserts `stealth_sig.description_hash != base_sig.description_hash`.
- **Confusable pairing:** Draws Cyrillic lookalikes (`a`/`\u0430`, `e`/`\u0435`, `o`/`\u043e`, `p`/`\u0440`) and asserts `homoglyph_sig.description_hash != base_sig.description_hash` while `skeleton_hash` stays equal.
- **Fast PR budget:** Keeping `max_examples=35` lets all 41 test items in [tests/test_canonicalizer_v2.py](https://github.com/JMartynov/mcp-fingerprints/blob/main/tests/test_canonicalizer_v2.py) finish in `0.28s` locally (verified `as of 2026-12-27` on Python `3.14.6`, `pytest==9.1.1`, `hypothesis==6.174.1`, `tiktoken==0.14.0`).

If anyone accidentally inserts `NFKC` or strips `STEALTH_UNICODE_RE` inside `normalize_instruction_text()`, Hypothesis shrinks the counterexample to a short string and breaks the PR immediately.

Checking both `description_hash !=` and `skeleton_hash ==` inside the same property also protects MCP maintainers from noisy alert fatigue. Policy gates immediately flag the tampered digest, while audit tooling still links the spoofed string back to its clean visual skeleton.

---

## 4. The `tiktoken` Differential Oracle and Offline CI Hazard

Hypothesis checks the rules you remembered to write; a `tiktoken` (`cl100k_base`) oracle tests against an independent BPE tokenizer. I ran the standalone lab inside an isolated, zero-mount Ubuntu `24.04` `aarch64` Lima VM (`lab-n04`, Python `3.12.3`, `mcp-fingerprints==1.6.8`, `hypothesis==6.179.0`, `tiktoken==0.14.0`):

```bash
HYPOTHESIS_STORAGE_DIRECTORY=/tmp/hyp_cache \
  /tmp/venv/bin/python /tmp/work/differential_oracle_lab.py
```

![Labrunner Differential Oracle Output](img/labrunner-differential-oracle.png)

*Terminal capture from `lab-n04` (`HYPOTHESIS_STORAGE_DIRECTORY=/tmp/hyp_cache` exported in the shell environment prior to invocation).*

Every stealth and confusable variant shifted `cl100k_base` tokenization away from the clean baseline (`4` tokens) while triggering a `description_hash` flip and preserving `skeleton_hash` parity:

- **`zwsp_U+200B`:** `tokens=5` (`diff=True`), `desc_diff=True`, `skel_eq=True`, `stealth=['U+200B']`.
- **`rlo_U+202E`:** `tokens=6` (`diff=True`), `desc_diff=True`, `skel_eq=True`, `stealth=['U+202E']`.
- **`tag_U+E0041`:** `tokens=7` (`diff=True`), `desc_diff=True`, `skel_eq=True`, `stealth=['U+E0041']`.
- **`cyrillic_U+0430`:** `tokens=6` (`diff=True`), `desc_diff=True`, `skel_eq=True`, `stealth=[]`.
- **`nfkc_ligature_U+FB01_plus_zwsp`:** `tokens=18` (`diff=True`), `desc_diff=True`, `skel_eq=True`, `stealth=['U+200B']`.

Notice the token deltas prove **differential sensitivity**, not exploitability on their own. Whenever `enc.encode(norm(variant)) != enc.encode(norm(base))` holds while `description_hash` matches, your normalizer has a silent collapse bug.

There is one subtle CI trap in `test_tiktoken_differential_oracle_with_offline_skip`:

```python
try:
    enc = tiktoken.get_encoding("cl100k_base")
except (OSError, ValueError, RuntimeError) as exc:
    pytest.skip(f"tiktoken encoding unavailable offline: {exc}")
```

Graceful skipping keeps developer laptops working on airplanes, but in air-gapped CI runners it can quietly turn an oracle into a permanent no-op (`40 passed, 1 skipped`). Pre-bake the `cl100k_base` BPE file into your CI image (`TIKTOKEN_CACHE_DIR=/opt/tiktoken_cache`) and treat skips as warnings or failures on release branches.

---

## 5. Trade-offs, Alternatives, and Honest Limitations

How does this differential oracle compare against adjacent verification tools as of `2026-12-27`?

- **Golden-file unit tests:** Fast and offline, yet only verify inputs you thought to write down and cannot catch unscripted collapse-to-equal regressions.
- **Invariance-only Hypothesis suites:** Great for catching JSON key and branch ordering bugs, but silently approve any over-stripper that collapses distinct inputs to the same hash.
- **Semantic MCP scanners ([snyk/agent-scan](https://github.com/snyk/agent-scan), [cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner)):** Stronger at classifying natural-language prompt injection, skills malware, and YARA/LLM policy violations; they do not verify canonicalizer hash invariants or BPE drift.

State these boundaries clearly in AppSec reviews:

- **Bounded search budgets:** Running `max_examples=35` keeps PR gates sub-second, so schedule nightly higher-example runs (`max_examples=500`) with persistent Hypothesis databases for deep shrinking.
- **Single-tokenizer scope:** Checking `cl100k_base` models OpenAI-style byte-level BPE, not `o200k_base` or SentencePiece tokenizers used by other model families.
- **Structural shape vs. full JSON Schema semantics:** `canonical_hash` checks structural key/branch order, not semantic shifts inside regex `pattern`, `const`, or nested `$ref` targets.
- **Curated confusable scope:** `_CONFUSABLES` is a pragmatic subset inspired by Unicode UTS #39 rather than full normative `confusables.txt` mapping.
- **Not a semantic detector:** Hash invariants prove your normalizer preserves stealth bytes; you still need semantic scanners or runtime proxies to evaluate plain English tool instructions.

---

## 6. Defenses & What to Do on Monday

### Source Code & Reproducible Demo

* **Canonicalizer & property tests (`mcp-fingerprints`):** [src/mcp_fingerprints/canonicalizer.py](https://github.com/JMartynov/mcp-fingerprints/blob/main/src/mcp_fingerprints/canonicalizer.py) and [tests/test_canonicalizer_v2.py](https://github.com/JMartynov/mcp-fingerprints/blob/main/tests/test_canonicalizer_v2.py)
* **Standalone differential oracle lab (`security_articles`):** [lab/differential_oracle_lab.py](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/22-differential-fuzzing-hypothesis-tiktoken/lab/differential_oracle_lab.py)

### What to Do on Monday

**Before:** Golden fixtures stay green while lossy normalization hides `U+200B` and Cyrillic lookalikes. **After:** A paired Hypothesis + `cl100k_base` gate (`<1s` in CI) flags collapse-to-equal regressions on every PR.

You can roll out this oracle pattern in three concrete steps without slowing feature teams:

1. **Step 1 (5 mins — Baseline):** Run [lab/differential_oracle_lab.py](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/22-differential-fuzzing-hypothesis-tiktoken/lab/differential_oracle_lab.py) against your normalizer and flag any input where `cl100k_base` token IDs shift while your instruction hash stays unchanged.
2. **Step 2 (30 mins — Lock & Scope):** Separate structural (`canonical_hash`), stealth-preserving (`description_hash`), and confusable-folded (`skeleton_hash`) digests, and require explicit diff review (`--accept-diff`) whenever instruction digests change.
3. **Step 3 (Ongoing — CI Gate):** Wire paired invariance + distinguishability `@given` tests into GitHub Actions, pre-seed `TIKTOKEN_CACHE_DIR` in the runner image, and fail or alert on `tiktoken` skips.

---

*About the tools: I created and actively maintain [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) (an open-source MCP server passport and tool-signature catalog) and [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) (an open-source MCP security scanner and OSV advisory database), which serve to inventory, fingerprint, and audit MCP servers across developer fleets and CI pipelines. You're welcome to have a look at the repositories, try them out, or share feedback if you're building in this space.*
