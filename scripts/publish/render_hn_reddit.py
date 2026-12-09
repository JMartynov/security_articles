#!/usr/bin/env python3
"""Scaffold renderer for Hacker News & Reddit (r/netsec, r/cybersecurity)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import default_out_dir, load_article, validate_frontmatter


def main() -> None:
    parser = argparse.ArgumentParser(description="Render HN & Reddit submission drafts.")
    parser.add_argument("--article", required=True, help="Path to <category>/<NN-slug>/article.md")
    parser.add_argument("--out-dir", help="Optional output directory")
    parser.add_argument("--check-only", action="store_true", help="Validate frontmatter without writing files")
    args = parser.parse_args()

    ctx = load_article(args.article)
    for w in validate_frontmatter(ctx.meta):
        print(f"[WARN] {w}")
    if args.check_only:
        return

    out_dir = default_out_dir(ctx, args.out_dir)
    hn_title = str(ctx.meta.get("hn_title") or ctx.meta.get("title") or "")
    hn_payload = {
        "title": hn_title[:80],
        "url": ctx.meta.get("canonical_url", ctx.base_url),
        "comment_draft": ctx.teaser or str(ctx.meta.get("tldr") or ""),
    }
    (out_dir / "hn_submission.json").write_text(json.dumps(hn_payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out_dir / 'hn_submission.json'}")


if __name__ == "__main__":
    main()
