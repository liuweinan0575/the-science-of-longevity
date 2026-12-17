# -*- coding: utf-8 -*-
"""Generate website/data/life.json and Appendix H from life_data.py.

Usage:
    python scripts/build_life.py
"""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import life_data as ld  # noqa: E402

SITE = ROOT / "website"
APPENDIX = ROOT / "content" / "zh-CN" / "appendices" / "H-a-life-from-cell-to-person.md"


def enrich():
    for lv in ld.LEVELS:
        for st in lv["stages"]:
            st.setdefault("keys", ld.STAGE_KEYS.get(lv["id"], {}).get(st["id"], []))
        for comp in ld.EXTRA_COMPONENTS.get(lv["id"], []):
            if not any(c["id"] == comp["id"] for c in lv["components"]):
                lv["components"].append(comp)


def validate():
    seen = set()
    for lv in ld.LEVELS:
        if lv["id"] in seen:
            raise SystemExit("Duplicate level id: " + lv["id"])
        seen.add(lv["id"])
        n_stage = len(lv["stages"])
        for comp in lv["components"]:
            if len(comp["features"]) != n_stage:
                raise SystemExit(
                    f"{lv['id']}/{comp['id']}: {len(comp['features'])} features vs {n_stage} stages"
                )


def build_json():
    data = {"meta": ld.META, "levels": ld.LEVELS}
    out = SITE / "data" / "life.json"
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return out


def build_appendix():
    lines = [
        "# 附录 H 一生：从细胞到人",
        "",
        "本附录把生命按层级拆开：**细胞 → 组织 → 器官 → 器官系统 → 人体**。每个层级都选取一个普通代表——普通体细胞（以成纤维细胞为例）、真皮结缔组织、心脏、循环系统和人体——描述它从形成到老年的生命阶段，并列出各个组成部件在不同阶段的特征。",
        "",
        "这些阶段是示意性的科普概括，不是严格的医学分期；具体到每个人，衰老的速度和表现会因遗传、生活方式和环境而不同。本附录不构成医疗建议。",
        "",
    ]
    for i, lv in enumerate(ld.LEVELS, 1):
        lines.append(f"## H.{i} {lv['name']}的一生：{lv['representative']}")
        lines.append("")
        lines.append(f"> {lv['tagline']}")
        lines.append("")
        lines.append(lv["intro"])
        lines.append("")
        lines.append("### 生命的阶段")
        lines.append("")
        for j, st in enumerate(lv["stages"], 1):
            lines.append(f"{j}. **{st['name']}（{st['label']}）**：{st['summary']}")
            for key in st.get("keys", []):
                lines.append(f"   - {key}")
        lines.append("")
        lines.append("### 组成部件与不同阶段的特征")
        lines.append("")
        for comp in lv["components"]:
            lines.append(f"**{comp['name']}** — {comp['desc']}")
            lines.append("")
            for st, feat in zip(lv["stages"], comp["features"]):
                lines.append(f"- **{st['name']}**：{feat}")
            lines.append("")
    APPENDIX.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return APPENDIX


def main():
    enrich()
    validate()
    j = build_json()
    a = build_appendix()
    print(f"Wrote {j.relative_to(ROOT)}")
    print(f"Wrote {a.relative_to(ROOT)}")
    print(f"Levels: {len(ld.LEVELS)}")


if __name__ == "__main__":
    main()
