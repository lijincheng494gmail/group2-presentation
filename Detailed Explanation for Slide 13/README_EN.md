[Back to index](../README_EN.md) · [中文](README.md) · **English**

[Previous: Slide 12](../Detailed%20Explanation%20for%20Slide%2012/README_EN.md) · [Next: Slide 14](../Detailed%20Explanation%20for%20Slide%2014/README_EN.md)

# Slide 13 — Which initial states approach each of two stable coexistence states?

> Two Basins of Attraction in Case A

## 01 — Mathematical Questions

- If the same parameters admit two attracting coexistence equilibria, which one does a given trajectory approach?
- What is the dashed curve through the saddle, and why does it separate the outcomes?
- How do we exclude additional long-term outcomes such as periodic oscillations?

## 02 — Main Results

A **basin of attraction** consists of all initial states that eventually approach a specified attracting equilibrium. The **stable manifold of a saddle** consists of initial states that approach the saddle; in this planar problem it is a curve with no two-dimensional interior.

Fix the report's Case A parameters:

![Mathematical formula](equations/math-2a7355bc1c5f.svg)

| Equilibrium | Coordinates | Local type |
| --- | --- | --- |
| $`E_L`$: low-density coexistence | $`(1/20,38/11)`$ | Attracting focus |
| $`E_S`$: middle coexistence | $`(3/20,136/11)`$ | Saddle |
| $`E_H`$: high-density coexistence | $`(11/20,48)`$ | Attracting focus |

These parameters satisfy

![Mathematical formula](equations/math-a9ac48e62623.svg)

Together with the three-equilibrium structure, this strict inequality excludes periodic orbits and saddle loops. The resulting classification of the positive quadrant is

![Mathematical formula](equations/math-c8cbdbede9d3.svg)

The symbol $`\dot\cup`$ means a disjoint union; $`\partial_\Omega`$ means the boundary relative to the positive quadrant. The two sides approach the two sinks, and points on the boundary approach the saddle.

![The saddle stable manifold and two different destinations in Case A](figures/two-basins-en.svg)

**Reading the figure:** the left axes give the current population densities. The dashed curve is the numerically computed $`W^s(E_S)`$; solid curves are trajectories. A piecewise logarithmic vertical scale displays both low and high predator densities; the values remain the original densities. The right panel shows the prey density of the same two solutions against original time. At fixed $`y_0=4`$, $`x_0=0.12`$ approaches $`E_L`$, while $`x_0=0.24`$ approaches $`E_H`$.

## 03 — Literature & Mathematical Analysis

**Read each paired analytical step left to right.** The literature explains the method and its assumptions; the right column performs the same operation on the original model, with expandable derivations in place.

### 13.1 Establish two sinks and one saddle

<table><thead><tr><th width="50%">Literature — actual mathematical workflow</th><th width="50%">Our model — matching operations</th></tr></thead><tbody>
<tr><td><strong>1. Method / condition</strong><p><a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf">Teschl (2012), Ordinary Differential Equations and Dynamical Systems, §7.1</a></p><p>Teschl (2012), §7.1: solve all coexistence equilibria before using the Jacobian trace and determinant to identify sinks and saddles.</p></td><td><strong>1. Model calculation</strong><p>For Case A factor the coexistence cubic into three distinct feasible roots. Evaluate D_j=d(1−s/X_j)P′(X_j) and T_j; the outer roots give attracting foci and the middle root a saddle.</p></td></tr>
<tr><td><strong>2. Method / condition</strong><p>Two sinks prove coexistence of two local attractors, but do not yet locate their basins or exclude other global attractors.</p></td><td><strong>2. Model calculation</strong><p>Name E_L, E_S, E_H and retain their actual coordinates. The next stages establish the no-cycle structure and the saddle separatrix.</p><details><summary><strong>Mathematical Details: full calculation of 13.1</strong></summary>
<p>Use the original-model quantities</p>
<p><img src="equations/math-d88d82f0bf98.svg" alt="Mathematical formula" /></p>
<p>For these parameters,</p>
<p><img src="equations/math-bb51071943d1.svg" alt="Mathematical formula" /></p>
<p>All three roots lie in <code>(s,k)</code>. Predator density satisfies</p>
<p><img src="equations/math-e212cb3f4138.svg" alt="Mathematical formula" /></p>
<p>which gives the displayed coordinates of <code>E_L,E_S,E_H</code>. The <a href="../Detailed%20Explanation%20for%20Slide%2007/README_EN.md">identities proved on P7</a> are</p>
<p><img src="equations/math-7b7c042c7447.svg" alt="Mathematical formula" /></p>
<p>The exact values are</p>
<table><tbody><tr><td>Point</td><td>Trace <code>T</code></td><td>Determinant <code>D</code></td><td>Spectral discriminant <code>T^2-4D</code></td></tr><tr><td><code>E_L</code></td><td><code>-3163/4900</code></td><td><code>38/245&gt;0</code></td><td><code>-4891431/24010000&lt;0</code></td></tr><tr><td><code>E_S</code></td><td><code>-9631/14700</code></td><td><code>-544/3675&lt;0</code></td><td><code>220704961/216090000&gt;0</code></td></tr><tr><td><code>E_H</code></td><td><code>-8573/4900</code></td><td><code>192/245&gt;0</code></td><td><code>-1767671/24010000&lt;0</code></td></tr></tbody></table>
<p>The outer points have conjugate eigenvalues with negative real part, so they are attracting foci. The middle point has real eigenvalues of opposite signs, so it is a saddle. Local attraction alone does not determine the whole basin; that needs the global argument below.</p>
</details></td></tr>
</tbody></table>

### 13.2 Exclude cyclic behaviour with strictly negative weighted divergence

<table><thead><tr><th width="50%">Literature — actual mathematical workflow</th><th width="50%">Our model — matching operations</th></tr></thead><tbody>
<tr><td><strong>1. Method / condition</strong><p><a href="../references/report-v9/Report_Group2_v9.pdf">Bendixson–Dulac framework; Case A multiplier derived in Group 2 Report v9</a></p><p>Bendixson–Dulac: build a multiplier for the particular vector field, then test whether ∂x(BF)+∂y(BG) has a strict sign in the relevant domain.</p></td><td><strong>1. Model calculation</strong><p>For our F,G use B=(β+y)/(xy f(x)); the weighted divergence sign reduces to that of xf′(x)/f(x)−d/m.</p></td></tr>
<tr><td><strong>2. Method / condition</strong><p>Strict negative divergence excludes closed trajectories and related saddle cycles in the domain; the assumptions of boundedness and boundary behavior must still be addressed.</p></td><td><strong>2. Model calculation</strong><p>Substitute f(x)=r(1−x/k)(1+αx), verify the report's U9 inequality for Case A, and combine with Slide 03 permanence to control positive limit sets.</p><details><summary><strong>Mathematical Details: full calculation of 13.2</strong></summary>
<p><strong>Step 1: any candidate closed orbit lies in <code>0&lt;x&lt;k</code>.</strong></p>
<p>At the prey maximum of a positive periodic orbit, <code>\dot x=0</code> and <code>y&gt;0</code>. Hence</p>
<p><img src="equations/math-1ad5056b9848.svg" alt="Mathematical formula" /></p>
<p>so that maximum is below <code>k</code>. A saddle homoclinic loop has the same bound at any nonequilibrium maximum; its equilibrium endpoint is already strictly below <code>k</code>. Thus the relevant closed curve and its interior lie in <code>0&lt;x&lt;k,\ y&gt;0</code>, where <code>f(x)&gt;0</code>.</p>
<p><strong>Step 2: choose a multiplier and differentiate.</strong></p>
<p>Set</p>
<p><img src="equations/math-0f5ca73b359f.svg" alt="Mathematical formula" /></p>
<p>Simplifying the original field gives</p>
<p><img src="equations/math-2d5374a0bce8.svg" alt="Mathematical formula" /></p>
<p>Therefore</p>
<p><img src="equations/math-3b2ce0996680.svg" alt="Mathematical formula" /></p>
<p>The denominator is positive, leaving the function</p>
<p><img src="equations/math-7c9c029037d2.svg" alt="Mathematical formula" /></p>
<p><strong>Step 3: find the maximum of this function.</strong></p>
<p>Its derivative is</p>
<p><img src="equations/math-4e725cb6901b.svg" alt="Mathematical formula" /></p>
<p>As <code>\alpha k&gt;1</code>, the only stationary point in <code>(0,k)</code> is</p>
<p><img src="equations/math-c253bab7e459.svg" alt="Mathematical formula" /></p>
<p>The function increases and then decreases, with <code>R(0)=0</code> and <code>R(x)\to-\infty</code> as <code>x\to k^-</code>. Substitution gives</p>
<p><img src="equations/math-167ce6a2acb3.svg" alt="Mathematical formula" /></p>
<p>The slide's strict inequality therefore makes the weighted divergence strictly negative everywhere. For Case A, <code>\alpha k=4</code>, giving maximum <code>1/5</code>, below <code>d/m=100/147</code>.</p>
<p><strong>Step 4: exclude periodic orbits and saddle loops.</strong></p>
<p>If a periodic orbit or a saddle together with a homoclinic trajectory encloses a region <code>A</code>, the weighted field is tangent to the boundary and has zero outward flux. Yet</p>
<p><img src="equations/math-75d7ebc1cdf7.svg" alt="Mathematical formula" /></p>
<p>contradicting Green's theorem. For a loop passing through the saddle, remove a small disk around the saddle first and let its radius tend to zero. Smoothness of the field and multiplier near the saddle makes the extra circular-boundary flux tend to zero. Both kinds of cyclic invariant sets are excluded.</p>
<p>The inequality itself does not imply equilibrium uniqueness. Combined with the three Case A equilibria it gives the two-basin classification. With a unique simple root it can instead support the P12 type of global stability conclusion.</p>
</details></td></tr>
</tbody></table>

### 13.3 Why the boundary is exactly the saddle's stable manifold

<table><thead><tr><th width="50%">Literature — actual mathematical workflow</th><th width="50%">Our model — matching operations</th></tr></thead><tbody>
<tr><td><strong>1. Method / condition</strong><p><a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf">Teschl (2012), Stable Manifold Theory §7.2</a></p><p>Teschl (2012), §7.2: a hyperbolic saddle possesses a one-dimensional stable manifold, locally tangent to its stable eigenvector.</p></td><td><strong>1. Model calculation</strong><p>For our middle equilibrium E_S, define W^s(E_S)={z_0: Φ_t(z_0)→E_S} and locate its two branches in the positive state plane.</p></td></tr>
<tr><td><strong>2. Method / condition</strong><p>Combine the stable-manifold geometry with boundedness, persistence and no periodic orbits to identify the common boundary of two basins.</p></td><td><strong>2. Model calculation</strong><p>Under Case A, the stable manifold separates the basin B_L leading to E_L from basin B_H leading to E_H; points exactly on the manifold converge to E_S.</p><details><summary><strong>Mathematical Details: full calculation of 13.3</strong></summary>
<p>Let <code>\phi_t(z_0)</code> be the original system's solution from <code>z_0=(x_0,y_0)\in\Omega</code>. Define</p>
<p><img src="equations/math-4e91043a66e9.svg" alt="Mathematical formula" /></p>
<p><strong>First, every positive initial state belongs to one of these sets.</strong> Here <code>s=11/980&lt;1=k</code>, so P3 supplies compact interior limit sets. A limit set containing either sink forces the trajectory into its attracting neighbourhood and hence convergence. A limit set without equilibria would be periodic by Poincaré–Bendixson, already excluded. If it contains only the saddle <code>E_S</code> plus nonequilibrium trajectories, the generalized planar limit-set theorem requires a connection graph returning to that saddle. There is only one saddle, so a homoclinic loop would be required, also excluded. The remaining possibilities are the singleton limits <code>E_L</code>, <code>E_S</code>, or <code>E_H</code>.</p>
<p>A trajectory cannot have two distinct singleton limits, so these sets are disjoint and cover <code>\Omega</code>.</p>
<p><strong>Next, show that the stable manifold is the common basin boundary.</strong></p>
<p>1. Each unstable branch leaving <code>E_S</code> must approach a sink. It cannot return to <code>E_S</code>, because that would form an excluded homoclinic loop.</p>
<p>2. The two branches cannot approach the same sink. If both approached <code>E_L</code> (or both <code>E_H</code>), the two disjoint heteroclinic arcs and their equilibrium endpoints would form a closed Jordan curve. The weighted field has zero normal flux on the orbit segments, but strictly negative divergence inside, contradicting Green's theorem again. Truncate near the endpoints and let the neighbourhoods shrink; at a focus, use small ellipses of a local positive-definite Lyapunov function. The additional flux tends to zero. The two unstable branches must therefore approach different sinks.</p>
<p>3. Local saddle dynamics sends points on opposite sides of the stable manifold along different unstable directions and into the two open sink basins. For any <code>z\in W^s(E_S)</code>, a finite forward time takes it into this local neighbourhood. Pulling back by the locally invertible finite-time flow shows that every neighbourhood of <code>z</code> meets both basins.</p>
<p>4. Conversely, both sink basins are open: nearby initial states also enter an attracting neighbourhood after a suitable finite time. Together with the three-way decomposition, this means that an interior boundary point of either basin must lie in <code>W^s(E_S)</code>.</p>
<p>Consequently,</p>
<p><img src="equations/math-ed45333f946d.svg" alt="Mathematical formula" /></p>
<p>An unstable saddle can attract the points on its stable manifold. That set is only a curve; arbitrarily small perturbations off it can grow in the unstable direction and eventually approach a sink.</p>
</details></td></tr>
</tbody></table>

### 13.4 Computing the plotted boundary and trajectories

<table><thead><tr><th width="50%">Literature — actual mathematical workflow</th><th width="50%">Our model — matching operations</th></tr></thead><tbody>
<tr><td><strong>1. Method / condition</strong><p><a href="../references/report-v9/Data_Generation/Figure_17_Recompute_Basin_Switching.py">Teschl (2012), §7.2; original Figure 17 numerical computations</a></p><p>Numerical stable-manifold continuation starts from the saddle's stable eigenvector, seeding points close to the saddle and integrating backward to trace the manifold.</p></td><td><strong>1. Model calculation</strong><p>Compute the negative eigenpair (λ_s,v_s) at E_S. Integrate original equations backward from E_S±εv_s to obtain the two boundary branches.</p></td></tr>
<tr><td><strong>2. Method / condition</strong><p>Independently verify the basin interpretation by forward time integration from starts on opposite sides, checking the final attracting equilibrium and numerical sensitivity.</p></td><td><strong>2. Model calculation</strong><p>Integrate selected initial states in forward time and compare their endpoints to E_L,E_H. The saved figures, seeds, numerical tolerances and scripts remain in the expanded calculation.</p><details><summary><strong>Mathematical Details: full calculation of 13.4</strong></summary>
<p>At <code>E_S</code>, compute the Jacobian's negative eigenvalue <code>\lambda_s&lt;0</code> and an eigenvector <code>v_s</code>. Take small displacements on both sides:</p>
<p><img src="equations/math-14e80c2f1aa7.svg" alt="Mathematical formula" /></p>
<p>The eigenvector describes only the tangent, so these are approximate manifold seeds. Reducing <code>\varepsilon</code> and tightening solver tolerances checks numerical stability of the traced curve. Forward time contracts the stable manifold toward the saddle; backward integration extends a short near-saddle segment away from it. “Backward” means integrating the original equations toward smaller original times; no nondimensionalisation or change of equations is involved.</p>
<p>The dashed curve uses the report's <a href="../references/report-v9/Figure_Data/Figure_17_Saddle_Manifold_at_k_1.csv">Figure 17 stable-manifold data</a>. The full curve can bend. Being merely to the left or right of the saddle does not classify every initial state, and the full stable manifold need not have only one intersection with every horizontal section.</p>
<p>The trajectories start at <code>(0.12,4)</code> and <code>(0.24,4)</code> and are integrated to original time <code>t=160</code>. They approach <code>E_L</code> and <code>E_H</code>, respectively. The <a href="figures/two-basins.py">plotting and verification script</a> also checks the roots and local spectra using exact rational arithmetic; endpoint errors are saved in the <a href="figures/two-basins-values.json">verification results</a>. The plotted time series shows the interval through <code>t=70</code>.</p>
<p>Source mapping: <a href="../references/report-v9/Report_Group2_v9.pdf">report Theorem 3.4(i)</a> gives the exact Case A local classification; U9 in Theorem 3.3(iii)/Table 7 provides the divergence calculation; §4.6/Figure 17 supplies phase portraits and numerical data. Sections 13.2–13.3 supply the complete basin argument by combining these tools; the report’s local classification and numerical plot alone do not replace that argument.</p>
</details></td></tr>
</tbody></table>

