"""Figure 3. Compare phase portraits below, at and above the predator invasion threshold."""

import sys
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
from scipy.integrate import solve_ivp

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters, equilibria, f, rhs

TEAL = "#17677b"
RED = "#a54d26"
DARK = "#243948"
plt.rcParams.update(
    {
        "font.size": 8.0,
        "axes.titlesize": 9.8,
        "legend.fontsize": 7.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
    }
)


def store(fig):
    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(
        OUTPUT,
        bbox_inches="tight",
        pad_inches=0.045,
        metadata={"CreationDate": None, "ModDate": None},
    )
    fig.savefig(OUTPUT.with_suffix(".png"), dpi=300, bbox_inches="tight", pad_inches=0.045)
    plt.close(fig)


def flow(p, start, end, options, **extra):
    sol = solve_ivp(lambda t, z: rhs(t, z, p), (0, end), start, **options, **extra)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol


def transcritical():
    ms = (1.8, 2.0, 2.2)
    initials = [(2.59, 0.78), (3.27, 0.23), (2.65, 0.035), (2.60, 0)]
    times = np.r_[np.linspace(0, 2, 101), np.linspace(2.1, 16, 140), np.linspace(17, 100, 84)]
    settings = dict(method="DOP853", rtol=5e-11, atol=1e-13, max_step=0.13)
    fine = dict(method="Radau", rtol=8e-12, atol=2e-14, max_step=0.12)
    colors = ("#477582", "#70677d", "#79894e", DARK)
    fig, axs = plt.subplots(1, 3, figsize=(7.32, 3.16), sharex=True, sharey=True)
    fig.subplots_adjust(bottom=0.24, top=0.86, left=0.09, right=0.985, wspace=0.1)
    out = []
    last = []
    error = 0
    xgrid = np.linspace(2.55, 3.48, 641)
    for ax, m in zip(axs, ms):
        p = Parameters(2, 3, 2 / 3, m, 5, 5 / 3, 2)
        prey = f(xgrid, p)
        yF = np.full_like(prey, np.nan)
        valid = (prey >= 0) & (prey < m)
        yF[valid] = p.beta * prey[valid] / (m - prey[valid])
        yG = p.e * m * xgrid / p.d - p.beta
        ax.plot(xgrid, yF, color=RED, ls="--", lw=1.6, zorder=3)
        ax.plot(xgrid, np.where(yG >= 0, yG, np.nan), color=TEAL, ls="-.", lw=1.6, zorder=3)
        for j, start in enumerate(initials):
            z = flow(p, start, 100, settings, t_eval=times).y
            zz = flow(p, start, 100, fine, t_eval=times).y
            error = max(error, float(np.max(np.abs(z - zz))))
            assert np.min(z) >= 0
            ax.plot(*z, lw=1.05, color=colors[j])
            ax.scatter(*start, s=13, marker="^", color=colors[j], zorder=4)
            # Place the arrows early, while the trajectories still point in different directions.
            ia = 5 if j == 3 else 7
            ax.annotate(
                "",
                xy=z[:, ia + 2],
                xytext=z[:, ia],
                arrowprops={
                    "arrowstyle": "-|>",
                    "color": colors[j],
                    "lw": 0.8,
                    "mutation_scale": 8,
                },
            )
            if j < 3:
                ax.scatter(*z[:, -1], marker=".", color=colors[j], s=12, zorder=4)
            out.extend(zip(np.full(len(times), m), np.full(len(times), j + 1), times, z[0], z[1]))
            last.append((m, j + 1, *z[:, -1]))
        if m > 2:
            (eq,) = equilibria(p)
            ax.plot(eq["x"], eq["y"], "o", ms=5, mec=DARK, mfc=DARK, zorder=6)
            ax.plot(p.k, 0, "x", ms=7, mew=1.4, color=DARK, zorder=7)
        else:
            ax.plot(p.k, 0, "o", ms=5, mec=DARK, mfc="white" if m == 2 else DARK, zorder=7)
        ax.set(
            xlim=(2.54, 3.48), ylim=(-0.035, 0.89), xlabel="Prey density $x$", title=f"$m={m:g}$"
        )
        ax.grid(alpha=0.13)
    handles = [
        Line2D([], [], color=RED, ls="--", label=r"$\dot x=0$, interior component"),
        Line2D([], [], color=TEAL, ls="-.", label=r"$\dot y=0$, interior component"),
        Line2D([], [], color=DARK, marker="^", ls="", label="Start"),
    ]
    fig.legend(
        handles=handles, ncol=3, loc="lower center", frameon=False, bbox_to_anchor=(0.52, 0.006)
    )
    axs[0].set_ylabel("Predator density $y$")
    store(fig)

    assert error < 2e-9
    return {"maximum_density_difference": error, "endpoints": last}


if __name__ == "__main__":
    transcritical()
