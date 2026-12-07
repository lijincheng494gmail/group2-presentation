"""Integrate predator releases below the invasion threshold for Figure 4."""

import csv
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters

OUTPUT = PROJECT / "Figure_Data"


def pulse(m, eta, refined, dense_output=False):
    p = Parameters(2, 3, 2 / 3, m, 5, 5 / 3, 2)
    gap = 2 - m

    def field(t, state):
        # u = k - x. Factoring prey growth avoids cancellation near k.
        u, v, _ = state
        x = p.k - u
        growth = p.r * (u / p.k) * (1 + p.alpha * x)
        return (
            x * (p.m * v / (p.beta + v) - growth),
            v * (p.e * p.m * x / (p.beta + v) - p.d),
            u,  # The third component integrates the prey deficit.
        )

    stop = 48 / gap if refined else 24 / gap
    result = solve_ivp(
        field,
        (0, stop),
        (0, eta, 0),
        method="Radau",
        dense_output=dense_output,
        rtol=1e-11 if refined else 1e-9,
        atol=np.array([1e-13, 1e-13, 1e-12]) * eta,
    )
    if not result.success:
        raise RuntimeError(f"Release integration failed at m={m}, eta={eta}: {result.message}")
    return result


def write_table(name, columns, rows):
    with (OUTPUT / name).open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(columns)
        writer.writerows(rows)


def main():
    rates = 2 - np.geomspace(0.02, 0.4, 17)
    times = np.linspace(0, 16, 401)
    areas = []
    transients = []
    for eta in (0.0005, 0.01, 0.1):
        for m in rates:
            coarse = pulse(m, eta, False)
            fine = pulse(m, eta, True)
            area = fine.y[2, -1] / eta
            linear_area = m * 3 / (5 * 6 * (2 - m))
            difference = abs(coarse.y[2, -1] / fine.y[2, -1] - 1)
            assert difference < 1e-7
            areas.append((m, 2 - m, eta, area, linear_area, difference))

        solution = pulse(1.98, eta, True, dense_output=True)
        deficit, predator, _ = solution.sol(times)
        transients.extend(zip([eta] * len(times), times, deficit, predator))

    write_table(
        "Figure_04_Integrated_Prey_Deficit.csv",
        ["m", "gap", "eta", "area_per_predator", "linear_area_per_predator", "relative_refinement"],
        areas,
    )
    write_table("Figure_04_Prey_Deficit_Trajectories.csv", ["eta", "t", "prey_deficit", "predator"], transients)
    print(
        f"Wrote {len(areas)} integrated deficits and {len(transients)} trajectory samples to {OUTPUT}."
    )


if __name__ == "__main__":
    main()
