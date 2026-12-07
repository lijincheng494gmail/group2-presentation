#!/usr/bin/env python3
"""Reproduce the exact fold loci and a parameter slice for Slide 10.

Run: python3 cusp-curves.py (numpy, matplotlib; Noto Sans CJK for Chinese).
All curves are evaluated from the equilibrium polynomial, in original units.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE=Path(__file__).resolve().parent


def main():
    for lang in ("zh","en"):
        families={f.name for f in font_manager.fontManager.ttflist}
        family=next((n for n in ("Noto Sans CJK SC","Noto Sans CJK JP") if n in families),None) if lang=="zh" else "DejaVu Sans"
        if family is None: raise RuntimeError("Install Noto Sans CJK for Chinese figures.")
        plt.rcParams.update({"font.family":family,"font.size":12,"axes.labelsize":13,"axes.titlesize":16,
            "svg.fonttype":"path","svg.hashsalt":"group2-slide10-v1","axes.unicode_minus":False,
            "axes.spines.top":False,"axes.spines.right":False,"savefig.facecolor":"white"})
        text={"zh":["参数平面：两条折叠曲线的尖点","固定 m = 3.4 的截面","捕食强度参数 m","干扰尺度 β","平衡猎物密度 X",
            "低密度碰撞","高密度碰撞","3 个平衡点","1 个平衡点","cusp：三重根","参数平面的点表示一套参数；右图的点表示这套参数下的平衡猎物密度。"],
            "en":["Parameter plane: the cusp of two fold curves","A section at fixed m = 3.4","Consumption parameter m","Interference scale β","Equilibrium prey density X",
            "Lower collision","Upper collision","3 equilibria","1 equilibrium","Cusp: triple root","A point in the parameter plane specifies a model; the section shows its equilibrium prey densities."]}[lang]
        fig,(ax,sec)=plt.subplots(1,2,figsize=(11.6,5.6))
        fig.subplots_adjust(left=.08,right=.98,bottom=.25,top=.85,wspace=.28)
        for lo,hi,c,style,label in [(.16,.3,"#be662e","-",text[5]),(.3,.44,"#236e88","--",text[6])]:
            z=np.linspace(lo,hi,401)
            m=1+18*z-30*z*z;beta=z*z*(9-20*z)/2
            assert max(abs(10*z**3-9*z*z+(m-1)*z-2*beta))<1e-14
            ax.plot(m,beta,style,color=c,lw=2.5,label=label)
        m=np.linspace(3.2,3.7,401)
        zm=(18-np.sqrt(444-120*m))/60;zp=(18+np.sqrt(444-120*m))/60
        ax.fill_between(m,zp*zp*(9-20*zp)/2,zm*zm*(9-20*zm)/2,color="#e9f3ed",zorder=0)
        ax.plot(3.7,.135,"D",color="#213547",ms=6)
        ax.annotate(text[9],xy=(3.7,.135),xytext=(3.47,.153),fontsize=11,arrowprops={"arrowstyle":"-","color":"#617281"})
        ax.text(3.38,.086,text[7],ha="center",fontsize=11)
        ax.text(3.36,.137,text[8],ha="center",fontsize=11)
        ax.text(3.59,.047,text[8],ha="center",fontsize=11)
        ax.axvline(3.4,ls=":",lw=1,color="#8996a1")
        ax.set(title=text[0],xlabel=text[2],ylabel=text[3],xlim=(3.13,3.78),ylim=(.012,.165))
        ax.legend(frameon=False,loc="lower left",fontsize=10)
        z=np.linspace(.05,.58,1000);beta=(10*z**3-9*z*z+2.4*z)/2
        sec.plot(beta,z,lw=2.5,color="#236e88")
        for value in (.07,.09,.11):
            roots=np.roots([10,-9,2.4,-2*value]);xs=sorted(q.real for q in roots if abs(q.imag)<1e-8 and 2*value/3.4<q.real<1)
            assert len(xs)==(3 if value==.09 else 1)
            sec.axvline(value,ls=":",lw=1,color="#a1acb7")
            sec.scatter([value]*len(xs),xs,s=37,color="#213547",zorder=5)
        sec.scatter([.10,.08],[.20,.40],marker="D",s=41,color="#be662e",zorder=5)
        sec.set(title=text[1],xlabel=text[3],ylabel=text[4],xlim=(.06,.12),ylim=(.02,.58))
        for a in (ax,sec): a.grid(alpha=.15)
        fig.text(.5,.075,text[10],ha="center",fontsize=10.4,color="#213547")
        stem="cusp-curves-zh" if lang=="zh" else "cusp-curves"
        fig.savefig(HERE/(stem+".svg"),metadata={"Date":None});plt.close(fig)
    print("Generated both cusp figures; polynomial residuals and slice root counts verified.")


if __name__=="__main__": main()
