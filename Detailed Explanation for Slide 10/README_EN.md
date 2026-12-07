[Back to index](../README_EN.md) · [中文](README.md) · **English**

[Previous: Slide 09](../Detailed%20Explanation%20for%20Slide%2009/README_EN.md) · [Next: Slide 11](../Detailed%20Explanation%20for%20Slide%2011/README_EN.md)

# Slide 10 — How Two Fold Curves Meet at a Cusp

> Two Fold Curves Meet at a Cusp

## 01 — Mathematical Questions

- P6 crossed two folds while varying one parameter. How are those collisions arranged when two parameters vary?
- Why are there three coexistence equilibria inside the cusp region and one outside?
- Is the triple root only an algebraic event, or can we also determine whether nearby populations approach it?

**Identify the plotted space first.** Both axes of the left panel, m and β, are model parameters. Each point specifies a model. A curve marks parameter pairs at which two equilibria collide; the cusp marks their three-way collision. Population coordinates are denoted separately by (X,Y).

## 02 — Main Results

Fix $`(r,k,\alpha,e,d)=(1,1,10,1,2)`$ and vary the original parameters m and β independently. The cusp parameter pair and population state are

![Mathematical formula](equations/math-763dbc6e710c.svg)

The subscript c denotes the cusp on this page; it is distinct from P4's invasion-threshold notation.

![Cusp in the original parameter plane and a fixed-consumption section](figures/cusp-curves.svg)

| Parameter location near the cusp | Number of distinct coexistence equilibria |
| --- | --- |
| Inside the wedge between the curves | 3 simple equilibria |
| Outside the wedge | 1 simple equilibrium |
| On a curve, away from its tip | 2 distinct equilibria: one double root and one simple root |
| At the cusp itself | 1 position, with multiplicity 3 |

**Reading the figure:** the green region in the left panel has three equilibria. The right panel follows the vertical dashed line at fixed m = 3.4, varying only β. Count the intersections of a vertical line with that equilibrium branch. Curve colours identify collision branches; they do not by themselves encode stability.

At the cusp, $`P=P_X=P_{XX}=0`$. A negative transverse eigenvalue and an inward centre cubic term establish that **the triple equilibrium is locally asymptotically stable**. This does not claim convergence from every positive initial state.

## 03 — Literature & Mathematical Analysis

### 10.1 Locate the triple root from the equilibrium polynomial

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| **Y. A. Kuznetsov (1998), [Elements of Applied Bifurcation Theory, 2nd ed.](https://doi.org/10.1007/b98848)**, Chapter 8 on two-parameter equilibrium bifurcations and the cusp. When the quadratic term in the one-dimensional centre direction vanishes, a nonzero cubic term and two independent unfolding directions are required. | Our equilibrium equation is cubic. Solve $`P=P_X=P_{XX}=0`$ exactly, then check feasibility, cubic nondegeneracy, parameter independence and the transverse eigenvalue. |

<details>
<summary><strong>Mathematical Details: deriving 3.7, 0.135 and (0.30, 0.42)</strong></summary>

The coexistence conditions give

![Mathematical formula](equations/math-7348daf136ef.svg)

A triple root requires three equations at the same position:

![Mathematical formula](equations/math-2b22fd291675.svg)

Starting with the last equation and substituting back gives

![Mathematical formula](equations/math-4b3860e1437d.svg)

![Mathematical formula](equations/math-388af34ece72.svg)

This algebraic root is feasible, since

![Mathematical formula](equations/math-f309cc70c630.svg)

Furthermore,

![Mathematical formula](equations/math-cfe7fea08920.svg)

The root is exactly triple rather than more degenerate. We must still check whether the parameters supply two independent directions and whether the full dynamics has a one-dimensional centre direction.

</details>

### 10.2 How do two parameters unfold the triple root?

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| The cusp unfolding in [Kuznetsov (1998)](https://doi.org/10.1007/b98848) requires independent parameter effects on the constant and linear centre coefficients. Having two named parameters does not guarantee this. | A local translation gives the exact equation $`10u^3+vu+(3v/10-2b)=0`$. The parameter Jacobian of the linear and constant coefficients has determinant −2, establishing their independence. |

<details>
<summary><strong>Mathematical Details: translated cubic, unfolding rank and root count</strong></summary>

Introduce local displacements

![Mathematical formula](equations/math-7c6e1e55d788.svg)

These record distance from the critical values. They do not nondimensionalize the state, parameters or time. Direct expansion gives the exact identity

![Mathematical formula](equations/math-0bea5e5a9865.svg)

Let the linear coefficient be $`a_1=v`$ and the constant coefficient $`a_0=3v/10-2b`$. Their parameter derivative is

![Mathematical formula](equations/math-650ce19fba8a.svg)

Thus m and β genuinely provide independent changes of those coefficients.

The discriminant of $`10u^3+vu+a_0`$ is

![Mathematical formula](equations/math-94373ca3c810.svg)

It gives three distinct real roots for $`\Delta>0`$ and one real root for $`\Delta<0`$. Near the critical parameters these roots remain near $`X_c=3/10`$. Strict feasibility at the collision, $`s<X<k,Y>0`$, means that all nearby real roots remain feasible. The real-root count is therefore the coexistence-equilibrium count locally.

The boundary has $`\Delta=0`$. Away from the origin it consists of a double root and a simple root; at $`v=a_0=0`$ they merge into a triple root. The cusp region is

![Mathematical formula](equations/math-cd30c1adf7b6.svg)

It can occur only for $`v<0`$, or $`m<3.7`$. Converting these coefficient coordinates back to the original parameters tilts this region into the cusp seen in the figure.

</details>

### 10.3 The two fold curves and a reproducible section

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| Cusp analysis organizes nearby double roots into two tangential saddle-node curves; see [Kuznetsov (1998), Chapter 8](https://doi.org/10.1007/b98848). An ordinary fold also requires a nonzero transverse eigenvalue. | Parametrize $`P=P_X=0`$ by the collision prey coordinate z. This yields explicit m(z) and β(z). At z = 0.3 the curves meet and $`P_{XX}`$ also vanishes. |

<details>
<summary><strong>Mathematical Details: fold formulas and the 1→3→1 section at m = 3.4</strong></summary>

If z is the double root, $`P_X(z)=0`$ gives

![Mathematical formula](equations/math-47106af6ffc7.svg)

Substitution in $`P(z)=0`$ gives

![Mathematical formula](equations/math-989e4927ec26.svg)

The figure evaluates these exact algebraic formulas. The side with z below 0.3 describes collision of the two lower roots, and the side above 0.3 the two higher roots. Both derivatives

![Mathematical formula](equations/math-ffc7a9850fc0.svg)

vanish at z = 0.3. The translated equation also gives

![Mathematical formula](equations/math-e50f3a6b3abd.svg)

the quadratic/cubic parameter relation of a cusp. At nearby non-tip points, $`P_{XX}\ne0`$ and the trace remains negative by continuity, so the collisions are ordinary saddle-nodes.

On the section m = 3.4, the two contacts are

![Mathematical formula](equations/math-4e94892ac469.svg)

As β increases from 0.07 to 0.11, the distinct coexistence counts are

| β | 0.07 | 0.08 | 0.09 | 0.10 | 0.11 |
| --- | --- | --- | --- | --- | --- |
| Distinct equilibria | 1 | 2 | 3 | 2 | 1 |

For example, β = 0.09 gives prey coordinates $`(3-\sqrt3)/10`$, $`3/10`$ and $`(3+\sqrt3)/10`$. Recover each predator coordinate using $`Y=1.7X-\beta`$.

</details>

### 10.4 Why does the triple equilibrium attract locally?

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| The centre-manifold method in [Kuznetsov (1998)](https://doi.org/10.1007/b98848) uses nonlinear terms in the zero-eigenvalue direction while retaining the stability of the transverse direction. | The transverse eigenvalue is $`-227/370`$; the original-time centre equation is $`\dot u=-(5600/227)u^3+O(u^4)`$. Both directions attract, giving local asymptotic stability. |

<details>
<summary><strong>Mathematical Details: transverse contraction and the inward cubic term</strong></summary>

The critical Jacobian is

![Mathematical formula](equations/math-330259c63927.svg)

Its determinant is zero and its trace is

![Mathematical formula](equations/math-45dac6970647.svg)

The eigenvalues are $`0,-227/370`$. The nonzero direction contracts; the zero direction requires a cubic calculation.

Write the original prey equation as $`\dot x=F(x,y)`$. Since $`F_y(E_c)\ne0`$, the pair $`u=x-X_c,w=F(x,y)`$ is a valid local coordinate system, with $`\dot u=w`$. On $`w=0`$ the second equation has

![Mathematical formula](equations/math-87dc6ab51d41.svg)

The linear w term in $`\dot w`$ is $`T_cw`$. Write the centre manifold as $`w=h(u)=a_3u^3+O(u^4)`$ and substitute into its invariance equation $`h'(u)h(u)=\dot w`$. Cubic terms give

![Mathematical formula](equations/math-81e129cbdafd.svg)

The centre dynamics in original time is therefore

![Mathematical formula](equations/math-473461c1c351.svg)

For positive u the leading term decreases u; for negative u it increases u. Both sides approach zero. Combining this with transverse contraction establishes local asymptotic stability.

In the nearby three-simple-root region the trace remains negative, while root slopes have signs positive, negative, positive. Thus both outer points attract locally and the middle point is a saddle. These are local conclusions near this cusp. Attraction at the cusp is not a global convergence theorem, and this case differs from the zero-trace triple root in P8, where the transverse eigenvalue also vanishes.

</details>

**Report correspondence and reproduction:** [report PDF](../references/report-v9/Report_Group2_v9.pdf), Theorem 3.4(iii); [TeX source](../references/report-v9/Report_Group2_v9.tex), labels `prop:cusp-example` and `eq:local-centre`. Run [verify_cusp.py](verify_cusp.py) to check the triple root, unfolding rank, transverse eigenvalue and cubic coefficient exactly. The [plotting script](figures/cusp-curves.py) generates both language figures directly from the polynomial.
