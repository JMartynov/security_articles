#!/usr/bin/env python3
"""Scaffold renderer for Dev.to (GFM Markdown + API draft payload)."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import default_out_dir, load_article, resolve_asset_url, validate_frontmatter


def main() -> None:
    parser = argparse.ArgumentParser(description="Render article.md for Dev.to.")
    parser.add_argument("--article", required=True, help="Path to <category>/<NN-slug>/article.md")
    parser.add_argument("--out-dir", help="Optional output directory")
    parser.add_argument("--check-only", action="store_true", help="Validate frontmatter without writing files")
    args = parser.parse_args()

    ctx = load_article(args.article)
    for w in validate_frontmatter(ctx.meta):
        print(f"[WARN] {w}")
    if args.check_only:
        return

    body = re.sub(
        r"!\[([^\]]*)\]\(([^)]+)\)",
        lambda m: f"![{m.group(1)}]({resolve_asset_url(m.group(2), ctx.base_url)})"
        if not m.group(2).startswith(("http://", "https://"))
        else m.group(0),
        ctx.body,
    )
    out_dir = default_out_dir(ctx, args.out_dir)
    payload = {
        "article": {
            "title": ctx.meta.get("title", ""),
            "published": False,
            "canonical_url": ctx.meta.get("canonical_url", ctx.base_url),
            "tags": ctx.meta.get("devto_tags", []),
            "body_markdown": body,
        }
    }
    (out_dir / "devto.md").write_text(body + "\n", encoding="utf-8")
    (out_dir / "devto_payload.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out_dir / 'devto.md'} and {out_dir / 'devto_payload.json'}")


if __name__ == "__main__":
    main()
