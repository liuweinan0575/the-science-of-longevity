# -*- coding: utf-8 -*-
"""Build a PDF of the zh-CN book from Markdown via XeLaTeX.

Usage:
    python scripts/build_pdf.py

Output:
    build/pdf/zh-CN/The-Science-of-Longevity-zh-CN.pdf
"""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "zh-CN"
OUT_DIR = ROOT / "build" / "pdf" / "zh-CN"

PART_TITLES = {
    "part1-aging-mechanisms": ("第一篇", "衰老的机制：身体是如何一点点变老的"),
    "part2-anti-aging-approaches": ("第二篇", "抗衰老的常见思路：哪些有证据，哪些是传说"),
    "part3-how-to-live-longer": ("第三篇", "如何长寿：有证据支持的长寿之道"),
    "part4-age-specific-strategies": ("第四篇", "不同年龄层的抗衰与长寿策略"),
    "part5-wealth-and-longevity": ("第五篇", "富人与普通人：抗衰老的阶层差异"),
    "part6-blue-zones": ("第六篇", "全球长寿村：他们为什么活得久"),
}

# Characters that need special handling for LaTeX / fonts
CHAR_MAP = {
    "\\": r"\textbackslash{}",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
    "<": r"$<$",
    ">": r"$>$",
    "|": r"\textbar{}",
    "□": r"\ensuremath{\square}",
    "≥": r"\ensuremath{\geq}",
    "≤": r"\ensuremath{\leq}",
    "≠": r"\ensuremath{\neq}",
    "×": r"\ensuremath{\times}",
    "±": r"\ensuremath{\pm}",
    "℃": r"\ensuremath{^\circ}C",
    "→": r"\ensuremath{\rightarrow}",
    "←": r"\ensuremath{\leftarrow}",
}


def escape(text: str) -> str:
    return "".join(CHAR_MAP.get(ch, ch) for ch in text)


TOKEN_RE = re.compile(r"(\*\*.+?\*\*|\*[^*\n]+?\*|https?://[^\s，。；、）)]+)")


def inline(text: str) -> str:
    """Convert inline Markdown (bold, italic) and escape LaTeX."""
    parts = TOKEN_RE.split(text.strip())
    out = []
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) >= 4:
            out.append(r"\textbf{" + inline(part[2:-2]) + "}")
        elif part.startswith("*") and part.endswith("*") and len(part) >= 2:
            out.append(r"\emph{" + inline(part[1:-1]) + "}")
        elif part.startswith("http://") or part.startswith("https://"):
            out.append(r"\url{" + part + "}")
        else:
            out.append(escape(part))
    return "".join(out)


def convert_h1(title: str) -> str:
    m = re.match(r"^第\s*(\d+)\s*章\s*(.*)$", title)
    if m:
        return r"\chapter{" + inline(m.group(2)) + "}"
    m = re.match(r"^附录\s*([A-Z])\s*(.*)$", title)
    if m:
        heading = "附录 " + escape(m.group(1)) + r"\quad " + inline(m.group(2))
        toc_entry = "附录 " + escape(m.group(1)) + " " + inline(m.group(2))
        return (r"\chapter*{" + heading + "}\n"
                r"\phantomsection\addcontentsline{toc}{chapter}{" + toc_entry + "}")
    return (r"\chapter*{" + inline(title) + "}\n"
            r"\phantomsection\addcontentsline{toc}{chapter}{" + inline(title) + "}")


def convert_h2(title: str) -> str:
    m = re.match(r"^(\d+)\.(\d+)\s+(.*)$", title)
    if m:
        return r"\section{" + inline(m.group(3)) + "}"
    return r"\section*{" + inline(title) + "}"


def convert_h3(title: str) -> str:
    return r"\subsection*{" + inline(title) + "}"


def display_width(s: str) -> int:
    s = s.replace("**", "").replace("*", "")
    return sum(2 if ord(c) > 127 else 1 for c in s)


def convert_table(rows: list[str]) -> str:
    parsed = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    header = parsed[0]
    body = []
    for r in parsed[1:]:
        if all(re.fullmatch(r":?-{2,}:?", c.strip()) for c in r):
            continue
        body.append(r)
    ncol = len(header)
    body = [r + [""] * (ncol - len(r)) if len(r) < ncol else r[:ncol] for r in body]

    widths = []
    for j in range(ncol):
        vals = [display_width(header[j])] + [display_width(r[j]) for r in body]
        widths.append(max(6, max(vals)))
    # soften very wide columns a little
    weights = [w ** 0.8 for w in widths]
    # account for \tabcolsep (4pt) between columns: textwidth ~ 455.2pt
    avail = max(0.75, (455.24 - (8 * (ncol - 1) + 6)) / 455.24)
    total = sum(weights)
    fracs = [w / total * avail for w in weights]
    # enforce a per-column minimum width based on the widest cell in that column
    mins = [min(0.20, max(0.055, w * 0.0115 + 0.02)) for w in widths]
    fixed = [False] * ncol
    for _ in range(ncol):
        changed = False
        for j in range(ncol):
            if not fixed[j] and fracs[j] < mins[j]:
                fixed[j] = True
                fracs[j] = mins[j]
                changed = True
        if not changed:
            break
        remaining = avail - sum(fracs[j] for j in range(ncol) if fixed[j])
        free = [j for j in range(ncol) if not fixed[j]]
        if not free:
            break
        wsum = sum(weights[j] for j in free)
        for j in free:
            fracs[j] = remaining * weights[j] / wsum
    if sum(fracs) > avail:
        k = avail / sum(fracs)
        fracs = [f * k for f in fracs]
    spec = "@{}" + "".join(
        r">{\raggedright\arraybackslash}p{%.3f\textwidth}" % f for f in fracs
    ) + "@{}"

    font = r"\footnotesize" if (ncol >= 4 or len(body) > 15) else r"\small"
    header_line = " & ".join(r"\textbf{" + inline(c) + "}" for c in header) + r" \\"

    lines = [font, r"\begin{longtable}{" + spec + "}"]
    lines += [r"\toprule", header_line, r"\midrule", r"\endfirsthead"]
    lines += [r"\toprule", header_line, r"\midrule", r"\endhead"]
    lines += [r"\bottomrule", r"\endlastfoot"]
    for r in body:
        lines.append(" & ".join(inline(c) for c in r) + r" \\")
    lines.append(r"\end{longtable}")
    lines.append(r"\normalsize")
    return "\n".join(lines)


def convert_image(alt: str, src: str) -> str:
    img = ROOT / src
    if not img.exists():
        return inline(alt)
    path = str(img).replace("\\", "/")
    return "\n".join([
        r"\begin{center}",
        r"\vspace{0.3em}",
        r"\includegraphics[width=0.94\linewidth,keepaspectratio]{" + path + "}",
        r"\par\vspace{0.25em}",
        r"{\small\color{headgray} " + inline(alt) + "}",
        r"\vspace{0.4em}",
        r"\end{center}",
    ])


def is_block_start(line: str) -> bool:
    return (line.startswith("# ") or line.startswith("## ") or line.startswith("### ")
            or line.startswith("- ") or line.startswith("|")
            or line.startswith("![")
            or bool(re.match(r"^\d+\.\s", line)))


def convert_markdown(md: str) -> str:
    lines = md.splitlines()
    out = []
    i = 0
    while i < len(lines):
        raw = lines[i].rstrip()
        line = raw.strip()
        if not line:
            i += 1
            continue
        if line.startswith("# "):
            out.append(convert_h1(line[2:].strip()))
            i += 1
            continue
        if line.startswith("## "):
            out.append(convert_h2(line[3:].strip()))
            i += 1
            continue
        if line.startswith("### "):
            out.append(convert_h3(line[4:].strip()))
            i += 1
            continue
        m_img = re.match(r"^!\[(.*?)\]\((.*?)\)$", line)
        if m_img:
            out.append(convert_image(m_img.group(1), m_img.group(2)))
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            out.append(convert_table(rows))
            continue
        if line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:].strip())
                i += 1
            env = [r"\begin{itemize}"]
            env += [r"  \item " + inline(it) for it in items]
            env.append(r"\end{itemize}")
            out.append("\n".join(env))
            continue
        if re.match(r"^\d+\.\s", line):
            items = []
            start = None
            while i < len(lines) and re.match(r"^\d+\.\s", lines[i].strip()):
                m = re.match(r"^(\d+)\.\s+(.*)$", lines[i].strip())
                if start is None:
                    start = int(m.group(1))
                items.append(m.group(2))
                i += 1
            begin = r"\begin{enumerate}" if start == 1 else r"\begin{enumerate}[start=%d]" % start
            env = [begin]
            env += [r"  \item " + inline(it) for it in items]
            env.append(r"\end{enumerate}")
            out.append("\n".join(env))
            continue
        # paragraph
        para = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not is_block_start(lines[i].strip()):
            para.append(lines[i].strip())
            i += 1
        out.append(inline(" ".join(para)))
    return "\n\n".join(out)


def part_page(num: str, title: str) -> str:
    return "\n".join([
        r"\bookpart{" + escape(num) + "}{" + escape(title) + "}",
    ])


def collect_files() -> list[Path]:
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


PREAMBLE = r"""\documentclass[UTF8, a4paper, 11pt, oneside, openany, fontset=windows]{ctexbook}

\usepackage{geometry}
\geometry{a4paper, left=2.5cm, right=2.5cm, top=2.8cm, bottom=2.6cm, headheight=22pt, headsep=0.7cm}

\usepackage{fontspec}
\setmainfont{Times New Roman}
\setsansfont{Arial}

\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}
\usepackage{enumitem}
\usepackage{xcolor}
\usepackage{amssymb}
\usepackage{fancyhdr}
\usepackage[hidelinks, bookmarksnumbered, bookmarksopen, bookmarksopenlevel=0]{hyperref}
\usepackage{xurl}

\definecolor{headgray}{gray}{0.42}

\hypersetup{
  pdftitle={长寿的科学：从衰老机制到抗衰实践},
  pdfsubject={The Science of Longevity: From Aging Mechanisms to Anti-Aging Practice},
  pdfkeywords={衰老, 抗衰老, 长寿, 健康寿命, aging, longevity, healthspan},
  pdfcreator={XeLaTeX}
}

\ctexset{
  chapter = {
    name = {第,章},
    number = \arabic{chapter},
    format = \centering\heiti\zihao{3},
    beforeskip = 1em,
    afterskip = 2.2em,
  },
  section = {
    format = \heiti\zihao{4},
    beforeskip = 1.6em,
    afterskip = 0.7em,
  },
}

\setcounter{tocdepth}{1}
\setlength{\parindent}{2em}
\setlength{\parskip}{0.25em}
\linespread{1.32}
\setlength{\emergencystretch}{2.5em}
\renewcommand{\arraystretch}{1.28}
\setlength{\tabcolsep}{4pt}

\setlist[itemize]{leftmargin=2.2em, itemsep=0.18em, topsep=0.3em, parsep=0pt}
\setlist[enumerate]{leftmargin=2.2em, itemsep=0.18em, topsep=0.3em, parsep=0pt}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\color{headgray} 长寿的科学：从衰老机制到抗衰实践}
\fancyhead[R]{\small\color{headgray} \thepage}
\renewcommand{\headrulewidth}{0.3pt}
\renewcommand{\headrule}{\hbox to\headwidth{\color{headgray}\leaders\hrule height \headrulewidth\hfill}}
\fancypagestyle{front}{%
  \fancyhf{}%
  \fancyfoot[C]{\small\thepage}%
  \renewcommand{\headrulewidth}{0pt}%
}
\fancypagestyle{plain}{%
  \fancyhf{}%
  \fancyhead[L]{\small\color{headgray} 长寿的科学：从衰老机制到抗衰实践}%
  \fancyhead[R]{\small\color{headgray} \thepage}%
  \renewcommand{\headrulewidth}{0.3pt}%
  \renewcommand{\headrule}{\hbox to\headwidth{\color{headgray}\leaders\hrule height \headrulewidth\hfill}}%
}

\newcommand{\bookpart}[2]{%
  \clearpage
  \thispagestyle{empty}
  \phantomsection
  \addcontentsline{toc}{part}{#1\quad #2}
  \vspace*{\fill}
  \begin{center}
    {\color{headgray}\zihao{4}\heiti #1}\\[1.4em]
    {\heiti\zihao{2} #2}
  \end{center}
  \vspace*{\fill}
  \clearpage
}

\begin{document}

\frontmatter
\pagestyle{front}

\begin{titlepage}
  \thispagestyle{empty}
  \vspace*{3.2cm}
  \begin{center}
    {\heiti\zihao{1} 长寿的科学}\\[1.1em]
    {\heiti\zihao{3} 从衰老机制到抗衰实践}\\[3.2em]
    {\large\itshape The Science of Longevity}\\[0.4em]
    {\large\itshape From Aging Mechanisms to Anti-Aging Practice}\\[5.5em]
    {\large Handbook v0.2（精修版）}\\[0.5em]
    {\large 2026 年 12 月}
  \end{center}
  \vfill
  \begin{center}
    {\small\color{headgray} 本书为科普读物，不构成医疗建议。}
  \end{center}
\end{titlepage}

\thispagestyle{empty}
\vspace*{\fill}
\begin{flushleft}
{\heiti\zihao{4} 版权与版本信息}\\[0.9em]
{\small
《长寿的科学：从衰老机制到抗衰实践》\\
Handbook v0.2（精修版）· 2026 年 12 月\\
配套网站：\url{https://liuweinan0575.github.io/the-science-of-longevity/}\\[0.9em]
版本记录见仓库 CHANGELOG.md，引用信息见 CITATION.cff。\\
本书为科普读物，不构成医疗建议。\\
版权归作者所有；许可协议待定，详见仓库 README。}
\end{flushleft}
\vspace*{\fill}
\clearpage

\tableofcontents

\mainmatter
\pagestyle{plain}
"""

POSTAMBLE = r"""
\end{document}
"""


def build_tex() -> Path:
    files = collect_files()
    body = []
    current_part = None
    for f in files:
        rel = f.relative_to(CONTENT)
        if rel.parts and rel.parts[0] in PART_TITLES and rel.parts[0] != current_part:
            current_part = rel.parts[0]
            num, title = PART_TITLES[current_part]
            body.append(part_page(num, title))
        body.append(convert_markdown(f.read_text(encoding="utf-8")))
    tex = PREAMBLE + "\n\n" + "\n\n".join(body) + "\n" + POSTAMBLE
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tex_path = OUT_DIR / "book.tex"
    tex_path.write_text(tex, encoding="utf-8")
    return tex_path


def main():
    tex_path = build_tex()
    pdf_name = "The-Science-of-Longevity-zh-CN.pdf"
    for run in range(1, 4):
        proc = subprocess.run(
            ["xelatex", "-interaction=nonstopmode", "-halt-on-error", "-jobname=book", tex_path.name],
            cwd=str(OUT_DIR), capture_output=True, text=True, encoding="utf-8", errors="replace",
            timeout=600,
        )
        print(f"xelatex pass {run}: exit={proc.returncode}")
        if proc.returncode != 0:
            log = (OUT_DIR / "book.log").read_text(encoding="utf-8", errors="replace")
            errs = [ln for ln in log.splitlines() if ln.startswith("!") or "Error" in ln]
            print("\n".join(errs[-20:]) or log[-2000:])
            sys.exit(1)
    src = OUT_DIR / "book.pdf"
    dst = OUT_DIR / pdf_name
    if src.exists():
        try:
            src.replace(dst)
        except PermissionError:
            import shutil
            alt = OUT_DIR / (dst.stem + "-new" + dst.suffix)
            if alt.exists():
                try:
                    alt.unlink()
                except PermissionError:
                    alt = OUT_DIR / (dst.stem + "-new2" + dst.suffix)
            shutil.move(str(src), str(alt))
            dst = alt
            print("Target PDF is locked (is it open in a viewer?). Saved new version to:", dst)
    print("PDF:", dst)
    try:
        import pymupdf
        doc = pymupdf.open(str(dst))
        print("Pages:", doc.page_count)
    except Exception as exc:  # pragma: no cover
        print("(could not count pages)", exc)


if __name__ == "__main__":
    main()
