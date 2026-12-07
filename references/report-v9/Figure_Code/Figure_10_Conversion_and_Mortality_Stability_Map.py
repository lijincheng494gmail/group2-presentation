"""Figure 10. Map the number and stability of coexistence equilibria as conversion efficiency and mortality vary."""

from itertools import product
import sys
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
import numpy as np

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figures" / (Path(__file__).stem + ".pdf")
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters, equilibria, f, fp

DARK = "#243948"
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


BASE = Parameters(17 / 3, 17 / 3, 1, 73 / 6, 8 / 3, 1, 1)
CLASSES = [
    "No interior point",
    "One sink",
    "One source",
    "Sink / saddle / sink",
    "Source / saddle / sink",
    "Source / saddle / source",
]
COLORS = ["#ececec", "#cfe5df", "#efc3a4", "#75aeb1", "#cfaf68", "#ad6d92"]
PATTERNS = {
    (): 0,
    ("sink",): 1,
    ("source",): 2,
    ("sink", "saddle", "sink"): 3,
    ("source", "saddle", "sink"): 4,
    ("source", "saddle", "source"): 5,
}


def atlas_data(eg, dg):
    E, D = np.meshgrid(eg, dg)
    q = D * BASE.beta / E
    # Find roots across the grid, then cross-check selected cells by bracketing.
    matrix = np.zeros(q.shape + (3, 3))
    matrix[..., 1, 0] = matrix[..., 2, 1] = 1.0
    matrix[..., 0, 2] = q / BASE.c3
    matrix[..., 1, 2] = -(BASE.m - BASE.r) / BASE.c3
    matrix[..., 2, 2] = BASE.c2 / BASE.c3
    roots = np.linalg.eigvals(matrix)
    feasible = (
        (np.abs(roots.imag) < 2e-8) & (roots.real > q[..., None] / BASE.m) & (roots.real < BASE.k)
    )
    x = np.sort(np.where(feasible, roots.real, np.nan), axis=-1)
    T = x * fp(x, BASE) - D[..., None] * f(x, BASE) / BASE.m
    px = BASE.m - f(x, BASE) - x * fp(x, BASE)
    det = D[..., None] * (1 - q[..., None] / (BASE.m * x)) * px
    counts = feasible.sum(axis=-1)
    cat = np.full(q.shape, -1)
    cat[counts == 0] = 0
    cat[(counts == 1) & (T[..., 0] < 0)] = 1
    cat[(counts == 1) & (T[..., 0] > 0)] = 2
    cat[(counts == 3) & (T[..., 0] < 0) & (T[..., 2] < 0)] = 3
    cat[(counts == 3) & (T[..., 0] > 0) & (T[..., 2] < 0)] = 4
    cat[(counts == 3) & (T[..., 0] > 0) & (T[..., 2] > 0)] = 5
    assert np.all(cat >= 0) and np.all(det[..., 1][counts == 3] < 0)
    checked = 0
    for i, j in product(range(0, len(dg), 13), range(0, len(eg), 13)):
        p = BASE.varied("e", eg[j]).varied("d", dg[i])
        rec = equilibria(p)
        assert PATTERNS[tuple(item["kind"] for item in rec)] == cat[i, j]
        assert all(abs(item["x"] - x[i, j, h]) < 2e-10 for h, item in enumerate(rec))
        checked += 1
    return cat, checked


def atlas():
    fig, axes = plt.subplots(1, 2, figsize=(7.15, 3.48))
    fig.subplots_adjust(bottom=0.30, top=0.86, left=0.085, right=0.985, wspace=0.24)
    cmp = ListedColormap(COLORS)
    curves = []
    rows = []
    all_counts = {}
    checked = 0
    xf = np.sort(np.roots([3 * BASE.c3, -2 * BASE.c2, BASE.m - BASE.r]))
    slopes = xf * (BASE.m - f(xf, BASE)) / BASE.beta
    x = np.linspace(0.0001, BASE.xp - 0.0001, 4999)
    q = x * (BASE.m - f(x, BASE))
    dH = BASE.m * x * fp(x, BASE) / f(x, BASE)
    eH = BASE.beta * dH / q
    px = BASE.m - f(x, BASE) - x * fp(x, BASE)
    eH = np.where((q > 0) & (px > 0), eH, np.nan)
    for z, e, d in zip(x, eH, dH):
        if np.isfinite(e) and 0 < e < 8:
            curves.append((z, e, d))
    ranges = [(0.03, 6.6, 0.16, 6.6), (0.475, 0.535, 0.418, 0.478)]
    for ax, (e0, e1, d0, d1), lab in zip(
        axes, ranges, ["(a) Conversion and mortality", "(b) Small-rate detail"]
    ):
        # Colour the cells by their centres. The curves mark the thresholds.
        ee = np.linspace(e0, e1, 165)
        dd = np.linspace(d0, d1, 163)
        eg = (ee[1:] + ee[:-1]) / 2
        dg = (dd[1:] + dd[:-1]) / 2
        cat, num = atlas_data(eg, dg)
        checked += num
        counts, nn = np.unique(cat, return_counts=True)
        all_counts[lab] = {CLASSES[k]: int(n) for k, n in zip(counts, nn)}
        for i, d in enumerate(dg):
            rows.extend((lab[1], float(e), float(d), int(v)) for e, v in zip(eg, cat[i]))
        ax.pcolormesh(ee, dd, cat, cmap=cmp, vmin=-0.5, vmax=5.5, rasterized=True, shading="flat")
        for slope in slopes:
            ax.plot(ee, slope * ee, color=DARK, lw=1)
        ax.plot(ee, BASE.m * BASE.k / BASE.beta * ee, color=DARK, ls=":", lw=1)
        ax.plot(eH, dH, color=DARK, ls="--", lw=1.1)
        ax.plot(ee, ee, color="#fff", ls=":", lw=1.25)
        ax.set(xlim=(e0, e1), ylim=(d0, d1), xlabel="Conversion efficiency $e$", title=lab)
    for e, d, label in [(0.5, 0.44, "A"), (1, 1, "B"), (5, 5, "C")]:
        ax = axes[1] if label == "A" else axes[0]
        ax.plot(e, d, "o", ms=3.4, mfc="white", mec=DARK, zorder=4)
        ax.annotate(
            label, xy=(e, d), xytext=(3, -11), textcoords="offset points", weight="bold", color=DARK
        )
    axes[0].set_ylabel("Mortality $d$")
    handles = [Patch(facecolor=c, label=t) for c, t in zip(COLORS, CLASSES)]
    fig.legend(
        handles=handles, ncol=3, loc="lower center", frameon=False, bbox_to_anchor=(0.53, -0.005)
    )
    store(fig)

    summary = []
    for e, d, lab in [(0.5, 0.44, "A"), (1, 1, "B"), (5, 5, "C")]:
        rec = equilibria(BASE.varied("e", e).varied("d", d))
        for j, z in enumerate(rec, 1):
            summary.append((lab, e, d, j, z["x"], z["y"], z["trace"], z["determinant"], z["kind"]))

    return {
        "exact_fold_slopes_numeric": slopes.tolist(),
        "independent_bracket_checks": checked,
        "raster_counts": all_counts,
        "witnesses": summary,
    }


if __name__ == "__main__":
    atlas()
