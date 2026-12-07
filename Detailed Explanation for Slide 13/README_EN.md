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

### 13.1 Establish two sinks and one saddle

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| **G. Teschl (2012), *Ordinary Differential Equations and Dynamical Systems***, [author's text](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf), §9.1: determine equilibria and use the Jacobian trace and determinant to classify hyperbolic local behaviour. | The Case A cubic factors exactly into three linear terms. Substitution in the P7 trace and determinant formulas gives two attracting outer foci and a middle saddle. |

<details>
<summary><strong>Mathematical Details: exact coordinates and local spectra of all three equilibria</strong></summary>

Use the original-model quantities

![Mathematical formula](equations/math-d88d82f0bf98.svg)

For these parameters,

![Mathematical formula](equations/math-bb51071943d1.svg)

All three roots lie in $`(s,k)`$. Predator density satisfies

![Mathematical formula](equations/math-e212cb3f4138.svg)

which gives the displayed coordinates of $`E_L,E_S,E_H`$. The [identities proved on P7](../Detailed%20Explanation%20for%20Slide%2007/README_EN.md) are

![Mathematical formula](equations/math-7b7c042c7447.svg)

The exact values are

| Point | Trace $`T`$ | Determinant $`D`$ | Spectral discriminant $`T^2-4D`$ |
| --- | --- | --- | --- |
| $`E_L`$ | $`-3163/4900`$ | $`38/245>0`$ | $`-4891431/24010000<0`$ |
| $`E_S`$ | $`-9631/14700`$ | $`-544/3675<0`$ | $`220704961/216090000>0`$ |
| $`E_H`$ | $`-8573/4900`$ | $`192/245>0`$ | $`-1767671/24010000<0`$ |

The outer points have conjugate eigenvalues with negative real part, so they are attracting foci. The middle point has real eigenvalues of opposite signs, so it is a saddle. Local attraction alone does not determine the whole basin; that needs the global argument below.

</details>

### 13.2 Exclude cyclic behaviour with strictly negative weighted divergence

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| **Teschl (2012)**, [Dulac's criterion and planar limit-set theory in §7.3](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=230). A positive multiplier preserves the direction of trajectories; Green's theorem relates zero flux across a closed invariant curve to divergence inside it. | Use the report's U9 multiplier $`B=(\beta+y)/(xyf(x))`$. Its divergence is controlled by $`xf'(x)/f(x)-d/m`$, leading to the explicit inequality on the slide. |

<details>
<summary><strong>Mathematical Details: deriving the inequality and excluding saddle loops</strong></summary>

**Step 1: any candidate closed orbit lies in $`0<x<k`$.**

At the prey maximum of a positive periodic orbit, $`\dot x=0`$ and $`y>0`$. Hence

![Mathematical formula](equations/math-1ad5056b9848.svg)

so that maximum is below $`k`$. A saddle homoclinic loop has the same bound at any nonequilibrium maximum; its equilibrium endpoint is already strictly below $`k`$. Thus the relevant closed curve and its interior lie in $`0<x<k,\ y>0`$, where $`f(x)>0`$.

**Step 2: choose a multiplier and differentiate.**

Set

![Mathematical formula](equations/math-0f5ca73b359f.svg)

Simplifying the original field gives

![Mathematical formula](equations/math-2d5374a0bce8.svg)

Therefore

![Mathematical formula](equations/math-3b2ce0996680.svg)

The denominator is positive, leaving the function

![Mathematical formula](equations/math-7c9c029037d2.svg)

**Step 3: find the maximum of this function.**

Its derivative is

![Mathematical formula](equations/math-4e725cb6901b.svg)

As $`\alpha k>1`$, the only stationary point in $`(0,k)`$ is

![Mathematical formula](equations/math-c253bab7e459.svg)

The function increases and then decreases, with $`R(0)=0`$ and $`R(x)\to-\infty`$ as $`x\to k^-`$. Substitution gives

![Mathematical formula](equations/math-167ce6a2acb3.svg)

The slide's strict inequality therefore makes the weighted divergence strictly negative everywhere. For Case A, $`\alpha k=4`$, giving maximum $`1/5`$, below $`d/m=100/147`$.

**Step 4: exclude periodic orbits and saddle loops.**

If a periodic orbit or a saddle together with a homoclinic trajectory encloses a region $`A`$, the weighted field is tangent to the boundary and has zero outward flux. Yet

![Mathematical formula](equations/math-75d7ebc1cdf7.svg)

contradicting Green's theorem. For a loop passing through the saddle, remove a small disk around the saddle first and let its radius tend to zero. Smoothness of the field and multiplier near the saddle makes the extra circular-boundary flux tend to zero. Both kinds of cyclic invariant sets are excluded.

The inequality itself does not imply equilibrium uniqueness. Combined with the three Case A equilibria it gives the two-basin classification. With a unique simple root it can instead support the P12 type of global stability conclusion.

</details>

### 13.3 Why the boundary is exactly the saddle's stable manifold

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| **Teschl (2012)**, [§9.2, Theorems 9.4–9.5](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=270), supplies stable manifolds of hyperbolic saddles. [§7.3, Theorem 7.16](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=234) classifies compact planar limit sets with finitely many equilibria. | Permanence excludes boundary limits. Strict negative weighted divergence excludes cycles and saddle loops. Only convergence to the three equilibria remains, and the one-dimensional set approaching the saddle is the common boundary of the two attracting basins. |

<details>
<summary><strong>Mathematical Details: decomposition of the positive quadrant and the common basin boundary</strong></summary>

Let $`\phi_t(z_0)`$ be the original system's solution from $`z_0=(x_0,y_0)\in\Omega`$. Define

![Mathematical formula](equations/math-4e91043a66e9.svg)

**First, every positive initial state belongs to one of these sets.** Here $`s=11/980<1=k`$, so P3 supplies compact interior limit sets. A limit set containing either sink forces the trajectory into its attracting neighbourhood and hence convergence. A limit set without equilibria would be periodic by Poincaré–Bendixson, already excluded. If it contains only the saddle $`E_S`$ plus nonequilibrium trajectories, the generalized planar limit-set theorem requires a connection graph returning to that saddle. There is only one saddle, so a homoclinic loop would be required, also excluded. The remaining possibilities are the singleton limits $`E_L`$, $`E_S`$, or $`E_H`$.

A trajectory cannot have two distinct singleton limits, so these sets are disjoint and cover $`\Omega`$.

**Next, show that the stable manifold is the common basin boundary.**

1. Each unstable branch leaving $`E_S`$ must approach a sink. It cannot return to $`E_S`$, because that would form an excluded homoclinic loop.
2. The two branches cannot approach the same sink. If both approached $`E_L`$ (or both $`E_H`$), the two disjoint heteroclinic arcs and their equilibrium endpoints would form a closed Jordan curve. The weighted field has zero normal flux on the orbit segments, but strictly negative divergence inside, contradicting Green's theorem again. Truncate near the endpoints and let the neighbourhoods shrink; at a focus, use small ellipses of a local positive-definite Lyapunov function. The additional flux tends to zero. The two unstable branches must therefore approach different sinks.
3. Local saddle dynamics sends points on opposite sides of the stable manifold along different unstable directions and into the two open sink basins. For any $`z\in W^s(E_S)`$, a finite forward time takes it into this local neighbourhood. Pulling back by the locally invertible finite-time flow shows that every neighbourhood of $`z`$ meets both basins.
4. Conversely, both sink basins are open: nearby initial states also enter an attracting neighbourhood after a suitable finite time. Together with the three-way decomposition, this means that an interior boundary point of either basin must lie in $`W^s(E_S)`$.

Consequently,

![Mathematical formula](equations/math-ed45333f946d.svg)

An unstable saddle can attract the points on its stable manifold. That set is only a curve; arbitrarily small perturbations off it can grow in the unstable direction and eventually approach a sink.

</details>

### 13.4 Computing the plotted boundary and trajectories

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| **Teschl (2012)**, §9.2: the stable manifold is tangent at the saddle to the eigendirection associated with its negative eigenvalue. | Use that direction to seed a near-saddle curve and extend it by backward integration. Integrate the specified initial states forward to identify their attracting equilibria. The original data and procedure are supplied with report Figure 17. |

<details>
<summary><strong>Mathematical Details: numerical manifold tracing, the two solutions, and sources</strong></summary>

At $`E_S`$, compute the Jacobian's negative eigenvalue $`\lambda_s<0`$ and an eigenvector $`v_s`$. Take small displacements on both sides:

![Mathematical formula](equations/math-14e80c2f1aa7.svg)

The eigenvector describes only the tangent, so these are approximate manifold seeds. Reducing $`\varepsilon`$ and tightening solver tolerances checks numerical stability of the traced curve. Forward time contracts the stable manifold toward the saddle; backward integration extends a short near-saddle segment away from it. “Backward” means integrating the original equations toward smaller original times; no nondimensionalisation or change of equations is involved.

The dashed curve uses the report's [Figure 17 stable-manifold data](../references/report-v9/Figure_Data/Figure_17_Saddle_Manifold_at_k_1.csv). The full curve can bend. Being merely to the left or right of the saddle does not classify every initial state, and the full stable manifold need not have only one intersection with every horizontal section.

The trajectories start at $`(0.12,4)`$ and $`(0.24,4)`$ and are integrated to original time $`t=160`$. They approach $`E_L`$ and $`E_H`$, respectively. The [plotting and verification script](figures/two-basins.py) also checks the roots and local spectra using exact rational arithmetic; endpoint errors are saved in the [verification results](figures/two-basins-values.json). The plotted time series shows the interval through $`t=70`$.

Source mapping: [report Theorem 3.4(i)](../references/report-v9/Report_Group2_v9.pdf) gives the exact Case A local classification; U9 in Theorem 3.3(iii)/Table 7 provides the divergence calculation; §4.6/Figure 17 supplies phase portraits and numerical data. Sections 13.2–13.3 supply the complete basin argument by combining these tools; the report’s local classification and numerical plot alone do not replace that argument.

</details>
