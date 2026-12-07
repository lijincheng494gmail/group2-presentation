"""Bilingual figure: a parameter choice satisfying both U1 and U2.
Run from any directory: python path/to/global-convergence.py
Dependencies: numpy, scipy, matplotlib. Variables and time retain original units.
"""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT=Path(__file__).resolve().parent
r,k,alpha,m,beta,e,d=1.,1.,4.,1.,1.,2.,1.
s=d*beta/(e*m)
coeff=[r*alpha/k,-r*(alpha-1/k),m-r,-d*beta/e]
X=float([z.real for z in np.roots(coeff) if abs(z.imag)<1e-12 and s<z.real<k][0]);Y=e*m*X/d-beta
assert s >= (k-1/alpha)/2 and s >= (k-1/alpha)*(1-r/m)

def field(t,z):
 x,y=z;P=m*x*y/(beta+y)
 return [r*x*(1-x/k)*(1+alpha*x)-P,e*P-d*y]
def V(z):
 x,y=z
 return e*(beta+Y)/beta*(x-X-X*np.log(x/X))+(y-Y-Y*np.log(y/Y))
initials=[(.15,.25),(.8,1.5),(1.4,.4)]
t=np.linspace(0,100,2501);runs=[]
for initial in initials:
 sol=solve_ivp(field,[0,t[-1]],initial,t_eval=t,rtol=1e-10,atol=1e-12,method='DOP853')
 assert sol.success and np.min(sol.y)>0 and np.linalg.norm(sol.y[:,-1]-[X,Y])<1e-7
 vals=V(sol.y); assert np.max(np.diff(vals))<1e-9
 runs.append((initial,sol.y,vals))
(OUT/'global-convergence-values.json').write_text(json.dumps({'parameters':dict(r=r,k=k,alpha=alpha,m=m,beta=beta,e=e,d=d),'equilibrium':[X,Y],'initial_states':initials},indent=2)+'\n')
colors=['#ac4f29','#187b82','#6977a7']
for lang in ['zh','en']:
 plt.rcParams.update({'font.family':'Noto Sans CJK JP' if lang=='zh' else 'DejaVu Sans','font.size':11,'svg.fonttype':'path','axes.spines.top':False,'axes.spines.right':False})
 fig,axes=plt.subplots(1,2,figsize=(11.7,4.3),layout='constrained')
 for (initial,z,vals),color in zip(runs,colors):
  axes[0].plot(*z,color=color,lw=1.9,label=rf'$({initial[0]},\,{initial[1]})$')
  axes[0].plot(*initial,'o',mfc='white',mec=color,ms=5)
  j=35;axes[0].annotate('',xy=z[:,j+12],xytext=z[:,j],arrowprops=dict(arrowstyle='->',color=color,lw=1.5))
  axes[1].plot(t,vals,color=color,lw=1.9)
 axes[0].scatter([X],[Y],c='#1f2933',marker='*',s=125,zorder=4)
 axes[0].annotate(r'$E_2$',(X,Y),xytext=(6,6),textcoords='offset points')
 axes[0].set(xlabel='猎物密度 x' if lang=='zh' else 'Prey density x',ylabel='捕食者密度 y' if lang=='zh' else 'Predator density y',title='不同初值趋向同一个平衡点' if lang=='zh' else 'Different starts approach one equilibrium')
 axes[0].legend(title='初始状态' if lang=='zh' else 'Initial state',frameon=False,loc='upper left',fontsize=9)
 axes[1].set(xlabel='原始时间 t' if lang=='zh' else 'Original time t',ylabel='Lyapunov 函数 V' if lang=='zh' else 'Lyapunov function V',title='沿每条轨迹，V 持续下降' if lang=='zh' else 'V decreases along every plotted trajectory',xlim=(0,12),ylim=(-.05,7.5))
 for ax in axes:ax.grid(alpha=.18)
 fig.savefig(OUT/f'global-convergence-{lang}.svg',metadata={'Date':None})
 plt.close(fig)
print('Generated bilingual U1/U2 figure; all three trajectories converge and V decreases.')
