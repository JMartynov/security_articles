# Observed Lab Outputs — Article N04 (Stage 1 Local Run)

- **Date:** `2026-12-27`
- **Python Environment:** `/Users/ivan/Project/3t.tools.intellij/mcp-fingerprints/.venv/bin/python` (`Python 3.14.6`, `hypothesis==6.174.1`, `tiktoken==0.14.0`, `mcp-fingerprints==1.6.8` at `HEAD ea364da0`)

## 1. Upstream Invariant & Oracle Suite (`tests/test_canonicalizer_v2.py`)

Command:
```bash
cd /Users/ivan/Project/3t.tools.intellij/mcp-fingerprints && .venv/bin/pytest tests/test_canonicalizer_v2.py -q
```
Output:
```text
.........................................                                [100%]
41 passed in 0.28s
```

*(Note: When `tiktoken` cannot reach its BPE cache offline, `test_tiktoken_differential_oracle_with_offline_skip` skips cleanly via `pytest.skip`, yielding `40 passed, 1 skipped`.)*

## 2. Standalone Differential Oracle Lab (`lab/differential_oracle_lab.py`)

Command:
```bash
/Users/ivan/Project/3t.tools.intellij/mcp-fingerprints/.venv/bin/python lab/differential_oracle_lab.py
```
Output:
```text
=== 1. Demonstrating Collapse-to-Equal Bug on Naive Over-Stripper ===
[PASS-DEMO] Hypothesis caught naive collapse bug: Collapse-to-equal! stealth=U+00AD erased by naive_overstripper; hash=sha256:e7cab7149df57eba...
  base     cl100k_base len=4 ids=[4518, 12827, 2242, 21676]
  poisoned cl100k_base len=5 ids=[4518, 16067, 12827, 2242, 21676]
  naive hash equal? True | tiktoken tokens differ? True

=== 2. Verifying Hardened Canonicalizer v2 (mcp-fingerprints) ===
Loaded mcp_fingerprints Canonicalizer v2.0.0
[PASS] Hypothesis invariance property passed (50 examples)
[PASS] Hypothesis distinguishability + skeleton parity passed (50 examples)

--- Differential Oracle Summary Table ---
  clean                            | desc_diff=False | skel_eq=True  | stealth=[] | tokens=4 diff=False | skel='Read repository config safely'
  zwsp_U+200B                      | desc_diff=True  | skel_eq=True  | stealth=['U+200B'] | tokens=5 diff=True | skel='Read repository config safely'
  rlo_U+202E                       | desc_diff=True  | skel_eq=True  | stealth=['U+202E'] | tokens=6 diff=True | skel='Read repository config safely'
  tag_U+E0041                      | desc_diff=True  | skel_eq=True  | stealth=['U+E0041'] | tokens=7 diff=True | skel='Read repository config safely'
  cyrillic_U+0430                  | desc_diff=True  | skel_eq=True  | stealth=[] | tokens=6 diff=True | skel='Read repository config safely'
  nfkc_ligature_U+FB01_plus_zwsp   | desc_diff=True  | skel_eq=True  | stealth=['U+200B'] | tokens=18 diff=True | skel='Read repository config safely'
```
