"""Figure 1. Plot the crossing at the invasion threshold and the bound on the weighted density e*x + y."""

import sys
from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters, f, jacobian, polynomial, rhs

BLUE, RED, GREY = "#17647a", "#a74924", "#465260"
plt.rcParams.update(
    {
        "font.size": 9,
        "axes.titlesize": 10,
        "legend.fontsize": 8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
    }
)


def save(fig):
    for ax in fig.axes:
        ax.grid(alpha=0.17)
    metadata = {"CreationDate": None, "ModDate": None}
    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUTPUT, bbox_inches="tight", pad_inches=0.045, metadata=metadata)
    fig.savefig(OUTPUT.with_suffix(".png"), dpi=300, bbox_inches="tight", pad_inches=0.045)
    plt.close(fig)


def critical_branch(m):
    p = Parameters(2, 3, 2 / 3, m, 5, 5 / 3, 2)
    x = brentq(lambda u: polynomial(u, p), 2.6, 3.4, xtol=1e-14)
    y = p.e * m * x / p.d - p.beta
    slow = np.max(np.linalg.eigvals(jacobian((x, y), p)).real)
    return x, y, slow, np.max(np.abs(rhs(0, (x, y), p)))


def threshold():
    ms = np.linspace(1.8, 2.2, 81)
    roots = np.array([critical_branch(m) for m in ms])
    small = 1e-5
    y_slope = (critical_branch(2 + small)[1] - critical_branch(2 - small)[1]) / (2 * small)
    assert abs(y_slope - 15 / 8) < 1e-8 and roots[:, 3].max() < 2e-13
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.18, 2.85), layout="constrained")
    a.axhspan(-0.5, 0, color="#eef0f2")
    a.axhline(0, color=GREY, ls=":", lw=1.7, label="Boundary equilibrium")
    for mask, style, color, label in [
        (ms <= 2, "--", RED, "Extended branch"),
        (ms >= 2, "-", BLUE, "Feasible branch"),
    ]:
        a.plot(ms[mask], roots[mask, 1], style, color=color, label=label, lw=2)
    a.plot(2, 0, "o", mfc="white", mec="black", ms=4)
    a.set(
        xlabel="Consumption rate $m$",
        ylabel="Equilibrium predator density $Y$",
        ylim=(-0.42, 0.40),
        title="(a) Transcritical exchange",
    )
    a.legend(frameon=False, loc="upper left")
    # At m=2.2 the comparison bound applies to the weighted density e*x+y.
    p = Parameters(2, 3, 2 / 3, 2.2, 5, 5 / 3, 2)
    xc = (2 * p.c2 + np.sqrt(4 * p.c2**2 + 12 * p.c3 * (p.r + p.d))) / (6 * p.c3)
    cap = p.e * xc * (f(xc, p) + p.d) / p.d
    start = np.array([10, 12])
    w0 = p.e * start[0] + start[1]
    ts = np.linspace(0, 4, 501)
    options = dict(t_eval=ts, rtol=1e-11, atol=1e-13, method="DOP853")
    sol = solve_ivp(lambda t, z: rhs(t, z, p), (0, 4), start, max_step=0.035, **options)
    fine = solve_ivp(lambda t, z: rhs(t, z, p), (0, 4), start, max_step=0.015, **options)
    assert sol.success and fine.success and sol.y.min() > 0
    w = p.e * sol.y[0] + sol.y[1]
    bound = cap + (w0 - cap) * np.exp(-p.d * ts)
    error = np.max(abs(sol.y - fine.y))
    assert np.max(w - bound) < 1e-12 and error < 5e-9
    b.plot(ts, w, color=BLUE, lw=2, label="Population weight $ex+y$")
    b.plot(ts, bound, "--", color=RED, lw=1.6, label="Analytical upper bound")
    b.axhline(cap, color=GREY, ls=":", lw=1.3, label="$C_W/d$")
    b.set(
        xlabel="Original time $t$", ylabel="Weighted density", title="(b) Entry from high densities"
    )
    b.legend(frameon=False, loc="upper right")
    save(fig)

    return dict(
        branch_derivative=y_slope,
        max_field_residual=roots[:, 3].max(),
        absorbing_limit=cap,
        maximum_trajectory_change=error,
        bound_margin_at_t4=bound[-1] - w[-1],
    )


if __name__ == "__main__":
    threshold()
