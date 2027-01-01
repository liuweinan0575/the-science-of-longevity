# -*- coding: utf-8 -*-
"""Build the static book pages under website/read/ from content/zh-CN.

Usage:
    python scripts/build_site.py

Requires: markdown-it-py  (pip install markdown-it-py)
The output is plain static HTML that can be served by GitHub Pages.
"""
from pathlib import Path
import html
import json
import os
import re
import shutil

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "zh-CN"
SITE = ROOT / "website"
READ = SITE / "read"
KNOWLEDGE_PATH = SITE / "data" / "knowledge.json"


def load_knowledge():
    if KNOWLEDGE_PATH.exists():
        return json.loads(KNOWLEDGE_PATH.read_text(encoding="utf-8"))
    return {"concepts": [], "categories": []}


KNOWLEDGE = load_knowledge()
CONCEPTS = KNOWLEDGE.get("concepts", [])
CATEGORY_COLORS = {c["id"]: c.get("color", "#2f7d5b") for c in KNOWLEDGE.get("categories", [])}
NAME_TO_CONCEPT = {c["name"]: c["id"] for c in CONCEPTS}

PART_TITLES = {
    "part1-aging-mechanisms": ("第一篇", "衰老的机制：身体是如何一点点变老的"),
    "part2-anti-aging-approaches": ("第二篇", "抗衰老的常见思路：哪些有证据，哪些是传说"),
    "part3-how-to-live-longer": ("第三篇", "如何长寿：有证据支持的长寿之道"),
    "part4-age-specific-strategies": ("第四篇", "不同年龄层的抗衰与长寿策略"),
    "part5-wealth-and-longevity": ("第五篇", "富人与普通人：抗衰老的阶层差异"),
    "part6-blue-zones": ("第六篇", "全球长寿村：他们为什么活得久"),
}

REPO_URL = "https://github.com/liuweinan0575/the-science-of-longevity"

md = MarkdownIt("commonmark").enable("table")


def rel_link(from_file: Path, to_file: Path) -> str:
    return os.path.relpath(str(to_file), str(from_file.parent)).replace("\\", "/")


def collect_files():
    files = []
    preface = CONTENT / "00-preface.md"
    if preface.exists():
        files.append(preface)
    intro = CONTENT / "00-introduction.md"
    if intro.exists():
        files.append(intro)
    for part in sorted(CONTENT.glob("part*-*")):
        files.extend(sorted(part.glob("[0-9][0-9]-*.md")))
    conclusion = CONTENT / "90-conclusion.md"
    if conclusion.exists():
        files.append(conclusion)
    ap = CONTENT / "appendices"
    if ap.exists():
        files.extend(sorted(ap.glob("[A-Z]-*.md")))
    return files


def h1_of(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return "未命名"


def out_path_for(src: Path) -> Path:
    rel = src.relative_to(CONTENT)
    if rel.as_posix() == "00-preface.md":
        return READ / "00-preface.html"
    if rel.as_posix() == "00-introduction.md":
        return READ / "00-introduction.html"
    if rel.as_posix() == "90-conclusion.md":
        return READ / "90-conclusion.html"
    if rel.parts[0] in PART_TITLES:
        return READ / rel.parts[0] / (rel.stem + ".html")
    if rel.parts[0] == "appendices":
        return READ / "appendices" / (rel.stem + ".html")
    return READ / (rel.stem + ".html")


def short_label(title: str) -> str:
    m = re.match(r"^(第\s*\d+\s*章)\s*(.*)$", title)
    if m:
        head = m.group(2).split("：")[0]
        return f"{m.group(1).strip()} {head}"
    return title


def add_glossary_ids(rendered: str) -> str:
    def repl(m):
        inner = m.group(1)
        text = re.sub(r"<[^>]+>", "", inner)
        name = text.split("（")[0].strip()
        cid = NAME_TO_CONCEPT.get(name)
        if cid:
            return f'<h3 id="term-{cid}">{inner}</h3>'
        return m.group(0)
    return re.sub(r"<h3>(.*?)</h3>", repl, rendered)


def render_markdown(text: str, page: Path = None) -> str:
    rendered = md.render(text)
    rendered = rendered.replace("<table>", '<div class="table-wrap"><table>')
    rendered = rendered.replace("</table>", "</table></div>")
    rendered = add_glossary_ids(rendered)

    def figure_repl(m):
        src, alt = m.group(1), m.group(2)
        rel = src.split("assets/images/", 1)[-1]
        if page is not None:
            img_path = rel_link(page, SITE / "assets" / "images" / rel)
        else:
            img_path = src
        return (f'<figure class="book-figure"><img src="{img_path}" alt="{alt}" loading="lazy">'
                f'<figcaption>{alt}</figcaption></figure>')

    rendered = re.sub(r'<p><img src="(assets/images/[^"]+)" alt="([^"]*)"\s*/?></p>', figure_repl, rendered)
    rendered = re.sub(r'<img src="(assets/images/[^"]+)" alt="([^"]*)"\s*/?>', figure_repl, rendered)
    return rendered


def copy_images():
    src_dir = ROOT / "assets" / "images"
    dst_dir = SITE / "assets" / "images"
    if not src_dir.exists():
        return
    dst_dir.mkdir(parents=True, exist_ok=True)
    for f in src_dir.rglob("*"):
        if f.is_file() and f.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
            rel = f.relative_to(src_dir)
            out = dst_dir / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, out)


def copy_downloads():
    """Copy built PDF/EPUB into website/download and return available labels."""
    dst_dir = SITE / "download"
    dst_dir.mkdir(parents=True, exist_ok=True)
    items = [
        ("pdf", ROOT / "build" / "pdf" / "zh-CN" / "The-Science-of-Longevity-zh-CN.pdf",
         "The-Science-of-Longevity-zh-CN.pdf", "PDF"),
        ("epub", ROOT / "build" / "epub" / "The-Science-of-Longevity-zh-CN.epub",
         "The-Science-of-Longevity-zh-CN.epub", "EPUB"),
    ]
    found = []
    for key, src, name, label in items:
        # build_pdf.py writes "...-new.pdf" when the main PDF is locked by a viewer
        alt = src.with_name(src.stem + "-new" + src.suffix)
        if alt.exists() and (not src.exists() or alt.stat().st_mtime > src.stat().st_mtime):
            src = alt
        if src.exists():
            shutil.copy2(src, dst_dir / name)
            found.append((key, dst_dir / name, label))
    return found


def build_items():
    items = []
    for f in collect_files():
        text = f.read_text(encoding="utf-8")
        rel = f.relative_to(CONTENT)
        items.append({
            "src": f,
            "rel": rel,
            "title": h1_of(text),
            "label": short_label(h1_of(text)),
            "out": out_path_for(f),
            "part": rel.parts[0] if rel.parts[0] in PART_TITLES else None,
            "category": ("part" if rel.parts[0] in PART_TITLES
                         else "preface" if rel.as_posix() == "00-preface.md"
                         else "intro" if rel.as_posix() == "00-introduction.md"
                         else "conclusion" if rel.as_posix() == "90-conclusion.md"
                         else "appendix"),
            "text": text,
        })
    return items


def page_shell(title: str, page: Path, body: str, active: str = "") -> str:
    css = rel_link(page, SITE / "assets" / "style.css")
    home = rel_link(page, SITE / "index.html")
    mapp = rel_link(page, SITE / "map.html")
    knowledge = rel_link(page, SITE / "knowledge.html")
    bluezones = rel_link(page, SITE / "bluezones.html")
    life = rel_link(page, SITE / "life.html")
    plan = rel_link(page, SITE / "plan.html")
    search = rel_link(page, SITE / "search.html")
    book = rel_link(page, READ / "index.html")
    mp = rel_link(page, SITE / "masterpiece" / "index.html")
    def nav_cls(key):
        return ' class="active"' if active == key else ""
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} — 长寿的科学</title>
  <link rel="stylesheet" href="{css}">
</head>
<body class="book-page">
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="{home}" aria-label="长寿的科学 首页">
        <span class="brand-mark" aria-hidden="true">寿</span>
        <span class="brand-text">
          <strong>长寿的科学</strong>
          <small>The Science of Longevity</small>
        </span>
      </a>
      <nav class="nav" aria-label="主导航">
        <a href="{home}">首页</a>
        <a href="{book}"{nav_cls("read")}>Handbook</a>
        <a href="{mp}">Masterpiece</a>
        <a href="{bluezones}">长寿地图</a>
        <a href="{life}">一生</a>
        <a href="{mapp}">自律一周</a>
        <a href="{knowledge}">知识图谱</a>
        <a href="{search}">搜索</a>
        <a href="{plan}">写作计划</a>
        <a href="{home}#support">支持</a>
        <a href="{REPO_URL}" target="_blank" rel="noopener">GitHub</a>
      </nav>
    </div>
  </header>

{body}

  <footer class="site-footer">
    <div class="container footer-inner">
      <p>长寿的科学：从衰老机制到抗衰实践 · Handbook v0.2</p>
      <p class="muted">本书为科普读物，不构成医疗建议。 · <a href="{home}#support">支持这本书</a></p>
    </div>
  </footer>
</body>
</html>
"""


def build_sidebar(items, current_out: Path) -> str:
    out = ['<nav class="book-toc" aria-label="全书目录">']
    out.append(f'<a class="toc-home" href="{rel_link(current_out, READ / "index.html")}">全书目录</a>')
    for cat in ("preface", "intro"):
        for it in items:
            if it["category"] == cat:
                cls = "toc-item" + (" active" if it["out"] == current_out else "")
                out.append(f'<a class="{cls}" href="{rel_link(current_out, it["out"])}">{html.escape(it["label"])}</a>')
                break
    for part_id, (num, ptitle) in PART_TITLES.items():
        out.append(f'<div class="part-label" title="{html.escape(ptitle)}">{html.escape(num)} · {html.escape(ptitle.split("：")[0])}</div>')
        out.append("<ul>")
        for it in items:
            if it["part"] == part_id:
                cls = "active" if it["out"] == current_out else ""
                aria = ' aria-current="page"' if cls else ""
                out.append(f'<li><a class="{cls}" href="{rel_link(current_out, it["out"])}" title="{html.escape(it["title"])}"{aria}>{html.escape(it["label"])}</a></li>')
        out.append("</ul>")
    for it in items:
        if it["category"] == "conclusion":
            cls = "toc-item" + (" active" if it["out"] == current_out else "")
            out.append(f'<a class="{cls}" href="{rel_link(current_out, it["out"])}">{html.escape(it["label"])}</a>')
            break
    out.append('<div class="part-label">附录</div><ul>')
    for it in items:
        if it["category"] == "appendix":
            cls = "active" if it["out"] == current_out else ""
            out.append(f'<li><a class="{cls}" href="{rel_link(current_out, it["out"])}" title="{html.escape(it["title"])}">{html.escape(it["label"])}</a></li>')
    out.append("</ul>")
    out.append("</nav>")
    return "\n".join(out)


def build_chapter_page(items, idx: int) -> Path:
    it = items[idx]
    page = it["out"]
    body_html = render_markdown(it["text"], page)
    if it["category"] == "part":
        m = re.match(r"^(\d+)-", it["src"].stem)
        if m:
            ch = int(m.group(1))
            related = [c for c in CONCEPTS if ch in c.get("chapters", [])]
            if related:
                kpath = rel_link(page, SITE / "knowledge.html")
                chips = []
                for c in related:
                    color = CATEGORY_COLORS.get(c["category"], "#2f7d5b")
                    chips.append(
                        f'<a class="concept-chip" href="{kpath}#{c["id"]}" title="{html.escape(c["en"])}" '
                        f'style="--chip-color:{color}"><span class="dot"></span>{html.escape(c["name"])}</a>'
                    )
                concept_box = (
                    '<div class="concept-box">'
                    '<div class="concept-box-head"><span>本章难点概念</span>'
                    f'<a href="{kpath}">打开知识图谱 →</a></div>'
                    '<div class="concept-box-chips">' + "".join(chips) + '</div>'
                    '<p class="concept-box-hint">点击概念查看解释、相关概念及按年份排列的研究论文；完整词条见附录 F《难懂概念与术语解释》。</p>'
                    '</div>'
                )
                body_html = body_html.replace("</h1>", "</h1>\n" + concept_box, 1)
    sidebar = build_sidebar(items, page)
    prev_it = items[idx - 1] if idx > 0 else None
    next_it = items[idx + 1] if idx < len(items) - 1 else None
    prev_html = ""
    next_html = ""
    if prev_it:
        prev_html = f'<a class="prev" href="{rel_link(page, prev_it["out"])}"><span>← 上一篇</span><strong>{html.escape(prev_it["label"])}</strong></a>'
    if next_it:
        next_html = f'<a class="next" href="{rel_link(page, next_it["out"])}"><span>下一篇 →</span><strong>{html.escape(next_it["label"])}</strong></a>'

    body = f"""  <main class="container book-shell">
    <aside class="book-sidebar" aria-label="章节目录">
{sidebar}
    </aside>
    <div class="book-content">
      <details class="book-mobile-toc">
        <summary>章节目录</summary>
{sidebar}
      </details>
      <article class="prose">
{body_html}
      </article>
      <nav class="chapter-nav" aria-label="章节翻页">
        {prev_html}
        {next_html}
      </nav>
    </div>
  </main>
  <script>
    document.querySelectorAll('.book-sidebar').forEach(function (sb) {{
      var a = sb.querySelector('a.active');
      if (a) sb.scrollTop = Math.max(0, a.offsetTop - sb.clientHeight / 2);
    }});
  </script>"""
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(page_shell(it["title"], page, body, active="read"), encoding="utf-8")
    return page


def build_toc_page(items) -> Path:
    page = READ / "index.html"
    intro = next(it for it in items if it["category"] == "intro")
    preface = next((it for it in items if it["category"] == "preface"), None)

    def part_block(part_id):
        num, ptitle = PART_TITLES[part_id]
        links = []
        for it in items:
            if it["part"] == part_id:
                m = re.match(r"^(\d+)-", it["src"].stem)
                num_txt = m.group(1) if m else ""
                links.append(
                    f'<a href="{rel_link(page, it["out"])}"><span class="toc-num">{num_txt}</span>{html.escape(it["title"])}</a>'
                )
        return f"""
      <section class="toc-block">
        <h2><span>{html.escape(num)}</span>{html.escape(ptitle)}</h2>
        <div class="toc-chapters">
          {''.join(links)}
        </div>
      </section>"""

    parts_html = "".join(part_block(p) for p in PART_TITLES)
    appendix_links = "".join(
        f'<a href="{rel_link(page, it["out"])}">{html.escape(it["title"])}</a>'
        for it in items if it["category"] == "appendix"
    )
    conclusion = next(it for it in items if it["category"] == "conclusion")

    download_links = []
    for key, path, label in copy_downloads():
        note = "（257 页）" if key == "pdf" else "（适合手机与电子阅读器）"
        download_links.append(f'<a class="btn ghost" href="{rel_link(page, path)}">{label}{note}</a>')
    download_block = ""
    if download_links:
        download_block = f"""    <section class="toc-block download-block">
      <h2>下载电子书</h2>
      <p class="download-note">离线阅读可选择 PDF 或 EPUB；两种格式均随 Handbook 版本更新。</p>
      <div class="hero-actions">
        {''.join(download_links)}
      </div>
    </section>
"""

    preface_block = ""
    if preface:
        preface_block = f"""    <section class="toc-block toc-intro">
      <h2>序</h2>
      <div class="toc-chapters">
        <a href="{rel_link(page, preface['out'])}">{html.escape(preface['title'])}</a>
      </div>
    </section>
"""

    body = f"""  <main class="container read-home">
    <section class="read-hero">
      <p class="eyebrow">Read the book</p>
      <h1>长寿的科学</h1>
      <p class="subtitle">从衰老机制到抗衰实践</p>
      <p class="lead">全书共 52 章、8 个附录。可以从序言或导论开始按顺序阅读，也可以直接跳到感兴趣的章节；本页同时提供单页全文、长寿地图、自律一周地图和知识图谱的入口。</p>
      <div class="hero-actions">
        <a class="btn primary" href="{rel_link(page, (preface or intro)['out'])}">从序言开始阅读</a>
        <a class="btn ghost" href="{rel_link(page, READ / 'full.html')}">单页全文</a>
        <a class="btn ghost" href="{rel_link(page, SITE / 'bluezones.html')}">长寿地图</a>\n        <a class="btn ghost" href="{rel_link(page, SITE / 'map.html')}">自律一周</a>\n        <a class="btn ghost" href="{rel_link(page, SITE / 'knowledge.html')}">知识图谱</a>
        <a class="btn ghost mp-link" href="{rel_link(page, SITE / 'masterpiece' / 'index.html')}">Masterpiece 深读版 →</a>
      </div>
      <p class="version-note">当前阅读的是 <strong>Handbook</strong>（总纲与公众版）；想要更深的机制、实验史与证据细节，请进入 <a href="{rel_link(page, SITE / 'masterpiece' / 'index.html')}">Masterpiece 多卷本</a>。</p>
    </section>
{preface_block}    <section class="toc-block toc-intro">
      <h2>导论</h2>
      <div class="toc-chapters">
        <a href="{rel_link(page, intro['out'])}">{html.escape(intro['title'])}</a>
      </div>
    </section>
    {parts_html}
    <section class="toc-block">
      <h2>结语</h2>
      <div class="toc-chapters">
        <a href="{rel_link(page, conclusion['out'])}">{html.escape(conclusion['title'])}</a>
      </div>
    </section>
    <section class="toc-block">
      <h2>附录</h2>
      <div class="toc-chapters toc-appendix">
        {appendix_links}
      </div>
    </section>
{download_block}  </main>"""
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(page_shell("全书目录", page, body, active="read"), encoding="utf-8")
    return page


def build_full_page(items):
    page = READ / "full.html"
    parts = []
    for it in items:
        parts.append(render_markdown(it["text"], page))
    content = '\n<hr class="chapter-sep">\n'.join(parts)
    body = f"""  <main class="container book-full-page">
    <div class="full-toolbar">
      <a class="btn ghost" href="{rel_link(page, READ / 'index.html')}">← 返回全书目录</a>
      <a class="btn ghost" href="{rel_link(page, SITE / 'bluezones.html')}">长寿地图</a>\n        <a class="btn ghost" href="{rel_link(page, SITE / 'map.html')}">自律一周</a>\n        <a class="btn ghost" href="{rel_link(page, SITE / 'knowledge.html')}">知识图谱</a>
    </div>
    <article class="prose">
{content}
    </article>
  </main>"""
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(page_shell("全书单页", page, body, active="read"), encoding="utf-8")
    return page


def main():
    items = build_items()
    copy_images()
    READ.mkdir(parents=True, exist_ok=True)
    for idx in range(len(items)):
        build_chapter_page(items, idx)
    build_toc_page(items)
    build_full_page(items)
    print(f"Built {len(items)} chapter pages + TOC + full page under website/read/")


if __name__ == "__main__":
    main()
