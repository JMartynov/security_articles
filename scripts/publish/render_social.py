#!/usr/bin/env python3
"""Scaffold renderer for LinkedIn & X (Twitter) threads."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import default_out_dir, load_article, validate_frontmatter


def main() -> None:
    parser = argparse.ArgumentParser(description="Render LinkedIn & X post drafts.")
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
    url = str(ctx.meta.get("canonical_url", ctx.base_url))
    hook = ctx.teaser or str(ctx.meta.get("tldr") or ctx.meta.get("title") or "")
    li_tags = " ".join(str(t) for t in (ctx.meta.get("linkedin_hashtags") or []))
    (out_dir / "linkedin_post.txt").write_text(f"{hook}\n\nRead more: {url}\n\n{li_tags}".strip() + "\n", encoding="utf-8")
    x_payload = {"tweets": [f"{hook[:220]}\n\n{url}"], "hashtags": ctx.meta.get("x_hashtags", [])}
    (out_dir / "x_thread.json").write_text(json.dumps(x_payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out_dir / 'linkedin_post.txt'} and {out_dir / 'x_thread.json'}")


if __name__ == "__main__":
    main()
