"""Regenerate the adjacent SVG in original model parameters.

Requirements: Python 3, NumPy, Matplotlib.
Run: python <this_file.py>
Chinese output requires a CJK font (Noto Sans CJK SC, Microsoft YaHei, or PingFang SC).
Text is embedded as vector paths so the resulting SVG is portable.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE=Path(__file__).resolve()
ZH=HERE.stem.endswith('-zh')
available={f.name for f in font_manager.fontManager.ttflist}
family=next((f for f in ['Noto Sans CJK SC','Noto Sans CJK JP','Microsoft YaHei','PingFang SC','Arial Unicode MS'] if f in available),'DejaVu Sans')
plt.rcParams.update({'font.family':family if ZH else 'DejaVu Sans','font.size':13,
 'svg.fonttype':'path','svg.hashsalt':'math3082-slides-03-08','axes.unicode_minus':False,
 'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#243746',
 'xtick.color':'#43535c','ytick.color':'#43535c','axes.edgecolor':'#9caeb8',
 'savefig.facecolor':'white','figure.facecolor':'white'})
TEAL='#087e78'; ORANGE='#b5572f'; GREY='#657580'

def P(x,m):
    return x**3-14*x**2/3+(m-17/3)*x-8/3

panels=[
 (11.95,[2.712898415398],['simple']),
 (73/6,sorted(np.roots([1,-14/3,73/6-17/3,-8/3]).real),['simple']*3),
 (12,[1,8/3],['double','simple']),
 (None,[.25],['triple'])]
titles_zh=['1 个平衡点：一个简单根','3 个平衡点：三个简单根','2 个平衡点：二重根 + 简单根','1 个平衡点：一个三重根']
titles_en=['1 equilibrium: one simple root','3 equilibria: three simple roots','2 equilibria: double + simple','1 equilibrium: one triple root']
fig,axs=plt.subplots(2,2,figsize=(12,9.4))
fig.subplots_adjust(left=.08,right=.97,bottom=.16,top=.81,wspace=.25,hspace=.74)
for i,(ax,(m,roots,kinds)) in enumerate(zip(axs.flat,panels)):
    triple=m is None
    xs=np.linspace(0,.5 if triple else 3,800)
    curve=4*(xs-.25)**3 if triple else P(xs,m)
    for x in roots:
        assert abs(4*(x-.25)**3 if triple else P(x,m))<1e-9
    ax.axhline(0,color='#8b9aa3',lw=1)
    ax.plot(xs,curve,color=TEAL,lw=2.3,clip_on=True)
    for x,kind in zip(roots,kinds):
        ax.scatter([x],[0],s=60 if kind=='simple' else 82,marker='o' if kind=='simple' else 'D',facecolor=TEAL if kind=='simple' else 'white',edgecolor=TEAL,linewidths=1.8,zorder=5)
    ax.set_title((titles_zh if ZH else titles_en)[i],fontsize=13.5,loc='left',pad=34,fontweight='bold')
    formula=r'$P(X)=4(X-1/4)^3$' if triple else (r'$m=73/6$' if i==1 else f'$m={m:g}$')
    ax.text(0,1.055,formula,transform=ax.transAxes,fontsize=12.5,color=GREY)
    ax.set_xlabel('$X$',labelpad=5)
    ax.set_ylabel('$P(X)$',labelpad=7)
    if triple:
        ax.set(xlim=(0,.5),ylim=(-.065,.065),xticks=[0,.25,.5],yticks=[-.05,0,.05])
    else:
        ax.set(xlim=(0,3),ylim=(-2.9,1.15),xticks=[0,1,2,3],yticks=[-2,0,1])
    ax.grid(axis='y',alpha=.15)
    root_label = ('根：' if ZH else 'Roots: ') + ('1/4 (三重)' if ZH and triple else '1/4 (triple)' if triple else '1 (二重), 8/3' if ZH and i==2 else '1 (double), 8/3' if i==2 else ', '.join(f'{v:.3f}' for v in roots))
    ax.text(.5,-.29,root_label,transform=ax.transAxes,ha='center',fontsize=12,color=GREY)
fig.text(.08,.966,'数位置，不数重数' if ZH else 'Count distinct positions, not multiplicity',fontsize=18,fontweight='bold',color='#203b45')
fig.text(.08,.925,'前三图只改变 m；三重根使用另一组参数。各图均由原始平衡多项式计算。' if ZH else 'First three panels vary only m; the triple root uses a separate parameter set.',fontsize=12.5,color=GREY)
fig.text(.08,.025,'点的颜色不表示稳定性；三重根图使用单独的坐标尺度。' if ZH else 'Marker colour does not encode stability. The triple-root panel uses different axis scales.',fontsize=11.5,color=GREY)
fig.savefig(HERE.with_suffix('.svg'),metadata={'Date':None},bbox_inches=None)
output=HERE.with_suffix('.svg')
output.write_text('\n'.join(line.rstrip() for line in output.read_text().splitlines())+'\n')
plt.close(fig)
print(HERE.with_suffix('.svg').name)
