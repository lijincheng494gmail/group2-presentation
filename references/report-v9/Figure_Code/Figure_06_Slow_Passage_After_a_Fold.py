"""Figure 6. Measure how long trajectories spend near the former saddle and node after they collide."""

import sys
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters, rhs

TEAL = "#17677b"
RED = "#a54d26"
DARK = "#243948"
GOLD = "#a27906"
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


def bottleneck():
    xs = 1.0
    width = 0.10

    def gate(t, z):
        return z[0] - xs - width

    gate.direction = 1
    gate.terminal = True
    base = dict(method="Radau", rtol=1.5e-9, atol=2e-12)
    fine = dict(method="Radau", rtol=1.5e-11, atol=2e-14)
    high = []
    samples = []
    const = np.pi / np.sqrt(245 / 27)
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.15, 3.1), layout="constrained")
    eps_values = np.logspace(-7, -2, 16)
    show_indices = {0: TEAL, 6: RED, 12: GOLD}  # 10^-7,10^-5,10^-3
    for idx, eps in enumerate(eps_values):
        p = Parameters(17 / 3, 17 / 3, 1, 12 - eps, 4 / 9, 1, 6)
        x0 = xs - width
        start = (x0, p.e * p.m * x0 / p.d - p.beta)

        def hit_at(config):
            s = flow(p, start, 2 * const / np.sqrt(eps), config, events=gate, dense_output=True)
            assert len(s.t_events[0]) == 1
            return float(s.t_events[0][0]), s

        coarse, _ = hit_at(base)
        fine_t, sol = hit_at(fine)
        assert np.min(sol.y) > 0
        scaled = np.sqrt(eps) * fine_t
        high.append((eps, coarse, fine_t, scaled, abs(coarse - fine_t) / fine_t))
        tt = np.linspace(0, fine_t, 541)
        zz = sol.sol(tt)
        samples.extend(zip(np.full(len(tt), eps), tt, zz[0], zz[1]))
        if idx in show_indices:
            ax.plot(
                tt / fine_t,
                zz[0] - 1,
                color=show_indices[idx],
                label=r"$10^{%d}$" % round(np.log10(eps)),
            )
    ax.axhline(0, color=DARK, ls=":", lw=0.8)
    ax.set(
        xlabel=r"Fraction of observed transit  $t/\tau$",
        ylabel="Prey offset  $x-1$",
        title="(a) Residence near the lost pair",
    )
    ax.legend(title=r"$\varepsilon=12-m$", frameon=False)
    a = np.array(high)
    bx.semilogx(a[:, 0], a[:, 3], "o-", ms=4, color=TEAL, label="Integrated passage")
    bx.axhline(const, color=RED, ls="--", label="Quadratic prediction")
    bx.set(
        xlabel=r"Distance below fold  $\varepsilon$",
        ylabel=r"Scaled transit time  $\tau\sqrt{\varepsilon}$",
        title="(b) Transit-time coefficient",
    )
    bx.legend(frameon=False)
    ax.grid(alpha=0.15)
    bx.grid(alpha=0.15)
    store(fig)

    assert a[:, 4].max() < 2e-5 and abs(a[0, 3] / const - 1) < 0.003
    return {
        "prediction": const,
        "relative_solver_change": float(a[:, 4].max()),
        "smallest": high[0],
        "largest": high[-1],
    }


if __name__ == "__main__":
    bottleneck()
