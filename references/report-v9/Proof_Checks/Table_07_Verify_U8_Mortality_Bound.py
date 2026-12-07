"""Verify the U8 boundary on the mortality slice used in the report (SymPy)."""

import sympy as sp


def main():
    d, x = sp.symbols("d x", positive=True)
    r, k, alpha = 1, 1, 10
    m, beta, e = sp.Rational(24, 5), sp.Rational(12, 25), 1
    f = r * (1 - x / k) * (1 + alpha * x)
    s = d * beta / (e * m)
    polynomial = m * (x - s) - x * f
    assert sp.expand(
        sp.diff(polynomial, x) - 30 * (x - sp.Rational(3, 10)) ** 2
    ) == sp.Rational(11, 10)
    assert s == d / 10

    # The branch is a sink above the trace zero enclosed in Theorem 3.5(iii).
    d_of_x = sp.solve(polynomial, d)[0]
    trace = x * sp.diff(f, x) - d * (1 - s / x)
    trace_polynomial = sp.factor(288 * trace.subs(d, d_of_x) / x)
    z_left = sp.Rational(330021955, 10**9)
    z_right = sp.Rational(330021956, 10**9)
    assert trace_polynomial.subs(x, z_left) > 0 > trace_polynomial.subs(x, z_right)
    assert d_of_x.subs(x, z_right) < sp.Rational(33, 25)

    # Before d=2(m-r), U8 requires (em/beta) [2(m-r)-d]^2 <= 4 b_f d (2m-d).
    b_f, c_g = 9, e * m / beta
    cutoff = 2 * (m - r)
    comparison = c_g * (cutoff - d) ** 2 - 4 * b_f * d * (2 * m - d)
    q = 115 * d**2 - 1244 * d + 1444
    assert sp.expand(comparison - sp.Rational(2, 5) * q) == 0
    lower = (622 - 6 * sp.sqrt(6134)) / 115
    assert sp.simplify(q.subs(d, lower)) == 0
    assert q.subs(d, sp.Rational(33, 25)) > 0 > q.subs(d, sp.Rational(4, 3))
    assert q.subs(d, cutoff) < 0
    assert sp.Rational(33, 25) < lower < sp.Rational(4, 3) < cutoff < 10
    # At and above cutoff the positive part in K vanishes, and mu=b_f.
    assert cutoff == sp.Rational(38, 5) and b_f > 0
    print("U8 boundary:", lower)
    print("d_c < 33/25 < d_D < 4/3; the unique equilibrium is a sink at equality.")


if __name__ == "__main__":
    main()
