"""Recompute the four trajectories and the basin boundary on y = 4 for Figure 17."""

import csv
import json
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / "Figure_Data"
R, ALPHA, M, BETA, E, D = 1.0, 4.0, 1.47, 1.0, 2000 / 33, 1.0
PREY0, HEIGHT = 3 / 25, 4.0
BRANCH_INDEX = {"L": 0, "S": 1, "H": 2}
# Each trajectory starts in the basin of the indicated coexistence equilibrium.
CASES = [
    (1.0, (0.1, 1e-8), "H"),
    (1.0, (0.1, 1), "L"),
    (1.08, (PREY0, HEIGHT), "L"),
    (1.09, (PREY0, HEIGHT), "H"),
]
BOUNDS = [float(Fraction(2318161994283, 2136661700000)), float(Fraction(2263434561, 2086090625))]
SECTION_BANDS = [(0.12000311296527, 0.12000511296527), (0.11999428183023, 0.11999628183023)]
# Both solvers integrate prey and predator densities in the original time units.
RUN = dict(method="DOP853", rtol=1e-10, atol=1e-13, max_step=0.1)
CHECK = dict(method="Radau", rtol=1e-11, atol=1e-14, max_step=0.05)


def field(t, z, k):
    x, y = z
    intake = M * x * y / (BETA + y)
    return np.array([R * x * (1 - x / k) * (1 + ALPHA * x) - intake, E * intake - D * y])


def equilibria(k):
    coeff = [R * ALPHA / k, -R * (ALPHA - 1 / k), M - R, -D * BETA / E]
    roots = np.roots(coeff)
    s = D * BETA / (E * M)
    assert np.all(np.abs(roots.imag) < 1e-12)
    roots = np.sort(roots.real)
    assert len(roots) == 3 and np.all((s < roots) & (roots < k))
    pairs = np.column_stack([roots, E * M * roots / D - BETA])
    assert max(np.linalg.norm(field(0, z, k), np.inf) for z in pairs) < 3e-12
    return pairs


def forward(k, initial, grid, settings):
    sol = solve_ivp(field, [0, grid[-1]], initial, args=(k,), t_eval=grid, **settings)
    if not sol.success or np.min(sol.y) <= 0:
        raise RuntimeError(f"Trajectory failed at k={k}, initial={initial}")
    return sol.y.T


def crossing(k, vertical_step, settings):
    """Trace the lower stable branch backwards from a point on its tangent."""
    x, y = equilibria(k)[BRANCH_INDEX["S"]]
    fp = R * (ALPHA - 1 / k - 2 * ALPHA * x / k)
    jac = np.array(
        [
            [x * fp, -M * x * BETA / (BETA + y) ** 2],
            [E * M * y / (BETA + y), E * M * x * BETA / (BETA + y) ** 2 - D],
        ]
    )
    eig, vectors = np.linalg.eig(jac)
    assert np.all(eig.imag == 0) and eig.min() < 0 < eig.max()
    stable = vectors[:, np.argmin(eig)]
    seed = np.array([x, y]) - vertical_step * stable / stable[1]

    def section(t, point, k):
        return point[1] - HEIGHT

    section.terminal = True
    section.direction = -1
    sol = solve_ivp(field, [0, -70], seed, args=(k,), events=section, **settings)
    if not sol.success or len(sol.t_events[0]) != 1:
        raise RuntimeError(f"Section crossing unresolved at k={k}")
    return sol.y_events[0][0, 0]


def csv_output(filename, header, rows):
    with (OUTPUT / filename).open("w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    times = np.linspace(0, 160, 1601)
    # Resolve the rapid initial rise in predator density in the phase portrait.
    phase_times = np.r_[np.linspace(0, 3, 601), times[times > 3]]
    rows, outcomes = [], []
    for case, (k, initial, branch) in enumerate(CASES, start=1):
        grid = phase_times if k == 1 else times
        destination = equilibria(k)[BRANCH_INDEX[branch]]
        z = forward(k, initial, grid, RUN)
        check = forward(k, initial, grid, CHECK)
        err = np.max(np.abs(check - z), axis=0)
        terminal = np.max(np.abs(z[-1] - destination))
        assert terminal < 1e-8 and np.all(err < np.array([5e-7, 3e-5]))
        for time, state in zip(grid, z):
            rows.append((case, k, *initial, time, *state))
        outcomes.append({
            "k": k,
            "initial_state": list(initial),
            "attracting_branch": "high" if branch == "H" else "low",
            "equilibrium": list(destination),
        })
    caps = np.unique(np.r_[np.linspace(1, 1.25, 33), 1.08, 1.09, BOUNDS])
    section_x = np.array([crossing(k, 1e-5, RUN) for k in caps])
    refined = np.array([crossing(k, 1e-6, CHECK) for k in caps])
    difference = np.max(np.abs(section_x - refined))
    assert difference < 1e-8 and np.all(np.diff(section_x) < 0)
    for k, (lower, upper) in zip(BOUNDS, SECTION_BANDS):
        idx = np.flatnonzero(caps == k)[0]
        assert lower < section_x[idx] < upper and lower < refined[idx] < upper
    switch = brentq(lambda k: crossing(k, 1e-5, RUN) - PREY0, *BOUNDS, xtol=1e-12)
    fine_switch = brentq(lambda k: crossing(k, 1e-6, CHECK) - PREY0, *BOUNDS, xtol=1e-12)
    assert abs(switch - fine_switch) < 1e-8
    csv_output("Figure_17_Basin_Switching_Trajectories.csv", ["case", "k", "x0", "y0", "t", "x", "y"], rows)
    csv_output(
        "Figure_17_Basin_Boundary_Section_Crossings.csv", ["k", "chi_DOP853", "chi_Radau"], zip(caps, section_x, refined)
    )
    summary = {
        "fixed_initial_state": [PREY0, HEIGHT],
        "numerical_threshold": switch,
        "refined_numerical_threshold": fine_switch,
        "section_y": HEIGHT,
        "solver": RUN,
        "refined_solver": CHECK,
        "saddle_seed_displacements": [1e-5, 1e-6],
        "trajectory_outcomes": outcomes,
    }
    result = OUTPUT / "Figure_17_Numerical_Switching_Threshold.json"
    result.write_text(json.dumps(summary, indent=2) + "\n")
    print(f"Wrote four trajectories and {len(caps)} section crossings to {OUTPUT}.")
    print(f"Estimated switching capacity: {switch:.12g}")


if __name__ == "__main__":
    main()
