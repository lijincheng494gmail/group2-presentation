"""Figure 11. Track the Jacobian eigenvalues as d = e varies and the equilibrium coordinates stay fixed."""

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
from Section_2_1_Predator_Prey_Model import Parameters, equilibria, f, fp, jacobian, rhs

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


BASE = Parameters(17 / 3, 17 / 3, 1, 73 / 6, 8 / 3, 1, 1)


def eigenmodes():
    records = equilibria(BASE)
    X, Y = records[0]["x"], records[0]["y"]
    px = BASE.m - f(X, BASE) - X * fp(X, BASE)
    a = X * fp(X, BASE)
    b = f(X, BASE) / BASE.m
    c = (1 - BASE.s / X) * px
    nodes = np.sort(np.roots([b * b, -2 * a * b - 4 * c, a * a]))
    hopf = a / b
    ds = np.linspace(0.25, 16, 601)
    T = a - b * ds
    det = c * ds
    delta = T * T - 4 * det
    spectrum = np.sqrt(delta + 0.0j)
    lambdas = np.column_stack(((T - spectrum) / 2, (T + spectrum) / 2))

    fig, axs = plt.subplots(2, 2, figsize=(7.15, 4.54), layout="constrained")
    ax, bx = axs[0]
    ex, fx = axs[1]
    ax.plot(ds, lambdas[:, 0].real, color=TEAL, lw=1.5)
    ax.plot(ds, lambdas[:, 1].real, color=TEAL, lw=1.5)
    for q in nodes:
        ax.axvline(q, ls=":", color=GOLD, lw=1)
    ax.axvline(hopf, ls="--", color=RED, lw=1.05)
    ax.axhline(0, color=DARK, lw=0.7)
    ax.set(
        xlabel="Common value of $d=e$",
        ylabel="Eigenvalue real parts",
        title="(a) Growth and decay rates",
    )
    bx.plot(ds, lambdas[:, 1].imag, color=TEAL, lw=1.6)
    bx.axvline(hopf, ls="--", color=RED, lw=1.05)
    for q in nodes:
        bx.axvline(q, ls=":", color=GOLD, lw=1.05)
    bx.set(
        xlabel="Common value of $d=e$",
        ylabel="Angular frequency",
        title="(b) Frequency of the linearised flow",
    )
    phases = []
    summary = []
    for ax, d, txt in [(ex, 3.12, "(c) Repelling focus"), (fx, 3.55, "(d) Attracting focus")]:
        p = BASE.varied("e", d).varied("d", d)
        ev = np.linalg.eigvals(jacobian((X, Y), p))[0]
        period = 2 * np.pi / abs(ev.imag)
        expected = np.exp(ev.real * period)
        z0 = (X, Y - 1e-4)

        def gate(t, z):
            return z[0] - X

        gate.direction = 1
        opts = dict(method="DOP853", atol=1e-13, rtol=3e-12, max_step=0.07)
        sol = flow(p, z0, 4.05 * period, opts, events=gate, dense_output=True)
        res = flow(
            p, z0, 4.05 * period, dict(opts, max_step=0.035, atol=1e-14, rtol=4e-13), events=gate
        )
        assert len(sol.t_events[0]) == len(res.t_events[0]) == 5
        hits = sol.y_events[0]
        ratio = (Y - hits[1, 1]) / (Y - z0[1])
        tt = np.linspace(0, sol.t_events[0][-1], 701)
        z = sol.sol(tt)
        ax.plot(z[0] - X, z[1] - Y, color=RED if d < hopf else TEAL, lw=1.25)
        ax.plot(0, 0, "o", ms=3.2, mec=DARK, mfc="white" if d < hopf else DARK)
        ax.scatter(0, z0[1] - Y, marker="^", c=DARK, s=20, zorder=3)
        ax.scatter(hits[1:, 0] - X, hits[1:, 1] - Y, marker=".", color=DARK, s=9, zorder=3)
        ax.ticklabel_format(axis="both", style="sci", scilimits=(0, 0), useMathText=True)
        ax.set(title=txt + ", $d=e=" + str(d) + "$", xlabel="$x-X_L$", ylabel="$y-Y_L$")
        phases.extend(zip(np.full(len(tt), d), tt, z[0], z[1]))
        summary.append(
            dict(
                d=d,
                period_linear=period,
                first_return_time=sol.t_events[0][1],
                predicted_factor=expected,
                factor=ratio,
                max_time_change=float(max(abs(sol.t_events[0] - res.t_events[0]))),
            )
        )
        assert abs(ratio - expected) / expected < 0.001 and summary[-1]["max_time_change"] < 1e-7
    store(fig)

    return {
        "same_low_equilibrium": [X, Y],
        "discriminant_zeros": nodes.tolist(),
        "trace_zero": hopf,
        "returns": summary,
    }


if __name__ == "__main__":
    eigenmodes()
