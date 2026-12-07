[Back to index](../README_EN.md) · [中文](README.md) · **English**

[Previous: Slide 09](../Detailed%20Explanation%20for%20Slide%2009/README_EN.md) · [Next: Slide 11](../Detailed%20Explanation%20for%20Slide%2011/README_EN.md)

# Slide 10 — How Two Fold Curves Meet at a Cusp

> Two Fold Curves Meet at a Cusp

## 01 — Mathematical Questions

- P6 crossed two folds while varying one parameter. How are those collisions arranged when two parameters vary?
- Why are there three coexistence equilibria inside the cusp region and one outside?
- Is the triple root only an algebraic event, or can we also determine whether nearby populations approach it?

**Identify the plotted space first.** Both axes of the left panel, m and β, are model parameters. Each point specifies a model. A curve marks parameter pairs at which two equilibria collide; the cusp marks their three-way collision. Population coordinates are denoted separately by (X,Y).

## 02 — Main Results

Fix $`(r,k,\alpha,e,d)=(1,1,10,1,2)`$ and vary the original parameters m and β independently. The cusp parameter pair and population state are

![Mathematical formula](equations/math-763dbc6e710c.svg)

The subscript c denotes the cusp on this page; it is distinct from P4's invasion-threshold notation.

![Cusp in the original parameter plane and a fixed-consumption section](figures/cusp-curves.svg)

| Parameter location near the cusp | Number of distinct coexistence equilibria |
| --- | --- |
| Inside the wedge between the curves | 3 simple equilibria |
| Outside the wedge | 1 simple equilibrium |
| On a curve, away from its tip | 2 distinct equilibria: one double root and one simple root |
| At the cusp itself | 1 position, with multiplicity 3 |

**Reading the figure:** the green region in the left panel has three equilibria. The right panel follows the vertical dashed line at fixed m = 3.4, varying only β. Count the intersections of a vertical line with that equilibrium branch. Curve colours identify collision branches; they do not by themselves encode stability.

At the cusp, $`P=P_X=P_{XX}=0`$. A negative transverse eigenvalue and an inward centre cubic term establish that **the triple equilibrium is locally asymptotically stable**. This does not claim convergence from every positive initial state.

## 03 — Literature & Mathematical Analysis

The left column develops the equations, transformations, substitutions and condition checks in the cited source. The right column retains the complete corresponding calculations for our original model. Both derivations can be expanded independently.

### 10.1 Locate the triple root from the equilibrium polynomial

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), second edition.</strong> Exact section and equation locations are followed by the detailed source calculations.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=322">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov (1998), §8.2.1, equation (8.11) and Lemma 8.1, pp.301–303. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=322">Source PDF, page 322</a>. The source begins with an explicit scalar two-parameter equation and verifies more than the presence of a triple root.</p>
<h4>1. State the source equation and critical conditions</h4>
<p><img src="equations/math-1c56cb16a420.svg" alt="\dot x=f(x,\alpha),\qquad x\in\mathbb R,\quad\alpha=(\alpha_1,\alpha_2)\in\mathbb R^2." /></p>
<p>After translating the critical point to <img src="equations/inline-a2c508f756fd.svg" alt="(0,0)" align="middle" />,</p>
<p><img src="equations/math-c0aed451dc72.svg" alt="f(0,0)=0,\qquad f_x(0,0)=0,\qquad f_{xx}(0,0)=0." /></p>
<p>The first condition gives an equilibrium. The second removes the linear term. The third removes the quadratic term responsible for an ordinary fold. Expand</p>
<p><img src="equations/math-217baadabeac.svg" alt="f(x,\alpha)=f_0(\alpha)+f_1(\alpha)x+f_2(\alpha)x^2+f_3(\alpha)x^3+O(x^4)," /></p>
<p>where <img src="equations/inline-43dc4850a783.svg" alt="f_j(\alpha)=\partial_x^jf(0,\alpha)/j!" align="middle" />. Thus <img src="equations/inline-98a9e0edb5fa.svg" alt="f_0(0)=f_1(0)=f_2(0)=0" align="middle" />.</p>
<h4>2. Verify that the cubic term survives</h4>
<p>The source condition (C.1) is</p>
<p><img src="equations/math-674a04fd8631.svg" alt="f_3(0)=\frac16f_{xxx}(0,0)\ne0." /></p>
<p>It ensures that the first nonzero state term is cubic. If it vanishes too, this cusp theorem does not apply. On the right, <img src="equations/inline-ef27688f691c.svg" alt="P_{XXX}" align="middle" /> establishes triple-root multiplicity, followed by the actual transverse and centre-dynamics calculations.</p>
<h4>3. Verify that the parameters act independently</h4>
<p>Condition (C.2) is</p>
<p><img src="equations/math-3afd56f5d106.svg" alt="\det\begin{pmatrix}f_{\alpha_1}&amp;f_{\alpha_2}\\f_{x\alpha_1}&amp;f_{x\alpha_2}\end{pmatrix}_{(0,0)}\ne0." /></p>
<p>The rows measure changes in the constant and linear terms. Their independence lets the two parameters control these two departures separately.</p>
<p>Remark2 on p.303 combines the checks through</p>
<p><img src="equations/math-27d2a946ae48.svg" alt="\Phi(x,\alpha)=(f,f_x,f_{xx})." /></p>
<p>At the critical point,</p>
<p><img src="equations/math-95b38ba858bc.svg" alt="D\Phi=\begin{pmatrix}0&amp;f_{\alpha_1}&amp;f_{\alpha_2}\\0&amp;f_{x\alpha_1}&amp;f_{x\alpha_2}\\f_{xxx}&amp;f_{xx\alpha_1}&amp;f_{xx\alpha_2}\end{pmatrix}." /></p>
<p>Expansion down the first column yields</p>
<p><img src="equations/math-1ef45b104821.svg" alt="\det D\Phi=f_{xxx}\,(f_{\alpha_1}f_{x\alpha_2}-f_{\alpha_2}f_{x\alpha_1})." /></p>
<p>Thus (C.1) and (C.2) make the three critical equations regular in their three unknowns. This determinant calculation expands the source remark; the next subsection performs the quadratic elimination.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Model step</strong>
<p>Solving our P,P_X,P_XX yields X=0.30, (m,β)=(3.7,0.135); substitution into Y=emX/d−β gives Y=0.42&gt;0.</p>
<strong>2. Model step</strong>
<p>In our model P_XXX=6rα/k&gt;0; the transverse eigenvalue is T, evaluated explicitly in the centre-manifold calculation of 10.4.</p>
<details><summary><strong>Mathematical Details: 10.1 complete derivation</strong></summary>
<p>The coexistence conditions give</p>
<p><img src="equations/math-7348daf136ef.svg" alt="Mathematical formula"></p>
<p>A triple root requires three equations at the same position:</p>
<p><img src="equations/math-2b22fd291675.svg" alt="Mathematical formula"></p>
<p>Starting with the last equation and substituting back gives</p>
<p><img src="equations/math-4b3860e1437d.svg" alt="Mathematical formula"></p>
<p><img src="equations/math-388af34ece72.svg" alt="Mathematical formula"></p>
<p>This algebraic root is feasible, since</p>
<p><img src="equations/math-f309cc70c630.svg" alt="Mathematical formula"></p>
<p>Furthermore,</p>
<p><img src="equations/math-cfe7fea08920.svg" alt="Mathematical formula"></p>
<p>The root is exactly triple rather than more degenerate. We must still check whether the parameters supply two independent directions and whether the full dynamics has a one-dimensional centre direction.</p>
</details>
</td>
</tr></tbody>
</table>

### 10.2 How do two parameters unfold the triple root?

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), second edition.</strong> Exact section and equation locations are followed by the detailed source calculations.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=322">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov (1998), §8.2.1, equations (8.12)–(8.14), pp.301–303. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=322">Source PDF, page 322</a>. Follow the source sequence: shift coordinates, change parameters, then normalise the cubic term.</p>
<h4>1. Expand the parameter-dependent shift</h4>
<p>Start with <img src="equations/inline-34c47658b0b0.svg" alt="f=f_0+f_1x+f_2x^2+f_3x^3+O(x^4)" align="middle" />. Put <img src="equations/inline-ac8d870d7717.svg" alt="\xi=x+\delta(\alpha)" align="middle" />, so <img src="equations/inline-360968d327cd.svg" alt="x=\xi-\delta" align="middle" />. The polynomial terms expand as</p>
<p><img src="equations/math-e3bf83856841.svg" alt="\begin{aligned}f_0+f_1(\xi-\delta)+f_2(\xi-\delta)^2+f_3(\xi-\delta)^3={}&amp;(f_0-f_1\delta+f_2\delta^2-f_3\delta^3)\\&amp;+(f_1-2f_2\delta+3f_3\delta^2)\xi\\&amp;+(f_2-3f_3\delta)\xi^2+f_3\xi^3.\end{aligned}" /></p>
<p>Higher-order terms contribute smooth smaller corrections. The source writes the quadratic coefficient as</p>
<p><img src="equations/math-ce4e2093ebd3.svg" alt="\mathcal Q(\alpha,\delta)=f_2(\alpha)-3f_3(\alpha)\delta+\delta^2\psi(\alpha,\delta)." /></p>
<h4>2. Eliminate the quadratic term through the implicit function theorem</h4>
<p>At the critical point <img src="equations/inline-2b8d9037be70.svg" alt="\mathcal Q(0,0)=0" align="middle" /> and</p>
<p><img src="equations/math-f8990da23d8f.svg" alt="\mathcal Q_\delta(0,0)=-3f_3(0)\ne0." /></p>
<p>A unique local smooth <img src="equations/inline-cc1e77e2c792.svg" alt="\delta(\alpha)" align="middle" /> therefore makes <img src="equations/inline-08f94a73914b.svg" alt="\mathcal Q=0" align="middle" />. At leading order <img src="equations/inline-d349bded9172.svg" alt="\delta\approx f_2/(3f_3)" align="middle" />; the source uses the full implicit function.</p>
<h4>3. Define parameters from the remaining constant and linear terms</h4>
<p>Equation (8.13) defines <img src="equations/inline-ac6cb0666585.svg" alt="\mu_1" align="middle" /> as the constant coefficient and <img src="equations/inline-a202073a149b.svg" alt="\mu_2" align="middle" /> as the coefficient of <img src="equations/inline-70c52efae897.svg" alt="\xi" align="middle" />:</p>
<p><img src="equations/math-321163311b1a.svg" alt="\dot\xi=\mu_1(\alpha)+\mu_2(\alpha)\xi+c(\alpha)\xi^3+O(\xi^4)." /></p>
<p>At the critical point <img src="equations/inline-02d354e1de02.svg" alt="f_0=f_1=f_2=\delta=0" align="middle" />. All products of two small quantities disappear from the first parameter derivatives, giving</p>
<p><img src="equations/math-946bcf6c905c.svg" alt="D_\alpha(\mu_1,\mu_2)(0)=\begin{pmatrix}f_{\alpha_1}&amp;f_{\alpha_2}\\f_{x\alpha_1}&amp;f_{x\alpha_2}\end{pmatrix}_{(0,0)}." /></p>
<p>Condition (C.2) makes this invertible, so <img src="equations/inline-9a86f1408601.svg" alt="(\mu_1,\mu_2)" align="middle" /> are valid local parameter coordinates.</p>
<h4>4. Normalise the cubic coefficient explicitly</h4>
<p>Following the <a href="https://webspace.science.uu.nl/~kouzn101/BOOK_ERR2.pdf#page=16">author's official erratum, PDF page 16</a>, which corrects printed page 302, use <img src="equations/inline-99a5c870f97f.svg" alt="\eta=\sqrt{|c|}\,\xi" align="middle" />. For fixed parameters, <img src="equations/inline-2e7d2c03a950.svg" alt="c" align="middle" /> is constant. Multiplication by <img src="equations/inline-290337e0cb82.svg" alt="\sqrt{|c|}" align="middle" /> gives</p>
<p><img src="equations/math-240ad335b5ed.svg" alt="\dot\eta=\sqrt{|c|}\mu_1+\mu_2\eta+\frac{c}{|c|}\eta^3+O(\eta^4)." /></p>
<p>Define <img src="equations/inline-09268eaccd24.svg" alt="\beta_1=\sqrt{|c|}\mu_1" align="middle" />, <img src="equations/inline-4a7141637db8.svg" alt="\beta_2=\mu_2" align="middle" />, and <img src="equations/inline-ac39f6d88be0.svg" alt="s=\operatorname{sign}c(0)" align="middle" />. This gives the form of equation (8.14):</p>
<p><img src="equations/math-885a8f6bacd2.svg" alt="\dot\eta=\beta_1+\beta_2\eta+s\eta^3+O(\eta^4)." /></p>
<p>These left-column coordinate calculations explain the source theorem. The right column keeps our original model parameters and its exact translated equilibrium polynomial, and calculates the actual parameter-map determinant.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Model step</strong>
<p>With b=β−0.135 and v=m−3.7, our equilibrium polynomial becomes exactly 10u³+vu+(3v/10−2b)=0; this is an algebraic translation, not nondimensionalization.</p>
<strong>2. Model step</strong>
<p>Our coefficient-map determinant is −2≠0, so (m,β) genuinely unfold both cusp directions.</p>
<details><summary><strong>Mathematical Details: 10.2 complete derivation</strong></summary>
<p>Introduce local displacements</p>
<p><img src="equations/math-7c6e1e55d788.svg" alt="Mathematical formula"></p>
<p>These record distance from the critical values. They do not nondimensionalize the state, parameters or time. Direct expansion gives the exact identity</p>
<p><img src="equations/math-0bea5e5a9865.svg" alt="Mathematical formula"></p>
<p>Let the linear coefficient be <img src="equations/inline-7b96488e4992.svg" alt="a_1=v" align="middle" /> and the constant coefficient <img src="equations/inline-cef55b20c8a0.svg" alt="a_0=3v/10-2b" align="middle" />. Their parameter derivative is</p>
<p><img src="equations/math-650ce19fba8a.svg" alt="Mathematical formula"></p>
<p>Thus m and β genuinely provide independent changes of those coefficients.</p>
<p>The discriminant of <img src="equations/inline-31d21d06904d.svg" alt="10u^3+vu+a_0" align="middle" /> is</p>
<p><img src="equations/math-94373ca3c810.svg" alt="Mathematical formula"></p>
<p>It gives three distinct real roots for <img src="equations/inline-6a1b31e8fd2e.svg" alt="\Delta&gt;0" align="middle" /> and one real root for <img src="equations/inline-21c7b4df690c.svg" alt="\Delta&lt;0" align="middle" />. Near the critical parameters these roots remain near <img src="equations/inline-7ce39aae27ac.svg" alt="X_c=3/10" align="middle" />. Strict feasibility at the collision, <img src="equations/inline-269cf8c46ece.svg" alt="s&lt;X&lt;k,Y&gt;0" align="middle" />, means that all nearby real roots remain feasible. The real-root count is therefore the coexistence-equilibrium count locally.</p>
<p>The boundary has <img src="equations/inline-ecbffc87b953.svg" alt="\Delta=0" align="middle" />. Away from the origin it consists of a double root and a simple root; at <img src="equations/inline-f234d0ee2b52.svg" alt="v=a_0=0" align="middle" /> they merge into a triple root. The cusp region is</p>
<p><img src="equations/math-cd30c1adf7b6.svg" alt="Mathematical formula"></p>
<p>It can occur only for <img src="equations/inline-330c90ea281c.svg" alt="v&lt;0" align="middle" />, or <img src="equations/inline-27ab86454cdc.svg" alt="m&lt;3.7" align="middle" />. Converting these coefficient coordinates back to the original parameters tilts this region into the cusp seen in the figure.</p>
</details>
</td>
</tr></tbody>
</table>

### 10.3 The two fold curves and a reproducible section

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), second edition.</strong> Exact section and equation locations are followed by the detailed source calculations.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=324">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov (1998), §8.2.2, equation (8.15), Figures 8.3–8.5, pp.303–305. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=324">Source PDF, page 324</a>. The source explicitly analyses the negative-cubic cusp normal form.</p>
<h4>1. Solve the equilibrium and repeated-root equations together</h4>
<p><img src="equations/math-fc1733703e3f.svg" alt="\dot\eta=q(\eta)=\beta_1+\beta_2\eta-\eta^3." /></p>
<p>A repeated root <img src="equations/inline-594e519ae499.svg" alt="z" align="middle" /> satisfies <img src="equations/inline-2ade71ff6d9e.svg" alt="q(z)=q&#x27;(z)=0" align="middle" />. The derivative equation gives <img src="equations/inline-dbdfcc4c0174.svg" alt="\beta_2=3z^2" align="middle" />, followed by <img src="equations/inline-bb4d44dbbef4.svg" alt="\beta_1=-2z^3" align="middle" />. Thus</p>
<p><img src="equations/math-20c96d807480.svg" alt="\Gamma:z\longmapsto(\beta_1,\beta_2)=(-2z^3,3z^2)." /></p>
<p>Eliminating <img src="equations/inline-594e519ae499.svg" alt="z" align="middle" /> using <img src="equations/inline-eead5958a028.svg" alt="\beta_1^2=4z^6" align="middle" /> and <img src="equations/inline-06a4b28a225b.svg" alt="\beta_2^3=27z^6" align="middle" /> gives</p>
<p><img src="equations/math-9cea7fde12e2.svg" alt="4\beta_2^3-27\beta_1^2=0." /></p>
<p>This is the source semicubic parabola. Positive and negative <img src="equations/inline-594e519ae499.svg" alt="z" align="middle" /> parameterise its two branches.</p>
<h4>2. Identify the cusp and ordinary folds</h4>
<p><img src="equations/math-de34eb76e076.svg" alt="\frac{d\beta_1}{dz}=-6z^2,\qquad\frac{d\beta_2}{dz}=6z." /></p>
<p>Both vanish at zero, with cubic and quadratic leading orders. At every boundary point <img src="equations/inline-2aaf8c0d5398.svg" alt="z\ne0" align="middle" />, <img src="equations/inline-0fe4ce2c3b08.svg" alt="q&#x27;&#x27;(z)=-6z\ne0" align="middle" />, giving an ordinary fold. At the origin, <img src="equations/inline-4c184d0a5a0d.svg" alt="q=q&#x27;=q&#x27;&#x27;=0" align="middle" /> and <img src="equations/inline-1a618de359bf.svg" alt="q^{(3)}=-6\ne0" align="middle" />.</p>
<h4>3. Count roots and determine their one-dimensional stability</h4>
<p>Multiplying <img src="equations/inline-e5fdc81ec9e0.svg" alt="q=0" align="middle" /> by <img src="equations/inline-1bad6b8cf971.svg" alt="-1" align="middle" /> gives <img src="equations/inline-c678833f97bd.svg" alt="\eta^3-\beta_2\eta-\beta_1=0" align="middle" />, with discriminant</p>
<p><img src="equations/math-07629d799e3c.svg" alt="\Delta=4\beta_2^3-27\beta_1^2." /></p>
<p>There are three simple real roots for <img src="equations/inline-6a1b31e8fd2e.svg" alt="\Delta&gt;0" align="middle" />, one for <img src="equations/inline-21c7b4df690c.svg" alt="\Delta&lt;0" align="middle" />, and a repeated root on <img src="equations/inline-ecbffc87b953.svg" alt="\Delta=0" align="middle" />. For ordered roots <img src="equations/inline-418be29456c0.svg" alt="z_1&lt;z_2&lt;z_3" align="middle" />,</p>
<p><img src="equations/math-1a565d8da2b8.svg" alt="q&#x27;(z_i)=-\prod_{j\ne i}(z_i-z_j)." /></p>
<p>The signs are negative, positive, negative. The outer roots attract and the middle root repels, as in Figure 8.3.</p>
<h4>4. Calculate an explicit section of the source diagram</h4>
<p>Fix <img src="equations/inline-3c843283dac0.svg" alt="\beta_2=3a^2" align="middle" /> with an arbitrarily small <img src="equations/inline-b115af0d0023.svg" alt="a&gt;0" align="middle" />. The folds occur at <img src="equations/inline-fa259d7dd36f.svg" alt="\beta_1=\pm2a^3" align="middle" />, where</p>
<p><img src="equations/math-ada45e4f7757.svg" alt="\begin{aligned}q\big|_{\beta_1=2a^3}&amp;=-(\eta-2a)(\eta+a)^2,\\q\big|_{\beta_1=-2a^3}&amp;=-(\eta+2a)(\eta-a)^2.\end{aligned}" /></p>
<p>At the middle section <img src="equations/inline-40d5b78df226.svg" alt="\beta_1=0" align="middle" />, the roots are <img src="equations/inline-60d33ac26c12.svg" alt="-\sqrt3a,0,\sqrt3a" align="middle" />, with derivatives <img src="equations/inline-c6b3a9953e37.svg" alt="-6a^2,3a^2,-6a^2" align="middle" />. This factorisation expands the source figure and shows which pair collides at each boundary. The right column performs the corresponding calculations for our own <img src="equations/inline-099bb0f4222c.svg" alt="m(z),\beta(z)" align="middle" /> and numerical section.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Model step</strong>
<p>Parameterize our P(z;m,β)=P_X(z;m,β)=0 by the colliding root z to obtain plotting functions m(z),β(z); the branches join at z=0.3.</p>
<strong>2. Model step</strong>
<p>We count roots satisfying s&lt;X&lt;k at every parameter pair: three feasible coexistence states inside the wedge, one outside, and a double plus simple root on regular fold curves.</p>
<details><summary><strong>Mathematical Details: 10.3 complete derivation</strong></summary>
<p>If z is the double root, <img src="equations/inline-fd04d7a67f86.svg" alt="P_X(z)=0" align="middle" /> gives</p>
<p><img src="equations/math-47106af6ffc7.svg" alt="Mathematical formula"></p>
<p>Substitution in <img src="equations/inline-53f07bf1661b.svg" alt="P(z)=0" align="middle" /> gives</p>
<p><img src="equations/math-989e4927ec26.svg" alt="Mathematical formula"></p>
<p>The figure evaluates these exact algebraic formulas. The side with z below 0.3 describes collision of the two lower roots, and the side above 0.3 the two higher roots. Both derivatives</p>
<p><img src="equations/math-ffc7a9850fc0.svg" alt="Mathematical formula"></p>
<p>vanish at z = 0.3. The translated equation also gives</p>
<p><img src="equations/math-e50f3a6b3abd.svg" alt="Mathematical formula"></p>
<p>the quadratic/cubic parameter relation of a cusp. At nearby non-tip points, <img src="equations/inline-8550543492a1.svg" alt="P_{XX}\ne0" align="middle" /> and the trace remains negative by continuity, so the collisions are ordinary saddle-nodes.</p>
<p>On the section m = 3.4, the two contacts are</p>
<p><img src="equations/math-4e94892ac469.svg" alt="Mathematical formula"></p>
<p>As β increases from 0.07 to 0.11, the distinct coexistence counts are</p>
<table><tbody><tr><td>β</td><td>0.07</td><td>0.08</td><td>0.09</td><td>0.10</td><td>0.11</td></tr><tr><td>Distinct equilibria</td><td>1</td><td>2</td><td>3</td><td>2</td><td>1</td></tr></tbody></table>
<p>For example, β = 0.09 gives prey coordinates <img src="equations/inline-db6e207c61a4.svg" alt="(3-\sqrt3)/10" align="middle" />, <code>3/10</code> and <img src="equations/inline-8953d43cc05c.svg" alt="(3+\sqrt3)/10" align="middle" />. Recover each predator coordinate using <img src="equations/inline-7be3639374b5.svg" alt="Y=1.7X-\beta" align="middle" />.</p>
</details>
</td>
</tr></tbody>
</table>

### 10.4 Why does the triple equilibrium attract locally?

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), second edition.</strong> Exact section and equation locations are followed by the detailed source calculations.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=324">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>Source location.</strong> Kuznetsov (1998), equation (8.15) in §8.2.2, Lemma 8.2 and Theorem 8.1 in §8.2.3, pp.303–306; transverse directions are handled by Theorem 5.2 in §5.1.1, pp.155–156. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=324">Cusp source</a> · <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=176">Reduction principle</a>.</p>
<h4>1. Calculate the critical source normal form</h4>
<p>At <img src="equations/inline-22003f443e5d.svg" alt="(\beta_1,\beta_2)=(0,0)" align="middle" />, the negative-cubic cusp is</p>
<p><img src="equations/math-c3c0c96de3e6.svg" alt="\dot\eta=-\eta^3." /></p>
<p>Positive <img src="equations/inline-59a94416a2a3.svg" alt="\eta" align="middle" /> decreases and negative <img src="equations/inline-59a94416a2a3.svg" alt="\eta" align="middle" /> increases. Separation of variables gives</p>
<p><img src="equations/math-4dd8a0084f66.svg" alt="\frac{d}{dt}\eta^{-2}=2,\qquad\eta(t)=\frac{\eta_0}{\sqrt{1+2\eta_0^2t}}." /></p>
<p>This explicit expansion of the source equation shows asymptotic attraction with a zero eigenvalue and algebraic decay.</p>
<h4>2. Check that higher-order terms preserve the local sign</h4>
<p>Lemma 8.2 treats <img src="equations/inline-2c7d6fee06da.svg" alt="\dot\eta=-\eta^3+O(\eta^4)" align="middle" />. Write the remainder as <img src="equations/inline-b090889d2625.svg" alt="R(\eta)" align="middle" /> with <img src="equations/inline-19dba6e0d792.svg" alt="|R(\eta)|\le C|\eta|^4" align="middle" />. In a neighbourhood with <img src="equations/inline-d10c8a31c893.svg" alt="C|\eta|\le1/2" align="middle" />,</p>
<p><img src="equations/math-ccf4ed8cff57.svg" alt="\eta\dot\eta=-\eta^4+\eta R(\eta)\le-\tfrac12\eta^4&lt;0\quad(\eta\ne0)." /></p>
<p>Thus <img src="equations/inline-e5745580f332.svg" alt="W=\eta^2/2" align="middle" /> decreases strictly. A positive limiting magnitude would keep its derivative bounded away from zero on the negative side, a contradiction. Hence <img src="equations/inline-e38f924e426d.svg" alt="\eta\to0" align="middle" />. This supplies a direct stability estimate for the source's higher-order conclusion.</p>
<h4>3. Restore the transverse direction using the reduction principle</h4>
<p>Theorem 5.2 relates the full system locally to the product of the centre dynamics and transverse linear dynamics. With transverse eigenvalue <img src="equations/inline-f9decb5db369.svg" alt="-\gamma&lt;0" align="middle" />, the form is</p>
<p><img src="equations/math-23784b36d6d8.svg" alt="\dot\eta=-\eta^3+O(\eta^4),\qquad\dot v=-\gamma v." /></p>
<p>The second equation has <img src="equations/inline-ad4ec0c4b8e9.svg" alt="v(t)=v_0e^{-\gamma t}\to0" align="middle" />; the first tends to zero by the preceding calculation. Both directions must be stable for the planar equilibrium to be locally asymptotically stable. With <img src="equations/inline-6e1ea7ead98e.svg" alt="\dot v=+\gamma v" align="middle" />, attraction on the centre manifold would not make the full equilibrium stable.</p>
<h4>4. Why the right column must calculate its own cubic coefficient</h4>
<p>A general centre equation is <img src="equations/inline-bcf8e45d8285.svg" alt="\dot u=a_3u^3+O(u^4)" align="middle" />. To obtain the source's negative-cubic case, one must establish <img src="equations/inline-0164645d5819.svg" alt="a_3&lt;0" align="middle" />. The positive leading coefficient of an equilibrium polynomial is not a substitute. Our invariance-equation calculation gives <img src="equations/inline-71066a0c3644.svg" alt="a_3=-5600/227" align="middle" />, together with transverse eigenvalue <img src="equations/inline-1708104948ad.svg" alt="-227/370" align="middle" />.</p>
<p>The source theorem supplies the implication from these verified coefficients to local stability. The two values and their derivation belong to our model.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Model step</strong>
<p>At the cusp, our transverse eigenvalue is T=−227/370&lt;0 and the original-time centre equation is u̇=−(5600/227)u³+O(u⁴), contracting in both directions.</p>
<strong>2. Model step</strong>
<p>Thus our (X,Y)=(0.30,0.42) is locally attracting; the expanded work retains its Jacobian, centre coefficient, and feasibility check.</p>
<details><summary><strong>Mathematical Details: 10.4 complete derivation</strong></summary>
<p>The critical Jacobian is</p>
<p><img src="equations/math-330259c63927.svg" alt="Mathematical formula"></p>
<p>Its determinant is zero and its trace is</p>
<p><img src="equations/math-45dac6970647.svg" alt="Mathematical formula"></p>
<p>The eigenvalues are <code>0,-227/370</code>. The nonzero direction contracts; the zero direction requires a cubic calculation.</p>
<p>Write the original prey equation as <img src="equations/inline-7ccc9a59467f.svg" alt="\dot x=F(x,y)" align="middle" />. Since <img src="equations/inline-2526ae0ae1d6.svg" alt="F_y(E_c)\ne0" align="middle" />, the pair <img src="equations/inline-3ebf0d1ebf87.svg" alt="u=x-X_c,w=F(x,y)" align="middle" /> is a valid local coordinate system, with <img src="equations/inline-b777f5f6e9b2.svg" alt="\dot u=w" align="middle" />. On <img src="equations/inline-adfbe2a303f9.svg" alt="w=0" align="middle" /> the second equation has</p>
<p><img src="equations/math-87dc6ab51d41.svg" alt="Mathematical formula"></p>
<p>The linear w term in <img src="equations/inline-60e5e5cbe336.svg" alt="\dot w" align="middle" /> is <img src="equations/inline-ce1f6a21b1af.svg" alt="T_cw" align="middle" />. Write the centre manifold as <img src="equations/inline-f9bb52e46015.svg" alt="w=h(u)=a_3u^3+O(u^4)" align="middle" /> and substitute into its invariance equation <img src="equations/inline-7a1244acdb00.svg" alt="h&#x27;(u)h(u)=\dot w" align="middle" />. Cubic terms give</p>
<p><img src="equations/math-81e129cbdafd.svg" alt="Mathematical formula"></p>
<p>The centre dynamics in original time is therefore</p>
<p><img src="equations/math-473461c1c351.svg" alt="Mathematical formula"></p>
<p>For positive u the leading term decreases u; for negative u it increases u. Both sides approach zero. Combining this with transverse contraction establishes local asymptotic stability.</p>
<p>In the nearby three-simple-root region the trace remains negative, while root slopes have signs positive, negative, positive. Thus both outer points attract locally and the middle point is a saddle. These are local conclusions near this cusp. Attraction at the cusp is not a global convergence theorem, and this case differs from the zero-trace triple root in P8, where the transverse eigenvalue also vanishes.</p>
<p><strong>Report correspondence and reproduction:</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">report PDF</a>, Theorem 3.4(iii); <a href="../references/report-v9/Report_Group2_v9.tex">TeX source</a>, labels <code>prop:cusp-example</code> and <code>eq:local-centre</code>. Run <a href="verify_cusp.py">verify_cusp.py</a> to check the triple root, unfolding rank, transverse eigenvalue and cubic coefficient exactly. The <a href="figures/cusp-curves.py">plotting script</a> generates both language figures directly from the polynomial.</p>
</details>
</td>
</tr></tbody>
</table>

