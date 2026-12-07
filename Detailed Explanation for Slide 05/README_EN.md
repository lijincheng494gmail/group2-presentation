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
<tr><td><strong>1. Method / criterion</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Haque (2011) · Mathematical Biosciences, steady-state analysis</a></p><p>在原系统令 F=G=0。若 Y&gt;0，则 emX/(β+Y)=d，解出 Y=emX/d−β；若 Y=0，则属于捕食者缺席分支。||Set F=G=0 in our original model. For Y&gt;0, emX/(β+Y)=d gives Y=emX/d−β; Y=0 belongs to the predator-free branch.</p></td><td><strong>1. Calculation / result</strong><p>undefined</p></td></tr>
<tr><td><strong>2. Method / criterion</strong><p>把 Y=emX/d−β 代入 F(X,Y)=0，得到 P(X)=m(X−s)−Xf(X)=0，其中 s=dβ/(em)。一个 X 根唯一决定一个 Y。||Substituting Y into F=0 gives P(X)=m(X−s)−Xf(X)=0, s=dβ/(em). Each root X uniquely determines Y.</p></td><td><strong>2. Calculation / result</strong><p>undefined</p></td></tr>
<tr><td><strong>3. Method / criterion</strong><p>由 Y&gt;0 得 X&gt;s；由 F=0 且 X,Y&gt;0 得 f(X)&gt;0，故 X&lt;k。因此我们只数 (s,k) 中的根。||Y&gt;0 implies X&gt;s; F=0 with X,Y&gt;0 implies f(X)&gt;0 and hence X&lt;k. We count only roots in (s,k).</p></td><td><strong>3. Calculation / result</strong><p>undefined</p><details><summary><strong>Mathematical Details: 5.1 — complete model calculation</strong></summary>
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
<tr><td><strong>1. Method / criterion</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Standard polynomial root tests · Descartes' sign rule (used alongside Haque 2011)</a></p><p>我们的 P(X)=(rα/k)X³−r(α−1/k)X²+(m−r)X−dβ/e，弱 Allee 条件 αk&gt;1。若 m≤r，符号为 +,−,−,−，仅一次变化。||Our P(X)=(rα/k)X³−r(α−1/k)X²+(m−r)X−dβ/e with αk&gt;1. When m≤r the signs are +,−,−,−, with one change.</p></td><td><strong>1. Calculation / result</strong><p>undefined</p></td></tr>
<tr><td><strong>2. Method / criterion</strong><p>直接代入 −u (u&gt;0) 得 P(−u)&lt;0，排除负根；再由 P(s)=−sf(s)&lt;0，P(k)=m(k−s)&gt;0 保证区间内至少一个根。||For u&gt;0, P(−u)&lt;0 excludes negative roots; P(s)=−sf(s)&lt;0 and P(k)=m(k−s)&gt;0 guarantee at least one feasible root.</p></td><td><strong>2. Calculation / result</strong><p>undefined</p></td></tr>
<tr><td><strong>3. Method / criterion</strong><p>本页不把“允许三个正根”误写成“已经证明三个共存点”；下一步同时检查 Δ_P 与 s&lt;X&lt;k。||We do not confuse 'up to three positive roots' with 'three feasible coexistence states'; the next step combines Δ_P with s&lt;X&lt;k.</p></td><td><strong>3. Calculation / result</strong><p>undefined</p><details><summary><strong>Mathematical Details: 5.2 — complete model calculation</strong></summary>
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
<tr><td><strong>1. Method / criterion</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Standard cubic discriminant and model-specific root counting (Haque 2011 for ecological context)</a></p><p>代入 a=rα/k、b=−r(α−1/k)、c=m−r、d₀=−dβ/e，得到本模型的 Δ_P；这是我们自己的系数代入，而非文献中现成的弱 Allee 公式。||Substitute a=rα/k, b=−r(α−1/k), c=m−r, d₀=−dβ/e to obtain our Δ_P. This is our coefficient substitution, not a formula inherited for the weak-Allee system.</p></td><td><strong>1. Calculation / result</strong><p>undefined</p></td></tr>
<tr><td><strong>2. Method / criterion</strong><p>结合 5.2 已证明的负根排除和可行区间限制，把判别式转化为 1 或 3 个共存平衡点的结论；Δ=0 留给 5.4 的重数测试。||Combine the no-negative-root argument and feasibility from 5.2 to count one or three coexistence equilibria; Δ=0 proceeds to the multiplicity test in 5.4.</p></td><td><strong>2. Calculation / result</strong><p>undefined</p><details><summary><strong>Mathematical Details: 5.3 — complete model calculation</strong></summary>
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
<tr><td><strong>1. Method / criterion</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Polynomial multiplicity test · model-specific derivation</a></p><p>对原方程的 P 连续求导，使用 P=P'=0 识别二重根；再令 P''=0 得三重根位置 z=(k−1/α)/3，并检查 P'''=6rα/k&gt;0。||Differentiate our P and solve P=P'=0 for double roots. Imposing P''=0 gives z=(k−1/α)/3 and P'''=6rα/k&gt;0.</p></td><td><strong>1. Calculation / result</strong><p>undefined</p></td></tr>
<tr><td><strong>2. Method / criterion</strong><p>若 P(X)=(X−z)²(X−q)·a，虽按重数有三根，坐标 X 只有 z、q 两个取值，故只能得到两个不同的 (X,Y)。三重根只对应一个。||For P(X)=a(X−z)²(X−q), the two distinct X values z and q generate two distinct states (X,Y). A triple root yields only one.</p></td><td><strong>2. Calculation / result</strong><p>undefined</p><details><summary><strong>Mathematical Details: 5.4 — complete model calculation</strong></summary>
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
<tr><td><strong>1. Method / criterion</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Haque (2011) · analytic results checked with numerical examples</a></p><p>对每组示例依次验算 P(X_j)=0、s&lt;X_j&lt;k、Y_j=emX_j/d−β&gt;0，并对照一个单根、二重+单根、三简单根及三重根四类。||For each example verify P(X_j)=0, s&lt;X_j&lt;k and Y_j=emX_j/d−β&gt;0; compare the simple, double-plus-simple, three-simple and triple cases.</p></td><td><strong>1. Calculation / result</strong><p>undefined</p></td></tr>
<tr><td><strong>2. Method / criterion</strong><p>本页完成的是根数及可行性；Slide 06 才追踪参数改变时的根碰撞，Slide 07 才用 D、T 判断 Sink/Saddle/Source。相关名词辨析保留在本步骤的展开说明中。||This page proves root counts and feasibility; Slide 06 tracks root collisions and Slide 07 uses D and T to classify stability. The terminology distinction remains in this step's expanded derivation.</p></td><td><strong>2. Calculation / result</strong><p>undefined</p><details><summary><strong>Mathematical Details: 5.5 — complete model calculation</strong></summary>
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
