# -*- coding: utf-8 -*-
"""Sort chapter reference lists alphabetically (stable, content-neutral apart from order).

Usage:
    python scripts/normalize_refs.py
"""
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "zh-CN"


def sort_key(ref: str):
    text = ref.replace("*", "")
    # strip accents for Latin sorting
    norm = unicodedata.normalize("NFKD", text)
    norm = "".join(c for c in norm if not unicodedata.combining(c)).lower()
    # Chinese entries after Latin entries
    first = norm[:1]
    bucket = 1 if "\u4e00" <= first <= "\u9fff" else 0
    return (bucket, norm)


def process(path: Path):
    text = path.read_text(encoding="utf-8")
    if "## 参考文献" not in text:
        return False
    head, sep, tail = text.partition("## 参考文献")
    lines = tail.splitlines()
    refs = []
    rest = []
    for line in lines:
        if line.strip().startswith("- "):
            refs.append(line.strip())
        elif line.strip():
            rest.append(line)
    if len(refs) < 2:
        return False
    sorted_refs = sorted(refs, key=sort_key)
    if sorted_refs == refs:
        return False
    new_tail = "\n\n" + "\n".join(sorted_refs) + "\n"
    path.write_text(head + sep + new_tail, encoding="utf-8")
    return True


def main():
    changed = 0
    for f in sorted(CONTENT.glob("part*/[0-9][0-9]-*.md")):
        if process(f):
            changed += 1
            print("sorted", f.name)
    print(f"updated {changed} chapters")


if __name__ == "__main__":
    main()
