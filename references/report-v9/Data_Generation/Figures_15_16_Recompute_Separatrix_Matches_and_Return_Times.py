"""Recompute the separatrix matches and near-loop periods in Figures 15 and 16."""

import csv
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters, equilibria, f, fp, jacobian, rhs


def write_csv(path, columns, rows):
    with path.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(columns)
        writer.writerows(rows)


def bt_parameters(k, m):
    return Parameters(1, k, 10, m, 12/85, 1, 17/12)


def saddle_section(k, m, refined=False, save_paths=False):
    """Follow the two left saddle branches to the section through the low equilibrium."""
    p = bt_parameters(k, m)
    low, middle, _ = equilibria(p)
    saddle = np.array([middle["x"], middle["y"]])
    eigenvalues, eigenvectors = np.linalg.eig(jacobian(saddle, p))
    hits = {}
    paths = {}
    for j, eigenvalue in enumerate(eigenvalues):
        sign = int(np.sign(eigenvalue))
        vector = eigenvectors[:, j] * np.sign(-eigenvectors[0, j])
        initial = saddle + (2e-8 if refined else 1e-7) * vector

        def section(t, z):
            return z[0] - low["x"]

        # Follow the stable branch backwards and the unstable branch forwards.
        section.direction = sign
        section.terminal = True
        sol = solve_ivp(lambda t, z: sign * rhs(t, z, p), (0, 650), initial,
                        events=section, method="DOP853" if refined else "RK45",
                        max_step=.22 if refined else .42, rtol=1e-12 if refined else 1e-10,
                        atol=1e-14 if refined else 1e-12, dense_output=save_paths)
        assert sol.success and len(sol.t_events[0]) == 1
        y = sol.y_events[0][0][1]
        assert rhs(0, (low["x"], y), p)[0] > 0
        hits[sign] = y
        if save_paths:
            times = np.linspace(0, sol.t_events[0][0], 481)
            paths[sign] = np.column_stack((sign * times, *sol.sol(times)))

    return hits[1] - hits[-1], paths, (low["x"], low["y"]), saddle


def separatrix_matches():
    """Bracket the zero of the signed section gap at three carrying capacities."""
    matches, gaps, trajectories = [], [], []
    for k in (.995, .9975, .999):
        p = bt_parameters(k, 3.4)

        def rate(x):
            return f(x, p) + .2/x

        xf = brentq(lambda x: x*x*fp(x, p) - .2, .16, .23, xtol=2e-15)
        xh = brentq(lambda x: x*fp(x, p) - p.d*f(x, p)/rate(x), .15, xf, xtol=2e-15)
        fold, hopf = rate(xf), rate(xh)
        left, right = fold + 1.35*(hopf-fold), fold + 3*(hopf-fold)

        def match(refined):
            return brentq(lambda m: saddle_section(k, m, refined)[0], left, right, xtol=2e-13)

        estimate = match(False)
        fine = match(True)
        gap, paths, _, _ = saddle_section(k, fine, True, save_paths=(k == .995))
        assert abs(estimate-fine) < 2e-8 and abs(gap) < 1e-11
        matches.append((k, fold, hopf, fine, abs(estimate-fine), gap,
                        left, saddle_section(k, left, True)[0],
                        right, saddle_section(k, right, True)[0]))
        if k == .995:
            for m in np.linspace(left, right, 17):
                gaps.append((k, m, saddle_section(k, m, True)[0]))
            for sign, label in ((1, "Unstable branch"), (-1, "Stable branch")):
                trajectories.extend((label, t, x, y) for t, x, y in paths[sign])

    out = PROJECT / "Figure_Data"
    write_csv(out / "Figure_15_Separatrix_Section_Matches.csv",
              ("k", "fold", "hopf", "match", "change", "gap", "left", "gap_left", "right", "gap_right"),
              matches)
    write_csv(out / "Figure_15_Separatrix_Section_Gaps.csv", ("k", "m", "gap"), gaps)
    write_csv(out / "Figure_15_Saddle_Separatrix_Trajectories.csv", ("branch", "t", "x", "y"), trajectories)
    return matches[0][0], matches[0][2], matches[0][3]


def one_turn(p, low, saddle, radius, fine, dense=False):
    def return_x(t, z):
        return z[0] - low[0]

    def strip_edge(t, z):
        return z[0] - (saddle[0] - .003)

    # The initial point is already on the section. Stop at the next upward hit.
    return_x.direction = 1
    return_x.terminal = 2
    rtol, atol, step = (4e-13, 4e-15, .25) if fine else (7e-11, 7e-13, .52)
    sol = solve_ivp(lambda t, z: rhs(t, z, p), (0, 240), (low[0], low[1]-radius),
                    events=(return_x, strip_edge), dense_output=dense, method="DOP853",
                    rtol=rtol, atol=atol, max_step=step)
    assert sol.success and len(sol.t_events[0]) == 2
    strip_hits = sol.t_events[1]
    assert len(strip_hits) in (0, 2)
    residual = low[1] - sol.y_events[0][-1, 1] - radius
    in_strip = strip_hits[-1] - strip_hits[0] if len(strip_hits) else 0.
    return residual, sol.t_events[0][-1], in_strip, sol


def near_loop(k, hopf, match):
    """Shoot one-turn cycles at increasing fractions of the Hopf-to-match interval."""
    rows, traces = [], []
    labels = {.5: "1", .99: "2", .9999: "3"}
    for fraction in (.05, .25, .5, .75, .9, .97, .99, .997, .999, .9997, .9999, .99997):
        m = hopf + fraction * (match - hopf)
        p = bt_parameters(k, m)
        _, paths, low, saddle = saddle_section(k, m, True, True)
        stable_radius = low[1] - paths[-1][-1, 2]
        bracket = (.002*stable_radius, (1.-1e-7)*stable_radius)

        def shoot(fine):
            return brentq(lambda r: one_turn(p, low, saddle, r, fine)[0], *bracket,
                          xtol=4e-15, rtol=3e-14)

        radius, radius_coarse = shoot(True), shoot(False)
        residual, period, residence, sol = one_turn(p, low, saddle, radius, True, True)
        _, coarse_period, coarse_residence, _ = one_turn(p, low, saddle, radius_coarse, False)
        period_error = abs(period-coarse_period)
        assert period_error < .02 and abs(residual) < 2e-11
        rows.append((fraction, m, match-m, radius, period, residence, residence/period,
                     period-residence, saddle[0], saddle[1], low[0], low[1], residual,
                     period_error, abs(radius_coarse-radius), abs(residence-coarse_residence)))
        if fraction in labels:
            times = np.linspace(0, period, 1001)
            states = sol.sol(times)
            traces.extend((labels[fraction], fraction, m, t, x, y, saddle[0]-x)
                          for t, x, y in zip(times, *states))

    out = PROJECT / "Figure_Data"
    write_csv(out / "Figure_16_Return_and_Saddle_Residence_Times.csv",
              ("fraction", "m", "m_loop_minus_m", "radius", "period", "time_in_strip",
               "fraction_in_strip", "time_outside", "Xs", "Ys", "Xl", "Yl", "closure",
               "period_refinement", "radius_refinement", "strip_time_refinement"), rows)
    write_csv(out / "Figure_16_Near_Loop_Trajectories.csv", ("orbit", "fraction", "m", "t", "x", "y", "Xs_minus_x"),
              traces)


if __name__ == "__main__":
    k, m_hopf, m_match = separatrix_matches()
    print("Wrote the three separatrix tables for Figure 15.", flush=True)
    near_loop(k, m_hopf, m_match)
    print("Wrote the two near-loop timing tables for Figure 16.")
