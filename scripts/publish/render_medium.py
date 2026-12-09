#!/usr/bin/env python3
"""Scaffold renderer for Medium (p/import-safe HTML + manifest)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import default_out_dir, load_article, validate_frontmatter


def main() -> None:
    parser = argparse.ArgumentParser(description="Render article.md for Medium p/import.")
    parser.add_argument("--article", required=True, help="Path to <category>/<NN-slug>/article.md")
    parser.add_argument("--out-dir", help="Optional output directory")
    parser.add_argument("--check-only", action="store_true", help="Validate frontmatter without writing files")
    args = parser.parse_args()

    ctx = load_article(args.article)
    warnings = validate_frontmatter(ctx.meta)
    for w in warnings:
        print(f"[WARN] {w}")
    if args.check_only:
        return

    out_dir = default_out_dir(ctx, args.out_dir)
    manifest = {
        "platform": "medium",
        "title": ctx.meta.get("title", ""),
        "canonical_url": ctx.meta.get("canonical_url", ctx.base_url),
        "import_url": ctx.base_url,
        "status": "placeholder_scaffold",
    }
    (out_dir / "medium_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out_dir / 'medium_manifest.json'}")


if __name__ == "__main__":
    main()
