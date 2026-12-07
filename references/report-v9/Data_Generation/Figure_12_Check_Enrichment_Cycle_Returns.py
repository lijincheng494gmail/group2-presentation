"""Integrate the eleven Figure 12 cycles for one period and check their return and multiplier."""

import csv
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters, equilibria, jacobian, rhs

DATA = PROJECT / "Figure_Data"


def replay(row, parameters):
    """Integrate the state and the divergence in the original model time."""
    k = float(row["k"])
    p = parameters.varied("k", k)
    eq, = equilibria(p)
    start = np.array([float(row["xstar"]), float(row["y_section"])])
    if abs(eq["x"] - start[0]) >= 1e-10 or eq["trace"] <= 0 or rhs(0, start, p)[0] <= 0:
        raise ValueError(f"Check the equilibrium and orientation of the section at k={k}.")

    def field(t, z):
        return np.r_[rhs(t, z[:2], p), np.trace(jacobian(z[:2], p))]

    # Tighter tolerances than those used to generate the shooting table.
    sol = solve_ivp(field, (0, float(row["period"])), np.r_[start, 0.0],
                    method="DOP853", rtol=2e-12, atol=2e-14, max_step=0.02)
    if not sol.success or np.min(sol.y[:2]) <= 0:
        raise RuntimeError(f"Positive orbit integration failed at k={k}.")
    closure = np.max(np.abs(sol.y[:2, -1] - start))
    multiplier = np.exp(sol.y[2, -1])
    difference = abs(multiplier - float(row["multiplier"]))
    if not (closure < 1e-9 and difference < 1e-9 and 0 < multiplier < 1):
        raise ValueError(f"Cycle at k={k} exceeds the return or multiplier tolerance.")
    return k, closure, multiplier, difference


def main():
    config = json.loads((DATA / "Figure_12_Enrichment_Shooting_Parameters.json").read_text())
    parameters = Parameters.from_dict(config["parameters_at_first_hopf"])
    with (DATA / "Figure_12_Enrichment_Cycle_Characteristics.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    if [float(row["k"]) for row in rows] != config["cycle_k"]:
        raise ValueError("The cycle samples do not match the capacities in the configuration.")
    print("k,one_period_return_error,replayed_multiplier,multiplier_difference")
    for row in rows:
        print(",".join(f"{value:.15g}" for value in replay(row, parameters)))


if __name__ == "__main__":
    main()
