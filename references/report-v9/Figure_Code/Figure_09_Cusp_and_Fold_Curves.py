"""Figure 9. Trace the fold curves in the (m, beta) plane and take a slice at m = 3.4."""

import sys
from pathlib import Path
from fractions import Fraction as Q
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters, equilibria, jacobian, rhs

BLUE, ORANGE, GREY = "#245d87", "#b55422", "#536471"
plt.rcParams.update(
    {
        "font.size": 9,
        "pdf.fonttype": 42,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.axisbelow": True,
    }
)


def panels():
    fig, ax = plt.subplots(1, 2, figsize=(7.0, 2.65), layout="constrained")
    for a in ax:
        a.grid(alpha=0.17)
    return fig, ax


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


def cusp():
    # With r=k=e=1, alpha=10 and d=2, P(x)=10x^3-9x^2+(m-1)x-2 beta.
    z, m0, beta0 = Q(3, 10), Q(37, 10), Q(27, 200)
    theta = (1 - z) * (1 + 10 * z) / m0
    trace = z * (9 - 20 * z) - 2 * theta
    assert (m0 - 1) * z - 2 * beta0 - 9 * z * z + 10 * z**3 == 0
    assert m0 - 1 - 18 * z + 30 * z * z == 0 and 60 * z - 18 == 0
    assert trace == -Q(227, 370) and 20 * theta / trace == -Q(5600, 227)
    # At fixed z, det d(P,Px)/d(m,beta)=2.
    p = Parameters(1, 1, 10, float(m0), float(beta0), 1, 2)
    fig, (locus, section) = panels()
    rows = []
    for lo, hi, color, style, name in [
        (0.16, 0.30, ORANGE, "-", "Lower collision"),
        (0.30, 0.44, BLUE, "--", "Upper collision"),
    ]:
        X = np.linspace(lo, hi, 241)
        m = 1 + 18 * X - 30 * X**2
        beta = X * X * (9 - 20 * X) / 2
        locus.plot(m, beta, style, color=color, label=name, lw=2)
        for x, rate, b in zip(X, m, beta):
            sample = p.varied("m", rate).varied("beta", b)
            y = rate * x / 2 - b
            jac = jacobian((x, y), sample)
            rows.append(
                (
                    name,
                    x,
                    y,
                    rate,
                    b,
                    np.trace(jac),
                    np.linalg.det(jac),
                    np.max(abs(rhs(0, (x, y), sample))),
                )
            )
    locus.set(
        title="(a) Fold loci in original parameters",
        xlabel="Consumption rate $m$",
        ylabel=r"Interference scale $\beta$",
        xlim=(3.13, 3.75),
        ylim=(0.013, 0.145),
    )
    locus.plot(float(m0), float(beta0), "D", mfc="white", mec="#263745", ms=5)
    locus.annotate(
        "Triple root",
        (float(m0), float(beta0)),
        xytext=(-2, -42),
        textcoords="offset points",
        ha="right",
        fontsize=8,
        arrowprops={"arrowstyle": "-", "lw": 0.7},
    )
    locus.axvline(3.4, color=GREY, ls=":", lw=1)
    locus.legend(
        frameon=True,
        edgecolor="none",
        facecolor="white",
        framealpha=0.95,
        fontsize=8,
        loc="upper left",
    )

    branch_rows = []
    m = 3.4
    for lo, hi, c, ls in [
        (0.065, 0.20, ORANGE, "-"),
        (0.20, 0.40, GREY, "--"),
        (0.40, 0.56, BLUE, "-."),
    ]:
        X = np.linspace(lo, hi, 181)
        beta = (10 * X**3 - 9 * X**2 + (m - 1) * X) / 2
        section.plot(beta, X, ls, color=c, lw=1.8)
        for x, b in zip(X, beta):
            sample = p.varied("m", m).varied("beta", b)
            y = m * x / 2 - b
            branch_rows.append((m, b, x, y, np.linalg.det(jacobian((x, y), sample))))
    section.plot([0.10, 0.08], [0.20, 0.40], "o", ms=4, color="#263745")
    section.set(
        xlim=(0.06, 0.12),
        ylim=(0.03, 0.56),
        xlabel=r"Interference scale $\beta$",
        ylabel="Equilibrium prey density $X$",
        title=r"(b) Section at $m=3.4$",
    )

    count = []
    for b in (0.07, 0.09, 0.11):
        pts = equilibria(p.varied("m", m).varied("beta", b))
        count.append((b, [(q["x"], q["y"]) for q in pts]))
    assert [len(q[1]) for q in count] == [1, 3, 1]
    residual = max(row[-1] for row in rows)
    assert residual < 1e-13 and max(abs(row[-2]) for row in rows) < 1e-13
    save(fig)
    return {
        "triple_x": str(z),
        "m": str(m0),
        "beta": str(beta0),
        "triple_y": str(m0 * z / 2 - beta0),
        "transverse_trace": str(trace),
        "centre_cubic_coefficient": str(20 * theta / trace),
        "det_d_P_Px_d_m_beta": 2,
        "Pxxx": 60,
        "max_fold_field_residual": residual,
        "root_counts_and_coordinates_on_slice": count,
    }


if __name__ == "__main__":
    cusp()
