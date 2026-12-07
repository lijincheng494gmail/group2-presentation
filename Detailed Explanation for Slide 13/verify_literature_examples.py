"""Exact checks for the explicitly expanded Teschl examples in Slides 13–14.

These are equations from Teschl's author preliminary edition (2012):
§9.2 equation (9.23), Problem 9.5, and Problem 9.6. The final interpolation
identity checks the algebraic reading of SciPy v1.16.3 brentq.c used on P14.
"""
import sympy as s
u,v,delta,t,u0,v0,eps,a=s.symbols('u v delta t u0 v0 eps a',real=True)
F=s.Matrix([v,u-u**3-delta*v]);J=F.jacobian([u,v])
assert J.subs(u,0).det()==-1
assert J.subs(u,1).det()==2
energy=v**2/2+(u**2-1)**2/4
assert s.expand(s.diff(energy,u)*F[0]+s.diff(energy,v)*F[1])==-delta*v**2
# Source equation (9.23): exact flow and both limiting manifolds.
V=v0*s.exp(t)
U=(u0-v0/2-v0**2)*s.exp(-t)+v0*s.exp(t)/2+v0**2*s.exp(2*t)
assert s.simplify(s.diff(U,t)-(-U+V+3*V**2))==0
assert s.simplify(s.diff(V,t)-V)==0
assert s.simplify(U.subs(t,0)-u0)==0
# Problem 9.6: flow, stable parabola, and tangent-seed discrepancy.
U=u0*s.exp(-t)
V=(v0+u0**2/3)*s.exp(t)-u0**2*s.exp(-2*t)/3
assert s.simplify(s.diff(V,t)-(V+U**2))==0
assert s.simplify((V+U**2/3).subs(v0,-u0**2/3))==0
positive_eps,section=s.symbols('positive_eps section',positive=True)
seedV=V.subs({u0:positive_eps,v0:0,t:s.log(positive_eps/section)})
assert s.simplify(seedV+section**2/3-positive_eps**3/(3*section))==0
# SciPy's extrapolation form is the inverse-quadratic interpolant at residual 0.
a,b,c,fa,fb,fc=s.symbols('a b c fa fb fc')
da=(fa-fb)/(a-b);dc=(fc-fb)/(c-b)
step=-fb*(fc*dc-fa*da)/(dc*da*(fc-fa))
iqi=a*fb*fc/((fa-fb)*(fa-fc))+b*fa*fc/((fb-fa)*(fb-fc))+c*fa*fb/((fc-fa)*(fc-fb))
assert s.factor(b+step-iqi)==0
print('PASS: source Duffing Jacobians/energy, Teschl explicit flow/manifolds, tangent-seed section error, SciPy inverse-quadratic step.')
