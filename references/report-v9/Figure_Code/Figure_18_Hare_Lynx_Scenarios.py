"""Figure 18. Simulate two hare–lynx scenarios with the same growth rates and different feeding and mortality rates."""

import csv
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
DATA = PROJECT / "Figure_Data"
INITIAL = (40.0, 15.0)
EXAMPLE_CAPACITY = 100.0
INTERFERENCE = 10.0
ALLEE = 0.02


@dataclass(frozen=True)
class Parameters:
    r: float
    k: float
    alpha: float
    m: float
    beta: float
    e: float
    d: float

    def rhs(self, t, z):
        x, y = z
        prey_production = self.r * x * (1 - x / self.k) * (1 + self.alpha * x)
        consumption = self.m * x * y / (self.beta + y)
        return np.array((prey_production - consumption, self.e * consumption - self.d * y))

    def equilibrium(self):
        s = self.d * self.beta / (self.e * self.m)
        roots = np.roots(
            [
                self.r * self.alpha / self.k,
                -self.r * (self.alpha - 1 / self.k),
                self.m - self.r,
                -self.d * self.beta / self.e,
            ]
        )
        xs = [v.real for v in roots if abs(v.imag) < 1e-8 and s < v.real < self.k]
        assert len(xs) == 1
        x = xs[0]
        y = self.e * self.m * x / self.d - self.beta
        assert abs(self.rhs(0, (x, y))).max() < 1e-10
        theta = 1 - s / x
        xfp = self.r * x * (self.alpha - 1 / self.k - 2 * self.alpha * x / self.k)
        trace = xfp - self.d * theta
        det = self.d * theta * (self.m * s / x - xfp)
        return np.array([x, y]), s, trace, det


def simulate(p, years, refined, detect_peaks):
    def prey_maximum(t, z):
        return p.rhs(t, z)[0]

    prey_maximum.direction = -1
    result = solve_ivp(
        p.rhs,
        (0, years),
        INITIAL,
        method="DOP853",
        dense_output=True,
        events=prey_maximum if detect_peaks else None,
        rtol=1e-11 if refined else 1e-9,
        atol=1e-13 if refined else 1e-11,
        max_step=0.5 if refined else 1.0,
    )
    assert result.success and result.y.min() > 0
    return result


def make_parameters(r, gain, m, d):
    e = (gain + d) * INTERFERENCE / (m * EXAMPLE_CAPACITY)
    return Parameters(r, EXAMPLE_CAPACITY, ALLEE, m, INTERFERENCE, e, d)


def make_plot(equilibria, solutions):
    base, alt = solutions
    early = np.linspace(0, 160, 801)
    late = np.linspace(1450, 1600, 751)
    x_base, y_base = base.sol(early)
    x_alt, y_alt = alt.sol(early)
    late_x, late_y = alt.sol(late)

    blue, orange = "#1D6984", "#A34028"
    plt.rcParams.update(
        {
            "font.size": 9,
            "axes.spines.right": False,
            "axes.spines.top": False,
            "font.family": "DejaVu Sans",
            "pdf.fonttype": 42,
        }
    )
    fig, (ts, phase) = plt.subplots(1, 2, figsize=(7.15, 2.55), layout="constrained")
    ts.plot(early, x_base, color=blue, lw=1.9, label="Common assumptions")
    ts.plot(early, x_alt, color=orange, lw=1.7, ls="--", label="Alternative")
    ts.set(
        xlabel="Time (years)",
        ylabel="Prey density",
        xlim=(0, 160),
        ylim=(0, 75),
        title="A   Transient from (40, 15)",
    )
    ts.legend(frameon=False, loc="center right", bbox_to_anchor=(1.0, 0.65), fontsize=8)
    phase.plot(late_x, late_y, color=orange, lw=1.8)
    phase.scatter(
        *equilibria[1], s=36, facecolors="white", edgecolors=orange, linewidth=1.4, zorder=3
    )
    phase.scatter(*equilibria[0], c=blue, s=32, zorder=3)
    phase.annotate(
        "Sink",
        equilibria[0],
        xytext=(-1, 8),
        textcoords="offset points",
        horizontalalignment="right",
        color=blue,
    )
    phase.annotate(
        "Source", equilibria[1], xytext=(4, -11), textcoords="offset points", color=orange
    )
    phase.set(
        xlabel="Prey density",
        ylabel="Predator density",
        xlim=(0, 69),
        ylim=(5, 22),
        title="B   Late orbit and equilibria",
    )
    for ax in (ts, phase):
        ax.grid(axis="y", color="#e3e7e8", lw=0.6)
        ax.set_axisbelow(True)
        ax.title.set_fontsize(9.5)
        ax.title.set_ha("left")
        ax.title.set_x(0)
    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUTPUT, metadata={"CreationDate": None, "ModDate": None})
    fig.savefig(OUTPUT.with_suffix(".png"), dpi=300)
    plt.close(fig)


def alternative_parameters():
    """Match the growth rate of a rare predator at carrying capacity, with equilibrium prey density set to 25/2."""
    r, gain, d = Fraction(271, 400), Fraction(171, 200), Fraction(1, 20)
    k, alpha, beta, X = 100, Fraction(1, 50), 10, Fraction(25, 2)
    s = k * d / (gain + d)
    f = r * (1 - X / k) * (1 + alpha * X)
    m = f / (1 - s / X)
    e = (gain + d) * beta / (m * k)
    trace = r * X * (alpha - Fraction(1, k) - 2 * alpha * X / k) - d * (1 - s / X)
    critical_C = r * alpha / k * (k - 1 / alpha) ** 3 / 27
    assert d * beta / e > critical_C and trace > 0 and e * m * k / beta - d == gain
    p = make_parameters(float(r), float(gain), float(m), float(d))
    equilibrium, _, t, det = p.equilibrium()
    assert abs(t - float(trace)) < 1e-10 and abs(equilibrium[0] - float(X)) < 1e-10 and det > 0
    return (
        p,
        equilibrium,
        dict(
            gain=float(gain),
            s=float(s),
            equilibrium=equilibrium.tolist(),
            trace=t,
            determinant=det,
            exact_trace=str(trace),
            exact_threshold_margin=str(d * beta / e - critical_C),
            exact_m=str(m),
            exact_e=str(e),
        ),
    )


def main():
    with (DATA / "Figure_18_Tanner_Growth_Rates_via_Haque_Table_6.csv").open() as stream:
        row = next(row for row in csv.DictReader(stream) if row["prey"] == "Snowshoe hare")
    prey_rate = (float(row["prey_low"]) + float(row["prey_high"])) / 2
    predator_rate = float(row["predator_high"])
    common = make_parameters(prey_rate, predator_rate, 1.0, 0.30)
    equilibrium = common.equilibrium()[0]
    baseline = simulate(common, 400, True, False)
    alternative, focus, _ = alternative_parameters()
    oscillatory = simulate(alternative, 1600, True, True)
    make_plot((equilibrium, focus), (baseline, oscillatory))


if __name__ == "__main__":
    main()
