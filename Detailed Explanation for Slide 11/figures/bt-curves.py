#!/usr/bin/env python3
"""Recompute the fold and positive-determinant zero-trace curves for Slide 11.

Run: python3 bt-curves.py (numpy, scipy, matplotlib; Noto Sans CJK).
This uses the report's original parameter family. It checks the equilibrium
and bifurcation residuals; a curve endpoint with D=0 is labelled BT, not Hopf.
"""
from pathlib import Path
import csv,json
import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE=Path(__file__).resolve().parent
BETA,D=12/85,17/12


def f(x,k): return (1-x/k)*(1+10*x)
def fp(x,k): return 10-1/k-20*x/k
def rate(x,k): return f(x,k)+D*BETA/x
def trace(x,k,m): return x*fp(x,k)-D+D*D*BETA/(m*x)
def det(x,k,m): return D*(1-D*BETA/(m*x))*(m-f(x,k)-x*fp(x,k))


def main():
    rows=[];residual=0.
    for k in np.linspace(.97,1.02,201):
        fold=brentq(lambda x:D*BETA-x*x*fp(x,k),.16,.23,xtol=1e-14)
        branches=[("fold",fold)]
        if k<1-1e-12:
            hopf=brentq(lambda x:trace(x,k,rate(x,k)),.15,fold,xtol=1e-14)
            branches.append(("Hopf",hopf))
        for name,x in branches:
            m=rate(x,k);y=m*x/D-BETA
            pred=m*x*y/(BETA+y)
            err=max(abs(x*f(x,k)-pred),abs(pred-D*y),abs(det(x,k,m) if name=="fold" else trace(x,k,m)))
            residual=max(err,residual)
            assert x>0 and y>0
            if name=="Hopf": assert det(x,k,m)>0
            rows.append([name,k,m,x,y])
    assert residual<1e-10
    with (HERE/"bt-curves-data.csv").open("w",newline="") as out:
        writer=csv.writer(out);writer.writerow(["kind","k","m","x","y"]);writer.writerows(rows)
    samples=[]
    for name,m in [("A",3.385),("B",3.389),("C",3.399)]:
        k=.98
        roots=np.roots([10/k,-(10-1/k),m-1,-D*BETA])
        states=[]
        for x in sorted(z.real for z in roots if abs(z.imag)<1e-8 and D*BETA/m<z.real<k):
            T,dd=trace(x,k,m),det(x,k,m)
            kind="saddle" if dd<0 else "sink" if T<0 else "source"
            states.append(dict(x=x,y=m*x/D-BETA,trace=T,determinant=dd,kind=kind))
        samples.append(dict(case=name,k=k,m=m,equilibria=states))
    assert [[s["kind"] for s in row["equilibria"]] for row in samples]==[["sink"],["sink","saddle","sink"],["source","saddle","sink"]]
    (HERE/"bt-samples.json").write_text(json.dumps(samples,indent=2)+"\n")
    for lang in ("zh","en"):
        families={font.name for font in font_manager.fontManager.ttflist}
        family=next((n for n in ("Noto Sans CJK SC","Noto Sans CJK JP") if n in families),None) if lang=="zh" else "DejaVu Sans"
        if family is None: raise RuntimeError("Install Noto Sans CJK for Chinese figures.")
        plt.rcParams.update({"font.family":family,"font.size":12,"axes.labelsize":13,"axes.titlesize":16,
            "svg.fonttype":"path","svg.hashsalt":"group2-slide11-v1","axes.unicode_minus":False,
            "axes.spines.top":False,"axes.spines.right":False,"savefig.facecolor":"white"})
        text={"zh":["BT 附近的两条分岔曲线","放大：两条曲线在 BT 相切","环境容量 k","捕食强度参数 m","折叠曲线","Hopf 曲线（D > 0）","固定 k = 0.98：A → B → C 对应向上增加 m。BT 端点本身满足 D = 0。"],
            "en":["Two bifurcation curves near the BT point","Zoom: common tangent at BT","Carrying capacity k","Consumption parameter m","Fold curve","Hopf curve (D > 0)","At fixed k = 0.98, A → B → C means increasing m. The BT endpoint itself has D = 0."]}[lang]
        fig,axes=plt.subplots(1,2,figsize=(11.5,5.5))
        fig.subplots_adjust(left=.09,right=.98,bottom=.22,top=.85,wspace=.25)
        for ax in axes:
            for name,col,style,label in [("fold","#236e88","-",text[4]),("Hopf","#be662e","--",text[5])]:
                pts=np.array([[row[1],row[2]] for row in rows if row[0]==name])
                if name=="Hopf": pts=np.vstack([pts,[1,3.4]])
                ax.plot(pts[:,0],pts[:,1],style,lw=2.5,color=col,label=label)
            ax.plot(1,3.4,"o",color="#213547",ms=6)
            ax.set(xlabel=text[2]);ax.grid(alpha=.15);ax.ticklabel_format(useOffset=False)
        axes[0].set(title=text[0],ylabel=text[3],xlim=(.968,1.022),ylim=(3.375,3.417))
        axes[1].set(title=text[1],xlim=(.9935,1.0015),ylim=(3.3957,3.4010))
        axes[1].annotate("BT (1, 3.4)",(1,3.4),xytext=(.9974,3.4005),fontsize=11)
        axes[0].axvline(.98,ls=":",lw=1,color="#8e9aa6")
        for sample in samples:
            axes[0].plot(sample['k'],sample['m'],"o",color="#213547",ms=4)
            axes[0].annotate(sample['case'],(sample['k'],sample['m']),xytext=(-15,1),textcoords="offset points",fontsize=11)
        axes[0].legend(loc="lower right",fontsize=10,frameon=False)
        fig.text(.5,.065,text[6],ha="center",fontsize=10.4,color="#213547")
        stem="bt-curves-zh" if lang=="zh" else "bt-curves"
        fig.savefig(HERE/(stem+".svg"),metadata={"Date":None});plt.close(fig)
    print("Generated BT curves and samples; maximum equation residual =",residual)


if __name__=="__main__": main()
