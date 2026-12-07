"""Seven-parameter predator–prey model in the original density and time units.

The state is (x, y), with prey first. Parameters are ordered r, k, alpha, m, beta, e, d.
"""

from dataclasses import asdict, dataclass, replace
from fractions import Fraction

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def number(value):
    return float(Fraction(value)) if isinstance(value, str) else float(value)


@dataclass(frozen=True)
class Parameters:
    r: float
    k: float
    alpha: float
    m: float
    beta: float
    e: float
    d: float

    def __post_init__(self):
        if not all(np.isfinite(v) and v > 0 for v in asdict(self).values()):
            raise ValueError("All original parameters must be positive and finite.")
        if self.alpha * self.k <= 1:
            raise ValueError("This package studies alpha*k > 1.")

    @classmethod
    def from_dict(cls, d):
        return cls(**{key: number(val) for key, val in d.items()})

    def varied(self, name, value):
        return replace(self, **{name: number(value)})

    @property
    def s(self):
        """Break-even prey density for a rare predator."""
        return self.d * self.beta / (self.e * self.m)

    @property
    def xp(self):
        """Prey density at the maximum of per-capita prey growth."""
        return (self.alpha * self.k - 1) / (2 * self.alpha)

    @property
    def c2(self):
        """Linear coefficient of per-capita growth (b_f in the report)."""
        return self.r * (self.alpha - 1 / self.k)

    @property
    def c3(self):
        """Magnitude of the negative quadratic coefficient in prey growth (a_f in the report)."""
        return self.r * self.alpha / self.k


def f(x, p):
    return p.r * (1 - x / p.k) * (1 + p.alpha * x)


def fp(x, p):
    return p.c2 - 2 * p.c3 * x


def rhs(t, state, p):
    x, y = state
    consumption = p.m * x * y / (p.beta + y)
    return np.array([x * f(x, p) - consumption, p.e * consumption - p.d * y])


def jacobian(state, p):
    x, y = state
    return np.array(
        [
            [
                f(x, p) + x * fp(x, p) - p.m * y / (p.beta + y),
                -p.m * x * p.beta / (p.beta + y) ** 2,
            ],
            [p.e * p.m * y / (p.beta + y), p.e * p.m * x * p.beta / (p.beta + y) ** 2 - p.d],
        ]
    )


def polynomial(x, p):
    return p.m * (x - p.s) - x * f(x, p)


def equilibrium_record(x, p, critical=False):
    y = p.beta * (x / p.s - 1)
    j = jacobian((x, y), p)
    tr, det = float(np.trace(j)), float(np.linalg.det(j))
    eig = np.linalg.eigvals(j)
    scale = max(1.0, np.max(np.abs(j)))
    if critical or abs(det) < 1e-9 * scale**2 or abs(tr) < 1e-9 * scale:
        kind = "critical/near-critical: linearization inconclusive"
    elif det < 0:
        kind = "saddle"
    elif tr < 0:
        kind = "sink"
    else:
        kind = "source"
    return dict(
        x=float(x),
        y=float(y),
        trace=tr,
        determinant=det,
        eigenvalues=[[float(z.real), float(z.imag)] for z in eig],
        kind=kind,
        polynomial_residual=float(polynomial(x, p)),
        field_residual=float(np.linalg.norm(rhs(0, (x, y), p), np.inf)),
    )


class NearCriticalRootError(RuntimeError):
    """Raised when floating-point arithmetic cannot resolve the feasible roots."""


def equilibria(p):
    """Return feasible simple equilibria in order of increasing prey density.

    NearCriticalRootError signals a possible multiple root or an unresolved
    root near a boundary. Such cases require an exact root count.
    """
    if p.s >= p.k:
        return []
    if p.k - p.s <= 1e-12 * max(p.k, p.s):
        raise NearCriticalRootError(
            "Coexistence interval is too close to the boundary; use exact analysis."
        )

    # Zeros of P' partition the feasible interval into monotone pieces.
    discriminant = p.c2**2 - 3 * p.c3 * (p.m - p.r)
    endpoints = [p.s, p.k]
    if discriminant >= 0:
        offset = np.sqrt(discriminant)
        stationary = ((p.c2 - offset) / (3 * p.c3), (p.c2 + offset) / (3 * p.c3))
        endpoints.extend(x for x in stationary if p.s < x < p.k)
    endpoints = sorted(set(endpoints))
    values = [polynomial(x, p) for x in endpoints]
    tolerance = 1e-12 * max(1.0, p.m * p.k, p.r * p.k, p.c3 * p.k**3)
    if any(abs(value) <= tolerance for value in values[1:-1]):
        raise NearCriticalRootError(
            "Stationary value is near zero; use exact root multiplicity analysis."
        )

    equilibria_found = []
    for i, (left, right) in enumerate(zip(endpoints, endpoints[1:])):
        if values[i] * values[i + 1] < 0:
            root = brentq(polynomial, left, right, args=(p,), xtol=1e-14 * p.k, rtol=1e-14)
            if not p.s < root < p.k:
                raise NearCriticalRootError(
                    "The root is unresolved at the feasible-interval boundary."
                )
            equilibria_found.append(equilibrium_record(root, p))
    return equilibria_found


def integrate(p, initial, end, settings, times=None):
    if min(initial) <= 0:
        raise ValueError("Strictly positive initial densities are required.")
    options = dict(settings)
    if options["method"] in ["Radau", "BDF"]:
        options["jac"] = lambda t, z: jacobian(z, p)
    sol = solve_ivp(lambda t, z: rhs(t, z, p), (0, end), initial, dense_output=True, **options)
    if not sol.success:
        raise RuntimeError(sol.message)
    if times is not None:
        values = sol.sol(times)
        if not np.all(np.isfinite(values)) or np.min(values) <= 0:
            raise RuntimeError(
                "Output nonpositive/nonfinite: adjust numerical settings; do not clip."
            )
    return sol
