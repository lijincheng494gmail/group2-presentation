#!/usr/bin/env python3
"""Reproduce the exact algebra in the expanded Slide 08 notes.

Run with Python 3 and SymPy installed:
    python verify_nonlinear_terms.py

The original physical time is retained. This checks the derivative tensors,
the original-time Hopf coefficient, and the weighted nilpotent identity.
The local dynamical conclusions use the arguments in the accompanying notes.
"""

from itertools import product

import sympy as sp


def require_zero(expr, description):
    entries = list(expr) if isinstance(expr, sp.MatrixBase) else [expr]
    if any(sp.simplify(entry) != 0 for entry in entries):
        raise AssertionError(description)


def verify_hopf():
    x, y = sp.symbols("x y", real=True)
    r, k, alpha, m, beta, e, d = (
        sp.Integer(1), sp.Integer(1), sp.Integer(10),
        sp.Rational(24, 5), sp.Rational(6, 25), sp.Integer(1), sp.Integer(2),
    )
    f = r * (1 - x / k) * (1 + alpha * x)
    field = sp.Matrix([
        x * f - m * x * y / (beta + y),
        y * (e * m * x / (beta + y) - d),
    ])
    point = {x: sp.Rational(1, 5), y: sp.Rational(6, 25)}
    A = field.jacobian([x, y]).subs(point)
    omega = sp.sqrt(sp.Rational(7, 5))
    q = sp.Matrix([1, 1 - sp.I * omega])
    p = sp.Matrix([
        sp.Rational(1, 2) + sp.I / (2 * omega), -sp.I / (2 * omega),
    ])
    require_zero(field.subs(point), "The stated point must be an equilibrium.")
    require_zero(A * q - sp.I * omega * q, "Right eigenvector")
    require_zero(A.T * p + sp.I * omega * p, "Adjoint eigenvector")
    require_zero((sp.conjugate(p).T * q)[0] - 1, "Eigenvector normalization")

    variables = (x, y)

    def tensor(*vectors):
        order = len(vectors)
        return sp.Matrix([
            sp.simplify(sum(
                sp.diff(field[component], *(variables[j] for j in indices)).subs(point)
                * sp.prod(vectors[position][j] for position, j in enumerate(indices))
                for indices in product(range(2), repeat=order)
            ))
            for component in range(2)
        ])

    h11 = sp.simplify(-A.inv() * tensor(q, sp.conjugate(q)))
    h20 = sp.simplify((2 * sp.I * omega * sp.eye(2) - A).inv() * tensor(q, q))
    G21 = sp.simplify((sp.conjugate(p).T * (
        tensor(q, q, sp.conjugate(q))
        + 2 * tensor(q, h11)
        + tensor(sp.conjugate(q), h20)
    ))[0])
    G21 = sp.simplify(sp.expand_complex(G21))
    c_h = sp.simplify(sp.re(G21) / 2)
    require_zero(h11 - sp.Matrix([sp.Rational(30, 7), sp.Rational(72, 7)]), "h11")
    require_zero(h20 - sp.Matrix([
        sp.Rational(110, 21) + 8 * sp.sqrt(35) * sp.I / 21,
        sp.Rational(103, 21) - 29 * sp.sqrt(35) * sp.I / 21,
    ]), "h20")
    require_zero(G21 + sp.Rational(1525, 84) + 1513 * sp.sqrt(35) * sp.I / 588, "G21")
    require_zero(c_h + sp.Rational(1525, 168), "Original-time Hopf coefficient")
    print("Hopf example: A =", A)
    print("Hopf example: h11 =", h11)
    print("Hopf example: h20 =", sp.simplify(sp.expand_complex(h20)))
    print("Hopf example: G21 =", G21)
    print("Hopf example: c_H =", c_h)


def verify_nilpotent_identity():
    u, w, epsilon = sp.symbols("u w epsilon")
    m, z, zeta = sp.symbols("m z zeta", positive=True)
    x = z + u
    f = m * (1 - zeta) + m * zeta * u / z - m * zeta * u**2 / z**2
    d = m * zeta / (1 - zeta)
    beta_over_e = z * (1 - zeta)
    h = f - w / x
    # Exact transformed second component: w = F(x,y), and dot u = w.
    phi = (x * sp.diff(f, u) + w / x) * w - (
        x * h * (m - h) / m * (x * (m - h) / beta_over_e - d)
    )
    # Epsilon only collects weights; it does not change physical time or variables.
    weighted = sp.Poly(sp.series(
        phi.subs({u: epsilon * u, w: epsilon**2 * w}), epsilon, 0, 5,
    ).removeO().expand(), epsilon)
    phi3 = sp.factor(weighted.coeff_monomial(epsilon**3))
    phi4 = sp.factor(weighted.coeff_monomial(epsilon**4))
    A = m**2 * zeta**2 / z**2
    B = -m * zeta / (z * (1 - zeta))
    require_zero(phi3 - (-A * u**3 + B * u * w), "Nilpotent leading field")
    expected_phi4 = zeta * (
        -m**2 * zeta**2 * u**4 + m * z * (3 * zeta - 2) * u**2 * w + z**2 * w**2
    ) / (z**3 * (1 - zeta))
    require_zero(phi4 - expected_phi4, "Weight-four field")

    Q = w**2 - B * u**2 * w / 2 + A * u**4 / 2
    denominator = 25 * zeta**2 - 50 * zeta + 22
    correction_p = m**2 * zeta**2 * (30 * zeta**3 - 57 * zeta**2 + 21 * zeta + 2) / (
        2 * z**3 * (1 - zeta) * denominator
    )
    correction_q = m * zeta * (60 * zeta**4 - 213 * zeta**3 + 280 * zeta**2 - 164 * zeta + 36) / (
        2 * z**2 * (1 - zeta)**2 * denominator
    )
    Lambda = m * zeta * (15 * zeta**2 - 27 * zeta + 10) / (z**2 * denominator)
    V5 = correction_p * u**5 + correction_q * u**3 * w
    weight5 = w * sp.diff(Q, u) + phi3 * sp.diff(Q, w) - sp.diff(phi3, w) * Q
    weight6 = (
        w * sp.diff(V5, u) + phi3 * sp.diff(V5, w) - sp.diff(phi3, w) * V5
        + phi4 * sp.diff(Q, w) - sp.diff(phi4, w) * Q
    )
    require_zero(weight5, "Weight-five cancellation")
    require_zero(weight6 - Lambda * u**2 * Q, "Weight-six return identity")
    # Algebraic positivity on 0 < zeta < 1/3:
    # numerator >= 8/3, denominator >= 73/9, and B^2/A < 9/4 < 8.
    print("Nilpotent identity: weight-five term = 0")
    print("Nilpotent identity: weight-six term = Lambda * u^2 * Q")
    print("Nilpotent identity: Lambda =", sp.factor(Lambda))


if __name__ == "__main__":
    verify_hopf()
    verify_nilpotent_identity()
    print("All exact algebra checks passed; no numerical tolerances were used.")
