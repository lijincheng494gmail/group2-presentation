[Back to index](../README_EN.md) · [中文](README.md) · **English**

[Previous: Slide 08](../Detailed%20Explanation%20for%20Slide%2008/README_EN.md) · [Next: Slide 10](../Detailed%20Explanation%20for%20Slide%2010/README_EN.md)

# Slide 09 — How Increasing Consumption Produces Oscillations

> Increasing Consumption Destabilises Coexistence · Hopf Bifurcation

## 01 — Mathematical Questions

- If the coexistence equilibrium continues to exist, why can nearby populations change from settling down to sustained oscillation?
- How do we establish a Hopf bifurcation and determine whether the emerging periodic orbit attracts?
- What do the two rows of orange points mean, and which parameter family gives the two capacity thresholds mentioned on the slide?

**Distinguish three objects first.** An equilibrium is one state at which both population derivatives vanish. A periodic orbit is an entire repeating loop of population states. A bifurcation diagram shows equilibrium positions and selected features of periodic orbits across parameter values. Its horizontal axis is consumption m, not time.

## 02 — Main Results

Fix the original parameters $`(r,k,\alpha,\beta,e,d)=(1,1,10,6/25,1,2)`$ and vary only m. The critical parameter and equilibrium are

![Mathematical formula](equations/math-59d0708fbae6.svg)

| Position of m near the crossing | Motion near the equilibrium |
| --- | --- |
| Below 4.8 | Small perturbations decay; the coexistence equilibrium is a sink. |
| At 4.8 | The linear eigenvalues are purely imaginary; the nonlinear cubic term makes the point an attracting weak focus. |
| Slightly above 4.8 | The equilibrium is a source, surrounded by a small attracting periodic orbit. |

![Equilibrium branch and numerical periodic extrema along the consumption path](figures/hopf-consumption.svg)

**Reading the figure:** the blue curve gives equilibrium prey density: solid means attracting and dashed repelling. At a fixed m, the upper and lower orange points are the prey maximum and minimum on **one periodic orbit**. They are not two extra equilibria. They were obtained by integrating the original ODE; see the [plotting script](figures/hopf-consumption.py) and [extrema data](figures/hopf-consumption-data.csv).

At the critical point, our model satisfies

![Mathematical formula](equations/math-a3314e24cbe1.svg)

The trace crossing changes the equilibrium from attracting to repelling. The negative cubic coefficient makes the emerging orbit attracting. This is a **supercritical Hopf bifurcation** along this parameter direction. The small-cycle conclusion is local; it does not count every periodic orbit farther away.

## 03 — Literature & Mathematical Analysis

The left column develops the equations, transformations, substitutions and condition checks in the cited source. The right column retains the complete corresponding calculations for our original model. Both derivations can be expanded independently.

### 9.1 Track the equilibrium before testing its linear eigenvalues

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), Example3.1: Hopf calculation in the source predator–prey model.</strong> Original equations, moving equilibrium, Jacobian, crossing derivative, tensors, eigenvectors and nonlinear coefficient.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=122">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Worked source and location.</strong> Kuznetsov (1998), Example 3.1, pp.101–104, equations (3.22)–(3.24). <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=122">Source PDF, page 122</a>. We write the source parameter <img src="equations/inline-4893e9df8b54.svg" alt="\alpha" align="middle" /> as <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" />, distinct from our Allee coefficient.</p>
<h4>1. Start with the actual source equations</h4>
<p><img src="equations/math-b3de35f8d93f.svg" alt="\frac{dx_1}{dt}=rx_1(1-x_1)-\frac{cx_1x_2}{a+x_1},\qquad\frac{dx_2}{dt}=-dx_2+\frac{cx_1x_2}{a+x_1}." /></p>
<p>Assume <img src="equations/inline-8deb1e259789.svg" alt="r&gt;0,c&gt;d&gt;0,a&gt;0" align="middle" />. The author uses the positive time factor <img src="equations/inline-50122a9c06c5.svg" alt="dt=(a+x_1)d\tau" align="middle" /> and obtains equation (3.23):</p>
<p><img src="equations/math-8073f7630c9d.svg" alt="x_1&#x27;=rx_1(a+x_1)(1-x_1)-cx_1x_2,\qquad x_2&#x27;=[-ad+(c-d)x_1]x_2." /></p>
<p>All left-column spectra and coefficients refer to this <img src="equations/inline-55d1823545b5.svg" alt="\tau" align="middle" /> system. The right column does not make this time change.</p>
<h4>2. Solve the two equilibrium equations along one branch</h4>
<p>At a positive equilibrium the second equation gives <img src="equations/inline-62139973dfae.svg" alt="x_1^*=ad/(c-d)" align="middle" />. Dividing the first by <img src="equations/inline-bb45b8262362.svg" alt="x_1^*" align="middle" /> gives <img src="equations/inline-c071efe14ecb.svg" alt="cx_2^*=r(a+x_1^*)(1-x_1^*)" align="middle" />. Since <img src="equations/inline-3d254fe062bd.svg" alt="a+x_1^*=ac/(c-d)" align="middle" />,</p>
<p><img src="equations/math-aa702902aab3.svg" alt="E(a)=\left(\frac{ad}{c-d},\frac{ra}{c-d}\left[1-\frac{ad}{c-d}\right]\right)." /></p>
<p>Feasibility requires <img src="equations/inline-ec613aa6117b.svg" alt="0&lt;a&lt;(c-d)/d" align="middle" />. Every matrix below is evaluated on this moving equilibrium branch.</p>
<h4>3. Differentiate first, then use the equilibrium relations</h4>
<p>For the polynomial right sides <img src="equations/inline-a5ac7022eae7.svg" alt="F_1,F_2" align="middle" />,</p>
<p><img src="equations/math-18f2df9b9adc.svg" alt="\begin{aligned}(F_1)_{x_1}&amp;=r[(a+2x_1)(1-x_1)-x_1(a+x_1)]-cx_2,\\(F_1)_{x_2}&amp;=-cx_1,\quad(F_2)_{x_1}=(c-d)x_2,\quad(F_2)_{x_2}=-ad+(c-d)x_1.\end{aligned}" /></p>
<p>At <img src="equations/inline-0894315c9118.svg" alt="E(a)" align="middle" />, substitution of <img src="equations/inline-c071efe14ecb.svg" alt="cx_2^*=r(a+x_1^*)(1-x_1^*)" align="middle" /> reduces the first entry to <img src="equations/inline-1b088cb5238f.svg" alt="rx_1^*(1-a-2x_1^*)" align="middle" />; the last entry vanishes. Hence the source matrix is</p>
<p><img src="equations/math-874c87abc4b5.svg" alt="A(a)=\begin{pmatrix}\dfrac{ard(c+d)}{(c-d)^2}\left(\dfrac{c-d}{c+d}-a\right)&amp;-\dfrac{acd}{c-d}\\[3pt]\dfrac{ar[c-d(1+a)]}{c-d}&amp;0\end{pmatrix}." /></p>
<h4>4. Test the purely imaginary spectrum</h4>
<p>Set <img src="equations/inline-f211268d39c3.svg" alt="a_0=(c-d)/(c+d)" align="middle" />, so <img src="equations/inline-450d0217a319.svg" alt="\operatorname{tr}A(a_0)=0" align="middle" />. Then</p>
<p><img src="equations/math-d09277e633e2.svg" alt="E(a_0)=\left(\frac d{c+d},\frac{rc}{(c+d)^2}\right),\qquad\det A(a_0)=\frac{rc^2d(c-d)}{(c+d)^3}=\omega_0^2&gt;0." /></p>
<p>The characteristic equation is <img src="equations/inline-fe4e2deb3084.svg" alt="\lambda^2+\omega_0^2=0" align="middle" />, giving <img src="equations/inline-937212ede384.svg" alt="\lambda=\pm i\omega_0" align="middle" />. The next steps calculate the crossing speed and nonlinear coefficient.</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. Our calculation</strong>

<p>Fix (r,k,α,β,e,d)=(1,1,10,6/25,1,2) and vary m; P(X;m)=0, Y=mX/2−6/25 give (X,Y)=(1/5,6/25) at m_H=24/5.</p>

<strong>2. Our calculation</strong>

<p>Our Jacobian gives T=0 and D=7/5&gt;0, so the eigenvalues are ±i√(7/5); crossing and cubic tests follow.</p>

<details><summary><strong>Mathematical Details: full model derivation 9.1</strong></summary>
<p>Write the original right-hand sides as F and G. We retain the original variables and time:</p>
<p><img src="equations/math-9cdad4ba1a19.svg" alt="Mathematical formula"></p>
<p>At coexistence, the predator equation gives</p>
<p><img src="equations/math-4c41afeaa784.svg" alt="Mathematical formula"></p>
<p>Substitution into the prey equation gives the cubic from P5:</p>
<p><img src="equations/math-2fedaff92476.svg" alt="Mathematical formula"></p>
<p>Feasibility requires <img src="equations/inline-8d0a2b78b026.svg" alt="s&lt;X&lt;1" align="middle">, with <img src="equations/inline-633d73431494.svg" alt="s=12/(25m)" align="middle">. The endpoint signs are <img src="equations/inline-2f3fa7e2355f.svg" alt="P(s)=-sf(s)&lt;0&lt;P(1)=m(1-s)" align="middle">. Moreover,</p>
<p><img src="equations/math-69050e6b4c49.svg" alt="Mathematical formula"></p>
<p>Thus P is strictly increasing near m = 4.8 and has exactly one feasible simple root. This establishes a smooth equilibrium branch before differentiating its trace.</p>
<p>Substituting <img src="equations/inline-a781e34b2f7d.svg" alt="m=24/5,X=1/5" align="middle"> gives P = 0 and <img src="equations/inline-1d2aad1723e6.svg" alt="Y=6/25&gt;0" align="middle">. The critical Jacobian is</p>
<p><img src="equations/math-a9b9839a2a56.svg" alt="Mathematical formula"></p>
<p>Consequently,</p>
<p><img src="equations/math-ba0d4228d61e.svg" alt="Mathematical formula"></p>
<p>This identifies a Hopf candidate. Transversality and the nonlinear coefficient still need separate verification.</p>
</details>

</td>
</tr></tbody>
</table>

### 9.2 Does the trace actually cross zero?

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), Example3.1: Hopf calculation in the source predator–prey model.</strong> Original equations, moving equilibrium, Jacobian, crossing derivative, tensors, eigenvectors and nonlinear coefficient.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=123">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov (1998), Example 3.1, pp.101–102; the general transversality condition is in Theorem 3.3, p.100. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=123">Source PDF, page 123</a>. Continue with the actual source model and its moving equilibrium.</p>
<h4>1. The source real part already includes equilibrium motion</h4>
<p>The book first substitutes <img src="equations/inline-0894315c9118.svg" alt="E(a)" align="middle" /> and then takes half the trace:</p>
<p><img src="equations/math-3e60adf42d52.svg" alt="\mu(a)=\frac{\operatorname{tr}A(a)}2=\frac{rd(c+d)}{2(c-d)^2}\,a(a_0-a),\qquad a_0=\frac{c-d}{c+d}." /></p>
<p>Calling the positive prefactor <img src="equations/inline-a20db09b4ab0.svg" alt="C_0" align="middle" />, the product rule gives</p>
<p><img src="equations/math-56cbcc3f5089.svg" alt="\mu&#x27;(a)=C_0(a_0-2a),\qquad\mu&#x27;(a_0)=-C_0a_0=-\frac{rd}{2(c-d)}&lt;0." /></p>
<p>This is the crossing speed on p.102, including both direct parameter dependence and the motion of the equilibrium.</p>
<h4>2. Expand the chain rule behind the explicit formula</h4>
<p>Along the branch, write <img src="equations/inline-6b5d155782cb.svg" alt="\mathcal T(x_1,a)=rx_1(1-a-2x_1)" align="middle" />. Then</p>
<p><img src="equations/math-9ce525b21164.svg" alt="\frac{dx_1^*}{da}=\frac d{c-d},\qquad\mathcal T_{x_1}=r(1-a-4x_1),\qquad\mathcal T_a=-rx_1." /></p>
<p>Consequently</p>
<p><img src="equations/math-6645dd7f1f6f.svg" alt="\frac{d\mathcal T(x_1^*(a),a)}{da}=r(1-a-4x_1^*)\frac d{c-d}-rx_1^*." /></p>
<p>At <img src="equations/inline-241d658a47ae.svg" alt="a_0" align="middle" />, use <img src="equations/inline-0c1b11b6ef61.svg" alt="x_1^*=d/(c+d)" align="middle" /> and <img src="equations/inline-61bee4c39edb.svg" alt="1-a_0=2d/(c+d)" align="middle" />:</p>
<p><img src="equations/math-d20ea8269009.svg" alt="\mathcal T&#x27;(a_0)=-\frac{2rd^2}{(c+d)(c-d)}-\frac{rd}{c+d}=-\frac{rd}{c-d}." /></p>
<p>Division by2 recovers the same <img src="equations/inline-880974d4b558.svg" alt="\mu&#x27;(a_0)" align="middle" />. This expansion of the source result makes the moving-equilibrium calculation explicit.</p>
<h4>3. Connect the sign to the source phase portraits</h4>
<p>Near the critical point <img src="equations/inline-b115af0d0023.svg" alt="a&gt;0" align="middle" /> and <img src="equations/inline-3a7e470a004a.svg" alt="\operatorname{sign}\mu(a)=\operatorname{sign}(a_0-a)" align="middle" />. The equilibrium is a repelling focus for <img src="equations/inline-e08688ae4390.svg" alt="a&lt;a_0" align="middle" /> and an attracting focus for <img src="equations/inline-b15b3abbe7b4.svg" alt="a&gt;a_0" align="middle" />. The nullclines show the same crossing:</p>
<p><img src="equations/math-1d3cccc96e7d.svg" alt="x_2=\frac r c(a+x_1)(1-x_1),\qquad x_1=\frac{ad}{c-d}." /></p>
<p>The first curve has its maximum at <img src="equations/inline-a21ab82737ed.svg" alt="x_1=(1-a)/2" align="middle" />. The vertical second nullcline passes through this maximum precisely when <img src="equations/inline-c7fa3874fc8e.svg" alt="a=a_0" align="middle" />, as shown in Figure 3.10.</p>
<p><strong>Match to the right column.</strong> Our crossing speed is positive; the source example has a negative speed. Both directions come from differentiating the full equilibrium branch.</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. Our calculation</strong>

<p>Implicit differentiation of P(X(m);m)=0 yields X′(m_H)=−1/7; the chain rule gives T̂′(m_H)=61/168&gt;0.</p>

<strong>2. Our calculation</strong>

<p>Our d(Re λ)/dm=61/336&gt;0 matches the blue equilibrium branch changing from solid to dashed at m=4.8.</p>

<details><summary><strong>Mathematical Details: full model derivation 9.2</strong></summary>
<p>Write the equilibrium trace as a function of two arguments:</p>
<p><img src="equations/math-10372cf8a3da.svg" alt="Mathematical formula"></p>
<p>The quantity of interest is <img src="equations/inline-117717ae2f3b.svg" alt="\widehat T(m)=T_{\rm br}(X(m),m)" align="middle">. Both m and the equilibrium coordinate X vary, so</p>
<p><img src="equations/math-0df14584abcd.svg" alt="Mathematical formula"></p>
<p>Differentiate <img src="equations/inline-6de4e2017558.svg" alt="P(X(m);m)=0" align="middle">:</p>
<p><img src="equations/math-4dc6a17e5782.svg" alt="Mathematical formula"></p>
<p>At criticality, the two partial derivatives are</p>
<p><img src="equations/math-a8b80ef09cf6.svg" alt="Mathematical formula"></p>
<p>Hence</p>
<p><img src="equations/math-6c2e281ff085.svg" alt="Mathematical formula"></p>
<p>Near the crossing the eigenvalues remain a complex-conjugate pair, with common real part <img src="equations/inline-322193ea12b0.svg" alt="\widehat T/2" align="middle">. The equilibrium therefore changes from sink to source as m increases through 4.8. Holding <img src="equations/inline-c70d8bb2bdc5.svg" alt="X=1/5" align="middle"> fixed would give the negative partial derivative <code>-5/24</code> and the wrong crossing direction.</p>
<p><strong>Why is this the only feasible trace zero on the consumption path?</strong> Eliminate m using the equilibrium equation:</p>
<p><img src="equations/math-2008ac58d02e.svg" alt="Mathematical formula"></p>
<p>Exact factorisation gives</p>
<p><img src="equations/math-807e376d54ea.svg" alt="Mathematical formula"></p>
<p>A feasible trace zero must satisfy <img src="equations/inline-8f2524de3a44.svg" alt="0&lt;X&lt;x_p=9/20" align="middle">, since <img src="equations/inline-a7bf799b4bdf.svg" alt="Xf'(X)=2f(X)/m&gt;0" align="middle">. The cubic factor has discriminant <img src="equations/inline-25ec2937618d.svg" alt="-214501937500&lt;0" align="middle"> and therefore one real root. Its endpoint signs place that root between 1 and 2. It has no zero in the required interval, leaving <img src="equations/inline-c70d8bb2bdc5.svg" alt="X=1/5" align="middle"> as the only candidate.</p>
</details>

</td>
</tr></tbody>
</table>

### 9.3 How do nonlinear terms determine the orbit's stability?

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

<p>We differentiate F,G to second and third order, use q₁=1 and ⟨p,q⟩=1, and obtain c_H=Re(G₂₁)/2=−1525/168.</p>

<strong>2. Our calculation</strong>

<p>Together with T̂′&gt;0, this implies a stable small limit cycle for m&gt;m_H; the full derivatives and verification remain in the right-hand expansion.</p>

<details><summary><strong>Mathematical Details: full model derivation 9.3</strong></summary>
<p>Translate locally by <img src="equations/inline-ee1f2fe515dd.svg" alt="\xi=(x-1/5,y-6/25)^{\mathsf T}" align="middle"> and write <img src="equations/inline-c19f6c0d7c77.svg" alt="\mathcal F=(F,G)^{\mathsf T}" align="middle">. Its Taylor expansion is</p>
<p><img src="equations/math-af41eba69a99.svg" alt="Mathematical formula"></p>
<p>The tensors <img src="equations/inline-b3b3732c9a3a.svg" alt="\mathcal B" align="middle"> and <img src="equations/inline-db3c7ac27862.svg" alt="\mathcal C" align="middle"> contain second and third derivatives; their definitions do not include the factors <code>1/2</code> and <code>1/6</code>. For example,</p>
<p><img src="equations/math-d222e6fe03b9.svg" alt="Mathematical formula"></p>
<p>The second derivatives at this point are</p>
<p><img src="equations/math-9da084f95230.svg" alt="Mathematical formula"></p>
<p>The nonzero third derivatives, with their symmetric permutations, are</p>
<p><img src="equations/math-945a8c81ef3a.svg" alt="Mathematical formula"></p>
<p>For <img src="equations/inline-0958583e949b.svg" alt="\omega=\sqrt{7/5}" align="middle">, choose</p>
<p><img src="equations/math-e73618d6fc1e.svg" alt="Mathematical formula"></p>
<p>They satisfy <img src="equations/inline-e7b06c0eebe8.svg" alt="Aq=i\omega q" align="middle">, <img src="equations/inline-b1a306e7fbfd.svg" alt="A^{\mathsf T}p=-i\omega p" align="middle"> and <img src="equations/inline-97a5bfa0253b.svg" alt="\bar p^{\,T}q=1" align="middle">, fixing the amplitude convention.</p>
<p>First compute the two vectors used to eliminate quadratic terms:</p>
<p><img src="equations/math-3bcb1c102e27.svg" alt="Mathematical formula"></p>
<p>Then project the cubic term and quadratic corrections onto the critical mode:</p>
<p><img src="equations/math-729bd7bc99fc.svg" alt="Mathematical formula"></p>
<p>The amplitude cubic coefficient in original time is therefore</p>
<p><img src="equations/math-a2d002adf627.svg" alt="Mathematical formula"></p>
<p>Other conventions may use <img src="equations/inline-2dcc373892ce.svg" alt="\ell_1=c_H/\omega" align="middle">, or <img src="equations/inline-fc46d46339db.svg" alt="c_R=c_H/4" align="middle"> for a real amplitude <img src="equations/inline-a5b0c7b7c130.svg" alt="R=2\rho" align="middle">. Their numerical values must not be mixed. Here time remains unchanged and <img src="equations/inline-5bfb0d96aa8b.svg" alt="\rho=|w|" align="middle">, with local expansion <img src="equations/inline-066c3f64fe2c.svg" alt="\xi=wq+\bar w\bar q+O(|w|^2)" align="middle">.</p>
<p>Run <code>python3 verify_hopf.py</code> to check the equilibrium, normalized eigenvectors, tensors, intermediate vectors and rational results. The script verifies the algebra; existence of a local periodic orbit follows from the Hopf theorem once its hypotheses have been checked.</p>
</details>

</td>
</tr></tbody>
</table>

### 9.4 Combine the tests to determine the cycle side and stability

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), Example3.1: Hopf calculation in the source predator–prey model.</strong> Original equations, moving equilibrium, Jacobian, crossing derivative, tensors, eigenvectors and nonlinear coefficient.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=108">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov (1998), §3.4 equations (3.6)–(3.9), Lemma 3.7 and Theorem 3.3 in §3.5, and Example 3.1. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=108">Source PDF, page 108</a>. First calculate the periodic orbit of the source normal form, then apply the coefficients of its predator–prey example.</p>
<h4>1. Find the nonzero amplitude in the source normal form</h4>
<p>For <img src="equations/inline-8dc19a8295c1.svg" alt="\dot z=(b+i)z-z|z|^2" align="middle" />, polar coordinates give <img src="equations/inline-6dd8388c0439.svg" alt="\dot\rho=\rho(b-\rho^2)" align="middle" /> and <img src="equations/inline-8bb27c572553.svg" alt="\dot\varphi=1" align="middle" />. At positive amplitude,</p>
<p><img src="equations/math-f5a3d8a7efe6.svg" alt="b-\rho^2=0,\qquad\rho_*=\sqrt b." /></p>
<p>The periodic circle therefore exists for <img src="equations/inline-2748bdd25691.svg" alt="b&gt;0" align="middle" /> and has period <img src="equations/inline-fac740b460f4.svg" alt="2\pi" align="middle" />. Its radial derivative is</p>
<p><img src="equations/math-8a30191f6797.svg" alt="\frac{d}{d\rho}[\rho(b-\rho^2)]_{\rho=\sqrt b}=b-3b=-2b&lt;0." /></p>
<p>Thus it attracts. The radial derivative at the origin is <img src="equations/inline-3e23e8160039.svg" alt="b" align="middle" />, so the equilibrium simultaneously becomes repelling.</p>
<h4>2. Retain the actual example's unnormalised coefficients</h4>
<p>Example 3.1 gives</p>
<p><img src="equations/math-9bab838d34c3.svg" alt="\mu&#x27;(a_0)=-\frac{rd}{2(c-d)},\qquad\ell_1=-\frac{rc^2d^2}{\omega_0}." /></p>
<p>In the source polynomial system's <img src="equations/inline-55d1823545b5.svg" alt="\tau" align="middle" /> time, <img src="equations/inline-c2974d2cde8b.svg" alt="c_{\tau}=\omega_0\ell_1=-rc^2d^2" align="middle" />. With <img src="equations/inline-0a11cd55eb07.svg" alt="\delta a=a-a_0" align="middle" />,</p>
<p><img src="equations/math-e2ccb25d1878.svg" alt="\rho&#x27;=\rho\left[-\frac{rd}{2(c-d)}\delta a-rc^2d^2\rho^2+\cdots\right]." /></p>
<p>Solving for the nonzero radial equilibrium expands the source conclusion:</p>
<p><img src="equations/math-6d624993e711.svg" alt="\rho_*^2=-\frac{\delta a}{2c^2d(c-d)}+o(|\delta a|)." /></p>
<p>It exists for <img src="equations/inline-e08688ae4390.svg" alt="a&lt;a_0" align="middle" />. On that side <img src="equations/inline-342ea2f0e679.svg" alt="\mu&gt;0" align="middle" />, so the equilibrium repels, while the radial derivative at the cycle is <img src="equations/inline-6866ade847e5.svg" alt="-2\mu+o(|\delta a|)&lt;0" align="middle" />. The small cycle attracts.</p>
<h4>3. Account for the source time change when calculating period</h4>
<p>The frequency <img src="equations/inline-c21a9164798a.svg" alt="\omega_0" align="middle" /> uses <img src="equations/inline-55d1823545b5.svg" alt="\tau" align="middle" />. Because <img src="equations/inline-50122a9c06c5.svg" alt="dt=(a+x_1)d\tau" align="middle" />, as the cycle approaches the equilibrium,</p>
<p><img src="equations/math-03a74fc29a91.svg" alt="T_t\longrightarrow(a_0+x_1^*)\frac{2\pi}{\omega_0}=\frac c{c+d}\frac{2\pi}{\omega_0}." /></p>
<p>A positive time factor preserves orbits and their stability, but period values require conversion. This expands footnote3 on p.102. Our right column retains original time and uses its own <img src="equations/inline-7fb512ffda83.svg" alt="2\pi/\sqrt D" align="middle" /> directly.</p>
<h4>4. Relate one cycle to two plotted extrema</h4>
<p>The source coordinate relation is <img src="equations/inline-c02fcc9b1019.svg" alt="x-E(a)=zq+\bar z\bar q+O(|z|^2)" align="middle" />. With <img src="equations/inline-7f80b823f78b.svg" alt="q_1=cd" align="middle" />,</p>
<p><img src="equations/math-742968c01d45.svg" alt="x_1-x_1^*(a)=2cd\rho\cos\varphi+O(\rho^2)." /></p>
<p>Hence <img src="equations/inline-95700abd863b.svg" alt="x_{1,\max/\min}=x_1^*(a)\pm2cd\rho+O(\rho^2)" align="middle" />. This graph-reading calculation expands the source coordinate change: the two extrema belong to the same periodic orbit.</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. Our calculation</strong>

<p>For m&gt;m_H, μ&gt;0 and c_H&lt;0; the former sink becomes a source while a stable small cycle appears.</p>

<strong>2. Our calculation</strong>

<p>Orange circles mark the prey extrema of the same periodic orbit at a fixed m, not two new equilibria; the original trajectories and reproduction code remain available.</p>

<details><summary><strong>Mathematical Details: full model derivation 9.4</strong></summary>
<p>Set <img src="equations/inline-5411f5dc619d.svg" alt="\Delta m=m-m_H" align="middle">. In original time the amplitude equation is</p>
<p><img src="equations/math-aeda97e73f2c.svg" alt="Mathematical formula"></p>
<p>Zero amplitude represents the equilibrium; positive constant amplitude represents a periodic orbit. Setting the bracket to zero gives</p>
<p><img src="equations/math-cbe8cb49eb65.svg" alt="Mathematical formula"></p>
<p>Thus this small positive-amplitude branch exists for <img src="equations/inline-84ffe2d6637f.svg" alt="\Delta m&gt;0" align="middle"> sufficiently close to zero. Its radial derivative has leading term</p>
<p><img src="equations/math-2bdadfcb900d.svg" alt="Mathematical formula"></p>
<p>An amplitude that is too large decreases, and one that is too small increases: this is attraction to the periodic orbit. Its period tends to</p>
<p><img src="equations/math-76012a22de77.svg" alt="Mathematical formula"></p>
<p>At <img src="equations/inline-804d8fd273ac.svg" alt="\Delta m=0" align="middle"> the first effective radial term is <img src="equations/inline-a1a75d9569e2.svg" alt="c_H\rho^3&lt;0" align="middle">. The equilibrium is therefore a locally asymptotically stable weak focus. Zero linear real parts do not make it a centre.</p>
<p>Since <img src="equations/inline-dc9cc7d952ba.svg" alt="q_1=1" align="middle">, the leading prey oscillation is <img src="equations/inline-3712a187efe2.svg" alt="x-X(m)=2\rho\cos\phi+O(\rho^2)" align="middle">. This explains why one orbit gives a pair of prey extrema in the bifurcation diagram. The figure computes extrema directly from the original ODE; it does not extend this local approximation to the distant orange points.</p>
<p><strong>Scope.</strong> The Hopf theorem establishes one local small-cycle branch. Separately, the report uses uniqueness, permanence and the Poincaré–Bendixson argument to prove that every nonstationary positive trajectory has a periodic limit for every <img src="equations/inline-6c55d6b4e698.svg" alt="m&gt;24/5" align="middle"> on this consumption path. These statements still do not determine the total number of cycles, or identify every computed orbit with one globally continued branch.</p>
</details>

</td>
</tr></tbody>
</table>

### 9.5 The two capacity thresholds on the slide use another parameter path

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), Example8.3: two Hopf segments in the Bazykin model.</strong> Source equations, equilibrium elimination, zero-trace curve and checks for a selected parameter section.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=346">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Actual source example.</strong> Kuznetsov (1998), Example 8.3, the Bazykin predator–prey system, pp.325–328 and Figures 8.9–8.10. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=346">Source PDF, page 346</a>. This example has two Hopf-curve segments. It shows why each crossing must be calculated on a specified parameter path. We retain the source parameters <img src="equations/inline-f92819cfb3f2.svg" alt="a,\delta,\varepsilon" align="middle" />, with <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /> denoting the original <img src="equations/inline-4893e9df8b54.svg" alt="\alpha" align="middle" />.</p>
<h4>1. Source system and positive equilibria</h4>
<p>The source fixes <img src="equations/inline-3f1b7ee5d03b.svg" alt="\gamma=1" align="middle" /> and a sufficiently small positive <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" /> (written <img src="equations/inline-cd6251a77813.svg" alt="0&lt;\varepsilon\ll1" align="middle" />). Its parameters <img src="equations/inline-5884d0e4f177.svg" alt="a,\delta" align="middle" /> are nonnegative; the following discussion uses their positive interior:</p>
<p><img src="equations/math-dd2996f7803b.svg" alt="\dot x=x-\frac{xy}{1+ax}-\varepsilon x^2,\qquad\dot y=-y+\frac{xy}{1+ax}-\delta y^2." /></p>
<p>At positive equilibria, divide by <img src="equations/inline-2d711642b726.svg" alt="x" align="middle" /> and <img src="equations/inline-a1fce4363854.svg" alt="y" align="middle" />:</p>
<p><img src="equations/math-55c9e5b76041.svg" alt="y=(1+ax)(1-\varepsilon x),\qquad\delta y=\frac{x}{1+ax}-1." /></p>
<p>Elimination of <img src="equations/inline-a1fce4363854.svg" alt="y" align="middle" /> gives the cubic</p>
<p><img src="equations/math-f6fe981d63b8.svg" alt="Q(x;a,\delta)=\delta(1+ax)^2(1-\varepsilon x)-(1-a)x+1=0." /></p>
<p>This expands the source example's elimination. Feasibility requires <img src="equations/inline-17be29a8a74e.svg" alt="x&gt;0" align="middle" />, <img src="equations/inline-f427bfaaaa4e.svg" alt="1-\varepsilon x&gt;0" align="middle" />, and a positive right side in the second equilibrium equation.</p>
<h4>2. Compute the zero-trace condition at the same equilibrium</h4>
<p>Differentiate the vector field and use both equilibrium relations:</p>
<p><img src="equations/math-0e3b937c9af7.svg" alt="T=1-2\varepsilon x-\frac{y}{(1+ax)^2}-\delta y=\frac{1+(2a-\varepsilon-1)x-2a\varepsilon x^2}{1+ax}." /></p>
<p>Zero-trace points therefore satisfy <img src="equations/inline-3b6d2681a313.svg" alt="Q=0" align="middle" /> and</p>
<p><img src="equations/math-b1f34eb5f92a.svg" alt="1+(2a-\varepsilon-1)x-2a\varepsilon x^2=0." /></p>
<p>Eliminating the equilibrium coordinate gives the curve <img src="equations/inline-aaa9402664f1.svg" alt="h" align="middle" /> reported on p.326:</p>
<p><img src="equations/math-98aa5691f7d4.svg" alt="\begin{aligned}0={}&amp;4\varepsilon[a(a-1)+\varepsilon(a+1)]\\&amp;+[2(\varepsilon+1)a^2+(3\varepsilon^2-2\varepsilon-1)a+\varepsilon(\varepsilon^2-2\varepsilon+5)]\delta\\&amp;+(a+\varepsilon-1)^2\delta^2.\end{aligned}" /></p>
<p>Call the displayed polynomial <img src="equations/inline-e7a707c4346d.svg" alt="h(a,\delta)" align="middle" /> and the trace numerator <img src="equations/inline-c90d4d79707e.svg" alt="N(x)=1+(2a-\varepsilon-1)x-2a\varepsilon x^2" align="middle" />. Direct elimination verifies</p>
<p><img src="equations/math-80fed46f1c83.svg" alt="\operatorname{Res}_x(Q,N)=-a^2\varepsilon\,h(a,\delta)." /></p>
<p>For <img src="equations/inline-15e930a88311.svg" alt="a&gt;0,\varepsilon&gt;0" align="middle" />, the prefactor is nonzero, producing the source zero-trace candidate curve. Positive-equilibrium feasibility must still be checked after substituting the roots.</p>
<h4>3. Separate the two Hopf segments from the neutral-saddle segment</h4>
<p>Within the stated fixed-small-<img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" /> regime, the source checks the determinant at each candidate. The zero-trace curve touches the fold curve at two BT points. Between them, <img src="equations/inline-7d857db4f9d6.svg" alt="D&lt;0" align="middle" /> gives neutral saddles. The outer portions with <img src="equations/inline-d45123816b8e.svg" alt="D&gt;0" align="middle" /> form the two Hopf segments <img src="equations/inline-797bc465d422.svg" alt="h_1,h_2" align="middle" />. The source also evaluates <img src="equations/inline-8a05e9794981.svg" alt="\ell_1" align="middle" />: one segment contains a Bautin point with <img src="equations/inline-ce2717113c12.svg" alt="\ell_1=0" align="middle" />. Even the stability of a new small cycle must therefore be checked at its own location.</p>
<h4>4. Calculate a crossing on a prescribed parameter path</h4>
<p>For a path <img src="equations/inline-3949ee14ed27.svg" alt="(a(s),\delta(s))" align="middle" />, differentiating <img src="equations/inline-3b6d2681a313.svg" alt="Q=0" align="middle" /> gives</p>
<p><img src="equations/math-837b6a95605a.svg" alt="x&#x27;(s)=-\frac{Q_a a&#x27;(s)+Q_\delta\delta&#x27;(s)}{Q_x}." /></p>
<p>The trace derivative along it is</p>
<p><img src="equations/math-7bed7d09bf23.svg" alt="\frac{dT}{ds}=T_xx&#x27;(s)+T_a a&#x27;(s)+T_\delta\delta&#x27;(s)." /></p>
<p>These equations expand the one-parameter section calculation for the source diagram. Each intersection requires feasibility, <img src="equations/inline-d45123816b8e.svg" alt="D&gt;0" align="middle" />, <img src="equations/inline-8b7fa3cc4b11.svg" alt="dT/ds\ne0" align="middle" /> and <img src="equations/inline-83ec10506476.svg" alt="\ell_1\ne0" align="middle" /> to give a nondegenerate Hopf crossing.</p>
<p><strong>Match to the right column.</strong> The source curves lie in Bazykin's <img src="equations/inline-87532b758a39.svg" alt="(a,\delta)" align="middle" /> plane. Our two thresholds lie on a separate <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" /> path with explicitly fixed remaining parameters. The right column recomputes both spectra and cubic coefficients for that path.</p>
<h4>5. Fully compute two crossings in the actual Bazykin equations</h4>
<p>The following is an independently calculated section of Example8.3, explicitly supplementary to the book's diagram. Fix <img src="equations/inline-713b220b8915.svg" alt="\varepsilon=1/100" align="middle" />, <img src="equations/inline-ea0a7e034ada.svg" alt="\delta=1/5" align="middle" /> and vary the source parameter <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" />. No coefficients from our model are used. Then the zero-trace polynomial reduces to</p>
<p><img src="equations/math-195d91e74cb1.svg" alt="2420000a^2-1613700a+247821=0,\qquad a_\pm=\frac{1467}{4400}\pm\frac{\sqrt{1401}}{400}." /></p>
<p>The remainder of <img src="equations/inline-4ae81572f06e.svg" alt="Q" align="middle" /> after division by <img src="equations/inline-8ce86a6ae65d.svg" alt="N" align="middle" /> is <img src="equations/inline-30a7a68b90a1.svg" alt="[(22000a-11801)x+12100]/2000" align="middle" />. Consequently the common roots are calculated without guessing an equilibrium branch:</p>
<p><img src="equations/math-2827591c92e2.svg" alt="x_\pm=\frac{12100}{11801-22000a_\pm},\qquad y_\pm=(1+a_\pm x_\pm)(1-x_\pm/100)." /></p>
<p>Both are positive and have <img src="equations/inline-528a253971f0.svg" alt="x&lt;100" align="middle" />. For <img src="equations/inline-97677e287148.svg" alt="S=1+ax" align="middle" />, direct differentiation gives the actual source Jacobian</p>
<p><img src="equations/math-d0bdbb948d8c.svg" alt="J=\begin{pmatrix}1-y/S^2-2\varepsilon x&amp;-x/S\\y/S^2&amp;-1+x/S-2\delta y\end{pmatrix}." /></p>
<p>At coexistence its lower-right entry is <img src="equations/inline-61e53eb45edf.svg" alt="-\delta y" align="middle" />, so</p>
<p><img src="equations/math-2634e577c1a1.svg" alt="D=-\delta y(1-y/S^2-2\varepsilon x)+\frac{xy}{S^3}." /></p>
<p>Use <img src="equations/inline-b0fea506ee9f.svg" alt="x_a=-Q_a/Q_x" align="middle" /> and <img src="equations/inline-210e49686d29.svg" alt="T_a^{\rm total}=T_a-T_xQ_a/Q_x" align="middle" />. Substitution gives the following two <strong>supplementary numerical evaluations</strong>, with nonzero <img src="equations/inline-4514eca00162.svg" alt="Q_x" align="middle" /> at both points:</p>
<table>
<thead>
<tr>
<th>Quantity</th>
<th style="text-align:right">Lower crossing <img src="equations/inline-5754d847337c.svg" alt="a_-" align="middle" /></th>
<th style="text-align:right">Upper crossing <img src="equations/inline-c2e5d94d09de.svg" alt="a_+" align="middle" /></th>
</tr>
</thead>
<tbody>
<tr>
<td><img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /></td>
<td style="text-align:right">0.239834254548</td>
<td style="text-align:right">0.426983927270</td>
</tr>
<tr>
<td><img src="equations/inline-2d711642b726.svg" alt="x" align="middle" /></td>
<td style="text-align:right">1.854506628912</td>
<td style="text-align:right">5.026266186951</td>
</tr>
<tr>
<td><img src="equations/inline-a1fce4363854.svg" alt="y" align="middle" /></td>
<td style="text-align:right">1.417980781311</td>
<td style="text-align:right">2.988001762541</td>
</tr>
<tr>
<td><img src="equations/inline-3f39d5c348e5.svg" alt="D" align="middle" /></td>
<td style="text-align:right">0.791537688694</td>
<td style="text-align:right">0.125148344723</td>
</tr>
<tr>
<td><img src="equations/inline-81ff74683ff9.svg" alt="T_a^{\rm total}" align="middle" /></td>
<td style="text-align:right">0.764671048672</td>
<td style="text-align:right">−7.249929201145</td>
</tr>
<tr>
<td>Original-time cubic <img src="equations/inline-c609f244935c.svg" alt="c_B" align="middle" /> with <img src="equations/inline-dc9cc7d952ba.svg" alt="q_1=1" align="middle" /></td>
<td style="text-align:right">−0.004650328706</td>
<td style="text-align:right">−0.014992431965</td>
</tr>
</tbody>
</table>
<h4>6. Reproduce the nonlinear coefficients in that table</h4>
<p>Differentiate the same rational source equations. The second derivatives are</p>
<p><img src="equations/math-58515113319f.svg" alt="\begin{aligned}F_{xx}&amp;=2ay/S^3-2\varepsilon,&amp;F_{xy}&amp;=-S^{-2},&amp;F_{yy}&amp;=0,\\G_{xx}&amp;=-2ay/S^3,&amp;G_{xy}&amp;=S^{-2},&amp;G_{yy}&amp;=-2\delta.\end{aligned}" /></p>
<p>The only nonzero third derivatives, including their symmetric permutations, are</p>
<p><img src="equations/math-116e933dd54a.svg" alt="F_{xxx}=-6a^2y/S^4,\quad F_{xxy}=2a/S^3,\qquad G_{xxx}=6a^2y/S^4,\quad G_{xxy}=-2a/S^3." /></p>
<p>Assemble <img src="equations/inline-d8568ab81c0e.svg" alt="B,C" align="middle" /> from these raw derivatives with the Taylor factors <img src="equations/inline-af021b0b3f5f.svg" alt="1/2,1/6" align="middle" /> outside. At either crossing set <img src="equations/inline-d52503f50a8b.svg" alt="\omega=\sqrt D" align="middle" /> and</p>
<p><img src="equations/math-583d674943dc.svg" alt="q=\begin{pmatrix}1\\(i\omega-J_{11})/J_{12}\end{pmatrix},\qquad\bar p^T=\frac{(-\bar q_2,1)}{q_2-\bar q_2}." /></p>
<p>Thus <img src="equations/inline-b860e60b9734.svg" alt="\bar p^Tq=1" align="middle" /> and <img src="equations/inline-182522cda107.svg" alt="\bar p^T\bar q=0" align="middle" />. Cayley–Hamilton gives <img src="equations/inline-d890f4be678e.svg" alt="J^2=-\omega^2I" align="middle" />, which makes the two required solves explicit:</p>
<p><img src="equations/math-954146e9a5b0.svg" alt="h_{11}=\frac{J B(q,\bar q)}{\omega^2},\qquad h_{20}=-\frac{(2i\omega I+J)B(q,q)}{3\omega^2}." /></p>
<p>For the lower and upper crossings respectively, they evaluate to</p>
<p><img src="equations/math-77d1998f7e88.svg" alt="\begin{aligned}h_{11,-}&amp;\approx\binom{0.36353063}{0.07552133},\\h_{20,-}&amp;\approx\binom{0.58420715-0.36745933i}{-0.38510828-0.37365614i},\\h_{11,+}&amp;\approx\binom{0.98085698}{0.35836089},\\h_{20,+}&amp;\approx\binom{-0.07571817+0.04607167i}{-0.01645924+0.07877282i}.\end{aligned}" /></p>
<p>Finally compute</p>
<p><img src="equations/math-476d24d811c1.svg" alt="G_{21}=\bar p^T[C(q,q,\bar q)+2B(q,h_{11})+B(\bar q,h_{20})],\qquad c_B=\tfrac12\operatorname{Re}G_{21}." /></p>
<p>The respective values are <img src="equations/inline-4686c2af1939.svg" alt="G_{21,-}\approx-0.009300657413-0.139298582079i" align="middle" /> and <img src="equations/inline-5d1f3fd5700f.svg" alt="G_{21,+}\approx-0.029984863929-0.206641771367i" align="middle" />. Both <img src="equations/inline-c609f244935c.svg" alt="c_B" align="middle" /> values are negative. Together with the opposite trace crossing signs, these calculations give a stable small cycle just above <img src="equations/inline-5754d847337c.svg" alt="a_-" align="middle" /> and just below <img src="equations/inline-c2e5d94d09de.svg" alt="a_+" align="middle" />. They establish these two local events, not global continuation between the cycle families. <a href="verify_bazykin_source.py">The source-example checker</a> independently differentiates the original equations, verifies the radicals and feasibility, solves for the moving equilibrium derivative and evaluates the tensor contractions at 60-digit precision.</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. Our calculation</strong>

<p>The main figure scans m; another family fixes (r,α,m,β,e,d)=(8/3,2,6,1,1,1) and scans k.</p>

<strong>2. Our calculation</strong>

<p>In the separate family, two Hopf crossings occur at k=2 and k≈2.51408, with parameter and spectral calculations expanded in the right cell.</p>

<details><summary><strong>Mathematical Details: full model derivation 9.5</strong></summary>
<p>For this different parameter family, solve the equilibrium equation for k:</p>
<p><img src="equations/math-f400ffedb230.svg" alt="Mathematical formula"></p>
<p>The trace along that branch is</p>
<p><img src="equations/math-057c2f2e437c.svg" alt="Mathematical formula"></p>
<p>Its positive zeros are <img src="equations/inline-4f7a8ee68bab.svg" alt="X_1=1/2" align="middle"> and <img src="equations/inline-a0ced5b24564.svg" alt="X_2=(9+\sqrt{241})/32" align="middle">. Substitution yields</p>
<p><img src="equations/math-ae4a94ec5465.svg" alt="Mathematical formula"></p>
<p>The report considers <img src="equations/inline-3084c0d952ac.svg" alt="19/10\le k\le13/5" align="middle">. On this interval the discriminant of <img src="equations/inline-c22beacde70b.svg" alt="P_X" align="middle"> is <img src="equations/inline-bb036067a770.svg" alt="128(8k^2-23k+2)/(9k^2)&lt;0" align="middle"> and its leading coefficient is positive. The equilibrium is therefore unique and simple, with <img src="equations/inline-059dd88dd4be.svg" alt="X'(k)&gt;0" align="middle">. The factored trace makes it a source between the two crossings and a sink on the two outside portions of this interval.</p>
<p>The original-time test values are</p>
<p><img src="equations/math-3ad058f19372.svg" alt="Mathematical formula"></p>
<p><img src="equations/math-a3c80d229f58.svg" alt="Mathematical formula"></p>
<p>Small attracting periodic orbits therefore occur just above <img src="equations/inline-1bdfdabfb7cc.svg" alt="k_1" align="middle"> and just below <img src="equations/inline-a8cd867fa822.svg" alt="k_2" align="middle">. Both critical equilibria are attracting weak foci. These two local tests do not establish that the two cycle families connect globally, or exclude distant cycles after local stability returns.</p>
<p><strong>Report correspondence and reproduction:</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">report PDF</a>, Theorem 3.3(v) and Theorem 3.5(i)–(ii); <a href="../references/report-v9/Report_Group2_v9.tex">TeX source</a>, labels <code>hopf:total</code>, <code>hopf:tensor</code>, <code>hopf:shared</code>, <code>hopf:kvalues</code>. The consumption-path exact checks are in <a href="verify_hopf.py">verify_hopf.py</a>; <a href="verify_enrichment.py">verify_enrichment.py</a> independently checks both enrichment events using exact branch/spectral algebra and 60-digit tensor calculations; numerical plotting settings are in the <a href="figures/hopf-consumption.py">figure script</a>.</p>
</details>

</td>
</tr></tbody>
</table>

