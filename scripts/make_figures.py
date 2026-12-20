# -*- coding: utf-8 -*-
"""Generate core conceptual figures for the Handbook (PNG, 200 dpi).

Usage:
    python scripts/make_figures.py
Outputs:
    assets/images/fig-*.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Wedge, FancyArrowPatch, Polygon
import matplotlib.font_manager as fm

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)

FONT_PATH = r"C:\Windows\Fonts\msyh.ttc"
FONT = fm.FontProperties(fname=FONT_PATH)
FONT_B = fm.FontProperties(fname=FONT_PATH, weight="bold")
# matplotlib needs a family name for rcParams fallback
fm.fontManager.addfont(FONT_PATH)
plt.rcParams["font.family"] = FONT.get_name()
plt.rcParams["axes.unicode_minus"] = False

GREEN = "#2f7d5b"
TEAL = "#3d8f8a"
AMBER = "#d98e2b"
RED = "#c85c4a"
NAVY = "#35506b"
GRAY = "#6b6b6b"
LIGHT = "#eef4ef"
CREAM = "#fbfaf6"
INK = "#26302b"
PALETTE = [GREEN, TEAL, AMBER, RED, NAVY]


def canvas(w=10, h=5.2, xlim=(0, 100), ylim=(0, 100)):
    fig, ax = plt.subplots(figsize=(w, h))
    fig.patch.set_facecolor("white")
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axis("off")
    return fig, ax


def rbox(ax, x, y, w, h, fc, ec="none", lw=1.2, r=1.6, alpha=1.0, z=2):
    box = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                         linewidth=lw, edgecolor=ec, facecolor=fc, alpha=alpha, zorder=z)
    ax.add_patch(box)
    return box


def txt(ax, x, y, s, size=12, color=INK, weight="normal", ha="center", va="center", **kw):
    fp = FONT_B if weight == "bold" else FONT
    return ax.text(x, y, s, fontproperties=fp, fontsize=size, color=color,
                   ha=ha, va=va, zorder=5, **kw)


def arrow(ax, x1, y1, x2, y2, color=GRAY, lw=1.8, style="-|>", ms=14, rad=0.0):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=ms,
                        linewidth=lw, color=color, zorder=4,
                        connectionstyle=f"arc3,rad={rad}")
    ax.add_patch(a)


def save(fig, name):
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight", facecolor="white", pad_inches=0.15)
    plt.close(fig)
    print("wrote", name)


# 1. Longevity vs healthy life expectancy
def fig_1_1():
    fig, ax = canvas(10, 3.6, (0, 100), (0, 100))
    ax.add_patch(Rectangle((8, 30), 84, 26, facecolor="#f0f0ec", edgecolor="none"))
    ax.add_patch(Rectangle((8, 30), 84 * 63.7 / 73.3, 26, facecolor=GREEN, edgecolor="none"))
    ax.add_patch(Rectangle((8 + 84 * 63.7 / 73.3, 30), 84 * 9.6 / 73.3, 26, facecolor=AMBER, edgecolor="none"))
    txt(ax, 8, 66, "预期寿命与健康预期寿命（2019 年全球估计）", size=17, weight="bold", ha="left")
    txt(ax, 42, 43, "健康预期寿命 63.7 岁", size=14, color="white", weight="bold")
    txt(ax, 93, 62, "9.6 年", size=11.5, color=AMBER, weight="bold")
    txt(ax, 8, 21, "出生时预期寿命 73.3 岁", size=12, color=INK, ha="left")
    txt(ax, 92, 18, "约 10 年处于疾病或失能状态", size=12, color=AMBER, ha="right", weight="bold")
    txt(ax, 8, 5, "数据：World Health Organization, World Health Statistics 2022（2019 年全球估计）。", size=9, color=GRAY, ha="left")
    save(fig, "fig-1-1-healthspan-gap.png")


# 2. Hallmarks of aging
def fig_2_1():
    fig, ax = canvas(10, 6.2, (0, 100), (0, 100))
    cols = [
        ("原发标志", ["基因组不稳定", "端粒磨损", "表观遗传改变", "蛋白质稳态丧失", "巨自噬障碍"], GREEN),
        ("拮抗标志", ["营养感应失调", "线粒体功能障碍", "细胞衰老"], AMBER),
        ("整合标志", ["干细胞耗竭", "细胞间通讯改变", "慢性炎症", "菌群失调"], TEAL),
    ]
    xs = [3, 36, 69]
    for (title, items, color), x in zip(cols, xs):
        rbox(ax, x, 78, 28, 13, color, r=1.2)
        txt(ax, x + 14, 84.5, title, size=15, color="white", weight="bold")
        for k, it in enumerate(items):
            y = 68 - k * 12.2
            rbox(ax, x, y, 28, 9.8, "#f7f7f3", ec=color, lw=1.3, r=1.2)
            ax.add_patch(Circle((x + 4.2, y + 4.9), 0.9, color=color, zorder=4))
            txt(ax, x + 6.8, y + 4.9, it, size=12.5, ha="left")
    txt(ax, 50, 6.5, "2013 年 9 个标志 → 2023 年 12 个：新增巨自噬障碍、慢性炎症、菌群失调", size=10.5, color=GRAY)
    txt(ax, 50, 1.8, "来源：López-Otín et al., Cell, 2013 & 2023；分组为示意。", size=8.5, color=GRAY)
    save(fig, "fig-2-1-hallmarks.png")


# 3. Compression of morbidity
def fig_3_1():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.3))
    fig.patch.set_facecolor("white")
    for ax, title in zip(axes, ["传统轨迹：带病生存多年", "发病率压缩：健康期更长，失能期更短"]):
        ax.set_xlim(20, 100)
        ax.set_ylim(0, 100)
        ax.set_title(title, fontproperties=FONT_B, fontsize=12.5, color=INK, pad=10)
        ax.set_xlabel("年龄（岁）", fontproperties=FONT, fontsize=10, color=GRAY)
        ax.set_ylabel("功能状态（示意）", fontproperties=FONT, fontsize=10, color=GRAY)
        for s in ["top", "right"]:
            ax.spines[s].set_visible(False)
        ax.tick_params(colors=GRAY, labelsize=9)
        ax.set_xticks([20, 40, 60, 80, 100])
        ax.set_yticks([0, 50, 100])
    # traditional
    ax = axes[0]
    ax.fill_between([20, 100], 0, 0, alpha=0)
    ax.plot([20, 50, 65, 75, 83, 90, 100], [96, 90, 80, 62, 38, 18, 6], color=GRAY, lw=3)
    ax.fill_between([65, 100], 0, [80, 6], color=RED, alpha=0.15)
    ax.axvline(65, color=RED, ls="--", lw=1.2)
    ax.text(66, 30, "疾病/失能期\n约 15–20 年", fontproperties=FONT, fontsize=10, color=RED)
    # compressed
    ax = axes[1]
    ax.plot([20, 55, 75, 86, 92, 96, 100], [96, 92, 86, 74, 52, 24, 6], color=GREEN, lw=3)
    ax.fill_between([86, 100], 0, [74, 6], color=AMBER, alpha=0.18)
    ax.axvline(86, color=AMBER, ls="--", lw=1.2)
    ax.text(99, 30, "疾病/失能期\n明显缩短", fontproperties=FONT, fontsize=10, color="#a86a12", ha="right")
    fig.text(0.5, -0.02, "概念示意，非真实数据；参考 Fries (1980) 与 Olshansky (2018)。", ha="center",
             fontproperties=FONT, fontsize=8.5, color=GRAY)
    fig.tight_layout()
    save(fig, "fig-3-1-compression.png")


# 4. Nutrient sensing
def fig_4_1():
    fig, ax = canvas(10, 4.8, (0, 100), (0, 100))
    txt(ax, 50, 92, "营养与能量状态：生长还是修复？", size=16, weight="bold")
    rbox(ax, 34, 73, 32, 10, NAVY, r=1.5)
    txt(ax, 50, 78, "细胞感知营养 / 能量水平", size=12.5, color="white", weight="bold")
    # left branch
    rbox(ax, 4, 38, 40, 26, "#fdf4e5", ec=AMBER, lw=1.5, r=1.5)
    txt(ax, 24, 56, "营养充足", size=13, weight="bold", color="#a86a12")
    txt(ax, 24, 49.5, "mTOR ↑、胰岛素/IGF-1 ↑", size=11, color=INK)
    txt(ax, 24, 43.5, "→ 生长、合成、增殖", size=10.5, color=GRAY)
    # right branch
    rbox(ax, 56, 38, 40, 26, LIGHT, ec=GREEN, lw=1.5, r=1.5)
    txt(ax, 76, 56, "能量短缺 / 运动", size=13, weight="bold", color=GREEN)
    txt(ax, 76, 49.5, "AMPK ↑、Sirtuins ↑", size=11, color=INK)
    txt(ax, 76, 43.5, "→ 修复、自噬、节能", size=10.5, color=GRAY)
    arrow(ax, 45, 73, 24, 65, color=AMBER, lw=2.2)
    arrow(ax, 55, 73, 76, 65, color=GREEN, lw=2.2)
    rbox(ax, 14, 11, 72, 16, "#f7f7f3", ec="#d5d5cd", lw=1.2, r=1.5)
    txt(ax, 50, 19, "关键不是「越抑制越好」，而是两类信号的平衡", size=12.5, weight="bold", color=INK)
    txt(ax, 50, 14.5, "长期过度抑制 mTOR 可能损害肌肉和免疫功能", size=10.5, color=GRAY)
    txt(ax, 50, 3, "示意：基于本章讨论的营养感应通路，简化了多条分支与交叉调控。", size=8.5, color=GRAY)
    save(fig, "fig-4-1-nutrient-sensing.png")


# 5. Fasting patterns
def fig_5_1():
    fig, ax = canvas(10, 5.2, (0, 100), (0, 100))
    txt(ax, 4, 93, "常见间歇性禁食模式（示意）", size=16, weight="bold", ha="left")
    # 16:8
    txt(ax, 4, 76, "16:8 限时进食", size=12, weight="bold", ha="left", color=INK)
    x0, w = 30, 64
    ax.add_patch(Rectangle((x0, 70), w, 9, facecolor="#e6e6df", edgecolor="none"))
    ax.add_patch(Rectangle((x0 + w * 12 / 24, 70), w * 8 / 24, 9, facecolor=GREEN, edgecolor="none"))
    txt(ax, x0 + w * 16 / 24, 74.5, "进食 8 小时", size=10, color="white", weight="bold")
    txt(ax, x0 + w * 6 / 24, 74.5, "禁食 16 小时", size=10, color=GRAY)
    ax.text(x0, 67, "0:00", fontproperties=FONT, fontsize=8, color=GRAY)
    ax.text(x0 + w / 2, 67, "12:00", fontproperties=FONT, fontsize=8, color=GRAY, ha="center")
    ax.text(x0 + w, 67, "24:00", fontproperties=FONT, fontsize=8, color=GRAY, ha="right")
    # 5:2
    txt(ax, 4, 48, "5:2 轻断食", size=12, weight="bold", ha="left", color=INK)
    days = ["一", "二", "三", "四", "五", "六", "日"]
    for i, d in enumerate(days):
        x = x0 + i * 9.2
        light = d in ("二", "五")
        rbox(ax, x, 41, 8.2, 10, AMBER if light else GREEN, r=1.0)
        txt(ax, x + 4.1, 46, d, size=11, color="white", weight="bold")
        txt(ax, x + 4.1, 38, "低热量" if light else "正常", size=8.5, color=GRAY)
    # alternate day
    txt(ax, 4, 23, "隔日禁食", size=12, weight="bold", ha="left", color=INK)
    for i, d in enumerate(days):
        x = x0 + i * 9.2
        light = i % 2 == 0
        rbox(ax, x, 16, 8.2, 10, "#c9d8ce" if light else GREEN, r=1.0)
        txt(ax, x + 4.1, 21, d, size=11, color=INK if light else "white", weight="bold")
        txt(ax, x + 4.1, 13, "禁食/极少" if light else "正常", size=8.5, color=GRAY)
    txt(ax, 4, 4, "禁食日并非完全不吃，具体热量与方案需个体化；用药者、孕哺期、青少年、体重过低或有进食障碍史者不宜自行尝试。", size=8.5, color=GRAY, ha="left")
    save(fig, "fig-5-1-fasting.png")


# 6. Evidence ladder
def fig_6_1():
    fig, ax = canvas(10, 5.4, (0, 100), (0, 100))
    txt(ax, 4, 94, "证据等级：从观察到随机对照", size=16, weight="bold", ha="left")
    levels = [
        ("A", "随机对照试验（RCT）及系统综述", "如：运动、地中海饮食、降压治疗", GREEN),
        ("B", "人体观察性研究（队列、病例对照）", "如：蓝区生活方式、睡眠时长与死亡风险", TEAL),
        ("C", "动物实验", "如：雷帕霉素在小鼠中延长寿命", AMBER),
        ("D", "机制研究、细胞或体外实验、理论推断", "如：NMN 升高 NAD+ 的细胞研究", "#b9803a"),
        ("E", "个案、经验之谈或传统说法", "如：名人推荐的「抗衰秘方」", GRAY),
    ]
    y = 78
    for lv, title, eg, color in levels:
        rbox(ax, 8, y - 4.5, 12, 10, color, r=1.2)
        txt(ax, 14, y + 0.5, lv, size=16, color="white", weight="bold")
        rbox(ax, 22, y - 4.5, 70, 10, "#f7f7f3", ec=color, lw=1.4, r=1.2)
        txt(ax, 25, y + 2.0, title, size=10.8, ha="left", weight="bold")
        txt(ax, 25, y - 2.4, eg, size=8.8, color=GRAY, ha="left")
        y -= 13.5
    txt(ax, 4, 3, "等级表示「主要证据层级」，不代表效果大小；A 级也不等于适合每个人。", size=9, color=GRAY, ha="left")
    save(fig, "fig-6-1-evidence-ladder.png")


# 7. Exercise week
def fig_7_1():
    fig, ax = canvas(10, 5.2, (0, 100), (0, 100))
    txt(ax, 4, 93, "一周运动处方示例：有氧 + 力量 + 平衡", size=15.5, weight="bold", ha="left")
    days = [
        ("周一", "快走 30 分钟\n+ 拉伸", TEAL),
        ("周二", "力量训练\n30 分钟", GREEN),
        ("周三", "快走或骑车\n40 分钟", TEAL),
        ("周四", "平衡 + 拉伸\n20 分钟", AMBER),
        ("周五", "力量训练\n30 分钟", GREEN),
        ("周六", "户外活动\n40–60 分钟", TEAL),
        ("周日", "休息或\n轻松散步", GRAY),
    ]
    for i, (d, s, c) in enumerate(days):
        x = 4 + i * 13.4
        rbox(ax, x, 32, 11.8, 44, c, r=1.4)
        txt(ax, x + 5.9, 69, d, size=12, color="white", weight="bold")
        txt(ax, x + 5.9, 52, s, size=9.2, color="white")
    rbox(ax, 4, 8, 92, 15, LIGHT, ec="#cfdcd2", r=1.2)
    txt(ax, 50, 19.5, "每周目标：150–300 分钟中等强度有氧 · 至少 2 次力量训练 · 老年人加 3 次平衡训练", size=10.5, weight="bold")
    txt(ax, 50, 13.5, "力量日可轮换：深蹲、俯卧撑、弹力带划船、臀桥、平板支撑。", size=9, color=GRAY)
    save(fig, "fig-7-1-exercise-week.png")


# 8. Plate model
def fig_8_1():
    fig, ax = canvas(7.2, 7.2, (0, 100), (0, 100))
    txt(ax, 50, 94, "一餐的「盘子模型」", size=17, weight="bold")
    cx, cy, r = 50, 46, 31
    ax.add_patch(Circle((cx, cy), r, facecolor="white", edgecolor="#d9d9d2", lw=2, zorder=1))
    # half veg/fruit
    ax.add_patch(Wedge((cx, cy), r, 90, 270, width=r, facecolor="#4f9a6a", edgecolor="white", lw=3, zorder=2))
    # quarter grains
    ax.add_patch(Wedge((cx, cy), r, 0, 90, width=r, facecolor=AMBER, edgecolor="white", lw=3, zorder=2))
    # quarter protein
    ax.add_patch(Wedge((cx, cy), r, 270, 360, width=r, facecolor=RED, edgecolor="white", lw=3, zorder=2))
    txt(ax, cx - r * 0.58, cy + 4, "½ 蔬菜\n+ 水果", size=11.5, color="white", weight="bold")
    txt(ax, cx + r * 0.42, cy + r * 0.48, "¼ 全谷物\n或薯类", size=10.5, color="white", weight="bold")
    txt(ax, cx + r * 0.42, cy - r * 0.52, "¼ 优质蛋白\n鱼禽蛋豆", size=10.5, color="white", weight="bold")
    txt(ax, 50, 8, "外加：少量健康植物油、坚果；饮料以白水或无糖茶为主", size=10.5, color=GRAY)
    txt(ax, 50, 2.5, "与地中海饮食、DASH 饮食的核心原则一致。", size=9, color=GRAY)
    save(fig, "fig-8-1-plate.png")


# 9. Sleep U-shape
def fig_9_1():
    fig, ax = plt.subplots(figsize=(9.5, 4.4))
    fig.patch.set_facecolor("white")
    import numpy as np
    x = np.linspace(4, 11, 300)
    y = 1.0 + 0.11 * (x - 7.5) ** 2 + 0.015 * (x - 7.5) ** 4
    ax.plot(x, y, color=NAVY, lw=3)
    ax.axvspan(7, 9, color=GREEN, alpha=0.12)
    ax.text(8, 3.0, "适宜区间\n7–9 小时", ha="center", fontproperties=FONT_B, fontsize=11, color=GREEN)
    ax.text(4.7, 1.6, "长期短睡\n（<6 小时）", ha="left", fontproperties=FONT, fontsize=10, color=GRAY)
    ax.text(10.8, 1.7, "长期长睡\n（>9 小时）", ha="right", fontproperties=FONT, fontsize=10, color=GRAY)
    ax.set_xlim(4, 11)
    ax.set_ylim(0, 4.0)
    ax.set_xlabel("每晚睡眠时长（小时）", fontproperties=FONT, fontsize=10.5, color=INK)
    ax.set_ylabel("健康风险（相对，示意）", fontproperties=FONT, fontsize=10.5, color=INK)
    ax.set_xticks([4, 5, 6, 7, 8, 9, 10, 11])
    ax.set_yticks([])
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#999")
    ax.tick_params(colors=GRAY, labelsize=9)
    ax.set_title("睡眠时长与健康风险：U 形关系（示意）", fontproperties=FONT_B, fontsize=13, color=INK)
    fig.text(0.5, -0.03, "注：示意曲线，综合观察性研究的总体趋势，并非精确剂量效应；个体需求存在差异。",
             ha="center", fontproperties=FONT, fontsize=8.5, color=GRAY)
    fig.tight_layout()
    save(fig, "fig-9-1-sleep-u.png")


# 10. Life stages
def fig_10_1():
    fig, ax = canvas(10, 4.8, (0, 100), (0, 100))
    txt(ax, 4, 93, "人生五阶段：从储备到照护", size=16, weight="bold", ha="left")
    stages = [
        ("20–35 岁", "储备期", "骨量、肌肉、心肺\n建立健康习惯", GREEN),
        ("35–50 岁", "转折期", "腰围、代谢风险\n力量训练成为必修", TEAL),
        ("50–65 岁", "管理期", "筛查前移\n慢病防控", AMBER),
        ("65–80 岁", "维护期", "肌肉、骨骼、认知\n防跌倒", "#b9803a"),
        ("80 岁以上", "衰弱期", "独立与尊严\n照护与生活质量", RED),
    ]
    for i, (age, stage, focus, c) in enumerate(stages):
        x = 3 + i * 19.2
        rbox(ax, x, 30, 17.6, 48, "#f7f7f3", ec=c, lw=1.8, r=1.5)
        rbox(ax, x, 64, 17.6, 14, c, r=1.5)
        txt(ax, x + 8.8, 73, age, size=12, color="white", weight="bold")
        txt(ax, x + 8.8, 67.5, stage, size=10, color="white")
        txt(ax, x + 8.8, 46, focus, size=9.3, color=INK)
        if i < 4:
            arrow(ax, x + 17.6, 54, x + 19.2, 54, color="#c9c9c0", lw=2.5, ms=11)
    rbox(ax, 3, 8, 94, 13, LIGHT, ec="#cfdcd2", r=1.2)
    txt(ax, 50, 14.5, "贯穿一生：不吸烟、规律运动、健康饮食、充足睡眠、社会连接、按时筛查", size=10.5, weight="bold")
    save(fig, "fig-10-1-life-stages.png")


# 11. Social determinants
def fig_11_1():
    fig, ax = canvas(10, 5.2, (0, 100), (0, 100))
    txt(ax, 4, 94, "健康的社会决定因素：从个人到社会", size=16, weight="bold", ha="left")
    rbox(ax, 14, 16, 78, 66, "#e8eef0", ec=NAVY, lw=1.5, r=2.0)
    txt(ax, 50, 74, "社会环境与政策：教育、收入、住房、医疗可及性、空气与食品环境", size=10.5, color=NAVY, weight="bold")
    rbox(ax, 22, 26, 62, 42, "#eef4ef", ec=TEAL, lw=1.5, r=1.8)
    txt(ax, 50, 60, "工作与生活条件：职业暴露、轮班、社区环境、社会支持", size=10.5, color="#2a6661", weight="bold")
    rbox(ax, 31, 35, 44, 20, "#fdf4e5", ec=AMBER, lw=1.5, r=1.5)
    txt(ax, 50, 50, "个人行为与心理", size=11, color="#a86a12", weight="bold")
    txt(ax, 50, 43, "吸烟、饮酒、饮食、运动、睡眠、压力", size=9.5, color=INK)
    txt(ax, 50, 38, "这些行为本身也受外层层层塑造", size=8.8, color=GRAY)
    txt(ax, 50, 10, "外层环境通过机会、压力与资源影响内层行为，而不是单向的「个人责任」。", size=10, color=GRAY)
    save(fig, "fig-11-1-social-determinants.png")


# 12. Evidence-risk matrix
def fig_12_1():
    fig, ax = canvas(10, 6.0, (0, 100), (0, 100))
    txt(ax, 4, 95, "抗衰干预的证据与风险定位（示意）", size=16, weight="bold", ha="left")
    x0, y0, w, h = 14, 14, 78, 70
    ax.add_patch(Rectangle((x0, y0), w, h, facecolor="#fafaf6", edgecolor="#cfcfc6", lw=1.2))
    ax.plot([x0 + w / 2, x0 + w / 2], [y0, y0 + h], color="#d8d8cf", lw=1, ls="--")
    ax.plot([x0, x0 + w], [y0 + h / 2, y0 + h / 2], color="#d8d8cf", lw=1, ls="--")
    ax.text(x0, y0 - 5, "证据强（A）", fontproperties=FONT, fontsize=10, color=GREEN, ha="left")
    ax.text(x0 + w, y0 - 5, "证据弱（E）", fontproperties=FONT, fontsize=10, color=GRAY, ha="right")
    ax.text(x0 - 2, y0 + h, "风险/代价高", fontproperties=FONT, fontsize=10, color=RED, ha="right", va="top")
    ax.text(x0 - 2, y0, "风险/代价低", fontproperties=FONT, fontsize=10, color=GREEN, ha="right", va="bottom")
    pts = [
        (0.08, 0.12, "不吸烟", GREEN), (0.18, 0.10, "规律运动", GREEN), (0.28, 0.14, "健康饮食", GREEN),
        (0.38, 0.10, "睡眠", GREEN), (0.16, 0.24, "疫苗/筛查", GREEN), (0.30, 0.28, "控制血压血糖", GREEN),
        (0.46, 0.38, "热量限制/轻断食", AMBER), (0.36, 0.56, "二甲双胍", AMBER),
        (0.52, 0.66, "NMN/NR", AMBER), (0.58, 0.80, "雷帕霉素", RED),
        (0.66, 0.62, "senolytics", RED), (0.70, 0.88, "生长激素", RED),
        (0.86, 0.78, "干细胞/年轻血浆", RED), (0.70, 0.34, "高价抗衰补剂", RED),
        (0.60, 0.28, "高压氧", AMBER), (0.52, 0.22, "桑拿", TEAL),
    ]
    # nudge some labels
    offsets = {
        "不吸烟": (0, 6.2), "规律运动": (0, -5.5), "健康饮食": (0, 6.2), "睡眠": (0, -5.5),
        "疫苗/筛查": (0, 6.2), "控制血压血糖": (-2, 6.2), "热量限制/轻断食": (0, 6.2),
        "二甲双胍": (0, 6.2), "NMN/NR": (0, 6.2), "雷帕霉素": (0, 6.2), "senolytics": (0, 6.2),
        "生长激素": (0, 6.2), "干细胞/年轻血浆": (0, -6.2), "高价抗衰补剂": (0, -6.2),
        "高压氧": (0, 6.2), "桑拿": (0, -5.5),
    }
    for px, py, label, color in pts:
        x = x0 + px * w
        y = y0 + py * h
        ax.add_patch(Circle((x, y), 1.1, color=color, zorder=5))
        dx, dy = offsets.get(label, (0, 4))
        ax.text(x + dx, y + dy, label, fontproperties=FONT, fontsize=8.8, color=INK, ha="center", va="center", zorder=6)
    txt(ax, 50, 3, "位置为基于证据等级与潜在风险的粗略示意，不是精确评分；不同产品、剂量和人群差异很大。", size=8.5, color=GRAY)
    save(fig, "fig-12-1-evidence-risk-matrix.png")


if __name__ == "__main__":
    fig_1_1(); fig_2_1(); fig_3_1(); fig_4_1(); fig_5_1(); fig_6_1()
    fig_7_1(); fig_8_1(); fig_9_1(); fig_10_1(); fig_11_1(); fig_12_1()
    print("done")
