[Back to contents](../README_EN.md) · [中文](README.md) · **English**

[Previous：Slide 06](../Detailed%20Explanation%20for%20Slide%2006/README_EN.md) · [Next：Slide 08](../Detailed%20Explanation%20for%20Slide%2008/README_EN.md)

# Slide 07 — Local Stability from the Linearisation

> What happens after a small disturbance near an equilibrium?

This page studies trajectories near one equilibrium at fixed parameters. Local stability describes the fate of nearby perturbations.

## 01 — Mathematical Questions

- Given an equilibrium, how do we tell whether small perturbations decay or grow?
- Why do the Jacobian trace and determinant classify the hyperbolic cases?
- What does the slope of the equilibrium polynomial tell us, and what still needs a separate test?

## 02 — Main Results

### Write the motion near an equilibrium

At $`E^{(j)}=(X_j,Y_j)`$, set $`u=x-X_j`$ and $`v=y-Y_j`$. The Jacobian describes the first-order change of these small disturbances:

![\begin{pmatrix}\dot u\\\dot v\end{pmatrix} =J_j\begin{pmatrix}u\\v\end{pmatrix} +O\!\left(\lVert(u,v)\rVert^2\right).](equations/math-37a0c7c95d5a.svg)

The real parts of the eigenvalues describe growth or decay in the corresponding directions. If both real parts are nonzero, the equilibrium is **hyperbolic**, and linearisation determines its local stability.

### Summarise the eigenvalues with two numbers

Define the trace and determinant:

![T_j=\operatorname{tr}J_j,\qquad D_j=\det J_j.](equations/math-83b4909a88a1.svg)

The eigenvalues satisfy

![\lambda^2-T_j\lambda+D_j=0.](equations/math-9a11a5e24a97.svg)

| Condition | Local type | Meaning of a small disturbance |
|:---|:---|:---|
| $`D_j\lt 0`$ | Saddle | One attracting direction and one repelling direction |
| $`D_j\gt 0,\ T_j\lt 0`$ | Sink | Sufficiently small disturbances eventually decay |
| $`D_j\gt 0,\ T_j\gt 0`$ | Source | Nearby nonstationary trajectories move away |

Attraction here is **local**. It does not assert convergence from every initial state, and it is different from permanence in Slide 03.

### The cubic already gives part of the answer

Recall the equilibrium polynomial $`P(X)=m(X-s)-Xf(X)`$, where $`s=d\beta/(em)`$. For this model,

![\boxed{D_j=d\left(1-\frac{s}{X_j}\right)P'(X_j).}](equations/math-d5bf61d10889.svg)

Since every coexistence root satisfies $`X_j\gt s`$, the prefactor is positive: **the determinant has the same sign as the slope at the root.** At three distinct roots, the slopes are positive, negative and positive from left to right.

![Root slopes and determinant signs for an actual parameter example](figures/root-slopes.svg)

**The middle coexistence equilibrium is therefore always a saddle. The outer equilibria have positive determinants, so their traces must still be checked.** This is the graph of a polynomial, rather than a time trajectory or a parameter bifurcation diagram. The parameters and numerical values are given in 7.4.

If $`D_j=0`$, or $`D_j\gt 0`$ and $`T_j=0`$, continue to the [nonlinear analysis in Slide 08](../Detailed%20Explanation%20for%20Slide%2008/README_EN.md).

## 03 — Literature & Mathematical Analysis

Each step pairs the work we reviewed with its application to our equations. The calculation beneath that step includes the intermediate reasoning and all assumptions. General references provide methods; the model-specific conclusions are established by the calculations and the linked group report.

### 7.1 · Apply linearisation to this model

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [A. Megretski (2003), *Local Behavior at Equilibria*, MIT Lecture 8](https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/resources/lec8_6243_2003/)<br><br>Lecture 8, Theorem 8.1: near a smooth equilibrium, the Jacobian controls first-order perturbations and the remainder is of higher order. | Differentiate F and G, then use both coexistence conditions to obtain the model-specific J, T and D. |

<details>
<summary><strong>Mathematical Details: 7.1 · All four Jacobian entries and their simplification at coexistence</strong></summary>

#### Start with the original system

We keep the original state variables and time throughout, without nondimensionalisation. Write

![\begin{aligned} F(x,y)&=xf(x)-\frac{mxy}{\beta+y},\\ G(x,y)&=y\left(\frac{emx}{\beta+y}-d\right),\\ f(x)&=r(1-x/k)(1+\alpha x). \end{aligned}](equations/math-f3b2c181cd88.svg)

All parameters are positive, and the report assumes the weak Allee condition $`\alpha k\gt 1`$. The Jacobian differentiates the vector field with respect to the state variables:

![J(x,y)= \begin{pmatrix} F_x&F_y\\G_x&G_y \end{pmatrix}.](equations/math-92f5e4cd6623.svg)

The product and quotient rules give

![\begin{aligned} F_x&=f(x)+xf'(x)-\frac{my}{\beta+y},\\ F_y&=-\frac{m\beta x}{(\beta+y)^2},\\ G_x&=\frac{em y}{\beta+y},\\ G_y&=\frac{em\beta x}{(\beta+y)^2}-d. \end{aligned}](equations/math-64e6633cd165.svg)

For example, $`\partial_y[y/(\beta+y)]=\beta/(\beta+y)^2`$, which explains the factor $`\beta`$ in $`F_y`$.

#### Use both equilibrium conditions

At $`E^{(j)}=(X_j,Y_j)`$ with $`X_j,Y_j\gt 0`$,

![\frac{emX_j}{\beta+Y_j}=d, \qquad f(X_j)=\frac{mY_j}{\beta+Y_j}.](equations/math-b0a4a963d4ed.svg)

Setting $`s=d\beta/(em)`$ gives

![\frac{\beta}{\beta+Y_j}=\frac{s}{X_j}, \qquad \frac{Y_j}{\beta+Y_j}=1-\frac{s}{X_j}.](equations/math-a5bfb2718496.svg)

Simplify each entry separately:

- In $`F_x`$, the equilibrium growth term cancels the predation term, leaving $`X_jf'(X_j)`$.
- $`F_y=-m\beta X_j/(emX_j/d)^2=-ds/(eX_j)`$.
- $`G_x=em(1-s/X_j)`$.
- $`G_y=d\beta/(\beta+Y_j)-d=-d(1-s/X_j)`$.

Consequently,

![\boxed{ J_j= \begin{pmatrix} X_jf'(X_j)&-\dfrac{ds}{eX_j}\\\[6pt\] em\left(1-\dfrac{s}{X_j}\right)&-d\left(1-\dfrac{s}{X_j}\right) \end{pmatrix}.}](equations/math-43d7ab3d2d20.svg)

The upper-left entry describes the local feedback in the prey direction. The lower-right entry is negative. The off-diagonal entries are negative and positive, reflecting the negative effect of more predators on prey and the positive effect of more prey on predators. Stability depends on the full matrix, rather than any single entry.

#### An explicit trace formula

Adding the diagonal entries gives

![T_j=X_jf'(X_j)-d\left(1-\frac{s}{X_j}\right).](equations/math-16a276a87c9c.svg)

Since

![f'(x)=r\left(\alpha-\frac1k-\frac{2\alpha x}{k}\right),](equations/math-d5a4f1f9dab0.svg)

we can also write

![\begin{aligned} T_j={}&rX_j\left(\alpha-\frac1k-\frac{2\alpha X_j}{k}\right)\\ &-d\left(1-\frac{d\beta}{emX_j}\right). \end{aligned}](equations/math-33b03970d95d.svg)

</details>

### 7.2 · Connect the equilibrium polynomial to the determinant

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [Group 2, *Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf)<br><br>Theorem 3.3(i) connects the equilibrium equation with linearisation through a model-specific algebraic identity, checked by direct expansion. | Prove D=d(1−s/X)P′(X). The prefactor is positive at feasible roots, so slopes +,−,+ force the middle point to be a saddle. |

<details>
<summary><strong>Mathematical Details: 7.2 · The determinant identity, with the sign argument for every root configuration</strong></summary>

#### Step 1: expand the determinant

Temporarily write $`\theta_j=1-s/X_j\gt 0`$. From the matrix in 7.1,

![\begin{aligned} D_j &=(X_jf'(X_j))(-d\theta_j) -\left(-\frac{ds}{eX_j}\right)(em\theta_j)\\ &=-d\theta_jX_jf'(X_j)+\frac{dms}{X_j}\theta_j\\ &=d\theta_j\left(\frac{ms}{X_j}-X_jf'(X_j)\right). \end{aligned}](equations/math-a0fa7fca9800.svg)

#### Step 2: differentiate the equilibrium polynomial

The parameters are fixed when differentiating with respect to $`X`$, so $`s`$ is constant:

![P(X)=m(X-s)-Xf(X), \qquad P'(X)=m-f(X)-Xf'(X).](equations/math-213b104ce019.svg)

At a root $`X_j`$, the equation $`P(X_j)=0`$ gives

![f(X_j)=m\left(1-\frac{s}{X_j}\right).](equations/math-18ed0e67eb80.svg)

Substitution yields

![P'(X_j)=\frac{ms}{X_j}-X_jf'(X_j).](equations/math-c08d08b0ca57.svg)

This is precisely the bracket in the determinant calculation. Hence

![\boxed{D_j=d\left(1-\frac{s}{X_j}\right)P'(X_j).}](equations/math-d5bf61d10889.svg)

Here $`D_j`$ denotes the Jacobian determinant. It is different from the constant coefficient $`D`$ in Slide 05's notation $`AX^3+BX^2+CX+D`$.

#### Step 3: prove the positive–negative–positive slope pattern

Let $`X_1\lt X_2\lt X_3`$, with leading coefficient $`A=r\alpha/k\gt 0`$. Then

![P(X)=A(X-X_1)(X-X_2)(X-X_3).](equations/math-c1af49cb3e32.svg)

At each root, only the differentiated factor associated with that root contributes:

![\begin{aligned} P'(X_1)&=A(X_1-X_2)(X_1-X_3)>0,\\ P'(X_2)&=A(X_2-X_1)(X_2-X_3)<0,\\ P'(X_3)&=A(X_3-X_1)(X_3-X_2)>0. \end{aligned}](equations/math-5264cd32cf81.svg)

Thus $`D_2\lt 0`$. Its two eigenvalues are real and have opposite signs, making the middle point a saddle. The inequalities $`D_1,D_3\gt 0`$ exclude saddles at the outer points, but still allow sinks, sources or a zero-trace critical case.

#### The other root configurations

**A sole simple feasible root.** Slide 05 gives $`P(s)\lt 0\lt P(k)`$. With just one root in this interval, the curve must cross from negative to positive. Simplicity excludes zero derivative, so $`P'(X_j)\gt 0`$ and $`D_j\gt 0`$.

**A double root and a simple companion.** If

![P(X)=A(X-z)^2(X-w),\qquad z\ne w,](equations/math-e558eb150238.svg)

then

![P'(w)=A(w-z)^2>0.](equations/math-4fd2b0b72519.svg)

The simple equilibrium therefore has positive determinant. At the double root, $`P'(z)=0`$ and the determinant is zero.

**A triple root.** The factorisation $`P(X)=A(X-z)^3`$ also gives $`P'(z)=0`$. Multiplicity identifies the need for Slide 08; $`D=0`$ alone does not determine attraction or repulsion.

</details>

### 7.3 · Classify the hyperbolic cases with trace and determinant

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [G. Teschl (2012), *Ordinary Differential Equations and Dynamical Systems*](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf)<br><br>Sections 9.1–9.3 cover the spectrum, stable and unstable directions, and local structure near hyperbolic equilibria. | Use λ²−Tλ+D=0 to distinguish saddle, sink and source, then T²−4D for nodes versus foci. Zero-real-part cases are handled in P8. |

<details>
<summary><strong>Mathematical Details: 7.3 · Trace, determinant, eigenvalues, nodes and foci: the complete classification</strong></summary>

#### Why do trace and determinant suffice?

Write

![J_j=\begin{pmatrix}a&b\\c&d_0\end{pmatrix}.](equations/math-7da419c0b720.svg)

Here $`d_0`$ is a matrix entry, not the mortality parameter. Then

![\begin{aligned} \det(\lambda I-J_j) &=(\lambda-a)(\lambda-d_0)-bc\\ &=\lambda^2-(a+d_0)\lambda+(ad_0-bc)\\ &=\lambda^2-T_j\lambda+D_j. \end{aligned}](equations/math-f9eca28365b9.svg)

It follows that

![\lambda_j^{\pm} =\frac{T_j\pm\sqrt{T_j^2-4D_j}}{2}, \qquad \lambda_j^++\lambda_j^-=T_j, \qquad \lambda_j^+\lambda_j^-=D_j.](equations/math-3a2b02a235a6.svg)

- **$`D_j\lt 0`$.** The roots are real and have opposite signs. Equivalently, $`T_j^2-4D_j\gt T_j^2`$, so one root is positive and one is negative. The equilibrium is a saddle.
- **$`D_j\gt 0`$, $`T_j\lt 0`$.** If the eigenvalues are real, they have the same sign and a negative sum, so both are negative. If they are a complex conjugate pair, their common real part is $`T_j/2\lt 0`$. The equilibrium is a locally asymptotically stable sink.
- **$`D_j\gt 0`$, $`T_j\gt 0`$.** The same argument gives positive real parts, so the equilibrium is a source.

#### Node or focus?

First check $`D_j\gt 0`$ and $`T_j\ne0`$. Define the characteristic discriminant

![Q_j=T_j^2-4D_j.](equations/math-9f2c12eba1ba.svg)

This quantity is different from the cubic discriminant $`\Delta_P`$ in Slide 05.

| $`Q_j`$ | Eigenvalues | Local type |
|:---|:---|:---|
| $`Q_j\gt 0`$ | Distinct real eigenvalues of the same sign | Node |
| $`Q_j\lt 0`$ | A complex conjugate pair with nonzero real part | Focus |
| $`Q_j=0`$ | A repeated real eigenvalue $`T_j/2\ne0`$ | Repeated-eigenvalue node |

For this model, $`J_{12}=-ds/(eX_j)\ne0`$. At $`Q_j=0`$, the matrix cannot equal the scalar matrix $`(T_j/2)I`$, so there is only one independent eigendirection. The linear solution contains terms such as $`t e^{(T_j/2)t}`$, but the sign of the exponential rate still determines decay or growth.

**A repeated eigenvalue does not imply a nonhyperbolic equilibrium.** Linearisation still determines stability when the common real part is nonzero. The issue in Slide 08 is a zero real part.

#### What does linearisation guarantee?

Writing $`\xi=(u,v)^{\mathsf T}`$, the original system near the equilibrium is

![\dot\xi=J_j\xi+R(\xi),\qquad R(\xi)=O(\lVert\xi\rVert^2).](equations/math-eef99437deba.svg)

If all eigenvalues have negative real parts, sufficiently small nonlinear terms preserve local asymptotic stability. A positive real part implies instability. For the hyperbolic cases on this page, these results give the sink, source and saddle classification.

This remains a local conclusion. A saddle has attracting directions, but every sufficiently small neighbourhood also contains trajectories that leave it; the equilibrium is therefore unstable.

</details>

### 7.4 · Check the classification in an original-parameter example

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [Group 2, *Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf)<br><br>The Section 4.2.1 family lets root counting and stability use the same model. Here we take a parameter cut between its two folds. | At m=73/6 compute all three roots and their T and D. The low outer point repels and the high outer point attracts: being outer alone does not imply stability. |

<details>
<summary><strong>Mathematical Details: 7.4 · A reproducible three-equilibrium example: the outer points need not both be stable</strong></summary>

Use the parameter family from Slide 06 and choose $`m=73/6`$ between its two folds:

![(r,k,\alpha,\beta,e,d) =\left(\frac{17}{3},\frac{17}{3},1,\frac83,1,1\right), \qquad m=\frac{73}{6}.](equations/math-682c4eca17af.svg)

Then

![s=\frac{16}{73},\qquad P(X)=X^3-\frac{14}{3}X^2+\frac{13}{2}X-\frac83,](equations/math-d3c7bbd8af37.svg)

![Y=\frac{73}{6}X-\frac83, \qquad f'(X)=\frac{14}{3}-2X.](equations/math-a220df09de00.svg)

Find the three real roots, substitute each into $`Y`$, $`T`$ and $`D`$, and compute the eigenvalues. The table displays rounded results; the calculation uses the unrounded roots.

| Equilibrium | $`X_j`$ | $`Y_j`$ | $`P'(X_j)`$ |
|:---|---:|---:|---:|
| $`E^{(1)}`$ | 0.745653 | 6.405440 | 1.208569 |
| $`E^{(2)}`$ | 1.443494 | 14.895848 | −0.721586 |
| $`E^{(3)}`$ | 2.477520 | 27.476490 | 1.790795 |

Here $`E^{(j)}`$ indexes the coexistence roots in increasing order, separately from the boundary-equilibrium names in Slide 03.

| Equilibrium | $`T_j`$ | $`D_j`$ | Classification |
|:---|---:|---:|:---|
| $`E^{(1)}`$ | 1.661658 | 0.853321 | Repelling focus |
| $`E^{(2)}`$ | 1.720794 | −0.612022 | Saddle |
| $`E^{(3)}`$ | −1.625983 | 1.632369 | Attracting focus |

The corresponding eigenvalues are

![\begin{aligned} E^{(1)}:&\quad 0.830829\pm0.403787\,i,\\ E^{(2)}:&\quad 2.023283,\;-0.302489,\\ E^{(3)}:&\quad -0.812991\pm0.985603\,i. \end{aligned}](equations/math-8b7ea7a9911e.svg)

Both outer roots have positive slopes, yet the low-density equilibrium repels while the high-density equilibrium attracts. Their traces distinguish these outcomes. There are not two stable equilibria in this example: three equilibria alone do not guarantee bistability.

**Reproduce the figure and values.** Use either standalone script: [root-slopes.py](figures/root-slopes.py) or [root-slopes-zh.py](figures/root-slopes-zh.py). Install `numpy`, `matplotlib` and a Chinese font such as Noto Sans CJK, then run:

```bash
python root-slopes.py
```

The script prints the numerical values and generates `root-slopes.svg` and `root-slopes-zh.svg`. Running the Chinese companion script generates the same pair. The curve comes directly from the stated polynomial, and each short tangent uses its actual derivative. The script also checks that the determinant computed from the matrix agrees with the root-slope identity.

</details>

### 7.5 · State the scope of the criterion

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [A. Megretski (2003), *Local Behavior at Equilibria*, MIT Lecture 8](https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/resources/lec8_6243_2003/)<br><br>Theorem 8.1 also identifies the limit of first-order tests: zero real parts without a positive real part require further analysis. | Explain why X≥xp forces a negative trace, distinguish local attraction, global convergence and permanence, and identify the two critical cases passed to P8. |

<details>
<summary><strong>Mathematical Details: 7.5 · Interpreting the trace, the boundary with Slide 08, and useful Q&amp;A distinctions</strong></summary>

#### When is the trace automatically negative?

First restrict attention to $`D_j\gt 0`$. The trace is

![T_j=X_jf'(X_j)-d\frac{X_j-s}{X_j}.](equations/math-2398b19d605c.svg)

The second term is strictly negative. The per capita prey-growth function $`f`$ reaches its maximum at

![x_p=\frac{k-1/\alpha}{2}.](equations/math-5dc680d328e1.svg)

If $`X_j\ge x_p`$, then $`f'(X_j)\le0`$, so $`T_j\lt 0`$ and the equilibrium is a hyperbolic sink. If $`s\lt X_j\lt x_p`$, positive prey feedback competes with the negative predator diagonal term:

![\begin{aligned} T_j<0 &\iff d>\frac{X_j^2f'(X_j)}{X_j-s},\\ T_j>0 &\iff d<\frac{X_j^2f'(X_j)}{X_j-s}. \end{aligned}](equations/math-adfd1c5716a7.svg)

Equality gives zero trace. This is a **pointwise test at a specified equilibrium and parameter vector**. When $`d`$ varies, both $`X_j`$ and $`s`$ generally vary as well; the right-hand side is not a constant threshold independent of $`d`$.

#### Which cases belong to Slide 08?

**A repeated root has zero determinant.** If $`P'(z)=0`$, then

![D=0,\qquad \lambda_1=0,\quad\lambda_2=T.](equations/math-3751ebc64b9b.svg)

The linear term does not resolve attraction or repulsion in the zero-eigenvalue direction. If $`T\gt 0`$, the positive eigenvalue already establishes instability, although nonlinear terms are still needed to describe the critical direction. If $`T\le0`$, these eigenvalues alone do not complete the stability classification either.

**Positive determinant and zero trace give purely imaginary eigenvalues.** If $`D\gt 0,T=0`$, then

![\lambda_{1,2}=\pm i\sqrt D.](equations/math-c6b3c7c5aa6f.svg)

The linear system has critical oscillatory behaviour, but the nonlinear system may attract or repel nearby trajectories. Slide 08 examines the first nonzero nonlinear coefficient in the amplitude equation. Purely imaginary eigenvalues alone also do not establish a Hopf bifurcation; parameter-crossing conditions belong to the subsequent bifurcation analysis.

#### Four useful distinctions for Q&amp;A

- **Existence and stability are separate questions.** Slide 05 finds roots; Slide 07 studies disturbances near them.
- **A positive cubic slope guarantees a positive determinant.** It does not replace the trace test.
- **A sink gives local attraction; permanence gives long-term separation from the extinction boundary.** Permanence does not require convergence to one equilibrium.
- **Repeated nonzero real eigenvalues can still be hyperbolic.** Nonhyperbolicity concerns a zero real part, rather than equality of the eigenvalues.

</details>

### Sources and connections

This page corresponds to Slide 07 of `MATH3082_Group_Presentation_v4.pdf` and **Theorem 3.3(i)** of [Report_Group2_v9.pdf](../references/report-v9/Report_Group2_v9.pdf), with equations **(3.13)** (trace, determinant and eigenvalues), **(3.26)** (the coexistence Jacobian) and **(3.27)** (the trace in original parameters). These numbers have been checked against v9; earlier report versions may use different numbers. The figure uses the parameter family from report §4.2.1 and includes independent reproduction code on this page.

[Slide 06: creation and loss of equilibria through folds](../Detailed%20Explanation%20for%20Slide%2006/README_EN.md) · [Slide 08: nonlinear analysis in zero-real-part directions](../Detailed%20Explanation%20for%20Slide%2008/README_EN.md) · [Contents](../README.md)

**Equation source:** [complete LaTeX](equations/source.json) · [SVG renderer](../scripts/render_equations.mjs). The vector formulas remain readable inside expanded notes.

**Report source:** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [Source materials and reproduction](../references/README.md)
