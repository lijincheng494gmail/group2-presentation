[Back to contents](../README_EN.md) · [中文](README.md) · **English**

[Previous：Slide 03](../Detailed%20Explanation%20for%20Slide%2003/README_EN.md) · [Next：Slide 05](../Detailed%20Explanation%20for%20Slide%2005/README_EN.md)

# Slide 04 — Transcritical Bifurcation at the Invasion Threshold

> A transcritical bifurcation at the invasion threshold

Fix the other six original parameters and vary consumption m to study the intersection of the prey-only and secondary equilibrium branches near the invasion threshold.

## 01 — Mathematical Questions

- Where is the invasion threshold when consumption m varies?
- How do the equilibrium branches intersect, and which side has positive predator density?
- Why does the intersection exchange stability and give a transcritical bifurcation?

## 02 — Main Results

![Transcritical bifurcation: prey-only and coexistence branches exchange stability](figures/transcritical-branches.svg)

*Figure 4.1: Equilibria computed from the original model with the parameter family in report v9, Section 4.1.1. The horizontal axis is the parameter $`m`$ and the vertical axis is the equilibrium predator density $`Y`$, not time. Solid segments are sinks and dashed segments are saddles. The shaded part $`Y\lt 0`$ is an infeasible mathematical continuation.*

### Invasion Threshold

The prey-only equilibrium is $`E_1=(k,0)`$. The rare-predator invasion growth rate near that state is

![\lambda_{\mathrm{inv}}(m)=\frac{emk}{\beta}-d.](equations/math-2f06b2064c60.svg)

Setting $`\lambda_{\mathrm{inv}}(m_c)=0`$ gives

![\boxed{m_c=\frac{d\beta}{ek}=2.}](equations/math-e792e2a943f1.svg)

Equivalently,

![\lambda_{\mathrm{inv}}(m)=\frac{ek}{\beta}(m-m_c).](equations/math-5b35347d9498.svg)

Since $`ek/\beta\gt 0`$, the invasion growth rate is negative for $`m\lt m_c`$ and positive for $`m\gt m_c`$. This is also an eigenvalue of the Jacobian at $`E_1`$, explaining why the prey-only equilibrium loses local stability.

### Equilibrium Branches

**Prey-only branch:** $`E_1=(k,0)`$ exists for every $`m\gt 0`$ and has $`Y=0`$.

**Other equilibrium branch:** Solving $`\dot x=\dot y=0`$, the nonzero-predator equilibrium condition gives

![\frac{emX}{\beta+Y}=d \quad\Longrightarrow\quad Y=\frac{emX}{d}-\beta.](equations/math-1925c8248c2e.svg)

Substituting into the prey equilibrium equation yields

![\boxed{ P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0, \qquad Y=\frac{emX}{d}-\beta. }](equations/math-2e5af849ec2e.svg)

Because $`f(k)=0`$, at $`m=m_c`$:

![P(k;m_c)=m_ck-\frac{d\beta}{e}=0, \qquad Y(m_c)=0.](equations/math-31d2444ae6d6.svg)

Hence the branches meet at $`(X,Y)=(k,0)`$. Implicit differentiation further shows $`X'(m_c)\lt 0`$ and $`Y'(m_c)\gt 0`$, so the other branch crosses from $`Y\lt 0`$ to $`Y\gt 0`$ as $`m`$ increases through the threshold.

### Exchange of Stability

At the prey-only equilibrium, the eigenvalues are

![\lambda_1=-r(1+\alpha k)<0, \qquad \lambda_2=\frac{ek}{\beta}(m-m_c).](equations/math-b1ca07cfc3c9.svg)

On the other equilibrium branch, equilibrium identities simplify the Jacobian trace and determinant to

![\boxed{ T=Xf'(X)-\frac{dY}{\beta+Y}, \qquad D=\frac{dY}{\beta+Y}P_X(X;m). }](equations/math-97df748e11ee.svg)

Near the threshold, $`T\lt 0`$, $`P_X\gt 0`$ and $`\beta+Y\gt 0`$, so $`D`$ has the same sign as $`Y`$. The two-dimensional trace–determinant test gives:

| Equilibrium branch | $`m\lt m_c`$ | $`m\gt m_c`$ |
|:---|:---:|:---:|
| Prey-only | **Sink** | Saddle |
| Other branch | Saddle ($`Y\lt 0`$) | **Sink** ($`Y\gt 0`$) |

**Conclusion:** the two local branches intersect at $`m=m_c`$ and exchange stability. This is a **transcritical bifurcation**. The stability classifications apply near the threshold; the equilibrium at $`m=m_c`$ itself is nonhyperbolic.

## 03 — Literature & Mathematical Analysis

Each step pairs the work we reviewed with its application to our equations. The calculation beneath that step includes the intermediate reasoning and all assumptions. General references provide methods; the model-specific conclusions are established by the calculations and the linked group report.

### 4.1 · Locate the critical parameter

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [M. Haque (2011), *A detailed study of the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2011.07.003)<br><br>Section 3.2.2 connects boundary invasion with transcritical bifurcation. Locate the eigenvalue crossing before examining branches and nonlinear terms. | Evaluate J at E₁ and solve λinv=0 for mc=dβ/(ek). The derivative ek/β>0 gives a transverse eigenvalue crossing. |

<details>
<summary><strong>Mathematical Details: 4.1 Invasion threshold, Jacobian and transversality</strong></summary>

The original model is

![\dot x=xf(x)-\frac{mxy}{\beta+y}, \qquad \dot y=y\left(\frac{emx}{\beta+y}-d\right), \qquad f(x)=r(1-x/k)(1+\alpha x).](equations/math-902ebebfc2ad.svg)

With $`m`$ as bifurcation parameter, we fix $`r,k,\alpha,\beta,e,d`$. The predation flux is $`P_{\mathrm{pred}}=mxy/(\beta+y)`$, and for fixed $`x,y\gt 0`$,

![\frac{\partial P_{\mathrm{pred}}}{\partial m}=\frac{xy}{\beta+y}>0.](equations/math-1aa1d18d946a.svg)

The Jacobian at a general state is

![J(x,y)=\begin{pmatrix} f(x)+xf'(x)-\dfrac{my}{\beta+y}&-\dfrac{m\beta x}{(\beta+y)^2}\\\[7pt\] \dfrac{emy}{\beta+y}&\dfrac{em\beta x}{(\beta+y)^2}-d \end{pmatrix}.](equations/math-9ce18d60565b.svg)

At $`E_1=(k,0)`$, use $`f(k)=0`$ and $`f'(k)=-r(1+\alpha k)/k`$:

![J(E_1)=\begin{pmatrix} -r(1+\alpha k)&-mk/\beta\\ 0&emk/\beta-d \end{pmatrix}.](equations/math-7a828ba78fbb.svg)

It is upper triangular, so its diagonal entries are the eigenvalues:

![\lambda_1=-r(1+\alpha k)<0, \qquad \lambda_2=\frac{ek}{\beta}(m-m_c).](equations/math-5609cef339e3.svg)

At $`m_c`$, $`\lambda_2=0`$, and

![\boxed{\left.\frac{d\lambda_2}{dm}\right|_{m=m_c}=\frac{ek}{\beta}>0.}](equations/math-02cd021e547b.svg)

This is a nonzero-slope eigenvalue crossing (transversality). The crossing alone does not identify the bifurcation type: we must also analyze the second branch and the nonlinear terms.

</details>

### 4.2 · Find the crossing branch

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [G. Teschl (2012), *Ordinary Differential Equations and Dynamical Systems*](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf)<br><br>Section 6.5 discusses parameter-dependent equilibria and the implicit-function principle; the derivative with respect to the solved variable must be nonzero. | Eliminate using P(X;m)=0. At (k,mc), PX=mc+r(1+αk)>0; implicit differentiation gives X′<0 and Y′>0, determining the feasible side. |

<details>
<summary><strong>Mathematical Details: 4.2 Equilibrium elimination, implicit function theorem and branch direction</strong></summary>

Use $`(X,Y)`$ for equilibrium coordinates, reserving $`(x(t),y(t))`$ for trajectories. For the algebraic branch with nonzero predator coordinate, $`\dot y=0`$ gives

![\frac{emX}{\beta+Y}=d \quad\Longrightarrow\quad Y=\frac{emX}{d}-\beta.](equations/math-1925c8248c2e.svg)

Thus $`\beta+Y=emX/d`$, and

![\frac{mXY}{\beta+Y}=\frac{dY}{e}.](equations/math-2c9d34186c98.svg)

Substitute in $`\dot x=0`$:

![Xf(X)-\frac{dY}{e}=0 \quad\Longleftrightarrow\quad P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0.](equations/math-d14676ab1917.svg)

Expanding $`f(X)`$ gives the cubic

![P(X;m)=\frac{r\alpha}{k}X^3 -r\left(\alpha-\frac1k\right)X^2 +(m-r)X-\frac{d\beta}{e}.](equations/math-d21802b6de80.svg)

This is the equilibrium polynomial discussed further on Slide 05. Here we consider only the local branch near $`(k,0)`$.

At the intersection, $`P(k;m_c)=0`$ and

![P_X=m-f(X)-Xf'(X),](equations/math-cfec16af325c.svg)

![\boxed{P_X(k;m_c)=m_c+r(1+\alpha k)>0.}](equations/math-6e86975ae190.svg)

By the implicit function theorem, there is a unique smooth local branch $`X=X(m)`$. Differentiate $`P(X(m);m)=0`$:

![P_X X'(m)+P_m=0,\qquad P_m=X,](equations/math-98a31b78b581.svg)

![\boxed{X'(m_c)=-\frac{k}{m_c+r(1+\alpha k)}<0.}](equations/math-4a56616b1455.svg)

For $`Y(m)=emX(m)/d-\beta`$,

![Y'(m)=\frac ed\left\[X(m)+mX'(m)\right\],](equations/math-22a49f7ea4e2.svg)

![\boxed{ Y'(m_c)=\frac{ekr(1+\alpha k)} {d\[m_c+r(1+\alpha k)\]}>0. }](equations/math-3097681837f9.svg)

Taylor's theorem gives $`Y(m)=Y'(m_c)(m-m_c)+O((m-m_c)^2)`$. Therefore the other branch has $`Y\lt 0`$ for $`m\lt m_c`$ and $`Y\gt 0`$ for $`m\gt m_c`$, sufficiently close to the threshold.

Negative predator density is an algebraic continuation outside the ecologically feasible state space. Since $`\beta+Y=\beta\gt 0`$ at the intersection, this local continuation does not encounter the denominator singularity.

</details>

### 4.3 · Verify the exchange of stability

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [A. Megretski (2003), *Local Behavior at Equilibria*, MIT Lecture 8](https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/resources/lec8_6243_2003/)<br><br>Theorem 8.1 relates negative-real-part spectra to local exponential stability and a positive real part to instability. Check both branches. | The predator eigenvalue of E₁ changes sign. On the other branch, T<0 and PX>0 nearby, so the sign of D follows Y, giving the sink/saddle exchange. |

<details>
<summary><strong>Mathematical Details: 4.3 Coexistence Jacobian, trace–determinant test and stability exchange</strong></summary>

Along the nonzero-predator equilibrium branch $`(X,Y)`$,

![\frac{emX}{\beta+Y}=d, \qquad f(X)=\frac{mY}{\beta+Y}.](equations/math-70ec9444ded0.svg)

These equilibrium identities simplify the general Jacobian:

![\boxed{ J(E_c)=\begin{pmatrix} Xf'(X)&-\dfrac{d\beta}{e(\beta+Y)}\\\[8pt\] \dfrac{dY}{X}&-\dfrac{dY}{\beta+Y} \end{pmatrix}. }](equations/math-efed82ecfa60.svg)

Its trace is

![T=\operatorname{tr}J=Xf'(X)-\frac{dY}{\beta+Y}.](equations/math-f85f2d6b71bc.svg)

As $`(X,Y)\to(k,0)`$,

![T\to kf'(k)=-r(1+\alpha k)<0,](equations/math-a416fb068ecd.svg)

so the trace remains negative near the threshold. The determinant is

![\begin{aligned} D&=\det J\\ &=-\frac{dXYf'(X)}{\beta+Y} +\frac{d^2\beta Y}{eX(\beta+Y)}\\ &=\frac{dY}{\beta+Y}\left\[\frac{d\beta}{eX}-Xf'(X)\right\]. \end{aligned}](equations/math-27b46dc0e576.svg)

The equilibrium identity $`f(X)=m-d\beta/(eX)`$ gives

![P_X=m-f(X)-Xf'(X) =\frac{d\beta}{eX}-Xf'(X).](equations/math-7e889a7f2f4b.svg)

Therefore

![\boxed{D=\frac{dY}{\beta+Y}P_X(X;m).}](equations/math-9a08b772a85b.svg)

With $`P_X\gt 0`$ and $`\beta+Y\gt 0`$ near the threshold, $`\mathrm{sgn}D=\mathrm{sgn}Y`$. In two dimensions the characteristic equation is

![\lambda^2-T\lambda+D=0.](equations/math-4b9d91a4ff7d.svg)

- For $`D\lt 0`$, the two real eigenvalues have opposite signs: saddle.
- For $`T\lt 0`$ and $`D\gt 0`$, both eigenvalues have negative real parts: sink.

Hence the nonzero-predator branch changes from a saddle to a sink while the prey-only branch changes from a sink to a saddle.

</details>

### 4.4 · Check the nonlinear terms on a centre manifold

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [A. Megretski (2003), *Local Behavior at Equilibria*, MIT Lecture 8](https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/resources/lec8_6243_2003/)<br><br>Theorem 8.3 reduces the critical dynamics to a centre manifold when the transverse direction is strictly contracting. | Translate u=x−k, v=y, μ=m−mc. In original time, compute v̇=bμv−cv²+higher terms with b,c>0; b/c agrees with the implicit branch slope. |

<details>
<summary><strong>Mathematical Details: 4.4 Diagram reading and center-manifold normal form</strong></summary>

**Reading the diagram.** The horizontal axis is the parameter $`m`$ and the vertical axis is the equilibrium predator coordinate $`Y`$, **not** the time-dependent trajectory $`y(t)`$. The horizontal branch $`Y=0`$ is $`E_1`$; the other branch has local slope $`Y'(m_c)\gt 0`$. Solid segments are sinks, dashed segments are saddles, and $`Y\lt 0`$ is an ecologically infeasible mathematical continuation. The slide's $`m=1.9`$ and $`m=2.1`$ lie on opposite sides of the threshold. The fixed parameters are given below and the curve is computed from the equilibrium polynomial.

**Exact parameters for Figure 4.1.** The report fixes

![(r,k,\alpha,\beta,e,d) =\left(2,3,\frac23,5,\frac53,2\right).](equations/math-f89b92eba821.svg)

Hence $`m_c=2`$ and $`a=r(1+\alpha k)=6`$. The polynomial is

![P(X;m)=\frac49X^3-\frac23X^2+(m-2)X-6.](equations/math-de5c765319b1.svg)

For each $`m`$ near $`2`$, select the root close to $`X=3`$ and recover $`Y=5mX/6-5`$. The computed slope agrees with $`X'(2)=-3/8`$ and $`Y'(2)=15/8`$.

**Why nonlinear analysis is useful.** At $`m=m_c`$, the prey-only Jacobian has eigenvalues $`-a`$ and $`0`$, where

![a=r(1+\alpha k)>0.](equations/math-b6ef6648d53d.svg)

The zero eigenvalue makes linearisation inconclusive in one direction. Introduce only shifted local coordinates,

![u=x-k,\qquad v=y,\qquad \mu=m-m_c.](equations/math-5974f8df1208.svg)

This is a coordinate translation, **not nondimensionalisation**. No time or population variable is rescaled.

At $`\mu=0`$, the zero-eigenvalue direction satisfies

![-au-\frac{m_ck}{\beta}v=0, \qquad u=-\frac{m_ck}{a\beta}v.](equations/math-1fb9e273d6c5.svg)

The local center manifold is tangent to this line. Substitute its leading-order relation into the Taylor expansion of the predator equation:

![\begin{aligned} \dot v &=\frac{ek}{\beta}\mu v +\frac{em_c}{\beta}uv -\frac d\beta v^2 +\text{higher-order terms}\\ &=b\mu v-cv^2+\text{higher-order terms}, \end{aligned}](equations/math-4a24a079c984.svg)

where

![\boxed{ b=\frac{ek}{\beta}>0, \qquad c=\frac d\beta\left(1+\frac{m_c}{a}\right)>0. }](equations/math-4397f1136118.svg)

The leading-order equation $`\dot v=v(b\mu-cv)`$ has two equilibrium branches:

![v_1=0, \qquad v_2=\frac bc\mu.](equations/math-a6d20b864f73.svg)

The one-dimensional derivatives of its right-hand side at these branches are $`b\mu`$ and $`-b\mu`$, so their stability changes in opposite directions as $`\mu`$ crosses zero. The transverse eigenvalue remains negative, consistent with the two-dimensional sink/saddle classification.

Also,

![\frac bc =\frac{ekr(1+\alpha k)}{d\[m_c+r(1+\alpha k)\]} =Y'(m_c).](equations/math-cc5d97d1adf6.svg)

Thus the center-manifold leading-order result agrees with the branch slope obtained independently through implicit differentiation in Section 4.2.

At $`\mu=0`$ and sufficiently small $`v\gt 0`$, the leading nonlinear term is $`-cv^2\lt 0`$. A zero linear eigenvalue **does not mean predator density stays constant**, in agreement with the extinction result at equality on Slide 03.

</details>

---

**Source correspondence:** [*Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf), Theorem 3.2(iii), its centre-manifold proof, and Section 4.1.1 (Figure 1). The graph uses the original model parameters. [Reproduce Figure 4.1](figures/transcritical-branches.py) with Python, NumPy and Matplotlib; the script writes an SVG beside itself.

---

[Previous：Slide 03](../Detailed%20Explanation%20for%20Slide%2003/README_EN.md) · [Next：Slide 05](../Detailed%20Explanation%20for%20Slide%2005/README_EN.md)

**Equation source:** [complete LaTeX](equations/source.json) · [SVG renderer](../scripts/render_equations.mjs). The vector formulas remain readable inside expanded notes.

**Report source:** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [Source materials and reproduction](../references/README.md)
