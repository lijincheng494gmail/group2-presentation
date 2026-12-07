"""Exact identities behind Slide 12; no parameter or time rescaling."""
import sympy as s
x,y,X,Y,r,k,alpha,m,beta,e,d,kappa=s.symbols('x y X Y r k alpha m beta e d kappa',positive=True)
a=r*alpha/k; L=k-1/alpha
f=lambda v:r*(1-v/k)*(1+alpha*v)
F=x*f(x)-m*x*y/(beta+y); G=e*m*x*y/(beta+y)-d*y
q=s.Function('q')(y)
# Divide the weighted divergence by (y/beta)**(kappa-1), using its logarithmic derivative.
D=s.diff(F/x,x)+s.diff(G/x,y)+(kappa-1)*G/(x*y)
expected=s.diff(f(x),x)+e*m*kappa/(beta+y)-e*m*y/(beta+y)**2-kappa*d/x
assert s.simplify(D-expected)==0
weight=e*(beta+Y)/beta
Vdot=weight*(1-X/x)*F+(1-Y/y)*G
# Impose the two equilibrium identities by eliminating r and d.
sub={d:e*m*X/(beta+Y),r:m*Y/((beta+Y)*(1-X/k)*(1+alpha*X))}
target=-weight*a*(x-X)**2*(x+X-L)-e*m*X*(y-Y)**2/((beta+y)*(beta+Y))
assert s.factor((Vdot-target).subs(sub))==0
assert s.factor(f(x)-f(X)+a*(x-X)*(x+X-L))==0
B=(beta+y)/(x*y*f(x))
D9=s.diff(B*F,x)+s.diff(B*G,y)
assert s.factor(D9-(m*x*s.diff(f(x),x)-d*f(x))/(x*f(x)**2))==0
print('PASS: U1 divergence, U2 cancellation and derivative, U9 divergence (exact symbolic identities).')
