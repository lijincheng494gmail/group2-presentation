"""Exact checks for newly expanded source calculations on Slides 08–11.

Run with Python + SymPy. These compare independent differentiation/elimination
with the displayed source formulas, including Kuznetsov's official erratum.
The predator–prey Hopf tensors are separately checked by scripts/verify_literature.py.
"""
from __future__ import annotations

import sympy as sp


def zero(expr, label):
    residual = sp.factor(expr)
    if residual != 0:
        raise AssertionError(f"{label}: nonzero residual {residual}")


# García–Giacomini–Grau (arXiv:0710.3238), §3, Example 1,
# its m1=-2, m2=1 member. Lambda is nonzero for an isolated cycle.
x, y, lam = sp.symbols("x y lam", real=True)
r2 = x*x + y*y
F = lam*x*(1-2*r2)-y*(1-r2)
G = x*(1-r2)+lam*y*(1-2*r2)
V = r2*(1-2*r2)
div = sp.diff(F, x)+sp.diff(G, y)
zero(div-(2*lam-8*lam*r2), "IIF divergence")
zero(F*sp.diff(V, x)+G*sp.diff(V, y)-V*div, "inverse integrating factor PDE")
zero(x*F+y*G-lam*r2*(1-2*r2), "radial equation")
zero(x*G-y*F-r2*(1-r2), "angular equation")
R = sp.symbols("R", positive=True)
zero(sp.diff(lam*R*(1-2*R*R), R).subs(R, 1/sp.sqrt(2))+2*lam,
     "radial derivative on cycle")
print("PASS: inverse integrating factor, polar equations and cycle multiplier exponent")

# Bazykin source example (Kuznetsov, Example 8.3), gamma=1.
# The algebra is general; its two-BT/two-Hopf portrait assumes fixed small eps>0.
a, eps, delta = sp.symbols("a eps delta", real=True)
F = x-x*y/(1+a*x)-eps*x*x
G = -y+x*y/(1+a*x)-delta*y*y
J = sp.Matrix([F, G]).jacobian([x, y])
y_eq = (1+a*x)*(1-eps*x)
delta_eq = (x/(1+a*x)-1)/y_eq
N = 1+(2*a-eps-1)*x-2*a*eps*x*x
T = N/(1+a*x)
zero(sp.trace(J).subs({y:y_eq, delta:delta_eq}, simultaneous=True)-T,
     "Bazykin equilibrium trace")
Q = delta*(1+a*x)**2*(1-eps*x)-(1-a)*x+1
zero((1+a*x)*(delta*y_eq-x/(1+a*x)+1)-Q,
     "Bazykin equilibrium elimination")
h = (4*eps*(a*(a-1)+eps*(a+1))
     +(2*(eps+1)*a*a+(3*eps*eps-2*eps-1)*a
       +eps*(eps*eps-2*eps+5))*delta
     +(a+eps-1)**2*delta*delta)
zero(sp.resultant(Q, N, x)+a*a*eps*h, "Bazykin zero-trace resultant")
print("PASS: Bazykin equilibrium polynomial, trace and source h-curve resultant")

# Cusp: shift, correct scaling from the official second-edition erratum,
# and fold factorisations. Positive cabs represents |c|.
f0, f1, f2, f3, xi, shift = sp.symbols("f0 f1 f2 f3 xi shift")
f = f0+f1*x+f2*x*x+f3*x*x*x
expanded = ((f0-f1*shift+f2*shift**2-f3*shift**3)
            +(f1-2*f2*shift+3*f3*shift**2)*xi
            +(f2-3*f3*shift)*xi**2+f3*xi**3)
zero(f.subs(x, xi-shift)-expanded, "cusp shift")
mu1, mu2, eta, sign = sp.symbols("mu1 mu2 eta sign")
cabs = sp.symbols("cabs", positive=True)
zero(sp.sqrt(cabs)*(mu1+mu2*eta/sp.sqrt(cabs)
                    +sign*cabs*(eta/sp.sqrt(cabs))**3)
     -(sp.sqrt(cabs)*mu1+mu2*eta+sign*eta**3), "corrected cusp scaling")
b1, b2, z, aa = sp.symbols("b1 b2 z aa")
q = b1+b2*eta-eta**3
zero(q.subs({b1:-2*z**3,b2:3*z**2,eta:z}), "cusp fold root")
zero(sp.diff(q,eta).subs({b2:3*z**2,eta:z}), "cusp fold derivative")
zero(q.subs({b1:2*aa**3,b2:3*aa**2})+(eta-2*aa)*(eta+aa)**2,
     "upper fold factorisation")
zero(q.subs({b1:-2*aa**3,b2:3*aa**2})+(eta+2*aa)*(eta-aa)**2,
     "lower fold factorisation")
print("PASS: cusp shift, corrected cubic scaling, fold roots and factorisations")

# BT: exact chain rule for time change dt=(1+theta*v1)d tau,
# xi1=v1 and xi2=(1+theta*v1)*v2. This detects the original edition's
# missing factor corrected in the official erratum, printed erratum p14.
u, v, theta = sp.symbols("u v theta")
h00, h10, h20, h11, h02 = sp.symbols("h00 h10 h20 h11 h02")
H = h00+h10*u+h20*u*u/2+h11*u*v+h02*v*v/2
transformed = theta*v*v/(1+theta*u)+(1+theta*u)**2*H.subs(v,v/(1+theta*u))
origin={u:0,v:0}
zero(transformed.subs(origin)-h00, "BT constant coefficient")
zero(sp.diff(transformed,u).subs(origin)-(h10+2*theta*h00),
     "BT corrected linear coefficient")
zero(sp.diff(transformed,u,2).subs(origin)/2
     -(h20/2+2*theta*h10+theta*theta*h00), "BT corrected quadratic coefficient")
zero(sp.diff(transformed,u,v).subs(origin)-h11, "BT mixed coefficient")
zero(sp.diff(transformed,v,2).subs(origin)/2-(h02/2+theta), "BT velocity-square term")
zero((h10+2*theta*h00).subs(theta,-h02/2)-(h10-h00*h02),
     "BT corrected mu2")
print("PASS: BT time/coordinate chain rule and all corrected coefficients")

# BT original-coordinate rank test and stability of the separated branch.
s, beta1, beta2 = sp.symbols("s beta1 beta2", real=True)
f = sp.Matrix([v,beta1+beta2*u+u*u+s*u*v])
A = f.jacobian([u,v])
Psi = sp.Matrix([*f,sp.trace(A),A.det()])
Dpsi = Psi.jacobian([u,v,beta1,beta2]).subs({u:0,v:0,beta1:0,beta2:0})
zero(Dpsi.det()+s, "BT unfolding determinant")
b = sp.symbols("b", positive=True)
Jother = A.subs({s:-1,beta1:0,beta2:-b,u:b,v:0})
zero(Jother.det()+b, "separated BT branch determinant")
zero(sp.trace(Jother)+b, "separated BT branch trace")
print("PASS: BT unfolding rank and independent hyperbolic branch spectrum")

# The source example's explicit polar separation and implicit map, m1=-2,m2=1.
R = sp.symbols('R', positive=True)
zero((1-R**2)/(R*(1-2*R**2))-(1/R+R/(1-2*R**2)),
     'source polar partial fractions')
zero(sp.diff(sp.log(R)-sp.log(1-2*R**2)/4,R)
     -(1-R**2)/(R*(1-2*R**2)), 'source polar antiderivative')
sigma = sp.symbols('sigma',positive=True)
zero((R**4/(1-2*R**2)).subs(R,(1-sigma)/sp.sqrt(2))
     -(1-sigma)**4/(4*sigma*(2-sigma)), 'source section-map substitution')
print('PASS: actual source implicit return map from separated polar equations')

# Independently evaluate the source BT normal form's Hopf coefficient.
b = sp.symbols('b',positive=True)
omega = sp.sqrt(b)
A = sp.Matrix([[0,1],[-b,0]])
q = sp.Matrix([1,sp.I*omega]);p = sp.Matrix([sp.Rational(1,2),sp.I/(2*omega)])
B = lambda z,w: sp.Matrix([0,2*z[0]*w[0]-z[0]*w[1]-z[1]*w[0]])
h11 = -A.inv()*B(q,sp.conjugate(q))
h20 = (2*sp.I*omega*sp.eye(2)-A).inv()*B(q,q)
for z in h11-sp.Matrix([2/b,0]):zero(z,'BT h11')
for z in h20-sp.Matrix([-2/(3*b)+2*sp.I/(3*omega),-sp.Rational(4,3)-4*sp.I/(3*omega)]):zero(z,'BT h20')
G21 = (sp.conjugate(p).T*(2*B(q,h11)+B(sp.conjugate(q),h20)))[0]
zero(sp.re(sp.expand_complex(G21))+1/b, 'BT source cubic sign')
print('PASS: source BT Hopf cubic c_B=-1/(2b), l1=-1/(2b^(3/2))')
print("All source-connection checks passed.")
