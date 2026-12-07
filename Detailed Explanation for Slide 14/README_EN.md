[Back to index](../README_EN.md) · [中文](README.md) · **English**

[Previous: Slide 13](../Detailed%20Explanation%20for%20Slide%2013/README_EN.md) · [Back to index](../README_EN.md)

# Slide 14 — Changing carrying capacity moves the basin boundary past one initial state

> Enrichment Moves the Basin Boundary

## 01 — Mathematical Questions

- Why can changing only carrying capacity $`k`$ change the final coexistence state reached from exactly the same initial populations?
- Do the two stable equilibria lose stability, or do the sets they attract change?
- How is $`k_*\approx1.084977`$ computed? How does lying exactly on the boundary differ from using a six-decimal parameter value?

## 02 — Main Results

Retain the P13 parameters and vary carrying capacity:

![Mathematical formula](equations/math-69bb121aa17e.svg)

**Each run holds $`k`$ constant.** We compare different autonomous systems, each started at the same initial state. This is not a trajectory with a time-dependent carrying capacity $`k(t)`$.

Throughout the parameter interval, the low-density sink, saddle and high-density sink persist. Changing $`k`$ moves both the equilibria and the saddle's stable manifold, hence the boundary between the two basins.

![The stable manifold near one fixed initial state at three carrying capacities](figures/boundary-zoom-en.svg)

**Reading the figure:** all three panels magnify the same part of phase space. The axes remain original prey and predator densities. The black dot stays at $`(0.12,4)`$; the dashed curve is the numerically computed stable manifold for that value of $`k`$. Only the boundary branch near this initial state is shown.

| Carrying capacity | Location of the fixed initial state | Long-term outcome |
| --- | --- | --- |
| $`k=1.08`$ | Low-density basin | $`(x,y)\to E_L(k)`$ |
| Exact boundary-crossing value $`k=k_*`$, numerically estimated near $`1.084977`$ | Saddle stable manifold | Exact membership implies $`(x,y)\to E_S(k_*)`$ |
| $`k=1.09`$ | High-density basin | $`(x,y)\to E_H(k)`$ |

**Both sinks remain stable during this change.** The issue is which basin contains the fixed initial state. The threshold is located numerically. The supplied report and code support one observed crossing, but do not provide a rigorous proof of exactly one crossing on the whole interval $`[1,1.25]`$. The calculation and its scope are retained below.

## 03 — Literature & Mathematical Analysis

### 14.1 Establish that no equilibrium disappears or loses stability across the interval

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| **G. Teschl (2012), *Ordinary Differential Equations and Dynamical Systems***, [author's text](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf), §9.1 on local spectra and §9.2 on hyperbolic invariant manifolds. Simple equilibria continue with parameters; hyperbolicity requires their spectra to avoid zero real parts. | Give three disjoint root intervals for this family's cubic, then simplify the trace at a root. This proves two outer sinks and a middle saddle for every $`k\in[1,5/4]`$, rather than checking only the three pictured values. |

<details>
<summary><strong>Mathematical Details: three simple feasible roots and two stable outer branches on the full interval</strong></summary>

Along this path $`s=11/980`$ is independent of $`k`$. The equilibrium equation is

![Mathematical formula](equations/math-fbf105fbaf3f.svg)

Multiply the polynomial by the positive number $`k`$ to simplify sign calculations:

![Mathematical formula](equations/math-4759d5363c25.svg)

This preserves its roots and does not change the original differential equation's variables or time.

**Three disjoint sign-changing intervals.** For every $`1\le k\le5/4`$,

![Mathematical formula](equations/math-321f77dc9785.svg)

Therefore each of

![Mathematical formula](equations/math-adaf9611f7d0.svg)

contains at least one root. A cubic has at most three roots, so there is exactly one in each interval and all are simple. All satisfy $`s<X<k`$ and have positive predator density. Thus $`E_L(k),E_S(k),E_H(k)`$ exist throughout the interval; no fold collision occurs.

**Stability can also be proved for the whole interval.** At a root,

![Mathematical formula](equations/math-530a91dab3b9.svg)

Eliminating the cubic term using $`P_k(X)=0`$ gives the exact identity

![Mathematical formula](equations/math-16b59f1332d8.svg)

As $`k\ge1`$ and $`X>0`$, every term on the right is negative, so all three traces are negative. Moreover,

![Mathematical formula](equations/math-2315541fdcc0.svg)

and the root slopes have signs positive, negative, positive. Hence

![Mathematical formula](equations/math-bda7e3d86c5a.svg)

The two outer branches remain hyperbolic sinks, while the middle branch remains a hyperbolic saddle. Node versus focus can change without losing attraction; the switch here does not pass through a Hopf loss of stability.

**The two-basin global structure persists as well.** Since $`4\le\alpha k\le5`$,

![Mathematical formula](equations/math-27a99fe15d51.svg)

The P13 weighted divergence remains strictly negative, and $`s<k`$ ensures permanence. Apply the P13 limit-set and boundary argument at each fixed $`k`$: there are still two attracting basins with the saddle's stable manifold as their common boundary.

</details>

### 14.2 Convert “the boundary crosses the initial state” into an intersection equation

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| **Teschl (2012)**, [§9.2, Theorem 9.6](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=271), gives smooth parameter dependence of local stable manifolds of hyperbolic equilibria. Together with parameter dependence of solutions, it permits tracing transverse section intersections. | Fix the horizontal section $`y=4`$ and follow the nearby branch's intersection $`(\chi(4,k),4)`$. Locate the threshold from $`\chi(4,k)=3/25`$. |

<details>
<summary><strong>Mathematical Details: fixed initial state, moving boundary, and the saddle limit</strong></summary>

For each fixed $`k`$, write the solution as $`\phi_t^{(k)}(z_0)`$ and define

![Mathematical formula](equations/math-39abb5cb0204.svg)

Use the fixed section

![Mathematical formula](equations/math-8728338bb651.svg)

Follow the intersection on the branch near $`(0.12,4)`$, denoted by

![Mathematical formula](equations/math-2653d6dc814c.svg)

This notation selects one branch; it does not assert that the entire stable manifold intersects every horizontal section only once. As long as this intersection remains transverse and the selected branch persists, parameter dependence of the stable manifold and flow makes the intersection continuous in $`k`$.

The initial state $`z_0=(3/25,4)`$ remains fixed, so the boundary passes through it when

![Mathematical formula](equations/math-71fd4310e7f0.svg)

Numerical values are

| $`k`$ | Computed $`\chi(4,k)`$ | Relative to the fixed $`x_0=0.12`$ |
| --- | --- | --- |
| $`1.08`$ | $`0.120664406652`$ | Relevant intersection is to its right |
| $`1.084976819222\ldots`$ | $`0.12`$ | Boundary passes through it |
| $`1.09`$ | $`0.119343157133`$ | Relevant intersection is to its left |

With the P13 basin classification, the changing position relative to this local boundary explains the switch from the low-density destination to the high-density destination. The comparison concerns the **initial state's position relative to the boundary**; the initial state is not itself treated as an equilibrium for an eigenvalue calculation.

If an exact parameter $`k_*`$ places $`z_0`$ in $`W^s(E_S(k_*))`$, convergence to the saddle follows by definition. The rounded value $`k=1.084977`$ will generally not put the initial state exactly on the manifold. A trajectory can remain near the saddle for a long time and then depart toward a sink along an unstable direction. Rounded parameters and a long residence near the saddle therefore do not establish exact convergence to it.

</details>

### 14.3 Numerically locate the threshold from the stable eigendirection

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| **Teschl (2012)**, §9.2, supplies the stable-manifold tangent at the saddle. The official solver documentation for [SciPy `solve_ivp`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) and [`brentq`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.brentq.html) describes integration, section events and bracketed root finding. | The report's [Figure 17 recomputation script](../references/report-v9/Data_Generation/Figure_17_Recompute_Basin_Switching.py) checks section locations using two integrators and two seed sizes. This page recomputes the cases $`k=1.08,1.09`$ and the threshold, with bilingual plots and saved results. |

![Numerical continuation of the basin boundary and two time series from one initial state](figures/basin-switching-en.svg)

The left horizontal axis is the parameter $`k`$, not time: each marker is a section intersection for a separate fixed-parameter system. The right horizontal axis is time, comparing the runs at $`k=1.08`$ and $`1.09`$ from the same initial state.

<details>
<summary><strong>Mathematical Details: numerical procedure, checks, and the scope of “exactly once”</strong></summary>

**Step 1: find the saddle at the selected $`k`$.** Compute the three feasible roots of $`P_k`$, select the middle root $`X_S(k)`$, and recover $`Y_S=980X_S/11-1`$. Compute the original vector field's Jacobian and an eigenvector $`v_s`$ of its negative eigenvalue.

**Step 2: integrate backward from an approximate stable-manifold seed.** Use a displacement controlled in predator density:

![Mathematical formula](equations/math-4a3244fe5faf.svg)

Integrate the original equations toward smaller times until the first selected event $`y=4`$, obtaining the prey coordinate $`\chi(4,k)`$. The seed lies on the tangent line and introduces a truncation error; changing $`\varepsilon`$ checks its influence.

**Step 3: solve for the section residual.** Use

![Mathematical formula](equations/math-2c48d92122e5.svg)

in Brent's method on a bracket with opposite computed signs. The report uses two nearby bracketing parameters; this page recomputes on $`[1.0849,1.0851]`$.

| Check | Integrator | Stable-tangent seed displacement | Relative / absolute tolerance | Maximum time step |
| --- | --- | --- | --- | --- |
| Main calculation | DOP853 | $`10^{-5}`$ | $`10^{-10}/10^{-13}`$ | $`0.1`$ |
| Refined calculation | Radau | $`10^{-6}`$ | $`10^{-11}/10^{-14}`$ | $`0.05`$ |

The recomputed values are

![Mathematical formula](equations/math-ada32052c771.svg)

They differ by about $`3.5\times10^{-13}`$ and agree with the report's saved estimates. This is a numerical consistency check, not a rigorous interval error bound. Forward integration to $`t=160`$ at $`k=1.08`$ and $`1.09`$ approaches, respectively,

![Mathematical formula](equations/math-77363236f17c.svg)

**What supports the slide's “exactly once on the whole interval”?** The original recomputation script saves 37 section samples across $`[1,1.25]`$. It checks that the sampled $`\chi`$ values decrease and that the two solvers' intersection estimates differ by less than $`10^{-8}`$. These observations support the pictured single switch. Decrease on a finite sample cannot prove monotonicity between all sample points or exclude additional zeros on the continuous interval. The supplied report §4.6, data and code do not provide a further analytic monotonicity proof or validated interval computation. This part is therefore recorded here as **numerical evidence**.

The analytic results in 14.1 establish three equilibria, two stable sinks, and absence of cycles and saddle loops across the full interval. The recomputed numerical results establish the displayed manifold intersections, threshold estimate and two trajectory outcomes. Their respective supporting calculations are explicit.

[Plotting and verification code](figures/basin-switching.py) · [Recomputed results](figures/basin-switching-checks.json) · [Report's saved threshold](../references/report-v9/Figure_Data/Figure_17_Numerical_Switching_Threshold.json) · [Report's section data](../references/report-v9/Figure_Data/Figure_17_Basin_Boundary_Section_Crossings.csv) · [Report §4.6 / Figure 17](../references/report-v9/Report_Group2_v9.pdf)

</details>
