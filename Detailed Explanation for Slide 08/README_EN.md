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

**Read horizontally across every matched step.** The left cell shows the documented theoretical operation; the right cell applies it to the original dimensional equations. The complete derivation remains expandable within its corresponding model cell.

### 8.1 · The centre manifold at a repeated root

<table><thead><tr><th width="50%">Literature — actual mathematical steps</th><th width="50%">Our model — matching computation</th></tr></thead><tbody>
<tr><td><strong>1. Theoretical procedure</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Kuznetsov §5.1: when one eigenvalue is zero and the transverse eigenvalue is nonzero, find the centre subspace and solve the manifold invariance equation.</p></td><td><strong>1. Our calculation</strong><p>At repeated root z, P(z)=P′(z)=0 and D=0, so the spectrum is 0 and T. For T≠0 use local coordinates u=x−z and w=F(x,y).</p></td></tr>
<tr><td><strong>2. Theoretical procedure</strong><p>The first nonzero centre-direction term matters: a quadratic term causes one-sided repulsion, while a cubic term acts on both sides; the transverse sign of T also matters.</p></td><td><strong>2. Our calculation</strong><p>Substitute our original F,G into the invariance equation: the quadratic term at a double root destabilizes it; at a triple root the cubic term must be combined with the sign of T.</p><details><summary><strong>Mathematical Details: full model derivation 8.1</strong></summary>
<h6>Model and notation</h6>
<p><img src="equations/math-22cf12f0d3ca.svg" alt="\begin{aligned} \dot x&amp;=F(x,y)=xf(x)-\frac{mxy}{\beta+y},\\ \dot y&amp;=G(x,y)=y\left(\frac{emx}{\beta+y}-d\right),\" /></p>
<p>All parameters are positive. From P5, coexistence equilibria satisfy</p>
<p><img src="equations/math-10bc3ddf8ba3.svg" alt="P(X)=mX-\frac{d\beta}{e}-Xf(X)=0, \qquad Y=\frac{emX}{d}-\beta, \qquad s&lt;X&lt;k." /></p>
<p>At the repeated root write <code>X=z</code> and <code>\theta=1-s/z\gt 0</code>. P7 gives</p>
<p><img src="equations/math-af6384277b12.svg" alt="T=zf'(z)-d\theta, \qquad D=d\theta P'(z)." /></p>
<p>The conditions <code>P(z)=P'(z)=0</code> imply</p>
<p><img src="equations/math-6616bd208503.svg" alt="m-f(z)=\frac{d\beta}{ez}, \qquad P'(z)=m-f(z)-zf'(z)=0." /></p>
<p>Therefore,</p>
<p><img src="equations/math-f323bf894b8d.svg" alt="z^2f'(z)=\frac{d\beta}{e}, \qquad \boxed{T=\frac d z\left(s+\frac\beta e-z\right),\quad D=0.}" /></p>
<p>The characteristic equation is <code>\lambda(\lambda-T)=0</code>. <strong>The following one-dimensional reduction requires <code>T\ne0</code></strong>: one direction has a zero eigenvalue, while the other remains controlled by a nonzero eigenvalue. This is the centre-manifold setting of Kuznetsov's Chapter 5.</p>
<h6>Why choose these local coordinates?</h6>
<p>Define</p>
<p><img src="equations/math-34492cfb75ee.svg" alt="u=x-z,\qquad w=F(x,y)." /></p>
<p>Since</p>
<p><img src="equations/math-ff485e8250a8.svg" alt="F_y=-\frac{m\beta x}{(\beta+y)^2}&lt;0," /></p>
<p>the transformation is locally invertible near the coexistence point. Its first equation is simply <code>\dot u=w</code>. This is a local coordinate change; time is unchanged.</p>
<p>Write <code>\dot w=\Phi(u,w)</code>. On <code>w=0</code>, the prey nullcline is</p>
<p><img src="equations/math-306967d93590.svg" alt="Y_F(x)=\frac{\beta f(x)}{m-f(x)}." /></p>
<p>The chain rule gives <code>\dot w=F_xF+F_yG</code>, hence</p>
<p><img src="equations/math-3061791796d1.svg" alt="\Phi(u,0)=-q_{\mathrm{loc}}(z+u)P(z+u)," /></p>
<p><img src="equations/math-99f2196ba133.svg" alt="q_{\mathrm{loc}}(x)=\frac{emxY_F(x)}{(\beta+Y_F(x))^2}, \qquad q_{\mathrm{loc}}(z)=d\theta&gt;0." /></p>
<p>The transformed linear matrix is</p>
<p><img src="equations/math-fc33a77f03f2.svg" alt="\begin{pmatrix}0&amp;1\\0&amp;T\end{pmatrix}," /></p>
<p>so <code>\Phi_w(0,0)=T</code>.</p>
<h6>Match coefficients on the centre manifold</h6>
<p>For multiplicity <code>\ell=2</code> or <code>3</code>, write</p>
<p><img src="equations/math-51ed406a62bd.svg" alt="P(z+u)=p_\ell u^\ell+O(u^{\ell+1}), \qquad p_\ell\ne0." /></p>
<p>Take a centre manifold <code>w=h(u)</code> with <code>h(0)=h'(0)=0</code>. Invariance requires</p>
<p><img src="equations/math-c5bd5a243178.svg" alt="h'(u)h(u)=\Phi(u,h(u))." /></p>
<p>For <code>\ell=3</code>, the quadratic coefficient equation first gives <code>T h_2=0</code>, so <code>h_2=0</code>. For either multiplicity, we can then write <code>h(u)=a_\ell u^\ell+O(u^{\ell+1})</code>. The left side begins at order <code>2\ell-1\gt \ell</code>, while the coefficient of <code>u^\ell</code> on the right is</p>
<p><img src="equations/math-4740384482df.svg" alt="T a_\ell-d\theta p_\ell." /></p>
<p>Setting it to zero gives Eq. (3.28) of report v9:</p>
<p><img src="equations/math-15dee30ffe95.svg" alt="\boxed{\dot u=\frac{d\theta p_\ell}{T}u^\ell+O(u^{\ell+1}).}" /></p>
<h6>How does the leading term determine stability?</h6>
<p><strong>Double root:</strong> <code>p_2=P''(z)/2\ne0</code>. The leading reduced term is <code>a_2u^2</code>. If <code>a_2\gt 0</code>, sufficiently small nonzero <code>u</code> moves towards larger values: one side approaches zero and the other moves away. If <code>a_2\lt 0</code>, the sides are reversed. The escaping side rules out Lyapunov stability.</p>
<p><strong>Triple root:</strong> the leading polynomial coefficient is</p>
<p><img src="equations/math-02deb6e465c1.svg" alt="p_3=\frac{r\alpha}{k}&gt;0." /></p>
<p>For <code>T\lt 0</code>, the centre equation has the form <code>\dot u=-c u^3+\cdots</code> with <code>c\gt 0</code>, so both sides approach zero. The transverse eigenvalue is also negative, giving local asymptotic stability. For <code>T\gt 0</code>, the reduced equation is <code>\dot u=c u^3+\cdots</code> and both centre sides repel; the transverse direction also repels.</p>
<p>The trace formula identifies these cases with <code>z\gt s+\beta/e</code> and <code>z\lt s+\beta/e</code>. <strong>Equality cannot be substituted into a formula containing <code>1/T</code></strong>; Section 8.5 treats it separately.</p>
<p>Source: report v9, Theorem 3.3(ii), Eqs. (3.14), (3.28), and their proof.</p>
</details></td></tr>
</tbody></table>

### 8.2 · Amplitude at an imaginary-eigenvalue point

<table><thead><tr><th width="50%">Literature — actual mathematical steps</th><th width="50%">Our model — matching computation</th></tr></thead><tbody>
<tr><td><strong>1. Theoretical procedure</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Kuznetsov's Hopf analysis starts from T=0,D&gt;0 and nonzero imaginary eigenvalues, yielding a critical amplitude normal form.</p></td><td><strong>1. Our calculation</strong><p>Our λ²−Tλ+D=0 gives λ=±i√D; with small oscillation amplitude ρ, the reduced equation is ρ̇=c_Hρ³+o(ρ³).</p></td></tr>
<tr><td><strong>2. Theoretical procedure</strong><p>Pure imaginary eigenvalues are insufficient for a nondegenerate Hopf bifurcation: check the crossing along the moving equilibrium branch and compute the cubic coefficient.</p></td><td><strong>2. Our calculation</strong><p>At the critical parameter c_H&lt;0 damps small amplitudes and c_H&gt;0 amplifies them; Slide 09 calculates the total trace derivative along m.</p><details><summary><strong>Mathematical Details: full model derivation 8.2</strong></summary>
<p>When <code>T=0,D\gt 0</code>, the eigenvalues are <code>\pm i\omega</code>, where <code>\omega=\sqrt D\gt 0</code>. Small perturbations rotate in the linear system, with no linear growth or decay.</p>
<p>The original system also contains quadratic, cubic and higher-order terms. After a local normal-form transformation, let <code>w_H</code> be the complex oscillation coordinate and <code>\rho=|w_H|</code>. At the critical parameter,</p>
<p><img src="equations/math-f279bfe93be0.svg" alt="\dot\rho=c_H\rho^3+O(\rho^5), \qquad \dot\varphi=\omega+O(\rho^2)." /></p>
<p>The original model is analytic near a positive equilibrium, so the required finite-order normal-form transformations are available. The weaker expression in the main text, <code>\dot\rho=c_H\rho^3+o(\rho^3)</code>, already suffices when <code>c_H\ne0</code>.</p>
<p>These equations answer separate questions: <code>\varphi</code> describes rotation, and <code>\rho</code> describes approach to or departure from the equilibrium. <strong>Rotation does not imply constant amplitude.</strong></p>
<p>For the cubic truncation <code>\dot\rho=c_H\rho^3</code>, separation of variables gives</p>
<p><img src="equations/math-ffe43ca975c2.svg" alt="\frac{1}{\rho(t)^2}=\frac{1}{\rho_0^2}-2c_H t." /></p>
<p>• For <code>c_H\lt 0</code>, the amplitude decays slowly to zero: the critical equilibrium is an attracting weak focus.</p>
<p>• For <code>c_H\gt 0</code>, small amplitudes grow: it is a repelling weak focus. The truncated equation is only a local explanation; its apparent finite-time blow-up is not a conclusion about the original populations.</p>
<p>• For <code>c_H=0</code>, the cubic term gives no decision. Fifth- or higher-order terms may be needed; vanishing <code>c_H</code> does not establish a centre.</p>
<p>Our system has two dimensions. At an imaginary pair, its centre space is already the whole plane. We therefore use a <strong>planar normal form</strong>, without reducing the state space to one dimension. The amplitude equation extracts the radial behaviour.</p>
<h6>Connection to P9</h6>
<p>P8 fixes the critical parameter. If a parameter <code>\lambda</code> is then varied, calculate along the moving equilibrium</p>
<p><img src="equations/math-61c4593d2617.svg" alt="\sigma_\lambda=\frac12\widehat T'(\lambda_H), \qquad \Delta\lambda=\lambda-\lambda_H." /></p>
<p>The original-time amplitude equation becomes</p>
<p>![\dot\rho=\rho\left\[\sigma_\lambda\Delta\lambda+c_H\rho^2 +O\!\left((\Delta\lambda)^2+|\Delta\lambda|\rho^2+\rho^4\right)\right\].](equations/math-bf2736bcb9f1.svg)</p>
<p>For a feasible equilibrium with <code>D\gt 0</code>, a nondegenerate Hopf conclusion also requires <code>\sigma_\lambda\ne0</code> and <code>c_H\ne0</code>. Small periodic orbits occur on the side where</p>
<p><img src="equations/math-64ca98cf5467.svg" alt="\rho^2=-\frac{\sigma_\lambda\Delta\lambda}{c_H}+o(|\Delta\lambda|)&gt;0." /></p>
<p>Thus an imaginary eigenvalue pair, an attracting critical weak focus, and a Hopf bifurcation along a chosen parameter are related statements with distinct conditions to check.</p>
<p>Sources: report v9, Theorem 3.3(i), (v), Eqs. (3.31)–(3.33); Kuznetsov (1998), §§3.4–3.5.</p>
</details></td></tr>
</tbody></table>

### 8.3 · Map the reference formulas into computations

<table><thead><tr><th width="50%">Literature — actual mathematical steps</th><th width="50%">Our model — matching computation</th></tr></thead><tbody>
<tr><td><strong>1. Theoretical procedure</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Kuznetsov §5.4 begins the projection calculation with A, the quadratic bilinear form B, the cubic trilinear form C, and normalized right/adjoint eigenvectors q,p.</p></td><td><strong>1. Our calculation</strong><p>From original F,G, compute their first three derivatives, solve Aq=iωq and Aᵀp=−iωp, and normalize ⟨p,q⟩=1.</p></td></tr>
<tr><td><strong>2. Theoretical procedure</strong><p>Next solve h₁₁=−A⁻¹B(q,q̄), h₂₀=(2iωI−A)⁻¹B(q,q), and project G₂₁=⟨p,C(q,q,q̄)+2B(q,h₁₁)+B(q̄,h₂₀)⟩.</p></td><td><strong>2. Our calculation</strong><p>We retain original time and eigenvector normalization and use c_H=Re(G₂₁)/2; other positive rescalings of the first Lyapunov coefficient must not be conflated numerically.</p><details><summary><strong>Mathematical Details: full model derivation 8.3</strong></summary>
<h6>Reference-to-model correspondence</h6>
<p>The reference is *<em>Y. A. Kuznetsov, </em>Elements of Applied Bifurcation Theory<em>, 2nd edition, Springer, 1998</em>*. Its general system notation does not contain our particular parameters <code>r,k,\alpha,m,\beta,e,d</code>.</p>
<table><tbody><tr><td>Reading location</td><td>Use in this page</td></tr><tr><td>§5.1.1, from p. 152</td><td>Identify the centre space; Section 8.1 has one zero eigenvalue and <code>T\ne0</code></td></tr><tr><td>§5.4, from p. 165</td><td>Expand the invariance equation, here <code>h'h=\Phi(u,h)</code></td></tr><tr><td>§§3.4–3.5, pp. 86–103</td><td>Interpret amplitudes and critical stability through normal forms</td></tr><tr><td>§5.4.2, Eq. (5.62), p. 178</td><td>Compute the Hopf coefficient using second and third derivatives</td></tr></tbody></table>
<p>Page and section numbers refer to the <strong>1998 second edition</strong>; see <a href="https://link.springer.com/content/pdf/bfm:978-0-387-22710-8/1">Springer's official contents</a>. The specific return-map calculation for a triple double-zero point comes from our report and Section 8.5. Merely citing the centre-manifold theorem does not perform that calculation.</p>
<h6>Step 1: translate to the critical equilibrium</h6>
<p>Let <code>E=(X,Y)</code> be a coexistence equilibrium with <code>T=0,D\gt 0</code> and set <code>\xi=(x-X,y-Y)^{\mathsf T}</code>. Write the original vector field as <code>\mathcal F=(F,G)^{\mathsf T}</code> and expand at <code>E</code>:</p>
<p><img src="equations/math-6bab50b49eea.svg" alt="\dot\xi=A\xi+\frac12\mathcal B(\xi,\xi) +\frac16\mathcal C(\xi,\xi,\xi)+O(\|\xi\|^4), \qquad A=J(E)." /></p>
<p>The multilinear forms <code>\mathcal B,\mathcal C</code> contain derivatives of the original equations:</p>
<p><img src="equations/math-df3de2df28fc.svg" alt="\mathcal B_i(a,b)=\sum_{j,k=1}^{2} \frac{\partial^2\mathcal F_i}{\partial\xi_j\partial\xi_k}(E)a_jb_k," /></p>
<p><img src="equations/math-aae4a63e9659.svg" alt="\mathcal C_i(a,b,c)=\sum_{j,k,l=1}^{2} \frac{\partial^3\mathcal F_i}{\partial\xi_j\partial\xi_k\partial\xi_l}(E)a_jb_kc_" /></p>
<p>The factors <code>1/2</code> and <code>1/6</code> are already outside the Taylor terms. Do not insert them again into the derivative tensors.</p>
<h6>Step 2: fix the eigenvector normalization</h6>
<p>With <code>\omega=\sqrt D</code>, solve</p>
<p><img src="equations/math-d74006602dc2.svg" alt="Aq=i\omega q,\qquad A^{\mathsf T}p=-i\omega p, \qquad \bar p^{\mathsf T}q=1." /></p>
<p>The report also fixes <code>q_1=1</code>. Since <code>A_{12}\ne0</code> at coexistence, a critical eigenvector cannot have a zero first component, so this choice is possible. The complex inner product is <code>\langle p,v\rangle=\bar p^{\mathsf T}v</code>.</p>
<h6>Step 3: calculate quadratic corrections, then the cubic coefficient</h6>
<p>Define</p>
<p><img src="equations/math-588fba8e3bc4.svg" alt="h_{11}=-A^{-1}\mathcal B(q,\bar q), \qquad h_{20}=(2i\omega I-A)^{-1}\mathcal B(q,q)." /></p>
<p>Both inverses exist because the eigenvalues of <code>A</code> are <code>\pm i\omega</code> with <code>\omega\gt 0</code>. Then</p>
<p><img src="equations/math-d7c04abbe729.svg" alt="\begin{aligned} G_{21}=\big\langle p,\;&amp;\mathcal C(q,q,\bar q) +2\mathcal B(q,h_{11})\\ &amp;+\mathcal B(\bar q,h_{2" /></p>
<p>This separates the three tensor contributions in the book's Eq. (5.62), making each calculation traceable.</p>
<h6>Step 4: retain the original time and a fixed amplitude convention</h6>
<p>This page uses</p>
<p><img src="equations/math-d66c2e6f8c2b.svg" alt="\boxed{c_H=\frac12\operatorname{Re}G_{21},\qquad \rho=|w_H|.}" /></p>
<p>The first Lyapunov coefficient in Kuznetsov's Eq. (5.62) satisfies</p>
<p><img src="equations/math-92463e5df041.svg" alt="\ell_1=\frac{1}{2\omega}\operatorname{Re}G_{21} =\frac{c_H}{\omega}." /></p>
<p>For the real amplitude <code>R=2\rho</code>, the cubic coefficient would be <code>c_R=c_H/4</code>. These coefficients can have <strong>different numerical values with the same sign</strong>. We keep the original time and the report's <code>c_H</code>. Comparisons with other references or software must also check the eigenvector, amplitude and time conventions.</p>
<p>Section 8.4 substitutes an exact parameter example into these steps.</p>
</details></td></tr>
</tbody></table>

### 8.4 · Substitute a complete critical example

<table><thead><tr><th width="50%">Literature — actual mathematical steps</th><th width="50%">Our model — matching computation</th></tr></thead><tbody>
<tr><td><strong>1. Theoretical procedure</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>A reproducible Hopf coefficient computation reports the critical state and spectrum, p/q, B/C, quadratic corrections, and the final projection rather than only the sign of c_H.</p></td><td><strong>1. Our calculation</strong><p>At our critical state (X,Y)=(1/5,6/25), T=0,D=7/5 and the full projection gives c_H=−1525/168&lt;0.</p></td></tr>
<tr><td><strong>2. Theoretical procedure</strong><p>The same original-time convention and q₁=1, ⟨p,q⟩=1 normalization must be used throughout the symbolic derivation and numerical verification.</p></td><td><strong>2. Our calculation</strong><p>Differentiate the original ODE term by term and use the report's SymPy code to verify the intermediate vectors and c_H; full details expand inside this right-hand cell.</p><details><summary><strong>Mathematical Details: full model derivation 8.4</strong></summary>
<p>Take the parameters of Theorem 3.5(i) in report v9:</p>
<p><img src="equations/math-687e72a851d7.svg" alt="(r,k,\alpha,m,\beta,e,d) =\left(1,1,10,\frac{24}{5},\frac6{25},1,2\right)." /></p>
<p>The coexistence point is <code>E=(1/5,6/25)</code>. Substitution in the original equations gives <code>F(E)=G(E)=0</code>, and</p>
<p><img src="equations/math-28c392ccb5dc.svg" alt="A=\begin{pmatrix}1&amp;-1\\12/5&amp;-1\end{pmatrix}, \qquad T=0, \qquad D=\frac75, \qquad \omega=\frac{\sqrt{35}}5." /></p>
<h6>1. Eigenvectors</h6>
<p>One choice satisfying the conventions of Section 8.3 is</p>
<p><img src="equations/math-ec8266acd727.svg" alt="q=\begin{pmatrix}1\\1-i\omega\end{pmatrix}, \qquad p=\begin{pmatrix}\frac12+\frac{i}{2\omega}\\-\frac{i}{2\omega}\end{pm" /></p>
<p>Direct multiplication verifies <code>Aq=i\omega q</code>, <code>A^{\mathsf T}p=-i\omega p</code> and <code>\bar p^{\mathsf T}q=1</code>.</p>
<h6>2. Second and third derivatives</h6>
<p>All derivatives below are evaluated at <code>E</code>.</p>
<table><tbody><tr><td>Component</td><td>Second derivatives: <code>xx</code></td><td><code>xy</code></td><td><code>yy</code></td></tr><tr><td><code>F</code></td><td><code>6</code></td><td><code>-5</code></td><td><code>25/6</code></td></tr><tr><td><code>G</code></td><td><code>0</code></td><td><code>5</code></td><td><code>-25/6</code></td></tr></tbody></table>
<table><tbody><tr><td>Component</td><td>Third derivatives: <code>xxx</code></td><td><code>xxy</code></td><td><code>xyy</code></td><td><code>yyy</code></td></tr><tr><td><code>F</code></td><td><code>-60</code></td><td><code>0</code></td><td><code>125/6</code></td><td><code>-625/24</code></td></tr><tr><td><code>G</code></td><td><code>0</code></td><td><code>0</code></td><td><code>-125/6</code></td><td><code>625/24</code></td></tr></tbody></table>
<p>Mixed partial derivatives are symmetric. For example,</p>
<p><img src="equations/math-8223924e5945.svg" alt="\mathcal B_F(a,b) =6a_1b_1-5(a_1b_2+a_2b_1)+\frac{25}{6}a_2b_2." /></p>
<p>Assemble the other tensor components from the tables in the same way.</p>
<h6>3. Quadratic corrections</h6>
<p>Substituting the matrix and tensors gives</p>
<p><img src="equations/math-94d6bfdda806.svg" alt="h_{11}=\begin{pmatrix}30/7\\72/7\end{pmatrix}," /></p>
<p><img src="equations/math-821f7a8f166b.svg" alt="h_{20}=\frac1{21} \begin{pmatrix}110+8i\sqrt{35}\\103-29i\sqrt{35}\end{pmatrix}." /></p>
<h6>4. Cubic coefficient and conclusion</h6>
<p>Insert these two vectors into the three tensor terms of Section 8.3:</p>
<p><img src="equations/math-684f84c870fd.svg" alt="G_{21}=-\frac{1525}{84}-i\frac{1513\sqrt{35}}{588}." /></p>
<p>Therefore,</p>
<p><img src="equations/math-2b9fd6802788.svg" alt="\boxed{c_H=-\frac{1525}{168}&lt;0.}" /></p>
<p>The eigenvalues are purely imaginary, but the nonlinear amplitude decays. Thus <strong>at this fixed critical parameter, the equilibrium is a locally asymptotically stable weak focus</strong>. The parameter-dependent periodic-orbit conclusion additionally needs P9's transversality check.</p>
<h6>Reproduce the calculation</h6>
<p><a href="verify_nonlinear_terms.py">verify_nonlinear_terms.py</a> differentiates the original <code>F,G</code> automatically and uses exact rational numbers and radicals. It checks the eigenvectors, <code>h_{11}</code>, <code>h_{20}</code>, <code>G_{21}</code> and <code>c_H</code>. With SymPy installed, run from this directory:</p>
<pre><code>
python verify_nonlinear_terms.py
</code></pre>
<p>The same script verifies the weighted identity of Section 8.5. These algebra checks reproduce the coefficients. The local dynamical conclusions also use the invariant-manifold, normal-form and return-map arguments explained here.</p>
</details></td></tr>
</tbody></table>

### 8.5 · Handle two zero eigenvalues separately

<table><thead><tr><th width="50%">Literature — actual mathematical steps</th><th width="50%">Our model — matching computation</th></tr></thead><tbody>
<tr><td><strong>1. Theoretical procedure</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>A one-dimensional centre reduction normally requires transverse T≠0; when T=0 a double-zero degeneracy needs a separate higher-order local analysis.</p></td><td><strong>1. Our calculation</strong><p>A double root's quadratic centre term destabilizes it; a triple root with T&lt;0 requires a negative cubic centre term, whereas T&gt;0 already gives a positive transverse eigenvalue.</p></td></tr>
<tr><td><strong>2. Theoretical procedure</strong><p>Equality z=s+β/e gives T=D=0: neither multiplicity nor the zero spectrum establishes attraction without nonlinear return or higher-order arguments.</p></td><td><strong>2. Our calculation</strong><p>We retain the report's separate local contraction/return argument for equality, distinct from the regular T≠0 centre-manifold case.</p><details><summary><strong>Mathematical Details: full model derivation 8.5</strong></summary>
<p>Here <code>D=T=0</code>. Since <code>F_y(E)\ne0</code>, the Jacobian is a nonzero nilpotent matrix: two zero eigenvalues do not mean that the matrix itself vanishes. The formula dividing by <code>T</code> in Section 8.1 is unavailable.</p>
<h6>A. Double root: construct an outgoing sector</h6>
<p>Continue with <code>u=x-z,w=F(x,y)</code>. Then</p>
<p><img src="equations/math-a6fb862301d1.svg" alt="\dot u=w, \qquad \dot w=b_2u^2+O(|u|^3+|uw|+w^2)," /></p>
<p><img src="equations/math-9b4067d4d08f.svg" alt="b_2=-\frac{d\theta P''(z)}2\ne0." /></p>
<p>If necessary reflect both coordinates, <code>(u,w)\mapsto(-u,-w)</code>, to obtain <code>b_2\gt 0</code> while retaining <code>\dot u=w</code>. On <code>w=c u^{3/2}</code> with <code>u\gt 0</code>, calculate</p>
<p><img src="equations/math-b77fd85e42cb.svg" alt="\frac{d}{dt}\left(w-c u^{3/2}\right) =\left(b_2-\frac32c^2\right)u^2+o(u^2)." /></p>
<p>Choose</p>
<p><img src="equations/math-84bf06e94429.svg" alt="0&lt;c_-&lt;\sqrt{2b_2/3}&lt;c_+." /></p>
<p>At the lower boundary <code>w=c_-u^{3/2}</code> the field points above it; at the upper boundary <code>w=c_+u^{3/2}</code> it points below it. The two curves trap a narrow outgoing wedge locally. Within it, <code>\dot u\ge c_-u^{3/2}\gt 0</code>, so initial states arbitrarily close to the origin eventually leave a fixed small neighbourhood.</p>
<p>This proves instability of the double-root, double-zero equilibrium. Together with Section 8.1, it covers every double coexistence equilibrium.</p>
<h6>B. Triple root: identify the necessary nonlinear terms</h6>
<p>Set</p>
<p><img src="equations/math-23aa02ea0754.svg" alt="\zeta=\frac{s}{z},\qquad 0&lt;\zeta&lt;\frac13." /></p>
<p>This is a parameter ratio used in the proof, without replacing the original variables or time. Comparing coefficients in <code>P(x)=a_f(x-z)^3</code> and using <code>T=0</code> gives</p>
<p><img src="equations/math-db8a0c40c50c.svg" alt="\begin{aligned} a_f&amp;=\frac{m\zeta}{z^2},\qquad r=m(1-3\zeta),\\ \frac\beta e&amp;=z(1-\zeta),\qquad d=\frac{m\zeta}{" /></p>
<p><img src="equations/math-f67aa58b02ad.svg" alt="f(z+u)=m(1-\zeta)+\frac{m\zeta}{z}u-\frac{m\zeta}{z^2}u^2." /></p>
<p>In particular, <code>r\gt 0</code> supplies the bound <code>\zeta\lt 1/3</code>.</p>
<p>To reproduce the expansion, write <code>x=z+u</code> and <code>H=f(x)-w/x</code>. The identity <code>w=F(x,y)</code> gives <code>y=\beta H/(m-H)</code>, hence</p>
<p><img src="equations/math-5c95af263b10.svg" alt="\Phi(u,w)=\left(xf'(x)+\frac wx\right)w -\frac{xH(m-H)}m\left(\frac{ex(m-H)}\beta-d\right)." /></p>
<p>Assign weights <code>1,2</code> to <code>u,w</code>. Write <code>O_{\mathrm w}(n)</code> for terms of weighted degree at least <code>n</code>. Then</p>
<p><img src="equations/math-1c007bc3b980.svg" alt="\dot w=-Au^3+Buw+\Phi_4(u,w)+O_{\mathrm w}(5)," /></p>
<p><img src="equations/math-14aa886581d1.svg" alt="A=\frac{m^2\zeta^2}{z^2}, \qquad B=-\frac{m\zeta}{z(1-\zeta)}," /></p>
<p>![\Phi_4=\frac{\zeta}{z^3(1-\zeta)} \left\[-m^2\zeta^2u^4+mz(3\zeta-2)u^2w+z^2w^2\right\].](equations/math-1664d52e2e5b.svg)</p>
<p>Weights only organize Taylor terms; physical time has not been nondimensionalised.</p>
<h6>C. An explicit auxiliary identity</h6>
<p>Since <code>B^2/A=1/(1-\zeta)^2\lt 9/4\lt 8</code>, the weighted quartic form below is positive definite:</p>
<p><img src="equations/math-baf28ad0fb39.svg" alt="\begin{aligned} Q&amp;=w^2-\frac B2u^2w+\frac A2u^4\\ &amp;=\left(w-\frac B4u^2\right)^2 +\frac{8A-B^2}{16}u^4. \end{ali" /></p>
<p>Take <code>V=Q+\eta_5u^5+\eta_{31}u^3w</code>. To make the calculation explicit, set <code>L=25\zeta^2-50\zeta+22</code> and choose</p>
<p><img src="equations/math-a71e5bba2312.svg" alt="\eta_5=\frac{m^2\zeta^2(30\zeta^3-57\zeta^2+21\zeta+2)} {2z^3(1-\zeta)L}," /></p>
<p><img src="equations/math-302cb01d1736.svg" alt="\eta_{31}=\frac{m\zeta(60\zeta^4-213\zeta^3+280\zeta^2-164\zeta+36)} {2z^2(1-\zeta)^2L}." /></p>
<p>For <code>\mathcal X=(w,\Phi)</code>, let <code>\mathcal XV</code> denote differentiation along the field. Substitution and coefficient matching yield</p>
<p><img src="equations/math-0a4dfb07f865.svg" alt="\mathcal XV-(\operatorname{div}\mathcal X)V =\Lambda u^2Q+O_{\mathrm w}(7)," /></p>
<p><img src="equations/math-af23433d286c.svg" alt="\boxed{\Lambda=\frac{m\zeta(15\zeta^2-27\zeta+10)}{z^2L}&gt;0.}" /></p>
<p>On <code>0\lt \zeta\lt 1/3</code>, both relevant quadratic polynomials decrease, and at <code>1/3</code> they remain <code>8/3</code> and <code>73/9</code>. The numerator and denominator are therefore positive. The <a href="verify_nonlinear_terms.py">verification script</a> checks exact cancellation at weight five and the identity <code>\Lambda u^2Q</code> at weight six.</p>
<p><strong>This does not assert that <code>\dot V\lt 0</code>.</strong> The identity includes the divergence and determines contraction over a complete return.</p>
<h6>D. From the identity to return contraction</h6>
<p>Write</p>
<p><img src="equations/math-108c60b6e6ff.svg" alt="u=R\cos\varphi,\qquad w=\sqrt A\,R^2\sin\varphi." /></p>
<p>Set <code>C=\cos\varphi,S=\sin\varphi</code>. Differentiating these coordinate expressions and substituting the leading field gives</p>
<p><img src="equations/math-0d51425551d6.svg" alt="\frac{\dot\varphi}{R} =\frac{-\sqrt A(C^4+2S^2)+BC^2S}{C^2+2S^2}+O(R)." /></p>
<p>The denominator is positive. The negative numerator is the quadratic form <code>\sqrt A(a^2+2b^2)-Bab</code> with <code>a=C^2,b=S</code>. Since <code>B^2\lt 8A</code>, this form is positive definite, so the angular velocity is strictly negative sufficiently near the origin. Also <code>\dot R=O(R^2)</code>, which keeps <code>R</code> comparable to its initial value over a turn.</p>
<p>The leading field is reversible under <code>(u,w,t)\mapsto(-u,w,-t)</code> and its return has no leading radial drift. For the return map <code>\Pi(w)</code> on the positive <code>w</code>-axis, this gives <code>\Pi(w)/w\to1</code>.</p>
<p>During one turn, <code>R</code> is comparable to its initial value <code>R_0</code> and elapsed time is <code>O(1/R_0)</code>. Consequently,</p>
<p><img src="equations/math-c9db1c49b222.svg" alt="I=\int\left(\frac{\mathcal XV}{V}-\operatorname{div}\mathcal X\right)dt =\int\Lambda u^2\,dt+O(R_0^2)&gt;0" /></p>
<p>for sufficiently small nonzero <code>R_0</code>: the leading term is positive of order <code>R_0</code>. Also, <code>V(0,w)=w^2</code>, so</p>
<p><img src="equations/math-6edd87cd2ccf.svg" alt="\int\frac{\mathcal XV}{V}\,dt =2\log\frac{\Pi(w)}w." /></p>
<p>The derivative formula for a planar return map gives</p>
<p><img src="equations/math-6d28302dd857.svg" alt="\Pi'(w)=\frac{w}{\Pi(w)} \exp\left(\int\operatorname{div}\mathcal X\,dt\right) =\frac{\Pi(w)}w e^{-I}." /></p>
<p>Hence,</p>
<p><img src="equations/math-3cbdb3e257c6.svg" alt="\frac{d}{dw}\log\frac{\Pi(w)}w =\frac{e^{-I}-1}{w}&lt;0." /></p>
<p>As <code>w\downarrow0</code>, the logarithm tends to zero. Thus <code>0\lt \Pi(w)\lt w</code>: each return is closer to the equilibrium. The trajectory segments between returns also remain locally bounded and approach the origin. The triple double-zero equilibrium is therefore a <strong>locally asymptotically stable nilpotent focus</strong>.</p>
<p>This proves the equality case <code>z=s+\beta/e</code> at fixed parameters. The report does not claim a complete parameter-unfolding classification of this triple double-zero point.</p>
<p>Source: the proof of Theorem 3.3(ii) in report v9, pp. 13–14. The expansion and auxiliary coefficients are written out here to allow direct reproduction.</p>
<h5>References and Report Locations</h5>
<p>1. <strong>Kuznetsov, Y. A. (1998).</strong> <em>Elements of Applied Bifurcation Theory</em>, 2nd ed., Springer. <a href="https://doi.org/10.1007/b98848">Official book and DOI</a> · <a href="https://doi.org/10.1007/978-0-387-22710-8_3">Chapter 3</a> · <a href="https://doi.org/10.1007/978-0-387-22710-8_5">Chapter 5</a>. This page uses §§3.4–3.5, 5.1.1, 5.4 and Eq. (5.62).</p>
<p>2. <strong>Group 2, Report_Group2_v9.</strong> §3.2.3, Theorem 3.3(i), (ii), (v); Eqs. (3.13), (3.14), (3.28), (3.32), (3.33). The worked Hopf example is Theorem 3.5(i). The version matters: earlier reports have different theorem numbers.</p>
<p>3. <strong>MATH3082_Group_Presentation_v4, Slide 08.</strong> The main text follows the slide's repeated-root and imaginary-eigenvalue cases. Expanded derivations follow report v9, with key algebra reproduced by the Python script in this directory.</p>
<p><a href="../Detailed%20Explanation%20for%20Slide%2007/README_EN.md">Back to Slide 07</a> · <a href="../Detailed%20Explanation%20for%20Slide%2009/README_EN.md">Continue to Slide 09</a></p>
<p><strong>Equation source:</strong> <a href="equations/source.json">complete LaTeX</a> · <a href="../scripts/render_equations.mjs">SVG renderer</a>. The vector formulas remain readable inside expanded notes.</p>
<p><strong>Report source:</strong> <a href="../references/report-v9/Report_Group2_v9.tex">Report_Group2_v9.tex</a> · <a href="../references/README.md">Source materials and reproduction</a></p>
</details></td></tr>
</tbody></table>

