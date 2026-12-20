# -*- coding: utf-8 -*-
"""Generate figures for the Masterpiece pilot volume."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.font_manager as fm

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "masterpiece" / "vol1-cell-senescence" / "assets"
OUT.mkdir(parents=True, exist_ok=True)
FONT_PATH = r"C:\Windows\Fonts\msyh.ttc"
fm.fontManager.addfont(FONT_PATH)
FONT = fm.FontProperties(fname=FONT_PATH)
FONT_B = fm.FontProperties(fname=FONT_PATH, weight="bold")
plt.rcParams["font.family"] = FONT.get_name()
plt.rcParams["axes.unicode_minus"] = False

GREEN="#2f7d5b"; TEAL="#3d8f8a"; AMBER="#d98e2b"; NAVY="#35506b"; GRAY="#6b6b6b"; INK="#26302b"; LIGHT="#eef4ef"

fig, ax = plt.subplots(figsize=(9.2, 5.2))
fig.patch.set_facecolor("white")
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

def box(x,y,w,h,fc,ec="none",text="",size=11,color=INK,weight="normal",lw=1.4,r=1.4):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",facecolor=fc,edgecolor=ec,linewidth=lw,zorder=2))
    if text:
        ax.text(x+w/2,y+h/2,text,fontproperties=(FONT_B if weight=="bold" else FONT),fontsize=size,color=color,ha="center",va="center",zorder=5,linespacing=1.55)

def arr(x1,y1,x2,y2,color=GRAY,lw=1.8):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=13,linewidth=lw,color=color,zorder=3))

ax.text(50,94,"细胞如何进入衰老：触发、检查点与结局（示意）",fontproperties=FONT_B,fontsize=15,color=INK,ha="center",va="center")

# triggers
triggers=[("端粒缩短",3,70),("DNA 损伤 / 氧化应激",3,50),("致癌基因激活",3,30)]
for t,x,y in triggers:
    box(x,y,26,14,"#f7f7f3",ec=NAVY,text=t,size=11.5,weight="bold")
    arr(x+26,y+7,34,66,color=NAVY,lw=1.5)

box(34,55,25,20,LIGHT,ec=TEAL,text="DNA 损伤反应\nATM / ATR → γH2AX",size=11,color="#255b57",weight="bold")

box(63,68,17,14,"#fdf4e5",ec=AMBER,text="p53 → p21CIP1",size=10.8,color="#a86a12",weight="bold")
box(63,46,17,14,LIGHT,ec=GREEN,text="p16INK4a → Rb",size=10.8,color=GREEN,weight="bold")
arr(59,68,63,75,color=TEAL)
arr(59,61,63,53,color=TEAL)

box(83,54,15,21,"#e8eef0",ec=NAVY,text="Rb 低磷酸化\nE2F 被抑制\nG1/S 停滞",size=9.8,color=NAVY,weight="bold")
arr(80,75,84.5,75,color=AMBER)
arr(80,53,84.5,55,color=GREEN)

box(3,7,94,14,"#f4f0e6",ec=AMBER,text="长期存活、抗凋亡、分泌 SASP → 慢性炎症与组织功能改变",size=11,color="#6b4a1f",weight="bold")
arr(90,54,50,21,color=AMBER,lw=2.0)

box(34,27,25,15,"white",ec=GRAY,text="损伤修复完成\n→ 暂时停滞 / 静息（可恢复）",size=9.2,color=GRAY,lw=1.1)
arr(46.5,55,46.5,42,color=GRAY,lw=1.3)

fig.savefig(OUT/"fig-1-1-senescence-entry.png",dpi=200,bbox_inches="tight",facecolor="white",pad_inches=0.2)
plt.close(fig)
print("wrote fig-1-1-senescence-entry.png")
