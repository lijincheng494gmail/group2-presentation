[Back to contents](../README_EN.md) · [中文](README.md) · **English**

[Previous：Slide 04](../Detailed%20Explanation%20for%20Slide%2004/README_EN.md) · [Next：Slide 06](../Detailed%20Explanation%20for%20Slide%2006/README_EN.md)

# Slide 05 — How Many Coexistence Equilibria Are There?

> Coexistence equilibria and the cubic discriminant

At a fixed parameter set, count the ecologically feasible coexistence states. The count on this page refers to distinct equilibrium positions.

## 01 — Mathematical Questions

- How do two equilibrium equations reduce to one cubic?
- Which algebraic roots represent positive population densities?
- When are there one, two or three distinct coexistence equilibria, and how are repeated roots counted?

## 02 — Main Results

### Nullcline Elimination and Feasibility

The original system is

![\dot x=xf(x)-\frac{mxy}{\beta+y},\qquad \dot y=y\left(\frac{emx}{\beta+y}-d\right), \qquad f(x)=r(1-x/k)(1+\alpha x).](equations/math-20baf9e73839.svg)

Use $`(X,Y)`$ for equilibrium coordinates and consider $`X,Y\gt 0`$. From $`\dot y=0`$,

![\frac{emX}{\beta+Y}=d \quad\Longrightarrow\quad \boxed{Y=\frac{em}{d}X-\beta}.](equations/math-9648d637afb1.svg)

Substitution into $`\dot x=0`$ gives

![\boxed{ P(X)=m(X-s)-Xf(X)=0,\qquad s=\frac{d\beta}{em}. }](equations/math-d64439ff7dec.svg)

A feasible coexistence root must satisfy

![\boxed{s<X<k.}](equations/math-79e00f067308.svg)

Indeed, $`Y\gt 0`$ is equivalent to $`X\gt s`$, while at coexistence $`f(X)=m(1-s/X)\gt 0`$, so the prey growth law requires $`X\lt k`$.

For $`emk\gt d\beta`$ (equivalently $`s\lt k`$),

![P(s)=-sf(s)<0,\qquad P(k)=m(k-s)>0.](equations/math-261e6cc2730b.svg)

The intermediate value theorem guarantees a root in $`(s,k)`$. Moreover, $`P(X)\lt 0`$ for $`0\lt X\le s`$ and $`P(X)\gt 0`$ for $`X\ge k`$, so **every positive root is in $`(s,k)`$**. Each distinct positive root determines exactly one feasible coexistence equilibrium:

![\boxed{E^{(j)}=(X_j,Y_j),\qquad Y_j=\frac{emX_j}{d}-\beta>0.}](equations/math-e18702fc2ecb.svg)

If $`emk\le d\beta`$, then $`s\ge k`$, the feasible interval is empty, and there are no positive coexistence equilibria.

### Cubic Polynomial and Discriminant

Expanding the prey growth law yields the equilibrium cubic

![\boxed{P(X)=AX^3+BX^2+CX+D=0,}](equations/math-356cd9880610.svg)

with

![A=\frac{r\alpha}{k}>0,\quad B=-r\left(\alpha-\frac1k\right)<0,\quad C=m-r,\quad D=-\frac{d\beta}{e}<0.](equations/math-68720640621d.svg)

The weak Allee assumption $`\alpha k\gt 1`$ ensures $`B\lt 0`$.

The cubic discriminant is

![\boxed{\Delta_P=B^2C^2-4AC^3-4B^3D-27A^2D^2+18ABCD.}](equations/math-bc8247ce9c7e.svg)

It classifies the **real-root and multiplicity structure**:

| $`\Delta_P`$ | Real-root configuration of the cubic |
|:---:|:---|
| $`\lt 0`$ | One simple real root and one nonreal conjugate pair |
| $`\gt 0`$ | Three distinct real roots |
| $`=0`$ | A repeated root; distinguish double and triple cases |

Three real roots do **not automatically mean three feasible coexistence equilibria**. We must exclude negative roots and check $`s\lt X\lt k`$. The detailed Descartes' rule and $`P(-X)`$ argument appear below.

### Number and Multiplicity of Feasible Roots

Under $`emk\gt d\beta`$, $`\alpha k\gt 1`$, and strictly positive model parameters, the full Slide 05 classification is:

| Distinct coexistence equilibria | Feasible root configuration | Conditions |
|:---:|:---|:---|
| **1** | One simple root | $`m\le r`$ or $`\Delta_P\lt 0`$ |
| **3** | Three simple roots | $`m\gt r,\ \Delta_P\gt 0`$ |
| **2** | One double and one simple root | $`m\gt r,\ \Delta_P=0,\ P''(z)\ne0`$ |
| **1** | One triple root | $`m\gt r,\ \Delta_P=0,\ P''(z)=0`$ |

For the last two rows, $`z`$ denotes the repeated root satisfying

![\boxed{P(z)=P'(z)=0.}](equations/math-a9d1b5710b87.svg)

When $`P''(z)\ne0`$, $`z`$ is a **double root** and a separate simple root gives two distinct equilibria. When $`P''(z)=0`$, the root is **triple** and gives only one equilibrium.

![Four cubic root configurations: one simple, three simple, double plus simple, and triple](figures/cubic-root-cases.svg)

*Figure 5.1: Examples computed using the original model parameters. The first three panels vary only $`m`$ in one parameter family; the triple-root panel uses another family from the report. Markers indicate **distinct root locations**, not stability. Full calculations are in Section 5.5.*

## 03 — Literature & Mathematical Analysis

Each step pairs the work we reviewed with its application to our equations. The calculation beneath that step includes the intermediate reasoning and all assumptions. General references provide methods; the model-specific conclusions are established by the calculations and the linked group report.

### 5.1 · Eliminate and determine feasibility

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [M. Haque (2011), *A detailed study of the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2011.07.003)<br><br>Section 3.1.1 eliminates between equilibrium equations and maps algebraic roots back to population coordinates. We use that workflow. | The predator condition gives Y=emX/d−β. The prey condition gives P(X)=0; feasible positive roots lie precisely in s<X<k. |

<details>
<summary><strong>Mathematical Details: 5.1 Nullclines, elimination, and proof of s&lt;X&lt;k</strong></summary>

#### The two nullclines

Set $`\dot y=0`$. The solution $`Y=0`$ gives the predator-free boundary; for $`Y\gt 0`$,

![\frac{emX}{\beta+Y}=d \ \Longleftrightarrow\quad Y_G(X)=\frac{emX}{d}-\beta.](equations/math-7f0e222e9bf3.svg)

This is the nonzero branch of the predator nullcline.

From $`\dot x=0`$, when $`X\gt 0`$,

![f(X)=\frac{mY}{\beta+Y} \ \Longleftrightarrow\quad \beta f(X)=\[m-f(X)\]Y.](equations/math-b2490f979584.svg)

At feasible coexistence, $`0\lt f(X)\lt m`$, giving the prey nullcline

![\boxed{Y_F(X)=\frac{\beta f(X)}{m-f(X)}}.](equations/math-8309cd68243b.svg)

Intersections with $`Y_G(X)=Y_F(X)\gt 0`$ are coexistence equilibria. Eliminate $`Y`$:

![\beta+Y=\frac{emX}{d},\qquad \frac{mXY}{\beta+Y}=\frac{dY}{e}.](equations/math-ed4b9eec69e8.svg)

The prey equilibrium equation becomes

![Xf(X)=\frac{dY}{e}=mX-\frac{d\beta}{e},](equations/math-f13275dd0df1.svg)

![\boxed{P(X)=mX-\frac{d\beta}{e}-Xf(X)=m(X-s)-Xf(X)=0}.](equations/math-c5f33665a081.svg)

#### Rigorous feasibility interval

First,

![Y=\frac{emX}{d}-\beta>0 \ \Longleftrightarrow\quad X>\frac{d\beta}{em}=s.](equations/math-2eff56c71b10.svg)

On a root,

![f(X)=m\left(1-\frac{s}{X}\right)>0.](equations/math-0358da69f7da.svg)

For $`X\gt 0`$, the sign of $`f(X)=r(1-X/k)(1+\alpha X)`$ is the sign of $`1-X/k`$. Thus $`f(X)\gt 0`$ implies $`X\lt k`$.

Every feasible root therefore satisfies $`s\lt X\lt k`$. The interval can exist only if $`s\lt k`$, equivalent to $`emk\gt d\beta`$.

Conversely, for $`s\lt k`$ we have $`f(s)\gt 0`$, so

![P(s)=-sf(s)<0,\qquad P(k)=m(k-s)>0.](equations/math-261e6cc2730b.svg)

By the intermediate value theorem, $`(s,k)`$ contains at least one root. We also rule out positive roots outside the interval:

- If $`0\lt X\le s`$, then $`m(X-s)\le0`$ and $`Xf(X)\gt 0`$, hence $`P(X)\lt 0`$.
- If $`X\ge k`$, then $`m(X-s)\gt 0`$ and $`f(X)\le0`$, hence $`P(X)\gt 0`$.

Thus every positive root lies in $`(s,k)`$ and gives a feasible equilibrium with $`Y=emX/d-\beta\gt 0`$. If $`s\ge k`$, no feasible positive root exists.

**Terminology:** $`X`$ is the prey coordinate of an equilibrium, not the time-dependent trajectory $`x(t)`$. The threshold $`s`$ is a critical prey density for rare-predator growth, not an additional equilibrium.

</details>

### 5.2 · Use coefficient signs to constrain positive roots

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [NIST DLMF, §1.11: *Zeros of Polynomials*](https://dlmf.nist.gov/1.11)<br><br>Section 1.11(ii), Descartes’ rule: the number of positive roots, with multiplicity, is constrained by coefficient sign changes and parity. | Expand the coefficients. For m≤r there is one positive root. For m>r, P(−u)<0 excludes negative roots, connecting real-root counts to feasibility. |

<details>
<summary><strong>Mathematical Details: 5.2 Full cubic expansion and Descartes' rule of signs</strong></summary>

The weak Allee prey growth law expands as

![f(X)=r\left(1-\frac Xk\right)(1+\alpha X) =r\left\[1+\left(\alpha-\frac1k\right)X-\frac{\alpha}{k}X^2\right\].](equations/math-2bb000e84952.svg)

Multiplying by $`X`$,

![Xf(X)=rX+r\left(\alpha-\frac1k\right)X^2-\frac{r\alpha}{k}X^3.](equations/math-f5660e4ae156.svg)

Substitute into $`P(X)=mX-d\beta/e-Xf(X)`$:

![\boxed{ P(X)=\frac{r\alpha}{k}X^3 -r\left(\alpha-\frac1k\right)X^2 +(m-r)X-\frac{d\beta}{e}. }](equations/math-2cc5c32422b8.svg)

Under $`\alpha k\gt 1`$, the coefficient signs are

![\underbrace{+}_{X^3},\quad \underbrace{-}_{X^2},\quad \underbrace{\operatorname{sgn}(m-r)}_X,\quad \underbrace{-}_{1}.](equations/math-6184d07db235.svg)

**Case 1: $`m\le r`$.** For $`m\lt r`$ the sequence is $`(+,-,-,-)`$. For $`m=r`$, removing the zero coefficient gives $`(+,-,-)`$. Both have exactly one sign change. Descartes' rule of signs therefore gives exactly **one positive root counted with multiplicity**. Section 5.1 guarantees existence of a positive root, so it is simple.

**Case 2: $`m\gt r`$.** The sequence is $`(+,-,+,-)`$, with three sign changes. The count of positive roots with multiplicity can only be 3 or 1.

Now exclude negative real roots. For $`u\ge0`$, since $`A\gt 0,B\lt 0,C\gt 0,D\lt 0`$,

![P(-u)=-Au^3+Bu^2-Cu+D<0.](equations/math-2391fd7fdc78.svg)

Thus, for $`m\gt r`$, there are no nonpositive real roots. If the cubic has three distinct real roots, all three are positive. By Section 5.1 they are all in $`(s,k)`$ and are ecologically feasible.

This is why the **condition $`m\gt r`$ matters** in the three-equilibrium row. For $`m\le r`$, even if the cubic has three real roots, only one is positive.

</details>

### 5.3 · Classify the real roots with the discriminant

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [NIST DLMF, §1.11: *Zeros of Polynomials*](https://dlmf.nist.gov/1.11)<br><br>The root-difference definition in §1.11(ii) and cubic discriminant in §1.11(iii) connect coefficients, collisions and real-root counts. | Calculate ΔP for our coefficients, interpret its positive, negative and zero cases, then combine it with the sign of m−r and the interval (s,k). |

<details>
<summary><strong>Mathematical Details: 5.3 Derivation, calculation and interpretation of the cubic discriminant</strong></summary>

For a general cubic

![P(X)=AX^3+BX^2+CX+D,\qquad A\ne0,](equations/math-d4e8d3ca606c.svg)

the discriminant is

![\boxed{\Delta_P=B^2C^2-4AC^3-4B^3D-27A^2D^2+18ABCD.}](equations/math-bc8247ce9c7e.svg)

To understand its origin, make a **purely algebraic translation**

![X=u-\frac{B}{3A}.](equations/math-58e8d59e1920.svg)

Substitution removes the quadratic term:

![u^3+pu+q=0,](equations/math-60043d8baade.svg)

where

![\boxed{ p=\frac{3AC-B^2}{3A^2},\qquad q=\frac{2B^3-9ABC+27A^2D}{27A^3}. }](equations/math-ed0232267851.svg)

Define the Cardano auxiliary quantity

![H=\left(\frac q2\right)^2+\left(\frac p3\right)^3.](equations/math-0e03eb345c50.svg)

Direct expansion gives the identity

![\boxed{\Delta_P=A^4(-4p^3-27q^2)=-108A^4H}.](equations/math-48ff21eccc52.svg)

Since $`A^4\gt 0`$, the discriminant and $`H`$ have opposite signs:

- $`H\gt 0`$ ($`\Delta_P\lt 0`$): one simple real root, two nonreal conjugate roots.
- $`H\lt 0`$ ($`\Delta_P\gt 0`$): three distinct real roots.
- $`H=0`$ ($`\Delta_P=0`$): at least one repeated root.

Equivalently, in terms of the three roots over the complex numbers, counted with multiplicity,

![\Delta_P=A^4(X_1-X_2)^2(X_1-X_3)^2(X_2-X_3)^2.](equations/math-ca1f98c45379.svg)

Thus $`\Delta_P=0`$ exactly when at least two roots collide.

**Geometrical viewpoint.** The cubic derivative is

![P'(X)=3AX^2+2BX+C.](equations/math-54ccdb7ab9a5.svg)

When this quadratic has two distinct real roots, the cubic has a local maximum and minimum. Three simple real roots occur when the local maximum lies above zero and the local minimum lies below zero. At a double root the curve touches the axis at a local extremum. At a triple root it crosses the axis at a stationary inflection point.

**Notation in the group report.** Section 3.1 writes

![P(X)=\vartheta_1X^3+3\vartheta_2X^2+3\vartheta_3X+\vartheta_4,](equations/math-7deef1586852.svg)

![\vartheta_1=\frac{r\alpha}{k},\quad \vartheta_2=-\frac r3\left(\alpha-\frac1k\right),\quad \vartheta_3=\frac{m-r}{3},\quad \vartheta_4=-\frac{d\beta}{e}.](equations/math-716649b919cf.svg)

With $`A=\vartheta_1,B=3\vartheta_2,C=3\vartheta_3,D=\vartheta_4`$,

![\boxed{ \Delta_P=27\left( 3\vartheta_2^2\vartheta_3^2 -4\vartheta_1\vartheta_3^3 -4\vartheta_2^3\vartheta_4 -\vartheta_1^2\vartheta_4^2 +6\vartheta_1\vartheta_2\vartheta_3\vartheta_4 \right). }](equations/math-becedb8afc02.svg)

This is Equation (3.3) in the report. The algebraic translation used to solve the cubic does **not** nondimensionalise the differential equation: original population densities and time scales remain unchanged.

</details>

### 5.4 · Distinguish double and triple roots

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [NIST DLMF, §1.11: *Zeros of Polynomials*](https://dlmf.nist.gov/1.11)<br><br>Sections 1.11(i)–(iii) cover factors, multiplicities, derivatives and cubic formulas. An algebraic translation for solving roots does not rescale the model. | After P=P′=0, check P′′. Find the triple-root position (k−1/α)/3 and give explicit Cardano and trigonometric root formulas. |

<details>
<summary><strong>Mathematical Details: 5.4 Repeated-root tests, double/triple roots, and explicit root formulas</strong></summary>

#### Why $`P(z)=P'(z)=0`$ indicates a repeated root

For a double root $`z`$ and a distinct simple root $`w`$,

![P(X)=A(X-z)^2(X-w),\qquad z\ne w.](equations/math-fffc1c187ff8.svg)

Then $`P(z)=P'(z)=0`$, but

![P''(z)=2A(z-w)\ne0.](equations/math-1c382849ab33.svg)

For a triple root,

![P(X)=A(X-z)^3,](equations/math-c29c2d446c90.svg)

so

![P(z)=P'(z)=P''(z)=0,\qquad P'''(z)=6A\ne0.](equations/math-8b74f0fb4003.svg)

At $`\Delta_P=0`$, if $`z`$ is a repeated root,

![\boxed{ \begin{cases} P''(z)\ne0 &\Rightarrow\ \text{one double plus one simple root},\\ P''(z)=0 &\Rightarrow\ \text{one triple root}. \end{cases}}](equations/math-93c22121448c.svg)

A double root plus a simple root gives **two distinct equilibrium positions**. A triple root gives only **one**. Algebraic multiplicity is not a count of different equilibria, nor is it by itself a stability classification.

#### Triple-root location

Since $`P''(X)=6AX+2B`$, any triple root must be

![z=-\frac B{3A}=\frac{k-1/\alpha}{3}.](equations/math-f1622ec3bc55.svg)

It must also satisfy $`P(z)=P'(z)=0`$. In the report's notation, given $`\Delta_P=0`$, the additional equivalent condition for a triple root is

![\boxed{\vartheta_2^2=\vartheta_1\vartheta_3.}](equations/math-6804c44e96d3.svg)

#### Cardano and trigonometric root formulas

Use the depressed cubic $`u^3+pu+q=0`$ and $`H=(q/2)^2+(p/3)^3`$.

**One real root ($`H\gt 0`$):**

![\boxed{ X=-\frac B{3A} +\sqrt\[3\]{-\frac q2+\sqrt H} +\sqrt\[3\]{-\frac q2-\sqrt H}. }](equations/math-5925a1df606d.svg)

Take real cube roots.

**Three distinct real roots ($`H\lt 0`$):** Then $`p\lt 0`$. Define

![\theta=\frac13\arccos\left(\frac{3q}{2p}\sqrt{-\frac3p}\right).](equations/math-0e651f9007ee.svg)

The three real solutions are

![\boxed{ X_j=-\frac B{3A} +2\sqrt{-\frac p3} \cos\left(\theta-\frac{2\pi j}{3}\right), \qquad j=0,1,2. }](equations/math-82036323f63b.svg)

**Double plus simple root ($`H=0,\ p\ne0`$):**

![\boxed{ X_{\mathrm{double}}=-\frac B{3A}-\frac{3q}{2p}, \qquad X_{\mathrm{simple}}=-\frac B{3A}+\frac{3q}{p}. }](equations/math-e7a2544cbd23.svg)

**Triple root ($`H=0,\ p=q=0`$):**

![\boxed{X_{\mathrm{triple}}=-\frac B{3A}.}](equations/math-2442f47d5f3d.svg)

These are **algebraic roots**. When $`m\le r`$ and three real roots are present, only one is positive and feasible. Each feasible root must be checked against $`s\lt X\lt k`$ and converted to the predator density $`Y=emX/d-\beta`$.

</details>

### 5.5 · Check every root pattern in original parameters

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [Group 2, *Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf)<br><br>Sections 4.2.1 and 4.2.4 give reproducible original-parameter families. Check multiplicity, positivity and the recovered predator density together. | Display the exact or numerical one-root, double-plus-simple, three-simple and triple-root cases and generate the figure from the same equations. |

<details>
<summary><strong>Mathematical Details: 5.5 Worked examples in original model parameters: one, two, three and triple</strong></summary>

All examples use **original time, densities, and parameter values**. For one, two, and three distinct equilibria, use the parameter family from Section 4.2.1 of the report:

![(r,k,\alpha,\beta,e,d)= \left(\frac{17}{3},\frac{17}{3},1,\frac83,1,1\right),](equations/math-741af38bdd8f.svg)

and vary only the consumption parameter $`m`$. Then

![f(X)=\frac{17}{3}\left(1-\frac{3X}{17}\right)(1+X),](equations/math-ed47708c7b48.svg)

![\boxed{ P_m(X)=X^3-\frac{14}{3}X^2 +\left(m-\frac{17}{3}\right)X-\frac83. }](equations/math-30cefe8f4cc3.svg)

The feasibility threshold and predator coordinate are

![s=\frac{8}{3m},\qquad Y=mX-\frac83.](equations/math-8a61b4a7c512.svg)

Direct substitution into the discriminant gives the factorisation

![\boxed{\Delta_P(m)=-\frac4{27}(m-12)(3m-37)(9m+17).}](equations/math-194319e67f6d.svg)

For $`m\gt 0`$, $`9m+17`$ is positive. Repeated-root collisions occur at $`m=12`$ and $`m=37/3`$, with three simple real roots between them.

| $`m`$ | Distinct feasible $`X`$ roots (numerical or exact) | Count |
|:---:|:---|:---:|
| $`11.95`$ | $`X\approx2.712898`$ | **1** |
| $`12`$ | $`X=1`$ (double), $`X=8/3`$ (simple) | **2** |
| $`73/6`$ | $`X\approx0.745653,\ 1.443494,\ 2.477520`$ | **3** |
| $`37/3`$ | $`X=2/3`$ (simple), $`X=2`$ (double) | **2** |
| $`12.4`$ | $`X\approx0.643362`$ | **1** |

**Verify the lower double-root case.** At $`m=12`$,

![\begin{aligned} P_{12}(X) &=X^3-\frac{14}{3}X^2+\frac{19}{3}X-\frac83\\ &=\boxed{(X-1)^2\left(X-\frac83\right)}. \end{aligned}](equations/math-ae03b39f401d.svg)

Hence $`X=1`$ is double and $`X=8/3`$ is simple. The predator coordinates are

![Y(1)=12-\frac83=\frac{28}{3}>0,](equations/math-53c8e12d45cf.svg)

![Y(8/3)=12\cdot\frac83-\frac83=\frac{88}{3}>0.](equations/math-2d783cc509da.svg)

Both satisfy $`s=2/9\lt X\lt 17/3`$. Thus there are **two distinct feasible coexistence equilibria**.

**Verify the upper double-root case.** At $`m=37/3`$,

![\boxed{P_{37/3}(X)=(X-2)^2\left(X-\frac23\right).}](equations/math-7732ec9e01d4.svg)

Here $`X=2`$ is double and $`X=2/3`$ simple, again giving two distinct feasible equilibria.

**An exact triple-root example.** Set $`d=1`$ in the family from Section 4.2.4 of the report:

![(r,k,\alpha,m,\beta,e,d)= \left(1,1,4,\frac74,\frac1{16},1,1\right).](equations/math-f9fa8ea8e905.svg)

It yields

![\boxed{ P(X)=4X^3-3X^2+\frac34X-\frac1{16} =4\left(X-\frac14\right)^3. }](equations/math-9a31b83ada7a.svg)

The only distinct root is $`X=1/4`$, with multiplicity 3. Its feasibility is explicit:

![s=\frac1{28}<\frac14<1=k, \qquad Y=\frac74\cdot\frac14-\frac1{16}=\frac38>0.](equations/math-d74513084e94.svg)

So the system has exactly **one distinct feasible coexistence equilibrium** $`E=(1/4,3/8)`$, not three.

These are equilibrium equations in the actual model. Root counts and algebraic multiplicity do not by themselves determine the dynamical stability, which is addressed on Slides 07–08.

</details>

### 5.6 · Connect root counts to dynamics

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [G. Teschl (2012), *Ordinary Differential Equations and Dynamical Systems*](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf)<br><br>Section 6.5 distinguishes equilibrium existence from stability of nearby trajectories. Finding a stationary position does not classify its neighbourhood. | Separate existence, feasibility, multiplicity and stability. P6 follows collisions and P7 computes the Jacobian; three real roots do not imply three attractors. |

<details>
<summary><strong>Mathematical Details: 5.6 Q&A distinctions: roots, multiplicity, feasibility, and stability</strong></summary>

| Concept | Question | Relevance |
|:---|:---|:---|
| Algebraic root | What are the solutions of $`P(X)=0`$ over the complex numbers? | Solve the cubic |
| Real root | Which solutions are real? | Primary purpose of $`\Delta_P`$ |
| Positive / feasible root | Does $`s\lt X\lt k`$ and therefore $`Y\gt 0`$ hold? | Count biologically feasible coexistence equilibria |
| Multiplicity | Is a root repeated? | Double plus simple gives two positions; triple gives one |
| Stability | Do nearby trajectories approach the equilibrium? | Requires Jacobian analysis, not merely a root count |

**Why does $`\Delta_P\gt 0`$ alone not imply three coexistence equilibria?** It gives three distinct real roots. For $`m\le r`$, Descartes' rule allows only one positive root. The condition $`m\gt r`$ is needed to exclude negative real roots.

**Why test $`P''(z)`$ at $`\Delta_P=0`$?** The discriminant detects a repeated root, but does not distinguish a double tangency from a triple stationary crossing.

**Why are there at most three coexistence equilibria?** A cubic has at most three distinct real roots, and each feasible $`X`$ determines one and only one $`Y=emX/d-\beta`$.

**Are all three equilibria stable?** No: the middle equilibrium is necessarily a saddle. Root count is an existence statement, not a stability result. In the three-simple-root case, the group report later proves that the middle equilibrium is a saddle.

**Connection to the next slides.** Slide 06 studies root collisions (fold or saddle-node bifurcations) as $`m`$ varies; $`P(z)=P'(z)=0`$ is their algebraic condition. Slide 07 uses $`P'(X)`$ in the Jacobian determinant and stability analysis.

</details>

---

**Source correspondence:** Group report [*Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf), Section 3.1, Eqs. (3.1)–(3.4) and Table 2; example parameters from Section 4.2.1 (two folds) and Section 4.2.4 (triple root). The expanded symbolic calculations, discriminant derivation, explicit Cardano formulas and illustrative figure supplement the report and Slide 05. The ODE has not been nondimensionalised.


[Reproduce Figure 5.1](figures/cubic-root-cases.py) with Python, NumPy and Matplotlib. The script writes the SVG beside itself; it uses the exact parameter sets in Section 5.5.

---

[Previous：Slide 04](../Detailed%20Explanation%20for%20Slide%2004/README_EN.md) · [Next：Slide 06](../Detailed%20Explanation%20for%20Slide%2006/README_EN.md)

**Equation source:** [complete LaTeX](equations/source.json) · [SVG renderer](../scripts/render_equations.mjs). The vector formulas remain readable inside expanded notes.

**Report source:** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [Source materials and reproduction](../references/README.md)
