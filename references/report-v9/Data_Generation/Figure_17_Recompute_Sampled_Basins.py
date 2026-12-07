"""Recompute the sampled basins and both arms of the saddle boundary at k = 1."""

import csv
import sys
from pathlib import Path

import numpy as np
from matplotlib.path import Path as Polygon
from scipy.integrate import solve_ivp

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters, equilibria, jacobian, rhs

CASE_A = Parameters(r=1, k=1, alpha=4, m=1.47, beta=1, e=2000 / 33, d=1)
DATA = PROJECT / "Figure_Data"


def integrate_grid(initial, low, high, step):
    """Use RK4 in the original time and check the distances at integer times."""
    states = initial.copy()
    last_outside = np.full((2, states.shape[1]), -1.0)
    labels = {}
    steps_per_unit = round(1 / step)

    for n in range(120 * steps_per_unit + 1):
        if n % steps_per_unit == 0:
            time = n // steps_per_unit
            near_low = np.all(abs(states / low[:, None] - 1) <= 0.02, axis=0)
            near_high = np.all(abs(states / high[:, None] - 1) <= 0.02, axis=0)
            last_outside[0, ~near_low] = time
            last_outside[1, ~near_high] = time
            if time in (30, 60, 120):
                labels[time] = np.where(near_low, 1, np.where(near_high, 2, 0))
            if time == 120:
                break
        k1 = rhs(0, states, CASE_A)
        k2 = rhs(0, states + 0.5 * step * k1, CASE_A)
        k3 = rhs(0, states + 0.5 * step * k2, CASE_A)
        k4 = rhs(0, states + step * k3, CASE_A)
        states += step / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if not np.all(states > 0):
            raise ArithmeticError("A trajectory left the positive quadrant.")

    settling = np.where(labels[120] == 1, last_outside[0] + 1, last_outside[1] + 1)
    settling[labels[120] == 0] = np.nan
    return labels, settling, states


def stable_manifold(saddle):
    """Follow both stable directions backwards to y = 65, above the top grid row."""
    eigenvalues, eigenvectors = np.linalg.eig(jacobian(saddle, CASE_A))
    stable = eigenvectors[:, np.argmin(eigenvalues)]

    def at_top(t, state, p):
        return state[1] - 65

    at_top.terminal = True
    at_top.direction = 1
    arms = []
    for sign in (-1, 1):
        seed = saddle + (4e-8 * sign) * stable / stable[1]
        solution = solve_ivp(
            rhs, (0, -150), seed, args=(CASE_A,), events=at_top,
            dense_output=True, method="DOP853", max_step=0.16,
            rtol=2e-12, atol=2e-14,
        )
        if not solution.success or len(solution.t_events[0]) != 1:
            raise RuntimeError("The saddle branch did not reach y = 65.")
        arms.append(solution.sol(np.linspace(0, solution.t[-1], 3501)).T)
    return np.vstack([arms[0][::-1], saddle, arms[1]])


def write_csv(name, columns, rows):
    with (DATA / name).open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(columns)
        writer.writerows(rows)


def main():
    low, saddle, high = np.array([[eq["x"], eq["y"]] for eq in equilibria(CASE_A)])
    x0, y0 = np.meshgrid(np.geomspace(1e-8, 0.95, 121), np.geomspace(1e-3, 60, 91))
    initial = np.vstack([x0.ravel(), y0.ravel()])
    labels, settling, final = integrate_grid(initial, low, high, 0.0125)
    coarse_labels, _, _ = integrate_grid(initial, low, high, 0.025)
    for time in labels:
        if not np.array_equal(labels[time], coarse_labels[time]):
            raise ArithmeticError(f"The grid labels at t = {time} changed under step refinement.")

    boundary = stable_manifold(saddle)
    # Close the polygon above all the launches. This gives a comparison independent
    # of the destination labels, which come from the forward integrations.
    polygon = Polygon(np.vstack([boundary, boundary[0]]), closed=True)
    low_side = polygon.contains_points(initial.T)
    if np.any(labels[120] == 0) or not np.array_equal(low_side, labels[120] == 1):
        raise ArithmeticError("The t = 120 grid and the saddle boundary disagree.")

    write_csv(
        "Figure_17_Sampled_Basins_at_k_1.csv",
        ["x0", "y0", "t30_label", "t60_label", "t120_label", "settling_time",
         "low_side_of_computed_boundary", "x120", "y120"],
        zip(*initial, labels[30], labels[60], labels[120], settling, low_side.astype(int), *final),
    )
    write_csv("Figure_17_Saddle_Manifold_at_k_1.csv", ["x", "y"], boundary)
    print(f"At t = 120: {np.sum(low_side)} low, {np.sum(~low_side)} high.")


if __name__ == "__main__":
    main()
