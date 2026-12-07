"""Figure 17. Bistability at fixed carrying capacity and switching as capacity varies."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.patches import Patch
import numpy as np


PROJECT = Path(__file__).resolve().parents[1]
DATA = PROJECT / "Figure_Data"
FIGURES = PROJECT / "Figures"
LOW = "#a94518"
HIGH = "#006b78"
INK = "#35434c"
PREY0 = 3 / 25


def table(filename):
    return np.genfromtxt(DATA / filename, delimiter=",", names=True)


def phase_plane(ax, tracks):
    ax.set_title(r"A   Trajectories at $k=1$", loc="left")
    for case, color, arrow_times in [(1, HIGH, (1.5, 1.9)), (2, LOW, (6.5, 15.5))]:
        run = tracks[tracks["case"] == case]
        x, y = run["x"], run["y"]
        arrow_start, arrow_end = np.searchsorted(run["t"], arrow_times)
        ax.plot(x, y, color=color, lw=1.8)
        ax.annotate("", xy=(x[arrow_end], y[arrow_end]), xytext=(x[arrow_start], y[arrow_start]),
                    arrowprops=dict(arrowstyle="-|>", mutation_scale=12, lw=1.6, color=color))
        ax.plot(x[0], y[0], "o", markerfacecolor="white", markeredgecolor=color, ms=5, zorder=5)

    for x, y, label, dx, dy, color in [
        (1/20, 38/11, r"$E_L$", -11, 3, LOW),
        (3/20, 136/11, r"$E_S$", 3, 6, INK),
        (11/20, 48, r"$E_H$", 5, 0, HIGH),
    ]:
        ax.plot(x, y, "x" if color == INK else "o", color=color, markersize=5, zorder=6)
        ax.annotate(label, (x, y), xytext=(dx, dy), textcoords="offset points", color=color)
    # A linear segment near zero separates the launches while the log segment shows both sinks.
    ax.set_yscale("symlog", linthresh=1, linscale=.55)
    ax.set(ylim=(-.16, 74), xlim=(-.015, .64), xlabel=r"Prey density $x$",
           ylabel=r"Predator density $y$")
    ax.set_yticks([0, 1, 3, 10, 50], labels=["0", "1", "3", "10", "50"])
    ax.set_xticks([0, .2, .4, .6])
    ax.annotate(r"$y_0=10^{-8}$", (.1, 1e-8), xytext=(8, 7), textcoords="offset points",
                color=HIGH, fontsize=9)
    ax.annotate(r"$y_0=1$", (.1, 1), xytext=(-5, -13), textcoords="offset points",
                ha="right", color=LOW, fontsize=9)


def sampled_basins(ax, grid, manifold):
    ax.set_title(r"B   Basins at $k=1$", loc="left")
    grid = np.sort(grid, order=["y0", "x0"])
    x, y = np.unique(grid["x0"]), np.unique(grid["y0"])
    labels = grid["t120_label"].reshape(len(y), len(x))
    if not np.isin(labels, [1, 2]).all():
        raise ValueError("This plot expects a destination for every sampled initial state at t=120.")
    cmap = ListedColormap(["#f2c4aa", "#bee1e4"])
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.pcolormesh(x, y, labels, shading="nearest", rasterized=True, cmap=cmap,
                  norm=BoundaryNorm([.5, 1.5, 2.5], cmap.N))
    line, = ax.plot(manifold["x"], manifold["y"], color=INK, lw=1.25, ls="--",
                    label=r"$W^s(E_S)$")
    for prey, predator, marker, color in [(1/20, 38/11, "o", LOW),
                                          (3/20, 136/11, "x", INK),
                                          (11/20, 48, "o", HIGH)]:
        ax.plot(prey, predator, marker=marker, color=color, markersize=4, zorder=4)
    ax.set(xlim=(x[0], x[-1]), ylim=(y[0], y[-1]), xlabel=r"Initial prey density $x_0$",
           ylabel=r"Initial predator density $y_0$")
    ax.set_xticks([1e-8, 1e-6, 1e-4, .01])
    ax.set_yticks([.001, .01, .1, 1, 10])
    ax.legend(handles=[Patch(facecolor=cmap.colors[0], label=r"To $E_L$"),
                       Patch(facecolor=cmap.colors[1], label=r"To $E_H$"), line],
              loc="lower left", frameon=True, fancybox=False, framealpha=.95, edgecolor="none",
              fontsize=8, labelspacing=.15, handlelength=1.6, borderpad=.4)


def time_series(ax, tracks):
    ax.set_title("C   Same initial state, two capacities", loc="left")
    for case, color, style in [(3, LOW, "--"), (4, HIGH, "-")]:
        run = tracks[(tracks["case"] == case) & (tracks["t"] <= 87)]
        ax.plot(run["t"], run["x"], color=color, ls=style, lw=1.8, label=rf"$k={run['k'][0]:.2f}$")
    ax.set(xlim=(0, 87), ylim=(0, .735), xlabel=r"Time $t$", ylabel=r"Prey density $x$")
    ax.set_yticks([0, .2, .4, .6])
    ax.grid(axis="y", color="#dedede", lw=.6)
    ax.legend(loc="center right", frameon=False, fontsize=8.7, handlelength=1.9)


def switching_threshold(ax, section, switch):
    ax.set_title(r"D   Basin boundary at $y=4$", loc="left")
    ax.plot(section["k"], section["chi_DOP853"], lw=1.8, color=INK, label=r"$x=\chi(4,k)$")
    ax.axhline(PREY0, color="#776b62", ls="--", lw=1.2, label=r"Fixed $x_0=0.12$")
    ax.scatter(switch, PREY0, s=28, c="white", edgecolors=INK, linewidths=1.25, zorder=4)
    ax.annotate(r"$k_*\approx 1.085$", (switch, PREY0), xytext=(7, 7),
                textcoords="offset points", fontsize=9)
    ax.set(xlabel=r"Carrying capacity $k$", ylabel="Prey density on section", xlim=(1, 1.25))
    ax.set_xticks([1, 1.05, 1.1, 1.15, 1.2, 1.25])
    ax.ticklabel_format(useOffset=False, axis="y")
    ax.grid(axis="y", color="#dedede", lw=.6)
    ax.legend(loc="upper right", frameon=False, fontsize=8.4, handlelength=1.7)


def main():
    plt.rcParams.update({"font.size": 9, "axes.labelsize": 9.5, "axes.titlesize": 10.5,
                         "pdf.fonttype": 42, "font.family": "DejaVu Sans",
                         "axes.spines.top": False, "axes.spines.right": False})
    runs = table("Figure_17_Basin_Switching_Trajectories.csv")
    grid = table("Figure_17_Sampled_Basins_at_k_1.csv")
    manifold = table("Figure_17_Saddle_Manifold_at_k_1.csv")
    section = table("Figure_17_Basin_Boundary_Section_Crossings.csv")
    switch = json.loads((DATA / "Figure_17_Numerical_Switching_Threshold.json").read_text())
    fig, axes = plt.subplots(2, 2, figsize=(7.25, 5.0), layout="constrained")
    phase_plane(axes[0, 0], runs)
    sampled_basins(axes[0, 1], grid, manifold)
    time_series(axes[1, 0], runs)
    switching_threshold(axes[1, 1], section, switch["numerical_threshold"])
    FIGURES.mkdir(exist_ok=True)
    output = FIGURES / Path(__file__).stem
    fig.savefig(output.with_suffix(".pdf"), dpi=300, metadata={"CreationDate": None, "ModDate": None})
    fig.savefig(output.with_suffix(".png"), dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    main()
