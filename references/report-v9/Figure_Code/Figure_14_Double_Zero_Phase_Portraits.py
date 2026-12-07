"""Figure 14. Compare trajectories near a double-root BT point and a triple-root nilpotent focus."""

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
from Section_2_1_Predator_Prey_Model import Parameters, f, jacobian, rhs

BLUE, RED, GREEN, GREY = "#226880", "#a34d2c", "#277464", "#475467"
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


def save(figure):
    OUTPUT.parent.mkdir(exist_ok=True)
    figure.savefig(
        OUTPUT,
        bbox_inches="tight",
        pad_inches=0.06,
        metadata={"CreationDate": None, "ModDate": None},
    )
    figure.savefig(OUTPUT.with_suffix(".png"), dpi=300, bbox_inches="tight", pad_inches=0.06)
    plt.close(figure)


def nilpotent_portraits():
    systems = [
        ("BT", Parameters(1, 1, 10, 3.4, 12 / 85, 1, 17 / 12), 0.2),
        ("Triple focus", Parameters(1, 1, 4, 7 / 4, 3 / 14, 1, 7 / 24), 0.25),
    ]
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.25), layout="constrained")
    records = []
    summary = []
    for ax, (name, p, z) in zip(axes, systems):
        Y = p.e * p.m * z / p.d - p.beta
        J = jacobian((z, Y), p)
        assert abs(np.trace(J)) + abs(np.linalg.det(J)) < 1e-12
        ax.axhline(0, color="#9299a0", lw=0.65)
        for w, color, ls in [(5e-5, BLUE, "-"), (-5e-5, RED, "--")]:
            y0 = p.beta * (z * f(z, p) - w) / (z * (p.m - f(z, p)) + w)

            def events(t, state):
                return state[0] - (z + 0.006 if name == "BT" else z)

            events.direction = 1 if name == "BT" else np.sign(w)
            events.terminal = True if name == "BT" else 4

            def shoot(tol, step):
                sol = solve_ivp(
                    lambda t, u: rhs(t, u, p),
                    (0, 7500),
                    (z, y0),
                    method="DOP853",
                    rtol=tol,
                    atol=tol / 100,
                    max_step=step,
                    events=events,
                    dense_output=True,
                )
                assert sol.status == 1
                return sol

            coarse = shoot(1e-9, 4)
            fine = shoot(1e-12, 1.4)
            tf = fine.t[-1]
            times = np.linspace(0, tf, 1201)
            x, y = fine.sol(times)
            speeds = rhs(0, (x, y), p)[0]
            assert min(x) > 0 and min(y) > 0 and abs(speeds[0] - w) < 1e-14
            err = max(abs(coarse.t_events[0] - fine.t_events[0]))
            assert err < 0.004
            ax.plot(
                x - z,
                1e4 * speeds,
                ls,
                color=color,
                lw=1.3,
                label=("$F_0>0$" if w > 0 else "$F_0<0$"),
            )
            ax.plot(0, 1e4 * w, marker=">", color=color, ms=4)
            marks = np.array([rhs(0, a, p)[0] for a in fine.y_events[0]])
            if name != "BT":
                assert len(marks) == 4 and all(np.diff(abs(marks)) < 0)
                ax.plot(fine.y_events[0][:, 0] - z, 1e4 * marks, ".", color=color, ms=3)
            records.extend(zip([name] * len(x), [w] * len(x), times, x, y, speeds))
            summary.append(
                dict(
                    system=name,
                    launch_speed=w,
                    end_time=tf,
                    event_times=list(fine.t_events[0]),
                    speeds=list(marks),
                    maximum_event_change=err,
                )
            )
        ax.plot(0, 0, "o", ms=4, mfc="white", mec="black", zorder=5)
        ax.grid(alpha=0.16)
        ax.set(
            xlabel="Prey displacement $x-X_*$",
            ylabel=r"Prey velocity $10^4\dot{x}$",
            title="(a) Double root: exit" if name == "BT" else "(b) Triple root: successive turns",
        )
        ax.legend(frameon=False, loc="upper left")
    save(fig)

    return summary


if __name__ == "__main__":
    nilpotent_portraits()
