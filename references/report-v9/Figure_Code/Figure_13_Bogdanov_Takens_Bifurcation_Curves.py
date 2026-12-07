"""Figure 13. Trace the saddle-node and Hopf curves near the Bogdanov–Takens point."""

import json
import sys
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
DATA = PROJECT / "Figure_Data"
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters, equilibria, f, fp, jacobian, rhs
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


def bt_loci():
    """Solve for the fold and the positive-determinant zero-trace branch near the BT point."""
    points = []
    for k in np.linspace(0.97, 1.02, 201):
        p = Parameters(1, k, 10, 17 / 5, 12 / 85, 1, 17 / 12)
        loss = p.d * p.beta / p.e

        def consumption_rate(x):
            return f(x, p) + loss / x

        def trace_on_branch(x):
            return x * fp(x, p) - p.d * f(x, p) / consumption_rate(x)

        fold = brentq(lambda x: loss - x * x * fp(x, p), 0.16, 0.23, xtol=1e-15)
        roots = [("fold", fold)]
        if k < 1 - 1e-12:
            hopf = brentq(trace_on_branch, 0.15, fold, xtol=1e-15)
            roots.append(("Hopf", hopf))
        for kind, x in roots:
            m = consumption_rate(x)
            points.append(dict(kind=kind, k=k, m=m, x=x, y=p.e * m * x / p.d - p.beta))
    return points


def check_bt_loci(points, reference):
    """Cross-check the scalar roots against the coupled equations and the original vector field."""
    assert len(reference) == len(points)
    residual = 0.0
    for point, saved in zip(points, reference):
        assert saved["kind"] == point["kind"]
        assert max(abs(point[key] - saved[key]) for key in ("k", "m", "x", "y")) < 1e-10

        p = Parameters(1, point["k"], 10, point["m"], 12 / 85, 1, 17 / 12)
        x, y = point["x"], point["y"]
        assert p.s < x < p.k and y > 0
        if point["kind"] == "fold":
            condition = p.m - f(x, p) - x * fp(x, p)
        else:
            matrix = jacobian((x, y), p)
            assert np.linalg.det(matrix) > 0
            condition = np.trace(matrix)
        residual = max(residual, np.max(abs(rhs(0, [x, y], p))), abs(condition))
    assert residual < 1e-10
    return residual


def bt_samples():
    samples = []
    fields = ("x", "y", "trace", "determinant", "kind")
    for m, label in [(3.385, "A"), (3.389, "B"), (3.399, "C")]:
        p = Parameters(1, 0.98, 10, m, 12 / 85, 1, 17 / 12)
        states = [{key: point[key] for key in fields} for point in equilibria(p)]
        samples.append(dict(case=label, k=p.k, m=m, equilibria=states))
    assert [[eq["kind"] for eq in row["equilibria"]] for row in samples] == [
        ["sink"],
        ["sink", "saddle", "sink"],
        ["source", "saddle", "sink"],
    ]
    return samples


def plot_bt_loci(points, samples):
    fold_k, fold_m = zip(*[(row["k"], row["m"]) for row in points if row["kind"] == "fold"])
    hopf = [(row["k"], row["m"]) for row in points if row["kind"] == "Hopf"]
    # The BT point closes the plotted curve but is excluded from the Hopf data.
    hopf.append((1.0, 3.4))
    hopf_k, hopf_m = zip(*hopf)
    fig, axes = plt.subplots(1, 2, figsize=(7.05, 2.85), layout="constrained")
    for ax in axes:
        ax.plot(fold_k, fold_m, color=BLUE, lw=1.9, label="Fold")
        ax.plot(hopf_k, hopf_m, "--", color=ORANGE, lw=1.9, label="Zero trace, positive det.")
        ax.plot(1, 3.4, "o", color="#202831", ms=4)
        ax.set_xlabel("Carrying capacity $k$")
        ax.grid(alpha=0.18)
        ax.ticklabel_format(useOffset=False)
    axes[0].set(
        xlim=(0.969, 1.021),
        ylim=(3.375, 3.416),
        ylabel="Consumption rate $m$",
        title="(a) Local parameter plane",
    )
    axes[1].set(xlim=(0.994, 1.001), ylim=(3.39615, 3.40085), title="(b) Near the double zero")
    axes[1].annotate("BT", (1, 3.4), xytext=(0.9990, 3.40043))
    axes[0].legend(frameon=False, loc="lower right", fontsize=7.7)
    for sample in samples:
        position = (sample["k"], sample["m"])
        axes[0].plot(*position, "o", color="#303840", ms=3)
        axes[0].annotate(
            sample["case"], position, xytext=(-10, 1), textcoords="offset points", fontsize=8
        )
    save_figure(fig)


def bt_experiment():
    points = bt_loci()
    reference = json.loads((DATA / "Figure_13_BT_Continuation_Reference.json").read_text())
    residual = check_bt_loci(points, reference)
    fields = ("kind", "k", "m", "x", "y")

    samples = bt_samples()
    plot_bt_loci(points, samples)
    return dict(locus_points=len(points), maximum_absolute_residual=residual, samples=samples)


if __name__ == "__main__":
    bt_experiment()
