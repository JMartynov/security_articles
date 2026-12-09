#!/usr/bin/env python3
"""Shared frontmatter, asset URL resolution, and validation helpers for multi-platform publishers."""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

BASE_PAGES_URL = "https://jmartynov.github.io/security_articles"


@dataclass
class ArticleContext:
    article_path: Path
    article_dir: Path
    category: str
    slug_dir: str
    base_url: str
    meta: dict[str, object]
    body: str
    teaser: str


def resolve_article_paths(article_path: str | Path) -> tuple[Path, Path, str, str, str]:
    p = Path(article_path).resolve()
    article_dir = p.parent
    slug_dir = article_dir.name
    category = article_dir.parent.name
    base_url = f"{BASE_PAGES_URL}/{category}/{slug_dir}/"
    return p, article_dir, category, slug_dir, base_url


def _parse_simple_yaml(raw_yaml: str) -> dict[str, object]:
    meta: dict[str, object] = {}
    current_key: str | None = None
    for line in raw_yaml.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        m_list = re.match(r"^\s+-\s+(.*)$", line)
        if m_list and current_key:
            val = m_list.group(1).strip().strip('"').strip("'")
            existing = meta.setdefault(current_key, [])
            if isinstance(existing, list):
                existing.append(val)
            continue
        if ":" in line:
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            current_key = key
            if val.startswith("[") and val.endswith("]"):
                items = [x.strip().strip('"').strip("'") for x in val[1:-1].split(",") if x.strip()]
                meta[key] = items
            elif val:
                meta[key] = val.strip('"').strip("'")
            else:
                meta[key] = []
    return meta


def load_article(article_path: str | Path) -> ArticleContext:
    p, article_dir, category, slug_dir, base_url = resolve_article_paths(article_path)
    raw = p.read_text(encoding="utf-8")
    meta: dict[str, object] = {}
    body = raw
    if raw.startswith("---\n"):
        end_fm = raw.find("\n---\n", 4)
        if end_fm != -1:
            meta = _parse_simple_yaml(raw[4:end_fm])
            body = raw[end_fm + 5 :]

    teaser = ""
    m_teaser = re.search(r"<!--\s*TEASER_START\s*-->(.*?)<!--\s*TEASER_END\s*-->", body, re.DOTALL)
    if m_teaser:
        teaser = m_teaser.group(1).strip()
    body = re.sub(r"<!--\s*TEASER_(START|END)\s*-->\n?", "", body)

    return ArticleContext(
        article_path=p,
        article_dir=article_dir,
        category=category,
        slug_dir=slug_dir,
        base_url=base_url,
        meta=meta,
        body=body.strip(),
        teaser=teaser,
    )


def validate_frontmatter(meta: dict[str, object]) -> list[str]:
    warnings: list[str] = []
    hn_title = str(meta.get("hn_title") or meta.get("title") or "")
    if len(hn_title) > 80:
        warnings.append(f"hn_title exceeds 80 chars ({len(hn_title)})")
    subtitle = str(meta.get("subtitle") or "")
    if len(subtitle) > 255:
        warnings.append(f"subtitle exceeds 255 chars ({len(subtitle)})")
    devto_tags = meta.get("devto_tags") or []
    if isinstance(devto_tags, list):
        if len(devto_tags) > 4:
            warnings.append(f"devto_tags exceeds 4 ({len(devto_tags)})")
        for tag in devto_tags:
            if not re.fullmatch(r"[a-z0-9]+", str(tag)):
                warnings.append(f"devto_tag '{tag}' must be lowercase alphanumeric only")
    x_tags = meta.get("x_hashtags") or []
    if isinstance(x_tags, list) and len(x_tags) > 2:
        warnings.append(f"x_hashtags exceeds 2 ({len(x_tags)})")
    return warnings


def resolve_asset_url(rel_path: str, base_url: str) -> str:
    clean = rel_path.lstrip("./")
    return f"{base_url.rstrip('/')}/{clean}"


def default_out_dir(ctx: ArticleContext, out_dir: str | None) -> Path:
    if out_dir:
        p = Path(out_dir)
    else:
        repo_root = ctx.article_dir.parent.parent
        p = repo_root / "exports" / ctx.category / ctx.slug_dir
    p.mkdir(parents=True, exist_ok=True)
    return p
