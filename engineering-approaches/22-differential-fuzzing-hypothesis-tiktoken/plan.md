# Plan — Article N04: Catching Canonicalizer & Tokenizer Drift With Hypothesis + tiktoken Oracles

- **Article ID:** `N04` *(Candidate `#12` from `reports/NEW_ARTICLE_CANDIDATES_TOP10_2026-12-27.md`)*
- **Track & Directory:** `engineering-approaches/22-differential-fuzzing-hypothesis-tiktoken/`
- **Target Audience:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P8: Open-Source MCP Server Maintainer`)*
- **Target Length:** `~1,900 words`
- **Target Platforms:** `Substack` (primary) → `Medium` → `Dev.to` | `r/cybersecurity` (`1x` only, no inline PNG, `1x/wk`) | Hacker News | LinkedIn / X
- **Source Anchors (`JMartynov/mcp-fingerprints` as of `2026-12-27`):**
  - `src/mcp_fingerprints/canonicalizer.py`: `STEALTH_UNICODE_RE`, `normalize_instruction_text`, `skeletonize_instruction_text`, `extract_structural_schema`, `collect_instruction_surface`, `extract_tool_signature` (`canonical_hash`, `description_hash`, `skeleton_hash`, `instruction_content_hash`, `stealth_codepoints`).
  - `tests/test_canonicalizer_v2.py`: `test_differential_fuzz_normalization_and_homoglyphs`, `test_hypothesis_invariance_json_keys_anyof_required_unicode_markdown`, `test_hypothesis_distinguishability_stealth_and_homoglyphs`, `test_tiktoken_differential_oracle_with_offline_skip`, `test_stealth_unicode_re_preserves_and_reports_codepoints`, `test_skeleton_hash_uts39_confusables_and_nfkc`.

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P8: Open-Source MCP Server Maintainer`)*
- **Kind of People & Stack:** Product/AppSec engineers reviewing MCP server PRs, lockfiles, and tool-schema canonicalizers across 20–200 repos (`pytest`, `hypothesis`, `tiktoken`, `.cursor/mcp.json`, GitHub Actions); plus OSS MCP SDK/server maintainers trying to prove schema-hashing updates do not silently swallow prompt-injection mutations.
- **Working Scenario:** Consider an AppSec engineer reviewing a canonicalizer PR whose golden-file tests are all green, while a single zero-width character (`\u200b`), RTL override (`\u202e`), Unicode Tag (`\U000e0041`), or Cyrillic homoglyph (`\u0430`) changes the token stream `tiktoken` feeds an LLM without flipping the tool's approved hash.
- **Active Task / Goal:** Ship a deterministic tool-contract normalizer and CI fuzz gate this week that catches both equivalence bugs (false drift alerts on harmless formatting) and collapse bugs (hidden instructions hashing equal to clean descriptions).
- **Current Workflow & Day-to-Day Progress:** Static unit tests assert a handful of hand-written fixtures; SAST and JSON-schema validators ignore prose fields or run aggressive NFKC/whitespace stripping that erases security-relevant invisible bytes before hashing.
- **Pain Points & Core Blind Spot:** Testing only **invariance** ("these two equivalent inputs hash the same") creates a classic "collapse-to-equal" blind spot: a buggy canonicalizer that strips too aggressively passes every invariance test while hashing poisoned descriptions identically to clean ones. Conversely, testing canonicalizers in isolation ignores how the downstream LLM BPE tokenizer (`tiktoken`) actually splits those bytes.
- **How This Article Resolves It:** Pairs **Hypothesis invariance strategies** (JSON key/branch permutations, NFD/NFC, whitespace, CommonMark equivalence) with **explicit distinguishability properties** (`STEALTH_UNICODE_RE` + Cyrillic/Greek homoglyphs) and a **`tiktoken` (`cl100k_base`) differential oracle** that fails the build whenever tokenizer output diverges while canonical hashes collide—implemented across `canonicalizer.py` (`description_hash` vs `skeleton_hash` vs `canonical_hash`) and `test_canonicalizer_v2.py`.
- **Concrete Before → After:**
  - **Before:** Golden-file fixtures pass while aggressive normalization silently erases stealth Unicode or homoglyphs, leaving `description_hash` unchanged when `tiktoken` sees a different prompt.
  - **After:** A fast Hypothesis + `tiktoken` oracle suite (`< 1s` in CI, with clean offline fallback) enforces both invariance and distinguishability, shrinking counterexamples to minimal reproducing strings before merge.

---

## Strict Pivot Guardrails (No Overlap With `#18` or `E15`)

- **Distinct from `#18` (*Unicode Control Byte Scrubbing*):** `#18` catalogs C0/ANSI/zero-width/bidi character classes for PR reviewers and compares byte scrubbing vs semantic scanning (`snyk/agent-scan`, `cisco-ai-defense/mcp-scanner`). **N04 does NOT catalog PR review tricks or byte-scrubbing checklists**—it teaches **property-based test design** (paired invariance + distinguishability invariants and a `tiktoken` differential oracle) to test canonicalizers and normalizers.
- **Distinct from `E15` (*500x Permutation Fuzzing and Sub-Second Index Budgets*):** `E15` focuses on fixed-seed 500x list/topology permutation fuzzing across matcher Layers 1–3 and DuckDB index latency budgets. **N04 focuses on Hypothesis shrinking strategies, the "collapse-to-equal" invariant trap, `description_hash` vs `skeleton_hash` separation, and differential oracle comparison against `tiktoken` BPE tokenization.**

---

## 1. Core Idea & Value for Readers

Invariance tests alone cannot tell a faithful canonicalizer apart from a lossy sanitizer that deletes attacks before hashing. Pairing Hypothesis invariance properties with Hypothesis distinguishability properties—and cross-checking both against a `tiktoken` differential oracle—catches canonicalizer-vs-tokenizer drift automatically in CI.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Picture an AppSec engineer signing off on a canonicalizer upgrade because all 40 golden-file fixtures in CI passed. Two weeks later, a single `U+200B` zero-width space or Cyrillic `а` (`U+0430`) shifts how `tiktoken` tokenizes a tool description—while the canonicalizer strips it away and reports an unchanged hash."

- **Framing Check:** Strictly hypothetical/third-person framing for the opening scenario; first-person ("I") is reserved strictly for verified actions on `JMartynov/mcp-fingerprints` and running our `lab/` scripts and `labrunner` VM.

## 3. Section-by-Section Outline

1. **The Collapse-to-Equal Trap:** Why golden-file unit tests and invariance-only property tests approve overly aggressive normalizers (the `return ""` / over-stripper failure mode).
2. **Splitting the Hash Contract Before Testing It:** How `mcp-fingerprints` Canonicalizer v2 (`2.0.0`) separates `canonical_hash` (structural JSON Schema), `description_hash` (NFC + Markdown-normalized prose *preserving* `STEALTH_UNICODE_RE`), and `skeleton_hash` (NFKC + UTS #39 `_CONFUSABLES` + stealth-stripped)—so security signals are never collapsed into benign equivalence.
3. **Invariant Pair 1 & 2 in Hypothesis:** Designing `test_hypothesis_invariance_json_keys_anyof_required_unicode_markdown` (keys, `required`, `anyOf`, NFD/NFC, whitespace, CommonMark `*a*`/links) alongside `test_hypothesis_distinguishability_stealth_and_homoglyphs` (14 stealth codepoint boundaries + Cyrillic/Greek confusables).
4. **The `tiktoken` Differential Oracle:** Using `cl100k_base` tokenization as an independent oracle (`test_tiktoken_differential_oracle_with_offline_skip`)—if `enc.encode(variant) != enc.encode(base)`, a security-sensitive `description_hash` must also differ; plus handling offline/air-gapped CI caches cleanly without masking real bugs.
5. **Architecture & Trade-offs (`img/oracle-drift-map.png`):** Bounded shrinking budgets (`max_examples=35`), `cl100k_base` vs newer model tokenizers (`o200k_base`), and why differential oracles complement—not replace—semantic prompt-injection scanners.
6. **What to Do on Monday (AppSec & OSS Maintainer Rollout):**
   - **Step 1 (5 mins — Baseline):** Run the standalone Hypothesis + `tiktoken` check against your current normalizer to expose stealth/homoglyph collapse bugs.
   - **Step 2 (30 mins — Lock):** Split structural vs prose vs skeleton digests (or adopt Canonicalizer v2 invariants) and add paired invariance + distinguishability `@given` tests.
   - **Step 3 (Ongoing — CI Gate):** Run the fast property suite on every PR touching schema/text canonicalization, pre-warming `tiktoken` cache in CI or explicitly separating offline skips from regressions.

## 4. Multi-Platform Formatting Pre-Check

- **Substack (Primary Home):** Subtitle `<= 255` chars; NO Markdown pipe tables (convert comparison matrix to crisp bullet blocks or PNG); NO `<a><code>...</code></a>`; tag all fenced code blocks (`python`, `bash`); include 5 `substack_tags` in YAML frontmatter.
- **Medium (Cross-post #1):** Convert via `scripts/publish/render_medium.py`; no pipe tables, no nested lists, no `<25`-char `<li>` traps. Set `canonical_url` pointing to Substack.
- **Dev.to (Cross-post #2):** Title `<= 128` chars; max 4 lowercase alphanumeric tags (`^[a-z0-9]+$`, e.g., `python`, `security`, `testing`, `ai`); set `canonical_url` pointing to Substack.
- **Reddit (`r/cybersecurity` — 1x only):** No inline PNG upload (link GitHub `blob/main/...` image URL); respect `1x/week` cap and `<10%` self-promotion; problem-first framing.
- **Hacker News:** Exact title `Differential fuzzing canonicalizers with Hypothesis and tiktoken` (`64` chars `<= 80`).
- **Social:** LinkedIn `<= 3,000` chars; X `<= 280` chars, max 2 hashtags (`#Fuzzing #AI`).

## 5. GitHub Repositories & Standards to Reference

- **Promoted Repos (`<= 3` mentions total):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities) (footer only if not needed inline).
- **External References / Standards:**
  - Hypothesis property-based testing (`hypothesis.readthedocs.io`)
  - OpenAI `tiktoken` (`github.com/openai/tiktoken`)
  - Unicode Technical Standard #39 (Unicode Security Mechanisms / Confusables) & Unicode TR36
  - CommonMark Specification (emphasis `*`/`_` and reference links)
  - RFC 8785 (JSON Canonicalization Scheme — structural contrast)

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `comparison.md` — Competitive & approach comparison matrix.
- `technical_background.md` — Verified dossier from live `mcp-fingerprints` source and tests.
- `publishing.md` — Target platforms, metadata, checklist, and review log.
- `lab/` — Standalone Hypothesis + `tiktoken` differential oracle lab and `observed_outputs.md`.
- `img/` — `oracle-drift-map.svg` and `oracle-drift-map.png` (plus Stage 2 terminal capture).
- `scenario_report.md` — Created in Stage 2 after `labrunner` VM execution.
