"""Figure 4. Plot the prey deficit after a predator release and compare it with the linear prediction."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
DATA = PROJECT / "Figure_Data"
plt.rcParams.update(
    {
        "font.size": 9,
        "axes.titlesize": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
        "legend.fontsize": 8,
    }
)
BLUE, RED, GREEN, GREY = "#246783", "#a74b2e", "#267363", "#485768"


def introduction():
    areas = np.genfromtxt(DATA / "Figure_04_Integrated_Prey_Deficit.csv", delimiter=",", names=True)
    paths = np.genfromtxt(DATA / "Figure_04_Prey_Deficit_Trajectories.csv", delimiter=",", names=True)
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.15, 3.15), layout="constrained")
    for eta, color, style in [(0.0005, BLUE, "-"), (0.01, GREEN, "--"), (0.1, RED, "-.")]:
        path = paths[paths["eta"] == eta]
        samples = areas[areas["eta"] == eta]
        t = path["t"]
        a.plot(t, path["prey_deficit"] / eta, style, color=color, label=rf"$\eta={eta:g}$")
        b.semilogx(
            samples["gap"],
            samples["area_per_predator"] / samples["linear_area_per_predator"],
            style,
            color=color,
            lw=1.6,
        )
    theory = 1.98 * 3 / 5 * (np.exp(-0.02 * t) - np.exp(-6 * t)) / (6 - 0.02)
    a.plot(t, theory, ":", color="black", lw=1.4, label="Linear response")
    b.axhline(1, ls=":", color="black", lw=1.1)
    a.set(
        xlabel="Original time $t$",
        ylabel="Prey deficit / introduced predators",
        title="(a) Response at $m=1.98$",
    )
    b.set(
        xlabel="Distance below invasion $2-m$",
        ylabel="Integrated deficit / linear prediction",
        title="(b) Long-time cost of one pulse",
    )
    for ax in (a, b):
        ax.grid(alpha=0.16)
    a.legend(frameon=False, loc="lower right")
    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(
        OUTPUT,
        bbox_inches="tight",
        metadata={"CreationDate": None, "ModDate": None},
    )
    fig.savefig(OUTPUT.with_suffix(".png"), dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    introduction()
