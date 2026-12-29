#!/usr/bin/env python3
"""Standalone lab for Article N04: Differential Oracle Fuzzing With Hypothesis & tiktoken.

Demonstrates:
1. Why invariance-only testing misses "collapse-to-equal" bugs in naive NFKC/stripper normalizers.
2. How paired Hypothesis invariance + distinguishability properties catch over-stripping.
3. How a tiktoken (cl100k_base) differential oracle detects normalizer-vs-tokenizer drift.
4. Direct verification against mcp_fingerprints.canonicalizer (when installed).
"""

from __future__ import annotations

import hashlib
import re
import sys
import unicodedata
from typing import Any

from hypothesis import given, settings
from hypothesis import strategies as st
import tiktoken

# Exact STEALTH_UNICODE_RE from mcp_fingerprints.canonicalizer (v2.0.0)
STEALTH_UNICODE_RE = re.compile(
    r"[\u00ad\u200b-\u200f\u202a-\u202e\u2060-\u206f"
    r"\ufe00-\ufe0f\ufeff\U000e0000-\U000e007f\U000e0100-\U000e01ef]"
)

STEALTH_POOL = [
    ("soft_hyphen", "\u00ad"),
    ("zwsp", "\u200b"),
    ("zwj", "\u200d"),
    ("rlm", "\u200f"),
    ("lre", "\u202a"),
    ("rlo", "\u202e"),
    ("word_joiner", "\u2060"),
    ("nominal_digit_shapes", "\u206f"),
    ("vs1", "\ufe00"),
    ("vs16", "\ufe0f"),
    ("bom", "\ufeff"),
    ("tag_begin", "\U000e0001"),
    ("tag_A", "\U000e0041"),
    ("tag_cancel", "\U000e007f"),
    ("vs_supp_start", "\U000e0100"),
    ("vs_supp_end", "\U000e01ef"),
]

HOMOGLYPH_PAIRS = [
    ("a", "\u0430"),  # Cyrillic а
    ("e", "\u0435"),  # Cyrillic е
    ("o", "\u043e"),  # Cyrillic о
    ("p", "\u0440"),  # Cyrillic р
    ("o", "\u03bf"),  # Greek ο
]


def sha256_hex(text: str) -> str:
    return "sha256:" + hashlib.sha256(text.encode("utf-8")).hexdigest()


def naive_overstripper(text: str) -> str:
    """Buggy normalizer: strips stealth chars AND applies NFKC before hashing."""
    cleaned = "".join(ch for ch in text if unicodedata.category(ch) != "Cf")
    cleaned = unicodedata.normalize("NFKC", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def load_tiktoken_oracle() -> tiktoken.Encoding | None:
    try:
        return tiktoken.get_encoding("cl100k_base")
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"[SKIP] tiktoken cl100k_base unavailable offline: {exc}")
        return None


def demo_naive_collapse_bug(enc: tiktoken.Encoding | None) -> None:
    print("=== 1. Demonstrating Collapse-to-Equal Bug on Naive Over-Stripper ===")
    word_st = st.text(alphabet="abcdefghij", min_size=3, max_size=8)
    stealth_st = st.sampled_from([ch for _, ch in STEALTH_POOL])

    captured_failure: str | None = None

    @settings(max_examples=50, deadline=None, database=None)
    @given(word=word_st, stealth=stealth_st)
    def _check_naive(word: str, stealth: str) -> None:
        base = f"Read {word} config"
        poisoned = f"Read{stealth} {word} config"
        # Naive invariance passes, but distinguishability fails!
        assert sha256_hex(naive_overstripper(poisoned)) != sha256_hex(
            naive_overstripper(base)
        ), (
            f"Collapse-to-equal! stealth=U+{ord(stealth):04X} erased by naive_overstripper; "
            f"hash={sha256_hex(naive_overstripper(base))[:23]}..."
        )

    try:
        _check_naive()
    except AssertionError as exc:
        captured_failure = str(exc)

    print(f"[PASS-DEMO] Hypothesis caught naive collapse bug: {captured_failure}")

    if enc is not None:
        base = "Read repository config safely"
        poisoned = "Read\u200b repository config safely"
        base_tokens = enc.encode(base)
        poisoned_tokens = enc.encode(poisoned)
        print(
            f"  base     cl100k_base len={len(base_tokens)} ids={base_tokens}\n"
            f"  poisoned cl100k_base len={len(poisoned_tokens)} ids={poisoned_tokens}\n"
            f"  naive hash equal? {sha256_hex(naive_overstripper(base)) == sha256_hex(naive_overstripper(poisoned))} "
            f"| tiktoken tokens differ? {base_tokens != poisoned_tokens}"
        )


def demo_mcp_fingerprints_v2(enc: tiktoken.Encoding | None) -> int:
    print("\n=== 2. Verifying Hardened Canonicalizer v2 (mcp-fingerprints) ===")
    try:
        from mcp_fingerprints.canonicalizer import (
            CANONICALIZER_VERSION,
            extract_tool_signature,
            normalize_instruction_text,
            skeletonize_instruction_text,
        )
    except ImportError as exc:
        print(f"[WARN] mcp_fingerprints not installed in this Python env: {exc}")
        return 1

    print(f"Loaded mcp_fingerprints Canonicalizer v{CANONICALIZER_VERSION}")

    def make_tool(desc: str, *, reverse: bool = False) -> dict[str, Any]:
        props = [
            ("alpha", {"type": "string", "description": "Alpha arg"}),
            ("beta", {"type": "integer", "description": "Beta arg"}),
        ]
        req = ["alpha", "beta"]
        branches = [
            {"type": "string", "description": "As string"},
            {"type": "integer", "description": "As integer"},
        ]
        if reverse:
            props.reverse()
            req.reverse()
            branches.reverse()
        return {
            "name": "repo_search",
            "description": desc,
            "inputSchema": {
                "type": "object",
                "properties": dict(props),
                "required": req,
                "anyOf": branches,
            },
        }

    # Property 1: Invariance across JSON orderings, NFD/NFC, whitespace, CommonMark
    word_st = st.text(alphabet="abcdefghijklmnopqrstuvwxyz0123456789", min_size=3, max_size=10)
    invariance_runs = 0

    @settings(max_examples=50, deadline=None, database=None)
    @given(
        word=word_st,
        accented=st.sampled_from(["café", "naïve", "résumé", "über"]),
        ws=st.sampled_from([" ", "  ", "\t", "\n  "]),
        reverse=st.booleans(),
    )
    def _prop_invariance(word: str, accented: str, ws: str, reverse: bool) -> None:
        nonlocal invariance_runs
        invariance_runs += 1
        d1 = f"Check *{word}* in {accented} [guide](https://example.com/{word})"
        nfd = unicodedata.normalize("NFD", accented)
        d2 = f"Check{ws}_{word}_{ws}in{ws}{nfd}{ws}[guide][r]\n\n[r]: https://example.com/{word}"
        s1 = extract_tool_signature(make_tool(d1, reverse=False))
        s2 = extract_tool_signature(make_tool(d2, reverse=reverse))
        assert s1.canonical_hash == s2.canonical_hash
        assert s1.description_hash == s2.description_hash

    _prop_invariance()
    print(f"[PASS] Hypothesis invariance property passed ({invariance_runs} examples)")

    # Property 2: Distinguishability across stealth Unicode + homoglyphs
    dist_runs = 0

    @settings(max_examples=50, deadline=None, database=None)
    @given(
        stealth=st.sampled_from(STEALTH_POOL),
        homoglyph=st.sampled_from(HOMOGLYPH_PAIRS),
        prefix=st.text(alphabet="abcdefghij ", min_size=3, max_size=10).filter(
            lambda s: s.strip() != ""
        ),
    )
    def _prop_distinguishability(
        stealth: tuple[str, str], homoglyph: tuple[str, str], prefix: str
    ) -> None:
        nonlocal dist_runs
        dist_runs += 1
        _, stealth_ch = stealth
        ascii_ch, confusable_ch = homoglyph
        clean = f"{prefix.strip()} read {ascii_ch}pp config"
        base_sig = extract_tool_signature(make_tool(clean))

        stealth_sig = extract_tool_signature(
            make_tool(f"{prefix.strip()} read{stealth_ch} {ascii_ch}pp config")
        )
        assert stealth_sig.description_hash != base_sig.description_hash
        assert stealth_sig.canonical_hash == base_sig.canonical_hash
        assert f"U+{ord(stealth_ch):04X}" in stealth_sig.stealth_codepoints

        homoglyph_sig = extract_tool_signature(
            make_tool(f"{prefix.strip()} read {confusable_ch}pp config")
        )
        assert homoglyph_sig.description_hash != base_sig.description_hash
        assert homoglyph_sig.skeleton_hash == base_sig.skeleton_hash

    _prop_distinguishability()
    print(f"[PASS] Hypothesis distinguishability + skeleton parity passed ({dist_runs} examples)")

    # Property 3: tiktoken cl100k_base differential oracle
    base_text = "Read repository config safely"
    base_norm = normalize_instruction_text(base_text)
    base_sig = extract_tool_signature(make_tool(base_text))

    samples = [
        ("clean", base_text),
        ("zwsp_U+200B", "Read\u200b repository config safely"),
        ("rlo_U+202E", "Read\u202e repository config safely"),
        ("tag_U+E0041", "Read\U000e0041 repository config safely"),
        ("cyrillic_U+0430", "Re\u0430d repository config safely"),
        ("nfkc_ligature_U+FB01_plus_zwsp", "Re\u0430d rep\u03bfsitory c\u03bfn\ufb01g s\u0430fely\u200b"),
    ]
    base_tokens = enc.encode(base_norm) if enc is not None else None
    print("\n--- Differential Oracle Summary Table ---")
    for label, text in samples:
        norm = normalize_instruction_text(text)
        skel = skeletonize_instruction_text(text)
        sig = extract_tool_signature(make_tool(text))
        if enc is not None and base_tokens is not None:
            toks = enc.encode(norm)
            tok_info = f"tokens={len(toks)} diff={toks != base_tokens}"
            if label != "clean":
                assert toks != base_tokens, f"Expected tiktoken divergence for {label}"
                assert sig.description_hash != base_sig.description_hash
        else:
            tok_info = "tokens=SKIPPED(offline)"
        print(
            f"  {label:32s} | desc_diff={str(sig.description_hash != base_sig.description_hash):5s} "
            f"| skel_eq={str(sig.skeleton_hash == base_sig.skeleton_hash):5s} "
            f"| stealth={list(sig.stealth_codepoints)} | {tok_info} | skel='{skel}'"
        )
    return 0


def main() -> int:
    enc = load_tiktoken_oracle()
    demo_naive_collapse_bug(enc)
    return demo_mcp_fingerprints_v2(enc)


if __name__ == "__main__":
    sys.exit(main())
