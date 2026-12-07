#!/usr/bin/env python3
"""Recompute the cusp polynomial, unfolding rank and stability coefficient.

Run: python3 verify_cusp.py (requires SymPy).
"""
import sympy as sp


def main():
    x,y,m,beta,u,v,b=sp.symbols("x y m beta u v b",real=True)
    f=(1-x)*(1+10*x)
    P=m*x-2*beta-x*f
    point={x:sp.Rational(3,10),y:sp.Rational(21,50),m:sp.Rational(37,10),beta:sp.Rational(27,200)}
    field=sp.Matrix([x*f-m*x*y/(beta+y),y*(m*x/(beta+y)-2)])
    assert field.subs(point)==sp.zeros(2,1)
    assert all(sp.diff(P,x,n).subs(point)==0 for n in range(3))
    assert sp.diff(P,x,3)==60
    shifted=sp.expand(P.subs({x:u+sp.Rational(3,10),m:v+sp.Rational(37,10),beta:b+sp.Rational(27,200)}))
    assert shifted==10*u**3+v*u+sp.Rational(3,10)*v-2*b
    rank=sp.Matrix([v,sp.Rational(3,10)*v-2*b]).jacobian([v,b])
    assert rank.det()==-2
    J=field.jacobian([x,y]).subs(point)
    assert J.det()==0 and sp.trace(J)==-sp.Rational(227,370)
    theta=sp.simplify((1-2*beta/(m*x)).subs(point))
    centre=sp.simplify(2*theta*10/sp.trace(J))
    assert centre==-sp.Rational(5600,227)
    fold_m=1+18*x-30*x**2
    fold_beta=x*x*(9-20*x)/2
    assert sp.simplify(P.subs({m:fold_m,beta:fold_beta}))==0
    assert sp.simplify(sp.diff(P,x).subs({m:fold_m,beta:fold_beta}))==0
    print("Shifted equilibrium equation:",shifted)
    print("Parameter Jacobian:",rank,"; determinant =",rank.det())
    print("Pxxx = 60; transverse eigenvalue =",sp.trace(J))
    print("Original-time centre cubic coefficient =",centre)
    print("All exact cusp checks passed.")


if __name__=="__main__":
    main()
