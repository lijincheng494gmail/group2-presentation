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

**Read each row horizontally:** the cited mathematical operation on the left is immediately applied to our original-dimensional model on the right. Open the corresponding right cell for the preserved full derivation; generic theory is distinguished from the model-specific proof.

### 4.1 · Locate the critical parameter

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>Kuznetsov's one-parameter bifurcation workflow begins with a simple eigenvalue crossing zero, checks dλ/dm≠0, and then tests branches and nonlinear terms.</p></td><td><strong>1. Substitution / result</strong><p>At E₁=(k,0), λ₁=−r(1+αk)&lt;0 and λ₂=emk/β−d. Solving λ₂=0 yields m_c=dβ/(ek)=2, with λ₂'(m_c)=ek/β&gt;0.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>A zero eigenvalue only locates a candidate critical point; a transcritical classification additionally requires intersecting branches and exchanged stability.</p></td><td><strong>2. Substitution / result</strong><p>We establish these additional conditions by the implicit-branch calculation in 4.2 and the trace–determinant test in 4.3, rather than inferring the bifurcation type from λ₂=0 alone.</p><details><summary><strong>Mathematical Details: 4.1 complete matched derivation</strong></summary>
<p>The original model is</p>
<p><img src="equations/math-902ebebfc2ad.svg" alt="\dot x=xf(x)-\frac{mxy}{\beta+y}, \qquad \dot y=y\left(\frac{emx}{\beta+y}-d\right), \qquad f(x)=r(1-x/k)(1+\alpha x)." /></p>
<p>With <code>m</code> as bifurcation parameter, we fix <code>r,k,\alpha,\beta,e,d</code>. The predation flux is <code>P_{\mathrm{pred}}=mxy/(\beta+y)</code>, and for fixed <code>x,y\gt 0</code>,</p>
<p><img src="equations/math-1aa1d18d946a.svg" alt="\frac{\partial P_{\mathrm{pred}}}{\partial m}=\frac{xy}{\beta+y}&gt;0." /></p>
<p>The Jacobian at a general state is</p>
<p>![J(x,y)=\begin{pmatrix} f(x)+xf'(x)-\dfrac{my}{\beta+y}&amp;-\dfrac{m\beta x}{(\beta+y)^2}\\\[7pt\] \dfrac{emy}{\beta+y}&amp;\dfrac{em\beta x}{(\beta+y)^2}-d \end{pmatrix}.](equations/math-9ce18d60565b.svg)</p>
<p>At <code>E_1=(k,0)</code>, use <code>f(k)=0</code> and <code>f'(k)=-r(1+\alpha k)/k</code>:</p>
<p><img src="equations/math-7a828ba78fbb.svg" alt="J(E_1)=\begin{pmatrix} -r(1+\alpha k)&amp;-mk/\beta\\ 0&amp;emk/\beta-d \end{pmatrix}." /></p>
<p>It is upper triangular, so its diagonal entries are the eigenvalues:</p>
<p><img src="equations/math-5609cef339e3.svg" alt="\lambda_1=-r(1+\alpha k)&lt;0, \qquad \lambda_2=\frac{ek}{\beta}(m-m_c)." /></p>
<p>At <code>m_c</code>, <code>\lambda_2=0</code>, and</p>
<p><img src="equations/math-02cd021e547b.svg" alt="\boxed{\left.\frac{d\lambda_2}{dm}\right|_{m=m_c}=\frac{ek}{\beta}&gt;0.}" /></p>
<p>This is a nonzero-slope eigenvalue crossing (transversality). The crossing alone does not identify the bifurcation type: we must also analyze the second branch and the nonlinear terms.</p>
</details></td></tr>
</tbody>
</table>

### 4.2 · Find the crossing branch

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>Local branch analysis writes an equilibrium condition H(X,m)=0 and checks H_X≠0, allowing a smooth branch by the implicit function theorem.</p></td><td><strong>1. Substitution / result</strong><p>Eliminating Y yields P(X;m)=mX−dβ/e−Xf(X)=0. At (X,m)=(k,m_c), P=0 and P_X=m_c+r(1+αk)&gt;0.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>Implicitly differentiate the equilibrium branch to determine on which side it enters the ecologically feasible region.</p></td><td><strong>2. Substitution / result</strong><p>X'(m_c)=−k/[m_c+r(1+αk)]&lt;0; Y=emX/d−β gives Y'(m_c)=ekr(1+αk)/{d[m_c+r(1+αk)]}&gt;0. Thus Y&gt;0 for m just above m_c.</p><details><summary><strong>Mathematical Details: 4.2 complete matched derivation</strong></summary>
<p>Use <code>(X,Y)</code> for equilibrium coordinates, reserving <code>(x(t),y(t))</code> for trajectories. For the algebraic branch with nonzero predator coordinate, <code>\dot y=0</code> gives</p>
<p><img src="equations/math-1925c8248c2e.svg" alt="\frac{emX}{\beta+Y}=d \quad\Longrightarrow\quad Y=\frac{emX}{d}-\beta." /></p>
<p>Thus <code>\beta+Y=emX/d</code>, and</p>
<p><img src="equations/math-2c9d34186c98.svg" alt="\frac{mXY}{\beta+Y}=\frac{dY}{e}." /></p>
<p>Substitute in <code>\dot x=0</code>:</p>
<p><img src="equations/math-d14676ab1917.svg" alt="Xf(X)-\frac{dY}{e}=0 \quad\Longleftrightarrow\quad P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0." /></p>
<p>Expanding <code>f(X)</code> gives the cubic</p>
<p><img src="equations/math-d21802b6de80.svg" alt="P(X;m)=\frac{r\alpha}{k}X^3 -r\left(\alpha-\frac1k\right)X^2 +(m-r)X-\frac{d\beta}{e}." /></p>
<p>This is the equilibrium polynomial discussed further on Slide 05. Here we consider only the local branch near <code>(k,0)</code>.</p>
<p>At the intersection, <code>P(k;m_c)=0</code> and</p>
<p><img src="equations/math-cfec16af325c.svg" alt="P_X=m-f(X)-Xf'(X)," /></p>
<p><img src="equations/math-6e86975ae190.svg" alt="\boxed{P_X(k;m_c)=m_c+r(1+\alpha k)&gt;0.}" /></p>
<p>By the implicit function theorem, there is a unique smooth local branch <code>X=X(m)</code>. Differentiate <code>P(X(m);m)=0</code>:</p>
<p><img src="equations/math-98a31b78b581.svg" alt="P_X X'(m)+P_m=0,\qquad P_m=X," /></p>
<p><img src="equations/math-4a56616b1455.svg" alt="\boxed{X'(m_c)=-\frac{k}{m_c+r(1+\alpha k)}&lt;0.}" /></p>
<p>For <code>Y(m)=emX(m)/d-\beta</code>,</p>
<p>![Y'(m)=\frac ed\left\[X(m)+mX'(m)\right\],](equations/math-22a49f7ea4e2.svg)</p>
<p>![\boxed{ Y'(m_c)=\frac{ekr(1+\alpha k)} {d\[m_c+r(1+\alpha k)\]}&gt;0. }](equations/math-3097681837f9.svg)</p>
<p>Taylor's theorem gives <code>Y(m)=Y'(m_c)(m-m_c)+O((m-m_c)^2)</code>. Therefore the other branch has <code>Y\lt 0</code> for <code>m\lt m_c</code> and <code>Y\gt 0</code> for <code>m\gt m_c</code>, sufficiently close to the threshold.</p>
<p>Negative predator density is an algebraic continuation outside the ecologically feasible state space. Since <code>\beta+Y=\beta\gt 0</code> at the intersection, this local continuation does not encounter the denominator singularity.</p>
</details></td></tr>
</tbody>
</table>

### 4.3 · Verify the exchange of stability

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>A bifurcation classification evaluates the Jacobian along both branches; the intersection of curves alone does not establish an exchange of stability.</p></td><td><strong>1. Substitution / result</strong><p>Along the prey-only branch λ₂=(ek/β)(m−m_c), so E₁ changes from sink to saddle.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>Use T=tr(J) and D=det(J): T&lt;0,D&gt;0 gives a sink, whereas D&lt;0 gives a saddle.</p></td><td><strong>2. Substitution / result</strong><p>On the other branch T=Xf'(X)−dY/(β+Y), D=dY P_X/(β+Y). Near the crossing T&lt;0, P_X&gt;0 and β+Y&gt;0, so the sign of Y controls D and the stability changes opposite to E₁.</p><details><summary><strong>Mathematical Details: 4.3 complete matched derivation</strong></summary>
<p>Along the nonzero-predator equilibrium branch <code>(X,Y)</code>,</p>
<p><img src="equations/math-70ec9444ded0.svg" alt="\frac{emX}{\beta+Y}=d, \qquad f(X)=\frac{mY}{\beta+Y}." /></p>
<p>These equilibrium identities simplify the general Jacobian:</p>
<p>![\boxed{ J(E_c)=\begin{pmatrix} Xf'(X)&amp;-\dfrac{d\beta}{e(\beta+Y)}\\\[8pt\] \dfrac{dY}{X}&amp;-\dfrac{dY}{\beta+Y} \end{pmatrix}. }](equations/math-efed82ecfa60.svg)</p>
<p>Its trace is</p>
<p><img src="equations/math-f85f2d6b71bc.svg" alt="T=\operatorname{tr}J=Xf'(X)-\frac{dY}{\beta+Y}." /></p>
<p>As <code>(X,Y)\to(k,0)</code>,</p>
<p><img src="equations/math-a416fb068ecd.svg" alt="T\to kf'(k)=-r(1+\alpha k)&lt;0," /></p>
<p>so the trace remains negative near the threshold. The determinant is</p>
<p>![\begin{aligned} D&amp;=\det J\\ &amp;=-\frac{dXYf'(X)}{\beta+Y} +\frac{d^2\beta Y}{eX(\beta+Y)}\\ &amp;=\frac{dY}{\beta+Y}\left\[\frac{d\beta}{eX}-Xf'(X)\right\]. \end{aligned}](equations/math-27b46dc0e576.svg)</p>
<p>The equilibrium identity <code>f(X)=m-d\beta/(eX)</code> gives</p>
<p><img src="equations/math-7e889a7f2f4b.svg" alt="P_X=m-f(X)-Xf'(X) =\frac{d\beta}{eX}-Xf'(X)." /></p>
<p>Therefore</p>
<p><img src="equations/math-9a08b772a85b.svg" alt="\boxed{D=\frac{dY}{\beta+Y}P_X(X;m).}" /></p>
<p>With <code>P_X\gt 0</code> and <code>\beta+Y\gt 0</code> near the threshold, <code>\mathrm{sgn}D=\mathrm{sgn}Y</code>. In two dimensions the characteristic equation is</p>
<p><img src="equations/math-4b9d91a4ff7d.svg" alt="\lambda^2-T\lambda+D=0." /></p>
<p>• For <code>D\lt 0</code>, the two real eigenvalues have opposite signs: saddle.</p>
<p>• For <code>T\lt 0</code> and <code>D\gt 0</code>, both eigenvalues have negative real parts: sink.</p>
<p>Hence the nonzero-predator branch changes from a saddle to a sink while the prey-only branch changes from a sink to a saddle.</p>
</details></td></tr>
</tbody>
</table>

### 4.4 · Check the nonlinear terms on a centre manifold

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>Kuznetsov's zero-eigenvalue normal form translates to the critical equilibrium, solves the centre-manifold invariance equation, and isolates the first nonzero terms.</p></td><td><strong>1. Substitution / result</strong><p>Translate only u=x−k, v=y and μ=m−m_c (no nondimensionalization). Then v̇=bμv−cv²+higher terms, b=ek/β&gt;0, c=(d/β)(1+m_c/[r(1+αk)])&gt;0.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>The normal form has local branches v=0 and v≈(b/c)μ; they intersect at μ=0 and exchange stability in the critical direction.</p></td><td><strong>2. Substitution / result</strong><p>Our b/c matches the independent Y'(m_c) from 4.2, cross-checking the same transcritical bifurcation by two methods.</p><details><summary><strong>Mathematical Details: 4.4 complete matched derivation</strong></summary>
<p><strong>Reading the diagram.</strong> The horizontal axis is the parameter <code>m</code> and the vertical axis is the equilibrium predator coordinate <code>Y</code>, <strong>not</strong> the time-dependent trajectory <code>y(t)</code>. The horizontal branch <code>Y=0</code> is <code>E_1</code>; the other branch has local slope <code>Y'(m_c)\gt 0</code>. Solid segments are sinks, dashed segments are saddles, and <code>Y\lt 0</code> is an ecologically infeasible mathematical continuation. The slide's <code>m=1.9</code> and <code>m=2.1</code> lie on opposite sides of the threshold. The fixed parameters are given below and the curve is computed from the equilibrium polynomial.</p>
<p><strong>Exact parameters for Figure 4.1.</strong> The report fixes</p>
<p><img src="equations/math-f89b92eba821.svg" alt="(r,k,\alpha,\beta,e,d) =\left(2,3,\frac23,5,\frac53,2\right)." /></p>
<p>Hence <code>m_c=2</code> and <code>a=r(1+\alpha k)=6</code>. The polynomial is</p>
<p><img src="equations/math-de5c765319b1.svg" alt="P(X;m)=\frac49X^3-\frac23X^2+(m-2)X-6." /></p>
<p>For each <code>m</code> near <code>2</code>, select the root close to <code>X=3</code> and recover <code>Y=5mX/6-5</code>. The computed slope agrees with <code>X'(2)=-3/8</code> and <code>Y'(2)=15/8</code>.</p>
<p><strong>Why nonlinear analysis is useful.</strong> At <code>m=m_c</code>, the prey-only Jacobian has eigenvalues <code>-a</code> and <code>0</code>, where</p>
<p><img src="equations/math-b6ef6648d53d.svg" alt="a=r(1+\alpha k)&gt;0." /></p>
<p>The zero eigenvalue makes linearisation inconclusive in one direction. Introduce only shifted local coordinates,</p>
<p><img src="equations/math-5974f8df1208.svg" alt="u=x-k,\qquad v=y,\qquad \mu=m-m_c." /></p>
<p>This is a coordinate translation, <strong>not nondimensionalisation</strong>. No time or population variable is rescaled.</p>
<p>At <code>\mu=0</code>, the zero-eigenvalue direction satisfies</p>
<p><img src="equations/math-1fb9e273d6c5.svg" alt="-au-\frac{m_ck}{\beta}v=0, \qquad u=-\frac{m_ck}{a\beta}v." /></p>
<p>The local center manifold is tangent to this line. Substitute its leading-order relation into the Taylor expansion of the predator equation:</p>
<p><img src="equations/math-4a24a079c984.svg" alt="\begin{aligned} \dot v &amp;=\frac{ek}{\beta}\mu v +\frac{em_c}{\beta}uv -\frac d\beta v^2 +\text{higher-order terms}\\ &amp;=b\mu v-cv^2+\text{higher-order terms}, \end{aligned}" /></p>
<p>where</p>
<p><img src="equations/math-4397f1136118.svg" alt="\boxed{ b=\frac{ek}{\beta}&gt;0, \qquad c=\frac d\beta\left(1+\frac{m_c}{a}\right)&gt;0. }" /></p>
<p>The leading-order equation <code>\dot v=v(b\mu-cv)</code> has two equilibrium branches:</p>
<p><img src="equations/math-a6d20b864f73.svg" alt="v_1=0, \qquad v_2=\frac bc\mu." /></p>
<p>The one-dimensional derivatives of its right-hand side at these branches are <code>b\mu</code> and <code>-b\mu</code>, so their stability changes in opposite directions as <code>\mu</code> crosses zero. The transverse eigenvalue remains negative, consistent with the two-dimensional sink/saddle classification.</p>
<p>Also,</p>
<p>![\frac bc =\frac{ekr(1+\alpha k)}{d\[m_c+r(1+\alpha k)\]} =Y'(m_c).](equations/math-cc5d97d1adf6.svg)</p>
<p>Thus the center-manifold leading-order result agrees with the branch slope obtained independently through implicit differentiation in Section 4.2.</p>
<p>At <code>\mu=0</code> and sufficiently small <code>v\gt 0</code>, the leading nonlinear term is <code>-cv^2\lt 0</code>. A zero linear eigenvalue <strong>does not mean predator density stays constant</strong>, in agreement with the extinction result at equality on Slide 03.</p>
<hr/>
<p><strong>Source correspondence:</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">*Report_Group2_v9*</a>, Theorem 3.2(iii), its centre-manifold proof, and Section 4.1.1 (Figure 1). The graph uses the original model parameters. <a href="figures/transcritical-branches.py">Reproduce Figure 4.1</a> with Python, NumPy and Matplotlib; the script writes an SVG beside itself.</p>
</details></td></tr>
</tbody>
</table>


---

[Previous：Slide 03](../Detailed%20Explanation%20for%20Slide%2003/README_EN.md) · [Next：Slide 05](../Detailed%20Explanation%20for%20Slide%2005/README_EN.md)

**Equation source:** [complete LaTeX](equations/source.json) · [SVG renderer](../scripts/render_equations.mjs). The vector formulas remain readable inside expanded notes.

**Report source:** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [Source materials and reproduction](../references/README.md)
