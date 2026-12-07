[Back to index](../README_EN.md) · [中文](README.md) · **English**

[Previous: Slide 08](../Detailed%20Explanation%20for%20Slide%2008/README_EN.md) · [Next: Slide 10](../Detailed%20Explanation%20for%20Slide%2010/README_EN.md)

# Slide 09 — How Increasing Consumption Produces Oscillations

> Increasing Consumption Destabilises Coexistence · Hopf Bifurcation

## 01 — Mathematical Questions

- If the coexistence equilibrium continues to exist, why can nearby populations change from settling down to sustained oscillation?
- How do we establish a Hopf bifurcation and determine whether the emerging periodic orbit attracts?
- What do the two rows of orange points mean, and which parameter family gives the two capacity thresholds mentioned on the slide?

**Distinguish three objects first.** An equilibrium is one state at which both population derivatives vanish. A periodic orbit is an entire repeating loop of population states. A bifurcation diagram shows equilibrium positions and selected features of periodic orbits across parameter values. Its horizontal axis is consumption m, not time.

## 02 — Main Results

Fix the original parameters $`(r,k,\alpha,\beta,e,d)=(1,1,10,6/25,1,2)`$ and vary only m. The critical parameter and equilibrium are

![Mathematical formula](equations/math-59d0708fbae6.svg)

| Position of m near the crossing | Motion near the equilibrium |
| --- | --- |
| Below 4.8 | Small perturbations decay; the coexistence equilibrium is a sink. |
| At 4.8 | The linear eigenvalues are purely imaginary; the nonlinear cubic term makes the point an attracting weak focus. |
| Slightly above 4.8 | The equilibrium is a source, surrounded by a small attracting periodic orbit. |

![Equilibrium branch and numerical periodic extrema along the consumption path](figures/hopf-consumption.svg)

**Reading the figure:** the blue curve gives equilibrium prey density: solid means attracting and dashed repelling. At a fixed m, the upper and lower orange points are the prey maximum and minimum on **one periodic orbit**. They are not two extra equilibria. They were obtained by integrating the original ODE; see the [plotting script](figures/hopf-consumption.py) and [extrema data](figures/hopf-consumption-data.csv).

At the critical point, our model satisfies

![Mathematical formula](equations/math-a3314e24cbe1.svg)

The trace crossing changes the equilibrium from attracting to repelling. The negative cubic coefficient makes the emerging orbit attracting. This is a **supercritical Hopf bifurcation** along this parameter direction. The small-cycle conclusion is local; it does not count every periodic orbit farther away.

## 03 — Literature & Mathematical Analysis

### 9.1 Track the equilibrium before testing its linear eigenvalues

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| **Y. A. Kuznetsov (1998), [Elements of Applied Bifurcation Theory, 2nd ed.](https://doi.org/10.1007/b98848)**, Chapter 3 on one-parameter equilibrium bifurcations and Chapter 5 on computation. The analysis follows a smooth equilibrium branch; a Hopf candidate requires a nonzero purely imaginary eigenvalue pair. | Solve $`P(X;m)=0`$ and recover $`Y=mX/2-6/25`$. The feasible root is simple and unique near the crossing, so the same branch can be followed smoothly. Its Jacobian gives $`T=0,D=7/5`$. |

<details>
<summary><strong>Mathematical Details: the critical equilibrium and purely imaginary eigenvalues</strong></summary>

Write the original right-hand sides as F and G. We retain the original variables and time:

![Mathematical formula](equations/math-9cdad4ba1a19.svg)

At coexistence, the predator equation gives

![Mathematical formula](equations/math-4c41afeaa784.svg)

Substitution into the prey equation gives the cubic from P5:

![Mathematical formula](equations/math-2fedaff92476.svg)

Feasibility requires $`s<X<1`$, with $`s=12/(25m)`$. The endpoint signs are $`P(s)=-sf(s)<0<P(1)=m(1-s)`$. Moreover,

![Mathematical formula](equations/math-69050e6b4c49.svg)

Thus P is strictly increasing near m = 4.8 and has exactly one feasible simple root. This establishes a smooth equilibrium branch before differentiating its trace.

Substituting $`m=24/5,X=1/5`$ gives P = 0 and $`Y=6/25>0`$. The critical Jacobian is

![Mathematical formula](equations/math-a9b9839a2a56.svg)

Consequently,

![Mathematical formula](equations/math-ba0d4228d61e.svg)

This identifies a Hopf candidate. Transversality and the nonlinear coefficient still need separate verification.

</details>

### 9.2 Does the trace actually cross zero?

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| The Hopf transversality condition in [Kuznetsov (1998)](https://doi.org/10.1007/b98848) requires a nonzero crossing speed of the eigenvalue real parts along the moving equilibrium branch. | Implicit differentiation gives $`X'(m_H)=-1/7`$. The chain rule then gives $`\widehat T'(m_H)=61/168`$. The eigenvalue real-part crossing speed is half this value. |

<details>
<summary><strong>Mathematical Details: the total derivative and the value 61/168</strong></summary>

Write the equilibrium trace as a function of two arguments:

![Mathematical formula](equations/math-10372cf8a3da.svg)

The quantity of interest is $`\widehat T(m)=T_{\rm br}(X(m),m)`$. Both m and the equilibrium coordinate X vary, so

![Mathematical formula](equations/math-0df14584abcd.svg)

Differentiate $`P(X(m);m)=0`$:

![Mathematical formula](equations/math-4dc6a17e5782.svg)

At criticality, the two partial derivatives are

![Mathematical formula](equations/math-a8b80ef09cf6.svg)

Hence

![Mathematical formula](equations/math-6c2e281ff085.svg)

Near the crossing the eigenvalues remain a complex-conjugate pair, with common real part $`\widehat T/2`$. The equilibrium therefore changes from sink to source as m increases through 4.8. Holding $`X=1/5`$ fixed would give the negative partial derivative $`-5/24`$ and the wrong crossing direction.

**Why is this the only feasible trace zero on the consumption path?** Eliminate m using the equilibrium equation:

![Mathematical formula](equations/math-2008ac58d02e.svg)

Exact factorisation gives

![Mathematical formula](equations/math-807e376d54ea.svg)

A feasible trace zero must satisfy $`0<X<x_p=9/20`$, since $`Xf'(X)=2f(X)/m>0`$. The cubic factor has discriminant $`-214501937500<0`$ and therefore one real root. Its endpoint signs place that root between 1 and 2. It has no zero in the required interval, leaving $`X=1/5`$ as the only candidate.

</details>

### 9.3 How do nonlinear terms determine the orbit's stability?

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| The Hopf normal form and first Lyapunov coefficient calculation in [Kuznetsov (1998)](https://doi.org/10.1007/b98848) combine second- and third-order derivatives into a cubic amplitude coefficient. Eigenvector and time conventions must be specified. | Differentiate the original F and G, use $`q_1=1`$ and $`\bar p^{\,T}q=1`$, and retain original time. This yields $`c_H=-1525/168`$. The derivatives, intermediate vectors and substitution are below; the [exact check](verify_hopf.py) recomputes them from the ODE. |

<details>
<summary><strong>Mathematical Details: the complete derivative-tensor calculation of c_H</strong></summary>

Translate locally by $`\xi=(x-1/5,y-6/25)^{\mathsf T}`$ and write $`\mathcal F=(F,G)^{\mathsf T}`$. Its Taylor expansion is

![Mathematical formula](equations/math-af41eba69a99.svg)

The tensors $`\mathcal B`$ and $`\mathcal C`$ contain second and third derivatives; their definitions do not include the factors $`1/2`$ and $`1/6`$. For example,

![Mathematical formula](equations/math-d222e6fe03b9.svg)

The second derivatives at this point are

![Mathematical formula](equations/math-9da084f95230.svg)

The nonzero third derivatives, with their symmetric permutations, are

![Mathematical formula](equations/math-945a8c81ef3a.svg)

For $`\omega=\sqrt{7/5}`$, choose

![Mathematical formula](equations/math-e73618d6fc1e.svg)

They satisfy $`Aq=i\omega q`$, $`A^{\mathsf T}p=-i\omega p`$ and $`\bar p^{\,T}q=1`$, fixing the amplitude convention.

First compute the two vectors used to eliminate quadratic terms:

![Mathematical formula](equations/math-3bcb1c102e27.svg)

Then project the cubic term and quadratic corrections onto the critical mode:

![Mathematical formula](equations/math-729bd7bc99fc.svg)

The amplitude cubic coefficient in original time is therefore

![Mathematical formula](equations/math-a2d002adf627.svg)

Other conventions may use $`\ell_1=c_H/\omega`$, or $`c_R=c_H/4`$ for a real amplitude $`R=2\rho`$. Their numerical values must not be mixed. Here time remains unchanged and $`\rho=|w|`$, with local expansion $`\xi=wq+\bar w\bar q+O(|w|^2)`$.

Run `python3 verify_hopf.py` to check the equilibrium, normalized eigenvectors, tensors, intermediate vectors and rational results. The script verifies the algebra; existence of a local periodic orbit follows from the Hopf theorem once its hypotheses have been checked.

</details>

### 9.4 Combine the tests to determine the cycle side and stability

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| The nondegenerate Hopf theorem in [Kuznetsov (1998)](https://doi.org/10.1007/b98848) converts nonzero crossing speed and cubic coefficient into the existence and stability of small periodic orbits. | Our crossing speed is positive and cubic coefficient negative. A small attracting orbit lies on the $`m>m_H`$ side. At the critical parameter, the nonlinear term itself still attracts. |

<details>
<summary><strong>Mathematical Details: amplitude, supercritical direction, period and plotted extrema</strong></summary>

Set $`\Delta m=m-m_H`$. In original time the amplitude equation is

![Mathematical formula](equations/math-aeda97e73f2c.svg)

Zero amplitude represents the equilibrium; positive constant amplitude represents a periodic orbit. Setting the bracket to zero gives

![Mathematical formula](equations/math-cbe8cb49eb65.svg)

Thus this small positive-amplitude branch exists for $`\Delta m>0`$ sufficiently close to zero. Its radial derivative has leading term

![Mathematical formula](equations/math-2bdadfcb900d.svg)

An amplitude that is too large decreases, and one that is too small increases: this is attraction to the periodic orbit. Its period tends to

![Mathematical formula](equations/math-76012a22de77.svg)

At $`\Delta m=0`$ the first effective radial term is $`c_H\rho^3<0`$. The equilibrium is therefore a locally asymptotically stable weak focus. Zero linear real parts do not make it a centre.

Since $`q_1=1`$, the leading prey oscillation is $`x-X(m)=2\rho\cos\phi+O(\rho^2)`$. This explains why one orbit gives a pair of prey extrema in the bifurcation diagram. The figure computes extrema directly from the original ODE; it does not extend this local approximation to the distant orange points.

**Scope.** The Hopf theorem establishes one local small-cycle branch. Separately, the report uses uniqueness, permanence and the Poincaré–Bendixson argument to prove that every nonstationary positive trajectory has a periodic limit for every $`m>24/5`$ on this consumption path. These statements still do not determine the total number of cycles, or identify every computed orbit with one globally continued branch.

</details>

### 9.5 The two capacity thresholds on the slide use another parameter path

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| The same [Hopf framework](https://doi.org/10.1007/b98848) applies to different original parameter directions, but each moving equilibrium branch requires a separate calculation. | Report Theorem 3.5(ii) fixes $`(r,\alpha,m,\beta,e,d)=(8/3,2,6,1,1,1)`$ and varies k. Stability is lost at $`k_1=2`$ and recovered at $`k_2\approx2.51408`$. |

<details>
<summary><strong>Mathematical Details: the two capacity crossings, signs and scope</strong></summary>

For this different parameter family, solve the equilibrium equation for k:

![Mathematical formula](equations/math-f400ffedb230.svg)

The trace along that branch is

![Mathematical formula](equations/math-057c2f2e437c.svg)

Its positive zeros are $`X_1=1/2`$ and $`X_2=(9+\sqrt{241})/32`$. Substitution yields

![Mathematical formula](equations/math-ae4a94ec5465.svg)

The report considers $`19/10\le k\le13/5`$. On this interval the discriminant of $`P_X`$ is $`128(8k^2-23k+2)/(9k^2)<0`$ and its leading coefficient is positive. The equilibrium is therefore unique and simple, with $`X'(k)>0`$. The factored trace makes it a source between the two crossings and a sink on the two outside portions of this interval.

The original-time test values are

![Mathematical formula](equations/math-3ad058f19372.svg)

![Mathematical formula](equations/math-a3c80d229f58.svg)

Small attracting periodic orbits therefore occur just above $`k_1`$ and just below $`k_2`$. Both critical equilibria are attracting weak foci. These two local tests do not establish that the two cycle families connect globally, or exclude distant cycles after local stability returns.

</details>

**Report correspondence and reproduction:** [report PDF](../references/report-v9/Report_Group2_v9.pdf), Theorem 3.3(v) and Theorem 3.5(i)–(ii); [TeX source](../references/report-v9/Report_Group2_v9.tex), labels `hopf:total`, `hopf:tensor`, `hopf:shared`, `hopf:kvalues`. The exact verification is [verify_hopf.py](verify_hopf.py); numerical plotting settings are in the [figure script](figures/hopf-consumption.py).
