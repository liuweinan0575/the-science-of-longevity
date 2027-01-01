# -*- coding: utf-8 -*-
"""Build a minimal standards-compliant EPUB 3 edition of the zh-CN Handbook.

Usage:
    python scripts/build_epub.py
Output:
    build/epub/The-Science-of-Longevity-zh-CN.epub
"""
from pathlib import Path
import html
import re
import shutil
import uuid
import zipfile

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "zh-CN"
OUT_DIR = ROOT / "build" / "epub"
TITLE = "长寿的科学：从衰老机制到抗衰实践"
VERSION = "0.2.0"

PART_TITLES = {
    "part1-aging-mechanisms": "第一篇 衰老的机制",
    "part2-anti-aging-approaches": "第二篇 抗衰老的常见思路",
    "part3-how-to-live-longer": "第三篇 如何长寿",
    "part4-age-specific-strategies": "第四篇 不同年龄层的策略",
    "part5-wealth-and-longevity": "第五篇 富人与普通人",
    "part6-blue-zones": "第六篇 全球长寿村",
}

md = MarkdownIt("commonmark", {"xhtmlOut": True}).enable("table")


def collect_files():
    files = []
    for name in ("00-preface.md", "00-introduction.md"):
        f = CONTENT / name
        if f.exists():
            files.append(f)
    for part in sorted(CONTENT.glob("part*-*")):
        files.extend(sorted(part.glob("[0-9][0-9]-*.md")))
    c = CONTENT / "90-conclusion.md"
    if c.exists():
        files.append(c)
    ap = CONTENT / "appendices"
    if ap.exists():
        files.extend(sorted(ap.glob("[A-Z]-*.md")))
    return files


def h1_of(text):
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return "未命名"


def part_of(f):
    rel = f.relative_to(CONTENT)
    if rel.parts[0] in PART_TITLES:
        return PART_TITLES[rel.parts[0]]
    if rel.parts[0] == "appendices":
        return "附录"
    if rel.as_posix() == "00-preface.md":
        return "序"
    if rel.as_posix() == "00-introduction.md":
        return "导论"
    return "结语"


def xhtml_page(title, body):
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="zh-CN" lang="zh-CN">
<head>
  <meta charset="utf-8"/>
  <title>{html.escape(title)}</title>
  <link rel="stylesheet" type="text/css" href="../style.css"/>
</head>
<body>
{body}
</body>
</html>
"""


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / "The-Science-of-Longevity-zh-CN.epub"
    files = collect_files()
    work = OUT_DIR / "_epub_src"
    if work.exists():
        shutil.rmtree(work)
    (work / "META-INF").mkdir(parents=True)
    (work / "OEBPS" / "text").mkdir(parents=True)
    (work / "OEBPS" / "images").mkdir(parents=True)

    manifest = []
    spine = []
    nav_items = []
    current_part = None

    # copy images
    img_dir = ROOT / "assets" / "images"
    for img in sorted(img_dir.rglob("*")):
        if not img.is_file() or img.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp"}:
            continue
        rel = img.relative_to(img_dir)
        dst = work / "OEBPS" / "images" / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(img, dst)
        media = "image/png" if img.suffix.lower() == ".png" else "image/jpeg"
        item_id = "img-" + re.sub(r"[^A-Za-z0-9_-]", "-", str(rel.with_suffix("")))
        manifest.append(f'    <item id="{item_id}" href="images/{rel.as_posix()}" media-type="{media}"/>')

    # title page
    title_body = (
        '<section class="titlepage">'
        f'<h1>{html.escape(TITLE)}</h1>'
        '<p class="subtitle">The Science of Longevity: From Aging Mechanisms to Anti-Anti-Aging Practice</p>'
        f'<p>Handbook v{VERSION} · 2026 年 12 月</p>'
        '<p class="disclaimer">本书为科普读物，不构成医疗建议。</p>'
        '</section>'
    )
    (work / "OEBPS" / "text" / "title.xhtml").write_text(xhtml_page(TITLE, title_body), encoding="utf-8")
    manifest.append('    <item id="title" href="text/title.xhtml" media-type="application/xhtml+xml"/>')
    spine.append('    <itemref idref="title"/>')

    chapters = []
    for idx, f in enumerate(files, start=1):
        raw = f.read_text(encoding="utf-8")
        title = h1_of(raw)
        rendered = md.render(raw)
        # images: assets/images/x.png -> ../images/x.png
        rendered = rendered.replace('src="assets/images/', 'src="../images/')
        # tables wrapper
        rendered = rendered.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
        body = f'<section class="chapter" id="ch-{idx}">\n{rendered}\n</section>'
        fname = f"text/ch{idx:02d}.xhtml"
        (work / "OEBPS" / fname).write_text(xhtml_page(title, body), encoding="utf-8")
        manifest.append(f'    <item id="ch{idx:02d}" href="{fname}" media-type="application/xhtml+xml"/>')
        spine.append(f'    <itemref idref="ch{idx:02d}"/>')
        chapters.append((idx, title, part_of(f), fname))

    # nav.xhtml
    nav_lis = []
    last_part = None
    for idx, title, part, fname in chapters:
        if part != last_part:
            if last_part is not None:
                nav_lis.append("      </ol></li>")
            nav_lis.append(f"      <li><span>{html.escape(part)}</span><ol>")
            last_part = part
        nav_lis.append(f'        <li><a href="{fname}">{html.escape(title)}</a></li>')
    if last_part is not None:
        nav_lis.append("      </ol></li>")
    nav_body = (
        '<nav epub:type="toc" id="toc">\n  <h1>目录</h1>\n  <ol>\n' + "\n".join(nav_lis) + "\n  </ol>\n</nav>\n"
        '<nav epub:type="landmarks" hidden="hidden">\n  <ol>\n'
        '    <li><a epub:type="toc" href="nav.xhtml">目录</a></li>\n'
        '    <li><a epub:type="bodymatter" href="text/title.xhtml">正文</a></li>\n'
        '  </ol>\n</nav>'
    )
    (work / "OEBPS" / "nav.xhtml").write_text(xhtml_page("目录", nav_body).replace("../style.css", "style.css"), encoding="utf-8")
    manifest.append('    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>')

    # epub css
    css = """
body { font-family: serif; line-height: 1.8; margin: 1em; color: #1d2a23; }
h1 { font-size: 1.6em; line-height: 1.4; margin: 1.2em 0 0.8em; }
h2 { font-size: 1.25em; margin: 1.5em 0 0.6em; }
h3 { font-size: 1.1em; margin: 1.3em 0 0.5em; }
p { text-indent: 2em; margin: 0.6em 0; }
ul, ol { padding-left: 1.6em; }
li { margin: 0.25em 0; }
img { max-width: 100%; height: auto; }
figure { margin: 1.2em 0; text-align: center; }
figcaption { font-size: 0.85em; color: #666; margin-top: 0.4em; }
table { border-collapse: collapse; width: 100%; font-size: 0.85em; margin: 1em 0; }
th, td { border: 1px solid #ccc; padding: 0.35em 0.5em; text-align: left; vertical-align: top; }
.titlepage { text-align: center; margin-top: 20%; }
.titlepage h1 { font-size: 2em; }
.titlepage p { text-indent: 0; }
.disclaimer { margin-top: 3em; color: #666; font-size: 0.9em; }
"""
    (work / "OEBPS" / "style.css").write_text(css.strip() + "\n", encoding="utf-8")
    manifest.append('    <item id="css" href="style.css" media-type="text/css"/>')

    book_id = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "https://liuweinan0575.github.io/the-science-of-longevity/epub/" + VERSION))
    opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="zh-CN">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="bookid">{book_id}</dc:identifier>
    <dc:title>{html.escape(TITLE)}</dc:title>
    <dc:language>zh-CN</dc:language>
    <dc:creator>The Science of Longevity Project</dc:creator>
    <dc:description>一本关于衰老机制、抗衰老方法与长寿实践的循证科普手册（Handbook v{VERSION}）。</dc:description>
    <meta property="dcterms:modified">2026-12-20T00:00:00Z</meta>
  </metadata>
  <manifest>
{chr(10).join(manifest)}
  </manifest>
  <spine>
{chr(10).join(spine)}
  </spine>
</package>
"""
    (work / "OEBPS" / "content.opf").write_text(opf, encoding="utf-8")
    container = """<?xml version="1.0" encoding="utf-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>
"""
    (work / "META-INF" / "container.xml").write_text(container, encoding="utf-8")
    (work / "mimetype").write_text("application/epub+zip", encoding="ascii")

    if out.exists():
        out.unlink()
    with zipfile.ZipFile(out, "w") as z:
        z.write(work / "mimetype", "mimetype", compress_type=zipfile.ZIP_STORED)
        for p in sorted(work.rglob("*")):
            if p.is_dir() or p.name == "mimetype":
                continue
            z.write(p, str(p.relative_to(work)).replace("\\", "/"), compress_type=zipfile.ZIP_DEFLATED)
    shutil.rmtree(work)
    print(f"EPUB: {out} ({out.stat().st_size / 1024 / 1024:.1f} MB, {len(chapters)} chapters)")


if __name__ == "__main__":
    main()
