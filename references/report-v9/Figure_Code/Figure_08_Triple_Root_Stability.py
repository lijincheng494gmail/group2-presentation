"""Figure 8. Follow trajectories near a triple root and compare their return speeds with the angular calculation."""

import sys
from pathlib import Path
import json
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
DATA = PROJECT / "Figure_Data"
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters, f, jacobian, rhs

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


def triple():
    # Holding d*beta at 1/16 gives the same cubic, 4(x-1/4)^3, in each run.
    z = 0.25
    base = Parameters(1, 1, 4, 7 / 4, 3 / 14, 1, 7 / 24)
    standard = dict(method="DOP853", rtol=1e-9, atol=1e-11, max_step=6.0)
    refined = dict(method="DOP853", rtol=1e-12, atol=1e-14, max_step=2.0)
    fig, (departure, ret) = two_panels()
    trajectory_rows, end_ratios = [], {}
    for d, color, st in [(0.2, ORANGE, "--"), (0.4, BLUE, "-")]:
        p = base.varied("d", d).varied("beta", 1 / (16 * d))
        ystar = y_of(z, p)
        J = jacobian((z, ystar), p)
        assert abs(np.linalg.det(J)) < 1e-15 and np.allclose(
            J @ [1, 6], np.trace(J) * np.array([1, 6])
        )
        h = 2.5e-5
        state = (z + h, ystar + 6 * h)
        times = np.linspace(0, 65, 261)
        sol = solve_ivp(lambda t, u: rhs(t, u, p), (0, 65), state, t_eval=times, **refined)
        coarse = solve_ivp(lambda t, u: rhs(t, u, p), (0, 65), state, t_eval=times, **standard)
        assert sol.success and coarse.success
        err = abs(sol.y - coarse.y).max()
        assert err < 1e-10
        ratio = abs(sol.y[0] - z) / h
        departure.semilogy(times, ratio, st, color=color, lw=1.9, label=rf"$d={d:g}$")
        end_ratios[str(d)] = ratio[-1]
        trajectory_rows.extend(
            (d, p.beta, np.trace(J), t, x, y, a) for t, x, y, a in zip(times, *sol.y, ratio)
        )
    departure.set(
        xlabel="Time $t$",
        ylabel="Prey displacement / initial displacement",
        title="(a) Triple roots with nonzero trace",
    )
    departure.legend(frameon=False, fontsize=8)

    def loop(radius, settings):
        # Choose the initial predator density so that F(z, y0) = radius^2.
        w0 = radius**2
        y = base.beta * (z * f(z, base) - w0) / (z * (base.m - f(z, base)) + w0)
        assert abs(rhs(0, (z, y), base)[0] - w0) < 3e-15
        state = (z, y)
        t = 0.0
        # Wait for a downward crossing so the next upward crossing is a full turn.
        for direction in (-1, 1):

            def section(t, u):
                return u[0] - z

            section.direction = direction
            section.terminal = True
            sol = solve_ivp(
                lambda t, u: rhs(t, u, base), (t, t + 9 / radius), state, events=section, **settings
            )
            assert sol.success and len(sol.t_events[0]) == 1
            t = sol.t_events[0][0]
            state = sol.y_events[0][0]
        return t, rhs(t, state, base)[0] / w0

    rows = []
    for eps in (0.0025, 0.003, 0.004, 0.005, 0.006, 0.008, 0.01):
        t0, r0 = loop(eps, standard)
        t1, r1 = loop(eps, refined)
        assert 0 < r1 < 1 and abs(r1 - r0) < 1e-7 and abs(t1 - t0) < 1e-4
        rows.append((eps, eps**2, t0, t1, r0, r1, abs(t1 - t0), abs(r1 - r0)))
    arr = np.array(rows)
    ret.plot(arr[:, 0], arr[:, 5], "o", ms=4.8, color=BLUE)
    ret.axhline(1, color=GREY, ls="--", lw=1)
    ret.set(
        xlabel=r"Initial section amplitude $\sqrt{w_0}$",
        ylabel=r"Return speed ratio $\Pi(w_0)/w_0$",
        title="(b) Zero-trace triple root",
        ylim=(0.884, 1.013),
    )
    ret.ticklabel_format(axis="x", style="plain", useOffset=False)

    archive = json.loads((DATA / "Figure_08_Triple_Root_Angular_Return_Reference.json").read_text())
    by_radius = {row[0]: row for row in rows}
    ratios, durations = [], []
    for trial in archive["cases"]:
        record = trial["fine"]
        row = by_radius[record["initial_radius"]]
        ratios.append(abs(row[5] - record["velocity_ratio"]))
        durations.append(abs(row[3] - record["original_time_one_turn"]))
    assert max(ratios) < 2e-8 and max(durations) < 2e-5
    save(fig)
    return {
        "final_displacement_ratios": end_ratios,
        "max_speed_ratio_change": max(arr[:, -1]),
        "max_time_change": max(arr[:, -2]),
        "max_archived_angular_speed_ratio_difference": max(ratios),
        "max_archived_angular_time_difference": max(durations),
        "zero_trace_fixed_point": [z, y_of(z, base)],
    }


if __name__ == "__main__":
    triple()
