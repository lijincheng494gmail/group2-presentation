[Back to contents](../README_EN.md) · [中文](README.md) · **English**

[Previous：Slide 05](../Detailed%20Explanation%20for%20Slide%2005/README_EN.md) · [Next：Slide 07](../Detailed%20Explanation%20for%20Slide%2007/README_EN.md)

# Slide 06 — Fold Bifurcations: How Equilibria Appear and Disappear

> Fold Bifurcations

Follow equilibria along one parameter family to explain how two contacts change the number of coexistence states.

## 01 — Mathematical Questions

- Why does the coexistence count change as 1 → 3 → 1 when consumption m varies?
- How are the two folds calculated, and which branches meet?
- Which additional conditions turn an algebraic double root into an ordinary saddle-node of the two-dimensional system?

## 02 — Main Results

### Read the graph: one vertical line fixes one parameter value

The horizontal axis is the **parameter $`m`$**; the vertical axis is the **equilibrium prey density $`X`$**. Each distinct intersection with a vertical line gives one coexistence equilibrium. Its predator coordinate follows from $`Y=mX-8/3`$.

![Two folds and the number of coexistence equilibria at fixed parameter values](figures/fold-branches.svg)

*Figure 6.1: Exact equilibrium branches for the original parameter family used in the slide. Colours identify low, middle and high branches; they do not classify stability. This is an equilibrium-branch diagram, not a time trajectory.*

### Why do the folds occur at these two locations?

The fixed parameters are

![(r,k,\alpha,\beta,e,d) =\left(\frac{17}{3},\frac{17}{3},1,\frac83,1,1\right).](equations/math-8523aad4e193.svg)

Substitution into the equilibrium equation from Slide 05 gives

![P(X;m)=X^3-\frac{14}{3}X^2 +\left(m-\frac{17}{3}\right)X-\frac83.](equations/math-24025383fc64.svg)

Two roots meet when the polynomial vanishes and has zero slope at the same point:

![\boxed{P(z;m_f)=0,\qquad P_X(z;m_f)=0.}](equations/math-6f4f7a8bb888.svg)

The two feasible contacts are

![\boxed{(m_1,z_1)=(12,1),\qquad (m_2,z_2)=\left(\frac{37}{3},2\right).}](equations/math-f8f6a082aade.svg)

### What changes when we cross a fold?

| Parameter range | Distinct coexistence equilibria | Branches |
|:---|:---:|:---|
| $`8/17\lt m\lt 12`$ | 1 | High branch only |
| $`m=12`$ | 2 | Low and middle meet at a double root |
| $`12\lt m\lt 37/3`$ | 3 | Three simple roots |
| $`m=37/3`$ | 2 | Middle and high meet at a double root |
| $`m\gt 37/3`$ | 1 | Low branch only |

The count therefore changes as **$`1\to3\to1`$**. At either fold there is **one double root and one simple root**, giving two distinct equilibria. Here $`8/17`$ is the invasion threshold; there is no positive coexistence equilibrium at or below it.

Both contacts satisfy the nondegeneracy conditions for ordinary folds, checked in Section 6.4. [Slide 07](../Detailed%20Explanation%20for%20Slide%2007/README_EN.md) then asks which equilibria attract or repel nearby trajectories.

## 03 — Literature & Mathematical Analysis

Each step pairs the work we reviewed with its application to our equations. The calculation beneath that step includes the intermediate reasoning and all assumptions. General references provide methods; the model-specific conclusions are established by the calculations and the linked group report.

### 6.1 · Find branches in the original parameter family

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [M. Haque (2011), *A detailed study of the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2011.07.003)<br><br>Sections 3.1.1 and 3.2.3 connect equilibrium polynomials with local bifurcations: first find root contacts, then classify dynamics. | Use the report parameters to write m=μ(X) and factor μ′(X). Only X=1 and 2 are feasible stationary points, giving m=12 and 37/3. |

<details>
<summary><strong>Mathematical Details: 6.1 Obtain the exact branch and prove that it has only two feasible folds</strong></summary>

#### Start from the original equilibrium equations

The original system is

![\dot x=F(x,y)=xf(x)-\frac{mxy}{\beta+y},](equations/math-33ec4437b724.svg)

![\dot y=G(x,y) =y\left(\frac{emx}{\beta+y}-d\right), \qquad f(x)=r(1-x/k)(1+\alpha x).](equations/math-233545f539b1.svg)

We retain the original density, parameter and time variables. For a coexistence equilibrium $`(X,Y)`$, the predator nullcline gives

![Y=\frac{em}{d}X-\beta.](equations/math-93819f06e2d4.svg)

Substitution into the prey equation yields

![P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0.](equations/math-d6955a69177b.svg)

For the chosen parameters,

![f(X)=\left(\frac{17}{3}-X\right)(1+X) =\frac{17}{3}+\frac{14}{3}X-X^2.](equations/math-acc82b2ae370.svg)

Hence

![P(X;m)=X^3-\frac{14}{3}X^2 +\left(m-\frac{17}{3}\right)X-\frac83, \qquad Y=mX-\frac83.](equations/math-c5df965f13ad.svg)

#### Express the parameter as a function of equilibrium density

Dividing $`P=0`$ by $`X\gt 0`$ gives

![\boxed{m=\mu(X) =\frac{17}{3}+\frac{14}{3}X-X^2+\frac{8}{3X}.}](equations/math-01f0b6e0e6fb.svg)

We can therefore plot the branch exactly as $`(\mu(X),X)`$. This representation includes the vertical tangent at a fold without forcing $`X`$ to be a single-valued function of $`m`$.

Along the branch,

![Y=\mu(X)X-\frac83=Xf(X).](equations/math-a16671550070.svg)

Thus $`0\lt X\lt k=17/3`$ gives $`Y\gt 0`$, so this entire branch segment is feasible. Its invasion endpoint is

![\mu(k)=\frac{8}{3k}=\frac8{17}=m_c.](equations/math-beae9683108c.svg)

#### Solve the fold conditions

Differentiate the identity $`P(X;\mu(X))=0`$:

![P_X+P_m\mu'(X)=0.](equations/math-2a7c75b1541f.svg)

Since $`P_m=X\gt 0`$, the condition $`P_X=0`$ is equivalent to $`\mu'(X)=0`$. Note that $`s=8/(3m)`$ changes with $`m`$; differentiating $`P=mX-8/3-Xf(X)`$ makes clear that $`P_m=X`$, not $`X-s`$.

Now

![\begin{aligned} \mu'(X) &=\frac{14}{3}-2X-\frac{8}{3X^2}\\ &=-\frac{2(X-1)(X-2)(3X+2)}{3X^2}. \end{aligned}](equations/math-c814f7a2f041.svg)

The algebraic solution $`X=-2/3`$ is infeasible. The only positive solutions are

![z_1=1,\qquad z_2=2.](equations/math-9f47b59669ba.svg)

Substitution gives

![\mu(1)=12,\qquad \mu(2)=\frac{37}{3}.](equations/math-bb9ebf00c5e3.svg)

Also,

![\mu''(X)=-2+\frac{16}{3X^3}, \qquad \mu''(1)=\frac{10}{3}>0, \quad \mu''(2)=-\frac43<0.](equations/math-f656bb1da683.svg)

Thus $`X=1`$ is a strict local minimum of $`\mu`$, and $`X=2`$ is a strict local maximum. With coordinates ordered as $`(m,X)`$, these become the two turning points in Figure 6.1.

#### Monotonicity gives the complete count

- On $`0\lt X\lt 1`$, $`\mu'\lt 0`$: the parameter decreases from $`+\infty`$ to $`12`$.
- On $`1\lt X\lt 2`$, $`\mu'\gt 0`$: the parameter increases from $`12`$ to $`37/3`$.
- On $`2\lt X\lt 17/3`$, $`\mu'\lt 0`$: the parameter decreases from $`37/3`$ to $`8/17`$.

Each interval is strictly monotone, so a fixed value of $`m`$ gives at most one solution in each. This proves all five counts in the main table and excludes additional feasible roots. On the $`(m,X)`$ diagram, fixing $`m`$ is exactly the vertical-line intersection test.

</details>

### 6.2 · Identify the colliding roots

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [NIST DLMF, §1.11: *Zeros of Polynomials*](https://dlmf.nist.gov/1.11)<br><br>Section 1.11 provides factorization, multiplicity and discriminant checks. A double root is still one position. | Factor P exactly at each critical m, compute nearby feasible roots, and separate the colliding pair from the surviving simple branch. |

<details>
<summary><strong>Mathematical Details: 6.2 Exact factorizations, multiplicities and numerical checks</strong></summary>

#### Lower fold: the low and middle branches meet

At $`m=12`$,

![\boxed{P(X;12)=(X-1)^2\left(X-\frac83\right).}](equations/math-9049e45f2263.svg)

The two distinct prey coordinates are $`X=1`$ and $`X=8/3`$, giving

![E_{\mathrm{double}}=\left(1,\frac{28}{3}\right), \qquad E_{\mathrm{simple}}=\left(\frac83,\frac{88}{3}\right).](equations/math-17bbbc5214ae.svg)

The repeated root at $`X=1`$ is one location shared by two branches. Algebraic multiplicity two does not mean two distinct equilibria occupy that location.

#### Upper fold: the middle and high branches meet

At $`m=37/3`$,

![\boxed{P\left(X;\frac{37}{3}\right) =(X-2)^2\left(X-\frac23\right).}](equations/math-fed4981fb106.svg)

The equilibria are

![E_{\mathrm{double}}=(2,22), \qquad E_{\mathrm{simple}}=\left(\frac23,\frac{50}{9}\right).](equations/math-de85b8e59082.svg)

All these points satisfy $`s\lt X\lt k`$ and $`Y\gt 0`$. Specifically, $`s=2/9`$ at the lower fold and $`s=8/37`$ at the upper fold.

#### Check against the discriminant from Slide 05

Substituting the cubic coefficients and factoring gives

![\boxed{\Delta_P =-\frac4{27}(m-12)(3m-37)(9m+17).}](equations/math-827f9daac794.svg)

For $`m\gt 0`$, the last factor is positive. Therefore:

- For $`m\lt 12`$ or $`m\gt 37/3`$, $`\Delta_P\lt 0`$ and there is one simple real root.
- For $`12\lt m\lt 37/3`$, $`\Delta_P\gt 0`$ and there are three distinct real roots.
- At the two endpoints, $`\Delta_P=0`$. The exact factorizations above identify a double root and a simple root, not a triple root.

Coexistence also requires $`m\gt m_c=8/17`$. For $`0\lt m\lt m_c`$, the cubic still has a positive real root, but it fails the coexistence condition $`X\lt k`$.

#### Direct numerical root calculation

These values check the algebra; the count has already been proved by monotonicity and the discriminant.

| $`m`$ | Distinct feasible prey coordinates $`X`$ |
|:---|:---|
| $`11.95`$ | $`2.7128984154`$ |
| $`73/6`$ | $`0.7456525678,\ 1.4434943590,\ 2.4775197399`$ |
| $`12.4`$ | $`0.6433623360`$ |

The predator coordinate is always $`Y=mX-8/3`$. The vertical sample lines in Figure 6.1 use $`m=11.92,\ 73/6,\ 12.42`$ to display the same one–three–one count.

</details>

### 6.3 · Calculate the direction and rate of splitting

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [Kuznetsov (1998), Chapter 3: *One-Parameter Bifurcations of Equilibria*](https://doi.org/10.1007/978-0-387-22710-8_3)<br><br>The local fold analysis retains a first-order parameter term and a quadratic state term. Nonzero coefficients give square-root branch splitting. | Taylor-expand P(z+u,mf+ν). Substitute Pm and PXX at both contacts to obtain the side of existence and the leading square-root term of X−z. |

<details>
<summary><strong>Mathematical Details: 6.3 Why do the roots separate with a square-root law?</strong></summary>

Near a fold $`(z,m_f)`$, write

![u=X-z,\qquad \nu=m-m_f.](equations/math-6f853169c424.svg)

Here $`u`$ is the equilibrium-density displacement and $`\nu`$ is the parameter displacement. Because $`P=P_X=0`$, the Taylor expansion starts with

![P(z+u;m_f+\nu) =P_m\nu+\frac12P_{XX}u^2 +O(|u\nu|+|u|^3).](equations/math-bcebc2f218b3.svg)

For this polynomial, which is linear in $`m`$ and cubic in $`X`$, the expansion is exactly

![\boxed{P(z+u;m_f+\nu) =z\nu+\nu u+\frac12P_{XX}u^2+u^3.}](equations/math-6a04a4fd972e.svg)

On the side where two nearby roots exist, the leading balance is

![u^2\sim-\frac{2P_m\nu}{P_{XX}}.](equations/math-830390c8a33e.svg)

Consequently,

![\boxed{X_\pm =z\pm\sqrt{-\frac{2P_m(m-m_f)}{P_{XX}}} +O(|m-m_f|).}](equations/math-5e69f1e95028.svg)

The expression under the square root decides the side of existence. To justify the remainder, set $`\nu=\pm\varepsilon^2`$ on the selected parameter side and $`u=\varepsilon v`$, then divide the equilibrium equation by $`\varepsilon^2`$. At $`\varepsilon=0`$, the quadratic equation for $`v`$ has two nonzero simple roots. The implicit function theorem continues each as $`v(\varepsilon)`$, giving the stated error order.

#### Lower fold

At $`(m_f,z)=(12,1)`$,

![P_m=1,\qquad P_{XX}=-\frac{10}{3}.](equations/math-0d21d49d41d2.svg)

The pair exists on the $`m\gt 12`$ side:

![\boxed{X_\pm=1\pm\sqrt{\frac35(m-12)}+O(m-12).}](equations/math-fe6d1e3b65bc.svg)

This explains why increasing $`m`$ creates the low and middle branches at the first contact.

#### Upper fold

At $`(m_f,z)=(37/3,2)`$,

![P_m=2,\qquad P_{XX}=\frac83.](equations/math-8fd7258b1462.svg)

The pair exists on the $`m\lt 37/3`$ side:

![\boxed{X_\pm=2\pm \sqrt{\frac32\left(\frac{37}{3}-m\right)} +O\left(\frac{37}{3}-m\right).}](equations/math-010cf9bc6adb.svg)

As $`m`$ increases, the middle and high branches collide and this pair of real roots disappears.

#### Why does the remaining simple root persist?

Let $`X_o`$ be the other root at contact. The factorization gives

![P(X;m_f)=(X-z)^2(X-X_o), \qquad P_X(X_o;m_f)=(X_o-z)^2>0.](equations/math-43ef73dddb7d.svg)

The implicit function theorem therefore continues this simple root smoothly through the parameter value, with feasibility preserved. An ordinary fold changes the number of distinct equilibria locally by **two**.

</details>

### 6.4 · From algebraic contact to an ordinary planar fold

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [Kuznetsov (1998), Chapter 5: *Bifurcations of Equilibria and Periodic Orbits in n-Dimensional Dynamical Systems*](https://doi.org/10.1007/978-0-387-22710-8_5)<br><br>Centre-manifold and normal-form methods separate the zero-eigenvalue direction from the nonzero transverse direction; test the quadratic and parameter coefficients. | Check P=P_X=0, PXX≠0, Pm≠0 and T≠0. With w=F as a local coordinate, derive the original-time centre equation. Here each fold joins a saddle and a source node. |

<details>
<summary><strong>Mathematical Details: 6.4 From a double root to an ordinary saddle-node: nondegeneracy and original-time normal form</strong></summary>

#### Why is a double-root test not sufficient on its own?

The equations $`P=P_X=0`$ locate an algebraic contact. To classify it as an ordinary saddle-node, or fold, of the original two-dimensional system, also check

![\boxed{P_{XX}\ne0,\qquad P_m\ne0,\qquad T\ne0.}](equations/math-c6a598c9870b.svg)

The first condition excludes a triple root, the second ensures that changing $`m`$ crosses the contact, and the third ensures that the eigenvalue other than zero is nonzero.

At a coexistence equilibrium, Slide 07 derives

![T=Xf'(X)-d(1-s/X), \qquad D=d(1-s/X)P_X.](equations/math-b32577316519.svg)

Thus a repeated root has $`D=0`$ and eigenvalues $`0,T`$. For our two contacts:

| Quantity | $`(m_f,z)=(12,1)`$ | $`(m_f,z)=(37/3,2)`$ |
|:---|:---:|:---:|
| $`P_m`$ | $`1`$ | $`2`$ |
| $`P_{XX}`$ | $`-10/3`$ | $`8/3`$ |
| $`T`$ | $`17/9`$ | $`49/111`$ |

All three quantities are nonzero at each contact. Both are therefore ordinary folds.

#### Choose local coordinates for the original system

Set $`u=x-z`$, $`w=F(x,y;m)`$ and $`\nu=m-m_f`$. Since

![F_y=-\frac{m\beta x}{(\beta+y)^2}<0](equations/math-08f6dc4b6c90.svg)

at coexistence, $`(u,w)`$ is a valid local coordinate system. In the original time,

![\dot u=w,\qquad \dot w=F_xF+F_yG=\Phi(u,w;\nu).](equations/math-f9783f5b4dce.svg)

On $`w=0`$, we have $`y=Y_F(x)=\beta f(x)/(m-f(x))`$. Substitution into $`G`$ gives

![G(x,Y_F)=\frac{eY_F}{\beta}P(x;m).](equations/math-0c95d9582c0d.svg)

Hence

![\Phi(u,0;\nu)=-q(x;m)P(x;m), \qquad q(x;m)=\frac{emxY_F(x)}{(\beta+Y_F(x))^2}>0.](equations/math-2aae4e4a59bc.svg)

At contact, put $`\theta=1-s/z\gt 0`$. Then $`q(z;m_f)=d\theta`$. A smooth change of state coordinates preserves the trace of the linearisation at equilibrium, so $`\Phi_w=T`$. The local expansion is

![\dot w=-d\theta\left(P_m\nu+\frac12P_{XX}u^2\right) +Tw+\text{higher-order terms}.](equations/math-36e09304594a.svg)

#### Retain the leading terms on the centre manifold

Adjoin $`\dot\nu=0`$ and write the local centre manifold as $`w=h(u,\nu)`$. Invariance requires

![h_u h=\Phi(u,h;\nu).](equations/math-fe3e7e6ff7da.svg)

Match the standalone $`\nu`$ term and the $`u^2`$ term. The left-hand side has no contribution at either of these orders, so

![Th=d\theta\left(P_m\nu+\frac12P_{XX}u^2\right) +\text{higher-order terms}.](equations/math-0567f6e999f5.svg)

We obtain the report's normal form in the **original time**:

![\boxed{\dot u=\frac{d(1-s/z)}{T} \left(P_m\nu+\frac12P_{XX}u^2\right) +O(\nu^2+|u\nu|+|u|^3).}](equations/math-78682e068065.svg)

This formula requires $`T\ne0`$. The case $`T=0`$ needs a separate degenerate analysis, as discussed in Slide 08.

For our examples it becomes

![\begin{aligned} (m_f,z)&=(12,1),\\ \dot u&=\frac7{17}\nu-\frac{35}{51}u^2 +O(\nu^2+|u\nu|+|u|^3), \end{aligned}](equations/math-7c006c39d2b6.svg)

![\begin{aligned} (m_f,z)&=\left(\frac{37}{3},2\right),\\ \dot u&=\frac{198}{49}\nu+\frac{132}{49}u^2 +O(\nu^2+|u\nu|+|u|^3). \end{aligned}](equations/math-a5a61feb42b8.svg)

Each equation has a nonzero parameter term and a nonzero quadratic term, describing the appearance or disappearance of an equilibrium pair.

#### Are the colliding equilibria stable in this example?

Both contacts have $`T\gt 0`$, so each already has a positive eigenvalue and is unstable. The nearby pair consists of a **saddle and a repelling node**. We therefore do not colour all outer branches as stable; away from contact, the trace must be checked separately.

In the general case $`T\lt 0`$, the nearby nonsaddle is an attracting node. The contact itself is still unstable because its quadratic centre term repels on one side.

</details>

### 6.5 · Reproduce the figure and separate adjacent questions

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [Group 2, *Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf)<br><br>Section 4.2.1, Figure 5 visualizes this parameter family. The model and exact fold calculations provide the mathematical basis; the plot shows the geometry. | The companion Python files draw the full folded branch from m=μ(X). Colours distinguish density branches; T and D determine stability separately. |

<details>
<summary><strong>Mathematical Details: 6.5 Q&amp;A: links to neighbouring slides and figure reproduction</strong></summary>

**What distinguishes Slides 05 and 06?**

Slide 05 fixes the parameters and counts feasible roots. Slide 06 varies $`m`$ continuously and explains why the count changes. The discriminant vanishes at each fold, and the root contacts connect the algebraic cases into an equilibrium-branch diagram.

**How does a fold differ from the transcritical bifurcation in Slide 04?**

Here a fold has two feasible equilibria on one side of a parameter value and neither of that pair on the other side. In Slide 04, the prey-only branch persists; another branch crosses it and exchanges local stability. Feasibility then also depends on the sign of predator density.

**Does a double root mean two equilibria?**

No. A double root has algebraic multiplicity two but occupies one location. The additional simple root makes two distinct coexistence equilibria at either fold in this example.

**If only one equilibrium remains, must trajectories converge to it?**

Existence and uniqueness are algebraic statements. Attraction is a dynamical statement and needs the stability analysis in Slide 07. Global convergence needs further conditions.

**How can Figure 6.1 be reproduced?**

Each SVG has a Python source file with the same stem. The scripts require NumPy and Matplotlib; the Chinese version additionally needs a CJK font such as Noto Sans CJK. The branch is computed directly from $`m=\mu(X)`$, and its residual in the original equilibrium polynomial is checked.

- [English figure script](figures/fold-branches.py)
- [中文绘图脚本](figures/fold-branches-zh.py)

From this page's directory, run:

```bash
python3 figures/fold-branches.py
python3 figures/fold-branches-zh.py
```

Each script writes its SVG beside itself. Text glyphs are stored as SVG paths so missing browser fonts do not change the label spacing.

</details>

### Report References

This page follows [**Report_Group2_v9.pdf**](../references/report-v9/Report_Group2_v9.pdf), with substitutions and intermediate calculations expanded here:

- **Theorem 3.3(iv)**: ordinary saddle-node bifurcations; conditions **(3.15)** and the square-root formula **(3.16)**.
- **Proof of Theorem 3.3(iv), equation (3.30)**: the local centre-manifold equation in original time.
- **§4.2.1, “The lower and upper saddle-node folds”, Figure 5**: the parameter family and the two contacts used here.

[← Slide 05: Coexistence Equilibria](../Detailed%20Explanation%20for%20Slide%2005/README_EN.md) · [Slide 07: Local Stability →](../Detailed%20Explanation%20for%20Slide%2007/README_EN.md)

**Equation source:** [complete LaTeX](equations/source.json) · [SVG renderer](../scripts/render_equations.mjs). The vector formulas remain readable inside expanded notes.

**Report source:** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [Source materials and reproduction](../references/README.md)
