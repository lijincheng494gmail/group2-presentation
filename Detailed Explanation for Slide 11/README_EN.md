[Back to index](../README_EN.md) · [中文](README.md) · **English**

[Previous: Slide 10](../Detailed%20Explanation%20for%20Slide%2010/README_EN.md) · [Next: Slide 12](../Detailed%20Explanation%20for%20Slide%2012/README_EN.md)

# Slide 11 — Where the Fold and Hopf Curves Meet

> A Fold and a Hopf Curve Meet at a Bogdanov–Takens Point

## 01 — Mathematical Questions

- An equilibrium can participate in a collision and also lose stability. How are those changes related in a parameter plane?
- Why are two zero eigenvalues insufficient by themselves to establish a Bogdanov–Takens (BT) bifurcation?
- As m increases along k = 0.98, which equilibria change and which one persists?

**Distinguish the curves first.** A fold curve records parameters at which two equilibria collide. A Hopf curve records parameters at which a simple equilibrium's eigenvalues cross the imaginary axis with nonzero frequency. A BT point is a particular double-zero degeneracy; once its nondegeneracy conditions are checked, it organizes these nearby bifurcations.

## 02 — Main Results

Fix the original parameters

![Mathematical formula](equations/math-1de0ef1e577f.svg)

and vary carrying capacity k and consumption m independently. The BT parameter pair and its population coordinates are

![Mathematical formula](equations/math-40bb7aa5848c.svg)

![BT parameter plane, its two curves and their common tangent](figures/bt-curves.svg)

**Reading the figure:** both axes are parameters. The vertical dashed line k = 0.98 holds capacity fixed; moving upwards increases m. The right panel enlarges the common tangent at BT. Interior points of the Hopf curve have D > 0; its BT endpoint has D = 0 and is not itself a nonzero-frequency Hopf point.

| Position along k = 0.98 | Low-density equilibrium | Middle equilibrium | High-density equilibrium |
| --- | --- | --- | --- |
| A: m = 3.385, before the fold | Absent | Absent | Sink |
| B: m = 3.389, between fold and Hopf | Newly created sink | Newly created saddle | Remains a sink |
| C: m = 3.399, after Hopf | Becomes a source | Remains a saddle | Remains a sink |

The calculations are in the [sample data](figures/bt-samples.json). **The two transitions change the low-density structure while the high-density attractor persists.** The BT equilibrium itself is an unstable double equilibrium.

## 03 — Literature & Mathematical Analysis

### 11.1 Locate the double-zero eigenvalue

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| **Y. A. Kuznetsov (1998), [Elements of Applied Bifurcation Theory, 2nd ed.](https://doi.org/10.1007/b98848), §8.4**. BT analysis begins with a double zero eigenvalue and a nonzero nilpotent linear part, followed by nonlinear and parameter-unfolding tests. | At $`(k,m)=(1,17/5)`$, the equilibrium polynomial has a double root $`X=1/5`$. The corresponding nonzero Jacobian satisfies $`J_B^2=0`$. A separate simple root $`X=1/2`$ gives the high-density attractor. |

<details>
<summary><strong>Mathematical Details: the equilibrium equation, BT coordinates and nilpotent Jacobian</strong></summary>

The prey per-capita growth rate and equilibrium polynomial for this family are

![Mathematical formula](equations/math-f941a3e5418b.svg)

![Mathematical formula](equations/math-6088b3e4101f.svg)

At $`k=1,m=17/5`$, exact factorisation gives

![Mathematical formula](equations/math-21d6c057c534.svg)

The predator nullcline

![Mathematical formula](equations/math-3e5bb824a2d8.svg)

then gives

![Mathematical formula](equations/math-9023ef621161.svg)

Both lie strictly in the positive quadrant. At a double root, P8 gives

![Mathematical formula](equations/math-f158abcfa8b8.svg)

Here $`s=1/17`$ and hence $`s+\beta/e=1/5`$, making the trace zero at the lower double root. Substitution into the original Jacobian gives

![Mathematical formula](equations/math-006bbbfa7fc6.svg)

Both eigenvalues vanish, but the matrix itself is not zero: it has a length-two Jordan chain at eigenvalue zero. The P9 condition $`\pm i\omega,\omega>0`$ does not apply here.

More generally, for a candidate state (z,w), the double-root and zero-trace equations give

![Mathematical formula](equations/math-625fe715d9f9.svg)

These equations locate candidates. The next two nondegeneracy tests are needed to establish a regular BT point.

</details>

### 11.2 Are the essential quadratic terms nonzero?

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| The regular BT conditions in [Kuznetsov (1998), §8.4](https://doi.org/10.1007/b98848) require two essential nonzero quadratic coefficients. If either vanishes, higher-order analysis is needed. | Use local velocity coordinates $`u=x-z,v=F(x,y)`$ while retaining original time. They give $`a_{20}=3`$, $`b_{11}=-13/12`$, and product $`-13/4\ne0`$. |

<details>
<summary><strong>Mathematical Details: deriving the BT quadratic coefficients from the original vector field</strong></summary>

Write $`F=g(x;k)-mxy/(\beta+y)`$ and $`G=y(mx/(\beta+y)-d)`$. Here e = 1. Since $`F_y(E_B)=-5/12\ne0`$, the pair

![Mathematical formula](equations/math-270af48d595c.svg)

is a valid local coordinate system. It uses position and velocity; time is unchanged. Invert the relation for y:

![Mathematical formula](equations/math-1590100c5494.svg)

The chain rule $`\dot v=F_xF+F_yG`$ gives the exact formula

![Mathematical formula](equations/math-fc3c1b83b80c.svg)

Differentiate at $`x=z=1/5,v=0,k=1,m=17/5`$:

![Mathematical formula](equations/math-fd1d7bcc6f9f.svg)

At criticality the local field is therefore

![Mathematical formula](equations/math-598a672d4b77.svg)

The near-identity coordinate change

![Mathematical formula](equations/math-ab3ece1e1434.svg)

removes the quadratic $`V^2`$ term and retains $`\dot U=V`$. The two essential quadratic coefficients remain 3 and $`-13/12`$. Thus $`a_{20}b_{11}\ne0`$ holds. No original parameter is reset to one, and neither time nor these coefficients is normalized.

**Why is the critical equilibrium itself unstable?** For positive u, consider the region between $`v=u^{3/2}`$ and $`v=2u^{3/2}`$. On a boundary $`v=cu^{3/2}`$,

![Mathematical formula](equations/math-9ff65a001da5.svg)

The leading sign is positive at the lower boundary c = 1 and negative at the upper boundary c = 2. Sufficiently close to the origin these boundaries trap an outgoing region, where $`\dot u=v\ge u^{3/2}>0`$. Trajectories in it eventually leave a fixed small neighbourhood. Such trajectories can start arbitrarily close to the origin, establishing instability.

</details>

### 11.3 Do k and m supply two independent unfolding directions?

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [Kuznetsov (1998), §8.4](https://doi.org/10.1007/b98848) requires the original parameter family to have a full-rank derivative into local unfolding parameters. This ensures that both theoretical controls can be realized by actual model parameters. | Direct parameter differentiation gives an unfolding matrix with determinant $`271/1224\ne0`$. Together with the quadratic test, this establishes a regular BT point rather than only a T = D = 0 candidate. |

<details>
<summary><strong>Mathematical Details: unfolding parameters, their 2×2 derivative and rank</strong></summary>

Using the exact H at fixed reference position z = 1/5, define

![Mathematical formula](equations/math-c9da021064fe.svg)

After removing the quadratic $`V^2`$ term and translating U to remove the linear displacement term, the first-order parts of the unfolding parameters are

![Mathematical formula](equations/math-89cf9d4e3601.svg)

The μ parameters are local combinations of original parameter displacements, not nondimensional variables. For this first-order parameter derivative, $`a_{20},b_{11},c_{02}`$ are evaluated at criticality. At (k,m) = (1,17/5),

![Mathematical formula](equations/math-503f6d76e4c8.svg)

Thus these physical parameters independently control the local unfolding. An additional algebraic cross-check directly in original coordinates gives

![Mathematical formula](equations/math-9711c20f527c.svg)

This second determinant supports regularity of the critical equations; it does not replace the quadratic coefficient test. The complete chain is **nonzero nilpotent linear part → two nonzero essential quadratic coefficients → full-rank two-parameter unfolding**. Together these hypotheses permit the regular BT theorem.

That theorem describes nearby fold, Hopf and saddle-homoclinic curves meeting BT in their closures. The current figure plots the first two. It does not locate a particular distant homoclinic connection or count all global periodic orbits.

[verify_bt.py](verify_bt.py) constructs H from the original F and G and uses exact rational arithmetic to check the quadratic coefficients, unfolding matrix and both determinants.

</details>

### 11.4 Why are the curves tangent, and why does fold precede Hopf?

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| The local BT organization is described in [Kuznetsov (1998), §8.4](https://doi.org/10.1007/b98848). Each fold or Hopf event must still meet its own conditions. | Solve $`(P,P_X)=0`$ and $`(P,T)=0`$ separately, keeping the D > 0 side of the Hopf curve. Both have $`dm/dk=3/5`$ at BT. Numerical solution at k = 0.98 places the fold below the Hopf threshold. |

<details>
<summary><strong>Mathematical Details: common tangent, positive-determinant side and the k = 0.98 slice</strong></summary>

At BT, the polynomial derivatives are

![Mathematical formula](equations/math-9307058a1502.svg)

Both fold and zero-trace curves satisfy $`P(X(k),k,m(k))=0`$. Differentiating at criticality gives

![Mathematical formula](equations/math-6e78e6f379b9.svg)

The two parameter curves therefore share a tangent. Differentiating their respective second constraints gives

![Mathematical formula](equations/math-af11d7155a59.svg)

The total derivative of the determinant along the zero-trace curve is

![Mathematical formula](equations/math-9c0ce887085f.svg)

Hence the nearby k < 1 side has D > 0 and can be Hopf. The continuation of the zero-trace curve to k > 1 has D < 0 and is not Hopf. The plotted Hopf curve retains only the positive-determinant side.

At fixed k = 0.98, solving the original-parameter equations gives

![Mathematical formula](equations/math-4ef35dbc079c.svg)

Near the fold, $`P_m=X>0,P_{XX}<0`$, so the pair of roots exists on the larger-m side. The smaller root has $`P_X>0`$, and the larger root has $`P_X<0`$, making the latter a saddle. The smaller root initially has negative trace; it becomes positive at the subsequent Hopf crossing.

An independent calculation at the Hopf point of this finite slice gives

![Mathematical formula](equations/math-2a79134096aa.svg)

![Mathematical formula](equations/math-7b40930130e8.svg)

These values use original time and $`q_1=1`$, as on P9, but the derivatives are recomputed for this parameter family. Their signs independently confirm a nondegenerate crossing and a small attracting cycle just above this Hopf threshold. [verify_bt_slice.py](verify_bt_slice.py) records the calculation. These decimals are numerical cross-checks; regularity at the BT point itself is established by the preceding exact calculations.

The traces and determinants were recomputed at every root for A, B and C; see the [sample data](figures/bt-samples.json). The two crossings thus change different things: equilibrium count first, stability of an existing equilibrium second.

</details>

### 11.5 Why does the separate high-density attractor persist?

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| Persistence and local stability of hyperbolic equilibria underlie bifurcation analysis; see the equilibrium and structural-stability chapters of [Kuznetsov (1998)](https://doi.org/10.1007/b98848). | The degeneracy concerns the lower root. The high root $`X=1/2`$ is separated from it and is a simple attracting focus at the base parameters, so it persists and attracts in a sufficiently small parameter neighbourhood. |

<details>
<summary><strong>Mathematical Details: trace, determinant and persistence of the other root</strong></summary>

At the BT parameter pair the other equilibrium is

![Mathematical formula](equations/math-5bd6d834abbf.svg)

Its original Jacobian gives

![Mathematical formula](equations/math-6d89077513cc.svg)

It is therefore a hyperbolic attracting focus. Moreover,

![Mathematical formula](equations/math-bb8aae47624d.svg)

The implicit function theorem continues this high-density branch smoothly with the parameters. Strictly negative trace and positive determinant persist locally; the actual A, B and C samples also verify those signs.

Consequently, fold and Hopf events at low density do not imply that all long-term behaviour is oscillatory or that the high-density equilibrium also loses stability. Several attracting states may coexist. P13–P14 examine how their basins make the initial condition relevant.

</details>

**Report correspondence and reproduction:** [report PDF](../references/report-v9/Report_Group2_v9.pdf), Theorem 3.3(vi) and Theorem 3.4(iv); [TeX source](../references/report-v9/Report_Group2_v9.tex), labels `bt:candidate`, `bt:rank`, `bt:exact-rank`. Exact checks are in [verify_bt.py](verify_bt.py), the finite slice check in [verify_bt_slice.py](verify_bt_slice.py), and bilingual figures and samples are generated by [bt-curves.py](figures/bt-curves.py).
