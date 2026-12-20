# -*- coding: utf-8 -*-
"""Generate the static Masterpiece section of the website from Markdown.

The generator reads:
    masterpiece/vol1-cell-senescence/ch*.md
    masterpiece/vol1-cell-senescence/assets/*.png

And writes:
    website/masterpiece/index.html
    website/masterpiece/vol1-cell-senescence/index.html
    website/masterpiece/vol1-cell-senescence/<chapter>.html

It also syncs the top navigation of the existing static pages so both editions
(Handbook / Masterpiece) are visible site-wide. No page content is hand-written
each time: edit Markdown and re-run this script.
"""
from pathlib import Path
from urllib.parse import quote
import html
import os
import re
import shutil

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "website"
MP = ROOT / "masterpiece"
VOL_DIR = MP / "vol1-cell-senescence"
OUT = SITE / "masterpiece"
VOL_OUT = OUT / "vol1-cell-senescence"
SAMPLE_PDF = "masterpiece-vol1-ch01-sample.pdf"

REPO_URL = "https://github.com/liuweinan0575/the-science-of-longevity"

NAV_ITEMS = [
    ("index.html", "首页", "home"),
    ("read/index.html", "Handbook", "handbook"),
    ("masterpiece/index.html", "Masterpiece", "masterpiece"),
    ("bluezones.html", "长寿地图", "bluezones"),
    ("life.html", "一生", "life"),
    ("map.html", "自律一周", "map"),
    ("knowledge.html", "知识图谱", "knowledge"),
    ("search.html", "搜索", "search"),
    ("plan.html", "写作计划", "plan"),
    ("index.html#support", "支持", "support"),
]

VOL_TITLE = "第一卷 细胞与分子：衰老如何发生"
VOL_SHORT = "第一卷 · 细胞衰老"
VOL_INTRO = (
    "Handbook 第 8 章用一章讲清了「细胞衰老是什么」；这一卷要把这件事写深："
    "一个正常细胞怎样一步步走向衰老，证据来自哪种实验，科学家如何知道「清除衰老细胞」可能有用，又在哪里遇到例外和失败。"
)

CHAPTER_SUMMARY = {
    1: "Hayflick 极限；端粒；压力诱导衰老；p53–p21 与 p16–Rb；衰老 vs 凋亡/静息；SASP 引子",
    2: "衰老细胞的形态、代谢与标志物谱系；为什么没有单一的「衰老细胞身份证」",
    3: "Rb–E2F 开关；ATM–p53–p21 与 p16–CDK4/6–Rb 两条刹车的时间动力学",
    4: "SASP 的组成与调控；旁分泌衰老；炎症性衰老；清除与调控两种思路",
    5: "胚胎发育、伤口愈合与肿瘤抑制中的生理功能：为什么机体保留了衰老程序",
    6: "INK-ATTAC 等小鼠模型；从相关走向因果，以及从老鼠外推到人的边界",
    7: "SCAPs 假说；达沙替尼 + 槲皮素、navitoclax、fisetin；senolytics 的局限",
    8: "特发性肺纤维化、糖尿病肾病、UBX0101 失败与早期人体试验的解读",
    9: "组织活检、活体成像、液体活检、单细胞组学与商业「衰老检测」",
    10: "异质性、长期清除风险、组织特异性递送、临床试验设计与未来路线图",
}

md = MarkdownIt("commonmark").enable("table")


def rel_link(from_file: Path, to_file: Path) -> str:
    return os.path.relpath(str(to_file), str(from_file.parent)).replace("\\", "/")


def nav_html(prefix: str, active: str) -> str:
    links = []
    for href, label, key in NAV_ITEMS:
        cls = ' class="active"' if key == active else ""
        links.append(f'        <a href="{prefix}{href}"{cls}>{label}</a>')
    links.append(f'        <a href="{REPO_URL}" target="_blank" rel="noopener">GitHub</a>')
    return '<nav class="nav" aria-label="主导航">\n' + "\n".join(links) + "\n      </nav>"


def page_shell(title: str, page: Path, body: str, active: str = "masterpiece", footer_label: str = "Masterpiece") -> str:
    css = rel_link(page, SITE / "assets" / "style.css")
    home = rel_link(page, SITE / "index.html")
    nav = nav_html(rel_link(page, SITE / "index.html").replace("index.html", ""), active)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} — 长寿的科学 · Masterpiece</title>
  <link rel="stylesheet" href="{css}">
</head>
<body class="book-page mp-page">
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="{home}" aria-label="长寿的科学 首页">
        <span class="brand-mark" aria-hidden="true">寿</span>
        <span class="brand-text">
          <strong>长寿的科学</strong>
          <small>The Science of Longevity</small>
        </span>
      </a>
      {nav}
    </div>
  </header>

{body}

  <footer class="site-footer">
    <div class="container footer-inner">
      <p>长寿的科学：从衰老机制到抗衰实践 · {html.escape(footer_label)}</p>
      <p class="muted">本书为科普读物，不构成医疗建议。 · <a href="{home}#support">支持这本书</a></p>
    </div>
  </footer>
</body>
</html>
"""


def chapter_files():
    return sorted(VOL_DIR.glob("ch[0-9][0-9]-*.md"))


def parse_title(text: str, fallback: str):
    m = re.search(r"^#\s*第\s*(\d+)\s*章\s*(.+?)\s*$", text, re.M)
    if m:
        return int(m.group(1)), m.group(2).strip()
    return 0, fallback


def cjk_count(text: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", text))


def copy_assets():
    dst = SITE / "assets" / "masterpiece" / "vol1"
    dst.mkdir(parents=True, exist_ok=True)
    src = VOL_DIR / "assets"
    if src.exists():
        for f in src.glob("*"):
            if f.is_file():
                shutil.copy2(f, dst / f.name)
    dl = SITE / "download"
    dl.mkdir(parents=True, exist_ok=True)
    pdf_dir = ROOT / "build" / "pdf" / "masterpiece"
    src_pdf = pdf_dir / "The-Science-of-Longevity-Masterpiece-Vol1-Ch01-Sample.pdf"
    alt = src_pdf.with_name(src_pdf.stem + "-new" + src_pdf.suffix)
    if alt.exists() and (not src_pdf.exists() or alt.stat().st_mtime > src_pdf.stat().st_mtime):
        src_pdf = alt
    if src_pdf.exists():
        shutil.copy2(src_pdf, dl / SAMPLE_PDF)


def render_markdown(text: str, page: Path) -> str:
    rendered = md.render(text)
    rendered = rendered.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")

    def fig_repl(m):
        src, alt = m.group(1), m.group(2)
        name = src.split("/")[-1]
        img_path = rel_link(page, SITE / "assets" / "masterpiece" / "vol1" / name)
        return (f'<figure class="book-figure mp-figure"><img src="{img_path}" alt="{alt}" loading="lazy">'
                f'<figcaption>{alt}</figcaption></figure>')

    rendered = re.sub(r'<p><img src="assets/([^"]+)" alt="([^"]*)"\s*/?></p>', fig_repl, rendered)
    rendered = re.sub(r'<img src="assets/([^"]+)" alt="([^"]*)"\s*/?>', fig_repl, rendered)

    def quote_repl(m):
        inner = m.group(1)
        if "证据边界" in inner:
            return '<div class="mp-evidence">' + inner + "</div>"
        return '<blockquote class="mp-epigraph">' + inner + "</blockquote>"

    rendered = re.sub(r"<blockquote>(.*?)</blockquote>", quote_repl, rendered, flags=re.S)
    return rendered


def volume_toc(current_stem: str, page: Path) -> str:
    out = ['<nav class="book-toc" aria-label="第一卷目录">']
    out.append(f'<a class="toc-home" href="{rel_link(page, VOL_OUT / "index.html")}">第一卷 · 目录</a>')
    out.append('<div class="part-label">细胞与分子：衰老如何发生</div><ul>')
    for f in chapter_files():
        text = f.read_text(encoding="utf-8")
        num, title = parse_title(text, f.stem)
        label = f"第{num}章 {title.split('：')[0]}" if num else title
        cls = ' class="active"' if f.stem == current_stem else ""
        out.append(f'<li><a{cls} href="{f.stem}.html" title="第{num}章 {html.escape(title)}">{html.escape(label)}</a></li>')
    out.append("</ul>")
    out.append(f'<div class="part-label">版本</div><ul>'
               f'<li><a href="{rel_link(page, OUT / "index.html")}">Masterpiece 总览</a></li>'
               f'<li><a href="{rel_link(page, SITE / "read" / "index.html")}">Handbook（公众版）</a></li></ul>')
    out.append("</nav>")
    return "\n".join(out)


def build_chapters():
    VOL_OUT.mkdir(parents=True, exist_ok=True)
    files = chapter_files()
    infos = []
    for f in files:
        text = f.read_text(encoding="utf-8")
        num, title = parse_title(text, f.stem)
        infos.append({"file": f, "text": text, "num": num, "title": title, "stem": f.stem, "cjk": cjk_count(text)})

    for idx, info in enumerate(infos):
        page = VOL_OUT / (info["stem"] + ".html")
        body_html = render_markdown(info["text"], page)
        crumb = (f'<p class="mp-breadcrumb"><a href="{rel_link(page, OUT / "index.html")}">Masterpiece</a>'
                 f' / <a href="{rel_link(page, VOL_OUT / "index.html")}">{html.escape(VOL_SHORT)}</a>'
                 f' / 第{info["num"]}章</p>')
        body_html = crumb + "\n" + body_html
        prev_info = infos[idx - 1] if idx > 0 else None
        next_info = infos[idx + 1] if idx + 1 < len(infos) else None
        prev_html = ""
        next_html = ""
        if prev_info:
            prev_html = (f'<a class="prev" href="{prev_info["stem"]}.html"><span>← 上一章</span>'
                         f'<strong>第{prev_info["num"]}章 {html.escape(prev_info["title"])}</strong></a>')
        if next_info:
            next_html = (f'<a class="next" href="{next_info["stem"]}.html"><span>下一章 →</span>'
                         f'<strong>第{next_info["num"]}章 {html.escape(next_info["title"])}</strong></a>')
        sidebar = volume_toc(info["stem"], page)
        body = f"""  <main class="container book-shell mp-shell">
    <aside class="book-sidebar" aria-label="第一卷目录">
{sidebar}
    </aside>
    <div class="book-content">
      <details class="book-mobile-toc">
        <summary>第一卷目录</summary>
{sidebar}
      </details>
      <article class="prose mp-prose">
{body_html}
      </article>
      <nav class="chapter-nav" aria-label="章节翻页">
        {prev_html}
        {next_html}
      </nav>
    </div>
  </main>"""
        shell = page_shell(f"第{info['num']}章 {info['title']}", page, body,
                           footer_label="Masterpiece · 第一卷（初稿）")
        page.write_text(shell, encoding="utf-8")
    return infos


def build_volume_index(infos):
    page = VOL_OUT / "index.html"
    total_cjk = sum(i["cjk"] for i in infos)
    cards = []
    for info in infos:
        cards.append(f"""        <article class="mp-chapter-card">
          <span class="mp-chapter-no">第 {info['num']} 章</span>
          <h3><a href="{info['stem']}.html">{html.escape(info['title'])}</a></h3>
          <p>{html.escape(CHAPTER_SUMMARY.get(info['num'], ''))}</p>
          <div class="mp-chapter-meta">{info['cjk']:,} 汉字 · 初稿</div>
        </article>""")
    body = f"""  <main class="container mp-page-main">
    <section class="mp-hero">
      <p class="eyebrow">Masterpiece · 第一卷</p>
      <h1>细胞与分子：<br>衰老如何发生</h1>
      <p class="lead">{html.escape(VOL_INTRO)}</p>
      <div class="hero-actions">
        <a class="btn primary" href="ch01-a-cell-retires.html">从第一章开始阅读</a>
        <a class="btn ghost" href="{rel_link(page, SITE / 'download' / SAMPLE_PDF)}">下载第一章样章 PDF</a>
        <a class="btn ghost" href="{rel_link(page, OUT / 'index.html')}">Masterpiece 总览</a>
      </div>
      <ul class="stats" aria-label="第一卷概览">
        <li><strong>{len(infos)}</strong><span>章初稿</span></li>
        <li><strong>{total_cjk // 10000}.{(total_cjk % 10000) // 1000}</strong><span>万汉字</span></li>
        <li><strong>初稿</strong><span>待专家审读</span></li>
      </ul>
    </section>

    <section class="section">
      <div class="section-head">
        <p class="eyebrow">Volume contents</p>
        <h2>第一卷目录</h2>
        <p>第一章为完整样章（约 6,000 汉字），第二至十章为初稿；所有章节由 Markdown 自动生成网页。</p>
      </div>
      <div class="mp-chapter-grid">
{chr(10).join(cards)}
      </div>
    </section>

    <section class="section mp-note">
      <h2>本卷的写法</h2>
      <p>每一章以一个问题开头，沿「现象—实验—机制—证据边界」展开；正文中穿插「证据边界」框，提醒哪些结论来自体外细胞、哪些来自动物、哪些还只是推测。每章末附核心文献与延伸阅读，并给出 DOI。</p>
      <p>样章与初稿仍有待核实、扩写和领域专家审读。发现错误或有建议，欢迎在 <a href="{REPO_URL}/issues" target="_blank" rel="noopener">GitHub Issues</a> 留言。</p>
    </section>
  </main>"""
    page.write_text(page_shell("第一卷 细胞与分子：衰老如何发生", page, body,
                               footer_label="Masterpiece · 第一卷（初稿）"), encoding="utf-8")
    return page


def build_masterpiece_home(infos):
    page = OUT / "index.html"
    vol_cards = [
        ("vol1-cell-senescence/index.html", "卷一", "细胞与分子：衰老如何发生", "一个细胞怎样变老？哪些机制有因果证据？", "可阅读 · 初稿", True),
        ("#", "卷二", "吃与不吃：饮食、代谢与长寿", "热量限制、禁食、生酮、蛋白质和整体饮食模式各自证明了什么？", "规划中", False),
        ("#", "卷三", "药片、分子与前沿疗法", "从雷帕霉素到重编程：哪些进入了人体试验，哪些还停在动物？", "规划中", False),
        ("#", "卷四", "身体的使用方式：运动、睡眠、心理与环境", "证据最强的日常干预，如何从「知道」走到「做到」？", "规划中", False),
        ("#", "卷五", "一生的健康管理", "如何按年龄、风险和功能状态设计筛查、慢病管理与照护？", "规划中", False),
        ("#", "卷六", "长寿的社会：财富、不平等与长寿村", "钱、社会结构与地理环境怎样塑造寿命？", "规划中", False),
        ("#", "卷七", "研究工具、概念与数据", "怎样读懂抗衰研究、查概念、追溯论文与数据？", "规划中", False),
    ]
    vcards = []
    for href, vnum, vtitle, vq, vstatus, ready in vol_cards:
        cls = "mp-volume-card ready" if ready else "mp-volume-card planned"
        link = href if ready else "javascript:void(0)"
        vcards.append(f"""        <article class="{cls}">
          <div class="mp-volume-top"><span>{vnum}</span><em>{vstatus}</em></div>
          <h3>{html.escape(vtitle)}</h3>
          <p>{html.escape(vq)}</p>
          {f'<a class="mp-volume-link" href="{link}">进入本卷 →</a>' if ready else ''}
        </article>""")
    first = infos[0]["stem"] + ".html" if infos else ""
    body = f"""  <main class="container mp-page-main">
    <section class="mp-hero">
      <p class="eyebrow">The Science of Longevity · Masterpiece</p>
      <h1>Masterpiece：<br>把长寿科学写深</h1>
      <p class="lead">Handbook 是一本可以读完、也可以速查的总纲；Masterpiece 是独立的多卷本深描版。每一卷围绕一个核心问题，从实验现场、证据链写到争议与未解问题。</p>
      <div class="hero-actions">
        <a class="btn primary" href="vol1-cell-senescence/index.html">进入第一卷《细胞衰老》</a>
        <a class="btn ghost" href="vol1-cell-senescence/{first}">阅读第一章样章</a>
        <a class="btn ghost" href="{rel_link(page, SITE / 'download' / SAMPLE_PDF)}">样章 PDF</a>
      </div>
    </section>

    <section class="section versions-section">
      <div class="section-head">
        <p class="eyebrow">Two editions</p>
        <h2>两个版本，一条主线</h2>
        <p>同一套证据标准，两种阅读深度。Handbook 先给结论与行动清单，Masterpiece 再展开机制、实验和争议。</p>
      </div>
      <div class="versions-grid">
        <article class="version-card handbook">
          <span class="version-tag">Handbook · v0.2</span>
          <h3>Handbook：一本书读懂衰老与长寿</h3>
          <p>52 章 + 8 个附录，总纲、索引与公众版；每章有要点、常见误区、行动清单与延伸阅读。</p>
          <ul><li>约 12 万汉字 · 12 幅核心图 · 253 条文献补 DOI</li><li>PDF 266 页 / EPUB / 全文搜索</li></ul>
          <div class="version-actions"><a class="btn primary" href="{rel_link(page, SITE / 'read' / 'index.html')}">阅读 Handbook</a><a class="btn ghost" href="{rel_link(page, SITE / 'index.html')}">返回首页</a></div>
        </article>
        <article class="version-card masterpiece">
          <span class="version-tag amber">Masterpiece · 卷一初稿</span>
          <h3>Masterpiece：把每个问题写深</h3>
          <p>多卷本深描版，每卷围绕一个核心问题；第一卷《细胞衰老》十章初稿已可在线阅读。</p>
          <ul><li>第一卷 10 章初稿（第一章为 6,000 字样章）</li><li>证据边界框 · 核心文献附 DOI · 独立 PDF 样张</li></ul>
          <div class="version-actions"><a class="btn primary amber" href="vol1-cell-senescence/index.html">进入第一卷</a><a class="btn ghost" href="{rel_link(page, SITE / 'download' / SAMPLE_PDF)}">下载样章 PDF</a></div>
        </article>
      </div>
    </section>

    <section class="section">
      <div class="section-head">
        <p class="eyebrow">Seven volumes</p>
        <h2>七卷结构</h2>
        <p>卷一为试点卷，其余六卷按同一体例规划中。</p>
      </div>
      <div class="mp-volume-grid">
{chr(10).join(vcards)}
      </div>
      <p class="mp-generated-note">本页与各章页面由 <code>scripts/build_masterpiece_site.py</code> 从 Markdown 自动生成；规划稿见 <a href="{REPO_URL}/blob/main/docs/masterpiece-plan.md" target="_blank" rel="noopener">docs/masterpiece-plan.md</a>。</p>
    </section>
  </main>"""
    page.write_text(page_shell("Masterpiece：把长寿科学写深", page, body,
                               footer_label="Masterpiece"), encoding="utf-8")
    return page


def sync_manual_navs():
    """Keep the navigation of the hand-authored root pages in sync."""
    pages = {
        "index.html": "home",
        "bluezones.html": "bluezones",
        "life.html": "life",
        "map.html": "map",
        "knowledge.html": "knowledge",
        "search.html": "search",
        "plan.html": "plan",
    }
    for name, key in pages.items():
        p = SITE / name
        if not p.exists():
            continue
        t = p.read_text(encoding="utf-8")
        new_nav = nav_html("", key)
        t2 = re.sub(r'<nav class="nav" aria-label="主导航">.*?</nav>', new_nav, t, count=1, flags=re.S)
        if t2 != t:
            p.write_text(t2, encoding="utf-8")


def main():
    copy_assets()
    infos = build_chapters()
    build_volume_index(infos)
    build_masterpiece_home(infos)
    sync_manual_navs()
    print(f"Built Masterpiece site: {len(infos)} chapters + volume index + landing page")


if __name__ == "__main__":
    main()
