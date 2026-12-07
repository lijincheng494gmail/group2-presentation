"""Figure 2. Compare predator density on either side of the invasion threshold and check the decay rate at equality."""

import sys
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters, integrate
BLUE, ORANGE, GREEN, GREY = "#245d87", "#b55422", "#197561", "#536471"
plt.rcParams.update(
    {
        "font.size": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
        "axes.labelcolor": "#233542",
        "axes.axisbelow": True,
    }
)


def save_figure(fig):
    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(
        OUTPUT,
        bbox_inches="tight",
        pad_inches=0.08,
        metadata={"CreationDate": None, "ModDate": None},
    )
    fig.savefig(OUTPUT.with_suffix(".png"), dpi=300, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def invasion_experiment():
    """Compare three consumption rates from one initial state. At the critical rate, check decay from two initial states."""
    p = Parameters(2, 3, 2 / 3, 2, 5, 5 / 3, 2)
    fine = dict(method="Radau", rtol=1e-11, atol=[1e-13, 1e-15], max_step=70.0)
    base = dict(method="Radau", rtol=1e-9, atol=[1e-11, 1e-13], max_step=140.0)
    fig, (ax, err) = plt.subplots(1, 2, figsize=(7.05, 2.83), layout="constrained")
    ax.set(title="(a) Predator density", xlabel="Time $t$", ylabel="$y(t)$", yscale="log")
    window = np.linspace(0, 60, 481)
    rows = []
    for m, color, style in [(1.8, GREY, "--"), (2.0, ORANGE, "-."), (2.2, BLUE, "-")]:
        param = p.varied("m", m)
        curve = integrate(param, (1, 1), 60, fine, window).sol(window)
        ax.plot(window, curve[1], style, color=color, label=rf"$m={m:g}$", lw=1.9)
        rows.extend((m, 1, 1, t, x, y) for t, x, y in zip(window, *curve))
    ax.legend(frameon=False)
    ax.grid(True, which="major", alpha=0.2)
    err.set(
        title="(b) Approach to the critical rates",
        xlabel="Time $t$",
        ylabel="Absolute relative error",
        xscale="log",
        yscale="log",
    )
    observations = []
    long_time = np.geomspace(80, 20000, 321)
    for start, style, label in [((1, 1), "-", "(1,1)"), ((4, 8), "--", "(4,8)")]:
        z = integrate(p, start, 20000, fine, long_time).sol(long_time)
        reference = integrate(p, start, 20000, base, long_time).sol(long_time)
        ty = long_time * z[1]
        deficit = long_time * (p.k - z[0])
        for val, limit, color, name in [
            (ty, 15 / 8, BLUE, r"$ty$"),
            (deficit, 3 / 8, ORANGE, r"$t(k-x)$"),
        ]:
            err.plot(
                long_time,
                abs(val / limit - 1),
                style,
                lw=1.5,
                color=color,
                label=name + ", " + label,
            )
        diagnostics = np.vstack((ty, deficit))
        prev = np.vstack((long_time * reference[1], long_time * (p.k - reference[0])))
        last_error = float(np.max(abs(prev[:, -1] - diagnostics[:, -1])))
        assert (
            last_error < 1e-7
            and abs(ty[-1] / (15 / 8) - 1) < 0.0003
            and abs(deficit[-1] / (3 / 8) - 1) < 0.0003
        )
        observations.append(
            dict(
                initial=start,
                final_ty=ty[-1],
                final_t_deficit=deficit[-1],
                final_scaled_change_on_refinement=last_error,
            )
        )
        rows.extend((2, *start, t, x, y) for t, x, y in zip(long_time, *z))
    err.grid(alpha=0.18)
    err.legend(frameon=False, fontsize=7, loc="lower left")
    save_figure(fig)

    return observations


if __name__ == "__main__":
    invasion_experiment()
