# -*- coding: utf-8 -*-
"""Generate website/plan.html and sync the Todolist section in README.md / README.zh-CN.md.

Usage:
    python scripts/build_plan.py

Progress overrides live in website/data/plan_status.json:
    {"chapters": {"1": "doing"}, "appendices": {"E": "done"}}
status values: todo | doing | done
"""
from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "zh-CN"
SITE = ROOT / "website"
STATUS_FILE = SITE / "data" / "plan_status.json"
REPO_URL = "https://github.com/liuweinan0575/the-science-of-longevity"

PART_TITLES = {
    "part1-aging-mechanisms": ("第一篇", "衰老的机制：身体是如何一点点变老的"),
    "part2-anti-aging-approaches": ("第二篇", "抗衰老的常见思路：哪些有证据，哪些是传说"),
    "part3-how-to-live-longer": ("第三篇", "如何长寿：有证据支持的长寿之道"),
    "part4-age-specific-strategies": ("第四篇", "不同年龄层的抗衰与长寿策略"),
    "part5-wealth-and-longevity": ("第五篇", "富人与普通人：抗衰老的阶层差异"),
    "part6-blue-zones": ("第六篇", "全球长寿村：他们为什么活得久"),
}

STATUS_LABEL = {"todo": "待办", "doing": "进行中", "done": "已完成"}
STATUS_MARK = {"todo": "⬜ 待办", "doing": "🟡 进行中", "done": "✅ 已完成"}


def h1_of(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def load_status():
    if STATUS_FILE.exists():
        d = json.loads(STATUS_FILE.read_text(encoding="utf-8"))
    else:
        d = {}
    return d.get("chapters", {}), d.get("appendices", {})


def collect():
    parts = []
    for part_dir, (num, ptitle) in PART_TITLES.items():
        chapters = []
        for f in sorted((CONTENT / part_dir).glob("[0-9][0-9]-*.md")):
            n = int(f.name[:2])
            chapters.append({
                "num": n,
                "title": h1_of(f),
                "path": f"read/{part_dir}/{f.stem}.html",
            })
        parts.append({"id": part_dir, "num": num, "title": ptitle, "chapters": chapters})
    appendices = []
    for f in sorted((CONTENT / "appendices").glob("[A-Z]-*.md")):
        appendices.append({
            "letter": f.name[0],
            "title": h1_of(f),
            "path": f"read/appendices/{f.stem}.html",
        })
    return parts, appendices


def st(overrides, key):
    v = overrides.get(str(key), "todo")
    return v if v in ("todo", "doing", "done") else "todo"


def build_readme_block(parts, appendices, ch_ov, ap_ov):
    ch_total = sum(len(p["chapters"]) for p in parts)
    ch_ref = sum(1 for p in parts for c in p["chapters"] if st(ch_ov, c["num"]) == "done")
    ap_ref = sum(1 for a in appendices if st(ap_ov, a["letter"]) == "done")
    lines = [
        "<!-- TODOLIST:START -->",
        "## Todolist / 写作计划",
        "",
        "> 与网站「写作计划」页面（`website/plan.html`）同步。",
        "> 流程：中文初稿 ✅ → 逐章精修（Handbook v0.2）✅ → 中译英（zh → en）⬜。",
        "",
        f"- [x] 中文初稿完成：{ch_total} 章 + {len(appendices)} 个附录",
        f"- [{'x' if ch_ref == ch_total else ' '}] 逐章精修：{ch_ref} / {ch_total} 章",
        f"- [{'x' if ap_ref == len(appendices) else ' '}] 附录精修：{ap_ref} / {len(appendices)} 篇",
        f"- [ ] 中译英（zh → en）：0 / {ch_total} 章（全部精修完成后开始）",
        "",
        "### 版本路线：Handbook（简化版）→ Masterpiece（巨作版）",
        "",
        "- [x] **Handbook v0.1**：52 章 + 8 个附录的简化版，定位为总纲、索引与公众版。",
        "- [x] **Handbook v0.2（当前）**：统一章末体例（要点/误区/行动清单/参考文献与延伸阅读）、扩充 19 个短章、新增 12 幅核心图、253 条文献补 DOI、网站全文搜索。",
        "- [ ] **中译英（zh → en）**：逐章精修完成后启动，并同步网站。",
        "- [ ] **Masterpiece 规划**：在 Handbook 基础上扩写为多卷本巨作；每个核心知识点可扩展为一卷甚至一本书（如细胞衰老、热量限制与轻断食、运动与长寿、蓝区与长寿村、NAD+ 等）。",
        "  - [ ] 确定 Masterpiece 的定位、读者、卷册结构与发布形式（建议 6–8 卷：衰老机制、抗衰干预、长寿实践、全生命周期、社会与长寿村、论文与概念、平台与可视化）",
        "  - [ ] 制定 Handbook 与 Masterpiece 的差异规范（深度、叙事、证据、图表、审校、版式）",
        "  - [ ] 选择 1 个试点卷（如「细胞衰老」或「热量限制与轻断食」）先做样章",
        "  - [ ] 建立共享资料库、引用库与知识图谱，Handbook ↔ Masterpiece 双向关联",
        "  - [ ] 分卷撰写、专家审读、版本冻结（一卷一卷发布）",
        "  - [ ] 网站增加 Masterpiece 阅读区与版本切换",
        "",
        "| 章节 | 精修 | 中译英 |",
        "|---|---|---|",
    ]
    for p in parts:
        for c in p["chapters"]:
            r = st(ch_ov, c["num"])
            t = st(ch_ov, c["num"])  # translation starts only after refine; placeholder todo
            lines.append(f"| {c['title']} | {STATUS_MARK[r]} | {STATUS_MARK['todo']} |")
    for a in appendices:
        r = st(ap_ov, a["letter"])
        lines.append(f"| {html.escape(a['title'])} | {STATUS_MARK[r]} | {STATUS_MARK['todo']} |")
    lines.append("<!-- TODOLIST:END -->")
    return "\n".join(lines)


def update_readme(path: Path, block: str, marker: str):
    text = path.read_text(encoding="utf-8")
    if "<!-- TODOLIST:START -->" in text and "<!-- TODOLIST:END -->" in text:
        text = re.sub(r"<!-- TODOLIST:START -->.*?<!-- TODOLIST:END -->", block, text, flags=re.S)
    else:
        if marker in text:
            text = text.replace(marker, block + "\n\n" + marker, 1)
        else:
            text = text.rstrip() + "\n\n" + block + "\n"
    path.write_text(text, encoding="utf-8")


def badge(status):
    return f'<span class="status-badge status-{status}">{STATUS_LABEL[status]}</span>'


def build_plan_html(parts, appendices, ch_ov, ap_ov):
    ch_total = sum(len(p["chapters"]) for p in parts)
    ch_ref = sum(1 for p in parts for c in p["chapters"] if st(ch_ov, c["num"]) == "done")
    ch_doing = sum(1 for p in parts for c in p["chapters"] if st(ch_ov, c["num"]) == "doing")
    ap_ref = sum(1 for a in appendices if st(ap_ov, a["letter"]) == "done")

    def stage_card(n, title, desc, status, extra=""):
        return (f'<div class="plan-stage plan-stage-{status}"><span class="plan-stage-no">0{n}</span>'
                f'<h3>{html.escape(title)}</h3><p>{html.escape(desc)}</p>{extra}</div>')

    stage1 = stage_card(1, "中文初稿", f"已完成 · {ch_total} 章 + {len(appendices)} 个附录", "done")
    stage2 = stage_card(2, "逐章精修", f"已完成 {ch_ref} / {ch_total} 章 · 进行中 {ch_doing}", "doing" if (ch_ref or ch_doing) else "todo")
    trans_note = "" if ch_ref == ch_total else '<p class="plan-stage-note">全部精修完成后开始</p>'
    stage3 = stage_card(3, "中译英（zh → en）", f"已完成 0 / {ch_total} 章", "todo", trans_note)

    part_html = []
    for p in parts:
        rows = []
        for c in p["chapters"]:
            r = st(ch_ov, c["num"])
            rows.append(
                f'<tr><td><a href="{c["path"]}">{html.escape(c["title"])}</a></td>'
                f"<td>{badge(r)}</td><td>{badge('todo')}</td></tr>"
            )
        part_html.append(
            f'<section class="plan-part"><h2><span class="plan-part-no">{html.escape(p["num"])}</span><span class="plan-part-title">{html.escape(p["title"])}</span></h2>'
            '<table class="plan-table"><colgroup><col><col style="width:112px"><col style="width:112px"></colgroup>'
            '<thead><tr><th>章节</th><th class="plan-status-col">精修</th><th class="plan-status-col">中译英</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></section>'
        )
    ap_rows = []
    for a in appendices:
        r = st(ap_ov, a["letter"])
        ap_rows.append(
            f'<tr><td><a href="{a["path"]}">附录 {a["letter"]}　{html.escape(a["title"][5:].strip())}</a></td>'
            f"<td>{badge(r)}</td><td>{badge('todo')}</td></tr>"
        )
    ap_html = (
        '<section class="plan-part"><h2><span class="plan-part-no">附录</span><span class="plan-part-title">健康寿命与参考资料</span></h2>'
        '<table class="plan-table"><colgroup><col><col style="width:112px"><col style="width:112px"></colgroup>'
        '<thead><tr><th>附录</th><th class="plan-status-col">精修</th><th class="plan-status-col">中译英</th></tr></thead>'
        f'<tbody>{"".join(ap_rows)}</tbody></table></section>'
    )

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>写作计划 — 长寿的科学</title>
  <meta name="description" content="《长寿的科学》写作计划：逐章精修 → 中译英，与 README.md 的 Todolist 同步。">
  <link rel="stylesheet" href="assets/style.css">
</head>
<body class="plan-page">
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="index.html" aria-label="长寿的科学 首页">
        <span class="brand-mark" aria-hidden="true">寿</span>
        <span class="brand-text">
          <strong>长寿的科学</strong>
          <small>The Science of Longevity</small>
        </span>
      </a>
      <nav class="nav" aria-label="主导航">
        <a href="index.html">首页</a>
        <a href="read/index.html">Handbook</a>
        <a href="masterpiece/index.html">Masterpiece</a>
        <a href="bluezones.html">长寿地图</a>
        <a href="life.html">一生</a>
        <a href="map.html">自律一周</a>
        <a href="knowledge.html">知识图谱</a>
        <a href="search.html">搜索</a>
        <a href="plan.html" class="active">写作计划</a>
        <a href="index.html#support">支持</a>
        <a href="{REPO_URL}" target="_blank" rel="noopener">GitHub</a>
      </nav>
    </div>
  </header>

  <main class="plan-main">
    <div class="container">
      <header class="map-header">
        <p class="eyebrow">Writing Plan</p>
        <h1>写作计划</h1>
        <p class="lead">当前进度：Handbook v0.2 精修版已完成 → 中译英（zh → en）。本页与 <a href="{REPO_URL}/blob/main/README.md">README.md 的 Todolist</a> 同步。</p>
      </header>

      <section class="plan-stages" aria-label="总体阶段">
        {stage1}
        {stage2}
        {stage3}
      </section>

      <p class="plan-note">
        <strong>精修范围：</strong>逐章核对事实、术语与引用、表述与难度概念，统一体例与证据等级；精修完成后再启动英文翻译（当前仅中译英），英文版保持与中文版相同的文件路径与章节结构。
      </p>

      <section class="plan-roadmap" aria-label="版本路线">
        <h2>版本路线：Handbook（简化版）→ Masterpiece（巨作版）</h2>
        <div class="roadmap-grid">
          <div class="roadmap-card current">
            <span>V0.2</span>
            <h3>Handbook（精修版）</h3>
            <p>当前版本：52 章 + 8 个附录 + 12 幅核心图 + 全文搜索，定位为总纲、索引与公众版。</p>
          </div>
          <div class="roadmap-card">
            <span>V0.3</span>
            <h3>中译英与持续精修</h3>
            <p>中译英（zh → en）→ 多语言与网站同步 → 按读者反馈持续修订。</p>
          </div>
          <div class="roadmap-card">
            <span>V2</span>
            <h3>Masterpiece（巨作版）</h3>
            <p>在 Handbook 基础上扩写为多卷本巨作；每个核心知识点可扩展为一卷甚至一本书。</p>
          </div>
        </div>
        <ul class="roadmap-list">
          <li>✅ 已完成 Handbook v0.2：统一章末体例、扩充 19 个短章、新增 12 幅图、253 条文献补 DOI、全文搜索与版本标识。</li>
          <li>✅ 已建立 Masterpiece 知识单元表与 7 卷结构；第一至第三卷（《细胞衰老》《饮食、代谢与长寿》《药片、分子与前沿疗法》）各完成十章初稿，网站 <a href="masterpiece/index.html">Masterpiece 专区</a> 已由 Python 自动生成。</li>
          <li>确定 Masterpiece 的定位、读者、卷册结构与发布形式（建议 6–8 卷：衰老机制、抗衰干预、长寿实践、全生命周期、社会与长寿村、论文与概念、平台与可视化）。</li>
          <li>制定 Handbook 与 Masterpiece 的差异规范（深度、叙事、证据、图表、审校、版式）。</li>
          <li>选择 1 个试点卷（如「细胞衰老」或「热量限制与轻断食」）先做样章。</li>
          <li>建立共享资料库、引用库与知识图谱，Handbook ↔ Masterpiece 双向关联。</li>
          <li>分卷撰写、专家审读、版本冻结（一卷一卷发布）。</li>
          <li>网站增加 Masterpiece 阅读区与版本切换。</li>
        </ul>
      </section>

      {''.join(part_html)}
      {ap_html}
    </div>
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <p>长寿的科学：从衰老机制到抗衰实践 · Handbook v0.2</p>
      <p class="muted">本书为科普读物，不构成医疗建议。 · <a href="index.html#support">支持这本书</a></p>
    </div>
  </footer>
</body>
</html>
"""


def main():
    parts, appendices = collect()
    ch_ov, ap_ov = load_status()
    block = build_readme_block(parts, appendices, ch_ov, ap_ov)
    update_readme(ROOT / "README.md", block, "## Roadmap")
    update_readme(ROOT / "README.zh-CN.md", block, "## 后续")
    out = SITE / "plan.html"
    out.write_text(build_plan_html(parts, appendices, ch_ov, ap_ov), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)} and synced README todolists")


if __name__ == "__main__":
    main()
