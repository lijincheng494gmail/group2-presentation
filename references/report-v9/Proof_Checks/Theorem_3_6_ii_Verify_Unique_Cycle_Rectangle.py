"""Check the 32 Bernstein patches for the periodic-orbit uniqueness criterion."""

from pathlib import Path
import sympy as S
import json

x, d, s, z = S.symbols("x d s z")
Q = S.Rational
f = 2 + 6 * x - Q(20, 9) * x * x
P = x * (24 - f) - 24 * s
N = 24 * x * S.diff(f, x) - d * f
W = S.expand(N * S.diff(P, x) - S.diff(N, x) * P)
# Original parameter region d in [5,7], s in [15/28,5/9].
assert S.diff(W, d, 2) == S.diff(W, s, 2) == 0
cert = []
for dv in [5, 7]:
    for sv in [Q(15, 28), Q(5, 9)]:
        for j in range(8):
            a = Q(3 * j, 8)
            b = Q(3 * (j + 1), 8)
            poly = S.Poly(W.subs({d: dv, s: sv, x: a + (b - a) * z}), z)
            n = poly.degree()
            cs = [S.expand(poly.as_expr()).coeff(z, i) for i in range(n + 1)]
            bs = [
                sum(cs[i] * S.binomial(k, i) / S.binomial(n, i) for i in range(k + 1))
                for k in range(n + 1)
            ]
            assert min(bs) > 0, (dv, sv, j, bs)
            cert.append(
                dict(
                    d=dv,
                    s=str(sv),
                    interval=[str(a), str(b)],
                    bernstein=[str(c) for c in bs],
                )
            )
# Common root bracket and positive N across it by concavity/endpoint checks.
a, b = Q(3, 5), Q(4, 5)
assert max(P.subs({x: a, s: v}) for v in [Q(15, 28), Q(5, 9)]) < 0
assert min(P.subs({x: b, s: v}) for v in [Q(15, 28), Q(5, 9)]) > 0
# N concave in x, affine in d; hence endpoints suffice.
nb = [N.subs({x: v, d: w}) for v in [a, b] for w in [5, 7]]
assert min(nb) > 0
# P'>= minimal quadratic; m>max f.
assert S.diff(P, x).subs(x, Q(9, 10)) == Q(83, 5)
assert 24 - f.subs(x, Q(27, 20)) == Q(359, 20)

result = dict(
    original_parameters={
        "r": 2,
        "k": 3,
        "alpha": "10/3",
        "m": 24,
        "beta": 5,
        "d": "[5,7]",
        "s": "[15/28,5/9]",
        "e": "5*d/(24*s)",
    },
    f=str(f),
    P=str(P),
    N=str(N),
    W=str(W),
    root_bracket=[str(a), str(b)],
    N_lower=str(min(nb)),
    Pprime_lower="83/5",
    m_minus_max_f="359/20",
    bernstein_min=str(min(Q(c) for row in cert for c in row["bernstein"])),
    patches=cert,
)
reference = Path(__file__).with_name(
    "Theorem_3_6_ii_Unique_Cycle_Bernstein_Coefficients.json"
)
assert result == json.loads(reference.read_text())
print(
    f"{len(cert)} patches; smallest Bernstein coefficient = {result['bernstein_min']}."
)
