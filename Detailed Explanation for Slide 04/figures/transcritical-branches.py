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

# Report v9, Section 4.1.1: r=2, k=3, alpha=2/3, beta=5, e=5/3, d=2.
def branch(m):
    roots=np.roots([4/9,-2/3,m-2,-6])
    real=roots[np.abs(roots.imag)<1e-10].real
    X=real[np.argmin(abs(real-3))]
    Y=5*m*X/6-5
    assert abs((4/9)*X**3-(2/3)*X**2+(m-2)*X-6)<1e-10
    return X,Y

ms=np.linspace(1.8,2.2,401)
ys=np.array([branch(m)[1] for m in ms])
assert abs(branch(2)[1])<1e-12
delta=1e-5
assert abs((branch(2+delta)[1]-branch(2-delta)[1])/(2*delta)-15/8)<1e-7
fig,ax=plt.subplots(figsize=(10.0,5.6))
fig.subplots_adjust(left=.13,right=.97,bottom=.16,top=.82)
ax.axhspan(-.48,0,color='#f0f3f5',zorder=0)
ax.axvline(2,color='#acb9c0',ls=':',lw=1.3,zorder=0)
for mask,style,col in [(ms<=2,'-',TEAL),(ms>=2,'--',ORANGE)]:
    ax.plot(ms[mask],np.zeros(mask.sum()),style,color=col,lw=2.8)
for mask,style,col in [(ms<=2,'--',ORANGE),(ms>=2,'-',TEAL)]:
    ax.plot(ms[mask],ys[mask],style,color=col,lw=2.8)
ax.scatter([2],[0],s=66,facecolor='white',edgecolor='#263a45',linewidth=1.8,zorder=5)
ax.annotate(r'$m_c=2$',(2,0),xytext=(0,-28),textcoords='offset points',ha='center',fontsize=13)
left='猎物独存：Sink' if ZH else 'Prey-only: sink'
right='猎物独存：Saddle' if ZH else 'Prey-only: saddle'
ax.text(1.87,.055,left,ha='center',va='bottom',color=TEAL,fontsize=13)
ax.text(2.135,-.055,right,ha='center',va='top',color=ORANGE,fontsize=13)
ax.text(1.815,-.43,'负密度延拓：Saddle' if ZH else 'Infeasible branch: saddle',color=ORANGE,fontsize=13)
ax.text(2.075,.40,'共存分支：Sink' if ZH else 'Coexistence: sink',color=TEAL,fontsize=13)
ax.set(xlim=(1.79,2.21),ylim=(-.48,.50),xticks=[1.8,1.9,2,2.1,2.2],yticks=[-.4,-.2,0,.2,.4])
ax.set_xlabel('捕食强度 $m$' if ZH else 'Consumption rate $m$',labelpad=10)
ax.set_ylabel('平衡捕食者密度 $Y$' if ZH else 'Equilibrium predator density $Y$',labelpad=10)
ax.grid(axis='y',alpha=.15,zorder=0)
fig.text(.13,.94,'在入侵阈值处交换稳定性' if ZH else 'Stability exchange at the invasion threshold',fontsize=17,fontweight='bold',color='#203b45')
fig.text(.13,.875,'实线：吸引  ·  虚线：鞍点  ·  灰色区域：Y < 0' if ZH else 'Solid: attracting  ·  Dashed: saddle  ·  Shaded: Y < 0',fontsize=12.5,color=GREY)
fig.savefig(HERE.with_suffix('.svg'),metadata={'Date':None},bbox_inches=None)
output=HERE.with_suffix('.svg')
output.write_text('\n'.join(line.rstrip() for line in output.read_text().splitlines())+'\n')
plt.close(fig)
print(HERE.with_suffix('.svg').name)
