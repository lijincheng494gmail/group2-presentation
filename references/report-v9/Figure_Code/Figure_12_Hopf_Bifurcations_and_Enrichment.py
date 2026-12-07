"""Figure 12. Plot the equilibrium through both Hopf crossings, with sampled cycles between them."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
DATA = PROJECT / "Figure_Data"
INK, BLUE, RED = "#202d35", "#236784", "#a3482a"
plt.rcParams.update(
    {
        "font.size": 9,
        "axes.titlesize": 10,
        "axes.labelsize": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "legend.fontsize": 8,
        "text.color": INK,
        "axes.labelcolor": INK,
        "axes.edgecolor": "#67777d",
        "xtick.color": INK,
        "ytick.color": INK,
        "font.family": "DejaVu Sans",
        "axes.titlepad": 9,
        "pdf.fonttype": 42,
    }
)


def load(filename):
    return np.genfromtxt(DATA / filename, delimiter=",", names=True)


def save(fig):
    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUTPUT, metadata={"CreationDate": None, "ModDate": None})
    fig.savefig(OUTPUT.with_suffix(".png"), dpi=300)
    plt.close(fig)


def enrichment():
    equilibrium = load("Figure_12_Enrichment_Equilibrium_Branch.csv")
    cycles = load("Figure_12_Enrichment_Cycle_Characteristics.csv")
    orbit = load("Figure_12_Enrichment_Orbit_at_k_2.3.csv")
    k1, k2 = 2.0, (367 + 23 * np.sqrt(241)) / 288
    k = equilibrium["k"]
    x = equilibrium["x"]
    fig, (branch, plane) = plt.subplots(
        1, 2, figsize=(6.45, 3.23), gridspec_kw={"width_ratios": [1.28, 1]}
    )
    for left, right, style, label in [
        (1.9, k1, "-", "attracting $E_2$"),
        (k1, k2, "--", "repelling $E_2$"),
        (k2, 2.6, "-", None),
    ]:
        middle = (left < k) & (k < right)
        xx = np.r_[left, k[middle], right]
        branch.plot(xx, np.interp(xx, k, x), style, lw=1.6, color=BLUE, label=label)
    for ki in [k1, k2]:
        branch.axvline(ki, lw=0.7, color="#aab2b3", ls=":")
    branch.scatter(
        cycles["k"],
        cycles["x_min"],
        s=18,
        edgecolors=RED,
        facecolors="none",
        linewidths=1.1,
        label="cycle extrema",
        zorder=4,
    )
    branch.scatter(
        cycles["k"],
        cycles["x_max"],
        s=18,
        edgecolors=RED,
        facecolors="none",
        linewidths=1.1,
        zorder=4,
    )
    hopf_x = np.array([0.5, (9 + np.sqrt(241)) / 32])
    branch.plot([k1, k2], hopf_x, "D", color=INK, markersize=4.1, label="Hopf point", zorder=5)
    branch.set(
        xlim=(1.88, 2.62),
        ylim=(0.21, 1.09),
        xlabel="Carrying capacity $k$",
        ylabel="Prey density $x$",
        title="(a)  Equilibrium and periodic extrema",
    )
    branch.set_xticks([1.9, 2.0, 2.2, 2.4, 2.6])
    branch.set_yticks([0.3, 0.5, 0.7, 0.9, 1.1])
    plane.plot(orbit["x"], orbit["y"], lw=1.6, color=RED)
    mid = 390
    plane.annotate(
        "",
        xy=(orbit["x"][mid + 15], orbit["y"][mid + 15]),
        xytext=(orbit["x"][mid], orbit["y"][mid]),
        arrowprops={"arrowstyle": "-|>", "mutation_scale": 11, "color": RED, "lw": 1},
    )
    (record,) = cycles[np.isclose(cycles["k"], 2.3)]
    plane.plot(record["xstar"], record["ystar"], "o", color=BLUE, mfc="white", markersize=5.5)
    plane.plot(record["xstar"], record["y_section"], "s", color=INK, mfc="white", markersize=4.5)
    plane.annotate(
        "section return",
        xy=(record["xstar"], record["y_section"]),
        xytext=(0.46, 1.18),
        bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.9},
        arrowprops={"arrowstyle": "-", "lw": 0.7, "color": INK},
        fontsize=7.8,
    )
    plane.set(
        xlabel="Prey density $x$", ylabel="Predator density $y$", title="(b)  One period at $k=2.3$"
    )
    plane.set_xlim(0.23, 1.06)
    plane.set_ylim(0.93, 4.36)
    plane.set_xticks([0.3, 0.5, 0.7, 0.9])
    plane.set_yticks([1, 2, 3, 4])
    fig.legend(
        *branch.get_legend_handles_labels(),
        loc="lower center",
        bbox_to_anchor=(0.5, 0.01),
        ncol=4,
        frameon=False,
        columnspacing=1.25,
        handlelength=1.8
    )
    fig.subplots_adjust(left=0.088, right=0.985, bottom=0.27, top=0.87, wspace=0.37)
    save(fig)


if __name__ == "__main__":
    enrichment()
