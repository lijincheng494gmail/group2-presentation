"""Bilingual basin-switching figures and targeted reproduction of the threshold.
python basin-switching.py [--report-root path/to/report-v9]
Original variables/time; no nondimensionalisation. Numerical checks do not prove
unique crossing throughout the parameter interval.
"""
from pathlib import Path
import argparse,json
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[1]
p=argparse.ArgumentParser();p.add_argument('--report-root',type=Path,default=ROOT/'references/report-v9');args=p.parse_args()
DATA=args.report_root/'Figure_Data'
source=json.loads((DATA/'Figure_17_Numerical_Switching_Threshold.json').read_text())
section=np.genfromtxt(DATA/'Figure_17_Basin_Boundary_Section_Crossings.csv',delimiter=',',names=True)
tracks=np.genfromtxt(DATA/'Figure_17_Basin_Switching_Trajectories.csv',delimiter=',',names=True)
M=1.47;E=2000/33;S=11/980
RUN=dict(method='DOP853',rtol=1e-10,atol=1e-13,max_step=.1)
CHECK=dict(method='Radau',rtol=1e-11,atol=1e-14,max_step=.05)

def field(t,z,k):
 x,y=z;flux=M*x*y/(1+y)
 return np.array([x*(1-x/k)*(1+4*x)-flux,E*flux-y])
def equilibria(k):
 roots=np.roots([4/k,1/k-4,.47,-33/2000]);assert np.max(np.abs(roots.imag))<1e-10
 roots=np.sort(roots.real);assert np.all((roots>S)&(roots<k))
 return np.column_stack([roots,E*M*roots-1])
def stable_path(k,eps,settings,stop_y=4):
 X,Y=equilibria(k)[1]
 J=np.array([[X*(4-1/k-8*X/k),-M*X/(1+Y)**2],[E*M*Y/(1+Y),E*M*X/(1+Y)**2-1]])
 lam,vec=np.linalg.eig(J);assert lam.min()<0<lam.max()
 v=vec[:,np.argmin(lam)];seed=np.array([X,Y])-eps*v/v[1]
 def hit(t,z,k):return z[1]-stop_y
 hit.terminal=True;hit.direction=-1
 sol=solve_ivp(field,[0,-70],seed,args=(k,),events=hit,dense_output=True,**settings)
 assert sol.success and len(sol.t_events[0])==1
 return sol

def chi(k,eps,settings):return stable_path(k,eps,settings).y_events[0][0,0]
# Exact interval statements. The values at fixed x are affine in k.
x,k=sp.symbols('x k');Ptilde=4*x**3+(1-4*k)*x**2+sp.Rational(47,100)*k*x-sp.Rational(33,2000)*k
samples={}
for X,sign in [(sp.Rational(3,40),1),(sp.Rational(1,5),-1)]:
 expression=sp.factor(Ptilde.subs(x,X));samples[str(X)]=str(expression)
 assert all(sign*expression.subs(k,K)>0 for K in [sp.Rational(1),sp.Rational(5,4)])
assert sp.simplify(Ptilde.subs(x,k)-k*(sp.Rational(147,100)*k-sp.Rational(33,2000)))==0
T=x*(4-1/k-8*x/k)-1+sp.Rational(11,980)/x
trace_target=-(4-1/k)*x*x-sp.Rational(3,50)*x-sp.Rational(1067,49000)
assert sp.factor(x*T-trace_target+2*Ptilde/k)==0
assert sp.Rational(100,147)>1-sp.sqrt(5)/3
# Recompute the relevant manifold intersection, with two seeds/two solvers.
root1=brentq(lambda K:chi(K,1e-5,RUN)-.12,1.0849,1.0851,xtol=1e-12)
root2=brentq(lambda K:chi(K,1e-6,CHECK)-.12,1.0849,1.0851,xtol=1e-12)
assert abs(root1-root2)<1e-8 and abs(root1-source['numerical_threshold'])<1e-8
outcomes=[]
for K,dest in [(1.08,0),(1.09,2)]:
 a=chi(K,1e-5,RUN);b=chi(K,1e-6,CHECK);assert abs(a-b)<1e-8
 sol=solve_ivp(field,[0,160],[.12,4],args=(K,),**RUN);assert sol.success
 err=float(np.max(np.abs(sol.y[:,-1]-equilibria(K)[dest])));assert err<1e-8
 outcomes.append({'k':K,'chi':a,'refined_chi':b,'equilibrium':equilibria(K)[dest].tolist(),'terminal_error':err})
assert np.all(np.diff(section['chi_DOP853'])<0)
summary={'interval':[1,1.25],'exact_sign_values':samples,'U9_uniform_bound':'100/147 > 1-sqrt(5)/3','threshold_DOP853':root1,'threshold_Radau':root2,'solver_difference':abs(root1-root2),'saved_samples':len(section),'sampled_monotonicity':True,'unique_crossing_proved':False,'outcomes':outcomes}
(OUT/'basin-switching-checks.json').write_text(json.dumps(summary,indent=2)+'\n')
curves=[]
for K in [1.08,root1,1.09]:
 sol=stable_path(K,1e-6,CHECK,3.75);z=sol.sol(np.linspace(0,sol.t_events[0][0],7000));curves.append((K,z))
for lang in ['zh','en']:
 plt.rcParams.update({'font.family':'Noto Sans CJK JP' if lang=='zh' else 'DejaVu Sans','font.size':11,'svg.fonttype':'path','axes.spines.top':False,'axes.spines.right':False})
 fig,axes=plt.subplots(1,3,figsize=(11.8,3.7),layout='constrained',sharey=True)
 for j,(ax,(K,z)) in enumerate(zip(axes,curves)):
  ax.plot(*z,'--',color='#50647c',lw=2)
  ax.scatter([.12],[4],s=30,c='#1c2631',zorder=5)
  ax.set(xlim=(.1186,.1214),ylim=(3.8,4.2),xlabel='猎物密度 x' if lang=='zh' else 'Prey density x')
  ax.set_xticks([.119,.120,.121]);ax.grid(alpha=.18);ax.ticklabel_format(useOffset=False,axis='x')
  title=[r'$k=1.08$',r'$k\approx 1.0849768192$',r'$k=1.09$'][j]
  destination=['低密度吸引域','边界通过固定初值','高密度吸引域'][j] if lang=='zh' else ['Low-density basin','Boundary through the fixed state','High-density basin'][j]
  ax.set_title(title+'\n'+destination,fontsize=11)
 axes[0].set_ylabel('捕食者密度 y' if lang=='zh' else 'Predator density y')
 fig.savefig(OUT/f'boundary-zoom-{lang}.svg',metadata={'Date':None});plt.close(fig)
 fig,(ax,bx)=plt.subplots(1,2,figsize=(11.8,4.1),layout='constrained')
 ax.plot(section['k'],section['chi_DOP853'],'o-',ms=3,color='#50647c',lw=1.7,label='稳定流形的相关交点' if lang=='zh' else 'Relevant stable-manifold intersection')
 ax.axhline(.12,color='#9f693e',ls='--',label='固定初始猎物密度 0.12' if lang=='zh' else 'Fixed initial prey density 0.12')
 ax.scatter([root1],[.12],c='white',edgecolors='#1c2631',s=45,zorder=5)
 ax.annotate(r'$k_*\approx1.084977$',(root1,.12),xytext=(8,10),textcoords='offset points',fontsize=10)
 ax.set(xlabel='环境容量 k' if lang=='zh' else 'Carrying capacity k',ylabel='截面 y = 4 上的猎物密度' if lang=='zh' else 'Prey density on the section y = 4',title='数值延拓：边界的位置随 k 变化' if lang=='zh' else 'Numerical continuation of the boundary',xlim=(1,1.25))
 ax.legend(loc='upper right',frameon=False,fontsize=8.5);ax.grid(alpha=.18)
 for case,color in [(3,'#af542c'),(4,'#087c82')]:
  run=tracks[tracks['case']==case];bx.plot(run['t'],run['x'],color=color,lw=1.9,label=rf'$k={run["k"][0]:.2f}$')
 bx.set(xlabel='原始时间 t' if lang=='zh' else 'Original time t',ylabel='猎物密度 x(t)' if lang=='zh' else 'Prey density x(t)',title='同一初值对应不同的长期结果' if lang=='zh' else 'Different long-term outcomes from one state',xlim=(0,90))
 bx.legend(frameon=False);bx.grid(alpha=.18)
 fig.savefig(OUT/f'basin-switching-{lang}.svg',metadata={'Date':None});plt.close(fig)
print(json.dumps(summary,indent=2))
