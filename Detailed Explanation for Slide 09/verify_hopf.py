#!/usr/bin/env python3
"""Exact verification of Slide 09 in the original model time.

Run: python3 verify_hopf.py (requires SymPy).
The vector field is differentiated here, not copied from a coefficient table.
"""
from itertools import product
import sympy as sp


def zero(expr, message):
    entries = list(expr) if isinstance(expr, sp.MatrixBase) else [expr]
    assert all(sp.simplify(x) == 0 for x in entries), message


def main():
    x, y, m = sp.symbols("x y m", real=True)
    beta, d = sp.Rational(6, 25), sp.Integer(2)
    f = (1-x)*(1+10*x)
    field = sp.Matrix([x*f-m*x*y/(beta+y), y*(m*x/(beta+y)-d)])
    point = {x:sp.Rational(1,5), y:beta, m:sp.Rational(24,5)}
    zero(field.subs(point), "equilibrium")
    P = m*x-d*beta-x*f
    Xprime = (-sp.diff(P,m)/sp.diff(P,x)).subs(point)
    T = x*sp.diff(f,x)-d+d**2*beta/(m*x)
    crossing = (sp.diff(T,m)+sp.diff(T,x)*Xprime).subs(point)
    zero(Xprime+sp.Rational(1,7), "branch derivative")
    zero(crossing-sp.Rational(61,168), "moving-branch trace derivative")
    A=field.jacobian([x,y]).subs(point)
    zero(A-sp.Matrix([[1,-1],[sp.Rational(12,5),-1]]), "Jacobian")
    omega=sp.sqrt(sp.Rational(7,5))
    q=sp.Matrix([1,1-sp.I*omega])
    p=sp.Matrix([sp.Rational(1,2)+sp.I/(2*omega),-sp.I/(2*omega)])
    zero(A*q-sp.I*omega*q,"right eigenvector")
    zero(A.T*p+sp.I*omega*p,"adjoint eigenvector")
    zero((sp.conjugate(p).T*q)[0]-1,"normalization")
    variables=(x,y)
    def tensor(*vectors):
        return sp.Matrix([sp.simplify(sum(
            sp.diff(field[j],*(variables[i] for i in indices)).subs(point)
            *sp.prod(vectors[a][i] for a,i in enumerate(indices))
            for indices in product(range(2),repeat=len(vectors)))) for j in range(2)])
    h11=sp.simplify(-A.inv()*tensor(q,sp.conjugate(q)))
    h20=sp.simplify((2*sp.I*omega*sp.eye(2)-A).inv()*tensor(q,q))
    G21=sp.simplify(sp.expand_complex((sp.conjugate(p).T*(tensor(q,q,sp.conjugate(q))
        +2*tensor(q,h11)+tensor(sp.conjugate(q),h20)))[0]))
    cH=sp.simplify(sp.re(G21)/2)
    zero(h11-sp.Matrix([sp.Rational(30,7),sp.Rational(72,7)]),"h11")
    zero(h20-sp.Matrix([(110+8*sp.sqrt(35)*sp.I)/21,(103-29*sp.sqrt(35)*sp.I)/21]),"h20")
    zero(G21+sp.Rational(1525,84)+1513*sp.sqrt(35)*sp.I/588,"G21")
    zero(cH+sp.Rational(1525,168),"original-time cubic coefficient")
    zero(-crossing/(2*cH)-sp.Rational(1,50),"amplitude coefficient")
    trace_polynomial=sp.expand((x*f+d*beta)*sp.diff(f,x)-d*f)
    zero(25*trace_polynomial-(5*x-1)*(1000*x**3-1150*x**2+175*x-58),"trace polynomial")
    cubic=1000*x**3-1150*x**2+175*x-58
    assert sp.discriminant(cubic,x)==-214501937500
    assert cubic.subs(x,1)<0<cubic.subs(x,2)
    print("X'(mH) =",Xprime)
    print("T'(mH) =",crossing)
    print("A =",A)
    print("h11 =",h11)
    print("h20 =",sp.simplify(sp.expand_complex(h20)))
    print("G21 =",G21)
    print("c_H =",cH)
    print("rho^2 / (m-mH) ->",-crossing/(2*cH))
    print("All exact checks passed; original time was not rescaled.")


if __name__=="__main__":
    main()
