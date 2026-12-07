"""Reproduce Case A in original units, using the report's computed stable manifold.
python two-basins.py [--report-root path/to/report-v9]
Dependencies: numpy, scipy, sympy, matplotlib; Noto Sans CJK for Chinese labels.
The curve is numerical manifold data; convergence classification is checked separately.
"""
from pathlib import Path
import argparse,json
import numpy as np
from scipy.integrate import solve_ivp
import sympy as sp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[1]
parser=argparse.ArgumentParser();parser.add_argument('--report-root',type=Path,default=ROOT/'references/report-v9');args=parser.parse_args()
DATA=args.report_root/'Figure_Data'
x=sp.symbols('x');ss=sp.Rational(11,980);mm=sp.Rational(147,100)
ff=(1-x)*(1+4*x);P=sp.expand(mm*(x-ss)-x*ff)
assert sp.expand(P-4*(x-sp.Rational(1,20))*(x-sp.Rational(3,20))*(x-sp.Rational(11,20)))==0
summary=[]
for X in [sp.Rational(1,20),sp.Rational(3,20),sp.Rational(11,20)]:
 T=sp.factor(X*sp.diff(ff,x).subs(x,X)-(1-ss/X));D=sp.factor((1-ss/X)*sp.diff(P,x).subs(x,X));Q=sp.factor(T*T-4*D)
 summary.append({'X':str(X),'Y':str(sp.Rational(980,11)*X-1),'trace':str(T),'determinant':str(D),'spectral_discriminant':str(Q)})
assert sp.Rational(100,147)>sp.Rational(1,5)

def field(t,z):
 x,y=z;flux=1.47*x*y/(1+y)
 return [x*(1-x)*(1+4*x)-flux,(2000/33)*flux-y]
points=np.array([[1/20,38/11],[3/20,136/11],[11/20,48.]])
t=np.linspace(0,160,6401);runs=[]
for initial,target in [((.12,4.),0),((.24,4.),2)]:
 sol=solve_ivp(field,[0,t[-1]],initial,t_eval=t,method='DOP853',rtol=1e-10,atol=1e-12)
 assert sol.success and np.all(sol.y>0)
 err=float(np.linalg.norm(sol.y[:,-1]-points[target],np.inf));assert err<1e-8
 runs.append((initial,sol.y,target,err))
(OUT/'two-basins-values.json').write_text(json.dumps({'parameters':{'r':1,'k':1,'alpha':4,'m':'147/100','beta':1,'e':'2000/33','d':1},'equilibria':summary,'trajectory_checks':[{'initial':v[0],'destination':'EL' if v[2]==0 else 'EH','terminal_error':v[3]} for v in runs]},indent=2)+'\n')
manifold=np.genfromtxt(DATA/'Figure_17_Saddle_Manifold_at_k_1.csv',delimiter=',',names=True)
colors=['#af542c','#56677b','#087c82']
for lang in ['zh','en']:
 plt.rcParams.update({'font.family':'Noto Sans CJK JP' if lang=='zh' else 'DejaVu Sans','font.size':11,'svg.fonttype':'path','axes.spines.top':False,'axes.spines.right':False})
 fig,(ax,bx)=plt.subplots(1,2,figsize=(11.7,4.6),layout='constrained',gridspec_kw={'width_ratios':[1.3,1]})
 ax.plot(manifold['x'],manifold['y'],'--',color=colors[1],lw=1.8,label='鞍点的稳定流形' if lang=='zh' else 'Stable manifold of the saddle')
 for initial,z,target,err in runs:
  col=colors[target];ax.plot(*z,color=col,lw=1.8)
  ax.plot(*initial,'o',color=col,ms=5)
  ax.annotate(f'$x_0={initial[0]}$',initial,xytext=(-15,-18 if target==0 else 10),textcoords='offset points',color=col)
  for j in [10,150]:ax.annotate('',xy=z[:,j+8],xytext=z[:,j],arrowprops=dict(arrowstyle='->',color=col,lw=1.4))
  bx.plot(t,z[0],color=col,lw=1.8,label=rf'$x_0={initial[0]} \to E_{{{"L" if target==0 else "H"}}}$')
 for (X,Y),label,col in zip(points,['L','S','H'],colors):
  ax.plot(X,Y,'x' if label=='S' else 'o',color=col,ms=6,zorder=6)
  ax.annotate(rf'$E_{label}$',(X,Y),xytext=(5,6),textcoords='offset points',color=col)
 ax.axhline(4,color='#b9c0c7',lw=1,ls=':')
 ax.set_yscale('symlog',linthresh=1,linscale=.55)
 ax.set_yticks([0,1,3,10,50],labels=['0','1','3','10','50'])
 ax.set(xlim=(0,.65),ylim=(0,85),xlabel='猎物密度 x' if lang=='zh' else 'Prey density x',ylabel='捕食者密度 y' if lang=='zh' else 'Predator density y',title='同一参数，两个长期去向' if lang=='zh' else 'Two destinations at the same parameters')
 ax.legend(loc='lower right',fontsize=9,frameon=False)
 bx.set(xlim=(0,70),xlabel='原始时间 t' if lang=='zh' else 'Original time t',ylabel='猎物密度 x(t)' if lang=='zh' else 'Prey density x(t)',title='固定初始捕食者密度 $y_0=4$' if lang=='zh' else 'Fixed initial predator density $y_0=4$')
 bx.legend(frameon=False,loc='center right');bx.grid(alpha=.18)
 fig.savefig(OUT/f'two-basins-{lang}.svg',metadata={'Date':None});plt.close(fig)
print('PASS: exact roots/local spectra, U9 bound, both initial-state outcomes; bilingual figures generated.')
