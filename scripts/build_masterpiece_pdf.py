# -*- coding: utf-8 -*-
"""Build a standalone PDF sample for Masterpiece Volume 1, Chapter 1.

Usage:
    python scripts/build_masterpiece_pdf.py
Output:
    build/pdf/masterpiece/The-Science-of-Longevity-Masterpiece-Vol1-Ch01-Sample.pdf
"""
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_pdf as bp  # reuse inline escaping and table conversion

CHAPTER = ROOT / "masterpiece" / "vol1-cell-senescence" / "ch01-a-cell-retires.md"
OUT_DIR = ROOT / "build" / "pdf" / "masterpiece"
PDF_NAME = "The-Science-of-Longevity-Masterpiece-Vol1-Ch01-Sample.pdf"


def convert_image(alt: str, src: str, base_dir: Path) -> str:
    img = (base_dir / src).resolve() if not Path(src).is_absolute() else Path(src)
    if not img.exists():
        return bp.inline(alt)
    path = str(img).replace("\\", "/")
    return "\n".join([
        r"\par\medskip\noindent\begin{minipage}{\linewidth}",
        r"\centering",
        r"\includegraphics[width=0.97\linewidth,keepaspectratio]{" + path + r"}\par\vspace{0.35em}",
        r"{\small\color{headgray} " + bp.inline(alt) + "}",
        r"\end{minipage}\par\medskip",
    ])


def is_block_start(line: str) -> bool:
    return (
        line.startswith(("# ", "## ", "### ", "- ", "|", ">", "!["))

        or bool(re.match(r"^\d+\.\s", line))
    )


def convert_markdown(md: str, base_dir: Path) -> str:
    lines = md.splitlines()
    out = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith("# "):
            out.append(bp.convert_h1(line[2:].strip()))
            i += 1
            continue
        if line.startswith("## "):
            out.append(bp.convert_h2(line[3:].strip()))
            i += 1
            continue
        if line.startswith("### "):
            out.append(bp.convert_h3(line[4:].strip()))
            i += 1
            continue
        m_img = re.match(r"^!\[(.*?)\]\((.*?)\)$", line)
        if m_img:
            out.append(convert_image(m_img.group(1), m_img.group(2), base_dir))
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            out.append(bp.convert_table(rows))
            continue
        if line.startswith(">"):
            parts = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                s = lines[i].strip()[1:].strip()
                if s:
                    parts.append(s)
                i += 1
            text = bp.inline(" ".join(parts))
            if "证据边界" in " ".join(parts):
                out.append("\\begin{evidence}\n" + text + "\n\\end{evidence}")
            else:
                out.append("\\begin{quote}\n\\itshape " + text + "\n\\end{quote}")
            continue
        if line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:].strip())
                i += 1
            env = [r"\begin{itemize}"]
            env += [r"  \item " + bp.inline(it) for it in items]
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
            env += [r"  \item " + bp.inline(it) for it in items]
            env.append(r"\end{enumerate}")
            out.append("\n".join(env))
            continue
        para = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not is_block_start(lines[i].strip()):
            para.append(lines[i].strip())
            i += 1
        out.append(bp.inline(" ".join(para)))
    return "\n\n".join(out)


PREAMBLE = r"""\documentclass[UTF8, a4paper, 11pt, oneside, openany, fontset=windows]{ctexbook}

\usepackage{geometry}
\geometry{a4paper, left=2.7cm, right=2.7cm, top=2.8cm, bottom=2.6cm, headheight=22pt, headsep=0.7cm}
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

\definecolor{mastergreen}{HTML}{1F5C45}
\definecolor{masteramber}{HTML}{A86A12}
\definecolor{headgray}{gray}{0.42}
\definecolor{inkgray}{gray}{0.18}

\hypersetup{
  pdftitle={长寿的科学·Masterpiece 样章：一个细胞的「退休」决定},
  pdfsubject={The Science of Longevity: Masterpiece, Volume 1, Chapter 1 (sample)},
  pdfkeywords={细胞衰老, 端粒, Hayflick 极限, p53, p16, SASP, senescence},
  pdfcreator={XeLaTeX}
}

\ctexset{
  chapter = {
    name = {第,章},
    number = \chinese{chapter},
    format = \raggedright\heiti\zihao{2}\color{inkgray},
    beforeskip = 1.2em,
    afterskip = 2.0em,
  },
  section = {
    format = \heiti\zihao{4}\color{mastergreen},
    beforeskip = 1.6em,
    afterskip = 0.7em,
  },
}

\setcounter{tocdepth}{1}
\renewcommand{\contentsname}{本章目录}
\setlength{\parindent}{2em}
\setlength{\parskip}{0.3em}
\linespread{1.42}
\setlength{\emergencystretch}{3em}
\renewcommand{\arraystretch}{1.25}

\setlist[itemize]{leftmargin=2.2em, itemsep=0.22em, topsep=0.35em, parsep=0pt}
\setlist[enumerate]{leftmargin=2.2em, itemsep=0.22em, topsep=0.35em, parsep=0pt}

\newenvironment{evidence}{%
  \par\medskip\noindent\begin{minipage}{\linewidth}%
  \setlength{\parindent}{0pt}\small\color{inkgray}%
  \hrule height 0.6pt\vspace{0.55em}\ignorespaces
}{%
  \vspace{0.55em}\hrule height 0.6pt\end{minipage}\par\medskip
}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\color{headgray} 长寿的科学 · Masterpiece}
\fancyhead[R]{\small\color{headgray} 第一卷 · 第一章样章}
\fancyfoot[C]{\small\color{headgray}\thepage}
\renewcommand{\headrulewidth}{0.3pt}
\renewcommand{\headrule}{\hbox to\headwidth{\color{headgray}\leaders\hrule height \headrulewidth\hfill}}
\fancypagestyle{plain}{%
  \fancyhf{}%
  \fancyhead[L]{\small\color{headgray} 长寿的科学 · Masterpiece}%
  \fancyhead[R]{\small\color{headgray} 第一卷 · 第一章样章}%
  \fancyfoot[C]{\small\color{headgray}\thepage}%
  \renewcommand{\headrulewidth}{0.3pt}%
  \renewcommand{\headrule}{\hbox to\headwidth{\color{headgray}\leaders\hrule height \headrulewidth\hfill}}%
}

\begin{document}

\frontmatter
\pagestyle{plain}

\begin{titlepage}
  \thispagestyle{empty}
  \vspace*{2.0cm}
  \begin{center}
    {\color{mastergreen}\heiti\zihao{4} 长寿的科学}\\[0.35em]
    {\color{headgray}\small THE SCIENCE OF LONGEVITY · MASTERPIECE}\\[2.6cm]
    {\heiti\zihao{3} 第一卷}\\[0.45em]
    {\heiti\zihao{2} 细胞与分子：衰老如何发生}\\[2.8cm]
    {\heiti\zihao{1} 一个细胞的「退休」决定}\\[0.7em]
    {\large 第一章 · 样章}\\[3.0cm]
    {\large 样本 · 2026 年 12 月}
  \end{center}
  \vfill
  \begin{center}
    {\small\color{headgray} 本样章为 Masterpiece 文风与版式样本，不是最终出版稿，不构成医疗建议。}
  \end{center}
\end{titlepage}

\thispagestyle{empty}
\vspace*{1.6cm}
{\heiti\zihao{4} 关于这个样章}

\vspace{0.8em}
{\small
这是《长寿的科学》Masterpiece 第一卷《细胞与分子：衰老如何发生》的第一章样章。它与 Handbook 的关系不是「扩写同一章」，而是换一种讲法：从一个具体的实验现场出发，顺着「现象—机制—证据边界」的路径，把细胞衰老这件事拆开讲清楚。

\vspace{0.6em}
Handbook 第 8 章回答的是「细胞衰老是什么、目前有什么干预」；本样章要回答的是「一个细胞的退休决定是怎样被发现的，证据如何一步步建立，又在哪里断裂」。为此，正文保留实验细节与历史脉络，并在关键处插入「证据边界」框，提醒读者哪些结论来自体外细胞、哪些来自动物、哪些还只是推测。

\vspace{0.6em}
样章约 6,000 汉字，含 1 幅原创示意图、4 个证据边界框、20 条核心参考文献和 4 条延伸阅读。正式成卷前，本章仍需领域专家审读与事实核对；欢迎把阅读意见直接写进反馈。
}

\vfill
{\small\color{headgray} 生成脚本：\url{scripts/build_masterpiece_pdf.py}}\\[0.2em]
{\small\color{headgray} 正文：\url{masterpiece/vol1-cell-senescence/ch01-a-cell-retires.md}}

\clearpage
\tableofcontents
\clearpage

\mainmatter
\pagestyle{plain}

"""

POSTAMBLE = r"""
\end{document}
"""


def build() -> Path:
    md = CHAPTER.read_text(encoding="utf-8")
    body = convert_markdown(md, CHAPTER.parent)
    tex = PREAMBLE + body + "\n" + POSTAMBLE
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tex_path = OUT_DIR / "sample.tex"
    tex_path.write_text(tex, encoding="utf-8")

    for run in range(1, 4):
        proc = subprocess.run(
            ["xelatex", "-interaction=nonstopmode", "-halt-on-error", "-jobname=sample", tex_path.name],
            cwd=str(OUT_DIR), capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600,
        )
        print(f"xelatex pass {run}: exit={proc.returncode}")
        if proc.returncode != 0:
            log = (OUT_DIR / "sample.log").read_text(encoding="utf-8", errors="replace")
            errs = [ln for ln in log.splitlines() if ln.startswith("!") or "Error" in ln]
            print("\n".join(errs[-25:]) or log[-2500:])
            sys.exit(1)

    src = OUT_DIR / "sample.pdf"
    dst = OUT_DIR / PDF_NAME
    try:
        src.replace(dst)
    except PermissionError:
        alt = OUT_DIR / (dst.stem + "-new" + dst.suffix)
        if alt.exists():
            try:
                alt.unlink()
            except PermissionError:
                alt = OUT_DIR / (dst.stem + "-new2" + dst.suffix)
        shutil.move(str(src), str(alt))
        dst = alt
        print("Target PDF locked; saved new version to:", dst)
    print("PDF:", dst)
    try:
        import pymupdf
        doc = pymupdf.open(str(dst))
        print("Pages:", doc.page_count)
    except Exception as exc:
        print("(could not count pages)", exc)
    return dst


if __name__ == "__main__":
    build()
