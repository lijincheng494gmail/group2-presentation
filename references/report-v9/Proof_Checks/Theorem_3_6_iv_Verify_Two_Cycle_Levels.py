"""Check the two transverse polynomial levels of Theorem 3.6(iv) in original time."""

from fractions import Fraction as R
from pathlib import Path
import json


class Poly:
    def __init__(self, terms=None):
        self.t = {k: R(v) for k, v in (terms or {}).items() if v}

    def __add__(self, other):
        other = cast(other)
        ans = self.t.copy()
        for k, v in other.t.items():
            ans[k] = ans.get(k, R(0)) + v
        return Poly(ans)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.t.items()})

    def __sub__(self, other):
        return self + -cast(other)

    def __rsub__(self, other):
        return cast(other) + -self

    def __mul__(self, other):
        ans = {}
        for (i, j), v in self.t.items():
            for (a, b), w in cast(other).t.items():
                ans[i + a, j + b] = ans.get((i + a, j + b), R(0)) + v * w
        return Poly(ans)

    __rmul__ = __mul__

    def __pow__(self, n):
        ans = cast(1)
        for _ in range(n):
            ans = ans * self
        return ans

    def diff(self, index):
        ans = {}
        for k, v in self.t.items():
            if k[index]:
                p = list(k)
                p[index] -= 1
                ans[tuple(p)] = v * k[index]
        return Poly(ans)

    def coeff(self, i, j):
        return self.t.get((i, j), R(0))

    def homogeneous(self, n):
        return Poly({k: v for k, v in self.t.items() if sum(k) == n})

    def serialize(self):
        return [
            {"u": i, "v": j, "coefficient": str(c)}
            for (i, j), c in sorted(self.t.items())
        ]


def cast(a):
    return a if isinstance(a, Poly) else Poly({(0, 0): R(a)})


u = Poly({(1, 0): 1})
v = Poly({(0, 1): 1})
e = R(187, 630)
m = R(17, 10)
beta = R(11, 250)
d0 = R(187, 630)
# Homogeneous terms at the critical point. Their cancellation is checked below.
V3 = Poly(
    {
        (3, 0): R(-8398, 4725),
        (2, 1): R(-146, 315),
        (1, 2): R(2560, 1071),
        (0, 3): R(-2000, 867),
    }
)
V4 = Poly(
    {
        (3, 1): R(23678, 693),
        (2, 2): R(-28789220, 742203),
        (1, 3): R(7415600, 742203),
        (0, 4): R(2292874000, 214496667),
    }
)
V5 = Poly(
    {
        (5, 0): R(-1932473198, 90767061),
        (4, 1): R(507533660, 90767061),
        (3, 2): R(-506859554000, 1543040037),
        (2, 3): R(5039673176000, 8743893543),
        (1, 4): R(-49014661600000, 148646190231),
        (0, 5): R(1110915200000, 120332630187),
    }
)
W = V3 + V4 + V5
eta = R(25000, 18513)


def field_at(X):
    d = e / beta * (4 * X**3 - 3 * X**2 + R(7, 10) * X)
    Y = e * m * X / d - beta
    D = beta + Y
    x = X + u
    y = Y + v
    # F=Fn/(D+v), G=Gn/(D+v): exact original dimensional numerators.
    Fn = (D + v) * x * (1 - x) * (1 + 4 * x) - m * x * y
    Gn = e * m * x * y - d * y * (D + v)
    assert Fn.coeff(0, 0) == Gn.coeff(0, 0) == 0
    a = Fn.coeff(1, 0) / D
    b = Fn.coeff(0, 1) / D
    c = Gn.coeff(1, 0) / D
    f = Gn.coeff(0, 1) / D
    T = a + f
    det = a * f - b * c
    Q = c * u**2 + (f - a) * u * v - b * v**2
    assert not (Q.diff(0) * (a * u + b * v) + Q.diff(1) * (c * u + f * v) - T * Q).t
    V = Q + W
    N = V.diff(0) * Fn + V.diff(1) * Gn - (D + v) * (T * Q + eta * Q**2)
    return dict(
        X=X,
        Y=Y,
        d=d,
        D=D,
        Fn=Fn,
        Gn=Gn,
        J=[[a, b], [c, f]],
        T=T,
        det=det,
        Q=Q,
        V=V,
        N=N,
    )


critical = field_at(R(1, 10))
assert critical["d"] == d0 and critical["T"] == 0 and critical["det"] == R(121, 2500)
assert all(sum(k) >= 6 for k in critical["N"].t)
assert eta == R(25, 99) / R(
    187, 1000
)  # independent consistency with original-time Hopf amplitude

z = field_at(R(1, 10) + R(1, 10**10))
X, Y, d, D, T, Q, V, N = [z[k] for k in ["X", "Y", "d", "D", "T", "Q", "V", "N"]]
assert T < 0 and z["det"] > 0 and R(0) < d - d0 < R(1, 200)
assert all(sum(k) >= 3 for k in N.t)
# P=(x-X)[4x^2+(4X-3)x+4X^2-3X+7/10] has exactly one real root.
quad_disc = (4 * X - 3) ** 2 - 16 * (4 * X * X - 3 * X + R(7, 10))
assert quad_disc < 0
s = d * beta / (e * m)
assert 0 < s < X < 1 and Y > 0
# Q >= lower*(u^2+v^2) by Sylvester's criterion.
lower = R(2, 25)
h11 = Q.coeff(2, 0)
h12 = Q.coeff(1, 1) / 2
h22 = Q.coeff(0, 2)
assert h11 > lower and (h11 - lower) * (h22 - lower) - h12 * h12 > 0
R2 = R(21, 10**6)
R1 = R2 / 4
assert min(X, Y, D) > R2
A = sum(abs(co) * R2 ** (sum(k) - 2) for k, co in W.t.items())
Arad = sum(sum(k) * abs(co) * R2 ** (sum(k) - 2) for k, co in W.t.items())
assert A < lower / 4 and Arad < 2 * lower
# These convenient printed bounds are also exact.
assert A < R(1, 5000) and Arad < R(1, 2000)
L1 = -T / (4 * eta)
L2 = -4 * T / eta
assert 0 < L1 < L2
assert R(3, 4) * lower * R1**2 > L1 and R(3, 4) * lower * R2**2 > L2
M1 = 2 * T * T / (15 * eta)
M2 = 176 * T * T / (25 * eta)


def remainder_bound(radius):
    return sum(abs(co) * radius ** sum(k) for k, co in N.t.items()) / (D - radius)


B1 = remainder_bound(R1)
B2 = remainder_bound(R2)
assert B1 < M1 / 5 and B2 < M2 / 5
# Hence dotV <= -4M1/5 on V=L1, and dotV >= 4M2/5 on V=L2.
result = {
    "arithmetic": "Python fractions.Fraction",
    "parameters": dict(
        r="1", k="1", alpha="4", m=str(m), beta=str(beta), e=str(e), d=str(d)
    ),
    "equilibrium": dict(x=str(X), y=str(Y)),
    "path": {
        "fixed": ["r", "k", "alpha", "m", "beta", "e"],
        "changed": "d",
        "d0": str(d0),
        "d_minus_d0": str(d - d0),
        "d_decimal_display_only": float(d),
    },
    "s": str(s),
    "trace": str(T),
    "determinant": str(z["det"]),
    "quadratic_factor_discriminant": str(quad_disc),
    "J": [[str(a) for a in row] for row in z["J"]],
    "Q": Q.serialize(),
    "W3": V3.serialize(),
    "W4": V4.serialize(),
    "W5": V5.serialize(),
    "eta": str(eta),
    "N": N.serialize(),
    "bounds": {
        "Q_eigenvalue_lower": str(lower),
        "radius_inner": str(R1),
        "radius_outer": str(R2),
        "level_inner": str(L1),
        "level_outer": str(L2),
        "W_relative_norm_bound": str(A),
        "radial_error_bound": str(Arad),
        "inner_main_margin": str(M1),
        "outer_main_margin": str(M2),
        "inner_remainder_bound": str(B1),
        "outer_remainder_bound": str(B2),
        "inner_error_margin_ratio": str(B1 / M1),
        "outer_error_margin_ratio": str(B2 / M2),
        "ratio_display_only": [float(B1 / M1), float(B2 / M2)],
        "certified_ratio_upper_bound": "1/5",
    },
}
reference = Path(__file__).with_name("Theorem_3_6_iv_Two_Cycle_Level_Bounds.json")
assert result == json.loads(reference.read_text())
print("The inner level is crossed inwards and the outer level outwards.")
print("Both remainder-to-margin ratios are strictly below 1/5.")
