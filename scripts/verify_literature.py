"""Independent exact checks of source-side algebra added to the explanations.

Sources: Haque (2011), Eq. (2.1), Lemma 3.2.2;
Cantrell--Cosner (2001), Eqs. (3.8)--(3.10);
Kuznetsov (1998), 2nd ed., Example 3.1, pp. 101--104.
These checks concern the displayed identities, not every hypothesis of a theorem.
"""
import sympy as s


def zero(expr):
    assert s.factor(expr) == 0, s.factor(expr)


# Haque: actual denominator and predator competition term in the source model.
x, y, r, k, m, e, a, b, c, d, h = s.symbols('x y r k m e a b c d h', positive=True)
Q = a*x+b*y+c
F = r*x*(1-x/k)-m*x*y/Q
G = e*m*x*y/Q-d*y-h*y*y
J = s.Matrix([F,G]).jacobian([x,y]).subs({x:k,y:0})
assert J == s.Matrix([[-r,-k*m/(a*k+c)],[0,e*m*k/(a*k+c)-d]])
Vdot = (x-k)*F+(y+1)*G
expected = -r*x*(k-x)**2/k-m*x*x*y/Q+(e*m+m*k)*x*y/Q+e*m*x*y*y/Q-d*y-(d+h)*y*y-h*y**3
zero(Vdot-expected)
w1,w2,phi2=s.symbols('w1 w2 phi2', real=True)
projection=(s.Matrix([[0,phi2]])*s.Matrix([s.diff(F,m),s.diff(G,m)]).jacobian([x,y]).subs({x:k,y:0})*s.Matrix([w1,w2]))[0]
zero(projection-e*k*phi2*w2/(a*k+c))
divergence=s.diff(F/(x*y),x)+s.diff(G/(x*y),y)
zero(divergence-(-r/(k*y)+m*(a-e*b)/Q**2-h/x))
print('PASS: Haque boundary Jacobian, Eq. (3.5) derivative, parameter projection including e, and original Dulac multiplier.')

# Cantrell--Cosner: the original two entropy derivatives and mixed-term cancellation.
u,v,U,V,A,B,C,D,E=s.symbols('u v U V A B C D E', positive=True)
q=1+B*u+C*v; qstar=1+B*U+C*V
Fu=u*(1-u-A*v/q); Gv=v*(-D+E*u/q)
du=u-U; dv=v-V
L1=(1-U/u)*Fu; L2=(1-V/v)*Gv
equilibrium={A:(1-U)*qstar/V,D:E*U/qstar}
t1=(-1+A*B*V/(q*qstar))*du**2-A*(1+B*U)*du*dv/(q*qstar)
t2=E*(1+C*V)*du*dv/(q*qstar)-E*C*U*dv**2/(q*qstar)
zero((L1-t1).subs(equilibrium)); zero((L2-t2).subs(equilibrium))
weight=A*(1+B*U)/(E*(1+C*V))
target=(-1+A*B*V/(q*qstar))*du**2-A*C*U*(1+B*U)*dv**2/((1+C*V)*q*qstar)
zero(t1+weight*t2-target)
print('PASS: Cantrell--Cosner Eqs. (3.8)--(3.10), original weight and cancellation.')

# Kuznetsov Example 3.1: the source uses its own positive time change.
r,c,d,alpha,omega=s.symbols('r c d alpha omega', positive=True)
x1,x2=s.symbols('x1 x2', real=True)
polynomial=s.Matrix([r*x1*(alpha+x1)*(1-x1)-c*x1*x2,-alpha*d*x2+(c-d)*x1*x2])
X=alpha*d/(c-d); Y=r*alpha/(c-d)*(1-alpha*d/(c-d))
assert polynomial.subs({x1:X,x2:Y}).applyfunc(s.factor)==s.zeros(2,1)
Ac=polynomial.jacobian([x1,x2]).subs({x1:X,x2:Y})
trace=s.factor(s.trace(Ac))
alpha0=(c-d)/(c+d)
zero(trace-alpha*r*d*(c+d)/(c-d)**2*((c-d)/(c+d)-alpha))
zero(s.diff(trace,alpha).subs(alpha,alpha0)/2+r*d/(2*(c-d)))
zero(s.det(Ac).subs(alpha,alpha0)-r*c*c*d*(c-d)/(c+d)**3)
q=s.Matrix([c*d,-s.I*omega*(c+d)])
p=s.Matrix([omega*(c+d),-s.I*c*d])/(2*omega*c*d*(c+d))
inner=lambda z:(s.conjugate(p).T*z)[0]
zero(inner(q)-1)
def bilinear(z,w):
    return s.Matrix([-2*r*d/(c+d)*z[0]*w[0]-c*(z[0]*w[1]+z[1]*w[0]),(c-d)*(z[0]*w[1]+z[1]*w[0])])
g20=s.expand_complex(inner(bilinear(q,q)))
g11=s.expand_complex(inner(bilinear(q,s.conjugate(q))))
g21=inner(s.Matrix([-6*r*q[0]*q[0]*s.conjugate(q[0]),0]))
zero(g20-(c*d*(c*c-d*d-r*d)/(c+d)+s.I*omega*c*(c+d)))
zero(g11+r*c*d*d/(c+d)); zero(g21+3*r*c*c*d*d)
l1=s.re(s.I*g20*g11+omega*g21)/(2*omega**2)
zero(l1+r*c*c*d*d/omega)
print('PASS: Kuznetsov source equilibrium, trace derivative, frequency, p/q normalization and full first Lyapunov coefficient.')
