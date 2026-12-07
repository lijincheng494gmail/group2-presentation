"""Independent checks for source-model expansions on P3/P4/P6/P7.

These verify displayed identities and numerical substitutions. They do not
replace the trajectory and persistence arguments written in the paired notes.
Run: python 'Detailed Explanation for Slide 03/verify_source_boundary.py'
"""
import math
import sympy as s


def zero(expression):
    result = s.factor(expression)
    assert result == 0, result


# Haque (2011), Eq. (2.1): actual logistic/BD/competition equations.
x, y, t = s.symbols('x y t', positive=True)
r, k, a, b, c, e, d, h, m = s.symbols('r k a b c e d h m', positive=True)
Q = a*x + b*y + c
F = r*x*(1-x/k) - m*x*y/Q
G = e*m*x*y/Q - d*y - h*y*y
J = s.Matrix([F, G]).jacobian([x, y])
q0 = a*k+c
assert J.subs({x: k, y: 0}) == s.Matrix([[-r, -m*k/q0], [0, e*m*k/q0-d]])
x0, y0 = s.symbols('x0 y0', positive=True)
axis_x = k/(1+(k/x0-1)*s.exp(-r*t))
axis_y = d*y0*s.exp(-d*t)/(d+h*y0*(1-s.exp(-d*t)))
zero(s.diff(axis_x, t)-r*axis_x*(1-axis_x/k))
zero(s.diff(axis_y, t)+d*axis_y+h*axis_y**2)
zero(axis_x.subs(t, 0)-x0)
zero(axis_y.subs(t, 0)-y0)

Wdot = e*F+G
zero(Wdot-(e*r*x*(1-x/k)-d*y-h*y*y))
CH = e*k*(r+d)**2/(4*r)
zero(CH-(Wdot+d*(e*x+y))-(e*r/k*(x-k*(r+d)/(2*r))**2+h*y*y))
Ldot = (x-k)*F+(y+1)*G
expanded = -r*x*(x-k)**2/k-m*x*x*y/Q+m*(k+e)*x*y/Q+e*m*x*y*y/Q-d*y-(d+h)*y*y-h*y**3
zero(Ldot-expanded)
print('PASS: source boundary Jacobian, exact axis solutions, weighted bound and Lyapunov derivative.')

# Exact source transcritical projections, including the factor e absent in print.
m0 = d*q0/(e*k)
q = s.Matrix([-d/(e*r), 1])
p = s.Matrix([0, 1])
field = s.Matrix([F, G])
at_boundary = {x: k, y: 0, m: m0}
assert J.subs(at_boundary)*q == s.zeros(2, 1)
assert J.subs(at_boundary).T*p == s.zeros(2, 1)
assert (p.T*q)[0] == 1
mixed = (p.T*field.diff(m).jacobian([x, y]).subs(at_boundary)*q)[0]
zero(mixed-e*k/q0)
hessian_projection = (q.T*s.hessian(G, [x, y]).subs(at_boundary)*q)[0]
C = h+d*b/q0+d*d*c/(e*r*k*q0)
zero(hessian_projection+2*C)
print('PASS: source transcritical eigenvectors and mixed/quadratic projections.')

# Cubic/Jacobian identity along the actual source predator nullcline.
z = s.symbols('z', positive=True)
M = e*m-a*(d+h*z)
N = (d+h*z)*(b*z+c)
X = N/M
cubic = k*z*M*M-r*e*(b*z+c)*(k*M-N)
curve = {x: X, y: z}
gamma = s.factor(F.subs(curve))
factor = (d+h*z)/(k*e*M*M)
zero(gamma+factor*cubic)
zero(G.subs(curve))
gx = s.factor(s.diff(G, x).subs(curve))
det = s.factor(J.det().subs(curve))
zero(det+gx*s.diff(gamma, z))
zero(gx*factor-z*(d+h*z)/(k*e*e*m*(b*z+c)))
print('PASS: source nullcline elimination and determinant/cubic-slope prefactor.')

# Source parameter selection from Table 7. Compute in log form to avoid underflow.
rn, kn, an, bn, cn, en, dn, hn, mn = .806, 100., 15., 16., 17., .333, .3, .01, 20.
mc = dn*(an*kn+cn)/(en*kn)
assert abs(mc-13.666666666666667) < 1e-12
CHn = en*kn*(rn+dn)**2/(4*rn)
MH = CHn/dn+1
sH = dn*cn/(en*mn-an*dn)
xminus = dn*cn/(2*en*mn)
xplus = (sH+kn)/2
assert 0 < xminus < sH < xplus < kn
AH = 2*mn*MH/(cn*dn)
log_ex = math.log(xminus)-AH
qplus = rn*(1-xplus/kn)
Qplus = an*xplus+cn
gplus = en*mn*xplus/Qplus-dn
KH = hn+en*mn*xplus*bn/Qplus**2
eta = min(cn*qplus/(2*mn), gplus/(2*KH))
gammaH = qplus/2
rho = en*mn*xplus/(Qplus+bn*eta)-dn-hn*eta
assert mn*eta/cn <= qplus/2+1e-14
assert rho >= gplus/2 > 0
DH = dn+hn*MH
TH = (math.log(xplus)-log_ex)/gammaH
log_ey = math.log(eta)-DH*TH
assert abs(log_ex/math.log(10)+147.27705420082162) < 1e-10
assert abs(log_ey/math.log(10)+554.4522168419212) < 1e-10
print('PASS: explicit source persistence constants and lower-bound logarithms.')

params = {r:s.Rational(806,1000), k:100, a:15, b:16, c:17,
          e:s.Rational(333,1000), d:s.Rational(3,10), h:s.Rational(1,100), m:20}
polynomial = s.Poly(cubic.subs(params), z)
roots = s.nroots(polynomial, n=25)
positive = [float(s.re(q)) for q in roots if abs(float(s.im(q))) < 1e-15 and float(s.re(q)) > 0]
assert len(positive) == 1
Y = positive[0]
XX = float(X.subs(params).subs(z, Y))
assert abs(Y-9.251260741) < 1e-9
assert abs(XX-83.868425094) < 1e-9
actual = J.subs(params).subs({x:XX,y:Y})
T,D = float(s.trace(actual)),float(actual.det())
assert abs(T+.6943768803) < 1e-9
assert abs(D-.0801113424) < 1e-9
predicted = float((z*(d+h*z)/(k*e*e*m*(b*z+c))*s.diff(cubic,z)).subs(params).subs(z,Y))
assert abs(D-predicted) < 1e-11
for value in field.subs(params).subs({x:XX,y:Y}):assert abs(float(value)) < 1e-10
print('PASS: P7 source cubic root, original-equation residuals, spectrum and independent determinant.')

# Our fold family, preserving the actual time variable.
Xown, mown = s.symbols('Xown mown')
f = s.Rational(17,3)+s.Rational(14,3)*Xown-Xown**2
P = mown*Xown-s.Rational(8,3)-Xown*f
for z0,mf,T0,A0,B0 in [(1,12,s.Rational(17,9),s.Rational(7,17),-s.Rational(35,51)),
                        (2,s.Rational(37,3),s.Rational(49,111),s.Rational(198,49),s.Rational(132,49))]:
    eq={Xown:z0,mown:mf}
    zero(P.subs(eq));zero(s.diff(P,Xown).subs(eq))
    theta=1-s.Rational(8,3)/(mf*z0)
    T= z0*s.diff(f,Xown).subs(Xown,z0)-theta
    assert T==T0
    assert theta/T*s.diff(P,mown).subs(eq)==A0
    assert theta/(2*T)*s.diff(P,Xown,2).subs(eq)==B0
print('PASS: both original-time fold traces and quadratic/parameter coefficients.')

# Megretski Example 8.2: explicit critical scalar solution.
beta=s.symbols('beta',real=True)
solution=x0/s.sqrt(1-2*beta*x0*x0*t)
zero(s.diff(solution,t)-beta*solution**3)
print('PASS: Megretski critical cubic solution (on its interval of existence).')
