#!/usr/bin/env python3
"""Derive the Slide 11 BT coefficients directly from the original vector field.

Run: python3 verify_bt.py (requires SymPy).
The local coordinate v=F is a velocity coordinate; time is unchanged.
"""
import sympy as sp


def main():
    x,y,k,m,v=sp.symbols("x y k m v",real=True)
    beta,d=sp.Rational(12,85),sp.Rational(17,12)
    f=(1-x/k)*(1+10*x);g=x*f
    F=g-m*x*y/(beta+y);G=y*(m*x/(beta+y)-d)
    field=sp.Matrix([F,G]);J=field.jacobian([x,y])
    z=sp.Rational(1,5);w=sp.Rational(144,425);mb=sp.Rational(17,5)
    point={x:z,y:w,k:1,m:mb}
    assert field.subs(point)==sp.zeros(2,1)
    A=J.subs(point)
    assert A==sp.Matrix([[1,-sp.Rational(5,12)],[sp.Rational(12,5),-1]])
    assert A!=sp.zeros(2,2) and A*A==sp.zeros(2,2)
    P=m*x-d*beta-g
    assert sp.simplify(P.subs({k:1,m:mb})-10*(x-z)**2*(x-sp.Rational(1,2)))==0
    # Invert v=F: y=beta*(g-v)/(m*x-g+v).
    Q=g-v;L=m*x-Q
    H=(sp.diff(g,x)-Q/x)*v-L*Q*(L-d*beta)/(beta*m*x)
    base={x:z,v:0,k:1,m:mb}
    a20=sp.simplify(sp.diff(H,x,2).subs(base)/2)
    b11=sp.simplify(sp.diff(H,x,v).subs(base))
    c02=sp.simplify(sp.diff(H,v,2).subs(base)/2)
    assert (a20,b11,c02)==(3,-sp.Rational(13,12),sp.Rational(25,12))
    h0=H.subs({x:z,v:0})
    hx=sp.diff(H,x).subs({x:z,v:0})
    hv=sp.diff(H,v).subs({x:z,v:0})
    mu2=hv-b11*(hx-c02*h0)/(2*a20)
    U=sp.simplify(sp.Matrix([h0,mu2]).jacobian([k,m]).subs({k:1,m:mb}))
    expected=sp.Matrix([[sp.Rational(3,25),-sp.Rational(1,5)],[sp.Rational(179,90),-sp.Rational(1799,1224)]])
    assert U==expected and U.det()==sp.Rational(271,1224)
    residual_rank=sp.simplify(sp.Matrix([F,G,sp.trace(J),J.det()]).jacobian([x,y,k,m]).subs(point).det())
    assert residual_rank==sp.Rational(271,204)
    high=J.subs({x:sp.Rational(1,2),y:sp.Rational(18,17),k:1,m:mb})
    assert (sp.trace(high),high.det())==(-sp.Rational(7,4),sp.Rational(9,8))
    T=x*sp.diff(f,x)-d+d*d*beta/(m*x)
    D=d*(1-d*beta/(m*x))*sp.diff(P,x)
    critical={x:z,k:1,m:mb}
    xd,md=sp.symbols("xd md")
    slopes={}
    for name,Q in [("fold",sp.diff(P,x)),("zero trace",T)]:
        slopes[name]=sp.solve([sp.diff(R,k).subs(critical)+sp.diff(R,x).subs(critical)*xd+sp.diff(R,m).subs(critical)*md for R in (P,Q)],(xd,md))
    assert slopes["fold"]=={xd:-sp.Rational(1,6),md:sp.Rational(3,5)}
    assert slopes["zero trace"]=={xd:sp.Rational(189,221),md:sp.Rational(3,5)}
    dD=sp.simplify((sp.diff(D,k)+sp.diff(D,x)*slopes['zero trace'][xd]+sp.diff(D,m)*slopes['zero trace'][md]).subs(critical))
    assert dD==-sp.Rational(1355,221)
    print("J =",A,"; J^2 =",A*A)
    print("(a20,b11,c02) =",(a20,b11,c02))
    print("Unfolding derivative =",U,"; determinant =",U.det())
    print("Full residual Jacobian determinant =",residual_rank)
    print("Curve derivatives (x',m') =",slopes)
    print("D' along zero-trace curve =",dD)
    print("All exact BT checks passed; original time was not rescaled.")


if __name__=="__main__":
    main()
