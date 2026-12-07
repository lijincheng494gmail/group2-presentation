#!/usr/bin/env python3
"""Numerical cross-check of the k=0.98 slice in original time.

Run: python3 verify_bt_slice.py (numpy, scipy, sympy).
The exact BT proof is in verify_bt.py. This script independently checks
the displayed finite slice, including its moving-branch crossing and c_H.
"""
from itertools import product
import numpy as np
import sympy as sp
from scipy.optimize import brentq


def main():
    x,y=sp.symbols("x y",real=True)
    k,beta,d=sp.Rational(49,50),sp.Rational(12,85),sp.Rational(17,12)
    f=(1-x/k)*(1+10*x)
    fnum=sp.lambdify(x,f,"numpy");fp=sp.lambdify(x,sp.diff(f,x),"numpy")
    rate=lambda z:float(fnum(z)+d*beta/z)
    trace=lambda z:z*fp(z)-float(d)*fnum(z)/rate(z)
    xf=brentq(lambda z:float(d*beta)-z*z*fp(z),.16,.23,xtol=1e-14)
    xh=brentq(trace,.15,xf,xtol=1e-14)
    mh=rate(xh);yh=float(mh*xh/d-beta)
    field=sp.Matrix([x*f-mh*x*y/(beta+y),y*(mh*x/(beta+y)-d)])
    point={x:xh,y:yh}
    A=np.array(field.jacobian([x,y]).subs(point),float)
    omega=np.sqrt(np.linalg.det(A))
    q=np.array([1,(1j*omega-A[0,0])/A[0,1]])
    p=np.array([1,-(A[0,0]+1j*omega)/A[1,0]])
    p=p/np.conjugate(np.vdot(p,q))
    assert np.max(abs(A@q-1j*omega*q))<1e-10
    assert np.max(abs(A.T@p+1j*omega*p))<1e-10
    assert abs(np.vdot(p,q)-1)<1e-12
    variables=(x,y)
    def tensor(*vectors):
        return np.array([sum(
            complex(sp.diff(field[j],*(variables[h] for h in indices)).subs(point))
            *np.prod([vectors[a][h] for a,h in enumerate(indices)])
            for indices in product(range(2),repeat=len(vectors))) for j in range(2)])
    h11=-np.linalg.solve(A,tensor(q,np.conjugate(q)))
    h20=np.linalg.solve(2j*omega*np.eye(2)-A,tensor(q,q))
    cH=np.real(np.vdot(p,tensor(q,q,np.conjugate(q))+2*tensor(q,h11)+tensor(np.conjugate(q),h20)))/2
    px=mh-fnum(xh)-xh*fp(xh)
    xprime=-xh/px
    tx=float(10-1/k-40*xh/k-d*d*beta/(mh*xh*xh))
    tm=float(-d*d*beta/(mh*mh*xh))
    crossing=tx*xprime+tm
    assert abs(np.trace(A))<1e-11 and np.linalg.det(A)>0
    assert crossing>0 and cH<0
    assert abs(rate(xf)-3.387573780108313)<1e-12
    assert abs(mh-3.395059274252514)<1e-12
    print("At k = 49/50:")
    print("Fold: m =",rate(xf),"X =",xf)
    print("Hopf: m =",mh,"(X,Y) =",(xh,yh))
    print("D =",np.linalg.det(A),"T' =",crossing,"c_H =",cH)
    print("Numerical slice checks passed; no time rescaling was used.")


if __name__=="__main__": main()
