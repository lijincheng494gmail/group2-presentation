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

**Read each row horizontally.** The left cell gives a source-grounded analytical operation; the right cell performs that same operation on our original-dimensional model. Expanding a step reveals the preserved full derivation *inside its model cell*. A related article does not automatically contain our polynomial or its conclusions.

### 5.1 · Eliminate and determine feasibility

<table>
<thead><tr><th width="50%">Literature: actual analysis workflow</th><th width="50%">Our model: matched mathematical calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Source calculation</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Haque (2011), pp. 2–5, 7–8: Eqs. (2.1), (3.1)–(3.2), §§3.1.1, 3.2, 4</a></p><p>Haque's original dimensional model (2.1a,b) has S=ax+by+c, F₁=rx(1−x/k)−mxy/S and F₂=emxy/S−dy−hy². Here a,b,c are the original denominator parameters and h is the predator competition coefficient.</p><p>Set F₁=F₂=0. For x=0, F₂=−y(d+hy) has only y=0 in the nonnegative domain. For y=0, F₁=rx(1−x/k) gives E₀=(0,0) and E₁=(k,0). An interior state E₂ must instead have x&gt;0 and y&gt;0 (§3.1.1).</p></td><td><strong>1. Matched calculation</strong><p>Set both original ODEs to zero, distinguish E₀ and E₁, and divide the two equations by X and Y for an interior state.</p></td></tr>
<tr><td><strong>2. Source calculation</strong><p>Section 3.1.1 eliminates the prey coordinate first. Set z=y₂, L(z)=em−a(d+hz) and B(z)=bz+c. From F₂/z=0, emx₂=(d+hz)(ax₂+B), giving Lx₂=(d+hz)B and x₂=(d+hz)B/L, the original E₂ coordinate formula.</p><p>Intermediate algebra: S=ax₂+B=B[a(d+hz)+L]/L=emB/L. The prey equation F₁/x₂=0 becomes r(1−x₂/k)=mz/S. Substitute S=emB/L and multiply by keBL to obtain reB[kL−(d+hz)B]=kzL².</p><p>Thus the cubic (3.1) can be reconstructed as Q(z)=kzL²+reB[(d+hz)B−kL]=0. Expand this source polynomial below; it is not our P(X).</p></td><td><strong>2. Matched calculation</strong><p>From the predator equation, Y=emX/d−β. Substitute into the prey equation to obtain P(X)=m(X−s)−Xf(X)=0, s=dβ/(em).</p></td></tr>
<tr><td><strong>3. Source calculation</strong><p>The paper requires z&gt;0 and em−da−hza&gt;0 after (3.1). Since (d+hz)(bz+c)&gt;0, x₂&gt;0 iff L&gt;0. As a,h&gt;0 this requires em&gt;ad and 0&lt;z&lt;(em−ad)/(ah).</p><p>Additional algebra: r(1−x₂/k)=mz/S&gt;0 implies x₂&lt;k. Test these strict inequalities and substitute x₂,z into F₁ and F₂. L=0 is not a valid root of the rational elimination and z=0 is a boundary state.</p><p>For m&gt;m[tc]=d(ak+c)/(ek), Q(0)=rec[dc−k(em−ad)]&lt;0 while Q((em−ad)/(ah))=re(d+hz)B²&gt;0. The intermediate value theorem therefore supplies at least one root in the feasible interval (supplementary proof).</p></td><td><strong>3. Matched calculation</strong><p>Y&gt;0 is equivalent to X&gt;s, and f(X)&gt;0 implies X&lt;k. P(s)&lt;0, P(k)&gt;0 and the signs outside the interval prove every positive root is feasible. Full derivation follows.</p><details><summary><strong>Mathematical Details: 5.1 — complete model calculation</strong></summary>
<h6>The two nullclines</h6>
<p>Set <code>\dot y=0</code>. The solution <code>Y=0</code> gives the predator-free boundary; for <code>Y\gt 0</code>,</p>
<p><img src="equations/math-7f0e222e9bf3.svg" alt="\frac{emX}{\beta+Y}=d \ \Longleftrightarrow\quad Y_G(X)=\frac{emX}{d}-\beta." /></p>
<p>This is the nonzero branch of the predator nullcline.</p>
<p>From <code>\dot x=0</code>, when <code>X\gt 0</code>,</p>
<p>![f(X)=\frac{mY}{\beta+Y} \ \Longleftrightarrow\quad \beta f(X)=\[m-f(X)\]Y.](equations/math-b2490f979584.svg)</p>
<p>At feasible coexistence, <code>0\lt f(X)\lt m</code>, giving the prey nullcline</p>
<p><img src="equations/math-8309cd68243b.svg" alt="\boxed{Y_F(X)=\frac{\beta f(X)}{m-f(X)}}." /></p>
<p>Intersections with <code>Y_G(X)=Y_F(X)\gt 0</code> are coexistence equilibria. Eliminate <code>Y</code>:</p>
<p><img src="equations/math-ed4b9eec69e8.svg" alt="\beta+Y=\frac{emX}{d},\qquad \frac{mXY}{\beta+Y}=\frac{dY}{e}." /></p>
<p>The prey equilibrium equation becomes</p>
<p><img src="equations/math-f13275dd0df1.svg" alt="Xf(X)=\frac{dY}{e}=mX-\frac{d\beta}{e}," /></p>
<p><img src="equations/math-c5f33665a081.svg" alt="\boxed{P(X)=mX-\frac{d\beta}{e}-Xf(X)=m(X-s)-Xf(X)=0}." /></p>
<h6>Rigorous feasibility interval</h6>
<p>First,</p>
<p><img src="equations/math-2eff56c71b10.svg" alt="Y=\frac{emX}{d}-\beta&gt;0 \ \Longleftrightarrow\quad X&gt;\frac{d\beta}{em}=s." /></p>
<p>On a root,</p>
<p><img src="equations/math-0358da69f7da.svg" alt="f(X)=m\left(1-\frac{s}{X}\right)&gt;0." /></p>
<p>For <code>X\gt 0</code>, the sign of <code>f(X)=r(1-X/k)(1+\alpha X)</code> is the sign of <code>1-X/k</code>. Thus <code>f(X)\gt 0</code> implies <code>X\lt k</code>.</p>
<p>Every feasible root therefore satisfies <code>s\lt X\lt k</code>. The interval can exist only if <code>s\lt k</code>, equivalent to <code>emk\gt d\beta</code>.</p>
<p>Conversely, for <code>s\lt k</code> we have <code>f(s)\gt 0</code>, so</p>
<p><img src="equations/math-261e6cc2730b.svg" alt="P(s)=-sf(s)&lt;0,\qquad P(k)=m(k-s)&gt;0." /></p>
<p>By the intermediate value theorem, <code>(s,k)</code> contains at least one root. We also rule out positive roots outside the interval:</p>
<p>• If <code>0\lt X\le s</code>, then <code>m(X-s)\le0</code> and <code>Xf(X)\gt 0</code>, hence <code>P(X)\lt 0</code>.</p>
<p>• If <code>X\ge k</code>, then <code>m(X-s)\gt 0</code> and <code>f(X)\le0</code>, hence <code>P(X)\gt 0</code>.</p>
<p>Thus every positive root lies in <code>(s,k)</code> and gives a feasible equilibrium with <code>Y=emX/d-\beta\gt 0</code>. If <code>s\ge k</code>, no feasible positive root exists.</p>
<p><strong>Terminology:</strong> <code>X</code> is the prey coordinate of an equilibrium, not the time-dependent trajectory <code>x(t)</code>. The threshold <code>s</code> is a critical prey density for rare-predator growth, not an additional equilibrium.</p>
</details></td></tr>
</tbody>
</table>

### 5.2 · Use coefficient signs to constrain positive roots

<table>
<thead><tr><th width="50%">Literature: actual analysis workflow</th><th width="50%">Our model: matched mathematical calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Source calculation</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Haque (2011), pp. 2–5, 7–8: Eqs. (2.1), (3.1)–(3.2), §§3.1.1, 3.2, 4</a></p><p>Expand the source polynomial (3.1)–(3.2). Write L₀=em−ad, L=L₀−ahz and B=bz+c.</p><p>kzL²=ka²h²z³−2kL₀ahz²+kL₀²z.</p><p>(d+hz)B−kL=hbz²+(db+hc+kah)z+dc−kL₀.</p><p>Multiply the second expression by re(bz+c), then add the first. The result is Q(z)=Az³+B₁z²+Cz+D, with directly reconstructed coefficients:</p><p>A=ka²h²+rehb²;</p><p>B₁=−2kL₀ah+re[b(db+hc+kah)+chb];</p><p>C=kL₀²+re[b(dc−kL₀)+c(db+hc+kah)];</p><p>D=rec(dc−kL₀).</p><p>These compact coefficients are recalculated from (2.1), corresponding to the four powers in the source cubic. B₁ is not B(z).</p></td><td><strong>1. Matched calculation</strong><p>Expand weak Allee growth and multiply by X: P=AX³+BX²+CX+D, A=rα/k, B=−r(α−1/k), C=m−r, D=−dβ/e.</p></td></tr>
<tr><td><strong>2. Source calculation</strong><p>Section 3.1.1 uses Cardano's method, not the m≤r criterion of our model. As an additional Descartes test on Q, A&gt;0 and D&lt;0 if m&gt;m[tc]. The signs of B₁ and C depend on the source parameters a,b,c,h as well as the others; the weak-Allee assumption cannot be transferred.</p><p>Unless B₁&lt;0 and C&gt;0 simultaneously, the nonzero coefficient sequence has one sign change and hence one positive root counted with multiplicity. If B₁&lt;0 and C&gt;0, the signs +,−,+,− allow one or three positive roots. Omit zero coefficients.</p></td><td><strong>2. Matched calculation</strong><p>αk&gt;1 gives A&gt;0, B&lt;0, D&lt;0. For m≤r, C≤0, so there is one sign change after omitting zero coefficients and exactly one simple positive root.</p></td></tr>
<tr><td><strong>3. Source calculation</strong><p>For B₁&lt;0 and C&gt;0, put u≥0. Then Q(−u)=−Au³+B₁u²−Cu+D&lt;0, so three distinct real roots, if present, are all positive (supplementary algebra).</p><p>The source also requires L(z)&gt;0. Positive roots alone do not guarantee feasibility: test 0&lt;z&lt;L₀/(ah), reconstruct x₂=(d+hz)B/L, and verify x₂&lt;k for each root. Our P(X) has a separate proof that every positive root belongs to (s,k); the two feasibility arguments are not interchangeable.</p></td><td><strong>3. Matched calculation</strong><p>For m&gt;r, C&gt;0 and P(−u)=−Au³+Bu²−Cu+D&lt;0. All real roots are positive; apply the feasible interval in 5.1 and the discriminant.</p><details><summary><strong>Mathematical Details: 5.2 — complete model calculation</strong></summary>
<p>The weak Allee prey growth law expands as</p>
<p>![f(X)=r\left(1-\frac Xk\right)(1+\alpha X) =r\left\[1+\left(\alpha-\frac1k\right)X-\frac{\alpha}{k}X^2\right\].](equations/math-2bb000e84952.svg)</p>
<p>Multiplying by <code>X</code>,</p>
<p><img src="equations/math-f5660e4ae156.svg" alt="Xf(X)=rX+r\left(\alpha-\frac1k\right)X^2-\frac{r\alpha}{k}X^3." /></p>
<p>Substitute into <code>P(X)=mX-d\beta/e-Xf(X)</code>:</p>
<p><img src="equations/math-2cc5c32422b8.svg" alt="\boxed{ P(X)=\frac{r\alpha}{k}X^3 -r\left(\alpha-\frac1k\right)X^2 +(m-r)X-\frac{d\beta}{e}. }" /></p>
<p>Under <code>\alpha k\gt 1</code>, the coefficient signs are</p>
<p><img src="equations/math-6184d07db235.svg" alt="\underbrace{+}_{X^3},\quad \underbrace{-}_{X^2},\quad \underbrace{\operatorname{sgn}(m-r)}_X,\quad \underbrace{-}_{1}." /></p>
<p><strong>Case 1: <code>m\le r</code>.</strong> For <code>m\lt r</code> the sequence is <code>(+,-,-,-)</code>. For <code>m=r</code>, removing the zero coefficient gives <code>(+,-,-)</code>. Both have exactly one sign change. Descartes' rule of signs therefore gives exactly <strong>one positive root counted with multiplicity</strong>. Section 5.1 guarantees existence of a positive root, so it is simple.</p>
<p><strong>Case 2: <code>m\gt r</code>.</strong> The sequence is <code>(+,-,+,-)</code>, with three sign changes. The count of positive roots with multiplicity can only be 3 or 1.</p>
<p>Now exclude negative real roots. For <code>u\ge0</code>, since <code>A\gt 0,B\lt 0,C\gt 0,D\lt 0</code>,</p>
<p><img src="equations/math-2391fd7fdc78.svg" alt="P(-u)=-Au^3+Bu^2-Cu+D&lt;0." /></p>
<p>Thus, for <code>m\gt r</code>, there are no nonpositive real roots. If the cubic has three distinct real roots, all three are positive. By Section 5.1 they are all in <code>(s,k)</code> and are ecologically feasible.</p>
<p>This is why the <strong>condition <code>m\gt r</code> matters</strong> in the three-equilibrium row. For <code>m\le r</code>, even if the cubic has three real roots, only one is positive.</p>
</details></td></tr>
</tbody>
</table>

### 5.3 · Classify the real roots with the discriminant

<table>
<thead><tr><th width="50%">Literature: actual analysis workflow</th><th width="50%">Our model: matched mathematical calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Source calculation</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Haque (2011), pp. 2–5, 7–8: Eqs. (2.1), (3.1)–(3.2), §§3.1.1, 3.2, 4</a></p><p>After (3.1) the paper invokes Cardano's method using G and H. To avoid mixing its printed coefficient convention with a standard cubic, explicitly derive the formula for reconstructed Q=Az³+B₁z²+Cz+D. Set z=w−B₁/(3A) and divide by A to obtain w³+pw+q=0:</p><p>p=(3AC−B₁²)/(3A²), q=(2B₁³−9AB₁C+27A²D)/(27A³).</p><p>Put w=u+v, so w³+pw+q=u³+v³+(3uv+p)(u+v)+q. Choose uv=−p/3 and u³+v³=−q. Then u³ and v³ are roots of t²+qt−(p/3)³=0.</p><p>With Hc=(q/2)²+(p/3)³, obtain u³=−q/2+√Hc and v³=−q/2−√Hc. Pair cube roots so uv=−p/3, and z=u+v−B₁/(3A). This supplies omitted standard Cardano algebra for the source polynomial.</p></td><td><strong>1. Matched calculation</strong><p>Shift X=u−B/(3A), compute p,q and the Cardano auxiliary H; obtain the original discriminant via ΔP=−108A⁴H.</p></td></tr>
<tr><td><strong>2. Source calculation</strong><p>Define ΔQ=B₁²C²−4AC³−4B₁³D−27A²D²+18AB₁CD. Substituting p,q gives ΔQ=A⁴(−4p³−27q²)=−108A⁴Hc. Thus Hc&gt;0 gives one real root, Hc&lt;0 three distinct real roots, and Hc=0 a multiple root. The printed root-count sentence in §3.1.1 repeats a greater-than sign; use the independently checkable identity here rather than copying that sign.</p><p>For each real root reconstruct x₂=(d+hz)(bz+c)/L, retain z&gt;0 and L&gt;0, and check the original residuals. The source labels three coexistence points E₂ᴵ, E₂ᴵᴵ, E₂ᴵᴵᴵ.</p></td><td><strong>2. Matched calculation</strong><p>ΔP&gt;0, &lt;0 and =0 indicate three distinct real roots, one real root and repeated roots; combine with the sign of C and s&lt;X&lt;k.</p><details><summary><strong>Mathematical Details: 5.3 — complete model calculation</strong></summary>
<p>For a general cubic</p>
<p><img src="equations/math-d4e8d3ca606c.svg" alt="P(X)=AX^3+BX^2+CX+D,\qquad A\ne0," /></p>
<p>the discriminant is</p>
<p><img src="equations/math-bc8247ce9c7e.svg" alt="\boxed{\Delta_P=B^2C^2-4AC^3-4B^3D-27A^2D^2+18ABCD.}" /></p>
<p>To understand its origin, make a <strong>purely algebraic translation</strong></p>
<p><img src="equations/math-58e8d59e1920.svg" alt="X=u-\frac{B}{3A}." /></p>
<p>Substitution removes the quadratic term:</p>
<p><img src="equations/math-60043d8baade.svg" alt="u^3+pu+q=0," /></p>
<p>where</p>
<p><img src="equations/math-ed0232267851.svg" alt="\boxed{ p=\frac{3AC-B^2}{3A^2},\qquad q=\frac{2B^3-9ABC+27A^2D}{27A^3}. }" /></p>
<p>Define the Cardano auxiliary quantity</p>
<p><img src="equations/math-0e03eb345c50.svg" alt="H=\left(\frac q2\right)^2+\left(\frac p3\right)^3." /></p>
<p>Direct expansion gives the identity</p>
<p><img src="equations/math-48ff21eccc52.svg" alt="\boxed{\Delta_P=A^4(-4p^3-27q^2)=-108A^4H}." /></p>
<p>Since <code>A^4\gt 0</code>, the discriminant and <code>H</code> have opposite signs:</p>
<p>• <code>H\gt 0</code> (<code>\Delta_P\lt 0</code>): one simple real root, two nonreal conjugate roots.</p>
<p>• <code>H\lt 0</code> (<code>\Delta_P\gt 0</code>): three distinct real roots.</p>
<p>• <code>H=0</code> (<code>\Delta_P=0</code>): at least one repeated root.</p>
<p>Equivalently, in terms of the three roots over the complex numbers, counted with multiplicity,</p>
<p><img src="equations/math-ca1f98c45379.svg" alt="\Delta_P=A^4(X_1-X_2)^2(X_1-X_3)^2(X_2-X_3)^2." /></p>
<p>Thus <code>\Delta_P=0</code> exactly when at least two roots collide.</p>
<p><strong>Geometrical viewpoint.</strong> The cubic derivative is</p>
<p><img src="equations/math-54ccdb7ab9a5.svg" alt="P'(X)=3AX^2+2BX+C." /></p>
<p>When this quadratic has two distinct real roots, the cubic has a local maximum and minimum. Three simple real roots occur when the local maximum lies above zero and the local minimum lies below zero. At a double root the curve touches the axis at a local extremum. At a triple root it crosses the axis at a stationary inflection point.</p>
<p><strong>Notation in the group report.</strong> Section 3.1 writes</p>
<p><img src="equations/math-7deef1586852.svg" alt="P(X)=\vartheta_1X^3+3\vartheta_2X^2+3\vartheta_3X+\vartheta_4," /></p>
<p><img src="equations/math-716649b919cf.svg" alt="\vartheta_1=\frac{r\alpha}{k},\quad \vartheta_2=-\frac r3\left(\alpha-\frac1k\right),\quad \vartheta_3=\frac{m-r}{3},\quad \vartheta_4=-\frac{d\beta}{e}." /></p>
<p>With <code>A=\vartheta_1,B=3\vartheta_2,C=3\vartheta_3,D=\vartheta_4</code>,</p>
<p><img src="equations/math-becedb8afc02.svg" alt="\boxed{ \Delta_P=27\left( 3\vartheta_2^2\vartheta_3^2 -4\vartheta_1\vartheta_3^3 -4\vartheta_2^3\vartheta_4 -\vartheta_1^2\vartheta_4^2 +6\vartheta_1\vartheta_2\vartheta_3\vartheta_4 \right)" /></p>
<p>This is Equation (3.3) in the report. The algebraic translation used to solve the cubic does <strong>not</strong> nondimensionalise the differential equation: original population densities and time scales remain unchanged.</p>
</details></td></tr>
</tbody>
</table>

### 5.4 · Distinguish double and triple roots

<table>
<thead><tr><th width="50%">Literature: actual analysis workflow</th><th width="50%">Our model: matched mathematical calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Source calculation</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Haque (2011), pp. 2–5, 7–8: Eqs. (2.1), (3.1)–(3.2), §§3.1.1, 3.2, 4</a></p><p>Section 3.1.1 discusses coincident roots; §3.2.3(iii) and Figure 3 subsequently treat saddle-node bifurcation. Supplement the multiplicity algebra on Q: Q′(z)=3Az²+2B₁z+C, Q″(z)=6Az+2B₁, Q‴(z)=6A&gt;0.</p><p>If Q(z₀)=Q′(z₀)=0 and Q″(z₀)≠0, Q=A(z−z₀)²(z−z₁). Matching the quadratic coefficient gives z₁=−B₁/A−2z₀ and Q″(z₀)=2A(z₀−z₁)≠0. If both distinct roots are feasible they represent two coexistence locations.</p></td><td><strong>1. Matched calculation</strong><p>Compute P′, P″, P‴; P(z)=P′(z)=0 and P″(z)≠0 give P=A(X−z)²(X−w), two distinct positions.</p></td></tr>
<tr><td><strong>2. Source calculation</strong><p>A triple root requires Q=Q′=Q″=0. From Q″=0, z₀=−B₁/(3A); substitute into Q′=0 to obtain 3AC=B₁², and into Q=0 to obtain 27A²D=B₁³. Then Q=A(z−z₀)³ has one distinct root; still test z₀&gt;0 and L(z₀)&gt;0.</p><p>This supplements the algebra behind the three-root region shown in Figure 5(d); it does not attribute full dynamical cusp nondegeneracy tests to §3.1.1. Those are separate bifurcation checks.</p></td><td><strong>2. Matched calculation</strong><p>P″(z)=0 identifies a triple root; P=A(X−z)³. Reconstruct Y=emz/d−β once, giving one coexistence location.</p><details><summary><strong>Mathematical Details: 5.4 — complete model calculation</strong></summary>
<h6>Why <code>P(z)=P'(z)=0</code> indicates a repeated root</h6>
<p>For a double root <code>z</code> and a distinct simple root <code>w</code>,</p>
<p><img src="equations/math-fffc1c187ff8.svg" alt="P(X)=A(X-z)^2(X-w),\qquad z\ne w." /></p>
<p>Then <code>P(z)=P'(z)=0</code>, but</p>
<p><img src="equations/math-1c382849ab33.svg" alt="P''(z)=2A(z-w)\ne0." /></p>
<p>For a triple root,</p>
<p><img src="equations/math-c29c2d446c90.svg" alt="P(X)=A(X-z)^3," /></p>
<p>so</p>
<p><img src="equations/math-8b74f0fb4003.svg" alt="P(z)=P'(z)=P''(z)=0,\qquad P'''(z)=6A\ne0." /></p>
<p>At <code>\Delta_P=0</code>, if <code>z</code> is a repeated root,</p>
<p><img src="equations/math-93c22121448c.svg" alt="\boxed{ \begin{cases} P''(z)\ne0 &amp;\Rightarrow\ \text{one double plus one simple root},\\ P''(z)=0 &amp;\Rightarrow\ \text{one triple root}. \end{cases}}" /></p>
<p>A double root plus a simple root gives <strong>two distinct equilibrium positions</strong>. A triple root gives only <strong>one</strong>. Algebraic multiplicity is not a count of different equilibria, nor is it by itself a stability classification.</p>
<h6>Triple-root location</h6>
<p>Since <code>P''(X)=6AX+2B</code>, any triple root must be</p>
<p><img src="equations/math-f1622ec3bc55.svg" alt="z=-\frac B{3A}=\frac{k-1/\alpha}{3}." /></p>
<p>It must also satisfy <code>P(z)=P'(z)=0</code>. In the report's notation, given <code>\Delta_P=0</code>, the additional equivalent condition for a triple root is</p>
<p><img src="equations/math-6804c44e96d3.svg" alt="\boxed{\vartheta_2^2=\vartheta_1\vartheta_3.}" /></p>
<h6>Cardano and trigonometric root formulas</h6>
<p>Use the depressed cubic <code>u^3+pu+q=0</code> and <code>H=(q/2)^2+(p/3)^3</code>.</p>
<p><strong>One real root (<code>H\gt 0</code>):</strong></p>
<p>![\boxed{ X=-\frac B{3A} +\sqrt\[3\]{-\frac q2+\sqrt H} +\sqrt\[3\]{-\frac q2-\sqrt H}. }](equations/math-5925a1df606d.svg)</p>
<p>Take real cube roots.</p>
<p><strong>Three distinct real roots (<code>H\lt 0</code>):</strong> Then <code>p\lt 0</code>. Define</p>
<p><img src="equations/math-0e651f9007ee.svg" alt="\theta=\frac13\arccos\left(\frac{3q}{2p}\sqrt{-\frac3p}\right)." /></p>
<p>The three real solutions are</p>
<p><img src="equations/math-82036323f63b.svg" alt="\boxed{ X_j=-\frac B{3A} +2\sqrt{-\frac p3} \cos\left(\theta-\frac{2\pi j}{3}\right), \qquad j=0,1,2. }" /></p>
<p><strong>Double plus simple root (<code>H=0,\ p\ne0</code>):</strong></p>
<p><img src="equations/math-e7a2544cbd23.svg" alt="\boxed{ X_{\mathrm{double}}=-\frac B{3A}-\frac{3q}{2p}, \qquad X_{\mathrm{simple}}=-\frac B{3A}+\frac{3q}{p}. }" /></p>
<p><strong>Triple root (<code>H=0,\ p=q=0</code>):</strong></p>
<p><img src="equations/math-2442f47d5f3d.svg" alt="\boxed{X_{\mathrm{triple}}=-\frac B{3A}.}" /></p>
<p>These are <strong>algebraic roots</strong>. When <code>m\le r</code> and three real roots are present, only one is positive and feasible. Each feasible root must be checked against <code>s\lt X\lt k</code> and converted to the predator density <code>Y=emX/d-\beta</code>.</p>
</details></td></tr>
</tbody>
</table>

### 5.5 · Check every root pattern in original parameters

<table>
<thead><tr><th width="50%">Literature: actual analysis workflow</th><th width="50%">Our model: matched mathematical calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Source calculation</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Haque (2011), pp. 2–5, 7–8: Eqs. (2.1), (3.1)–(3.2), §§3.1.1, 3.2, 4</a></p><p>Section 4 and Table 7 use dimensional parameters; Figure 2(b) selects m=24.17. As an independent worked example with the Table 7 defaults, use r=.806,k=100,a=15,b=16,c=17,e=.333,d=.3,h=.01,m=24.17.</p><p>Then L₀=3.54861, L(z)=3.54861−.15z, B(z)=16z+17; the feasible upper bound is 23.6574. Solving Q(z)=0 within the interval yields z≈13.56066376. Reconstruct x₂=(.3+.01z)(16z+17)/(3.54861−.15z)≈67.29511574.</p><p>Substitution of unrounded coordinates yields F₁≈3.6×10⁻¹⁵ and F₂≈−2.2×10⁻¹⁶, verifying the candidate. This is a supplementary calculation from the Table 7 parameters, not a claim to reproduce unreported exact Figure 2(b) coordinates.</p><p>Section 4 and Figure 5(d) vary m,h to demonstrate regions with one or three positive equilibria; Figure 3 illustrates a fold. The matched right column uses our different parameter family to demonstrate four multiplicity patterns.</p></td><td><strong>1. Matched calculation</strong><p>Use the report's parameter family to compute Pm, ΔP(m), feasible roots and corresponding Y. Exact examples of two double-root collisions and a triple root follow.</p></td></tr>
<tr><td><strong>2. Source calculation</strong><p>Section 3.2 separates equilibrium existence from stability. With S=ax₂+bz+c, use the equilibrium conditions to simplify the Jacobian: J₁₁=−rx₂/k+max₂z/S², J₁₂=−mx₂(ax₂+c)/S², J₂₁=emz(bz+c)/S², J₂₂=−embx₂z/S²−hz.</p><p>For the worked example, trJ≈−.54001847 and detJ≈.08733217, so both eigenvalues have negative real parts (local attraction). These values require a separate Jacobian computation; they are not inferred from the count of roots of Q. Section 3.2.3(i) likewise uses trace and determinant to test local stability of E₂.</p></td><td><strong>2. Matched calculation</strong><p>Separate counts from stability: use P, Y and feasibility here; compute the Jacobian and nonlinear terms independently on P7–P8.</p><details><summary><strong>Mathematical Details: 5.5 — complete model calculation</strong></summary>
<p>All examples use <strong>original time, densities, and parameter values</strong>. For one, two, and three distinct equilibria, use the parameter family from Section 4.2.1 of the report:</p>
<p><img src="equations/math-741af38bdd8f.svg" alt="(r,k,\alpha,\beta,e,d)= \left(\frac{17}{3},\frac{17}{3},1,\frac83,1,1\right)," /></p>
<p>and vary only the consumption parameter <code>m</code>. Then</p>
<p><img src="equations/math-ed47708c7b48.svg" alt="f(X)=\frac{17}{3}\left(1-\frac{3X}{17}\right)(1+X)," /></p>
<p><img src="equations/math-30cefe8f4cc3.svg" alt="\boxed{ P_m(X)=X^3-\frac{14}{3}X^2 +\left(m-\frac{17}{3}\right)X-\frac83. }" /></p>
<p>The feasibility threshold and predator coordinate are</p>
<p><img src="equations/math-8a61b4a7c512.svg" alt="s=\frac{8}{3m},\qquad Y=mX-\frac83." /></p>
<p>Direct substitution into the discriminant gives the factorisation</p>
<p><img src="equations/math-194319e67f6d.svg" alt="\boxed{\Delta_P(m)=-\frac4{27}(m-12)(3m-37)(9m+17).}" /></p>
<p>For <code>m\gt 0</code>, <code>9m+17</code> is positive. Repeated-root collisions occur at <code>m=12</code> and <code>m=37/3</code>, with three simple real roots between them.</p>
<table><tbody><tr><td><code>m</code></td><td>Distinct feasible <code>X</code> roots (numerical or exact)</td><td>Count</td></tr><tr><td><code>11.95</code></td><td><code>X\approx2.712898</code></td><td><strong>1</strong></td></tr><tr><td><code>12</code></td><td><code>X=1</code> (double), <code>X=8/3</code> (simple)</td><td><strong>2</strong></td></tr><tr><td><code>73/6</code></td><td><code>X\approx0.745653,\ 1.443494,\ 2.477520</code></td><td><strong>3</strong></td></tr><tr><td><code>37/3</code></td><td><code>X=2/3</code> (simple), <code>X=2</code> (double)</td><td><strong>2</strong></td></tr><tr><td><code>12.4</code></td><td><code>X\approx0.643362</code></td><td><strong>1</strong></td></tr></tbody></table>
<p><strong>Verify the lower double-root case.</strong> At <code>m=12</code>,</p>
<p><img src="equations/math-ae03b39f401d.svg" alt="\begin{aligned} P_{12}(X) &amp;=X^3-\frac{14}{3}X^2+\frac{19}{3}X-\frac83\\ &amp;=\boxed{(X-1)^2\left(X-\frac83\right)}. \end{aligned}" /></p>
<p>Hence <code>X=1</code> is double and <code>X=8/3</code> is simple. The predator coordinates are</p>
<p><img src="equations/math-53c8e12d45cf.svg" alt="Y(1)=12-\frac83=\frac{28}{3}&gt;0," /></p>
<p><img src="equations/math-2d783cc509da.svg" alt="Y(8/3)=12\cdot\frac83-\frac83=\frac{88}{3}&gt;0." /></p>
<p>Both satisfy <code>s=2/9\lt X\lt 17/3</code>. Thus there are <strong>two distinct feasible coexistence equilibria</strong>.</p>
<p><strong>Verify the upper double-root case.</strong> At <code>m=37/3</code>,</p>
<p><img src="equations/math-7732ec9e01d4.svg" alt="\boxed{P_{37/3}(X)=(X-2)^2\left(X-\frac23\right).}" /></p>
<p>Here <code>X=2</code> is double and <code>X=2/3</code> simple, again giving two distinct feasible equilibria.</p>
<p><strong>An exact triple-root example.</strong> Set <code>d=1</code> in the family from Section 4.2.4 of the report:</p>
<p><img src="equations/math-f9fa8ea8e905.svg" alt="(r,k,\alpha,m,\beta,e,d)= \left(1,1,4,\frac74,\frac1{16},1,1\right)." /></p>
<p>It yields</p>
<p><img src="equations/math-9a31b83ada7a.svg" alt="\boxed{ P(X)=4X^3-3X^2+\frac34X-\frac1{16} =4\left(X-\frac14\right)^3. }" /></p>
<p>The only distinct root is <code>X=1/4</code>, with multiplicity 3. Its feasibility is explicit:</p>
<p><img src="equations/math-d74513084e94.svg" alt="s=\frac1{28}&lt;\frac14&lt;1=k, \qquad Y=\frac74\cdot\frac14-\frac1{16}=\frac38&gt;0." /></p>
<p>So the system has exactly <strong>one distinct feasible coexistence equilibrium</strong> <code>E=(1/4,3/8)</code>, not three.</p>
<p>These are equilibrium equations in the actual model. Root counts and algebraic multiplicity do not by themselves determine the dynamical stability, which is addressed on Slides 07–08.</p>
<h6>5.6 Terminology and the link to dynamical stability</h6>
<table><tbody><tr><td>Concept</td><td>Question</td><td>Relevance</td></tr><tr><td>Algebraic root</td><td>What are the solutions of <code>P(X)=0</code> over the complex numbers?</td><td>Solve the cubic</td></tr><tr><td>Real root</td><td>Which solutions are real?</td><td>Primary purpose of <code>\Delta_P</code></td></tr><tr><td>Positive / feasible root</td><td>Does <code>s\lt X\lt k</code> and therefore <code>Y\gt 0</code> hold?</td><td>Count biologically feasible coexistence equilibria</td></tr><tr><td>Multiplicity</td><td>Is a root repeated?</td><td>Double plus simple gives two positions; triple gives one</td></tr><tr><td>Stability</td><td>Do nearby trajectories approach the equilibrium?</td><td>Requires Jacobian analysis, not merely a root count</td></tr></tbody></table>
<p><strong>Why does <code>\Delta_P\gt 0</code> alone not imply three coexistence equilibria?</strong> It gives three distinct real roots. For <code>m\le r</code>, Descartes' rule allows only one positive root. The condition <code>m\gt r</code> is needed to exclude negative real roots.</p>
<p><strong>Why test <code>P''(z)</code> at <code>\Delta_P=0</code>?</strong> The discriminant detects a repeated root, but does not distinguish a double tangency from a triple stationary crossing.</p>
<p><strong>Why are there at most three coexistence equilibria?</strong> A cubic has at most three distinct real roots, and each feasible <code>X</code> determines one and only one <code>Y=emX/d-\beta</code>.</p>
<p><strong>Are all three equilibria stable?</strong> No: the middle equilibrium is necessarily a saddle. Root count is an existence statement, not a stability result. In the three-simple-root case, the group report later proves that the middle equilibrium is a saddle.</p>
<p><strong>Connection to the next slides.</strong> Slide 06 studies root collisions (fold or saddle-node bifurcations) as <code>m</code> varies; <code>P(z)=P'(z)=0</code> is their algebraic condition. Slide 07 uses <code>P'(X)</code> in the Jacobian determinant and stability analysis.</p>
<hr/>
<p><strong>Source correspondence:</strong> Group report <a href="../references/report-v9/Report_Group2_v9.pdf">*Report_Group2_v9*</a>, Section 3.1, Eqs. (3.1)–(3.4) and Table 2; example parameters from Section 4.2.1 (two folds) and Section 4.2.4 (triple root). The expanded symbolic calculations, discriminant derivation, explicit Cardano formulas and illustrative figure supplement the report and Slide 05. The ODE has not been nondimensionalised.</p>
<p><a href="figures/cubic-root-cases.py">Reproduce Figure 5.1</a> with Python, NumPy and Matplotlib. The script writes the SVG beside itself; it uses the exact parameter sets in Section 5.5.</p>
</details></td></tr>
</tbody>
</table>


---

[Previous：Slide 04](../Detailed%20Explanation%20for%20Slide%2004/README_EN.md) · [Next：Slide 06](../Detailed%20Explanation%20for%20Slide%2006/README_EN.md)

**Equation source:** [complete LaTeX](equations/source.json) · [SVG renderer](../scripts/render_equations.mjs). The vector formulas remain readable inside expanded notes.

**Report source:** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [Source materials and reproduction](../references/README.md)
