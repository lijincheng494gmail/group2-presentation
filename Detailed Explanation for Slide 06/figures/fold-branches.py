"""Reproduce the Slide 06 equilibrium-branch figure in original model parameters.

Run: python3 fold-branches.py
Dependencies: numpy, matplotlib. The companion fold-branches-zh.py uses the
same implementation, with Chinese labels. For Chinese labels install Noto Sans
CJK SC, or set CJK_FONT_PATH to a CJK .ttf/.otf/.ttc font file.

The curve is parametrised exactly by m = f(X) + 8/(3 X), not drawn by hand.
All colours identify branches; they do not encode dynamical stability.
"""
from pathlib import Path
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

LANG = "zh" if Path(__file__).stem.endswith("-zh") else "en"
OUTPUT = Path(__file__).with_suffix(".svg")
if LANG == "zh":
    font_path = os.environ.get("CJK_FONT_PATH")
    if font_path:
        font_manager.fontManager.addfont(font_path)
        family = font_manager.FontProperties(fname=font_path).get_name()
    else:
        available = {f.name for f in font_manager.fontManager.ttflist}
        family = next((f for f in ["Noto Sans CJK SC", "Noto Sans CJK JP", "Microsoft YaHei", "PingFang SC", "SimHei"] if f in available), None)
        if family is None:
            raise RuntimeError("Chinese font required; install Noto Sans CJK or set CJK_FONT_PATH.")
else:
    family = "DejaVu Sans"

plt.rcParams.update({
    "font.family": family, "font.size": 13, "svg.fonttype": "path",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.labelsize": 14, "axes.titlesize": 17,
    "axes.unicode_minus": False, "mathtext.fontset": "dejavusans",
    "savefig.facecolor": "white", "svg.hashsalt": "group2-slide06-folds-v1",
})

def mu(x):
    return 17/3 + 14*x/3 - x*x + 8/(3*x)

def roots(m):
    values = np.roots([1, -14/3, m-17/3, -8/3])
    return sorted(z.real for z in values if abs(z.imag) < 1e-9 and 8/(3*m) < z.real < 17/3)

def main():
    labels = {
        "zh": dict(title="两个折点怎样改变共存平衡点的数量", xlabel="捕食强度参数 m", ylabel="平衡猎物密度 X", branches=["低密度分支", "中间分支", "高密度分支"], counts=["1 个平衡点", "3 个平衡点", "1 个平衡点"], fold1="第一次折叠\n(m, X) = (12, 1)", fold2="第二次折叠\n(m, X) = (37/3, 2)", note="竖虚线固定一个 m；圆点标出该参数下的所有共存平衡点。", foot="颜色只区分分支。横轴是参数，不是时间。"),
        "en": dict(title="Two folds: one, three, then one equilibrium", xlabel="Consumption parameter m", ylabel="Equilibrium prey density X", branches=["Low branch", "Middle branch", "High branch"], counts=["1 equilibrium", "3 equilibria", "1 equilibrium"], fold1="Lower fold\n(m, X) = (12, 1)", fold2="Upper fold\n(m, X) = (37/3, 2)", note="Each vertical dashed line fixes m; circles mark all coexistence equilibria there.", foot="Colours identify branches only. The horizontal axis is a parameter, not time."),
    }[LANG]
    fig, ax = plt.subplots(figsize=(10.8, 6.7))
    fig.subplots_adjust(left=.11, right=.97, bottom=.31, top=.86)
    xmin, xmax = 11.86, 12.46
    ax.axvspan(xmin, 12, color="#f2f6fa", zorder=0)
    ax.axvspan(12, 37/3, color="#f0f8f5", zorder=0)
    ax.axvspan(37/3, xmax, color="#f2f6fa", zorder=0)
    colors = ["#bd6b1f", "#717b90", "#227b92"]
    for (a,b), color, name in zip([(0.52,1), (1,2), (2,3.2)], colors, labels["branches"]):
        x = np.linspace(a,b,901)
        ax.plot(mu(x),x,color=color,lw=3,label=name,zorder=4)
        assert np.max(abs(x**3-14*x*x/3+(mu(x)-17/3)*x-8/3)) < 1e-12
    samples=[11.92,73/6,12.42]
    for m, expected in zip(samples,[1,3,1]):
        xs=roots(m)
        assert len(xs)==expected
        ax.axvline(m,color="#9aa5b5",lw=1.2,ls=(0,(4,4)),zorder=1)
        ax.scatter([m]*len(xs),xs,s=58,color="#152d42",edgecolors="white",linewidths=1.3,zorder=7)
    for mid,title in zip([(xmin+12)/2,(12+37/3)/2,(37/3+xmax)/2],labels["counts"]):
        ax.text(mid,3.045,title,ha="center",va="top",fontsize=12.5,color="#30465b",fontweight="bold")
    for mf,z in [(12,1),(37/3,2)]:
        ax.scatter(mf,z,marker="D",s=67,facecolor="white",edgecolor="#162c40",lw=1.6,zorder=9)
    ax.annotate(labels["fold1"],xy=(12,1),xytext=(11.875,1.63),ha="left",va="center",fontsize=11.5,
                arrowprops=dict(arrowstyle="-",color="#273f55",lw=1.1,shrinkA=7,shrinkB=7),
                bbox=dict(boxstyle="round,pad=.38",fc="white",ec="#c4cfd9",lw=.8),zorder=10)
    ax.annotate(labels["fold2"],xy=(37/3,2),xytext=(12.36,2.48),ha="center",va="center",fontsize=11.5,
                arrowprops=dict(arrowstyle="-",color="#273f55",lw=1.1,shrinkA=7,shrinkB=7),
                bbox=dict(boxstyle="round,pad=.38",fc="white",ec="#c4cfd9",lw=.8),zorder=10)
    ax.set(xlim=(xmin,xmax),ylim=(.5,3.1),xlabel=labels["xlabel"],ylabel=labels["ylabel"])
    ax.set_xticks([11.9,12,12.1,12.2,37/3,12.4],labels=["11.9","12","12.1","12.2","37/3","12.4"])
    ax.set_yticks([.5,1,1.5,2,2.5,3])
    ax.grid(axis="y",alpha=.14)
    ax.set_title(labels["title"],pad=27,fontweight="bold",color="#17354a")
    handles, names = ax.get_legend_handles_labels()
    fig.legend(handles, names, loc="center",bbox_to_anchor=(.5,.185),ncol=3,frameon=False,fontsize=12,handlelength=2.8,columnspacing=2.5)
    fig.text(.5,.105,labels["note"],ha="center",fontsize=11.5,color="#30465b")
    fig.text(.5,.06,labels["foot"],ha="center",fontsize=11.5,color="#536574")
    fig.savefig(OUTPUT,metadata={"Date":None},dpi=180)
    if os.environ.get("PREVIEW_PNG"):
        fig.savefig(os.environ["PREVIEW_PNG"],dpi=150)
    plt.close(fig)
    print(OUTPUT)

if __name__ == "__main__":
    main()
