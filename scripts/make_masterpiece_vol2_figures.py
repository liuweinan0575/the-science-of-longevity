# -*- coding: utf-8 -*-
"""Generate figures for Masterpiece Volume 2."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.font_manager as fm

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "masterpiece" / "vol2-diet-metabolism" / "assets"
OUT.mkdir(parents=True, exist_ok=True)
FONT_PATH = r"C:\Windows\Fonts\msyh.ttc"
fm.fontManager.addfont(FONT_PATH)
FONT = fm.FontProperties(fname=FONT_PATH)
FONT_B = fm.FontProperties(fname=FONT_PATH, weight="bold")
plt.rcParams["font.family"] = FONT.get_name()
GREEN="#2f7d5b"; TEAL="#3d8f8a"; AMBER="#d98e2b"; NAVY="#35506b"; GRAY="#6b6b6b"; INK="#26302b"; LIGHT="#eef4ef"

fig, ax = plt.subplots(figsize=(9.4, 5.0))
fig.patch.set_facecolor("white")
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

def box(x,y,w,h,fc,ec="none",text="",size=11,color=INK,weight="normal",lw=1.4,r=1.4):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",facecolor=fc,edgecolor=ec,linewidth=lw,zorder=2))
    if text:
        ax.text(x+w/2,y+h/2,text,fontproperties=(FONT_B if weight=="bold" else FONT),fontsize=size,color=color,ha="center",va="center",zorder=5,linespacing=1.5)

ax.text(50,94,"饮食与长寿的证据地图：吃多少、吃什么、什么时候吃",fontproperties=FONT_B,fontsize=14.5,color=INK,ha="center",va="center")

cols=[
 ("吃多少", "数量与能量平衡", "热量限制\n间歇性禁食\n体重管理", GREEN, 4),
 ("吃什么", "质量与食物结构", "地中海 / DASH / MIND\n全谷物、豆类、蔬果\n超加工食品", TEAL, 35.5),
 ("什么时候吃", "进食时间与节律", "限时进食\n生物钟与餐序\n禁食模拟饮食", AMBER, 67),
]
for title,sub,items,color,x in cols:
    box(x,48,29,36,"#f7f7f3",ec=color,lw=1.6,r=1.6)
    ax.add_patch(FancyBboxPatch((x,75),29,9,boxstyle="round,pad=0,rounding_size=1.4",facecolor=color,edgecolor="none",zorder=3))
    ax.text(x+14.5,79.5,title,fontproperties=FONT_B,fontsize=13,color="white",ha="center",va="center",zorder=4)
    ax.text(x+14.5,70,sub,fontproperties=FONT_B,fontsize=10,color=INK,ha="center",va="center",zorder=4)
    ax.text(x+14.5,59.5,items,fontproperties=FONT,fontsize=9.4,color="#4b5b51",ha="center",va="center",zorder=4,linespacing=1.6)
    ax.add_patch(FancyArrowPatch((x+14.5,48),(50,36.5),arrowstyle="-|>",mutation_scale=12,linewidth=1.4,color=color,zorder=3))

box(18,24,64,12,"#e8eef0",ec=NAVY,text="共同终点：体重与腰围 · 血糖/血脂/血压 · 长期健康结局",size=10.8,color=NAVY,weight="bold")
ax.text(50,15,"本卷路线：第2–4章 数量与时间  ·  第5–7章 食物质量  ·  第8–10章 整体模式与食物环境",fontproperties=FONT,fontsize=9.2,color=GRAY,ha="center",va="center")
ax.text(50,5,"注：三个维度相互交织，不是彼此独立的「开关」；箭头表示影响方向，不表示哪一个维度更重要。",fontproperties=FONT,fontsize=8,color=GRAY,ha="center",va="center")

fig.savefig(OUT/"fig-2-1-diet-evidence-map.png",dpi=200,bbox_inches="tight",facecolor="white",pad_inches=0.2)
plt.close(fig)
print("wrote fig-2-1-diet-evidence-map.png")
