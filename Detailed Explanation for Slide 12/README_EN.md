[Back to index](../README_EN.md) · [中文](README.md) · **English**

[Previous: Slide 11](../Detailed%20Explanation%20for%20Slide%2011/README_EN.md) · [Next: Slide 13](../Detailed%20Explanation%20for%20Slide%2013/README_EN.md)

# Slide 12 — One coexistence equilibrium attracts every positive initial state

> Global Stability of a Single Coexistence Equilibrium

## 01 — Mathematical Questions

- Local stability says that sufficiently nearby states return. What makes **every positive initial state** approach the same coexistence equilibrium?
- How can sustained cyclic motion be excluded?
- What do U1 and U2 test, and why does either one suffice?

## 02 — Main Results

A **trajectory** is the population state evolving in time. An **equilibrium** is a state where both population derivatives vanish. A **periodic orbit** is a closed trajectory repeated indefinitely. Permanence on P3 keeps populations away from extinction; this page additionally forces convergence to one particular state.

All parameters are positive. Retain the weak Allee assumption $`\alpha k>1`$ and set

![Mathematical formula](equations/math-7dede7a3b5be.svg)

Here $`s`$ is the prey break-even density for a rare predator, and $`x_p`$ is where prey **per-capita growth** reaches its maximum. These are two alternative sufficient tests:

| Test | Parameter condition | Main method | Conclusion |
| --- | --- | --- | --- |
| **U1** | $`s\ge x_p=(k-1/\alpha)/2`$ | A Dulac multiplier excludes closed orbits | A unique coexistence equilibrium attracts all positive initial states |
| **U2** | $`s\ge (k-1/\alpha)(1-r/m)`$ | A weighted logarithmic Lyapunov function decreases strictly | A unique coexistence equilibrium attracts all positive initial states |

Under the stated assumptions, **either U1 or U2** gives

![Mathematical formula](equations/math-95ecd27be893.svg)

“Global” is relative to the positive quadrant $`\Omega=(0,\infty)^2`$. For example, a solution with $`y_0=0`$ stays predator-free and cannot approach coexistence.

![Three positive initial states converge to one equilibrium while their Lyapunov values decrease](figures/global-convergence-en.svg)

**Reading the figure:** the left axes are population densities; open circles are initial states and the star is the common equilibrium. The right horizontal axis is original time; its vertical axis is the function $`V`$ constructed under U2 below. The parameters are $`(r,k,\alpha,m,\beta,e,d)=(1,1,4,1,1,2,1)`$, satisfying both U1 and U2. The numerical plot illustrates three solutions; the proof below supplies the statement about every positive initial state.

## 03 — Literature & Mathematical Analysis

### 12.1 From persistence to one long-term outcome

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| **G. Teschl (2012), *Ordinary Differential Equations and Dynamical Systems***, [author's text](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf). The Poincaré–Bendixson theory in §7.3 relates compact planar limit sets to equilibria and periodic orbits. | Use the boundedness and permanence established on P3. Then obtain a unique attracting equilibrium, exclude positive periodic orbits, and complete the global convergence argument. |

<details>
<summary><strong>Mathematical Details: assumptions and the final global convergence argument</strong></summary>

The original system is

![Mathematical formula](equations/math-22cf12f0d3ca.svg)

Positive solutions remain positive, exist globally, and are ultimately bounded. The condition $`s<k`$ is equivalent to $`emk>d\beta`$, so the [permanence proof on P3](../Detailed%20Explanation%20for%20Slide%2003/README_EN.md) also supplies uniform positive lower bounds. Every positive trajectory therefore has a nonempty compact $`\omega`$-limit set wholly inside the positive quadrant. Its $`\omega`$-limit set consists of all states approached along sequences of times tending to infinity.

Suppose that the coexistence equilibrium $`E_2`$ is unique and locally asymptotically stable, and no positive periodic orbit exists. For any positive initial state:

1. If the limit set contains $`E_2`$, the trajectory enters an attracting neighbourhood of $`E_2`$ and converges to it.
2. If the limit set does not contain $`E_2`$, it contains no equilibrium at all. Poincaré–Bendixson then makes this compact limit set a periodic orbit, contradicting its exclusion.

Thus every positive solution converges to $`E_2`$. Its local stability supplies the stability part of global asymptotic stability in the positive quadrant.

“Unique equilibrium” and “no periodic orbit” are separate facts. A unique locally stable equilibrium alone does not exclude distant periodic orbits. Excluding periodic orbits alone does not exclude several attracting equilibria.

</details>

### 12.2 U1: exclude sustained oscillations using weighted divergence

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| **Teschl (2012)**, [§7.3, Problem 7.12: Dulac's criterion](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=238). A positive smooth multiplier with strictly one-signed weighted divergence in a simply connected region excludes closed orbits through Green's theorem. | Choose $`B=x^{-1}(y/\beta)^{\kappa-1}`$ with $`\kappa=2(r\alpha/k)s^2/d`$. The upper bound for weighted divergence becomes $`(r\alpha/k)(L-2s)`$. Under U1 this bound is nonpositive while the actual divergence is strictly negative. |

<details>
<summary><strong>Mathematical Details: uniqueness, the Dulac calculation, and convergence under U1</strong></summary>

**Step 1: establish a unique coexistence sink.**

A coexistence equilibrium satisfies

![Mathematical formula](equations/math-cc283f909763.svg)

On $`(s,k)`$, define

![Mathematical formula](equations/math-832bcce80288.svg)

Under U1, $`s\ge x_p`$, so $`f'(x)\le0`$ throughout this interval. Consequently,

![Mathematical formula](equations/math-033e6a281769.svg)

Continuity and strict decrease give exactly one zero $`X`$. As $`P(x)=-xh(x)`$, at this root

![Mathematical formula](equations/math-18d6dc8faddb.svg)

The unique coexistence equilibrium is therefore a hyperbolic sink.

**Step 2: compute the weighted divergence.**

Write

![Mathematical formula](equations/math-e111eb58036c.svg)

These are auxiliary coefficients and a multiplier; model variables and time are unchanged. For every $`\kappa>0`$, $`B`$ is positive and smooth in the positive quadrant. Differentiation yields

![Mathematical formula](equations/math-1fcf4c31cc8f.svg)

Since $`y>0`$,

![Mathematical formula](equations/math-bbeb1e5d3996.svg)

The arithmetic–geometric mean inequality gives

![Mathematical formula](equations/math-5504a4a9c3a2.svg)

After division by the positive factor $`q`$, the divergence is strictly below

![Mathematical formula](equations/math-c1ba7e4eefe9.svg)

Dividing by a positive factor is only a sign comparison, not a change of time. Using $`em/\beta=d/s`$, choose the minimising value

![Mathematical formula](equations/math-2b395c03b1b2.svg)

The resulting bound is

![Mathematical formula](equations/math-fe9a70883518.svg)

The actual weighted divergence is strictly negative everywhere. **Equality in U1 is included:** the earlier inequality involving $`y>0`$ remains strict.

**Step 3: why does negative divergence exclude a closed orbit?**

Suppose a positive periodic orbit encloses a region $`A`$. The positive quadrant is convex, so the enclosed region remains inside it and $`B`$ has no singularity there. The vector field is tangent to the orbit, as is its positive multiple. Hence its outward flux is zero, whereas Green's theorem gives

![Mathematical formula](equations/math-4b144a32ce02.svg)

a contradiction. No positive periodic orbit exists. Combine this with the unique sink from Step 1 and the compact-limit-set argument in 12.1 to obtain convergence from every positive initial state.

</details>

### 12.3 U2: choose weights that cancel the mixed terms

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| **R. S. Cantrell & C. Cosner (2001), *On the Dynamics of Predator–Prey Models with the Beddington–DeAngelis Functional Response***, [DOI](https://doi.org/10.1006/jmaa.2000.7343) · [author's text](https://www.math.miami.edu/~rsc/docs/2001dynamics.pdf). Lemma 3.3 and (3.8)–(3.10), pp. 212–214, use weighted logarithmic functions to cancel mixed terms. | Follow the sequence “choose weights, cancel mixed terms, check the remaining signs”. Weak Allee growth requires a new calculation: U2 first produces a feasible root $`X\ge L`$, which makes the derivative below strictly negative away from the equilibrium throughout the positive quadrant. |

<details>
<summary><strong>Mathematical Details: the full strictly decreasing Lyapunov function under U2</strong></summary>

**Step 1: U2 supplies a coexistence root with $`X\ge L`$.**

If $`s\ge L`$, every feasible root satisfies $`X>s\ge L`$. If $`s<L`$, use $`f(L)=r`$ to obtain

![Mathematical formula](equations/math-4dc2f0cfc288.svg)

The intermediate value theorem gives $`X\in[L,k)`$. It is feasible because $`L>s`$. Set $`Y=emX/d-\beta>0`$. Uniqueness has not been assumed at this step.

**Step 2: construct a function with its only minimum at this equilibrium.**

Define

![Mathematical formula](equations/math-ee098b2c4829.svg)

As $`H_v=1-v_*/v`$ and $`H_{vv}=v_*/v^2>0`$, its unique minimum is zero at $`v=v_*`$. Also, $`H\to\infty`$ as $`v\to0^+`$ or $`v\to\infty`$.

Choose the positive weight

![Mathematical formula](equations/math-5ae040e4d086.svg)

Then $`V\ge0`$, with equality only at $`(X,Y)`$. Each finite sublevel $`\{V\le V_0\}`$ is bounded and stays a positive distance from both coordinate axes.

**Step 3: why this particular weight?**

The equilibrium identities allow the difference forms

![Mathematical formula](equations/math-8a300cf5bf16.svg)

Differentiating along solutions,

![Mathematical formula](equations/math-40efa3cc159f.svg)

The terms involving $`(x-X)(y-Y)`$ sum to

![Mathematical formula](equations/math-4b7f33cb1f25.svg)

precisely because $`c=e(\beta+Y)/\beta`$. Thus

![Mathematical formula](equations/math-14e8f67369a7.svg)

**Step 4: why does weak Allee growth require $`X\ge L`$ here?**

Since $`f(x)=r+bx-ax^2`$ with $`b=aL`$,

![Mathematical formula](equations/math-83d435307baf.svg)

The full derivative becomes

![Mathematical formula](equations/math-1028d5ff1156.svg)

In the positive quadrant, $`X\ge L`$ ensures $`x+X-L\ge x>0`$. Every other coefficient is strictly positive. Therefore

![Mathematical formula](equations/math-d28489fc6311.svg)

**Equality in U2 is also covered.** Even if $`X=L`$, the factor in question remains $`x>0`$.

**Step 5: uniqueness and global asymptotic stability.**

A second positive equilibrium would be a constant solution and would have $`\dot V=0`$, contradicting the unique zero above. Thus coexistence is unique. The sublevel through any positive initial state is compact and forward invariant. The strict Lyapunov criterion, or LaSalle's invariance principle, forces convergence to the only zero-derivative point. Positive definiteness of $`V`$ near that point also supplies stability, giving global asymptotic stability.

The paper supplies the weighted-cancellation method. Our growth law, weight, parameter condition and derivative have all been substituted and verified here for this model.

</details>

### 12.4 Reading “two sufficient conditions” and “nine tests”

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| The Cantrell–Cosner Lyapunov approach and Teschl's planar-system theory provide distinct sufficient proof routes, cited at the relevant steps above. | [Report v9, Theorem 3.3(iii) and Table 7](../references/report-v9/Report_Group2_v9.pdf) give nine tests. This page fully develops U1 and U2, the tests shown on the slide. The other seven conditions and proofs remain accessible in the report. |

<details>
<summary><strong>Mathematical Details: comparing conditions, scope, and reproducible files</strong></summary>

Because $`L>0`$, U1 has lower bound $`L/2`$, while U2 has lower bound $`L(1-r/m)`$.

- If $`m<2r`$, U2 has the lower bound and covers more values of $`s`$.
- If $`m>2r`$, U1 has the lower bound.
- If $`m=2r`$, the bounds coincide.
- If $`m\le r`$, the U2 lower bound is nonpositive, so U2 automatically holds whenever $`0<s<k`$.

Failure of both tests means that these two arguments do not decide the outcome; it does not establish oscillations or instability. Among the report's nine tests, U1–U4 and U7 include a uniqueness conclusion. U5, U6, U8 and U9 require a separate check of a unique simple feasible root, together with each row's other conditions. P13 uses the cycle-exclusion part of U9 with several equilibria; it does not infer global stability of one equilibrium from that part alone.

The [symbolic verification](verify_global_tests.py) checks the U1 divergence, U2 mixed-term cancellation and full derivative, and U9 divergence exactly. The [bilingual plotting script](figures/global-convergence.py) integrates in original time and checks the three endpoint errors and decrease of $`V`$. The [example parameters and equilibrium values](figures/global-convergence-values.json) are included for reproduction.

</details>
