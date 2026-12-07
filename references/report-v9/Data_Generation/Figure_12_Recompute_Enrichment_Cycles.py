"""Recompute the equilibrium branch and the eleven periodic orbits used in Figure 12.

The shooting section is x = X(k) with increasing prey density. The period
and the divergence integral use the original time variable.
"""

import csv
import itertools
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "Shared"))
from Section_2_1_Predator_Prey_Model import Parameters, rhs, jacobian, equilibria

def tensors(x, y, p):
    z = p.beta+y
    H = np.zeros((2, 2, 2))
    C = np.zeros((2, 2, 2, 2))
    H[0, 0, 0] = 2*p.r*(p.alpha-(1+3*p.alpha*x)/p.k)
    H[0, 0, 1] = H[0, 1, 0] = -p.m*p.beta/z**2
    H[1, 0, 1] = H[1, 1, 0] = p.e*p.m*p.beta/z**2
    H[0, 1, 1] = 2*p.m*p.beta*x/z**3
    H[1, 1, 1] = -p.e*H[0, 1, 1]
    C[0, 0, 0, 0] = -6*p.r*p.alpha/p.k
    for inds in set(itertools.permutations((0, 1, 1))):
        C[(0,)+inds] = 2*p.m*p.beta/z**3
        C[(1,)+inds] = -p.e*C[(0,)+inds]
    C[0, 1, 1, 1] = -6*p.m*p.beta*x/z**4
    C[1, 1, 1, 1] = -p.e*C[0, 1, 1, 1]
    return H, C


def coefficient(x, y, p):
    A = jacobian((x, y), p)
    omega = np.sqrt(np.linalg.det(A))
    H, C = tensors(x, y, p)
    q = np.array([1, (1j*omega-A[0, 0])/A[0, 1]])
    pp = np.array([1, (-1j*omega-A[0, 0])/A[1, 0]])
    pp /= np.conj(np.vdot(pp, q))
    B = lambda u, v: np.einsum('ijk,j,k->i', H, u, v)
    CC = lambda u, v, w: np.einsum('ijkl,j,k,l->i', C, u, v, w)
    projected = [np.vdot(pp, CC(q, q, q.conj())),
                 np.vdot(pp, -2*B(q, np.linalg.solve(A, B(q, q.conj())))),
                 np.vdot(pp, B(q.conj(), np.linalg.solve(2j*omega*np.eye(2)-A, B(q, q))))]
    G21 = sum(projected)
    c = G21.real/2
    return c, q[1].imag


def only_equilibrium(p):
    eqs = equilibria(p)
    if len(eqs) != 1:
        raise RuntimeError(f'Expected one feasible equilibrium at k={p.k}; got {len(eqs)}')
    return eqs[0]


def section_return(radius, p, eq, options, section):
    """Find the next crossing of x=x* with increasing prey density, starting at (x*, y*-radius).

    The short initial segment avoids detecting t=0 as a return. Its divergence
    integral and elapsed original time are included in the final result.
    exp(integral div) is the nontrivial multiplier only at a periodic orbit.
    """
    initial = np.array([eq['x'], eq['y']-radius, 0.])
    if radius <= 0 or initial[1] <= 0:
        raise ValueError('Section initial condition must be positive and below the equilibrium.')
    def augmented(t, z):
        return np.r_[rhs(t, z[:2], p), np.trace(jacobian(z[:2], p))]
    tiny = section['departure_time']
    start = solve_ivp(augmented, (0, tiny), initial, dense_output=True, **options)
    def event(t, z):
        return z[0]-eq['x']
    event.direction = section['direction']
    event.terminal = True
    sol = solve_ivp(augmented, (tiny, section['max_return_time']), start.y[:, -1],
                    events=event, dense_output=True, **options)
    if not start.success or not sol.success or len(sol.t_events[0]) != 1:
        raise RuntimeError(f'Directed return failed at k={p.k}, radius={radius}.')
    if np.min(start.y[:2]) <= 0 or np.min(sol.y[:2]) <= 0:
        raise RuntimeError('A section trajectory left the positive quadrant.')
    end = sol.y_events[0][0]
    period = float(sol.t_events[0][0])
    if rhs(period, end[:2], p)[0] <= 0:
        raise RuntimeError('Wrong section direction.')
    def dense(t):
        ts = np.atleast_1d(t)
        z = sol.sol(ts)
        mask = ts < tiny
        if np.any(mask):
            z[:, mask] = start.sol(ts[mask])
        return z
    return float(end[1]-initial[1]), period, float(end[2]), dense


def precise_extrema(dense, period, p):
    grid = np.linspace(0, period, 401)
    zz = dense(grid)[:2]
    rates = np.array([rhs(t, z, p) for t, z in zip(grid, zz.T)])
    result = {}
    for j, name in enumerate(['x', 'y']):
        times = [0., period]
        for a, b, fa, fb in zip(grid[:-1], grid[1:], rates[:-1, j], rates[1:, j]):
            if fa*fb < 0:
                times.append(brentq(lambda t: rhs(t, dense(t)[:2, 0], p)[j], a, b,
                                    xtol=1e-13, rtol=1e-14))
        vals = dense(times)[j]
        result[name+'_min'] = float(vals.min())
        result[name+'_max'] = float(vals.max())
        result[name+'_half_amplitude'] = float(np.ptp(vals)/2)
    return result


def shoot(p, hopfs, options, cfg, previous_radius=None):
    eq = only_equilibrium(p)
    near = min(hopfs, key=lambda h: abs(p.k-h['k']))
    rho = np.sqrt(max(eq['trace'], 0)/(-2*near['c']))
    predicted = 2*abs(near['q_y_imag'])*rho
    upper = eq['y']*(1-1e-6)
    # Sample both the normal-form radius and the previous orbit on this branch.
    radii = np.geomspace(max(predicted*.12, 1e-5*eq['y']), upper,
                        cfg['section']['bracket_samples'])
    extras = [min(upper, predicted*z) for z in [.5, .8, 1., 1.2, 1.8]]
    if previous_radius is not None:
        extras += [min(upper, previous_radius*z) for z in [.7, 1., 1.3]]
    radii = sorted(set([float(a) for a in radii]+extras))
    evaluations = []
    for a in radii:
        residual = section_return(a, p, eq, options, cfg['section'])[0]
        evaluations.append((a, residual))
    brackets = [(a, b) for (a, fa), (b, fb) in zip(evaluations, evaluations[1:]) if fa*fb < 0]
    if not brackets:
        raise RuntimeError(f'No nontrivial shooting bracket at k={p.k}.')
    # Continue the nearest bracket when several sampled returns change sign.
    target = predicted if previous_radius is None else previous_radius
    bracket = min(brackets, key=lambda b: abs(np.mean(b)-target))
    radius = brentq(lambda a: section_return(a, p, eq, options, cfg['section'])[0]/a,
                    *bracket, xtol=cfg['section']['brent_xtol'], rtol=cfg['section']['brent_rtol'])
    residual, period, log_multiplier, dense = section_return(radius, p, eq, options, cfg['section'])
    ts = np.linspace(0, period, cfg['orbit_samples'])
    orbit = dense(ts)[:2]
    if np.min(orbit) <= 0:
        raise RuntimeError('A sampled orbit left the positive quadrant.')
    rec = dict(k=p.k, xstar=eq['x'], ystar=eq['y'], trace=eq['trace'],
               y_section=eq['y']-radius, section_radius=radius,
               section_xdot=float(rhs(0, [eq['x'], eq['y']-radius], p)[0]),
               period=period, log_multiplier=log_multiplier, multiplier=float(np.exp(log_multiplier)),
               closure_residual=abs(residual), nearest_hopf_k=near['k'],
               hopf_predicted_x_half_amplitude=float(2*rho),
               hopf_predicted_section_radius=float(predicted), **precise_extrema(dense, period, p))
    rec['x_amplitude_prediction_ratio'] = rec['x_half_amplitude']/(2*rho)
    return rec, np.column_stack((ts, orbit.T))


def save_rows(path, rows):
    with path.open('w', newline='') as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def save_array(path, values, header):
    np.savetxt(path, values, delimiter=',', header=header, comments='', fmt='%.16g')


def find_hopf_points(p, cfg):
    hopfs = []
    for bracket in cfg['hopf_brackets']:
        k = brentq(lambda k: only_equilibrium(p.varied('k', k))['trace'], *bracket,
                   xtol=5e-15, rtol=5e-15)
        pp = p.varied('k', k)
        eq = only_equilibrium(pp)
        c, q_y_imag = coefficient(eq['x'], eq['y'], pp)
        if c >= 0 or eq['determinant'] <= 0:
            raise ValueError(f"Expected a supercritical Hopf point at k={k}.")
        hopfs.append(dict(k=k, c=c, q_y_imag=q_y_imag))
    return hopfs


def sample_equilibrium_branch(p, cfg):
    branch = []
    for k in np.linspace(cfg['branch']['k_min'], cfg['branch']['k_max'], cfg['branch']['count']):
        eq = only_equilibrium(p.varied('k', k))
        eig = eq['eigenvalues']
        branch.append(dict(k=k, x=eq['x'], y=eq['y'], trace=eq['trace'], determinant=eq['determinant'],
                           max_real_eigenvalue=max(z[0] for z in eig)))
    return branch


def main():
    cfg = json.loads((PROJECT / "Figure_Data" / "Figure_12_Enrichment_Shooting_Parameters.json").read_text())
    p = Parameters.from_dict(cfg["parameters_at_first_hopf"])
    hopfs = find_hopf_points(p, cfg)
    branch = sample_equilibrium_branch(p, cfg)
    cycles = []
    previous_radius = None
    orbit_at_2_3 = None
    for k in cfg["cycle_k"]:
        cycle, orbit = shoot(p.varied("k", k), hopfs, cfg["solver"], cfg, previous_radius)
        if cycle["closure_residual"] >= 1e-8 or not 0 < cycle["multiplier"] < 1:
            raise RuntimeError(f"Cycle check failed at k={k}.")
        cycles.append(cycle)
        previous_radius = cycle["section_radius"]
        if k == 2.3:
            orbit_at_2_3 = orbit
        print(f"k={k:.12g}  period={cycle['period']:.10g}", flush=True)

    if orbit_at_2_3 is None:
        raise ValueError("Figure 12 needs an orbit at k=2.3.")
    data = PROJECT / "Figure_Data"
    with TemporaryDirectory(dir=data) as tmp:
        out = Path(tmp)
        save_rows(out / "Figure_12_Enrichment_Equilibrium_Branch.csv", branch)
        save_rows(out / "Figure_12_Enrichment_Cycle_Characteristics.csv", cycles)
        save_array(out / "Figure_12_Enrichment_Orbit_at_k_2.3.csv", orbit_at_2_3, "t,x,y")
        for path in out.iterdir():
            path.replace(data / path.name)


if __name__ == "__main__":
    main()
