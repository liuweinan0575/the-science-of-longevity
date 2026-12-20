# -*- coding: utf-8 -*-
"""Audit Handbook chapters (structure, length, citations, references).

Outputs:
    docs/handbook-audit.md
    docs/handbook-audit.json

Usage:
    python scripts/audit_handbook.py
"""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "zh-CN"
DOCS = ROOT / "docs"

YEAR_RE = r"(?:19|20)\d{2}"


def split_refs(text):
    if "## 参考文献" not in text:
        return []
    sec = text.split("## 参考文献", 1)[1]
    refs = []
    for line in sec.splitlines():
        line = line.strip()
        if line.startswith("- "):
            refs.append(line[2:].strip())
    return refs


def ref_key(ref):
    """Return (first-author surname lower, year) for matching."""
    clean = ref.replace("*", "")
    m = re.match(r"^(.*?)\s*\((\d{4})\)", clean)
    if not m:
        m = re.search(r"\((%s)\)" % YEAR_RE, clean)
        if not m:
            return None, None
        return clean.split(",")[0].strip().lower(), m.group(1)
    authors = m.group(1)
    year = m.group(2)
    first = authors.split(",")[0].strip()
    return first.lower(), year


def extract_citations(body):
    """Extract (surname, year) pairs from Chinese parenthetical citations."""
    cites = []
    for m in re.finditer(r"（([^（）]*?(?:19|20)\d{2}[^（）]*)）", body):
        inner = m.group(1)
        for piece in re.split(r"[；;]", inner):
            p = piece.strip()
            mm = re.match(r"^(.*?)[,，]\s*((?:(?:19|20)\d{2})(?:\s*[,，]\s*(?:19|20)\d{2})*)\s*$", p)
            if not mm:
                continue
            name_part = mm.group(1).strip()
            name_part = re.sub(r"\s*(et al\.?|等)$", "", name_part).strip()
            surname = re.split(r"[,，]", name_part)[0].strip().lower()
            if not surname or re.search(r"[\u4e00-\u9fff]", surname):
                continue
            for y in re.findall(r"(?:19|20)\d{2}", mm.group(2)):
                cites.append((surname, y))
    return cites


def audit_chapter(path):
    text = path.read_text(encoding="utf-8")
    body, _, _ = text.partition("## 参考文献")
    cjk = len(re.findall(r"[\u4e00-\u9fff]", text))
    lines = text.splitlines()
    title = next((l[2:].strip() for l in lines if l.startswith("# ")), path.stem)
    h2 = [l[3:].strip() for l in lines if l.startswith("## ")]
    refs = split_refs(text)
    cites = extract_citations(body)
    ref_keys = set()
    ref_dupes = []
    seen_full = set()
    for r in refs:
        k = ref_key(r)
        if k[0] and k[1]:
            ref_keys.add(k)
        norm = re.sub(r"\s+", " ", r.replace("*", "").lower()).strip()
        if norm in seen_full:
            ref_dupes.append(k)
        seen_full.add(norm)
    cite_keys = set(cites)
    # match loosely: surname prefix equality or substring
    def same(a, b):
        if not a or not b:
            return False
        return a == b or a in b or b in a or a.split()[0] == b.split()[0]

    unmatched = []
    for s, y in sorted(cite_keys):
        if not any(same(s, rs) and y == ry for rs, ry in ref_keys):
            unmatched.append(f"{s} ({y})")
    uncited = []
    for rs, ry in sorted(ref_keys):
        if not any(same(cs, rs) and cy == ry for cs, cy in cite_keys):
            uncited.append(f"{rs} ({ry})")

    tables = sum(1 for l in lines if l.startswith("|"))
    flags = []
    if cjk < 1200:
        flags.append("偏短(<1200汉字)")
    if len(refs) < 4:
        flags.append("参考文献偏少(<4)")
    if "本章要点" not in h2:
        flags.append("缺本章要点")
    if not any(h.startswith("参考文献") for h in h2):
        flags.append("缺参考文献")
    if unmatched:
        flags.append("正文引用未匹配到参考文献")
    if ref_dupes:
        flags.append("参考文献重复")
    # non-numbered H2 in numbered chapters (excluding 本章要点/参考文献)
    end_modules = ("本章要点", "常见误区", "行动清单")
    bad_h2 = [h for h in h2 if h not in end_modules and not h.startswith("参考文献") and not re.match(r"^\d+\.\d+", h)]
    if bad_h2:
        flags.append("小节标题编号不规范")

    return {
        "file": str(path.relative_to(CONTENT)).replace("\\", "/"),
        "title": title,
        "cjk": cjk,
        "h2": len(h2),
        "refs": len(refs),
        "citations": len(cites),
        "unmatched": unmatched,
        "uncited": uncited,
        "ref_dupes": ["%s (%s)" % k for k in ref_dupes],
        "tables": tables,
        "flags": flags,
    }


def main():
    files = sorted(CONTENT.glob("part*/[0-9][0-9]-*.md"))
    rows = [audit_chapter(f) for f in files]
    DOCS.mkdir(exist_ok=True)
    (DOCS / "handbook-audit.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")

    out = []
    out.append("# Handbook 审计表（自动生成）\n")
    out.append("> 由 `scripts/audit_handbook.py` 生成；逐章检查长度、结构、参考文献与正文引用匹配情况，供精修优先级参考。\n")
    out.append("## 汇总\n")
    out.append(f"- 章节数：{len(rows)}")
    out.append(f"- 平均汉字数：{sum(r['cjk'] for r in rows) / len(rows):.0f}")
    out.append(f"- 平均参考文献：{sum(r['refs'] for r in rows) / len(rows):.1f}")
    out.append(f"- 偏短章（<1200 汉字）：{sum(1 for r in rows if r['cjk'] < 1200)}")
    out.append(f"- 参考文献偏少（<4 条）：{sum(1 for r in rows if r['refs'] < 4)}")
    out.append(f"- 有未匹配正文引用的章：{sum(1 for r in rows if r['unmatched'])}")
    out.append(f"- 含延伸阅读条目（正文未直接引用）的章：{sum(1 for r in rows if r['uncited'])}")
    out.append("")
    out.append("## 逐章审计\n")
    out.append("| 章节 | 汉字 | 小节 | 文献 | 正文引用 | 未匹配引用 | 未引用文献 | 标记 |")
    out.append("|---|---:|---:|---:|---:|---|---|---|")
    for r in rows:
        um = "；".join(r["unmatched"][:4]) + ("…" if len(r["unmatched"]) > 4 else "")
        un = "；".join(r["uncited"][:4]) + ("…" if len(r["uncited"]) > 4 else "")
        flags = "；".join(r["flags"])
        out.append(f"| {r['title']} | {r['cjk']} | {r['h2']} | {r['refs']} | {r['citations']} | {um} | {un} | {flags} |")

    # priority list
    out.append("\n## 优先精修清单\n")
    priority = sorted(rows, key=lambda r: (r["cjk"], r["refs"]))[:15]
    for r in priority:
        out.append(f"- {r['title']}（{r['cjk']} 汉字，{r['refs']} 条文献）" + (" — " + "；".join(r["flags"]) if r["flags"] else ""))

    (DOCS / "handbook-audit.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote docs/handbook-audit.md/json for {len(rows)} chapters")


if __name__ == "__main__":
    main()
