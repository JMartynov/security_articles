# Competitive & Approach Comparison — Article N04: Catching Canonicalizer & Tokenizer Drift With Hypothesis + tiktoken Oracles

This file documents the verified comparison matrix for **Article N04** (`engineering-approaches/22-differential-fuzzing-hypothesis-tiktoken/`).

- **Promoted Repos (strict limit, max 2–3 mentions):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **Verification Basis:** Local repository inspection of `mcp-fingerprints` (`v1.6.8`, commit `ea364da0`) and public tool capabilities as of `2026-12-27`. Re-verify external repo statuses before publication per [`AGENT.md`](../../AGENT.md).
- **Legend:** ✅ supported / enforced · 🟡 partial / conditional · ➖ not covered · ⚠️ caveat

---

## 1. Canonicalizer & Tokenizer Verification Approaches

**Story for N04:** "Static fixtures check what you thought of; invariance-only fuzzing approves over-stripping bugs; semantic scanners check payload intent, not hash/tokenizer equivalence. Paired invariance + distinguishability invariants with a `tiktoken` differential oracle close the gap."

| Approach / Tool | Catches Key / Branch Order Bugs | Catches Stealth Unicode (`\u200b`, Tags, Bidi) | Prevents "Collapse-to-Equal" Lossy Bugs | Checks Divergence vs LLM BPE (`tiktoken`) | Separates Structural vs Prose vs Skeleton Digests | Works Offline Without LLM API Keys |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **Golden-file / static unit tests** | 🟡 fixed cases only | 🟡 fixed cases only | ➖ misses unscripted cases | ➖ | ➖ | ✅ |
| **Invariance-only Hypothesis tests** | ✅ randomized orderings | ➖ can silently pass if stripped | ❌ *blind spot* (approves `return ""`) | ➖ | ➖ | ✅ |
| **Aggressive NFKC / regex sanitizer** | 🟡 if JSON sorted | ❌ strips before hashing | ❌ erases stealth tamper signal | ❌ diverges from BPE tokens | ➖ collapses into one string | ✅ |
| **Semantic MCP scanners (`snyk/agent-scan`, `cisco-ai-defense/mcp-scanner`)** | ➖ | 🟡 semantic / YARA rules | ➖ not a hash verifier | ➖ | ➖ | 🟡 Cisco offline JSON; Snyk uses API |
| **`mcp-fingerprints` Canonicalizer v2 + Hypothesis + `tiktoken` oracle** | ✅ keys, `required`, `anyOf`/`oneOf`/`allOf` | ✅ preserves & reports `STEALTH_UNICODE_RE` | ✅ paired distinguishability invariant | ✅ `cl100k_base` differential check | ✅ `canonical_hash`, `description_hash`, `skeleton_hash` | 🟡 Hypothesis runs offline; `tiktoken` requires cached `.tiktoken` BPE file |

---

## 2. Honest Trade-Offs & Limitations (Required by `AGENT.md` §4)

1. **Bounded Hypothesis search budgets (`max_examples=35`):** Property tests in CI trade exhaustive Unicode/AST coverage for sub-second speed (`0.28s` across 41 tests). Unusual edge cases outside the generator alphabet still require explicit targeted fixtures or higher `--hypothesis-seed` budgets in nightly runs.
2. **Tokenizer version drift (`cl100k_base` vs `o200k_base` / vendor tokenizers):** `test_tiktoken_differential_oracle_with_offline_skip` currently queries `cl100k_base`. Different models (GPT-4o `o200k_base`, Claude, Gemini SentencePiece) split rare codepoints differently—differential oracles reduce blind spots, not all cross-model tokenizers at once.
3. **Offline cache dependency for `tiktoken`:** In air-gapped environments where `cl100k_base` is not pre-cached, `tiktoken.get_encoding("cl100k_base")` raises an error and the test skips (`pytest.skip(...)`) unless the BPE asset is bundled or cached.
4. **Structural/hash verification vs semantic intent:** Canonicalizer v2 + Hypothesis + `tiktoken` proves *digest sensitivity and normalization soundness*, not whether plain English prose is malicious. Semantic scanners like `snyk/agent-scan` or `cisco-ai-defense/mcp-scanner` remain complementary for natural-language prompt-injection classification.

---

## 3. One-Glance Decision Guide (for Readers)

- **Need to prove your JSON Schema / prompt normalizer doesn't strip invisible attack bytes?** Run paired Hypothesis **invariance + distinguishability** properties and cross-check against `tiktoken`.
- **Need to distinguish harmless formatting churn from stealth-tag tampering or homoglyph spoofing?** Compare `canonical_hash`, `description_hash`, `skeleton_hash`, and `stealth_codepoints`.
- **Need to judge whether plain ASCII prose contains a prompt injection?** Pair deterministic hash gating with a semantic analyzer (`snyk/agent-scan` or `cisco-ai-defense/mcp-scanner`).
