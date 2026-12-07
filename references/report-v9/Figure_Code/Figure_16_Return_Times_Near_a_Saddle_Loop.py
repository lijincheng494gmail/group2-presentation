"""Figure 16. Plot return times and the time spent near the saddle for the sampled cycles."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
DATA = PROJECT / "Figure_Data"
BLUE, ORANGE, GREEN, INK = "#235d82", "#a74922", "#25796b", "#253949"
plt.rcParams.update(
    {
        "font.size": 8.5,
        "axes.titlesize": 9.3,
        "legend.fontsize": 7.2,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
        "axes.axisbelow": True,
    }
)


def save(fig):
    for ax in fig.axes:
        ax.grid(alpha=0.16)
    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(
        OUTPUT,
        bbox_inches="tight",
        pad_inches=0.06,
        metadata={"CreationDate": None, "ModDate": None},
    )
    fig.savefig(OUTPUT.with_suffix(".png"), dpi=300, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


def near_loop():
    arr = np.loadtxt(DATA / "Figure_16_Return_and_Saddle_Residence_Times.csv", delimiter=",", skiprows=1)
    paths = np.genfromtxt(DATA / "Figure_16_Near_Loop_Trajectories.csv", delimiter=",", names=True)
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(7.16, 2.96), layout="constrained", gridspec_kw={"width_ratios": [0.95, 1.1]}
    )
    for mark, color, style in [(1, BLUE, "-"), (2, GREEN, "--"), (3, ORANGE, "-.")]:
        arc = paths[paths["orbit"] == mark]
        a.plot(arc["t"], arc["Xs_minus_x"], ls=style, color=color, lw=1.35, label=f"Orbit {mark}")
    a.axhline(0.003, ls=":", color=INK, lw=1.1, label="Strip edge")
    a.set(
        title="(a) Time spent close to the saddle",
        xlabel="Original time since section crossing",
        ylabel=r"Saddle prey gap  $X_S-x(t)$",
        yscale="log",
    )
    a.legend(frameon=False, loc="lower right")
    u = -np.log10(arr[:, 2])
    b.plot(u, arr[:, 4], "o-", color=BLUE, label="Whole turn", ms=3.5, lw=1.2)
    b.plot(u, arr[:, 5], "^--", color=ORANGE, label="Inside strip", ms=3.8, lw=1.2)
    b.plot(u, arr[:, 7], "s:", color=GREEN, label="Outside strip", ms=3.3, lw=1.2)
    for frac, tag in [(0.5, "1"), (0.99, "2"), (0.9999, "3")]:
        i = np.argmin(abs(arr[:, 0] - frac))
        b.annotate(tag, (u[i], arr[i, 4]), xytext=(0, 4), textcoords="offset points", fontsize=7.5)
    b.set(
        title="(b) Decomposition of the return time",
        xlabel=r"$-\log_{10}(m_{\rm loop}^{\rm num}-m)$",
        ylabel="Elapsed original time",
    )
    b.legend(frameon=False, loc="upper left")
    save(fig)


if __name__ == "__main__":
    near_loop()
