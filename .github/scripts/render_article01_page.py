#!/usr/bin/env python3
"""Render Article #01 (01-fingerprinting-shadow-mcp) into a clean static HTML page for GitHub Pages & Medium Import."""
import html
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARTICLE_DIR = ROOT / "mcp-fingerprints" / "01-fingerprinting-shadow-mcp"
ARTICLE_MD = ARTICLE_DIR / "article.md"
OUT_DIR = ROOT / "_site" / "mcp-fingerprints" / "01-fingerprinting-shadow-mcp"
BASE_URL = "https://jmartynov.github.io/security_articles/mcp-fingerprints/01-fingerprinting-shadow-mcp"


def inline_plain(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    return text


def inline_md_to_html(text: str) -> str:
    code_spans: list[str] = []

    def _save_code(m: re.Match) -> str:
        idx = len(code_spans)
        code_spans.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00CODE{idx}\x00"

    text = re.sub(r"`([^`]+)`", _save_code, text)
    links: list[str] = []

    def _save_link(m: re.Match) -> str:
        idx = len(links)
        label = inline_plain(m.group(1))
        url = html.escape(m.group(2), quote=True)
        links.append(f'<a href="{url}">{label}</a>')
        return f"\x00LINK{idx}\x00"

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _save_link, text)
    text = inline_plain(text)
    for idx, link_html in enumerate(links):
        text = text.replace(f"\x00LINK{idx}\x00", link_html)
    for idx, code_html in enumerate(code_spans):
        text = text.replace(f"\x00CODE{idx}\x00", code_html)
    return text


def md_to_html(md_text: str) -> tuple[str, str]:
    lines = md_text.splitlines()
    out: list[str] = []
    title = "Fingerprinting Shadow MCP"
    list_tag: str | None = None
    in_section_2 = False
    in_section_7 = False
    sec2_lines: list[str] = []

    def close_list() -> None:
        nonlocal list_tag
        if list_tag:
            out.append(f"</{list_tag}>")
            list_tag = None

    def flush_sec2() -> None:
        if sec2_lines:
            out.append("<pre><code>" + html.escape("\n".join(sec2_lines)) + "</code></pre>")
            sec2_lines.clear()

    def next_is_nested(idx: int) -> bool:
        if idx + 1 >= len(lines):
            return False
        nxt = lines[idx + 1]
        return bool(re.match(r"^\s{2,}[-*]\s+", nxt) or re.match(r"^\s{2,}\d+\.\s+", nxt))

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            close_list()
            flush_sec2()
            lang = stripped[3:].strip()
            code_lines: list[str] = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(html.escape(lines[i]))
                i += 1
            cls = f' class="language-{html.escape(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>" + "\n".join(code_lines) + "</code></pre>")
            i += 1
            continue

        if not stripped:
            close_list()
            flush_sec2()
            i += 1
            continue

        m_img = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", stripped)
        if m_img:
            close_list()
            flush_sec2()
            alt = html.escape(m_img.group(1), quote=True)
            rel_src = m_img.group(2).strip()
            abs_src = f"{BASE_URL}/{rel_src.lstrip('./')}"
            out.append(
                f'<figure><img src="{html.escape(abs_src, quote=True)}" alt="{alt}">'
                f"<figcaption>{html.escape(m_img.group(1))}</figcaption></figure>"
            )
            i += 1
            continue

        if stripped == "---":
            close_list()
            flush_sec2()
            out.append("<hr>")
            i += 1
            continue

        if stripped.startswith("> "):
            close_list()
            flush_sec2()
            out.append(f"<blockquote>{inline_md_to_html(stripped[2:])}</blockquote>")
            i += 1
            continue

        if stripped.startswith("### "):
            close_list()
            flush_sec2()
            out.append(f"<h3>{inline_md_to_html(stripped[4:])}</h3>")
            i += 1
            continue

        if stripped.startswith("## "):
            close_list()
            flush_sec2()
            heading_text = stripped[3:].strip()
            in_section_2 = heading_text.startswith("2.")
            in_section_7 = heading_text.startswith("7.")
            out.append(f"<h2>{inline_md_to_html(heading_text)}</h2>")
            i += 1
            continue

        if stripped.startswith("# "):
            close_list()
            flush_sec2()
            title = stripped[2:].strip()
            out.append(f"<h1>{inline_md_to_html(title)}</h1>")
            i += 1
            continue

        m_ul = re.match(r"^(\s*)[-*]\s+(.*)$", line)
        if m_ul:
            flush_sec2()
            indent = len(m_ul.group(1))
            text_parts = [m_ul.group(2)]
            while i + 1 < len(lines) and re.match(r"^\s{2,}\S", lines[i + 1]) and not re.match(r"^\s*([-*]|\d+\.|```)", lines[i + 1]):
                i += 1
                text_parts.append(lines[i].strip())
            content = inline_md_to_html(" ".join(text_parts))
            if indent == 0 and next_is_nested(i):
                close_list()
                out.append(f"<p>{content}</p>")
            else:
                if list_tag != "ul":
                    close_list()
                    out.append("<ul>")
                    list_tag = "ul"
                out.append(f"<li>{content}</li>")
            i += 1
            continue

        m_ol = re.match(r"^(\s*)(\d+)\.\s+(.*)$", line)
        if m_ol:
            indent = len(m_ol.group(1))
            num = m_ol.group(2)
            text_parts = [m_ol.group(3)]
            while i + 1 < len(lines) and re.match(r"^\s{2,}\S", lines[i + 1]) and not re.match(r"^\s*([-*]|\d+\.|```)", lines[i + 1]):
                i += 1
                text_parts.append(lines[i].strip())
            raw_joined = " ".join(text_parts)
            content = inline_md_to_html(raw_joined)
            if in_section_2:
                close_list()
                if " — " in raw_joined:
                    head, rest = raw_joined.split(" — ", 1)
                    parts = [p.strip() for p in rest.split("; ")]
                    key_part = next((p for p in parts if p.startswith("**Key:**")), "")
                    path_parts = [p for p in parts if not p.startswith("**Key:**")]
                    key_clean = key_part.replace("**Key:**", "").strip()
                    header_html = f"<p><strong>{num}. {inline_md_to_html(head.strip('*'))}</strong>"
                    if key_clean:
                        header_html += f" — Schema key: {inline_md_to_html(key_clean)}"
                    header_html += "</p>"
                    out.append(header_html)
                    out.append("<ul>")
                    for part in path_parts:
                        part_fixed = part.replace("**All OS:**", "**macOS / Linux / Windows config path:**")
                        out.append(f"<li>{inline_md_to_html(part_fixed)}</li>")
                    out.append("</ul>")
                else:
                    out.append(f"<p>{num}. {content}</p>")
            elif in_section_7:
                close_list()
                out.append(f"<p>{content}</p>")
            elif indent == 0 and next_is_nested(i):
                close_list()
                out.append(f"<p>{num}. {content}</p>")
            else:
                if list_tag != "ol":
                    close_list()
                    out.append("<ol>")
                    list_tag = "ol"
                out.append(f"<li>{content}</li>")
            i += 1
            continue

        close_list()
        flush_sec2()
        para = [stripped]
        while (
            i + 1 < len(lines)
            and lines[i + 1].strip()
            and not lines[i + 1].strip().startswith(("#", "> ", "---", "```", "!["))
            and not re.match(r"^\s*[-*]\s+", lines[i + 1])
            and not re.match(r"^\s*\d+\.\s+", lines[i + 1])
        ):
            i += 1
            para.append(lines[i].strip())
        out.append(f"<p>{inline_md_to_html(' '.join(para))}</p>")
        i += 1

    close_list()
    flush_sec2()
    return title, "".join(out)


def main() -> None:
    raw = ARTICLE_MD.read_text(encoding="utf-8")
    if raw.startswith("---\n"):
        end_fm = raw.find("\n---\n", 4)
        if end_fm != -1:
            raw = raw[end_fm + 5 :]

    title, body_html = md_to_html(raw)
    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copytree(ARTICLE_DIR / "img", OUT_DIR / "img")

    page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="author" content="Ivan Martynov">
  <meta name="description" content="Map where 15 AI clients store MCP configs across macOS, Linux, and Windows, and build a safe read-only fleet inventory without launching untrusted servers.">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:type" content="article">
  <meta property="og:url" content="{BASE_URL}/">
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; line-height: 1.65; color: #1f2328; max-width: 740px; margin: 2.5rem auto; padding: 0 1.25rem; }}
    h1 {{ font-size: 2rem; line-height: 1.25; margin-bottom: 1rem; }}
    h2 {{ margin-top: 2rem; border-bottom: 1px solid #eaecef; padding-bottom: 0.3rem; }}
    pre {{ background: #f6f8fa; padding: 1rem; border-radius: 6px; overflow-x: auto; }}
    code {{ font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.9em; }}
    blockquote {{ border-left: 4px solid #d0d7de; margin: 1rem 0; padding: 0.25rem 1rem; color: #57606a; }}
    figure {{ margin: 1.5rem 0; text-align: center; }}
    figure img {{ max-width: 100%; height: auto; border-radius: 6px; border: 1px solid #d0d7de; }}
    figcaption {{ font-size: 0.875rem; color: #57606a; margin-top: 0.5rem; }}
    hr {{ border: 0; border-top: 1px solid #d0d7de; margin: 2rem 0; }}
  </style>
</head>
<body>
  <article>
{body_html}
  </article>
</body>
</html>
"""
    (OUT_DIR / "index.html").write_text(page_html, encoding="utf-8")
    print(f"Rendered {OUT_DIR / 'index.html'}")


if __name__ == "__main__":
    main()
