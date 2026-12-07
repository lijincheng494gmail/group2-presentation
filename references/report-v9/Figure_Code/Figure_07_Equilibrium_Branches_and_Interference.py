"""Figure 7. Track each equilibrium branch as predator interference increases."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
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


def branch_diagram():
    fig, axes = plt.subplots(
        1, 2, figsize=(7, 2.65), layout="constrained", gridspec_kw={"width_ratios": [1, 1.13]}
    )
    pieces = [(0, 1, ORANGE, "-", "Low"), (1, 3, GREY, "--", "Middle"), (3, 7, BLUE, "-", "High")]
    for ax in axes:
        for left, right, color, style, name in pieces:
            x = np.linspace(left, right, 1001)
            ax.plot(x * (x - 3) ** 2, x, style, color=color, lw=2, label=name)
        ax.set_xlabel(r"Interference scale $\beta$")
        ax.grid(alpha=0.19)
    axes[0].set(
        xlim=(0, 4.75),
        ylim=(0, 4.35),
        ylabel="Equilibrium prey density $X$",
        title="(a) Lower collision",
    )
    axes[0].plot([4], [1], "o", color=ORANGE, ms=4)
    axes[0].annotate(
        "fold", xy=(4, 1), xytext=(3.1, 0.45), arrowprops={"arrowstyle": "-", "lw": 0.7}
    )
    axes[0].legend(loc="center right", frameon=False, fontsize=8)
    axes[1].set(xlim=(0, 117), ylim=(0, 7.6), title="(b) Continuation to the boundary")
    axes[1].plot([4, 20, 112], [4, 5, 7], "o", color=BLUE, ms=3)
    axes[1].annotate(
        r"$E_1=(7,0)$", xy=(112, 7), xytext=(68, 5.3), arrowprops={"arrowstyle": "-", "lw": 0.7}
    )
    save_figure(fig)


if __name__ == "__main__":
    branch_diagram()
