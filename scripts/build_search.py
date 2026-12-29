# -*- coding: utf-8 -*-
"""Build a static full-text search index for the website.

Writes website/data/search.js with window.SEARCH_INDEX so the search page works
from file:// and GitHub Pages without a server.

Usage:
    python scripts/build_search.py
"""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "zh-CN"
MP = ROOT / "masterpiece"
SITE = ROOT / "website"

MP_PART = {
    "vol1-cell-senescence": "Masterpiece · 第一卷 细胞衰老",
    "vol2-diet-metabolism": "Masterpiece · 第二卷 饮食与代谢",
    "vol3-drugs-and-frontiers": "Masterpiece · 第三卷 药物与前沿",
    "vol4-body-in-use": "Masterpiece · 第四卷 身体的使用",
    "vol5-lifecourse-health": "Masterpiece · 第五卷 一生的健康",
    "vol6-society-longevity": "Masterpiece · 第六卷 长寿的社会",
    "vol7-tools-data": "Masterpiece · 第七卷 工具与数据",
    "vol8-organ-aging": "Masterpiece · 第八卷 器官衰老",
    "vol9-measuring-aging": "Masterpiece · 第九卷 测量衰老",
    "vol10-comparative-biology": "Masterpiece · 第十卷 比较生物学",
}

PART_TITLES = {
    "part1-aging-mechanisms": "第一篇 衰老的机制",
    "part2-anti-aging-approaches": "第二篇 抗衰老的常见思路",
    "part3-how-to-live-longer": "第三篇 如何长寿",
    "part4-age-specific-strategies": "第四篇 不同年龄层的策略",
    "part5-wealth-and-longevity": "第五篇 富人与普通人",
    "part6-blue-zones": "第六篇 全球长寿村",
}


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
    if MP.exists():
        for vol in sorted(MP.glob("vol*-*")):
            files.extend(sorted(vol.glob("ch[0-9][0-9]-*.md")))
    return files


def out_url(f: Path) -> str:
    if MP in f.parents:
        rel = f.relative_to(MP)
        return f"masterpiece/{rel.parts[0]}/{f.stem}.html"
    rel = f.relative_to(CONTENT)
    if rel.as_posix() == "00-preface.md":
        return "read/00-preface.html"
    if rel.as_posix() == "00-introduction.md":
        return "read/00-introduction.html"
    if rel.as_posix() == "90-conclusion.md":
        return "read/90-conclusion.html"
    if rel.parts[0] in PART_TITLES:
        return f"read/{rel.parts[0]}/{rel.stem}.html"
    if rel.parts[0] == "appendices":
        return f"read/appendices/{rel.stem}.html"
    return f"read/{rel.stem}.html"


def part_label(f: Path) -> str:
    if MP in f.parents:
        rel = f.relative_to(MP)
        return MP_PART.get(rel.parts[0], "Masterpiece")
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


def plain(md: str) -> str:
    md = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", md)
    md = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", md)
    md = re.sub(r"^\s*\|.*$", lambda m: m.group(0).replace("|", " "), md, flags=re.M)
    md = md.replace("**", "").replace("*", "")
    md = re.sub(r"`([^`]*)`", r"\1", md)
    md = re.sub(r"^\s*-\s+", "", md, flags=re.M)
    md = re.sub(r"\s+", " ", md)
    return md.strip()


def parse_file(f: Path):
    text = f.read_text(encoding="utf-8")
    lines = text.splitlines()
    title = next((l[2:].strip() for l in lines if l.startswith("# ")), f.stem)
    url = out_url(f)
    label = part_label(f)
    sections = []
    cur_h = ""
    buf = []
    for line in lines:
        if line.startswith("# "):
            continue
        if line.startswith("## "):
            if cur_h or buf:
                body = plain("\n".join(buf))
                if body:
                    sections.append((cur_h or title, body))
            cur_h = line[3:].strip()
            buf = []
        else:
            buf.append(line)
    if cur_h or buf:
        body = plain("\n".join(buf))
        if body:
            sections.append((cur_h or title, body))
    out = []
    for h, body in sections:
        out.append({"t": title, "h": h, "p": label, "u": url, "s": body})
    return out


def main():
    items = []
    for f in collect_files():
        items.extend(parse_file(f))
    data_dir = SITE / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(items, ensure_ascii=False, separators=(",", ":"))
    (data_dir / "search.json").write_text(payload, encoding="utf-8")
    (data_dir / "search.js").write_text("window.SEARCH_INDEX = " + payload + ";\n", encoding="utf-8")
    print(f"indexed {len(items)} sections; search.js {len(payload) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
