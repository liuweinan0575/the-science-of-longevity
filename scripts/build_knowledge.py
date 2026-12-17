# -*- coding: utf-8 -*-
"""Build website/data/knowledge.json and Appendix F/G from knowledge_data.py.

Usage:
    python scripts/build_knowledge.py
"""
from pathlib import Path
import json
import sys
import urllib.parse

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import knowledge_data as kd  # noqa: E402

SITE = ROOT / "website"
CONTENT = ROOT / "content" / "zh-CN"
APPENDICES = CONTENT / "appendices"


def chapter_path_map():
    """Map chapter number -> HTML path relative to website root."""
    mapping = {}
    for f in sorted(CONTENT.glob("part*/[0-9][0-9]-*.md")):
        num = int(f.name[:2])
        rel = "read/" + f.parent.name + "/" + f.stem + ".html"
        mapping[num] = rel
    return mapping


def validate():
    cat_ids = {c["id"] for c in kd.CATEGORIES}
    concept_ids = [c["id"] for c in kd.CONCEPTS]
    if len(concept_ids) != len(set(concept_ids)):
        dup = sorted({i for i in concept_ids if concept_ids.count(i) > 1})
        raise SystemExit("Duplicate concept ids: " + ", ".join(dup))
    cset = set(concept_ids)
    for c in kd.CONCEPTS:
        if c["category"] not in cat_ids:
            raise SystemExit(f"Concept {c['id']}: unknown category {c['category']}")
        for r in c.get("related", []):
            if r not in cset:
                raise SystemExit(f"Concept {c['id']}: unknown related id {r}")
    topic_ids = {t["id"] for t in kd.TOPICS}
    pids = [p["id"] for p in kd.PAPERS]
    if len(pids) != len(set(pids)):
        dup = sorted({i for i in pids if pids.count(i) > 1})
        raise SystemExit("Duplicate paper ids: " + ", ".join(dup))
    for p in kd.PAPERS:
        if p["topic"] not in topic_ids:
            raise SystemExit(f"Paper {p['id']}: unknown topic {p['topic']}")
        if not p.get("concepts"):
            raise SystemExit(f"Paper {p['id']}: no concepts")
        for cid in p["concepts"]:
            if cid not in cset:
                raise SystemExit(f"Paper {p['id']}: unknown concept {cid}")
    return cset, pids


def build_data(concept_set, paper_ids):
    chapter_map = chapter_path_map()
    papers_by_concept = {cid: [] for cid in concept_ids(kd.CONCEPTS)}
    for p in kd.PAPERS:
        for cid in p["concepts"]:
            papers_by_concept[cid].append(p["id"])
    concepts = []
    for c in kd.CONCEPTS:
        item = dict(c)
        item.setdefault("graph", True)
        item["papers"] = papers_by_concept.get(c["id"], [])
        item["chapter_links"] = [
            {"label": f"第 {ch} 章", "path": chapter_map[ch]}
            for ch in c.get("chapters", []) if ch in chapter_map
        ]
        concepts.append(item)
    papers = []
    for p in kd.PAPERS:
        item = dict(p)
        if p.get("doi"):
            item["url"] = "https://doi.org/" + p["doi"]
        else:
            item["url"] = "https://pubmed.ncbi.nlm.nih.gov/?term=" + urllib.parse.quote(p["title"])
        papers.append(item)
    return {
        "meta": {
            "title": "The Science of Longevity — Knowledge Graph",
            "version": "0.1.0",
            "updated": "2026-12-17",
            "disclaimer": "本页为科普信息，不构成医疗建议。论文信息请以出版方页面为准。",
            "default_concept": "hallmarks",
        },
        "categories": kd.CATEGORIES,
        "topics": kd.TOPICS,
        "concepts": concepts,
        "papers": papers,
    }


def concept_ids(concepts):
    return [c["id"] for c in concepts]


def fmt_chapters(chs):
    if not chs:
        return ""
    if len(chs) == 1:
        return f"第 {chs[0]} 章"
    return "第 " + "、".join(str(x) for x in chs) + " 章"


def build_appendix_f():
    by_topic = {t["id"]: [] for t in kd.TOPICS}
    for p in kd.PAPERS:
        by_topic[p["topic"]].append(p)
    lines = [
        "# 附录 F 研究论文专题：各主题的关键论文与最新进展",
        "",
        "本附录按主题汇总本书各章涉及的代表性研究论文。选取标准以高水平期刊（如 Nature、Science、Cell、Cell Metabolism、Nature Aging、Nature Medicine、NEJM、The Lancet、JAMA 等）的里程碑论文、随机对照试验、系统综述和重要新近研究为主，并尽量覆盖 2023–2025 年的最新进展。",
        "",
        "论文按主题分组，组内按年份从新到旧排列。这不是穷尽的文献目录；更完整的引用见各章末尾的参考文献。配套网站的「知识图谱」页（`website/knowledge.html`）可以把概念连起来点击，按年份展开相关论文；每一章的网页也会自动列出本章难点概念并链接到附录 G 的词条。",
        "",
    ]
    for n, t in enumerate(kd.TOPICS, 1):
        lines.append(f"## F.{n} {t['title']}")
        lines.append("")
        lines.append(t["desc"])
        lines.append("")
        ps = sorted(by_topic[t["id"]], key=lambda p: (-p["year"], p["title"]))
        for p in ps:
            details = f", {p['details']}" if p.get("details") else ""
            title = p["title"]
            if not title.endswith((".", "?", "!")):
                title += "."
            lines.append(
                f"- **{p['year']}** — {p['authors']} ({p['year']}). {title} *{p['journal']}*{details}."
            )
        lines.append("")
    path = APPENDICES / "F-research-papers-by-topic.md"
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return path


def build_appendix_g():
    by_cat = {c["id"]: [] for c in kd.CATEGORIES}
    for c in kd.CONCEPTS:
        by_cat[c["category"]].append(c)
    name_by_id = {c["id"]: c["name"] for c in kd.CONCEPTS}
    lines = [
        "# 附录 G 难懂概念与术语解释",
        "",
        "本附录把全书各章出现的、日常不太常听说的术语和概念按主题汇总解释。每条给出英文名称、简明定义、相关章节与相关概念。正文中第一次遇到这些术语时，章节内容已经结合上下文做了说明；本附录提供一个可以集中查阅、快速回顾的「概念词典」。",
        "",
        "在配套网站上，每一章的页面顶部会自动列出「本章难点概念」，点击可跳到知识图谱页对应的概念词条；知识图谱把相关概念用连线连接起来，点击节点即可查看定义、相关概念、相关章节，并按年份展开相关的研究论文。",
        "",
    ]
    for n, cat in enumerate(kd.CATEGORIES, 1):
        lines.append(f"## G.{n} {cat['label']}")
        lines.append("")
        for c in by_cat[cat["id"]]:
            lines.append(f"### {c['name']}（{c['en']}）")
            lines.append("")
            lines.append(c["definition"])
            lines.append("")
            lines.append(f"- **相关章节**：{fmt_chapters(c.get('chapters', []))}")
            rels = [name_by_id[r] for r in c.get("related", []) if r in name_by_id]
            if rels:
                lines.append("- **相关概念**：" + "、".join(rels))
            lines.append("")
    path = APPENDICES / "G-glossary.md"
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return path


def main():
    cset, pids = validate()
    data = build_data(cset, pids)
    out_json = SITE / "data" / "knowledge.json"
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    out_js = SITE / "data" / "knowledge.js"
    out_js.write_text("window.KNOWLEDGE_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")
    f = build_appendix_f()
    g = build_appendix_g()
    print(f"Wrote {out_json.relative_to(ROOT)}")
    print(f"Wrote {out_js.relative_to(ROOT)}")
    print(f"Wrote {f.relative_to(ROOT)}")
    print(f"Wrote {g.relative_to(ROOT)}")
    print(f"Concepts: {len(kd.CONCEPTS)}, papers: {len(kd.PAPERS)}, topics: {len(kd.TOPICS)}")


if __name__ == "__main__":
    main()
