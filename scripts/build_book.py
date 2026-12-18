# -*- coding: utf-8 -*-
"""Merge all chapters of one language into build/<lang>/full-book.md.

Usage:
    python scripts/build_book.py          # defaults to zh-CN
    python scripts/build_book.py en
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent

TITLES = {
    "zh-CN": "长寿的科学：从衰老机制到抗衰实践",
    "en": "The Science of Longevity: From Aging Mechanisms to Anti-Aging Practice",
}


def collect_files(lang_dir: Path):
    files = []
    preface = lang_dir / "00-preface.md"
    if preface.exists():
        files.append(preface)
    intro = lang_dir / "00-introduction.md"
    if intro.exists():
        files.append(intro)
    for part in sorted(lang_dir.glob("part*-*")):
        files.extend(sorted(part.glob("[0-9][0-9]-*.md")))
    conclusion = lang_dir / "90-conclusion.md"
    if conclusion.exists():
        files.append(conclusion)
    appendices = lang_dir / "appendices"
    if appendices.exists():
        files.extend(sorted(appendices.glob("[A-Z]-*.md")))
    return files


def main():
    lang = sys.argv[1] if len(sys.argv) > 1 else "zh-CN"
    lang_dir = ROOT / "content" / lang
    if not lang_dir.exists():
        raise SystemExit(f"Language directory not found: {lang_dir}")

    files = collect_files(lang_dir)
    if not files:
        raise SystemExit(f"No Markdown chapter files found in {lang_dir}")

    parts = [f"# {TITLES.get(lang, lang)}"]
    for f in files:
        parts.append(f.read_text(encoding="utf-8").strip())

    out_text = "\n\n---\n\n".join(parts) + "\n"
    out_path = ROOT / "build" / lang / "full-book.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out_text, encoding="utf-8")

    cjk = len(re.findall(r"[一-鿿]", out_text))
    print(f"Merged {len(files)} files for {lang} -> {out_path.relative_to(ROOT)}")
    print(f"Total characters: {len(out_text)}  (CJK: {cjk})")


if __name__ == "__main__":
    main()
