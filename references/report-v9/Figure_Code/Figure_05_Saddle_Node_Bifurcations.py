"""Figure 5. Plot the coexistence branches on either side of the two saddle-node collisions."""

import sys
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters, equilibria, f, jacobian, rhs

BLUE, ORANGE, GREY = "#245d87", "#b55422", "#536471"
COLORS = (ORANGE, GREY, BLUE)
STYLES = ("-", "--", "-.")
NAMES = ("Low", "Middle", "High")
plt.rcParams.update(
    {
        "font.size": 9,
        "pdf.fonttype": 42,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.axisbelow": True,
    }
)


def save(fig):
    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(
        OUTPUT,
        bbox_inches="tight",
        pad_inches=0.08,
        metadata={"CreationDate": None, "ModDate": None},
    )
    fig.savefig(OUTPUT.with_suffix(".png"), dpi=300, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def two_panels():
    fig, ax = plt.subplots(1, 2, figsize=(7.0, 2.70), layout="constrained")
    for a in ax:
        a.grid(alpha=0.17)
    return fig, ax


def y_of(x, p):
    return p.e * p.m * x / p.d - p.beta


def folds():
    p = Parameters(17 / 3, 17 / 3, 1, 12, 8 / 3, 1, 1)
    C = p.d * p.beta / p.e

    def mu(x):
        return f(x, p) + C / x

    bounds = (0.55, 1.0, 2.0, 3.2)
    fig, (branch, scaling) = two_panels()
    curve, errors = [], []
    for i, (left, right) in enumerate(zip(bounds[:-1], bounds[1:])):
        X = np.linspace(left, right, 351)
        m = mu(X)
        branch.plot(m, X, STYLES[i], color=COLORS[i], label=NAMES[i], lw=2)
        for x, rate in zip(X, m):
            p_at = p.varied("m", rate)
            y = y_of(x, p_at)
            err = np.linalg.norm(rhs(0, (x, y), p_at), np.inf)
            errors.append(err)
            curve.append((NAMES[i], rate, x, y, err))
    branch.set(
        xlim=(11.86, 12.46),
        ylim=(0.50, 2.95),
        xlabel="Consumption rate $m$",
        ylabel="Equilibrium prey density $X$",
        title="(a) Two ordinary folds",
    )
    branch.plot([12, 37 / 3], [1, 2], "o", ms=4, color="#202830")
    branch.legend(frameon=False, fontsize=8, loc="upper right")

    spectra = []
    for rate in (11.95, 73 / 6, 12.4):
        for rank, eq in enumerate(equilibria(p.varied("m", rate)), start=1):
            spectra.append(
                (rate, rank, eq["x"], eq["y"], eq["trace"], eq["determinant"], eq["kind"])
            )
    assert [z[-1] for z in spectra] == ["sink", "source", "saddle", "sink", "source"]

    rates = np.geomspace(1e-7, 0.03, 10)
    measurements = []
    for loc, z, direction, c, color, mark in [
        ("Lower", 1.0, 1, np.sqrt(3 / 5), ORANGE, "o"),
        ("Upper", 2.0, -1, np.sqrt(3 / 2), BLUE, "s"),
    ]:
        mfold = mu(z)
        other = p.k - 1 / p.alpha - 2 * z
        fold_param = p.varied("m", mfold)
        J = jacobian((z, y_of(z, fold_param)), fold_param)
        assert abs(np.linalg.det(J)) < 3e-14 and np.trace(J) > 0
        assert abs(mu(other) - mfold) < 1e-14
        half_gaps = []
        for delta in rates:
            m = mfold + direction * delta
            left, right = (p.s * 0.5, 2.0) if loc == "Lower" else (1.0, p.k)
            xa = brentq(lambda x: mu(x) - m, left, z, xtol=1e-14)
            xb = brentq(lambda x: mu(x) - m, z, right, xtol=1e-14)
            half = (xb - xa) / 2
            half_gaps.append(half)
            measurements.append(
                (
                    loc,
                    z,
                    other,
                    mfold,
                    np.trace(J),
                    delta,
                    m,
                    xa,
                    xb,
                    half,
                    half / np.sqrt(delta),
                    c,
                )
            )
        assert abs(half_gaps[0] / np.sqrt(rates[0]) - c) < 1e-6
        scaling.loglog(rates, c * np.sqrt(rates), color=color, lw=1.4, ls="--")
        scaling.loglog(
            rates,
            half_gaps,
            linestyle="none",
            marker=mark,
            ms=4.3,
            mfc="white",
            mec=color,
            label=loc + " pair",
        )
    scaling.set(
        title="(b) Opening of each fold",
        xlabel="Distance from the fold $|m-m_f|$",
        ylabel="Half-gap in prey density",
    )
    scaling.legend(loc="lower right", frameon=False, fontsize=8)

    save(fig)
    assert max(errors) < 1e-11
    return {
        "max_full_field_residual": max(errors),
        "scaled_half_gap_at_1e-7": {m[0]: m[-2] for m in measurements if m[5] == rates[0]},
    }


if __name__ == "__main__":
    folds()
