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

Both columns contain expandable mathematical details. The left follows the actual source equations and theorem locations; the right retains the full calculations for our model. Intermediate algebra added to explain a source is identified where it is used.

### 4.1 · Locate the critical parameter

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), Lemma 3.2.2(i)–(ii).</strong> Critical matrix, simple zero eigenvalue and crossing speed.</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>Source and object being tracked</h4>
<p><strong>Haque (2011), Lemma 3.2.2(i)–(ii), printed pp. 3–4.</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">Paper</a>. The source varies consumption <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> while keeping the other parameters fixed:</p>
<p><img src="equations/math-40b7931ef585.svg" alt="\dot x=rx(1-x/k)-\frac{mxy}{ax+by+c},\qquad
\dot y=\frac{emxy}{ax+by+c}-dy-hy^2." /></p>
<p>We expand the lemma's boundary calculation and write <img src="equations/inline-63067773b0e6.svg" alt="q_0=ak+c" align="middle" /> for the source boundary denominator.</p>
<h4>Step 1: verify the persistent equilibrium branch</h4>
<p>Substitution shows that both right-hand sides vanish at <img src="equations/inline-d200f798e496.svg" alt="(k,0)" align="middle" /> for every <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" />. Thus</p>
<p><img src="equations/math-9e3067cab542.svg" alt="E_1(m)=(k,0)" /></p>
<p>is a persistent equilibrium branch. The question is how its stability changes and how another branch meets it.</p>
<h4>Step 2: substitute into the actual Jacobian</h4>
<p>The prey-growth derivative at <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" /> is <img src="equations/inline-1e1caaf8cf28.svg" alt="-r" align="middle" /> and the predator derivative of the loss is <img src="equations/inline-6aae325bae52.svg" alt="mk/q_0" align="middle" />. The factor <img src="equations/inline-a1fce4363854.svg" alt="y" align="middle" /> in the predator equation makes the lower-left entry zero:</p>
<p><img src="equations/math-4e6bbb6809a6.svg" alt="J(E_1;m)=\begin{pmatrix}-r&amp;-mk/q_0\\0&amp;emk/q_0-d\end{pmatrix}." /></p>
<p>Consequently</p>
<p><img src="equations/math-83b146352d2a.svg" alt="\det(\lambda I-J)=(\lambda+r)(\lambda-emk/q_0+d)." /></p>
<h4>Step 3: solve the zero-eigenvalue condition</h4>
<p>The first eigenvalue remains <img src="equations/inline-4a48b607fb00.svg" alt="-r&lt;0" align="middle" />. The second vanishes precisely when</p>
<p><img src="equations/math-d9c07ce59c65.svg" alt="\frac{emk}{q_0}-d=0\iff m=m_0:=\frac{dq_0}{ek}." /></p>
<p>This is the source threshold <img src="equations/inline-c534a2350bc1.svg" alt="m^{[tc]}" align="middle" />. At this value,</p>
<p><img src="equations/math-5a166f0ba39b.svg" alt="J_0=\begin{pmatrix}-r&amp;-d/e\\0&amp;0\end{pmatrix},\qquad
\operatorname{tr}J_0=-r\ne0,\quad\det J_0=0." /></p>
<p>There is one center direction and one exponentially decaying direction, rather than two simultaneously critical directions.</p>
<h4>Step 4: verify an actual parameter crossing</h4>
<p>Writing <img src="equations/inline-48b2bed882b9.svg" alt="\mu=m-m_0" align="middle" /> gives</p>
<p><img src="equations/math-9ccd33617faf.svg" alt="\lambda_{\rm inv}(m)=\frac{ek}{q_0}\mu,\qquad
\frac{d\lambda_{\rm inv}}{dm}=\frac{ek}{q_0}&gt;0." /></p>
<p>Both eigenvalues are negative for <img src="equations/inline-df3363db68aa.svg" alt="\mu&lt;0" align="middle" />, while their signs are opposite for <img src="equations/inline-342ea2f0e679.svg" alt="\mu&gt;0" align="middle" />. This establishes the change from sink to saddle on the boundary branch. The source then checks parameter and second directional derivatives to identify a transcritical bifurcation; the full calculation appears in 4.4.</p>

</details>
</td>
<td width="50%" valign="top">
<p>At E₁=(k,0), λ₁=−r(1+αk)&lt;0 and λ₂=emk/β−d. Solving λ₂=0 yields m_c=dβ/(ek)=2, with λ₂'(m_c)=ek/β&gt;0. We establish these additional conditions by the implicit-branch calculation in 4.2 and the trace–determinant test in 4.3, rather than inferring the bifurcation type from λ₂=0 alone.</p>
<details><summary><strong>Mathematical Details: 4.1 complete matched derivation</strong></summary>
<p>The original model is</p>
<p><img src="equations/math-902ebebfc2ad.svg" alt="\dot x=xf(x)-\frac{mxy}{\beta+y}, \qquad \dot y=y\left(\frac{emx}{\beta+y}-d\right), \qquad f(x)=r(1-x/k)(1+\alpha x)."></p>
<p>With <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> as bifurcation parameter, we fix <img src="equations/inline-5820d77a0bb1.svg" alt="r,k,\alpha,\beta,e,d" align="middle" />. The predation flux is <img src="equations/inline-70ae43217db2.svg" alt="P_{\mathrm{pred}}=mxy/(\beta+y)" align="middle" />, and for fixed <img src="equations/inline-e897f540c699.svg" alt="x,y\gt 0" align="middle" />,</p>
<p><img src="equations/math-1aa1d18d946a.svg" alt="\frac{\partial P_{\mathrm{pred}}}{\partial m}=\frac{xy}{\beta+y}&gt;0."></p>
<p>The Jacobian at a general state is</p>
<p><img src="equations/math-9ce18d60565b.svg" alt="Mathematical formula" /></p>
<p>At <img src="equations/inline-b26291347a4f.svg" alt="E_1=(k,0)" align="middle" />, use <img src="equations/inline-d0b78ba8a207.svg" alt="f(k)=0" align="middle" /> and <img src="equations/inline-f87de6be9b24.svg" alt="f&#x27;(k)=-r(1+\alpha k)/k" align="middle" />:</p>
<p><img src="equations/math-7a828ba78fbb.svg" alt="J(E_1)=\begin{pmatrix} -r(1+\alpha k)&amp;-mk/\beta\\ 0&amp;emk/\beta-d \end{pmatrix}."></p>
<p>It is upper triangular, so its diagonal entries are the eigenvalues:</p>
<p><img src="equations/math-5609cef339e3.svg" alt="\lambda_1=-r(1+\alpha k)&lt;0, \qquad \lambda_2=\frac{ek}{\beta}(m-m_c)."></p>
<p>At <img src="equations/inline-8eb29501a011.svg" alt="m_c" align="middle" />, <img src="equations/inline-c89eedf67af3.svg" alt="\lambda_2=0" align="middle" />, and</p>
<p><img src="equations/math-02cd021e547b.svg" alt="\boxed{\left.\frac{d\lambda_2}{dm}\right|_{m=m_c}=\frac{ek}{\beta}&gt;0.}"></p>
<p>This is a nonzero-slope eigenvalue crossing (transversality). The crossing alone does not identify the bifurcation type: we must also analyze the second branch and the nonlinear terms.</p>
</details>
</td>
</tr></tbody>
</table>

### 4.2 · Find the crossing branch

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), Eq. (2.1), Lemma 3.2.2(ii).</strong> Expanded implicit differentiation of the source branch and its feasible side.</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>Recover the second branch from the source equations</h4>
<p><strong>Haque (2011), Eq. (2.1), §3.1.1 and Lemma 3.2.2(ii).</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">Paper</a>. The source identifies a transcritical bifurcation through Sotomayor's conditions. Here we expand the branch differentiation from those same equations to match our calculation on the right.</p>
<p>Let the nonzero-predator branch be <img src="equations/inline-f2b2191ce3f9.svg" alt="(X(m),Y(m))" align="middle" />. Dividing the equilibrium equations by the respective densities gives</p>
<p><img src="equations/math-fae0697aa1f1.svg" alt="H_1=r(1-X/k)-\frac{mY}{aX+bY+c}=0," /></p>
<p><img src="equations/math-2f6eca2354c2.svg" alt="H_2=\frac{emX}{aX+bY+c}-d-hY=0." /></p>
<p>Both expressions remain smooth at <img src="equations/inline-3c2f1a616ac2.svg" alt="(k,0,m_0)" align="middle" /> and can therefore describe the crossing algebraic branch there.</p>
<h4>Step 1: compute every first derivative at the intersection</h4>
<p>For <img src="equations/inline-63067773b0e6.svg" alt="q_0=ak+c" align="middle" /> and <img src="equations/inline-1fb4ab2781f9.svg" alt="m_0=dq_0/(ek)" align="middle" />,</p>
<p><img src="equations/math-adc882db9a50.svg" alt="\begin{array}{lll}
H_{1X}=-r/k,&amp;H_{1Y}=-m_0/q_0,&amp;H_{1m}=0,\\
H_{2X}=d c/(kq_0),&amp;H_{2Y}=-db/q_0-h,&amp;H_{2m}=ek/q_0.
\end{array}" /></p>
<p>For example, <img src="equations/inline-73f6ab2fc360.svg" alt="H_{2X}=em_0(Q-aX)/Q^2=em_0c/q_0^2=dc/(kq_0)" align="middle" />. These are partial derivatives; the parameter dependence of the equilibrium coordinates enters through the chain rule below.</p>
<h4>Step 2: verify the implicit-function hypothesis</h4>
<p>Define</p>
<p><img src="equations/math-af3c0c146e1d.svg" alt="B=\frac{ek}{q_0}&gt;0,\qquad C=h+\frac{db}{q_0}+\frac{d^2c}{er kq_0}&gt;0." /></p>
<p>Then</p>
<p><img src="equations/math-64046f1abf41.svg" alt="\det\frac{\partial(H_1,H_2)}{\partial(X,Y)}
=\frac r k\left(h+\frac{db}{q_0}\right)+\frac{m_0dc}{kq_0^2}
=\frac r k C&gt;0." /></p>
<p>The equilibrium equations therefore define a unique smooth algebraic branch through the intersection.</p>
<h4>Step 3: differentiate the branch coordinates</h4>
<p>Differentiating <img src="equations/inline-aca260225c34.svg" alt="H_i(X(m),Y(m),m)=0" align="middle" /> gives, at <img src="equations/inline-335b5e6f91a8.svg" alt="m_0" align="middle" />,</p>
<p><img src="equations/math-d10b58e76d85.svg" alt="-\frac r kX&#x27;-\frac{m_0}{q_0}Y&#x27;=0,
\qquad \frac{dc}{kq_0}X&#x27;-\left(\frac{db}{q_0}+h\right)Y&#x27;+B=0." /></p>
<p>The first equation yields</p>
<p><img src="equations/math-aec85cfec5a4.svg" alt="X&#x27;=-\frac{m_0k}{rq_0}Y&#x27;=-\frac d{er}Y&#x27;." /></p>
<p>Substitution into the second gives <img src="equations/inline-2eeca5995700.svg" alt="-CY&#x27;+B=0" align="middle" />, so</p>
<p><img src="equations/math-5d52b5c6de6e.svg" alt="Y&#x27;(m_0)=\frac BC&gt;0,\qquad X&#x27;(m_0)=-\frac d{er}\frac BC&lt;0." /></p>
<h4>Step 4: determine the feasible side</h4>
<p><img src="equations/math-57f50332f578.svg" alt="Y(m)=\frac BC(m-m_0)+O((m-m_0)^2)," /></p>
<p><img src="equations/math-a40e72f83f81.svg" alt="X(m)=k-\frac d{er}\frac BC(m-m_0)+O((m-m_0)^2)." /></p>
<p>Near the threshold, the <img src="equations/inline-fd974e664268.svg" alt="m&gt;m_0" align="middle" /> side has <img src="equations/inline-4f47dc42aadc.svg" alt="Y&gt;0" align="middle" /> and <img src="equations/inline-4cd7511fc6fc.svg" alt="X&lt;k" align="middle" />; the other extension has <img src="equations/inline-57826b549c32.svg" alt="Y&lt;0" align="middle" />. The algebraic continuation exists on both sides, while population feasibility selects its nonnegative part. The right column repeats the actual differentiation for our denominator and growth function.</p>

</details>
</td>
<td width="50%" valign="top">
<p>Eliminating Y yields P(X;m)=mX−dβ/e−Xf(X)=0. At (X,m)=(k,m_c), P=0 and P_X=m_c+r(1+αk)&gt;0. X'(m_c)=−k/[m_c+r(1+αk)]&lt;0; Y=emX/d−β gives Y'(m_c)=ekr(1+αk)/{d[m_c+r(1+αk)]}&gt;0. Thus Y&gt;0 for m just above m_c.</p>
<details><summary><strong>Mathematical Details: 4.2 complete matched derivation</strong></summary>
<p>Use <code>(X,Y)</code> for equilibrium coordinates, reserving <code>(x(t),y(t))</code> for trajectories. For the algebraic branch with nonzero predator coordinate, <img src="equations/inline-9ffdceff0469.svg" alt="\dot y=0" align="middle" /> gives</p>
<p><img src="equations/math-1925c8248c2e.svg" alt="\frac{emX}{\beta+Y}=d \quad\Longrightarrow\quad Y=\frac{emX}{d}-\beta."></p>
<p>Thus <img src="equations/inline-50f047e8152f.svg" alt="\beta+Y=emX/d" align="middle" />, and</p>
<p><img src="equations/math-2c9d34186c98.svg" alt="\frac{mXY}{\beta+Y}=\frac{dY}{e}."></p>
<p>Substitute in <img src="equations/inline-76a1a8765f27.svg" alt="\dot x=0" align="middle" />:</p>
<p><img src="equations/math-d14676ab1917.svg" alt="Xf(X)-\frac{dY}{e}=0 \quad\Longleftrightarrow\quad P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0."></p>
<p>Expanding <img src="equations/inline-d1c64b27ac19.svg" alt="f(X)" align="middle" /> gives the cubic</p>
<p><img src="equations/math-d21802b6de80.svg" alt="P(X;m)=\frac{r\alpha}{k}X^3 -r\left(\alpha-\frac1k\right)X^2 +(m-r)X-\frac{d\beta}{e}."></p>
<p>This is the equilibrium polynomial discussed further on Slide 05. Here we consider only the local branch near <code>(k,0)</code>.</p>
<p>At the intersection, <img src="equations/inline-131e4ec571e1.svg" alt="P(k;m_c)=0" align="middle" /> and</p>
<p><img src="equations/math-cfec16af325c.svg" alt="P_X=m-f(X)-Xf'(X),"></p>
<p><img src="equations/math-6e86975ae190.svg" alt="\boxed{P_X(k;m_c)=m_c+r(1+\alpha k)&gt;0.}"></p>
<p>By the implicit function theorem, there is a unique smooth local branch <img src="equations/inline-568d3f706f7f.svg" alt="X=X(m)" align="middle" />. Differentiate <img src="equations/inline-6de4e2017558.svg" alt="P(X(m);m)=0" align="middle" />:</p>
<p><img src="equations/math-98a31b78b581.svg" alt="P_X X'(m)+P_m=0,\qquad P_m=X,"></p>
<p><img src="equations/math-4a56616b1455.svg" alt="\boxed{X'(m_c)=-\frac{k}{m_c+r(1+\alpha k)}&lt;0.}"></p>
<p>For <img src="equations/inline-0d7cdc03800e.svg" alt="Y(m)=emX(m)/d-\beta" align="middle" />,</p>
<p><img src="equations/math-22a49f7ea4e2.svg" alt="Mathematical formula" /></p>
<p><img src="equations/math-3097681837f9.svg" alt="Mathematical formula" /></p>
<p>Taylor's theorem gives <img src="equations/inline-1de0404038dd.svg" alt="Y(m)=Y&#x27;(m_c)(m-m_c)+O((m-m_c)^2)" align="middle" />. Therefore the other branch has <img src="equations/inline-8d2629477a3b.svg" alt="Y\lt 0" align="middle" /> for <img src="equations/inline-aa72765eca1c.svg" alt="m\lt m_c" align="middle" /> and <img src="equations/inline-101e2f8f84da.svg" alt="Y\gt 0" align="middle" /> for <img src="equations/inline-560926235dfa.svg" alt="m\gt m_c" align="middle" />, sufficiently close to the threshold.</p>
<p>Negative predator density is an algebraic continuation outside the ecologically feasible state space. Since <img src="equations/inline-be254928b2fd.svg" alt="\beta+Y=\beta\gt 0" align="middle" /> at the intersection, this local continuation does not encounter the denominator singularity.</p>
</details>
</td>
</tr></tbody>
</table>

### 4.3 · Verify the exchange of stability

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), Lemma 3.2.2.</strong> Source Jacobian and center coefficient give opposite critical eigenvalue signs on the two branches.</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>Compute the stability exchange in the source model</h4>
<p><strong>Haque (2011), Lemma 3.2.2 and the Jacobian analysis in §3.2.3.</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">Paper</a>. The steps below expand the eigenvalue calculation on the crossing branches of the actual source equations. Keep the definitions of <img src="equations/inline-97dbd4f266f6.svg" alt="q_0,B,C,m_0" align="middle" />.</p>
<h4>Step 1: boundary-branch eigenvalues are exact</h4>
<p><img src="equations/math-705d363df918.svg" alt="E_1(m)=(k,0),\qquad \lambda_s=-r,
\quad\lambda_c=B\mu,\quad\mu=m-m_0." /></p>
<p>The boundary branch changes from sink to saddle as <img src="equations/inline-492247e1bab1.svg" alt="\mu" align="middle" /> becomes positive.</p>
<h4>Step 2: simplify the source coexistence Jacobian</h4>
<p>Write <img src="equations/inline-009991db8c0d.svg" alt="Q_*=aX+bY+c" align="middle" />. The equilibrium relations are</p>
<p><img src="equations/math-41719ccb05f6.svg" alt="r(1-X/k)=\frac{mY}{Q_*},\qquad \frac{emX}{Q_*}=d+hY." /></p>
<p>Substitution into the general Jacobian cancels the corresponding net-growth terms:</p>
<p><img src="equations/math-474b8e0fdad5.svg" alt="J_*=\begin{pmatrix}
-rX/k+amXY/Q_*^2&amp;-mX(aX+c)/Q_*^2\\
emY(bY+c)/Q_*^2&amp;-bemXY/Q_*^2-hY
\end{pmatrix}." /></p>
<p>Its trace is</p>
<p><img src="equations/math-07828837b900.svg" alt="T_*=-\frac{rX}{k}+\frac{mXY(a-eb)}{Q_*^2}-hY." /></p>
<p>Since <img src="equations/inline-014e52b24688.svg" alt="X\to k,Y\to0" align="middle" />, the trace tends to <img src="equations/inline-4a48b607fb00.svg" alt="-r&lt;0" align="middle" />. The transverse direction therefore remains contracting near the crossing.</p>
<h4>Step 3: differentiate the center dynamics along the second branch</h4>
<p>The source-equation calculation in 4.4 gives, in original time,</p>
<p><img src="equations/math-0d240416f73b.svg" alt="\dot v=v(B\mu-Cv)+O(\mu^2v+|\mu|v^2+|v|^3)." /></p>
<p>The second branch is <img src="equations/inline-0a6ebb0ef516.svg" alt="v_*(\mu)=B\mu/C+O(\mu^2)" align="middle" />. Its scalar derivative is</p>
<p><img src="equations/math-074f4b0f1718.svg" alt="\partial_v\dot v\big|_{v_*}
=B\mu-2C\left(\frac BC\mu\right)+O(\mu^2)
=-B\mu+O(\mu^2)." /></p>
<p>The transverse eigenvalue is <img src="equations/inline-496e74de615e.svg" alt="-r+O(\mu)" align="middle" />. Consequently</p>
<p><img src="equations/math-bf0c4f03785c.svg" alt="T_*=-r+O(\mu)&lt;0,\qquad D_*=rB\mu+O(\mu^2)." /></p>
<h4>Step 4: compare the two branches</h4>
<table>
<thead>
<tr>
<th>Parameter side</th>
<th>Boundary branch</th>
<th>Nonzero-predator algebraic branch</th>
</tr>
</thead>
<tbody>
<tr>
<td><img src="equations/inline-df3363db68aa.svg" alt="\mu&lt;0" align="middle" /></td>
<td>both eigenvalues negative: sink</td>
<td>opposite signs: saddle; <img src="equations/inline-57826b549c32.svg" alt="Y&lt;0" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-342ea2f0e679.svg" alt="\mu&gt;0" align="middle" /></td>
<td>opposite signs: saddle</td>
<td>both negative: sink; <img src="equations/inline-4f47dc42aadc.svg" alt="Y&gt;0" align="middle" /></td>
</tr>
</tbody>
</table>
<p>The critical-direction signs are <img src="equations/inline-537ea07bece4.svg" alt="B\mu" align="middle" /> and <img src="equations/inline-6c9dbf9c8a31.svg" alt="-B\mu" align="middle" /> to leading order. This is the actual stability exchange. Our right-hand calculation obtains the corresponding result from exact trace and determinant identities.</p>

</details>
</td>
<td width="50%" valign="top">
<p>Along the prey-only branch λ₂=(ek/β)(m−m_c), so E₁ changes from sink to saddle. On the other branch T=Xf'(X)−dY/(β+Y), D=dY P_X/(β+Y). Near the crossing T&lt;0, P_X&gt;0 and β+Y&gt;0, so the sign of Y controls D and the stability changes opposite to E₁.</p>
<details><summary><strong>Mathematical Details: 4.3 complete matched derivation</strong></summary>
<p>Along the nonzero-predator equilibrium branch <code>(X,Y)</code>,</p>
<p><img src="equations/math-70ec9444ded0.svg" alt="\frac{emX}{\beta+Y}=d, \qquad f(X)=\frac{mY}{\beta+Y}."></p>
<p>These equilibrium identities simplify the general Jacobian:</p>
<p><img src="equations/math-efed82ecfa60.svg" alt="Mathematical formula" /></p>
<p>Its trace is</p>
<p><img src="equations/math-f85f2d6b71bc.svg" alt="T=\operatorname{tr}J=Xf'(X)-\frac{dY}{\beta+Y}."></p>
<p>As <img src="equations/inline-55a17cdb1f0d.svg" alt="(X,Y)\to(k,0)" align="middle" />,</p>
<p><img src="equations/math-a416fb068ecd.svg" alt="T\to kf'(k)=-r(1+\alpha k)&lt;0,"></p>
<p>so the trace remains negative near the threshold. The determinant is</p>
<p><img src="equations/math-27b46dc0e576.svg" alt="Mathematical formula" /></p>
<p>The equilibrium identity <img src="equations/inline-a45341ae579e.svg" alt="f(X)=m-d\beta/(eX)" align="middle" /> gives</p>
<p><img src="equations/math-7e889a7f2f4b.svg" alt="P_X=m-f(X)-Xf'(X) =\frac{d\beta}{eX}-Xf'(X)."></p>
<p>Therefore</p>
<p><img src="equations/math-9a08b772a85b.svg" alt="\boxed{D=\frac{dY}{\beta+Y}P_X(X;m).}"></p>
<p>With <img src="equations/inline-39a62b85a29f.svg" alt="P_X\gt 0" align="middle" /> and <img src="equations/inline-b086cfef9566.svg" alt="\beta+Y\gt 0" align="middle" /> near the threshold, <img src="equations/inline-f485a84f1746.svg" alt="\mathrm{sgn}D=\mathrm{sgn}Y" align="middle" />. In two dimensions the characteristic equation is</p>
<p><img src="equations/math-4b9d91a4ff7d.svg" alt="\lambda^2-T\lambda+D=0."></p>
<p>• For <img src="equations/inline-a4db25841358.svg" alt="D\lt 0" align="middle" />, the two real eigenvalues have opposite signs: saddle.</p>
<p>• For <img src="equations/inline-48e595890bca.svg" alt="T\lt 0" align="middle" /> and <img src="equations/inline-3369ee2bf3bb.svg" alt="D\gt 0" align="middle" />, both eigenvalues have negative real parts: sink.</p>
<p>Hence the nonzero-predator branch changes from a saddle to a sink while the prey-only branch changes from a sink to a saddle.</p>
</details>
</td>
</tr></tbody>
</table>

### 4.4 · Check the nonlinear terms on a centre manifold

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), Lemma 3.2.2(ii), Appendix A.1.</strong> Actual eigenvectors and three projections, explicit coefficients and the resulting center equation.</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>Which quantities does the source actually test?</h4>
<p><strong>Haque (2011), Lemma 3.2.2(ii), printed p. 4; directional-derivative notation in Appendix A.1.</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">Paper</a>. The source applies Sotomayor's transcritical conditions using the projected parameter, mixed and second directional derivatives. We make its nonzero coefficients explicit.</p>
<h4>Step 1: solve and normalize the zero eigenvectors</h4>
<p>At <img src="equations/inline-b37a9869e150.svg" alt="m_0=d(ak+c)/(ek)" align="middle" />,</p>
<p><img src="equations/math-1f8ae4ae95ee.svg" alt="J_0=\begin{pmatrix}-r&amp;-d/e\\0&amp;0\end{pmatrix}." /></p>
<p>Solving <img src="equations/inline-40143fe61bec.svg" alt="J_0q=0,J_0^Tp=0" align="middle" /> allows the choice</p>
<p><img src="equations/math-ae353d48a0e8.svg" alt="q=\begin{pmatrix}-d/(er)\\1\end{pmatrix},\qquad
p=\begin{pmatrix}0\\1\end{pmatrix},\qquad p^Tq=1." /></p>
<p>The center tangent therefore combines a unit predator displacement with prey displacement <img src="equations/inline-5bc608c0b891.svg" alt="-d/(er)" align="middle" />. The left vector extracts the critical component of the second equation.</p>
<h4>Step 2: compute the parameter derivative</h4>
<p>For <img src="equations/inline-2c64c33826fb.svg" alt="F=(F_1,F_2)^T" align="middle" />,</p>
<p><img src="equations/math-6612fad4331a.svg" alt="F_m(x,y)=\begin{pmatrix}-xy/Q\\exy/Q\end{pmatrix},\qquad Q=ax+by+c." /></p>
<p>Since <img src="equations/inline-c49641d768f5.svg" alt="y=0" align="middle" /> at <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" />,</p>
<p><img src="equations/math-4582823e2819.svg" alt="p^TF_m(E_1,m_0)=0." /></p>
<p>There is no fold-type constant parameter forcing: the original boundary equilibrium persists for every parameter value.</p>
<h4>Step 3: compute the mixed derivative</h4>
<p><img src="equations/math-9cbb9aae397a.svg" alt="D F_m(E_1)=\begin{pmatrix}0&amp;-k/q_0\\0&amp;ek/q_0\end{pmatrix},\qquad q_0=ak+c," /></p>
<p>so</p>
<p><img src="equations/math-27bff17ba5e3.svg" alt="p^T D F_m(E_1)q=\frac{ek}{q_0}=:B&gt;0." /></p>
<p>The printed projection in Lemma 3.2.2(ii) omits a factor <img src="equations/inline-3f79bb7b435b.svg" alt="e" align="middle" />. Direct differentiation of Eq. (2.1), displayed above, retains that conversion efficiency; its positivity leaves the source nonzero-sign conclusion unchanged. This is exactly the eigenvalue crossing speed found in 4.1.</p>
<h4>Step 4: evaluate the second directional derivative</h4>
<p>Translate <img src="equations/inline-7b7d8f61b5a6.svg" alt="x=k+u,y=v,m=m_0+\mu" align="middle" />. The source predator per-capita growth becomes</p>
<p><img src="equations/math-a56a2c3b28b7.svg" alt="g(u,v,\mu)=\frac{e(m_0+\mu)(k+u)}{q_0+au+bv}-d-hv." /></p>
<p>At the origin,</p>
<p><img src="equations/math-afc777b6ea4a.svg" alt="g_\mu=B,\qquad g_u=\frac{dc}{kq_0},\qquad
g_v=-\frac{db}{q_0}-h." /></p>
<p>Because <img src="equations/inline-5a27ef2872d0.svg" alt="F_2=vg" align="middle" />, its quadratic terms are <img src="equations/inline-26bfc34ab8c0.svg" alt="B\mu v+g_uuv+g_vv^2" align="middle" />. On <img src="equations/inline-3689cb6c7e57.svg" alt="(u,v)=t(-d/(er),1)" align="middle" />,</p>
<p><img src="equations/math-d4ea7cab217e.svg" alt="F_2=t^2\left[-\frac{d^2c}{er kq_0}-\frac{db}{q_0}-h\right]+O(t^3)." /></p>
<p>Consequently</p>
<p><img src="equations/math-1c4e28663eae.svg" alt="p^TD^2F(E_1,m_0)[q,q]=-2C&lt;0,\qquad
C=h+\frac{db}{q_0}+\frac{d^2c}{er kq_0}." /></p>
<p>The three tested quantities are explicitly <img src="equations/inline-09a6e93611e3.svg" alt="0,B,-2C" align="middle" /> with <img src="equations/inline-ad92a33d7e60.svg" alt="B,C&gt;0" align="middle" />, giving the required transcritical structure.</p>
<h4>Step 5: express the same calculation as center dynamics</h4>
<p>Adjoin <img src="equations/inline-fa81d8a618bf.svg" alt="\dot\mu=0" align="middle" /> and choose a center manifold containing the persistent boundary equilibria <img src="equations/inline-37c815850f6c.svg" alt="u=v=0" align="middle" /> for all small <img src="equations/inline-492247e1bab1.svg" alt="\mu" align="middle" />. Its graph therefore vanishes at <img src="equations/inline-6b8a9dc1308e.svg" alt="v=0" align="middle" />; tangency gives</p>
<p><img src="equations/math-a7b4fe2aa38d.svg" alt="u=-\frac d{er}v+O(v^2+|\mu v|)." /></p>
<p>Substituting into the quadratic predator equation yields</p>
<p><img src="equations/math-f29ffddba6e0.svg" alt="\dot v=B\mu v-Cv^2+O(\mu^2v+|\mu|v^2+|v|^3)." /></p>
<p>This uses the original source time, with no nondimensionalization. The leading branches are <img src="equations/inline-6b8a9dc1308e.svg" alt="v=0" align="middle" /> and <img src="equations/inline-e9d11fc58c0d.svg" alt="v=(B/C)\mu" align="middle" />, with derivatives <img src="equations/inline-537ea07bece4.svg" alt="B\mu" align="middle" /> and <img src="equations/inline-6c9dbf9c8a31.svg" alt="-B\mu" align="middle" />. Furthermore, <img src="equations/inline-f2c85e60706b.svg" alt="B/C=Y&#x27;(m_0)" align="middle" /> agrees with the independent branch calculation in 4.2.</p>
<p><strong>Attribution.</strong> The source performs the Sotomayor projections and states the quadratic projection is nonzero. The explicit <img src="equations/inline-d8568ab81c0e.svg" alt="B,C" align="middle" />, center equation and branch slopes above are intermediate calculations expanded from its Eq. (2.1). The right column carries out the corresponding operations on our actual equations.</p>

</details>
</td>
<td width="50%" valign="top">
<p>Translate only u=x−k, v=y and μ=m−m_c (no nondimensionalization). Then v̇=bμv−cv²+higher terms, b=ek/β&gt;0, c=(d/β)(1+m_c/[r(1+αk)])&gt;0. Our b/c matches the independent Y'(m_c) from 4.2, cross-checking the same transcritical bifurcation by two methods.</p>
<details><summary><strong>Mathematical Details: 4.4 complete matched derivation</strong></summary>
<p><strong>Reading the diagram.</strong> The horizontal axis is the parameter <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> and the vertical axis is the equilibrium predator coordinate <img src="equations/inline-18f5384d58bc.svg" alt="Y" align="middle" />, <strong>not</strong> the time-dependent trajectory <img src="equations/inline-81e049099ddd.svg" alt="y(t)" align="middle" />. The horizontal branch <img src="equations/inline-3d523b0d5155.svg" alt="Y=0" align="middle" /> is <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" />; the other branch has local slope <img src="equations/inline-301d8552eb9f.svg" alt="Y&#x27;(m_c)\gt 0" align="middle" />. Solid segments are sinks, dashed segments are saddles, and <img src="equations/inline-8d2629477a3b.svg" alt="Y\lt 0" align="middle" /> is an ecologically infeasible mathematical continuation. The slide's <img src="equations/inline-4fcccb2d4b55.svg" alt="m=1.9" align="middle" /> and <img src="equations/inline-9187771d089a.svg" alt="m=2.1" align="middle" /> lie on opposite sides of the threshold. The fixed parameters are given below and the curve is computed from the equilibrium polynomial.</p>
<p><strong>Exact parameters for Figure 4.1.</strong> The report fixes</p>
<p><img src="equations/math-f89b92eba821.svg" alt="(r,k,\alpha,\beta,e,d) =\left(2,3,\frac23,5,\frac53,2\right)."></p>
<p>Hence <img src="equations/inline-f82c93b0593d.svg" alt="m_c=2" align="middle" /> and <img src="equations/inline-333c786ba5dc.svg" alt="a=r(1+\alpha k)=6" align="middle" />. The polynomial is</p>
<p><img src="equations/math-de5c765319b1.svg" alt="P(X;m)=\frac49X^3-\frac23X^2+(m-2)X-6."></p>
<p>For each <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> near <code>2</code>, select the root close to <img src="equations/inline-23e37c14aebf.svg" alt="X=3" align="middle" /> and recover <img src="equations/inline-0c4f642eaa80.svg" alt="Y=5mX/6-5" align="middle" />. The computed slope agrees with <img src="equations/inline-576548b03423.svg" alt="X&#x27;(2)=-3/8" align="middle" /> and <img src="equations/inline-aa5886d9562a.svg" alt="Y&#x27;(2)=15/8" align="middle" />.</p>
<p><strong>Why nonlinear analysis is useful.</strong> At <img src="equations/inline-03acf2cd830c.svg" alt="m=m_c" align="middle" />, the prey-only Jacobian has eigenvalues <code>-a</code> and <code>0</code>, where</p>
<p><img src="equations/math-b6ef6648d53d.svg" alt="a=r(1+\alpha k)&gt;0."></p>
<p>The zero eigenvalue makes linearisation inconclusive in one direction. Introduce only shifted local coordinates,</p>
<p><img src="equations/math-5974f8df1208.svg" alt="u=x-k,\qquad v=y,\qquad \mu=m-m_c."></p>
<p>This is a coordinate translation, <strong>not nondimensionalisation</strong>. No time or population variable is rescaled.</p>
<p>At <img src="equations/inline-dfbb7bf5e62b.svg" alt="\mu=0" align="middle" />, the zero-eigenvalue direction satisfies</p>
<p><img src="equations/math-1fb9e273d6c5.svg" alt="-au-\frac{m_ck}{\beta}v=0, \qquad u=-\frac{m_ck}{a\beta}v."></p>
<p>The local center manifold is tangent to this line. Substitute its leading-order relation into the Taylor expansion of the predator equation:</p>
<p><img src="equations/math-4a24a079c984.svg" alt="\begin{aligned} \dot v &amp;=\frac{ek}{\beta}\mu v +\frac{em_c}{\beta}uv -\frac d\beta v^2 +\text{higher-order terms}\\ &amp;=b\mu v-cv^2+\text{higher-order terms}, \end{aligned}"></p>
<p>where</p>
<p><img src="equations/math-4397f1136118.svg" alt="\boxed{ b=\frac{ek}{\beta}&gt;0, \qquad c=\frac d\beta\left(1+\frac{m_c}{a}\right)&gt;0. }"></p>
<p>The leading-order equation <img src="equations/inline-545fc95c9f51.svg" alt="\dot v=v(b\mu-cv)" align="middle" /> has two equilibrium branches:</p>
<p><img src="equations/math-a6d20b864f73.svg" alt="v_1=0, \qquad v_2=\frac bc\mu."></p>
<p>The one-dimensional derivatives of its right-hand side at these branches are <img src="equations/inline-3e99baad7537.svg" alt="b\mu" align="middle" /> and <img src="equations/inline-1ced7f36433d.svg" alt="-b\mu" align="middle" />, so their stability changes in opposite directions as <img src="equations/inline-492247e1bab1.svg" alt="\mu" align="middle" /> crosses zero. The transverse eigenvalue remains negative, consistent with the two-dimensional sink/saddle classification.</p>
<p>Also,</p>
<p><img src="equations/math-cc5d97d1adf6.svg" alt="Mathematical formula" /></p>
<p>Thus the center-manifold leading-order result agrees with the branch slope obtained independently through implicit differentiation in Section 4.2.</p>
<p>At <img src="equations/inline-dfbb7bf5e62b.svg" alt="\mu=0" align="middle" /> and sufficiently small <img src="equations/inline-6e5493f18b4f.svg" alt="v\gt 0" align="middle" />, the leading nonlinear term is <img src="equations/inline-e1ced5c98298.svg" alt="-cv^2\lt 0" align="middle" />. A zero linear eigenvalue <strong>does not mean predator density stays constant</strong>, in agreement with the extinction result at equality on Slide 03.</p>
<hr>
<p><strong>Source correspondence:</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">*Report_Group2_v9*</a>, Theorem 3.2(iii), its centre-manifold proof, and Section 4.1.1 (Figure 1). The graph uses the original model parameters. <a href="figures/transcritical-branches.py">Reproduce Figure 4.1</a> with Python, NumPy and Matplotlib; the script writes an SVG beside itself.</p>
</details>
</td>
</tr></tbody>
</table>



---

[Contents](../README_EN.md) · [Original report and source](../references/report-v9/README.md) · [Equation LaTeX](equations/source.json) · [Paired content source](literature.json)
