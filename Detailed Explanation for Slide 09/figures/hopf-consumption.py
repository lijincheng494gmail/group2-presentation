#!/usr/bin/env python3
"""Reproduce both language figures and the numerical extrema in Slide 09.

Run: python3 hopf-consumption.py
Dependencies: numpy, scipy, matplotlib; Chinese labels use Noto Sans CJK.
The original vector field is integrated using DOP853, rtol=1e-10, atol=1e-12.
These computed extrema illustrate the local theorem; they are not its proof.
"""
from pathlib import Path
import csv
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE=Path(__file__).resolve().parent
BLUE,ORANGE,INK="#216a86","#bc642c","#213547"


def equilibrium(m):
    roots=np.roots([10,-9,m-1,-12/25])
    xs=[z.real for z in roots if abs(z.imag)<1e-9 and 12/(25*m)<z.real<1]
    assert len(xs)==1
    x=xs[0]
    return np.array([x,m*x/2-6/25])


def rhs(t,z,m):
    x,y=z
    pred=m*x*y/(6/25+y)
    return [x*(1-x)*(1+10*x)-pred,pred-2*y]


def extrema(m):
    eq=equilibrium(m)
    def turn(t,z): return rhs(t,z,m)[0]
    duration=max(900,70/(m-4.8))
    result=solve_ivp(lambda t,z:rhs(t,z,m),(0,duration),eq*[.95,1.05],
        method="DOP853",rtol=1e-10,atol=1e-12,events=turn,max_step=1)
    assert result.success and np.min(result.y)>0
    turns=result.y_events[0][-12:,0]
    assert len(turns)==12
    drift=max(abs(turns[-1]-turns[-3]),abs(turns[-2]-turns[-4]))
    assert drift<2e-8, (m,drift)
    return (m,eq[0],float(min(turns[-4:])),float(max(turns[-4:])),float(drift))


def main():
    values=np.linspace(4.82,5.2,13)
    data=[extrema(float(m)) for m in values]
    with (HERE/"hopf-consumption-data.csv").open("w",newline="") as out:
        writer=csv.writer(out);writer.writerow(["m","equilibrium_x","cycle_x_min","cycle_x_max","last_extrema_drift"]);writer.writerows(data)
    data=np.array(data)
    for lang in ("zh","en"):
        family="DejaVu Sans"
        if lang=="zh":
            families={font.name for font in font_manager.fontManager.ttflist}
            family=next((n for n in ("Noto Sans CJK SC","Noto Sans CJK JP") if n in families),None)
            if family is None: raise RuntimeError("Install a Noto Sans CJK font for Chinese figures.")
        plt.rcParams.update({"font.family":family,"font.size":13,"axes.labelsize":14,"axes.titlesize":18,
            "svg.fonttype":"path","svg.hashsalt":"group2-slide09-v1","axes.unicode_minus":False,
            "axes.spines.top":False,"axes.spines.right":False,"savefig.facecolor":"white"})
        labels={"zh":["捕食强度增加：平衡点失稳并出现周期振荡","捕食强度参数 m","猎物密度 x",
            "吸引平衡点","排斥平衡点","周期轨道的最大／最小猎物密度","Hopf 点 (m = 4.8)",
            "同一列橙点属于同一条周期轨道；横轴是参数，不是时间。"],
            "en":["Increasing consumption: a supercritical Hopf crossing","Consumption parameter m","Prey density x",
            "Attracting equilibrium","Repelling equilibrium","Prey maxima / minima on a periodic orbit","Hopf point (m = 4.8)",
            "Each pair of orange points belongs to one periodic orbit. The horizontal axis is a parameter, not time."]}[lang]
        fig,ax=plt.subplots(figsize=(10.6,6.1))
        fig.subplots_adjust(left=.10,right=.97,top=.85,bottom=.29)
        for lo,hi,style,label in [(4.5,4.8,"-",labels[3]),(4.8,5.2,"--",labels[4])]:
            mm=np.linspace(lo,hi,251)
            ax.plot(mm,[equilibrium(m)[0] for m in mm],style,lw=2.7,color=BLUE,label=label)
        ax.scatter(data[:,0],data[:,2],s=39,facecolor="white",edgecolor=ORANGE,linewidth=1.5,label=labels[5],zorder=4)
        ax.scatter(data[:,0],data[:,3],s=39,facecolor="white",edgecolor=ORANGE,linewidth=1.5,zorder=4)
        ax.axvline(4.8,ls=":",lw=1,color="#8996a1")
        ax.scatter([4.8],[.2],marker="D",s=50,color=INK,label=labels[6],zorder=6)
        ax.set(title=labels[0],xlabel=labels[1],ylabel=labels[2],xlim=(4.48,5.22),ylim=(.045,float(max(data[:,3]))+.022))
        ax.grid(alpha=.16)
        handles,names=ax.get_legend_handles_labels()
        fig.legend(handles,names,loc="lower center",bbox_to_anchor=(.5,.095),ncol=2,frameon=False,fontsize=11)
        fig.text(.5,.035,labels[7],ha="center",fontsize=10.1,color=INK)
        stem="hopf-consumption-zh" if lang=="zh" else "hopf-consumption"
        fig.savefig(HERE/(stem+".svg"),metadata={"Date":None})
        plt.close(fig)
    print("Generated two SVG figures; largest final extrema drift =",max(data[:,-1]))


if __name__=="__main__": main()
