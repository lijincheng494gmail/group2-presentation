"""Supplementary two-Hopf section of Kuznetsov's actual Bazykin model.

Source: Elements of Applied Bifurcation Theory, 2nd ed., Example 8.3,
pp. 325–328. The parameter section and numerical values here are our own
reproducible calculations on that source model, not values printed in the book.
The original source time is retained, with q[0] = 1 and <p,q> = 1.
"""
from __future__ import annotations

import mpmath as mp
import sympy as sp

mp.mp.dps = 60
x, y, a = sp.symbols('x y a', real=True)
eps, delta = sp.Rational(1, 100), sp.Rational(1, 5)
F = sp.Matrix([x-x*y/(1+a*x)-eps*x*x, -y+x*y/(1+a*x)-delta*y*y])
J = F.jacobian([x, y])
trace = sp.trace(J)
Q = delta*(1+a*x)**2*(1-eps*x)-(1-a)*x+1
N = 1+(2*a-eps-1)*x-2*a*eps*x*x
h = 2420000*a*a-1613700*a+247821
assert sp.factor(sp.rem(Q, N, x)-((22000*a-11801)*x+12100)/2000) == 0
assert sp.factor(sp.resultant(Q, N, x)+a*a*h/sp.Integer(500000000)) == 0
vars = [x, y]
f_eval = sp.lambdify((x, y, a), F, 'mpmath')
j_eval = sp.lambdify((x, y, a), J, 'mpmath')
fa_eval = sp.lambdify((x, y, a), F.diff(a), 'mpmath')
t_grad = sp.lambdify((x, y, a), sp.Matrix([[trace.diff(x),trace.diff(y)]]), 'mpmath')
t_a = sp.lambdify((x, y, a), trace.diff(a), 'mpmath')
bf = [[[sp.lambdify((x,y,a), comp.diff(v1,v2),'mpmath') for v2 in vars] for v1 in vars] for comp in F]
cf = [[[[sp.lambdify((x,y,a), comp.diff(v1,v2,v3),'mpmath') for v3 in vars] for v2 in vars] for v1 in vars] for comp in F]

for sign in [-1, 1]:
    ar = sp.Rational(1467,4400)+sign*sp.sqrt(1401)/400
    xr = 12100/(11801-22000*ar)
    yr = (1+ar*xr)*(1-xr/100)
    assert sp.simplify(h.subs(a,ar)) == 0
    assert sp.simplify(Q.subs({x:xr,a:ar})) == 0
    assert sp.simplify(N.subs({x:xr,a:ar})) == 0
    av,xv,yv = [mp.mpf(str(sp.N(z,65))) for z in (ar,xr,yr)]
    point=(xv,yv,av)
    assert xv>0 and yv>0 and xv<100
    assert mp.norm(f_eval(*point))<mp.mpf('1e-55')
    A=j_eval(*point);D=mp.det(A)
    assert abs(A[0,0]+A[1,1])<mp.mpf('1e-55') and D>0
    omega=mp.sqrt(D)
    # Independently follow the equilibrium by differentiating F(E(a),a)=0.
    Eprime=mp.lu_solve(A,-fa_eval(*point))
    Tprime=(t_grad(*point)*Eprime)[0]+t_a(*point)
    branch_expr=sp.diff(N/(1+a*x),a)-sp.diff(N/(1+a*x),x)*sp.diff(Q,a)/sp.diff(Q,x)
    branch_eval=sp.lambdify((x,a),branch_expr,'mpmath')(xv,av)
    assert abs(Tprime-branch_eval)<mp.mpf('1e-53')
    q=mp.matrix([1,(1j*omega-A[0,0])/A[0,1]])
    qbar=q.conjugate(); pbar=mp.matrix([[-mp.conj(q[1]),1]])/(q[1]-mp.conj(q[1]))
    assert abs((pbar*q)[0]-1)<mp.mpf('1e-55')
    assert mp.norm(A*q-1j*omega*q)<mp.mpf('1e-55')
    def B(u,v):
        return mp.matrix([sum(bf[i][j][k](*point)*u[j]*v[k] for j in range(2) for k in range(2)) for i in range(2)])
    def C(u,v,w):
        return mp.matrix([sum(cf[i][j][k][l](*point)*u[j]*v[k]*w[l] for j in range(2) for k in range(2) for l in range(2)) for i in range(2)])
    h11=mp.lu_solve(A,-B(q,qbar));h20=mp.lu_solve(2j*omega*mp.eye(2)-A,B(q,q))
    assert mp.norm(h11-A*B(q,qbar)/D)<mp.mpf('1e-54')
    assert mp.norm(h20+(2j*omega*mp.eye(2)+A)*B(q,q)/(3*D))<mp.mpf('1e-54')
    G21=(pbar*(C(q,q,qbar)+2*B(q,h11)+B(qbar,h20)))[0]
    cubic=mp.re(G21)/2
    assert Tprime*(-sign)>0 and cubic<0
    expected_cubic=mp.mpf('-0.004650328706') if sign<0 else mp.mpf('-0.014992431965')
    assert abs(cubic-expected_cubic)<mp.mpf('6e-13')
    print('PASS', 'lower' if sign<0 else 'upper',
          {key:mp.nstr(value,15) for key,value in dict(a=av,x=xv,y=yv,D=D,Tprime=Tprime,cubic=cubic,G21=G21).items()})
print('All source-model equilibria, spectra, total trace derivatives and cubic coefficients passed.')
