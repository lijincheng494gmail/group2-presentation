"""Check the supplementary closure of Haque's source global-stability proof.

These identities are derived directly from Haque (2011), equation (2.1),
and support the source-side nullcline and boundedness argument in P12.2.
The elementary sign argument for uniqueness is written in the README;
symbolic equality checks do not by themselves prove a global theorem.
"""
import sympy as s

u, v, r, k, m, a, b, c, e, d, h = s.symbols(
    'u v r k m a b c e d h', positive=True)
Q = a*u+b*v+c
F = r*u*(1-u/k)-m*u*v/Q
G = e*m*u*v/Q-d*v-h*v**2
J = s.Matrix([F, G]).jacobian([u, v])
# At an interior equilibrium these substitutions encode F/u=G/v=0.
eq = {r: m*v/(Q*(1-u/k)), d: e*m*u/Q-h*v}
expected = s.Matrix([
    [u*(-r/k+m*a*v/Q**2), -m*u*(a*u+c)/Q**2],
    [e*m*v*(b*v+c)/Q**2, -e*m*b*u*v/Q**2-h*v],
])
assert (J-expected).subs(eq).applyfunc(s.factor) == s.zeros(2)

M=e*m-a*(d+h*v)
N=(d+h*v)*(b*v+c)
U=N/M
assert s.factor(G.subs(u,U)) == 0
assert s.factor(s.diff(U,v)-(s.diff(N,v)*M+a*h*N)/M**2) == 0
assert s.factor(U.subs(v,0)-d*c/(e*m-a*d)) == 0

# The derivative at a zero of F/U is obtained without treating U as constant.
H=F.subs(u,U)/U
chain=(J[0,0].subs(u,U)*s.diff(U,v)+J[0,1].subs(u,U))/U
assert s.factor(s.diff(H,v)-chain+F.subs(u,U)*s.diff(U,v)/U**2) == 0

Wdot=e*F+G
bound=s.factor(Wdot+d*(e*u+v))
assert s.factor(bound-(e*u*(r*(1-u/k)+d)-h*v**2)) == 0
constant=e*k*(r+d)**2/(4*r)
assert s.factor(constant-e*u*(r*(1-u/k)+d)
                -e*r/k*(u-k*(r+d)/(2*r))**2) == 0

print('PASS: Haque interior Jacobian, increasing predator nullcline, '
      'zero-crossing derivative, and dissipative bound (exact identities).')
