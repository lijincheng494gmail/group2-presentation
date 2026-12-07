"""Figure 15. Plot the signed gap between the saddle branches and their numerical match on the return section."""

import sys
from pathlib import Path
import csv
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
DATA = PROJECT / "Figure_Data"
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters, equilibria

BLUE, RED, GREY = "#17647a", "#a74924", "#465260"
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


def save(fig):
    for ax in fig.axes:
        ax.grid(alpha=0.17)
    metadata = {"CreationDate": None, "ModDate": None}
    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUTPUT, bbox_inches="tight", pad_inches=0.045, metadata=metadata)
    fig.savefig(OUTPUT.with_suffix(".png"), dpi=300, bbox_inches="tight", pad_inches=0.045)
    plt.close(fig)


def bt_matching():
    # The trace and saddle locations are evaluated at the computed section match.
    points = np.genfromtxt(DATA / "Figure_15_Separatrix_Section_Gaps.csv", delimiter=",", names=True)
    matches = np.genfromtxt(DATA / "Figure_15_Separatrix_Section_Matches.csv", delimiter=",", names=True)
    fine = float(matches[matches["k"] == 0.995]["match"][0])
    eq = equilibria(Parameters(1, 0.995, 10, fine, 12 / 85, 1, 17 / 12))
    low, sad = [(row["x"], row["y"]) for row in eq[:2]]
    with (DATA / "Figure_15_Saddle_Separatrix_Trajectories.csv").open() as stream:
        arcs = list(csv.DictReader(stream))
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.18, 2.92), layout="constrained")
    a.plot(points["m"] - 3.397, 1e5 * points["gap"], color=BLUE)
    a.axhline(0, color=GREY, lw=0.8)
    a.plot(fine - 3.397, 0, "D", color=RED, ms=4)
    a.ticklabel_format(axis="x", style="sci", scilimits=(-3, -3), useMathText=True)
    a.set(
        xlabel="$m-3.397$", ylabel=r"Section gap $10^5(y_u-y_s)$", title="(a) Signed separatrix gap"
    )
    for name, color, style in [("Unstable branch", BLUE, "-"), ("Stable branch", RED, "--")]:
        xy = np.array([(float(row["x"]), float(row["y"])) for row in arcs if row["branch"] == name])
        b.plot(*xy.T, style, color=color, label=name, lw=1.6)
        if name == "Unstable branch":
            hit = xy[-1]
    b.plot(*sad, "x", color="black", ms=6, label="Saddle")
    b.plot(*low, "o", mfc="white", mec=GREY, ms=5, label="Low equilibrium")
    b.plot(*hit, "s", ms=3, color="black", label="Section hit")
    b.set(xlabel="Prey density $x$", ylabel="Predator density $y$", title="(b) Matched branches")
    b.legend(frameon=False, fontsize=7, loc="upper left")
    save(fig)


if __name__ == "__main__":
    bt_matching()
