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

**Follow each left-to-right matched step:** the literature provides the procedure and assumptions; the right cell applies the same calculation to the original model and expands all analytical and numerical details in place. A numerical crossing is not presented as a theorem of uniqueness.

### 14.1 Establish that no equilibrium disappears or loses stability across the interval

<table><thead><tr><th width="50%">Literature — mathematical analysis</th><th width="50%">Our model — exact matching computations</th></tr></thead><tbody>
<tr><td><strong>1. Theoretical / numerical method</strong><p><a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf">Teschl (2012), Ordinary Differential Equations and Dynamical Systems, local stability and invariant manifolds</a></p><p>Teschl (2012), §§7.1–7.2: verify distinct hyperbolic equilibrium branches across the entire parameter interval; finite isolated samples cannot establish branch persistence.</p></td><td><strong>1. Our calculation</strong><p>For every k∈[1,5/4] show three disjoint sign-changing intervals for our cubic P_k(X). Each contains exactly one simple feasible root, so no fold collision occurs.</p></td></tr>
<tr><td><strong>2. Theoretical / numerical method</strong><p>The spectral step evaluates trace and determinant along all three branches, not just at a few display values.</p></td><td><strong>2. Our calculation</strong><p>Use P_k(X)=0 to simplify T and show T&lt;0 throughout; D signs are +,−,+ because the three cubic slopes alternate. The two outer equilibria remain sinks and the middle one remains a saddle.</p><details><summary><strong>Mathematical Details: 14.1 full proof and numerical evidence</strong></summary>
<p>Along this path <code>s=11/980</code> is independent of <code>k</code>. The equilibrium equation is</p>
<p><img src="equations/math-fbf105fbaf3f.svg" alt="Mathematical formula" /></p>
<p>Multiply the polynomial by the positive number <code>k</code> to simplify sign calculations:</p>
<p><img src="equations/math-4759d5363c25.svg" alt="Mathematical formula" /></p>
<p>This preserves its roots and does not change the original differential equation's variables or time.</p>
<p><strong>Three disjoint sign-changing intervals.</strong> For every <code>1\le k\le5/4</code>,</p>
<p><img src="equations/math-321f77dc9785.svg" alt="Mathematical formula" /></p>
<p>Therefore each of</p>
<p><img src="equations/math-adaf9611f7d0.svg" alt="Mathematical formula" /></p>
<p>contains at least one root. A cubic has at most three roots, so there is exactly one in each interval and all are simple. All satisfy <code>s&lt;X&lt;k</code> and have positive predator density. Thus <code>E_L(k),E_S(k),E_H(k)</code> exist throughout the interval; no fold collision occurs.</p>
<p><strong>Stability can also be proved for the whole interval.</strong> At a root,</p>
<p><img src="equations/math-530a91dab3b9.svg" alt="Mathematical formula" /></p>
<p>Eliminating the cubic term using <code>P_k(X)=0</code> gives the exact identity</p>
<p><img src="equations/math-16b59f1332d8.svg" alt="Mathematical formula" /></p>
<p>As <code>k\ge1</code> and <code>X&gt;0</code>, every term on the right is negative, so all three traces are negative. Moreover,</p>
<p><img src="equations/math-2315541fdcc0.svg" alt="Mathematical formula" /></p>
<p>and the root slopes have signs positive, negative, positive. Hence</p>
<p><img src="equations/math-bda7e3d86c5a.svg" alt="Mathematical formula" /></p>
<p>The two outer branches remain hyperbolic sinks, while the middle branch remains a hyperbolic saddle. Node versus focus can change without losing attraction; the switch here does not pass through a Hopf loss of stability.</p>
<p><strong>The two-basin global structure persists as well.</strong> Since <code>4\le\alpha k\le5</code>,</p>
<p><img src="equations/math-27a99fe15d51.svg" alt="Mathematical formula" /></p>
<p>The P13 weighted divergence remains strictly negative, and <code>s&lt;k</code> ensures permanence. Apply the P13 limit-set and boundary argument at each fixed <code>k</code>: there are still two attracting basins with the saddle's stable manifold as their common boundary.</p>
</details></td></tr>
</tbody></table>

### 14.2 Convert “the boundary crosses the initial state” into an intersection equation

<table><thead><tr><th width="50%">Literature — mathematical analysis</th><th width="50%">Our model — exact matching computations</th></tr></thead><tbody>
<tr><td><strong>1. Theoretical / numerical method</strong><p><a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf">Teschl (2012), Stable Manifold Theory §7.2</a></p><p>Teschl (2012), §7.2: the stable manifold of a hyperbolic saddle varies continuously with parameters; a selected transverse section can locate its boundary intersection.</p></td><td><strong>1. Our calculation</strong><p>Fix section y=4, track the branch of W^s(E_S(k)) near z₀=(3/25,4), and denote its prey coordinate by χ(4,k). The crossing condition is χ(4,k)=3/25.</p></td></tr>
<tr><td><strong>2. Theoretical / numerical method</strong><p>Exact membership in the invariant stable manifold must be distinguished from a rounded numerical threshold; an orbit at a rounded value may eventually leave the saddle.</p></td><td><strong>2. Our calculation</strong><p>We compute χ(4,1.08)≈0.120664406652 and χ(4,1.09)≈0.119343157133; the estimated zero is k*≈1.084976819222. A six-decimal k* is not exact stable-manifold membership.</p><details><summary><strong>Mathematical Details: 14.2 full proof and numerical evidence</strong></summary>
<p>For each fixed <code>k</code>, write the solution as <code>\phi_t^{(k)}(z_0)</code> and define</p>
<p><img src="equations/math-39abb5cb0204.svg" alt="Mathematical formula" /></p>
<p>Use the fixed section</p>
<p><img src="equations/math-8728338bb651.svg" alt="Mathematical formula" /></p>
<p>Follow the intersection on the branch near <code>(0.12,4)</code>, denoted by</p>
<p><img src="equations/math-2653d6dc814c.svg" alt="Mathematical formula" /></p>
<p>This notation selects one branch; it does not assert that the entire stable manifold intersects every horizontal section only once. As long as this intersection remains transverse and the selected branch persists, parameter dependence of the stable manifold and flow makes the intersection continuous in <code>k</code>.</p>
<p>The initial state <code>z_0=(3/25,4)</code> remains fixed, so the boundary passes through it when</p>
<p><img src="equations/math-71fd4310e7f0.svg" alt="Mathematical formula" /></p>
<p>Numerical values are</p>
<table><tbody><tr><td><code>k</code></td><td>Computed <code>\chi(4,k)</code></td><td>Relative to the fixed <code>x_0=0.12</code></td></tr><tr><td><code>1.08</code></td><td><code>0.120664406652</code></td><td>Relevant intersection is to its right</td></tr><tr><td><code>1.084976819222\ldots</code></td><td><code>0.12</code></td><td>Boundary passes through it</td></tr><tr><td><code>1.09</code></td><td><code>0.119343157133</code></td><td>Relevant intersection is to its left</td></tr></tbody></table>
<p>With the P13 basin classification, the changing position relative to this local boundary explains the switch from the low-density destination to the high-density destination. The comparison concerns the <strong>initial state's position relative to the boundary</strong>; the initial state is not itself treated as an equilibrium for an eigenvalue calculation.</p>
<p>If an exact parameter <code>k_*</code> places <code>z_0</code> in <code>W^s(E_S(k_*))</code>, convergence to the saddle follows by definition. The rounded value <code>k=1.084977</code> will generally not put the initial state exactly on the manifold. A trajectory can remain near the saddle for a long time and then depart toward a sink along an unstable direction. Rounded parameters and a long residence near the saddle therefore do not establish exact convergence to it.</p>
</details></td></tr>
</tbody></table>

### 14.3 Numerically locate the threshold from the stable eigendirection

<table><thead><tr><th width="50%">Literature — mathematical analysis</th><th width="50%">Our model — exact matching computations</th></tr></thead><tbody>
<tr><td><strong>1. Theoretical / numerical method</strong><p><a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html">SciPy solve_ivp and brentq; Group 2 Figure 17 recomputation</a></p><p>Numerical procedure: use the saddle's stable eigenvector for near-manifold seeds, integrate backward with an event at y=4, then bracket the zero of χ(4,k)−0.12.</p></td><td><strong>1. Our calculation</strong><p>For each k solve the middle root E_S(k), find its stable eigenvector v_s, integrate backward from E_S±εv_s to the y=4 section, and solve the scalar residual by Brent's method.</p></td></tr>
<tr><td><strong>2. Theoretical / numerical method</strong><p>SciPy solve_ivp event integration and brentq root finding provide computational estimates; solver agreement and a finite parameter grid do not prove uniqueness over a continuous interval.</p></td><td><strong>2. Our calculation</strong><p>DOP853 and Radau with two ε seed scales agree near k*≈1.084976819222. A grid of 37 k values displays one crossing, but no rigorous proof of exactly one crossing over all k∈[1,1.25] is supplied; the page labels this explicitly as numerical evidence.</p><details><summary><strong>Mathematical Details: 14.3 full proof and numerical evidence</strong></summary>
<p><strong>Step 1: find the saddle at the selected <code>k</code>.</strong> Compute the three feasible roots of <code>P_k</code>, select the middle root <code>X_S(k)</code>, and recover <code>Y_S=980X_S/11-1</code>. Compute the original vector field's Jacobian and an eigenvector <code>v_s</code> of its negative eigenvalue.</p>
<p><strong>Step 2: integrate backward from an approximate stable-manifold seed.</strong> Use a displacement controlled in predator density:</p>
<p><img src="equations/math-4a3244fe5faf.svg" alt="Mathematical formula" /></p>
<p>Integrate the original equations toward smaller times until the first selected event <code>y=4</code>, obtaining the prey coordinate <code>\chi(4,k)</code>. The seed lies on the tangent line and introduces a truncation error; changing <code>\varepsilon</code> checks its influence.</p>
<p><strong>Step 3: solve for the section residual.</strong> Use</p>
<p><img src="equations/math-2c48d92122e5.svg" alt="Mathematical formula" /></p>
<p>in Brent's method on a bracket with opposite computed signs. The report uses two nearby bracketing parameters; this page recomputes on <code>[1.0849,1.0851]</code>.</p>
<table><tbody><tr><td>Check</td><td>Integrator</td><td>Stable-tangent seed displacement</td><td>Relative / absolute tolerance</td><td>Maximum time step</td></tr><tr><td>Main calculation</td><td>DOP853</td><td><code>10^{-5}</code></td><td><code>10^{-10}/10^{-13}</code></td><td><code>0.1</code></td></tr><tr><td>Refined calculation</td><td>Radau</td><td><code>10^{-6}</code></td><td><code>10^{-11}/10^{-14}</code></td><td><code>0.05</code></td></tr></tbody></table>
<p>The recomputed values are</p>
<p><img src="equations/math-ada32052c771.svg" alt="Mathematical formula" /></p>
<p>They differ by about <code>3.5\times10^{-13}</code> and agree with the report's saved estimates. This is a numerical consistency check, not a rigorous interval error bound. Forward integration to <code>t=160</code> at <code>k=1.08</code> and <code>1.09</code> approaches, respectively,</p>
<p><img src="equations/math-77363236f17c.svg" alt="Mathematical formula" /></p>
<p><strong>What supports the slide's “exactly once on the whole interval”?</strong> The original recomputation script saves 37 section samples across <code>[1,1.25]</code>. It checks that the sampled <code>\chi</code> values decrease and that the two solvers' intersection estimates differ by less than <code>10^{-8}</code>. These observations support the pictured single switch. Decrease on a finite sample cannot prove monotonicity between all sample points or exclude additional zeros on the continuous interval. The supplied report §4.6, data and code do not provide a further analytic monotonicity proof or validated interval computation. This part is therefore recorded here as <strong>numerical evidence</strong>.</p>
<p>The analytic results in 14.1 establish three equilibria, two stable sinks, and absence of cycles and saddle loops across the full interval. The recomputed numerical results establish the displayed manifold intersections, threshold estimate and two trajectory outcomes. Their respective supporting calculations are explicit.</p>
<p><a href="figures/basin-switching.py">Plotting and verification code</a> · <a href="figures/basin-switching-checks.json">Recomputed results</a> · <a href="../references/report-v9/Figure_Data/Figure_17_Numerical_Switching_Threshold.json">Report's saved threshold</a> · <a href="../references/report-v9/Figure_Data/Figure_17_Basin_Boundary_Section_Crossings.csv">Report's section data</a> · <a href="../references/report-v9/Report_Group2_v9.pdf">Report §4.6 / Figure 17</a></p>
</details></td></tr>
</tbody></table>

