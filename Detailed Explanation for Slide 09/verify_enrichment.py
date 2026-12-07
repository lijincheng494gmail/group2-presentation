"""Verify both enrichment Hopf events from the original predator-prey field.

SymPy checks the exact equilibrium path, trace factorisation, determinant and
crossing-speed formulas. Independently differentiated tensors are evaluated
at 60-digit precision to verify both stated original-time cubic coefficients.
No time rescaling is applied; q[0] = 1 and conjugate(p).T*q = 1.
"""
from __future__ import annotations
import mpmath as mp
import sympy as sp

mp.mp.dps = 60
x, y, k = sp.symbols('x y k', real=True)
r, alpha, m, beta, e, d = map(sp.Rational, ['8/3', '2', '6', '1', '1', '1'])
f = r*(1-x/k)*(1+alpha*x)
field = sp.Matrix([x*f-m*x*y/(beta+y), y*(e*m*x/(beta+y)-d)])
J = field.jacobian([x,y])
trace = sp.trace(J)
P = m*x-d*beta/e-x*f
K = 8*x*x*(2*x+1)/(16*x*x-10*x+3)
Y = 6*x-1
T = -(2*x-1)*(32*x*x-18*x-5)/(6*x*(2*x+1))
assert sp.factor(P.subs(k,K)) == 0
assert sp.factor(trace.subs(y,Y).subs(k,K)-T) == 0
assert all(sp.factor(z) == 0 for z in field.subs(y,Y).subs(k,K))

vars = [x,y]
f_eval = sp.lambdify((x,y,k),field,'mpmath')
j_eval = sp.lambdify((x,y,k),J,'mpmath')
fk_eval = sp.lambdify((x,y,k),field.diff(k),'mpmath')
t_grad = sp.lambdify((x,y,k),sp.Matrix([[trace.diff(x),trace.diff(y)]]),'mpmath')
t_k = sp.lambdify((x,y,k),trace.diff(k),'mpmath')
bf = [[[sp.lambdify((x,y,k), comp.diff(v1,v2),'mpmath') for v2 in vars] for v1 in vars] for comp in field]
cf = [[[[sp.lambdify((x,y,k), comp.diff(v1,v2,v3),'mpmath') for v3 in vars] for v2 in vars] for v1 in vars] for comp in field]
expected = [
    (sp.Rational(1,2), sp.Integer(2), sp.Rational(8,9), sp.Rational(1,2), -sp.Rational(22,9)),
    ((9+sp.sqrt(241))/32, (367+23*sp.sqrt(241))/288,
     (-2657+183*sp.sqrt(241))/450, (-489712+31328*sp.sqrt(241))/1975,
     (-2092524+134156*sp.sqrt(241))/17775),
]
for index,(xr,kr,Dr,Tr,cr) in enumerate(expected,1):
    yr = Y.subs(x,xr)
    point_exact = {x:xr,y:yr,k:kr}
    assert sp.simplify(K.subs(x,xr)-kr) == 0
    assert sp.simplify(T.subs(x,xr)) == 0
    assert sp.simplify(J.det().subs(point_exact)-Dr) == 0
    assert sp.simplify((sp.diff(T,x)/sp.diff(K,x)).subs(x,xr)-Tr) == 0
    xv,yv,kv = [mp.mpf(str(sp.N(z,65))) for z in (xr,yr,kr)]
    point = (xv,yv,kv)
    assert 0 < xv < kv and yv > 0
    assert mp.norm(f_eval(*point)) < mp.mpf('1e-55')
    A = j_eval(*point); D = mp.det(A); omega = mp.sqrt(D)
    assert abs(A[0,0]+A[1,1]) < mp.mpf('1e-55') and D > 0
    # Follow the full equilibrium by solving J*E'(k) + F_k = 0.
    Eprime = mp.lu_solve(A,-fk_eval(*point))
    Tprime = (t_grad(*point)*Eprime)[0]+t_k(*point)
    assert abs(Tprime-mp.mpf(str(sp.N(Tr,65)))) < mp.mpf('1e-54')
    q = mp.matrix([1,(1j*omega-A[0,0])/A[0,1]])
    qbar = q.conjugate()
    pbar = mp.matrix([[-mp.conj(q[1]),1]])/(q[1]-mp.conj(q[1]))
    assert abs((pbar*q)[0]-1) < mp.mpf('1e-55')
    assert mp.norm(A*q-1j*omega*q) < mp.mpf('1e-55')
    def B(u,v):
        return mp.matrix([sum(bf[i][j][l](*point)*u[j]*v[l] for j in range(2) for l in range(2)) for i in range(2)])
    def C(u,v,w):
        return mp.matrix([sum(cf[i][j][l][n](*point)*u[j]*v[l]*w[n] for j in range(2) for l in range(2) for n in range(2)) for i in range(2)])
    h11 = mp.lu_solve(A,-B(q,qbar))
    h20 = mp.lu_solve(2j*omega*mp.eye(2)-A,B(q,q))
    G21 = (pbar*(C(q,q,qbar)+2*B(q,h11)+B(qbar,h20)))[0]
    cubic = mp.re(G21)/2
    assert abs(cubic-mp.mpf(str(sp.N(cr,65)))) < mp.mpf('1e-53')
    assert cubic < 0 and Tprime*(1 if index==1 else -1) > 0
    print('PASS event',index,{key:mp.nstr(value,16) for key,value in dict(k=kv,x=xv,y=yv,D=D,Tprime=Tprime,cH=cubic).items()})
print('Both enrichment events passed exact branch/spectral checks and independent 60-digit tensor checks.')
