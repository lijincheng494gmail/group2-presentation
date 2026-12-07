[Back to contents](../README_EN.md) · [中文](README.md) · **English**

[Previous：Slide 07](../Detailed%20Explanation%20for%20Slide%2007/README_EN.md) · [Next：Slide 09](../Detailed%20Explanation%20for%20Slide%2009/README_EN.md)

# Slide 08 — When Linearisation Is Insufficient

> Nonhyperbolic Equilibria and the Nonlinear Terms

At fixed critical parameters, examine nonlinear behaviour in directions with zero real part. P9 then studies the creation of small periodic orbits as a parameter varies.

## 01 — Mathematical Questions

- What remains undecided when an eigenvalue has zero real part?
- Which nonlinear terms matter for double roots, triple roots and imaginary eigenvalues?
- How do centre-manifold and normal-form methods produce reproducible coefficients and stability conclusions for this model?

## 02 — Main Results

### Why is another step needed?

Linear terms cannot decide attraction or repulsion in the critical directions. The cases to examine are:

| Critical case | Linear information | Next calculation |
| --- | --- | --- |
| Repeated root: $`D=0`$ | Eigenvalues $`0,T`$ | Nonlinear terms in the zero-eigenvalue direction |
| Simple root: $`T=0,\ D\gt 0`$ | Eigenvalues $`\pm i\sqrt D`$ | Growth or decay of the oscillation amplitude |

If another eigenvalue is already positive, **linearisation already proves instability**. Nonlinear analysis also describes the critical direction.

### What does our model give?

**Repeated root.** Let $`z`$ be the coexistence prey coordinate and $`s=d\beta/(em)`$.

- Every double equilibrium is unstable.
- A triple equilibrium is locally asymptotically stable for $`z\ge s+\beta/e`$ and repelling for $`z\lt s+\beta/e`$.
- Equality gives two zero eigenvalues and needs a separate nonlinear argument.

**Purely imaginary eigenvalues.** The normal form gives an amplitude equation in the original time:

![\dot\rho=c_H\rho^3+o(\rho^3).](equations/math-4a259899bb3c.svg)

For $`c_H\lt 0`$, small amplitudes decay; for $`c_H\gt 0`$, they grow; for $`c_H=0`$, examine higher-order terms. Here $`\rho`$ is a local oscillation amplitude, not a population density.

## 03 — Literature & Mathematical Analysis

The left column develops the equations, transformations, substitutions and condition checks in the cited source. The right column retains the complete corresponding calculations for our original model. Both derivations can be expanded independently.

### 8.1 · The centre manifold at a repeated root

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), second edition.</strong> Exact section and equation locations are followed by the detailed source calculations.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=186">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov, <em>Elements of Applied Bifurcation Theory</em>, second edition (1998), §5.1.1, Theorems 5.1–5.2, pp.152–156; §5.4.1, equations (5.15)–(5.21), pp.165–166. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=186">Source PDF, page 186</a>. We retain the source system and expand its coefficient comparison.</p>
<h4>1. Separate the critical and noncritical directions</h4>
<p>At fixed critical parameters, equation (5.2) is</p>
<p><img src="equations/math-df917f95a271.svg" alt="\dot u=Bu+g(u,v),\qquad \dot v=Cv+h(u,v)." /></p>
<p>The variable <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" /> lies in the eigenspace with zero real parts; <img src="equations/inline-4c94485e0c21.svg" alt="v" align="middle" /> lies in the remaining directions. The functions <img src="equations/inline-c9e8974a848b.svg" alt="g,h" align="middle" /> start at quadratic order. With one zero eigenvalue, <img src="equations/inline-e46c0f9f1d34.svg" alt="u\in\mathbb R" align="middle" /> and <img src="equations/inline-7a6302835489.svg" alt="B=0" align="middle" />. The matrix <img src="equations/inline-6b23c0d5f35d.svg" alt="C" align="middle" /> has no eigenvalue on the imaginary axis and is invertible. A centre manifold is <img src="equations/inline-69bf8463c4c0.svg" alt="v=V(u)" align="middle" />, with <img src="equations/inline-98af6f40544c.svg" alt="V(0)=V&#x27;(0)=0" align="middle" />.</p>
<p>Differentiating this graph along a trajectory gives the invariance equation</p>
<p><img src="equations/math-3b845ec4bb31.svg" alt="V&#x27;(u)\,[Bu+g(u,V(u))]=CV(u)+h(u,V(u))." /></p>
<p>Both sides describe the same derivative <img src="equations/inline-3ec2563613dd.svg" alt="\dot v" align="middle" />. Their Taylor coefficients must therefore agree.</p>
<h4>2. Identify the Taylor terms used in the source</h4>
<p>Equation (5.15) reads</p>
<p><img src="equations/math-2eefe884c64d.svg" alt="\begin{aligned}\dot u&amp;=\tfrac12\sigma u^2+u\langle b,v\rangle+\tfrac16\delta u^3+\cdots,\\\dot v&amp;=Cv+\tfrac12a u^2+\cdots.\end{aligned}" /></p>
<p>Equations (5.16)–(5.19) define <img src="equations/inline-0f7e9783a6c0.svg" alt="\sigma=g_{uu}(0,0)" align="middle" />, <img src="equations/inline-b93bc81c774f.svg" alt="\delta=g_{uuu}(0,0)" align="middle" />, <img src="equations/inline-549a3d7cd822.svg" alt="a=h_{uu}(0,0)" align="middle" /> and <img src="equations/inline-e313b4ab716e.svg" alt="b_j=g_{uv_j}(0,0)" align="middle" />. The first two are scalars; <img src="equations/inline-1eb7c54d5283.svg" alt="a,b" align="middle" /> are vectors. Here <img src="equations/inline-d203ba01eef4.svg" alt="\delta" align="middle" /> is a derivative coefficient, not another control parameter.</p>
<p>The unknown quadratic centre-manifold term is equation (5.20):</p>
<p><img src="equations/math-af326cb4b12f.svg" alt="V(u)=\tfrac12w_2u^2+O(u^3),\qquad V&#x27;(u)=w_2u+O(u^2)." /></p>
<h4>3. Substitute into the invariance equation</h4>
<p>The left side <img src="equations/inline-dd455b2b9a16.svg" alt="V&#x27;(u)\dot u" align="middle" /> starts at cubic order, because <img src="equations/inline-0b6564ce42d1.svg" alt="V&#x27;=O(u)" align="middle" /> and <img src="equations/inline-dddbc589fd85.svg" alt="\dot u=O(u^2)" align="middle" />. The quadratic part of the right side is</p>
<p><img src="equations/math-e42de2f5c271.svg" alt="CV(u)+\tfrac12au^2=\tfrac12(Cw_2+a)u^2+O(u^3)." /></p>
<p>Matching quadratic coefficients therefore gives</p>
<p><img src="equations/math-6ab346dc0b1c.svg" alt="Cw_2+a=0,\qquad w_2=-C^{-1}a." /></p>
<p>This is the linear system actually solved in the source. It shows how the transverse linear dynamics and transverse second derivatives determine the bending of the centre manifold.</p>
<h4>4. Substitute the calculated manifold into the first equation</h4>
<p><img src="equations/math-b19049b3a287.svg" alt="\begin{aligned}\dot u&amp;=\tfrac12\sigma u^2+\tfrac12\langle b,w_2\rangle u^3+\tfrac16\delta u^3+O(u^4)\\&amp;=\tfrac12\sigma u^2+\tfrac16[\delta-3\langle b,C^{-1}a\rangle]u^3+O(u^4).\end{aligned}" /></p>
<p>This is equation (5.21). The cubic coefficient is not simply <img src="equations/inline-212cd0f69327.svg" alt="g_{uuu}/6" align="middle" />: the curved centre manifold contributes the correction <img src="equations/inline-ea8f25ef4fad.svg" alt="-\langle b,C^{-1}a\rangle/2" align="middle" />.</p>
<h4>5. Read stability from the calculated terms</h4>
<p>For <img src="equations/inline-ff9b26976c26.svg" alt="\sigma\ne0" align="middle" />, the leading <img src="equations/inline-c3517972a563.svg" alt="u^2" align="middle" /> term has the same sign on both sides of zero, so one side moves away. For <img src="equations/inline-387b5b6861ac.svg" alt="\sigma=0" align="middle" />, inspect</p>
<p><img src="equations/math-496ead520352.svg" alt="a_3=\tfrac16[\delta-3\langle b,C^{-1}a\rangle]." /></p>
<p>If <img src="equations/inline-0164645d5819.svg" alt="a_3&lt;0" align="middle" />, positive <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" /> decreases and negative <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" /> increases. For <img src="equations/inline-ec78521e005f.svg" alt="a_3&gt;0" align="middle" /> both directions reverse. This sign analysis expands the source's reduced equation. Theorem 5.2 also retains <img src="equations/inline-d181f2e0867f.svg" alt="\dot v=Cv" align="middle" />: attraction of the full equilibrium requires attraction on the centre manifold and negative real parts in every transverse direction.</p>
<p><strong>Match to the right column.</strong> Our <img src="equations/inline-469b286b87c3.svg" alt="(u,w)" align="middle" /> coordinates suit our vector field, so the numerical coefficients differ. The operations are the same: form the invariance equation, compare the first nonzero order, calculate its coefficient, then combine it with the transverse eigenvalue.</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. Our calculation</strong>

<p>At repeated root z, P(z)=P′(z)=0 and D=0, so the spectrum is 0 and T. For T≠0 use local coordinates u=x−z and w=F(x,y).</p>

<strong>2. Our calculation</strong>

<p>Substitute our original F,G into the invariance equation: the quadratic term at a double root destabilizes it; at a triple root the cubic term must be combined with the sign of T.</p>

<details><summary><strong>Mathematical Details: full model derivation 8.1</strong></summary>
<h6>Model and notation</h6>
<p><img src="equations/math-22cf12f0d3ca.svg" alt="\begin{aligned} \dot x&amp;=F(x,y)=xf(x)-\frac{mxy}{\beta+y},\\ \dot y&amp;=G(x,y)=y\left(\frac{emx}{\beta+y}-d\right),\"></p>
<p>All parameters are positive. From P5, coexistence equilibria satisfy</p>
<p><img src="equations/math-10bc3ddf8ba3.svg" alt="P(X)=mX-\frac{d\beta}{e}-Xf(X)=0, \qquad Y=\frac{emX}{d}-\beta, \qquad s&lt;X&lt;k."></p>
<p>At the repeated root write <img src="equations/inline-679d316d5e70.svg" alt="X=z" align="middle"> and <img src="equations/inline-8c38c32110e3.svg" alt="\theta=1-s/z\gt 0" align="middle">. P7 gives</p>
<p><img src="equations/math-af6384277b12.svg" alt="T=zf'(z)-d\theta, \qquad D=d\theta P'(z)."></p>
<p>The conditions <img src="equations/inline-1c9385fef5e7.svg" alt="P(z)=P'(z)=0" align="middle"> imply</p>
<p><img src="equations/math-6616bd208503.svg" alt="m-f(z)=\frac{d\beta}{ez}, \qquad P'(z)=m-f(z)-zf'(z)=0."></p>
<p>Therefore,</p>
<p><img src="equations/math-f323bf894b8d.svg" alt="z^2f'(z)=\frac{d\beta}{e}, \qquad \boxed{T=\frac d z\left(s+\frac\beta e-z\right),\quad D=0.}"></p>
<p>The characteristic equation is <img src="equations/inline-331060adc69b.svg" alt="\lambda(\lambda-T)=0" align="middle">. <strong>The following one-dimensional reduction requires <img src="equations/inline-35722fd8ef50.svg" alt="T\ne0" align="middle"></strong>: one direction has a zero eigenvalue, while the other remains controlled by a nonzero eigenvalue. This is the centre-manifold setting of Kuznetsov's Chapter 5.</p>
<h6>Why choose these local coordinates?</h6>
<p>Define</p>
<p><img src="equations/math-34492cfb75ee.svg" alt="u=x-z,\qquad w=F(x,y)."></p>
<p>Since</p>
<p><img src="equations/math-ff485e8250a8.svg" alt="F_y=-\frac{m\beta x}{(\beta+y)^2}&lt;0,"></p>
<p>the transformation is locally invertible near the coexistence point. Its first equation is simply <img src="equations/inline-b777f5f6e9b2.svg" alt="\dot u=w" align="middle">. This is a local coordinate change; time is unchanged.</p>
<p>Write <img src="equations/inline-7338186c3910.svg" alt="\dot w=\Phi(u,w)" align="middle">. On <img src="equations/inline-adfbe2a303f9.svg" alt="w=0" align="middle">, the prey nullcline is</p>
<p><img src="equations/math-306967d93590.svg" alt="Y_F(x)=\frac{\beta f(x)}{m-f(x)}."></p>
<p>The chain rule gives <img src="equations/inline-bec17b4143f2.svg" alt="\dot w=F_xF+F_yG" align="middle">, hence</p>
<p><img src="equations/math-3061791796d1.svg" alt="\Phi(u,0)=-q_{\mathrm{loc}}(z+u)P(z+u),"></p>
<p><img src="equations/math-99f2196ba133.svg" alt="q_{\mathrm{loc}}(x)=\frac{emxY_F(x)}{(\beta+Y_F(x))^2}, \qquad q_{\mathrm{loc}}(z)=d\theta&gt;0."></p>
<p>The transformed linear matrix is</p>
<p><img src="equations/math-fc33a77f03f2.svg" alt="\begin{pmatrix}0&amp;1\\0&amp;T\end{pmatrix},"></p>
<p>so <img src="equations/inline-1f5bb8ebfce5.svg" alt="\Phi_w(0,0)=T" align="middle">.</p>
<h6>Match coefficients on the centre manifold</h6>
<p>For multiplicity <img src="equations/inline-7cb3cd9df43d.svg" alt="\ell=2" align="middle"> or <code>3</code>, write</p>
<p><img src="equations/math-51ed406a62bd.svg" alt="P(z+u)=p_\ell u^\ell+O(u^{\ell+1}), \qquad p_\ell\ne0."></p>
<p>Take a centre manifold <img src="equations/inline-b95c5ebb4b86.svg" alt="w=h(u)" align="middle"> with <img src="equations/inline-453cd56bdcd9.svg" alt="h(0)=h'(0)=0" align="middle">. Invariance requires</p>
<p><img src="equations/math-c5bd5a243178.svg" alt="h'(u)h(u)=\Phi(u,h(u))."></p>
<p>For <img src="equations/inline-ef8ecc986405.svg" alt="\ell=3" align="middle">, the quadratic coefficient equation first gives <img src="equations/inline-f5b01fa29458.svg" alt="T h_2=0" align="middle">, so <img src="equations/inline-1de867d02667.svg" alt="h_2=0" align="middle">. For either multiplicity, we can then write <img src="equations/inline-57e897b94efb.svg" alt="h(u)=a_\ell u^\ell+O(u^{\ell+1})" align="middle">. The left side begins at order <img src="equations/inline-db1c6bbca8db.svg" alt="2\ell-1\gt \ell" align="middle">, while the coefficient of <img src="equations/inline-2fd6c5abc222.svg" alt="u^\ell" align="middle"> on the right is</p>
<p><img src="equations/math-4740384482df.svg" alt="T a_\ell-d\theta p_\ell."></p>
<p>Setting it to zero gives Eq. (3.28) of report v9:</p>
<p><img src="equations/math-15dee30ffe95.svg" alt="\boxed{\dot u=\frac{d\theta p_\ell}{T}u^\ell+O(u^{\ell+1}).}"></p>
<h6>How does the leading term determine stability?</h6>
<p><strong>Double root:</strong> <img src="equations/inline-ba34ef42c4c5.svg" alt="p_2=P''(z)/2\ne0" align="middle">. The leading reduced term is <img src="equations/inline-f223f657c3ae.svg" alt="a_2u^2" align="middle">. If <img src="equations/inline-d3350e780687.svg" alt="a_2\gt 0" align="middle">, sufficiently small nonzero <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle"> moves towards larger values: one side approaches zero and the other moves away. If <img src="equations/inline-e15ac85dc54c.svg" alt="a_2\lt 0" align="middle">, the sides are reversed. The escaping side rules out Lyapunov stability.</p>
<p><strong>Triple root:</strong> the leading polynomial coefficient is</p>
<p><img src="equations/math-02deb6e465c1.svg" alt="p_3=\frac{r\alpha}{k}&gt;0."></p>
<p>For <img src="equations/inline-48e595890bca.svg" alt="T\lt 0" align="middle">, the centre equation has the form <img src="equations/inline-31033181f914.svg" alt="\dot u=-c u^3+\cdots" align="middle"> with <img src="equations/inline-f9a37667fedd.svg" alt="c\gt 0" align="middle">, so both sides approach zero. The transverse eigenvalue is also negative, giving local asymptotic stability. For <img src="equations/inline-19730db3e4cb.svg" alt="T\gt 0" align="middle">, the reduced equation is <img src="equations/inline-68f510e293c5.svg" alt="\dot u=c u^3+\cdots" align="middle"> and both centre sides repel; the transverse direction also repels.</p>
<p>The trace formula identifies these cases with <img src="equations/inline-454f4025a9be.svg" alt="z\gt s+\beta/e" align="middle"> and <img src="equations/inline-ee25ee0c9867.svg" alt="z\lt s+\beta/e" align="middle">. <strong>Equality cannot be substituted into a formula containing <code>1/T</code></strong>; Section 8.5 treats it separately.</p>
<p>Source: report v9, Theorem 3.3(ii), Eqs. (3.14), (3.28), and their proof.</p>
</details>

</td>
</tr></tbody>
</table>

### 8.2 · Amplitude at an imaginary-eigenvalue point

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), second edition.</strong> Exact section and equation locations are followed by the detailed source calculations.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=107">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov (1998), §3.4, equations (3.6)–(3.9), pp.86–90. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=107">Source PDF, page 107</a>. This is the worked Hopf example in the book, with the polar-coordinate algebra expanded below.</p>
<h4>1. The source system and its linear information</h4>
<p><img src="equations/math-4dfd17985801.svg" alt="\begin{aligned}\dot x_1&amp;=a x_1-x_2-x_1(x_1^2+x_2^2),\\\dot x_2&amp;=x_1+a x_2-x_2(x_1^2+x_2^2).\end{aligned}" /></p>
<p>We write the source parameter <img src="equations/inline-4893e9df8b54.svg" alt="\alpha" align="middle" /> as <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /> to distinguish it from our Allee coefficient. The origin is an equilibrium for every <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" />, and</p>
<p><img src="equations/math-e18c48aa4931.svg" alt="A=\begin{pmatrix}a&amp;-1\\1&amp;a\end{pmatrix},\qquad\det(\lambda I-A)=(\lambda-a)^2+1." /></p>
<p>Thus <img src="equations/inline-83e1dd8dd259.svg" alt="\lambda=a\pm i" align="middle" />. At <img src="equations/inline-e93d3c89fb4a.svg" alt="a=0" align="middle" />, the linear part describes rotation but contains no information about the radial effect of the cubic terms.</p>
<h4>2. Form the complex equation</h4>
<p>Put <img src="equations/inline-18d1b8d96103.svg" alt="z=x_1+ix_2" align="middle" />. Then</p>
<p><img src="equations/math-e27749910048.svg" alt="\begin{aligned}\dot z&amp;=a(x_1+ix_2)+i(x_1+ix_2)\\&amp;\quad-(x_1+ix_2)(x_1^2+x_2^2)\\&amp;=(a+i)z-z|z|^2.\end{aligned}" /></p>
<p>Since <img src="equations/inline-1ee51507ec2e.svg" alt="|z|^2=x_1^2+x_2^2" align="middle" />, the nonlinear term is the complex state multiplied by its squared amplitude.</p>
<h4>3. Separate amplitude and rotation</h4>
<p>With <img src="equations/inline-0d333cacbcf4.svg" alt="z=\rho e^{i\varphi}" align="middle" />, differentiation gives</p>
<p><img src="equations/math-2a7f81b1cb92.svg" alt="\dot z=e^{i\varphi}(\dot\rho+i\rho\dot\varphi)." /></p>
<p>Substitute into the complex equation, cancel <img src="equations/inline-cec5fe381ada.svg" alt="e^{i\varphi}" align="middle" />, and compare real and imaginary parts:</p>
<p><img src="equations/math-fbbb04fb129f.svg" alt="\dot\rho=\rho(a-\rho^2),\qquad\dot\varphi=1." /></p>
<p>These are equations (3.8). At the critical parameter <img src="equations/inline-e93d3c89fb4a.svg" alt="a=0" align="middle" />,</p>
<p><img src="equations/math-18a410e5baf0.svg" alt="\dot\rho=-\rho^3,\qquad\frac{d}{dt}\rho^{-2}=2,\qquad\rho(t)=\frac{\rho_0}{\sqrt{1+2\rho_0^2t}}." /></p>
<p>The explicit solution expands the source's radial equation: the amplitude tends to zero algebraically, making the origin an attracting weak focus.</p>
<h4>4. Keep the linear part and change the cubic terms</h4>
<p>Equation (3.9) changes both cubic signs and gives</p>
<p><img src="equations/math-a67e6a9ccd4f.svg" alt="\dot z=(a+i)z+z|z|^2,\qquad\dot\rho=\rho(a+\rho^2)." /></p>
<p>At <img src="equations/inline-e93d3c89fb4a.svg" alt="a=0" align="middle" />, <img src="equations/inline-0a9315c5da5d.svg" alt="\dot\rho=\rho^3&gt;0" align="middle" />, so the origin repels. Deleting the cubic terms altogether gives <img src="equations/inline-9662409aed0f.svg" alt="\dot\rho=a\rho" align="middle" />; at <img src="equations/inline-e93d3c89fb4a.svg" alt="a=0" align="middle" />, all small circles persist and the origin is a centre. The same critical linear matrix therefore permits three different nonlinear behaviours.</p>
<p><strong>Match to the right column.</strong> We must calculate the actual <img src="equations/inline-8c1032a0ed66.svg" alt="c_H" align="middle" /> from our derivatives before using this radial reasoning. The coefficient <img src="equations/inline-1bad6b8cf971.svg" alt="-1" align="middle" /> chosen in the source normal form is not our model's coefficient.</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. Our calculation</strong>

<p>Our λ²−Tλ+D=0 gives λ=±i√D; with small oscillation amplitude ρ, the reduced equation is ρ̇=c_Hρ³+o(ρ³).</p>

<strong>2. Our calculation</strong>

<p>At the critical parameter c_H&lt;0 damps small amplitudes and c_H&gt;0 amplifies them; Slide 09 calculates the total trace derivative along m.</p>

<details><summary><strong>Mathematical Details: full model derivation 8.2</strong></summary>
<p>When <img src="equations/inline-6bfc39666ca1.svg" alt="T=0,D\gt 0" align="middle">, the eigenvalues are <img src="equations/inline-14fdc68e40e2.svg" alt="\pm i\omega" align="middle">, where <img src="equations/inline-9f95515b0326.svg" alt="\omega=\sqrt D\gt 0" align="middle">. Small perturbations rotate in the linear system, with no linear growth or decay.</p>
<p>The original system also contains quadratic, cubic and higher-order terms. After a local normal-form transformation, let <img src="equations/inline-4a37a044a314.svg" alt="w_H" align="middle"> be the complex oscillation coordinate and <img src="equations/inline-2ed3e8c14015.svg" alt="\rho=|w_H|" align="middle">. At the critical parameter,</p>
<p><img src="equations/math-f279bfe93be0.svg" alt="\dot\rho=c_H\rho^3+O(\rho^5), \qquad \dot\varphi=\omega+O(\rho^2)."></p>
<p>The original model is analytic near a positive equilibrium, so the required finite-order normal-form transformations are available. The weaker expression in the main text, <img src="equations/inline-47f6e22f2958.svg" alt="\dot\rho=c_H\rho^3+o(\rho^3)" align="middle">, already suffices when <img src="equations/inline-5e9ad0d4d283.svg" alt="c_H\ne0" align="middle">.</p>
<p>These equations answer separate questions: <img src="equations/inline-959f488598ce.svg" alt="\varphi" align="middle"> describes rotation, and <img src="equations/inline-dabec2cdc19c.svg" alt="\rho" align="middle"> describes approach to or departure from the equilibrium. <strong>Rotation does not imply constant amplitude.</strong></p>
<p>For the cubic truncation <img src="equations/inline-120cdfe75af6.svg" alt="\dot\rho=c_H\rho^3" align="middle">, separation of variables gives</p>
<p><img src="equations/math-ffe43ca975c2.svg" alt="\frac{1}{\rho(t)^2}=\frac{1}{\rho_0^2}-2c_H t."></p>
<p>• For <img src="equations/inline-a870c706f88a.svg" alt="c_H\lt 0" align="middle">, the amplitude decays slowly to zero: the critical equilibrium is an attracting weak focus.</p>
<p>• For <img src="equations/inline-a541b940dd73.svg" alt="c_H\gt 0" align="middle">, small amplitudes grow: it is a repelling weak focus. The truncated equation is only a local explanation; its apparent finite-time blow-up is not a conclusion about the original populations.</p>
<p>• For <img src="equations/inline-db8be0351304.svg" alt="c_H=0" align="middle">, the cubic term gives no decision. Fifth- or higher-order terms may be needed; vanishing <img src="equations/inline-8c1032a0ed66.svg" alt="c_H" align="middle"> does not establish a centre.</p>
<p>Our system has two dimensions. At an imaginary pair, its centre space is already the whole plane. We therefore use a <strong>planar normal form</strong>, without reducing the state space to one dimension. The amplitude equation extracts the radial behaviour.</p>
<h6>Connection to P9</h6>
<p>P8 fixes the critical parameter. If a parameter <img src="equations/inline-583cf6290785.svg" alt="\lambda" align="middle"> is then varied, calculate along the moving equilibrium</p>
<p><img src="equations/math-61c4593d2617.svg" alt="\sigma_\lambda=\frac12\widehat T'(\lambda_H), \qquad \Delta\lambda=\lambda-\lambda_H."></p>
<p>The original-time amplitude equation becomes</p>
<p><img src="equations/math-bf2736bcb9f1.svg" alt="Mathematical formula"></p>
<p>For a feasible equilibrium with <img src="equations/inline-3369ee2bf3bb.svg" alt="D\gt 0" align="middle">, a nondegenerate Hopf conclusion also requires <img src="equations/inline-ff81cee885a2.svg" alt="\sigma_\lambda\ne0" align="middle"> and <img src="equations/inline-5e9ad0d4d283.svg" alt="c_H\ne0" align="middle">. Small periodic orbits occur on the side where</p>
<p><img src="equations/math-64ca98cf5467.svg" alt="\rho^2=-\frac{\sigma_\lambda\Delta\lambda}{c_H}+o(|\Delta\lambda|)&gt;0."></p>
<p>Thus an imaginary eigenvalue pair, an attracting critical weak focus, and a Hopf bifurcation along a chosen parameter are related statements with distinct conditions to check.</p>
<p>Sources: report v9, Theorem 3.3(i), (v), Eqs. (3.31)–(3.33); Kuznetsov (1998), §§3.4–3.5.</p>
</details>

</td>
</tr></tbody>
</table>

### 8.3 · Map the reference formulas into computations

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), second edition.</strong> Exact section and equation locations are followed by the detailed source calculations.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=197">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov (1998), §3.5, Lemmas3.3–3.6 and equations (3.13)–(3.20), pp.92–99; §5.4.2, equations (5.55)–(5.62), pp.176–178. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=197">Source PDF, page 197</a>. The calculation from projection to the cubic coefficient is expanded here.</p>
<h4>1. Define the complex coordinate by projection</h4>
<p>The source expands the general vector field at its critical equilibrium:</p>
<p><img src="equations/math-4dc9047bbcbf.svg" alt="\dot\xi=A\xi+\tfrac12B(\xi,\xi)+\tfrac16C(\xi,\xi,\xi)+O(\|\xi\|^4)." /></p>
<p>Choose <img src="equations/inline-95572218b0b5.svg" alt="Aq=i\omega_0q" align="middle" />, <img src="equations/inline-824746141c71.svg" alt="A^Tp=-i\omega_0p" align="middle" />, and <img src="equations/inline-04190b118b25.svg" alt="\langle p,q\rangle=\bar p^Tq=1" align="middle" />. Since <img src="equations/inline-ca26b25f2a87.svg" alt="\langle p,\bar q\rangle=0" align="middle" />, in two dimensions</p>
<p><img src="equations/math-74dd7b86f4b6.svg" alt="\xi=zq+\bar z\bar q,\qquad z=\langle p,\xi\rangle." /></p>
<p>Substitution and projection give</p>
<p><img src="equations/math-1c53ade3a08c.svg" alt="\dot z=\lambda z+\tfrac12g_{20}z^2+g_{11}z\bar z+\tfrac12g_{02}\bar z^2+\tfrac12g_{21}z^2\bar z+\cdots," /></p>
<p>where <img src="equations/inline-8fb382c72ff9.svg" alt="g_{20}=\langle p,B(q,q)\rangle" align="middle" />, <img src="equations/inline-06d5b1b20fd3.svg" alt="g_{11}=\langle p,B(q,\bar q)\rangle" align="middle" /> and <img src="equations/inline-3fef816ccaf8.svg" alt="g_{21}=\langle p,C(q,q,\bar q)\rangle" align="middle" />. Quadratic terms are still present at this stage.</p>
<h4>2. Remove the quadratic terms explicitly</h4>
<p>Lemma 3.4 uses</p>
<p><img src="equations/math-20f04d7a9f1f.svg" alt="z=w+\tfrac12h_{20}w^2+h_{11}w\bar w+\tfrac12h_{02}\bar w^2." /></p>
<p>Differentiate this change and substitute the original equation. The new quadratic coefficients are</p>
<p><img src="equations/math-65ff37eb84d9.svg" alt="\tfrac12(g_{20}-\lambda h_{20}),\quad g_{11}-\bar\lambda h_{11},\quad\tfrac12[g_{02}-(2\bar\lambda-\lambda)h_{02}]." /></p>
<p>Set each to zero:</p>
<p><img src="equations/math-3458846a5480.svg" alt="h_{20}=g_{20}/\lambda,\qquad h_{11}=g_{11}/\bar\lambda,\qquad h_{02}=g_{02}/(2\bar\lambda-\lambda)." /></p>
<p>At the critical point the denominators are <img src="equations/inline-3f27b0625b17.svg" alt="i\omega_0,-i\omega_0,-3i\omega_0" align="middle" />, all nonzero. These <img src="equations/inline-46e2d2e905a9.svg" alt="h_{ij}" align="middle" /> are complex scalars; the right column packages elimination into vector linear systems, so the two uses of the notation must be distinguished.</p>
<h4>3. Identify the cubic term that cannot be removed</h4>
<p>Lemma 3.5 compares coefficients after a cubic change of coordinates. The new coefficient of <img src="equations/inline-40830a01a72e.svg" alt="w^2\bar w" align="middle" /> is</p>
<p><img src="equations/math-4e0759e0d968.svg" alt="\tfrac12[g_{21}-(\lambda+\bar\lambda)h_{21}]." /></p>
<p>At the critical point <img src="equations/inline-c8b4fad76a1b.svg" alt="\lambda+\bar\lambda=0" align="middle" />. Division by this quantity cannot define a smooth transformation, so the resonant term remains. The denominators for <img src="equations/inline-af9ec32740bd.svg" alt="w^3,w\bar w^2,\bar w^3" align="middle" /> are <img src="equations/inline-d1bf8cb57a44.svg" alt="2\lambda,2\bar\lambda,3\bar\lambda-\lambda" align="middle" />, which do not vanish.</p>
<h4>4. Include the cubic correction generated by quadratic elimination</h4>
<p>The coefficient comparison in Lemma 3.6 yields equation (3.18):</p>
<p><img src="equations/math-62abbcf3cb47.svg" alt="c_1(0)=\frac{i}{2\omega_0}\left(g_{20}g_{11}-2|g_{11}|^2-\tfrac13|g_{02}|^2\right)+\frac{g_{21}}2." /></p>
<p>The squared-modulus terms contribute only to the imaginary part. Therefore</p>
<p><img src="equations/math-6aa8399da742.svg" alt="\operatorname{Re}c_1(0)=\frac{1}{2\omega_0}\operatorname{Re}(ig_{20}g_{11}+\omega_0g_{21}),\qquad\ell_1=\frac{\operatorname{Re}c_1(0)}{\omega_0}." /></p>
<h4>5. Obtain the formula in the original vector coordinates</h4>
<p>For higher-dimensional systems the source also computes quadratic centre-manifold terms. The transverse equations in (5.55) give</p>
<p><img src="equations/math-2ce9c8bc7c40.svg" alt="(2i\omega_0I-A)w_{20}=H_{20},\qquad -Aw_{11}=H_{11}." /></p>
<p>Substitution into the critical equation generates two corrections from the quadratic nonlinearity. Using identities such as <img src="equations/inline-8faf0a1e2c84.svg" alt="A^{-1}q=q/(i\omega_0)" align="middle" /> and dropping purely imaginary contributions to the real part gives equation (5.62):</p>
<p><img src="equations/math-91fa4e378ca5.svg" alt="\begin{aligned}\ell_1=\frac1{2\omega_0}\operatorname{Re}\langle p,\;&amp;C(q,q,\bar q)-2B(q,A^{-1}B(q,\bar q))\\&amp;+B(\bar q,(2i\omega_0I-A)^{-1}B(q,q))\rangle.\end{aligned}" /></p>
<p>Our <img src="equations/inline-f460beb096b6.svg" alt="h_{11},h_{20},G_{21}" align="middle" /> split this expression into computable intermediates. The source's <img src="equations/inline-8a05e9794981.svg" alt="\ell_1" align="middle" /> contains <img src="equations/inline-234f30d6e528.svg" alt="1/\omega_0" align="middle" />; our coefficient retains the original time, giving <img src="equations/inline-f907b86d4591.svg" alt="c_H=\omega_0\ell_1" align="middle" />.</p>
<h4>6. Expand the projection cancellation in equations (5.58)–(5.62)</h4>
<p>To make the preceding passage reproducible, distinguish the source's capital coefficients before restriction from the lower-case coefficients after restriction. Put</p>
<p><img src="equations/math-539a0295b242.svg" alt="\begin{aligned}G_{20}&amp;=\langle p,B(q,q)\rangle,\\G_{11}&amp;=\langle p,B(q,\bar q)\rangle,\\G_{02}&amp;=\langle p,B(\bar q,\bar q)\rangle.\end{aligned}" /></p>
<p><img src="equations/math-4dc64a5d6549.svg" alt="\begin{aligned}H_{20}&amp;=B(q,q)-G_{20}q-\bar G_{02}\bar q,\\H_{11}&amp;=B(q,\bar q)-G_{11}q-\bar G_{11}\bar q.\end{aligned}" /></p>
<p>These are equation (5.61): subtract the two critical projections before solving for the transverse manifold. Equations (5.56) and (5.58) give its restricted cubic coefficient</p>
<p><img src="equations/math-310c27ea0afb.svg" alt="\begin{aligned}g_{21}={}&amp;\langle p,C(q,q,\bar q)\rangle\\&amp;-2\langle p,B(q,A^{-1}H_{11})\rangle\\&amp;+\langle p,B(\bar q,(2i\omega_0I-A)^{-1}H_{20})\rangle.\end{aligned}" /></p>
<p>Let <img src="equations/inline-86be9a55762d.svg" alt="K" align="middle" /> denote the same expression with <img src="equations/inline-e510eb4d3303.svg" alt="H_{11},H_{20}" align="middle" /> replaced by the unprojected vectors <img src="equations/inline-31ee6efdbf0d.svg" alt="B(q,\bar q),B(q,q)" align="middle" />. Besides <img src="equations/inline-8faf0a1e2c84.svg" alt="A^{-1}q=q/(i\omega_0)" align="middle" />, use</p>
<p><img src="equations/math-6bfb7b2d7529.svg" alt="\begin{aligned}A^{-1}\bar q&amp;=-\frac{\bar q}{i\omega_0},\\(2i\omega_0I-A)^{-1}q&amp;=\frac q{i\omega_0},\\(2i\omega_0I-A)^{-1}\bar q&amp;=\frac{\bar q}{3i\omega_0}.\end{aligned}" /></p>
<p>Bilinearity now gives each projection correction explicitly:</p>
<p><img src="equations/math-72a18db0d359.svg" alt="g_{21}=K+\frac{G_{20}G_{11}}{i\omega_0}-\frac{2|G_{11}|^2}{i\omega_0}-\frac{|G_{02}|^2}{3i\omega_0}." /></p>
<p>The two modulus terms are purely imaginary. The remaining product cancels the planar quadratic-elimination term because</p>
<p><img src="equations/math-225f17f18bc4.svg" alt="iG_{20}G_{11}+\omega_0\frac{G_{20}G_{11}}{i\omega_0}=0." /></p>
<p>Consequently <img src="equations/inline-b4ea224489b4.svg" alt="\ell_1=(2\omega_0)^{-1}\operatorname{Re}K" align="middle" />, exactly equation (5.62). This expanded substitution explains why the right-column vector formula includes both quadratic corrections and does not add a second planar correction. In Step3 the symbol <img src="equations/inline-73199c0efe6d.svg" alt="g_{21}" align="middle" /> denotes the cubic coefficient at that stage of the change of coordinates; it is not assumed unchanged by quadratic elimination.</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. Our calculation</strong>

<p>From original F,G, compute their first three derivatives, solve Aq=iωq and Aᵀp=−iωp, and normalize ⟨p,q⟩=1.</p>

<strong>2. Our calculation</strong>

<p>We retain original time and eigenvector normalization and use c_H=Re(G₂₁)/2; other positive rescalings of the first Lyapunov coefficient must not be conflated numerically.</p>

<details><summary><strong>Mathematical Details: full model derivation 8.3</strong></summary>
<h6>Reference-to-model correspondence</h6>
<p>The reference is *<em>Y. A. Kuznetsov, </em>Elements of Applied Bifurcation Theory<em>, 2nd edition, Springer, 1998</em>*. Its general system notation does not contain our particular parameters <img src="equations/inline-b5b0f46b647c.svg" alt="r,k,\alpha,m,\beta,e,d" align="middle">.</p>
<table><tbody><tr><td>Reading location</td><td>Use in this page</td></tr><tr><td>§5.1.1, from p. 152</td><td>Identify the centre space; Section 8.1 has one zero eigenvalue and <img src="equations/inline-35722fd8ef50.svg" alt="T\ne0" align="middle"></td></tr><tr><td>§5.4, from p. 165</td><td>Expand the invariance equation, here <img src="equations/inline-97831822eda4.svg" alt="h'h=\Phi(u,h)" align="middle"></td></tr><tr><td>§§3.4–3.5, pp. 86–103</td><td>Interpret amplitudes and critical stability through normal forms</td></tr><tr><td>§5.4.2, Eq. (5.62), p. 178</td><td>Compute the Hopf coefficient using second and third derivatives</td></tr></tbody></table>
<p>Page and section numbers refer to the <strong>1998 second edition</strong>; see <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf">the second-edition text used here</a>. The specific return-map calculation for a triple double-zero point comes from our report and Section 8.5. Merely citing the centre-manifold theorem does not perform that calculation.</p>
<h6>Step 1: translate to the critical equilibrium</h6>
<p>Let <img src="equations/inline-515ea7a7e40f.svg" alt="E=(X,Y)" align="middle"> be a coexistence equilibrium with <img src="equations/inline-6bfc39666ca1.svg" alt="T=0,D\gt 0" align="middle"> and set <img src="equations/inline-b75fb3fc1b2d.svg" alt="\xi=(x-X,y-Y)^{\mathsf T}" align="middle">. Write the original vector field as <img src="equations/inline-c19f6c0d7c77.svg" alt="\mathcal F=(F,G)^{\mathsf T}" align="middle"> and expand at <img src="equations/inline-a9f51566bd67.svg" alt="E" align="middle">:</p>
<p><img src="equations/math-6bab50b49eea.svg" alt="\dot\xi=A\xi+\frac12\mathcal B(\xi,\xi) +\frac16\mathcal C(\xi,\xi,\xi)+O(\|\xi\|^4), \qquad A=J(E)."></p>
<p>The multilinear forms <img src="equations/inline-2ad9ee523b5e.svg" alt="\mathcal B,\mathcal C" align="middle"> contain derivatives of the original equations:</p>
<p><img src="equations/math-df3de2df28fc.svg" alt="\mathcal B_i(a,b)=\sum_{j,k=1}^{2} \frac{\partial^2\mathcal F_i}{\partial\xi_j\partial\xi_k}(E)a_jb_k,"></p>
<p><img src="equations/math-aae4a63e9659.svg" alt="\mathcal C_i(a,b,c)=\sum_{j,k,l=1}^{2} \frac{\partial^3\mathcal F_i}{\partial\xi_j\partial\xi_k\partial\xi_l}(E)a_jb_kc_"></p>
<p>The factors <code>1/2</code> and <code>1/6</code> are already outside the Taylor terms. Do not insert them again into the derivative tensors.</p>
<h6>Step 2: fix the eigenvector normalization</h6>
<p>With <img src="equations/inline-d52503f50a8b.svg" alt="\omega=\sqrt D" align="middle">, solve</p>
<p><img src="equations/math-d74006602dc2.svg" alt="Aq=i\omega q,\qquad A^{\mathsf T}p=-i\omega p, \qquad \bar p^{\mathsf T}q=1."></p>
<p>The report also fixes <img src="equations/inline-dc9cc7d952ba.svg" alt="q_1=1" align="middle">. Since <img src="equations/inline-3e371e64d24c.svg" alt="A_{12}\ne0" align="middle"> at coexistence, a critical eigenvector cannot have a zero first component, so this choice is possible. The complex inner product is <img src="equations/inline-e4d9d1c7ae10.svg" alt="\langle p,v\rangle=\bar p^{\mathsf T}v" align="middle">.</p>
<h6>Step 3: calculate quadratic corrections, then the cubic coefficient</h6>
<p>Define</p>
<p><img src="equations/math-588fba8e3bc4.svg" alt="h_{11}=-A^{-1}\mathcal B(q,\bar q), \qquad h_{20}=(2i\omega I-A)^{-1}\mathcal B(q,q)."></p>
<p>Both inverses exist because the eigenvalues of <img src="equations/inline-559aead08264.svg" alt="A" align="middle"> are <img src="equations/inline-14fdc68e40e2.svg" alt="\pm i\omega" align="middle"> with <img src="equations/inline-1dc58681cf91.svg" alt="\omega\gt 0" align="middle">. Then</p>
<p><img src="equations/math-d7c04abbe729.svg" alt="\begin{aligned} G_{21}=\big\langle p,\;&amp;\mathcal C(q,q,\bar q) +2\mathcal B(q,h_{11})\\ &amp;+\mathcal B(\bar q,h_{2"></p>
<p>This separates the three tensor contributions in the book's Eq. (5.62), making each calculation traceable.</p>
<h6>Step 4: retain the original time and a fixed amplitude convention</h6>
<p>This page uses</p>
<p><img src="equations/math-d66c2e6f8c2b.svg" alt="\boxed{c_H=\frac12\operatorname{Re}G_{21},\qquad \rho=|w_H|.}"></p>
<p>The first Lyapunov coefficient in Kuznetsov's Eq. (5.62) satisfies</p>
<p><img src="equations/math-92463e5df041.svg" alt="\ell_1=\frac{1}{2\omega}\operatorname{Re}G_{21} =\frac{c_H}{\omega}."></p>
<p>For the real amplitude <img src="equations/inline-a5b0c7b7c130.svg" alt="R=2\rho" align="middle">, the cubic coefficient would be <img src="equations/inline-fc46d46339db.svg" alt="c_R=c_H/4" align="middle">. These coefficients can have <strong>different numerical values with the same sign</strong>. We keep the original time and the report's <img src="equations/inline-8c1032a0ed66.svg" alt="c_H" align="middle">. Comparisons with other references or software must also check the eigenvector, amplitude and time conventions.</p>
<p>Section 8.4 substitutes an exact parameter example into these steps.</p>
</details>

</td>
</tr></tbody>
</table>

### 8.4 · Substitute a complete critical example

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), Example3.1: Hopf calculation in the source predator–prey model.</strong> Original equations, moving equilibrium, Jacobian, crossing derivative, tensors, eigenvectors and nonlinear coefficient.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=122">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov (1998), Example 3.1, equations (3.22)–(3.24), pp.101–104. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=122">Source PDF, page 122</a>. The book computes the higher derivatives, eigenvector projections and Lyapunov coefficient for this predator–prey model. Its parameter <img src="equations/inline-4893e9df8b54.svg" alt="\alpha" align="middle" /> is written as <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /> here.</p>
<h4>1. Equations, time convention and critical equilibrium</h4>
<p><img src="equations/math-b3de35f8d93f.svg" alt="\frac{dx_1}{dt}=rx_1(1-x_1)-\frac{cx_1x_2}{a+x_1},\qquad\frac{dx_2}{dt}=-dx_2+\frac{cx_1x_2}{a+x_1}." /></p>
<p>The source assumes <img src="equations/inline-ad9b60d8e297.svg" alt="c&gt;d&gt;0,r&gt;0" align="middle" /> and uses <img src="equations/inline-50122a9c06c5.svg" alt="dt=(a+x_1)d\tau" align="middle" /> to obtain equation (3.23):</p>
<p><img src="equations/math-336336e0e714.svg" alt="\frac{dx_1}{d\tau}=rx_1(a+x_1)(1-x_1)-cx_1x_2,\qquad\frac{dx_2}{d\tau}=-ad x_2+(c-d)x_1x_2." /></p>
<p>The left-column coefficients use the source's <img src="equations/inline-55d1823545b5.svg" alt="\tau" align="middle" />. Our right column keeps our original time. The source critical quantities are</p>
<p><img src="equations/math-613c0e67be0d.svg" alt="a_0=\frac{c-d}{c+d},\qquad E_0=\left(\frac d{c+d},\frac{rc}{(c+d)^2}\right),\qquad\omega^2=\frac{rc^2d(c-d)}{(c+d)^3}." /></p>
<h4>2. Translate and identify the nonlinear terms</h4>
<p>Put <img src="equations/inline-49d230f1a0b9.svg" alt="\xi=x-E_0" align="middle" />. Equation (3.23) becomes exactly</p>
<p><img src="equations/math-fb7fd080b5fb.svg" alt="\begin{aligned}\xi&#x27;_1&amp;=-\frac{cd}{c+d}\xi_2-\frac{rd}{c+d}\xi_1^2-c\xi_1\xi_2-r\xi_1^3,\\\xi&#x27;_2&amp;=\frac{cr(c-d)}{(c+d)^2}\xi_1+(c-d)\xi_1\xi_2.\end{aligned}" /></p>
<p>Thus</p>
<p><img src="equations/math-ed3cbfcb39de.svg" alt="A=\begin{pmatrix}0&amp;-cd/(c+d)\\cr(c-d)/(c+d)^2&amp;0\end{pmatrix}." /></p>
<p>The multilinear forms obtained by differentiating are</p>
<p><img src="equations/math-6bdeceaf8cb0.svg" alt="B(u,v)=\begin{pmatrix}-\frac{2rd}{c+d}u_1v_1-c(u_1v_2+u_2v_1)\\(c-d)(u_1v_2+u_2v_1)\end{pmatrix},\qquad C(u,v,w)=\begin{pmatrix}-6r u_1v_1w_1\\0\end{pmatrix}." /></p>
<p>The factors2 and6 arise from derivatives; the expansion remains <img src="equations/inline-f951f3f1b882.svg" alt="A\xi+B(\xi,\xi)/2+C(\xi,\xi,\xi)/6" align="middle" />.</p>
<h4>3. Use the source's normalised eigenvectors</h4>
<p><img src="equations/math-e18caccca897.svg" alt="q=\begin{pmatrix}cd\\-i\omega(c+d)\end{pmatrix},\qquad p=\frac1{2\omega cd(c+d)}\begin{pmatrix}\omega(c+d)\\-icd\end{pmatrix}." /></p>
<p>Direct multiplication verifies <img src="equations/inline-e7b06c0eebe8.svg" alt="Aq=i\omega q" align="middle" />, <img src="equations/inline-1e87ecb3da0a.svg" alt="A^Tp=-i\omega p" align="middle" />, and</p>
<p><img src="equations/math-e6bbd0ca6ab1.svg" alt="\bar p^Tq=\frac12+\frac12=1." /></p>
<p>Here <img src="equations/inline-7f80b823f78b.svg" alt="q_1=cd" align="middle" />, whereas our right column fixes <img src="equations/inline-dc9cc7d952ba.svg" alt="q_1=1" align="middle" />. Numerical coefficient values therefore require their stated normalisations.</p>
<h4>4. Substitute into the tensors</h4>
<p><img src="equations/math-48e3be3e4546.svg" alt="\begin{aligned}B(q,q)&amp;=\begin{pmatrix}-2rc^2d^3/(c+d)+2ic^2d\omega(c+d)\\-2icd\omega(c^2-d^2)\end{pmatrix},\\B(q,\bar q)&amp;=\begin{pmatrix}-2rc^2d^3/(c+d)\\0\end{pmatrix},\qquad C(q,q,\bar q)=\begin{pmatrix}-6rc^3d^3\\0\end{pmatrix}.\end{aligned}" /></p>
<p>Projection with <img src="equations/inline-7c8d64ad96d1.svg" alt="\bar p^T" align="middle" /> gives the three coefficients on pp.103–104:</p>
<p><img src="equations/math-c80cabe769e3.svg" alt="\begin{aligned}g_{20}&amp;=\frac{cd(c^2-d^2-rd)}{c+d}+i\omega c(c+d),\\g_{11}&amp;=-\frac{rcd^2}{c+d},\qquad g_{21}=-3rc^2d^2.\end{aligned}" /></p>
<h4>5. Calculate the real part and its sign</h4>
<p>Write <img src="equations/inline-bfdb11f0ad2b.svg" alt="g_{20}=U+iV" align="middle" /> and <img src="equations/inline-2d7a8fa06104.svg" alt="g_{11}=W\in\mathbb R" align="middle" />. Then <img src="equations/inline-d139b6ceaf68.svg" alt="\operatorname{Re}(ig_{20}g_{11})=-VW" align="middle" />. In this example</p>
<p><img src="equations/math-97986acd6d94.svg" alt="-VW=-[\omega c(c+d)]\left[-\frac{rcd^2}{c+d}\right]=\omega rc^2d^2." /></p>
<p>Equation (3.20) therefore yields</p>
<p><img src="equations/math-003416e8deb3.svg" alt="\ell_1=\frac{\operatorname{Re}(ig_{20}g_{11}+\omega g_{21})}{2\omega^2}=\frac{\omega rc^2d^2-3\omega rc^2d^2}{2\omega^2}=-\frac{rc^2d^2}{\omega}&lt;0." /></p>
<p>The intermediate tensor vectors and real-part calculation expand the source algebra for checking. The book combines this sign with <img src="equations/inline-0fc04db9accb.svg" alt="\mu&#x27;(a_0)&lt;0" align="middle" /> and obtains a stable small cycle for <img src="equations/inline-e08688ae4390.svg" alt="a&lt;a_0" align="middle" />. The right column repeats these operations for our denominator <img src="equations/inline-ced5e520079a.svg" alt="\beta+y" align="middle" />, original time, actual derivatives and stated normalisation.</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. Our calculation</strong>

<p>At our critical state (X,Y)=(1/5,6/25), T=0,D=7/5 and the full projection gives c_H=−1525/168&lt;0.</p>

<strong>2. Our calculation</strong>

<p>Differentiate the original ODE term by term and use the report's SymPy code to verify the intermediate vectors and c_H; full details expand inside this right-hand cell.</p>

<details><summary><strong>Mathematical Details: full model derivation 8.4</strong></summary>
<p>Take the parameters of Theorem 3.5(i) in report v9:</p>
<p><img src="equations/math-687e72a851d7.svg" alt="(r,k,\alpha,m,\beta,e,d) =\left(1,1,10,\frac{24}{5},\frac6{25},1,2\right)."></p>
<p>The coexistence point is <img src="equations/inline-a8bd2b3e8c8a.svg" alt="E=(1/5,6/25)" align="middle">. Substitution in the original equations gives <img src="equations/inline-0441f03156c9.svg" alt="F(E)=G(E)=0" align="middle">, and</p>
<p><img src="equations/math-28c392ccb5dc.svg" alt="A=\begin{pmatrix}1&amp;-1\\12/5&amp;-1\end{pmatrix}, \qquad T=0, \qquad D=\frac75, \qquad \omega=\frac{\sqrt{35}}5."></p>
<h6>1. Eigenvectors</h6>
<p>One choice satisfying the conventions of Section 8.3 is</p>
<p><img src="equations/math-ec8266acd727.svg" alt="q=\begin{pmatrix}1\\1-i\omega\end{pmatrix}, \qquad p=\begin{pmatrix}\frac12+\frac{i}{2\omega}\\-\frac{i}{2\omega}\end{pm"></p>
<p>Direct multiplication verifies <img src="equations/inline-e7b06c0eebe8.svg" alt="Aq=i\omega q" align="middle">, <img src="equations/inline-b1a306e7fbfd.svg" alt="A^{\mathsf T}p=-i\omega p" align="middle"> and <img src="equations/inline-91d08281da57.svg" alt="\bar p^{\mathsf T}q=1" align="middle">.</p>
<h6>2. Second and third derivatives</h6>
<p>All derivatives below are evaluated at <img src="equations/inline-a9f51566bd67.svg" alt="E" align="middle">.</p>
<table><tbody><tr><td>Component</td><td>Second derivatives: <code>xx</code></td><td><code>xy</code></td><td><code>yy</code></td></tr><tr><td><img src="equations/inline-f67ab10ad4e4.svg" alt="F" align="middle"></td><td><code>6</code></td><td><code>-5</code></td><td><code>25/6</code></td></tr><tr><td><img src="equations/inline-333e0a1e2781.svg" alt="G" align="middle"></td><td><code>0</code></td><td><code>5</code></td><td><code>-25/6</code></td></tr></tbody></table>
<table><tbody><tr><td>Component</td><td>Third derivatives: <code>xxx</code></td><td><code>xxy</code></td><td><code>xyy</code></td><td><code>yyy</code></td></tr><tr><td><img src="equations/inline-f67ab10ad4e4.svg" alt="F" align="middle"></td><td><code>-60</code></td><td><code>0</code></td><td><code>125/6</code></td><td><code>-625/24</code></td></tr><tr><td><img src="equations/inline-333e0a1e2781.svg" alt="G" align="middle"></td><td><code>0</code></td><td><code>0</code></td><td><code>-125/6</code></td><td><code>625/24</code></td></tr></tbody></table>
<p>Mixed partial derivatives are symmetric. For example,</p>
<p><img src="equations/math-8223924e5945.svg" alt="\mathcal B_F(a,b) =6a_1b_1-5(a_1b_2+a_2b_1)+\frac{25}{6}a_2b_2."></p>
<p>Assemble the other tensor components from the tables in the same way.</p>
<h6>3. Quadratic corrections</h6>
<p>Substituting the matrix and tensors gives</p>
<p><img src="equations/math-94d6bfdda806.svg" alt="h_{11}=\begin{pmatrix}30/7\\72/7\end{pmatrix},"></p>
<p><img src="equations/math-821f7a8f166b.svg" alt="h_{20}=\frac1{21} \begin{pmatrix}110+8i\sqrt{35}\\103-29i\sqrt{35}\end{pmatrix}."></p>
<h6>4. Cubic coefficient and conclusion</h6>
<p>Insert these two vectors into the three tensor terms of Section 8.3:</p>
<p><img src="equations/math-684f84c870fd.svg" alt="G_{21}=-\frac{1525}{84}-i\frac{1513\sqrt{35}}{588}."></p>
<p>Therefore,</p>
<p><img src="equations/math-2b9fd6802788.svg" alt="\boxed{c_H=-\frac{1525}{168}&lt;0.}"></p>
<p>The eigenvalues are purely imaginary, but the nonlinear amplitude decays. Thus <strong>at this fixed critical parameter, the equilibrium is a locally asymptotically stable weak focus</strong>. The parameter-dependent periodic-orbit conclusion additionally needs P9's transversality check.</p>
<h6>Reproduce the calculation</h6>
<p><a href="verify_nonlinear_terms.py">verify_nonlinear_terms.py</a> differentiates the original <code>F,G</code> automatically and uses exact rational numbers and radicals. It checks the eigenvectors, <img src="equations/inline-2060c4be4c66.svg" alt="h_{11}" align="middle">, <img src="equations/inline-254046d03320.svg" alt="h_{20}" align="middle">, <img src="equations/inline-1a6e2a52de2b.svg" alt="G_{21}" align="middle"> and <img src="equations/inline-8c1032a0ed66.svg" alt="c_H" align="middle">. With SymPy installed, run from this directory:</p>
<pre><code>
python verify_nonlinear_terms.py
</code></pre>
<p>The same script verifies the weighted identity of Section 8.5. These algebra checks reproduce the coefficients. The local dynamical conclusions also use the invariant-manifold, normal-form and return-map arguments explained here.</p>
</details>

</td>
</tr></tbody>
</table>

### 8.5 · Handle two zero eigenvalues separately

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>García–Giacomini–Grau: inverse integrating factors and the return map.</strong> Theorem2 is derived through the variational equation, followed by the source cubic example and the defect identity needed on the right.</p>
<p><a href="https://arxiv.org/abs/0710.3238v1">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Sources actually examined here.</strong> The double-zero distinction uses Kuznetsov (1998), §8.4.1, equations (8.29)–(8.39), pp.315–317. The relation between a transition map and divergence uses García, Giacomini and Grau, <em>The inverse integrating factor and the Poincaré map</em>, <a href="https://arxiv.org/abs/0710.3238v1">author preprint</a>, Definition 1, Theorem 2, its proof in §2, and Example 1 in §3, equations (1)–(7) and (18)–(20). We derive the source identity before explaining its version with a remainder. This paper does not study our triple predator–prey equilibrium.</p>
<h4>1. Why the one-dimensional reduction no longer applies</h4>
<p>Kuznetsov assumes <img src="equations/inline-f88a40746d62.svg" alt="\operatorname{tr}A_0=\det A_0=0" align="middle" /> and <img src="equations/inline-eb567118bcf6.svg" alt="A_0\ne0" align="middle" />. Cayley–Hamilton gives <img src="equations/inline-5747b8a9468e.svg" alt="A_0^2=0" align="middle" />. Choosing <img src="equations/inline-c9e3429f4424.svg" alt="A_0v_0=0" align="middle" /> and <img src="equations/inline-60ea77231f2e.svg" alt="A_0v_1=v_0" align="middle" /> gives Jordan coordinates with</p>
<p><img src="equations/math-bde532c2ce64.svg" alt="\dot u=v+O(\|(u,v)\|^2),\qquad\dot v=O(\|(u,v)\|^2)." /></p>
<p>Both directions now belong to the centre space. There is no nonzero transverse eigenvalue by which to divide. The book checks the quadratic coefficients for regular BT. If that quadratic term also vanishes, higher-order calculations are needed, as in our triple double-zero case.</p>
<p><strong>Supplementary outgoing-sector calculation for the source BT normal form.</strong> At the critical parameters, the <img src="equations/inline-23d6f9b37783.svg" alt="s=-1" align="middle" /> source equation is <img src="equations/inline-b4b39c915f2b.svg" alt="\dot u=v" align="middle" />, <img src="equations/inline-f27a1dac1c2c.svg" alt="\dot v=u^2-uv" align="middle" />. On <img src="equations/inline-ebdac088b440.svg" alt="v=cu^{3/2}" align="middle" /> with <img src="equations/inline-db7dd4e33fa2.svg" alt="u&gt;0" align="middle" />,</p>
<p><img src="equations/math-8fa4a27d4ed8.svg" alt="\frac d{dt}(v-cu^{3/2})=\left(1-\frac32c^2\right)u^2-cu^{5/2}." /></p>
<p>Choose <img src="equations/inline-af18562042eb.svg" alt="c_-=1/2,c_+=1" align="middle" />. For sufficiently small <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" />, the field points above the lower curve and below the upper curve. Within the resulting outgoing sector, <img src="equations/inline-7ef2d154c1cd.svg" alt="\dot u\ge u^{3/2}/2&gt;0" align="middle" />, so arbitrarily close initial states leave a fixed neighbourhood. Cubic remainders remain of smaller order on this sector. This supplies the source-normal-form counterpart of the double-root argument on the right; the following return-map argument addresses a different, cubic degeneracy.</p>
<h4>2. The object studied by the transition-map paper</h4>
<p>Equation (1) considers an analytic planar field</p>
<p><img src="equations/math-5a479c740347.svg" alt="\mathcal X=P(x,y)\partial_x+Q(x,y)\partial_y,\qquad\operatorname{div}\mathcal X=P_x+Q_y." /></p>
<p>Its Definition 1 calls <img src="equations/inline-de5a6f78116e.svg" alt="V" align="middle" /> an inverse integrating factor when</p>
<p><img src="equations/math-122dc3ab82ca.svg" alt="\mathcal XV=V\operatorname{div}\mathcal X." /></p>
<p>Along a trajectory <img src="equations/inline-83ebedd9f5d0.svg" alt="\phi(t;p)" align="middle" />, the chain rule gives</p>
<p><img src="equations/math-843c20b1e5d0.svg" alt="\frac d{dt}V(\phi(t;p))=V(\phi(t;p))\operatorname{div}\mathcal X(\phi(t;p))." /></p>
<p>Solving this scalar linear equation produces equation (3):</p>
<p><img src="equations/math-6232cc2bd25d.svg" alt="V(\phi(t;p))=V(p)\exp\left[\int_0^t\operatorname{div}\mathcal X(\phi(s;p))\,ds\right]." /></p>
<p>This links the change of a two-variable function along the flow to the divergence integral.</p>
<h4>3. Construct the map between sections</h4>
<p>Near a regular orbit, the authors introduce a longitudinal coordinate <img src="equations/inline-043a718774c5.svg" alt="s" align="middle" /> and a transverse coordinate <img src="equations/inline-1b16b1df538b.svg" alt="n" align="middle" />. Equation (4) is <img src="equations/inline-85f95c189637.svg" alt="\dot n=N(s,n),\dot s=S(s,n)" align="middle" />. Since <img src="equations/inline-e98a8d549f06.svg" alt="S\ne0" align="middle" />,</p>
<p><img src="equations/math-3dc7f9484575.svg" alt="\frac{dn}{ds}=F(s,n)=\frac{N(s,n)}{S(s,n)}." /></p>
<p>Let <img src="equations/inline-d588e4003ac5.svg" alt="\Psi(s;\sigma)" align="middle" /> have initial condition <img src="equations/inline-69af6b29f46c.svg" alt="\Psi(0;\sigma)=\sigma" align="middle" />. The map from <img src="equations/inline-b10f271a7654.svg" alt="s=0" align="middle" /> to <img src="equations/inline-d8145008250d.svg" alt="s=L" align="middle" /> is <img src="equations/inline-568088ed9570.svg" alt="\Pi(\sigma)=\Psi(L;\sigma)" align="middle" />. The transformed inverse integrating factor satisfies equation (6):</p>
<p><img src="equations/math-4190d9f45698.svg" alt="\widetilde V_s+F\widetilde V_n=F_n\widetilde V." /></p>
<p>This relation is constructed on regular portions of trajectories. It does not by itself establish stability of a nilpotent singularity.</p>
<h4>4. Theorem 2: compare two scalar linear equations</h4>
<p>Differentiate <img src="equations/inline-490f861539ba.svg" alt="\Psi_s=F(s,\Psi)" align="middle" /> with respect to the initial value <img src="equations/inline-9c3245dfb4ac.svg" alt="\sigma" align="middle" /> and put <img src="equations/inline-e28c3d157f7c.svg" alt="J=\partial_\sigma\Psi" align="middle" />:</p>
<p><img src="equations/math-4d03f7578306.svg" alt="J_s=F_n(s,\Psi)J,\qquad J(0;\sigma)=1,\qquad J(s;\sigma)=\exp\int_0^sF_n(\eta,\Psi(\eta;\sigma))d\eta." /></p>
<p>The derivative of the factor along the same solution is</p>
<p><img src="equations/math-61ce4dff0f0c.svg" alt="\frac d{ds}\widetilde V(s,\Psi)=\widetilde V_s+F\widetilde V_n=F_n(s,\Psi)\widetilde V(s,\Psi)." /></p>
<p>The two quantities satisfy the same linear equation. Hence</p>
<p><img src="equations/math-e168ea32b113.svg" alt="\widetilde V(s,\Psi(s;\sigma))=\widetilde V(0,\sigma)J(s;\sigma)." /></p>
<p>At <img src="equations/inline-d8145008250d.svg" alt="s=L" align="middle" />, this becomes equation (7):</p>
<p><img src="equations/math-667a90e4e459.svg" alt="\widetilde V(L,\Pi(\sigma))=\widetilde V(0,\sigma)\Pi&#x27;(\sigma)." /></p>
<p>These are the actual steps in the source proof.</p>
<h4>5. Work through a member of the paper's explicit example</h4>
<p>In the cubic family of §3, Example 1, choose its permitted parameters <img src="equations/inline-232de95e8a0f.svg" alt="m_1=-2,m_2=1" align="middle" /> and assume <img src="equations/inline-2ce388b15947.svg" alt="\lambda\ne0" align="middle" />. The system becomes</p>
<p><img src="equations/math-e6829a92d7b2.svg" alt="\begin{aligned}\dot x&amp;=\lambda x(1-2R^2)-y(1-R^2),\\\dot y&amp;=x(1-R^2)+\lambda y(1-2R^2),\qquad R^2=x^2+y^2.\end{aligned}" /></p>
<p>This is an explicit member of the source family; the polar calculation below expands it. The factor in equation (19) is now</p>
<p><img src="equations/math-1aff58ede24a.svg" alt="V=R^2(1-2R^2)." /></p>
<p>Direct differentiation gives <img src="equations/inline-6dcb82316db6.svg" alt="\operatorname{div}\mathcal X=2\lambda-8\lambda R^2" align="middle" /> and</p>
<p><img src="equations/math-c73033b577b6.svg" alt="\mathcal XV=(2R-8R^3)\lambda R(1-2R^2)=(2\lambda-8\lambda R^2)V." /></p>
<p>Thus the defining identity holds. Polar coordinates give <img src="equations/inline-ec5f764e17c0.svg" alt="\dot R=\lambda R(1-2R^2)" align="middle" /> and <img src="equations/inline-0253d8a54c13.svg" alt="\dot\theta=1-R^2" align="middle" />. The nonzero cycle has <img src="equations/inline-4a70212974e4.svg" alt="R=1/\sqrt2" align="middle" />, angular speed <img src="equations/inline-d939926f0544.svg" alt="1/2" align="middle" />, and period <img src="equations/inline-4d0062b0bc02.svg" alt="4\pi" align="middle" />. The radial derivative on it is <img src="equations/inline-91eb61cb9bbc.svg" alt="-2\lambda" align="middle" />, so</p>
<p><img src="equations/math-70f8bd8fb995.svg" alt="\Pi&#x27;(0)=e^{-2\lambda\,4\pi}=e^{-8\pi\lambda}." /></p>
<p>This agrees with the source's <img src="equations/inline-f4b93c97a77b.svg" alt="\beta_1=-2\lambda T" align="middle" />. The cycle attracts for <img src="equations/inline-a434656608f3.svg" alt="\lambda&gt;0" align="middle" /> and repels for <img src="equations/inline-de9795f4cefa.svg" alt="\lambda&lt;0" align="middle" />.</p>
<h4>5a. Derive the source example's implicit return map</h4>
<p>For the same <img src="equations/inline-232de95e8a0f.svg" alt="m_1=-2,m_2=1" align="middle" /> member, the source section coordinate is <img src="equations/inline-9f4f35aa7a72.svg" alt="\sigma=1-\sqrt2R" align="middle" />; the cycle is <img src="equations/inline-387b5b6861ac.svg" alt="\sigma=0" align="middle" />. On its inner side, <img src="equations/inline-b03673736d75.svg" alt="0&lt;\sigma&lt;1" align="middle" />. Divide the radial equation by the angular equation:</p>
<p><img src="equations/math-b4edc302f7ca.svg" alt="\frac{dR}{d\theta}=\frac{\lambda R(1-2R^2)}{1-R^2},\qquad\frac{1-R^2}{R(1-2R^2)}=\frac1R+\frac{R}{1-2R^2}." /></p>
<p>Integrating over one positive turn, with starting radius <img src="equations/inline-9eb12de9c970.svg" alt="R_0" align="middle" /> and return radius <img src="equations/inline-8996cf56d8c9.svg" alt="R_1" align="middle" />, gives</p>
<p><img src="equations/math-6fa65b629d56.svg" alt="\log\frac{R_1}{R_0}-\frac14\log\frac{1-2R_1^2}{1-2R_0^2}=2\pi\lambda." /></p>
<p>Since <img src="equations/inline-96d68f671f81.svg" alt="R_0=(1-\sigma)/\sqrt2" align="middle" /> and <img src="equations/inline-e980a7097dc9.svg" alt="R_1=(1-\Pi(\sigma))/\sqrt2" align="middle" />, exponentiation yields the real inner-side version of equation (20):</p>
<p><img src="equations/math-f7084c7313bf.svg" alt="\frac{(1-\Pi(\sigma))^2}{\sqrt{\Pi(\sigma)(2-\Pi(\sigma))}}=e^{4\pi\lambda}\frac{(1-\sigma)^2}{\sqrt{\sigma(2-\sigma)}}." /></p>
<p>As <img src="equations/inline-9a07a11daa25.svg" alt="\sigma\downarrow0" align="middle" />, both sides have leading inverse-square-root behaviour. Thus <img src="equations/inline-407b266a8daf.svg" alt="\Pi(\sigma)/\sigma\to e^{-8\pi\lambda}" align="middle" />, recovering the multiplier by direct integration. This is a supplementary derivation of the paper's actual implicit map, not a return formula for our predator–prey model.</p>
<h4>6. Derive the identity with a defect needed on the right</h4>
<p>Our auxiliary polynomial does not satisfy the exact inverse-integrating-factor equation. Keep its defect:</p>
<p><img src="equations/math-1225acc06c77.svg" alt="D_V=\frac{\mathcal XV}{V}-\operatorname{div}\mathcal X." /></p>
<p>The chain rule still gives the exact one-turn identity</p>
<p><img src="equations/math-5d8d344a24f2.svg" alt="\log\frac{V(\text{return})}{V(\text{start})}=\int\operatorname{div}\mathcal X\,dt+\int D_V\,dt." /></p>
<p>The planar section-derivative formula, on <img src="equations/inline-6abb94c3b744.svg" alt="u=0,w&gt;0" align="middle" /> with normal speed <img src="equations/inline-b777f5f6e9b2.svg" alt="\dot u=w" align="middle" />, is</p>
<p><img src="equations/math-4fb3256635e4.svg" alt="\Pi&#x27;(w)=\frac{w}{\Pi(w)}\exp\int\operatorname{div}\mathcal X\,dt." /></p>
<p>Since our construction has <img src="equations/inline-b73c6df9c383.svg" alt="V(0,w)=w^2" align="middle" />, combining these equations yields</p>
<p><img src="equations/math-974e7965e1c0.svg" alt="\Pi&#x27;(w)=\frac{\Pi(w)}w e^{-I(w)},\qquad I(w)=\int D_V\,dt." /></p>
<p>This adapts the source's comparison between evolution of a factor and the section derivative. It does not identify our polynomial as an exact inverse integrating factor.</p>
<h4>7. What the model-specific calculation must still establish</h4>
<p>Small trajectories must complete a turn, <img src="equations/inline-7a5f9265e230.svg" alt="\Pi(w)/w" align="middle" /> must tend to 1, and <img src="equations/inline-c3028a0b80c1.svg" alt="I(w)" align="middle" /> must be positive. Together these yield</p>
<p><img src="equations/math-4a1733c9a405.svg" alt="\frac d{dw}\log\frac{\Pi(w)}w=\frac{e^{-I(w)}-1}{w}&lt;0,\qquad0&lt;\Pi(w)&lt;w." /></p>
<p>The right column therefore retains the weighted expansion, positive quartic form, auxiliary coefficients, angular velocity and remainder estimates. The source supplies a verifiable return-derivative mechanism; the sign establishing contraction at our triple double-zero point comes from those additional computations.</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. Our calculation</strong>

<p>With D=T=0, a double root has a nonzero quadratic term and an outgoing sector, so the equilibrium is unstable. A triple root needs the separate weighted return-map calculation below.</p>

<strong>2. Our calculation</strong>

<p>For the triple double-zero point, the positive defect integral makes each sufficiently small return contract and proves local asymptotic stability of a nilpotent focus.</p>

<details><summary><strong>Mathematical Details: full model derivation 8.5</strong></summary>
<p>Here <img src="equations/inline-31168bc0570e.svg" alt="D=T=0" align="middle">. Since <img src="equations/inline-af642b5c5d18.svg" alt="F_y(E)\ne0" align="middle">, the Jacobian is a nonzero nilpotent matrix: two zero eigenvalues do not mean that the matrix itself vanishes. The formula dividing by <img src="equations/inline-e632b7095b0b.svg" alt="T" align="middle"> in Section 8.1 is unavailable.</p>
<h6>A. Double root: construct an outgoing sector</h6>
<p>Continue with <img src="equations/inline-63d7574469f1.svg" alt="u=x-z,w=F(x,y)" align="middle">. Then</p>
<p><img src="equations/math-a6fb862301d1.svg" alt="\dot u=w, \qquad \dot w=b_2u^2+O(|u|^3+|uw|+w^2),"></p>
<p><img src="equations/math-9b4067d4d08f.svg" alt="b_2=-\frac{d\theta P''(z)}2\ne0."></p>
<p>If necessary reflect both coordinates, <img src="equations/inline-9fcea40b24e6.svg" alt="(u,w)\mapsto(-u,-w)" align="middle">, to obtain <img src="equations/inline-0c6f2417350d.svg" alt="b_2\gt 0" align="middle"> while retaining <img src="equations/inline-b777f5f6e9b2.svg" alt="\dot u=w" align="middle">. On <img src="equations/inline-93fe12139bdb.svg" alt="w=c u^{3/2}" align="middle"> with <img src="equations/inline-eb5a30afeb53.svg" alt="u\gt 0" align="middle">, calculate</p>
<p><img src="equations/math-b77fd85e42cb.svg" alt="\frac{d}{dt}\left(w-c u^{3/2}\right) =\left(b_2-\frac32c^2\right)u^2+o(u^2)."></p>
<p>Choose</p>
<p><img src="equations/math-84bf06e94429.svg" alt="0&lt;c_-&lt;\sqrt{2b_2/3}&lt;c_+."></p>
<p>At the lower boundary <img src="equations/inline-f6f7088e06ee.svg" alt="w=c_-u^{3/2}" align="middle"> the field points above it; at the upper boundary <img src="equations/inline-2c024c25d5da.svg" alt="w=c_+u^{3/2}" align="middle"> it points below it. The two curves trap a narrow outgoing wedge locally. Within it, <img src="equations/inline-5d1137f4e3a0.svg" alt="\dot u\ge c_-u^{3/2}\gt 0" align="middle">, so initial states arbitrarily close to the origin eventually leave a fixed small neighbourhood.</p>
<p>This proves instability of the double-root, double-zero equilibrium. Together with Section 8.1, it covers every double coexistence equilibrium.</p>
<h6>B. Triple root: identify the necessary nonlinear terms</h6>
<p>Set</p>
<p><img src="equations/math-23aa02ea0754.svg" alt="\zeta=\frac{s}{z},\qquad 0&lt;\zeta&lt;\frac13."></p>
<p>This is a parameter ratio used in the proof, without replacing the original variables or time. Comparing coefficients in <img src="equations/inline-0410fa43b763.svg" alt="P(x)=a_f(x-z)^3" align="middle"> and using <img src="equations/inline-e30c674dbe7d.svg" alt="T=0" align="middle"> gives</p>
<p><img src="equations/math-db8a0c40c50c.svg" alt="\begin{aligned} a_f&amp;=\frac{m\zeta}{z^2},\qquad r=m(1-3\zeta),\\ \frac\beta e&amp;=z(1-\zeta),\qquad d=\frac{m\zeta}{"></p>
<p><img src="equations/math-f67aa58b02ad.svg" alt="f(z+u)=m(1-\zeta)+\frac{m\zeta}{z}u-\frac{m\zeta}{z^2}u^2."></p>
<p>In particular, <img src="equations/inline-082be3bb9e5f.svg" alt="r\gt 0" align="middle"> supplies the bound <img src="equations/inline-11902bb8a164.svg" alt="\zeta\lt 1/3" align="middle">.</p>
<p>To reproduce the expansion, write <img src="equations/inline-9167fc5bc9ba.svg" alt="x=z+u" align="middle"> and <img src="equations/inline-2d3e67eb0d5e.svg" alt="H=f(x)-w/x" align="middle">. The identity <img src="equations/inline-28c8edcc2add.svg" alt="w=F(x,y)" align="middle"> gives <img src="equations/inline-086adae6f242.svg" alt="y=\beta H/(m-H)" align="middle">, hence</p>
<p><img src="equations/math-5c95af263b10.svg" alt="\Phi(u,w)=\left(xf'(x)+\frac wx\right)w -\frac{xH(m-H)}m\left(\frac{ex(m-H)}\beta-d\right)."></p>
<p>Assign weights <code>1,2</code> to <code>u,w</code>. Write <img src="equations/inline-94b5b286ddd4.svg" alt="O_{\mathrm w}(n)" align="middle"> for terms of weighted degree at least <img src="equations/inline-1b16b1df538b.svg" alt="n" align="middle">. Then</p>
<p><img src="equations/math-1c007bc3b980.svg" alt="\dot w=-Au^3+Buw+\Phi_4(u,w)+O_{\mathrm w}(5),"></p>
<p><img src="equations/math-14aa886581d1.svg" alt="A=\frac{m^2\zeta^2}{z^2}, \qquad B=-\frac{m\zeta}{z(1-\zeta)},"></p>
<p><img src="equations/math-1664d52e2e5b.svg" alt="Mathematical formula"></p>
<p>Weights only organize Taylor terms; physical time has not been nondimensionalised.</p>
<h6>C. An explicit auxiliary identity</h6>
<p>Since <img src="equations/inline-149c7bc75aac.svg" alt="B^2/A=1/(1-\zeta)^2\lt 9/4\lt 8" align="middle">, the weighted quartic form below is positive definite:</p>
<p><img src="equations/math-baf28ad0fb39.svg" alt="\begin{aligned} Q&amp;=w^2-\frac B2u^2w+\frac A2u^4\\ &amp;=\left(w-\frac B4u^2\right)^2 +\frac{8A-B^2}{16}u^4. \end{ali"></p>
<p>Take <img src="equations/inline-201070a8ac04.svg" alt="V=Q+\eta_5u^5+\eta_{31}u^3w" align="middle">. To make the calculation explicit, set <img src="equations/inline-251c9e640a89.svg" alt="L=25\zeta^2-50\zeta+22" align="middle"> and choose</p>
<p><img src="equations/math-a71e5bba2312.svg" alt="\eta_5=\frac{m^2\zeta^2(30\zeta^3-57\zeta^2+21\zeta+2)} {2z^3(1-\zeta)L},"></p>
<p><img src="equations/math-302cb01d1736.svg" alt="\eta_{31}=\frac{m\zeta(60\zeta^4-213\zeta^3+280\zeta^2-164\zeta+36)} {2z^2(1-\zeta)^2L}."></p>
<p>For <img src="equations/inline-c17f8c2f7542.svg" alt="\mathcal X=(w,\Phi)" align="middle">, let <img src="equations/inline-4ca3e05c8f4f.svg" alt="\mathcal XV" align="middle"> denote differentiation along the field. Substitution and coefficient matching yield</p>
<p><img src="equations/math-0a4dfb07f865.svg" alt="\mathcal XV-(\operatorname{div}\mathcal X)V =\Lambda u^2Q+O_{\mathrm w}(7),"></p>
<p><img src="equations/math-af23433d286c.svg" alt="\boxed{\Lambda=\frac{m\zeta(15\zeta^2-27\zeta+10)}{z^2L}&gt;0.}"></p>
<p>On <img src="equations/inline-16159cdd0136.svg" alt="0\lt \zeta\lt 1/3" align="middle">, both relevant quadratic polynomials decrease, and at <code>1/3</code> they remain <code>8/3</code> and <code>73/9</code>. The numerator and denominator are therefore positive. The <a href="verify_nonlinear_terms.py">verification script</a> checks exact cancellation at weight five and the identity <img src="equations/inline-36b27c9cc3ed.svg" alt="\Lambda u^2Q" align="middle"> at weight six.</p>
<p><strong>This does not assert that <img src="equations/inline-a91c6ff76f82.svg" alt="\dot V\lt 0" align="middle">.</strong> The identity includes the divergence and determines contraction over a complete return.</p>
<h6>D. From the identity to return contraction</h6>
<p>Write</p>
<p><img src="equations/math-108c60b6e6ff.svg" alt="u=R\cos\varphi,\qquad w=\sqrt A\,R^2\sin\varphi."></p>
<p>Set <img src="equations/inline-ebfd3d331951.svg" alt="C=\cos\varphi,S=\sin\varphi" align="middle">. Differentiating these coordinate expressions and substituting the leading field gives</p>
<p><img src="equations/math-0d51425551d6.svg" alt="\frac{\dot\varphi}{R} =\frac{-\sqrt A(C^4+2S^2)+BC^2S}{C^2+2S^2}+O(R)."></p>
<p>The denominator is positive. The negative numerator is the quadratic form <img src="equations/inline-22821d4c2270.svg" alt="\sqrt A(a^2+2b^2)-Bab" align="middle"> with <img src="equations/inline-d0b453fcac30.svg" alt="a=C^2,b=S" align="middle">. Since <img src="equations/inline-b8e948366837.svg" alt="B^2\lt 8A" align="middle">, this form is positive definite, so the angular velocity is strictly negative sufficiently near the origin. Also <img src="equations/inline-f3b1b5c99e6f.svg" alt="\dot R=O(R^2)" align="middle">, which keeps <img src="equations/inline-8c2574892063.svg" alt="R" align="middle"> comparable to its initial value over a turn.</p>
<p>The leading field is reversible under <img src="equations/inline-08fe892449e5.svg" alt="(u,w,t)\mapsto(-u,w,-t)" align="middle"> and its return has no leading radial drift. For the return map <img src="equations/inline-77910d733722.svg" alt="\Pi(w)" align="middle"> on the positive <img src="equations/inline-50e721e49c01.svg" alt="w" align="middle">-axis, this gives <img src="equations/inline-2bc3e7cc8d14.svg" alt="\Pi(w)/w\to1" align="middle">.</p>
<p>During one turn, <img src="equations/inline-8c2574892063.svg" alt="R" align="middle"> is comparable to its initial value <img src="equations/inline-9eb12de9c970.svg" alt="R_0" align="middle"> and elapsed time is <img src="equations/inline-810a7170204c.svg" alt="O(1/R_0)" align="middle">. Consequently,</p>
<p><img src="equations/math-c9db1c49b222.svg" alt="I=\int\left(\frac{\mathcal XV}{V}-\operatorname{div}\mathcal X\right)dt =\int\Lambda u^2\,dt+O(R_0^2)&gt;0"></p>
<p>for sufficiently small nonzero <img src="equations/inline-9eb12de9c970.svg" alt="R_0" align="middle">: the leading term is positive of order <img src="equations/inline-9eb12de9c970.svg" alt="R_0" align="middle">. Also, <img src="equations/inline-b73c6df9c383.svg" alt="V(0,w)=w^2" align="middle">, so</p>
<p><img src="equations/math-6edd87cd2ccf.svg" alt="\int\frac{\mathcal XV}{V}\,dt =2\log\frac{\Pi(w)}w."></p>
<p>The derivative formula for a planar return map gives</p>
<p><img src="equations/math-6d28302dd857.svg" alt="\Pi'(w)=\frac{w}{\Pi(w)} \exp\left(\int\operatorname{div}\mathcal X\,dt\right) =\frac{\Pi(w)}w e^{-I}."></p>
<p>Hence,</p>
<p><img src="equations/math-3cbdb3e257c6.svg" alt="\frac{d}{dw}\log\frac{\Pi(w)}w =\frac{e^{-I}-1}{w}&lt;0."></p>
<p>As <img src="equations/inline-96f87f51e058.svg" alt="w\downarrow0" align="middle">, the logarithm tends to zero. Thus <img src="equations/inline-03536a85b4d0.svg" alt="0\lt \Pi(w)\lt w" align="middle">: each return is closer to the equilibrium. The trajectory segments between returns also remain locally bounded and approach the origin. The triple double-zero equilibrium is therefore a <strong>locally asymptotically stable nilpotent focus</strong>.</p>
<p>This proves the equality case <img src="equations/inline-f04a8e6409d2.svg" alt="z=s+\beta/e" align="middle"> at fixed parameters. The report does not claim a complete parameter-unfolding classification of this triple double-zero point.</p>
<p>Source: the proof of Theorem 3.3(ii) in report v9, pp. 13–14. The expansion and auxiliary coefficients are written out here to allow direct reproduction.</p>
<h5>References and Report Locations</h5>
<p>1. <strong>Kuznetsov, Y. A. (1998).</strong> <em>Elements of Applied Bifurcation Theory</em>, 2nd ed., Springer. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf">Second-edition source PDF</a> · <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=98">Chapter 3</a> · <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=173">Chapter 5</a>. This page uses §§3.4–3.5, 5.1.1, 5.4 and Eq. (5.62).</p>
<p>2. <strong>Group 2, Report_Group2_v9.</strong> §3.2.3, Theorem 3.3(i), (ii), (v); Eqs. (3.13), (3.14), (3.28), (3.32), (3.33). The worked Hopf example is Theorem 3.5(i). The version matters: earlier reports have different theorem numbers.</p>
<p>3. <strong>MATH3082_Group_Presentation_v4, Slide 08.</strong> The main text follows the slide's repeated-root and imaginary-eigenvalue cases. Expanded derivations follow report v9, with key algebra reproduced by the Python script in this directory.</p>
<p><a href="../Detailed%20Explanation%20for%20Slide%2007/README_EN.md">Back to Slide 07</a> · <a href="../Detailed%20Explanation%20for%20Slide%2009/README_EN.md">Continue to Slide 09</a></p>
<p><strong>Equation source:</strong> <a href="equations/source.json">complete LaTeX</a> · <a href="../scripts/render_equations.mjs">SVG renderer</a>. The vector formulas remain readable inside expanded notes.</p>
<p><strong>Report source:</strong> <a href="../references/report-v9/Report_Group2_v9.tex">Report_Group2_v9.tex</a> · <a href="../references/README.md">Source materials and reproduction</a></p>
</details>

</td>
</tr></tbody>
</table>

