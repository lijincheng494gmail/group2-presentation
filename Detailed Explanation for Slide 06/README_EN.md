[Back to contents](../README_EN.md) · [中文](README.md) · **English**

[Previous：Slide 05](../Detailed%20Explanation%20for%20Slide%2005/README_EN.md) · [Next：Slide 07](../Detailed%20Explanation%20for%20Slide%2007/README_EN.md)

# Slide 06 — Fold Bifurcations: How Equilibria Appear and Disappear

> Fold Bifurcations

Follow equilibria along one parameter family to explain how two contacts change the number of coexistence states.

## 01 — Mathematical Questions

- Why does the coexistence count change as 1 → 3 → 1 when consumption m varies?
- How are the two folds calculated, and which branches meet?
- Which additional conditions turn an algebraic double root into an ordinary saddle-node of the two-dimensional system?

## 02 — Main Results

### Read the graph: one vertical line fixes one parameter value

The horizontal axis is the **parameter $`m`$**; the vertical axis is the **equilibrium prey density $`X`$**. Each distinct intersection with a vertical line gives one coexistence equilibrium. Its predator coordinate follows from $`Y=mX-8/3`$.

![Two folds and the number of coexistence equilibria at fixed parameter values](figures/fold-branches.svg)

*Figure 6.1: Exact equilibrium branches for the original parameter family used in the slide. Colours identify low, middle and high branches; they do not classify stability. This is an equilibrium-branch diagram, not a time trajectory.*

### Why do the folds occur at these two locations?

The fixed parameters are

![(r,k,\alpha,\beta,e,d) =\left(\frac{17}{3},\frac{17}{3},1,\frac83,1,1\right).](equations/math-8523aad4e193.svg)

Substitution into the equilibrium equation from Slide 05 gives

![P(X;m)=X^3-\frac{14}{3}X^2 +\left(m-\frac{17}{3}\right)X-\frac83.](equations/math-24025383fc64.svg)

Two roots meet when the polynomial vanishes and has zero slope at the same point:

![\boxed{P(z;m_f)=0,\qquad P_X(z;m_f)=0.}](equations/math-6f4f7a8bb888.svg)

The two feasible contacts are

![\boxed{(m_1,z_1)=(12,1),\qquad (m_2,z_2)=\left(\frac{37}{3},2\right).}](equations/math-f8f6a082aade.svg)

### What changes when we cross a fold?

| Parameter range | Distinct coexistence equilibria | Branches |
|:---|:---:|:---|
| $`8/17\lt m\lt 12`$ | 1 | High branch only |
| $`m=12`$ | 2 | Low and middle meet at a double root |
| $`12\lt m\lt 37/3`$ | 3 | Three simple roots |
| $`m=37/3`$ | 2 | Middle and high meet at a double root |
| $`m\gt 37/3`$ | 1 | Low branch only |

The count therefore changes as **$`1\to3\to1`$**. At either fold there is **one double root and one simple root**, giving two distinct equilibria. Here $`8/17`$ is the invasion threshold; there is no positive coexistence equilibrium at or below it.

Both contacts satisfy the nondegeneracy conditions for ordinary folds, checked in Section 6.4. [Slide 07](../Detailed%20Explanation%20for%20Slide%2007/README_EN.md) then asks which equilibria attract or repel nearby trajectories.

## 03 — Literature & Mathematical Analysis

Both columns contain expandable mathematical details. The left follows the actual source equations and theorem locations; the right retains the full calculations for our model. Intermediate algebra added to explain a source is identified where it is used.

### 6.1 · Find branches in the original parameter family

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), §3.2, Eq. (3.1).</strong> Exact source branch, parameter projection, stationary point and root counts.</p>
<p><a href="https://doi.org/10.1007/b98848">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>The equilibrium curve actually analysed in the source</h4>
<p><strong>Kuznetsov (1998), second edition, §3.2, Eq. (3.1), Figures 3.2–3.3, printed pp. 80–82.</strong> <a href="https://doi.org/10.1007/b98848">Book</a> · <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=101">Readable text</a>. Its scalar model is</p>
<p><img src="equations/math-8bcf78a13488.svg" alt="\dot u=\mu+u^2=:F(u,\mu)." /></p>
<p>We rename the book's state <img src="equations/inline-2d711642b726.svg" alt="x" align="middle" /> and parameter <img src="equations/inline-4893e9df8b54.svg" alt="\alpha" align="middle" /> as <img src="equations/inline-53a03cedae9b.svg" alt="u,\mu" align="middle" /> to avoid confusion with our prey density and Allee parameter. This is only a notational change.</p>
<h4>Step 1: calculate the whole equilibrium curve</h4>
<p><img src="equations/math-110559683d9d.svg" alt="F=0\iff\mu+u^2=0\iff\mu=-u^2." /></p>
<p>Parametrized by the state, the curve is the smooth parabola <img src="equations/inline-848b7e0769f4.svg" alt="(\mu(u),u)=(-u^2,u)" align="middle" />, exactly the equilibrium geometry of Figure 3.3.</p>
<h4>Step 2: locate its folded parameter projection</h4>
<p><img src="equations/math-25991ff2f346.svg" alt="\mu&#x27;(u)=-2u,\qquad \mu&#x27;&#x27;(u)=-2." /></p>
<p>Only <img src="equations/inline-953a947a0a53.svg" alt="u=0" align="middle" /> is stationary, at parameter <img src="equations/inline-dfbb7bf5e62b.svg" alt="\mu=0" align="middle" />. The second derivative is nonzero. Meanwhile the full tangent</p>
<p><img src="equations/math-8ac8da8c0635.svg" alt="\frac d{du}(\mu(u),u)=(-2u,1)" /></p>
<p>never vanishes. The parameter projection folds, while the equilibrium curve itself remains smooth.</p>
<h4>Step 3: count intersections on the monotone pieces</h4>
<p>The parameter curve increases for <img src="equations/inline-58ff1ed479e3.svg" alt="u&lt;0" align="middle" /> and decreases for <img src="equations/inline-db7dd4e33fa2.svg" alt="u&gt;0" align="middle" />:</p>
<p><img src="equations/math-cc054679c860.svg" alt="\begin{array}{c|c}
\mu&lt;0&amp;u_\pm=\pm\sqrt{-\mu}\quad\text{two distinct equilibria}\\
\mu=0&amp;u=0\quad\text{one double equilibrium root}\\
\mu&gt;0&amp;\text{no equilibria}
\end{array}" /></p>
<p>A single local fold changes the number by two. Our complete cubic branch contains two separate folds, producing the sequence <img src="equations/inline-ec1aba1366ed.svg" alt="1\to3\to1" align="middle" />.</p>
<h4>Step 4: check implicit differentiation</h4>
<p><img src="equations/math-548c99f110ef.svg" alt="F_u\frac{du}{d\mu}+F_\mu=0,
\qquad \frac{du}{d\mu}=-\frac1{2u}." /></p>
<p>At the fold <img src="equations/inline-aafbadce0a1f.svg" alt="F_u=0" align="middle" />, so the state cannot remain a smooth single-valued function of the parameter. The reverse parametrization <img src="equations/inline-f90e19091824.svg" alt="\mu=-u^2" align="middle" /> remains regular. Our calculation of <img src="equations/inline-60876ed14289.svg" alt="m=\mu(X)" align="middle" /> uses this same idea, with actual stationary densities <img src="equations/inline-9f2b92b43318.svg" alt="X=1,2" align="middle" />.</p>

</details>
</td>
<td width="50%" valign="top">
<p>Solve our equilibrium relation as m=μ(X); differentiate and factor μ'(X). The only feasible stationary points are X=1 and X=2. This gives m₁=12 and m₂=37/3; vertical parameter slices have 1, 3, and 1 distinct coexistence equilibria in the successive ranges.</p>
<details><summary><strong>Mathematical Details: 6.1 complete matched derivation</strong></summary>
<h6>Start from the original equilibrium equations</h6>
<p>The original system is</p>
<p><img src="equations/math-33ec4437b724.svg" alt="\dot x=F(x,y)=xf(x)-\frac{mxy}{\beta+y},"></p>
<p><img src="equations/math-233545f539b1.svg" alt="\dot y=G(x,y) =y\left(\frac{emx}{\beta+y}-d\right), \qquad f(x)=r(1-x/k)(1+\alpha x)."></p>
<p>We retain the original density, parameter and time variables. For a coexistence equilibrium <code>(X,Y)</code>, the predator nullcline gives</p>
<p><img src="equations/math-93819f06e2d4.svg" alt="Y=\frac{em}{d}X-\beta."></p>
<p>Substitution into the prey equation yields</p>
<p><img src="equations/math-d6955a69177b.svg" alt="P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0."></p>
<p>For the chosen parameters,</p>
<p><img src="equations/math-acc82b2ae370.svg" alt="f(X)=\left(\frac{17}{3}-X\right)(1+X) =\frac{17}{3}+\frac{14}{3}X-X^2."></p>
<p>Hence</p>
<p><img src="equations/math-c5df965f13ad.svg" alt="P(X;m)=X^3-\frac{14}{3}X^2 +\left(m-\frac{17}{3}\right)X-\frac83, \qquad Y=mX-\frac83."></p>
<h6>Express the parameter as a function of equilibrium density</h6>
<p>Dividing <img src="equations/inline-0cc9dc181c0b.svg" alt="P=0" align="middle" /> by <img src="equations/inline-f0688a8d659a.svg" alt="X\gt 0" align="middle" /> gives</p>
<p><img src="equations/math-01f0b6e0e6fb.svg" alt="\boxed{m=\mu(X) =\frac{17}{3}+\frac{14}{3}X-X^2+\frac{8}{3X}.}"></p>
<p>We can therefore plot the branch exactly as <img src="equations/inline-8086f0d7b6db.svg" alt="(\mu(X),X)" align="middle" />. This representation includes the vertical tangent at a fold without forcing <img src="equations/inline-4b68ab3847fe.svg" alt="X" align="middle" /> to be a single-valued function of <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" />.</p>
<p>Along the branch,</p>
<p><img src="equations/math-a16671550070.svg" alt="Y=\mu(X)X-\frac83=Xf(X)."></p>
<p>Thus <img src="equations/inline-a8f3a0cec371.svg" alt="0\lt X\lt k=17/3" align="middle" /> gives <img src="equations/inline-101e2f8f84da.svg" alt="Y\gt 0" align="middle" />, so this entire branch segment is feasible. Its invasion endpoint is</p>
<p><img src="equations/math-beae9683108c.svg" alt="\mu(k)=\frac{8}{3k}=\frac8{17}=m_c."></p>
<h6>Solve the fold conditions</h6>
<p>Differentiate the identity <img src="equations/inline-0c87f4bb1d33.svg" alt="P(X;\mu(X))=0" align="middle" />:</p>
<p><img src="equations/math-2a7c75b1541f.svg" alt="P_X+P_m\mu'(X)=0."></p>
<p>Since <img src="equations/inline-44f78f3c003f.svg" alt="P_m=X\gt 0" align="middle" />, the condition <img src="equations/inline-2b97b14307f6.svg" alt="P_X=0" align="middle" /> is equivalent to <img src="equations/inline-324cad1df59a.svg" alt="\mu&#x27;(X)=0" align="middle" />. Note that <img src="equations/inline-1f3b787137f1.svg" alt="s=8/(3m)" align="middle" /> changes with <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" />; differentiating <img src="equations/inline-3225c47a30be.svg" alt="P=mX-8/3-Xf(X)" align="middle" /> makes clear that <img src="equations/inline-3f3da340dec2.svg" alt="P_m=X" align="middle" />, not <code>X-s</code>.</p>
<p>Now</p>
<p><img src="equations/math-c814f7a2f041.svg" alt="\begin{aligned} \mu'(X) &amp;=\frac{14}{3}-2X-\frac{8}{3X^2}\\ &amp;=-\frac{2(X-1)(X-2)(3X+2)}{3X^2}. \end{aligned}"></p>
<p>The algebraic solution <img src="equations/inline-5d87158f9c93.svg" alt="X=-2/3" align="middle" /> is infeasible. The only positive solutions are</p>
<p><img src="equations/math-9f47b59669ba.svg" alt="z_1=1,\qquad z_2=2."></p>
<p>Substitution gives</p>
<p><img src="equations/math-bb9ebf00c5e3.svg" alt="\mu(1)=12,\qquad \mu(2)=\frac{37}{3}."></p>
<p>Also,</p>
<p><img src="equations/math-f656bb1da683.svg" alt="\mu''(X)=-2+\frac{16}{3X^3}, \qquad \mu''(1)=\frac{10}{3}&gt;0, \quad \mu''(2)=-\frac43&lt;0."></p>
<p>Thus <img src="equations/inline-23a40b81cf3e.svg" alt="X=1" align="middle" /> is a strict local minimum of <img src="equations/inline-492247e1bab1.svg" alt="\mu" align="middle" />, and <img src="equations/inline-f0f6101fa1a7.svg" alt="X=2" align="middle" /> is a strict local maximum. With coordinates ordered as <code>(m,X)</code>, these become the two turning points in Figure 6.1.</p>
<h6>Monotonicity gives the complete count</h6>
<p>• On <img src="equations/inline-67f0627035a2.svg" alt="0\lt X\lt 1" align="middle" />, <img src="equations/inline-7b343a3033ea.svg" alt="\mu&#x27;\lt 0" align="middle" />: the parameter decreases from <img src="equations/inline-f6883de58558.svg" alt="+\infty" align="middle" /> to <code>12</code>.</p>
<p>• On <img src="equations/inline-6599529a09f9.svg" alt="1\lt X\lt 2" align="middle" />, <img src="equations/inline-847b946676b7.svg" alt="\mu&#x27;\gt 0" align="middle" />: the parameter increases from <code>12</code> to <code>37/3</code>.</p>
<p>• On <img src="equations/inline-53c9fb5c014d.svg" alt="2\lt X\lt 17/3" align="middle" />, <img src="equations/inline-7b343a3033ea.svg" alt="\mu&#x27;\lt 0" align="middle" />: the parameter decreases from <code>37/3</code> to <code>8/17</code>.</p>
<p>Each interval is strictly monotone, so a fixed value of <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> gives at most one solution in each. This proves all five counts in the main table and excludes additional feasible roots. On the <code>(m,X)</code> diagram, fixing <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> is exactly the vertical-line intersection test.</p>
</details>
</td>
</tr></tbody>
</table>

### 6.2 · Identify the colliding roots

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), Lemma 3.1.</strong> Factorization, root slopes, perturbed equilibrium curve and explicit orbit correspondence.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=101">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>How does the source identify collision of two roots?</h4>
<p><strong>Kuznetsov (1998), §3.2, Eq. (3.1) and Lemma 3.1, printed pp. 80–83.</strong> <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=101">Text</a>. Start with the exact normal form, then follow the source's higher-order perturbation.</p>
<h4>Step 1: factor before collision</h4>
<p>For <img src="equations/inline-df3363db68aa.svg" alt="\mu&lt;0" align="middle" />, set <img src="equations/inline-7f08488cc73b.svg" alt="a=\sqrt{-\mu}&gt;0" align="middle" />:</p>
<p><img src="equations/math-8a56b8de1117.svg" alt="F(u,\mu)=u^2-a^2=(u+a)(u-a)." /></p>
<p>The roots <img src="equations/inline-baac7c703e2c.svg" alt="u_-=-a,u_+=a" align="middle" /> have distance <img src="equations/inline-b9fdd54ac0d7.svg" alt="2\sqrt{-\mu}" align="middle" />, which tends to zero as <img src="equations/inline-f727f2d1ea89.svg" alt="\mu\uparrow0" align="middle" />. At the collision <img src="equations/inline-780a94683d53.svg" alt="F=u^2" align="middle" /> has one distinct root of algebraic multiplicity two.</p>
<h4>Step 2: calculate the slope at each root</h4>
<p><img src="equations/math-26c33915ac3d.svg" alt="F_u(u_-)=-2a&lt;0,\qquad F_u(u_+)=2a&gt;0." /></p>
<p>The negative slope gives an attracting scalar equilibrium; the positive slope gives a repelling one. A planar classification also requires the transverse eigenvalue, calculated in 6.4.</p>
<h4>Step 3: follow the perturbed equation in Lemma 3.1</h4>
<p>The source considers</p>
<p><img src="equations/math-66cd9cf09e15.svg" alt="\dot v=G(v,\mu)=\mu+v^2+\psi(v,\mu),\qquad\psi=O(v^3)." /></p>
<p>Since <img src="equations/inline-6573e07b2b80.svg" alt="G_\mu(0,0)=1" align="middle" />, its equilibrium curve is locally <img src="equations/inline-dea3cb913011.svg" alt="\mu=g(v)" align="middle" />. From</p>
<p><img src="equations/math-6926a4eccc69.svg" alt="g(v)+v^2+\psi(v,g(v))=0" /></p>
<p>we obtain <img src="equations/inline-a1fd2ae7c983.svg" alt="g(0)=g&#x27;(0)=0,g&#x27;&#x27;(0)=-2" align="middle" />, so</p>
<p><img src="equations/math-ff641152c878.svg" alt="g(v)=-v^2+O(v^3)." /></p>
<p>The perturbed curve still folds in the same direction: two nearby roots for small negative parameters, a collision at zero, and no nearby roots for positive parameters.</p>
<h4>Step 4: explicitly construct the source's orbit correspondence</h4>
<p>Let the perturbed roots be <img src="equations/inline-8eceb601944f.svg" alt="v_-&lt;v_+" align="middle" />. For <img src="equations/inline-df3363db68aa.svg" alt="\mu&lt;0" align="middle" /> define</p>
<p><img src="equations/math-db9d70aebef7.svg" alt="H_\mu(u)=A(\mu)+B(\mu)u," /></p>
<p><img src="equations/math-cc7680c00e3e.svg" alt="A=\frac{v_++v_-}{2},\qquad B=\frac{v_+-v_-}{2\sqrt{-\mu}}&gt;0." /></p>
<p>Substitution verifies <img src="equations/inline-45afd8d6f17d.svg" alt="H_\mu(u_-)=v_-" align="middle" /> and <img src="equations/inline-e19d7e193f06.svg" alt="H_\mu(u_+)=v_+" align="middle" />. The positive slope preserves order. The vector fields have matching signs on the intervals separated by the roots, so the connecting orbits correspond as well. For <img src="equations/inline-8444cf39a2a9.svg" alt="\mu\ge0" align="middle" /> the source uses the identity map. Since <img src="equations/inline-333703020435.svg" alt="v_\pm=\pm\sqrt{-\mu}+O(|\mu|)" align="middle" />, <img src="equations/inline-84ed89613bbc.svg" alt="A\to0" align="middle" /> and <img src="equations/inline-ce97a84644df.svg" alt="B\to1" align="middle" />.</p>
<p>Our right-hand calculation factors the actual cubic at both critical parameters, identifies which adjacent roots collide, and retains the remaining simple root.</p>

</details>
</td>
<td width="50%" valign="top">
<p>At m=12 and m=37/3 we factor P exactly, obtaining one double root and one simple root; ordering by X identifies the low–middle and middle–high collisions. Each fold itself has two distinct equilibria; between them there are three, outside only one. Numerical roots are checked against algebraic multiplicity.</p>
<details><summary><strong>Mathematical Details: 6.2 complete matched derivation</strong></summary>
<h6>Lower fold: the low and middle branches meet</h6>
<p>At <img src="equations/inline-41cf579471bc.svg" alt="m=12" align="middle" />,</p>
<p><img src="equations/math-9049e45f2263.svg" alt="\boxed{P(X;12)=(X-1)^2\left(X-\frac83\right).}"></p>
<p>The two distinct prey coordinates are <img src="equations/inline-23a40b81cf3e.svg" alt="X=1" align="middle" /> and <img src="equations/inline-4a9c555cab95.svg" alt="X=8/3" align="middle" />, giving</p>
<p><img src="equations/math-17bbbc5214ae.svg" alt="E_{\mathrm{double}}=\left(1,\frac{28}{3}\right), \qquad E_{\mathrm{simple}}=\left(\frac83,\frac{88}{3}\right)."></p>
<p>The repeated root at <img src="equations/inline-23a40b81cf3e.svg" alt="X=1" align="middle" /> is one location shared by two branches. Algebraic multiplicity two does not mean two distinct equilibria occupy that location.</p>
<h6>Upper fold: the middle and high branches meet</h6>
<p>At <img src="equations/inline-cc3c3bc74159.svg" alt="m=37/3" align="middle" />,</p>
<p><img src="equations/math-fed4981fb106.svg" alt="\boxed{P\left(X;\frac{37}{3}\right) =(X-2)^2\left(X-\frac23\right).}"></p>
<p>The equilibria are</p>
<p><img src="equations/math-de85b8e59082.svg" alt="E_{\mathrm{double}}=(2,22), \qquad E_{\mathrm{simple}}=\left(\frac23,\frac{50}{9}\right)."></p>
<p>All these points satisfy <img src="equations/inline-627e9d24fcd0.svg" alt="s\lt X\lt k" align="middle" /> and <img src="equations/inline-101e2f8f84da.svg" alt="Y\gt 0" align="middle" />. Specifically, <img src="equations/inline-e58ef11a56e7.svg" alt="s=2/9" align="middle" /> at the lower fold and <img src="equations/inline-3dbff413b0ef.svg" alt="s=8/37" align="middle" /> at the upper fold.</p>
<h6>Check against the discriminant from Slide 05</h6>
<p>Substituting the cubic coefficients and factoring gives</p>
<p><img src="equations/math-827f9daac794.svg" alt="\boxed{\Delta_P =-\frac4{27}(m-12)(3m-37)(9m+17).}"></p>
<p>For <img src="equations/inline-79a8d9ae8061.svg" alt="m\gt 0" align="middle" />, the last factor is positive. Therefore:</p>
<p>• For <img src="equations/inline-929bdc671af8.svg" alt="m\lt 12" align="middle" /> or <img src="equations/inline-da237533ed20.svg" alt="m\gt 37/3" align="middle" />, <img src="equations/inline-b3faa042ede8.svg" alt="\Delta_P\lt 0" align="middle" /> and there is one simple real root.</p>
<p>• For <img src="equations/inline-dd29a7364bb7.svg" alt="12\lt m\lt 37/3" align="middle" />, <img src="equations/inline-64646c213cd1.svg" alt="\Delta_P\gt 0" align="middle" /> and there are three distinct real roots.</p>
<p>• At the two endpoints, <img src="equations/inline-211da77cc12e.svg" alt="\Delta_P=0" align="middle" />. The exact factorizations above identify a double root and a simple root, not a triple root.</p>
<p>Coexistence also requires <img src="equations/inline-f2feb8d88088.svg" alt="m\gt m_c=8/17" align="middle" />. For <img src="equations/inline-182f3f24988e.svg" alt="0\lt m\lt m_c" align="middle" />, the cubic still has a positive real root, but it fails the coexistence condition <img src="equations/inline-820101fd1003.svg" alt="X\lt k" align="middle" />.</p>
<h6>Direct numerical root calculation</h6>
<p>These values check the algebra; the count has already been proved by monotonicity and the discriminant.</p>
<table><tbody><tr><td><img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /></td><td>Distinct feasible prey coordinates <img src="equations/inline-4b68ab3847fe.svg" alt="X" align="middle" /></td></tr><tr><td><code>11.95</code></td><td><code>2.7128984154</code></td></tr><tr><td><code>73/6</code></td><td><code>0.7456525678,\ 1.4434943590,\ 2.4775197399</code></td></tr><tr><td><code>12.4</code></td><td><code>0.6433623360</code></td></tr></tbody></table>
<p>The predator coordinate is always <img src="equations/inline-a8e6dc99a765.svg" alt="Y=mX-8/3" align="middle" />. The vertical sample lines in Figure 6.1 use <img src="equations/inline-ce2a4d8bbd36.svg" alt="m=11.92,\ 73/6,\ 12.42" align="middle" /> to display the same one–three–one count.</p>
</details>
</td>
</tr></tbody>
</table>

### 6.3 · Calculate the direction and rate of splitting

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), §§3.2–3.3.</strong> Normal-form roots, divergent slopes, higher-order error and persistence of unrelated simple roots.</p>
<p><a href="https://doi.org/10.1007/b98848">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>Derive the square-root branches and their divergent slopes</h4>
<p><strong>Kuznetsov (1998), §§3.2–3.3, printed pp. 80–86.</strong> <a href="https://doi.org/10.1007/b98848">Book</a>. The source starts with <img src="equations/inline-41e27882d7e9.svg" alt="\dot u=\mu+u^2" align="middle" /> and establishes persistence of fold geometry under nondegenerate higher-order perturbations. We expand the branch asymptotics.</p>
<h4>Step 1: exact normal-form roots and slopes</h4>
<p><img src="equations/math-e2213c456455.svg" alt="u_\pm(\mu)=\pm\sqrt{-\mu}\quad(\mu&lt;0)," /></p>
<p><img src="equations/math-db16a19fa112.svg" alt="\frac{du_+}{d\mu}=-\frac1{2\sqrt{-\mu}},\qquad
\frac{du_-}{d\mu}=\frac1{2\sqrt{-\mu}}." /></p>
<p>Both slope magnitudes diverge as <img src="equations/inline-f727f2d1ea89.svg" alt="\mu\uparrow0" align="middle" />. These are derivatives of equilibrium positions with respect to a parameter, not time derivatives; <img src="equations/inline-51f3bbd15032.svg" alt="\dot u" align="middle" /> remains zero at an equilibrium.</p>
<h4>Step 2: retain the general Taylor coefficients</h4>
<p>Suppose</p>
<p><img src="equations/math-31d3c35901a2.svg" alt="F=F_u=0,\qquad a:=F_\mu\ne0,\qquad b:=\tfrac12F_{uu}\ne0." /></p>
<p>Then</p>
<p><img src="equations/math-8d7d19e7d5a2.svg" alt="F(u,\mu)=a\mu+bu^2+O(\mu^2+|u\mu|+|u|^3)." /></p>
<p>The leading balance is <img src="equations/inline-2936aa45875f.svg" alt="u^2\sim-a\mu/b" align="middle" />, selecting the side <img src="equations/inline-ab5912f005e9.svg" alt="-a\mu/b&gt;0" align="middle" />. For the source normal form <img src="equations/inline-543252d4f3c3.svg" alt="a=b=1" align="middle" />, this is the negative-parameter side.</p>
<h4>Step 3: justify the error order</h4>
<p>On that side write <img src="equations/inline-f05b2ca0eda8.svg" alt="\mu=\sigma\varepsilon^2" align="middle" />, with fixed <img src="equations/inline-499e9874fa32.svg" alt="\sigma=\pm1" align="middle" />, and <img src="equations/inline-256201c99411.svg" alt="u=\varepsilon v" align="middle" />. Division by <img src="equations/inline-96c7394b81ea.svg" alt="\varepsilon^2" align="middle" /> gives</p>
<p><img src="equations/math-89f7db9098e7.svg" alt="0=a\sigma+bv^2+O(\varepsilon)." /></p>
<p>At zero, the roots <img src="equations/inline-0e7c52c07c43.svg" alt="v_0^\pm=\pm\sqrt{-a\sigma/b}" align="middle" /> are nonzero, and the derivatives <img src="equations/inline-3f4b68320c75.svg" alt="2bv_0^\pm" align="middle" /> are nonzero. The implicit-function theorem gives</p>
<p><img src="equations/math-e6384acfbe44.svg" alt="v^\pm(\varepsilon)=v_0^\pm+O(\varepsilon)." /></p>
<p>Multiplying back yields</p>
<p><img src="equations/math-ecc27f5883eb.svg" alt="u_\pm(\mu)=\pm\sqrt{-a\mu/b}+O(|\mu|)." /></p>
<p>This supplies the intermediate asymptotic argument behind the source nondegeneracy conditions. The auxiliary variable <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" /> only proves the root scaling and does not rescale population-model time.</p>
<h4>Step 4: account for other simple roots</h4>
<p>Lemma 3.1 concerns the pair near the fold. If a larger equation has another root <img src="equations/inline-88f0900b3225.svg" alt="u_o" align="middle" /> with <img src="equations/inline-53674b9d0f50.svg" alt="F_u(u_o,\mu_0)\ne0" align="middle" />, the ordinary implicit-function theorem continues it smoothly. A local fold does not remove a distant third root. Our right-hand calculation evaluates the actual <img src="equations/inline-ac957fab481a.svg" alt="P_m,P_{XX}" align="middle" /> at both folds and checks the remaining simple root separately.</p>

</details>
</td>
<td width="50%" valign="top">
<p>We compute P_m=z&gt;0 and P_XX at both folds, giving u≈±√[−2P_m ν/P_XX] and determining the side of existence and separation. Implicit differentiation gives dX/dm=−P_m/P_X; P_X=0 at the fold reflects the geometric turning point, not a failure of algebra.</p>
<details><summary><strong>Mathematical Details: 6.3 complete matched derivation</strong></summary>
<p>Near a fold <img src="equations/inline-dcb6b92c4765.svg" alt="(z,m_f)" align="middle" />, write</p>
<p><img src="equations/math-6f853169c424.svg" alt="u=X-z,\qquad \nu=m-m_f."></p>
<p>Here <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" /> is the equilibrium-density displacement and <img src="equations/inline-84eb2b123d11.svg" alt="\nu" align="middle" /> is the parameter displacement. Because <img src="equations/inline-2a8559a39981.svg" alt="P=P_X=0" align="middle" />, the Taylor expansion starts with</p>
<p><img src="equations/math-bcebc2f218b3.svg" alt="P(z+u;m_f+\nu) =P_m\nu+\frac12P_{XX}u^2 +O(|u\nu|+|u|^3)."></p>
<p>For this polynomial, which is linear in <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> and cubic in <img src="equations/inline-4b68ab3847fe.svg" alt="X" align="middle" />, the expansion is exactly</p>
<p><img src="equations/math-6a04a4fd972e.svg" alt="\boxed{P(z+u;m_f+\nu) =z\nu+\nu u+\frac12P_{XX}u^2+u^3.}"></p>
<p>On the side where two nearby roots exist, the leading balance is</p>
<p><img src="equations/math-830390c8a33e.svg" alt="u^2\sim-\frac{2P_m\nu}{P_{XX}}."></p>
<p>Consequently,</p>
<p><img src="equations/math-5e69f1e95028.svg" alt="\boxed{X_\pm =z\pm\sqrt{-\frac{2P_m(m-m_f)}{P_{XX}}} +O(|m-m_f|).}"></p>
<p>The expression under the square root decides the side of existence. To justify the remainder, set <img src="equations/inline-d1f2d1f45ddd.svg" alt="\nu=\pm\varepsilon^2" align="middle" /> on the selected parameter side and <img src="equations/inline-256201c99411.svg" alt="u=\varepsilon v" align="middle" />, then divide the equilibrium equation by <img src="equations/inline-96c7394b81ea.svg" alt="\varepsilon^2" align="middle" />. At <img src="equations/inline-811586be156f.svg" alt="\varepsilon=0" align="middle" />, the quadratic equation for <img src="equations/inline-4c94485e0c21.svg" alt="v" align="middle" /> has two nonzero simple roots. The implicit function theorem continues each as <img src="equations/inline-dc0acbed7ce4.svg" alt="v(\varepsilon)" align="middle" />, giving the stated error order.</p>
<h6>Lower fold</h6>
<p>At <img src="equations/inline-cce22bf18ddb.svg" alt="(m_f,z)=(12,1)" align="middle" />,</p>
<p><img src="equations/math-0d21d49d41d2.svg" alt="P_m=1,\qquad P_{XX}=-\frac{10}{3}."></p>
<p>The pair exists on the <img src="equations/inline-da8d392a9c91.svg" alt="m\gt 12" align="middle" /> side:</p>
<p><img src="equations/math-fe6d1e3b65bc.svg" alt="\boxed{X_\pm=1\pm\sqrt{\frac35(m-12)}+O(m-12).}"></p>
<p>This explains why increasing <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> creates the low and middle branches at the first contact.</p>
<h6>Upper fold</h6>
<p>At <img src="equations/inline-9a4a42a88676.svg" alt="(m_f,z)=(37/3,2)" align="middle" />,</p>
<p><img src="equations/math-8fd7258b1462.svg" alt="P_m=2,\qquad P_{XX}=\frac83."></p>
<p>The pair exists on the <img src="equations/inline-608b384b18c6.svg" alt="m\lt 37/3" align="middle" /> side:</p>
<p><img src="equations/math-010cf9bc6adb.svg" alt="\boxed{X_\pm=2\pm \sqrt{\frac32\left(\frac{37}{3}-m\right)} +O\left(\frac{37}{3}-m\right).}"></p>
<p>As <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> increases, the middle and high branches collide and this pair of real roots disappears.</p>
<h6>Why does the remaining simple root persist?</h6>
<p>Let <img src="equations/inline-9883bc44c473.svg" alt="X_o" align="middle" /> be the other root at contact. The factorization gives</p>
<p><img src="equations/math-43ef73dddb7d.svg" alt="P(X;m_f)=(X-z)^2(X-X_o), \qquad P_X(X_o;m_f)=(X_o-z)^2&gt;0."></p>
<p>The implicit function theorem therefore continues this simple root smoothly through the parameter value, with feasibility preserved. An ordinary fold changes the number of distinct equilibria locally by <strong>two</strong>.</p>
</details>
</td>
</tr></tbody>
</table>

### 6.4 · From algebraic contact to an ordinary planar fold

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), §3.3, Example 5.1, §5.4.2.</strong> Actual coordinate shift, parameter change, center projection and quadratic coefficient.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>How does the source reduce a general system to a fold?</h4>
<p><strong>Kuznetsov (1998), §3.3, Theorems 3.1–3.2, printed pp. 83–86; §5.2 Example 5.1, pp. 159–160; §5.4.2, Eqs. (5.41)–(5.48), pp. 172–174.</strong> <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf">Text</a>. These are the actual coordinate and projection calculations in the book.</p>
<h4>Step 1: expand the general scalar equation</h4>
<p><img src="equations/math-2da9e57fb93a.svg" alt="\dot x=f(x,\alpha)=f_0(\alpha)+f_1(\alpha)x+f_2(\alpha)x^2+O(x^3)," /></p>
<p>with <img src="equations/inline-cd5ec44e1872.svg" alt="f_0(0)=f_1(0)=0" align="middle" />. The two source assumptions are</p>
<p><img src="equations/math-c89510bb9ac1.svg" alt="f_2(0)=\tfrac12f_{xx}(0,0)\ne0,\qquad f_0&#x27;(0)=f_\alpha(0,0)\ne0." /></p>
<p>The first retains a genuine quadratic term; the second makes the parameter change the equilibrium condition to first order.</p>
<h4>Step 2: remove the linear state term</h4>
<p>Set <img src="equations/inline-ac8d870d7717.svg" alt="\xi=x+\delta(\alpha)" align="middle" />. For a fixed parameter, substitution gives</p>
<p><img src="equations/math-5b9c5886a7d5.svg" alt="\begin{aligned}
\dot\xi={}&amp;[f_0-f_1\delta+f_2\delta^2+O(\delta^3)]\\
&amp;+[f_1-2f_2\delta+O(\delta^2)]\xi
+[f_2+O(\delta)]\xi^2+O(\xi^3).
\end{aligned}" /></p>
<p>The derivative of the linear coefficient with respect to <img src="equations/inline-d203ba01eef4.svg" alt="\delta" align="middle" /> is <img src="equations/inline-9306ccc6559b.svg" alt="-2f_2(0)\ne0" align="middle" />. The implicit-function theorem therefore supplies the required shift, with</p>
<p><img src="equations/math-02b242a35aca.svg" alt="\delta(\alpha)=\frac{f_1&#x27;(0)}{2f_2(0)}\alpha+O(\alpha^2)." /></p>
<h4>Step 3: use the constant term as a new parameter</h4>
<p>The shifted constant term is <img src="equations/inline-bed8302cf826.svg" alt="\mu=f_0&#x27;(0)\alpha+O(\alpha^2)" align="middle" />. Since its derivative is nonzero, it is a valid local parameter coordinate:</p>
<p><img src="equations/math-05a28e5f0e8f.svg" alt="\dot\xi=\mu+a(\mu)\xi^2+O(\xi^3),\qquad a(0)=f_2(0)\ne0." /></p>
<p>The book then uses <img src="equations/inline-132cfdfc04c9.svg" alt="\eta=|a(\mu)|\xi" align="middle" /> and <img src="equations/inline-6e88eeb4a8a2.svg" alt="\beta=|a(\mu)|\mu" align="middle" /> to obtain</p>
<p><img src="equations/math-119dcce994f4.svg" alt="\dot\eta=\beta+\operatorname{sgn}(a(0))\eta^2+O(\eta^3)." /></p>
<p>This is the book's normal-form coordinate normalization. Our right-hand calculation retains original parameter and time coefficients; it does not nondimensionalize the population model.</p>
<h4>Step 4: recover planar dynamics from the scalar equation</h4>
<p>Example 5.1 assumes one zero eigenvalue and one nonzero transverse eigenvalue. For a negative transverse eigenvalue the source local model is</p>
<p><img src="equations/math-cd1dc60b642f.svg" alt="\dot u=\alpha+\sigma u^2,\qquad\dot v=-v,\qquad\sigma=\pm1." /></p>
<p>For <img src="equations/inline-8d9d5dc45cd3.svg" alt="\sigma=1,\alpha&lt;0" align="middle" />, the two equilibrium Jacobians are</p>
<p><img src="equations/math-c7a0e16fd8e9.svg" alt="J_\pm=\operatorname{diag}(\pm2\sqrt{-\alpha},-1)." /></p>
<p>The negative branch is an attracting node and the positive branch a saddle. With transverse equation <img src="equations/inline-f9faba6a0034.svg" alt="\dot v=+v" align="middle" />, the negative branch is a saddle and the positive branch a repelling node. The transverse eigenvalue is therefore essential for interpreting the colliding pair.</p>
<h4>Step 5: calculate the center quadratic coefficient</h4>
<p>In §5.4.2, <img src="equations/inline-559aead08264.svg" alt="A" align="middle" /> has one simple zero eigenvalue and all remaining eigenvalues have nonzero real parts. The book takes <img src="equations/inline-aec9752fe44a.svg" alt="Aq=0,A^Tp=0,p^Tq=1" align="middle" /> and decomposes <img src="equations/inline-be55674673bd.svg" alt="x=uq+y" align="middle" /> with <img src="equations/inline-14703f162af9.svg" alt="p^Ty=0" align="middle" />. Write the nonlinear part as</p>
<p><img src="equations/math-973aafc42eef.svg" alt="N(x)=\tfrac12B(x,x)+\tfrac16C(x,x,x)+O(\|x\|^4)." /></p>
<p>Projection onto <img src="equations/inline-148de9c5a7a4.svg" alt="p" align="middle" /> gives</p>
<p><img src="equations/math-c8ed0a69dcac.svg" alt="\dot u=\tfrac12\sigma u^2+u b^Ty+\tfrac16\delta u^3+\cdots,
\quad\sigma=p^TB(q,q),\quad\delta=p^TC(q,q,q)." /></p>
<p>Here <img src="equations/inline-5be2f1abbd8e.svg" alt="b^Ty=p^TB(q,y)" align="middle" />. The <img src="equations/inline-9c3245dfb4ac.svg" alt="\sigma" align="middle" /> in this step is the unnormalized quadratic projection coefficient, distinct from the normalized sign <img src="equations/inline-ffb2fb9e9cda.svg" alt="\pm1" align="middle" /> in Step 4.</p>
<p>The transverse equation is <img src="equations/inline-e7d51a1f7df8.svg" alt="\dot y=Ay+\tfrac12a u^2+\cdots" align="middle" />, with <img src="equations/inline-28b5d1bb3f3c.svg" alt="a=B(q,q)-\sigma q" align="middle" />. Set <img src="equations/inline-a24884af3c6e.svg" alt="y=\tfrac12w_2u^2+O(u^3)" align="middle" /> and compare quadratic terms:</p>
<p><img src="equations/math-cf921c9efcdb.svg" alt="Aw_2+a=0,\qquad p^Tw_2=0." /></p>
<p>Although <img src="equations/inline-559aead08264.svg" alt="A" align="middle" /> is singular on the full space, it is invertible on the transverse subspace <img src="equations/inline-14703f162af9.svg" alt="p^Ty=0" align="middle" />. This determines <img src="equations/inline-3106fac3e3c8.svg" alt="w_2" align="middle" />. The leading center quadratic coefficient already equals <img src="equations/inline-7445a20c0de4.svg" alt="\sigma/2" align="middle" />, so full higher-order reduction is unnecessary when <img src="equations/inline-ff9b26976c26.svg" alt="\sigma\ne0" align="middle" />. When it vanishes, the book continues to cubic terms.</p>
<p>Our right column applies the same invariance principle in coordinates <img src="equations/inline-28c8edcc2add.svg" alt="w=F(x,y)" align="middle" />, calculates the original-time parameter and quadratic coefficients, and checks that the transverse trace is positive at both actual folds.</p>

</details>
</td>
<td width="50%" valign="top">
<p>We verify P_XX≠0, P_m=X&gt;0 and T≠0, then use w=F(x,y) as a local coordinate to calculate the quadratic centre-direction term in original time. For these two folds, the centre-manifold coefficient and transverse eigenvalue yield collision of a saddle with a repelling node; a generic fold must not automatically be called sink–saddle.</p>
<details><summary><strong>Mathematical Details: 6.4 complete matched derivation</strong></summary>
<h6>Why is a double-root test not sufficient on its own?</h6>
<p>The equations <img src="equations/inline-2a8559a39981.svg" alt="P=P_X=0" align="middle" /> locate an algebraic contact. To classify it as an ordinary saddle-node, or fold, of the original two-dimensional system, also check</p>
<p><img src="equations/math-c6a598c9870b.svg" alt="\boxed{P_{XX}\ne0,\qquad P_m\ne0,\qquad T\ne0.}"></p>
<p>The first condition excludes a triple root, the second ensures that changing <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> crosses the contact, and the third ensures that the eigenvalue other than zero is nonzero.</p>
<p>At a coexistence equilibrium, Slide 07 derives</p>
<p><img src="equations/math-b32577316519.svg" alt="T=Xf'(X)-d(1-s/X), \qquad D=d(1-s/X)P_X."></p>
<p>Thus a repeated root has <img src="equations/inline-e7e45e952d4a.svg" alt="D=0" align="middle" /> and eigenvalues <code>0,T</code>. For our two contacts:</p>
<table><tbody><tr><td>Quantity</td><td><img src="equations/inline-cce22bf18ddb.svg" alt="(m_f,z)=(12,1)" align="middle" /></td><td><img src="equations/inline-9a4a42a88676.svg" alt="(m_f,z)=(37/3,2)" align="middle" /></td></tr><tr><td><img src="equations/inline-49f3b852810c.svg" alt="P_m" align="middle" /></td><td><code>1</code></td><td><code>2</code></td></tr><tr><td><img src="equations/inline-b0b430f3e543.svg" alt="P_{XX}" align="middle" /></td><td><code>-10/3</code></td><td><code>8/3</code></td></tr><tr><td><img src="equations/inline-e632b7095b0b.svg" alt="T" align="middle" /></td><td><code>17/9</code></td><td><code>49/111</code></td></tr></tbody></table>
<p>All three quantities are nonzero at each contact. Both are therefore ordinary folds.</p>
<h6>Choose local coordinates for the original system</h6>
<p>Set <img src="equations/inline-b33d88647dad.svg" alt="u=x-z" align="middle" />, <img src="equations/inline-62ad3a80aff4.svg" alt="w=F(x,y;m)" align="middle" /> and <img src="equations/inline-87f4f977b81f.svg" alt="\nu=m-m_f" align="middle" />. Since</p>
<p><img src="equations/math-08f6dc4b6c90.svg" alt="F_y=-\frac{m\beta x}{(\beta+y)^2}&lt;0"></p>
<p>at coexistence, <code>(u,w)</code> is a valid local coordinate system. In the original time,</p>
<p><img src="equations/math-f9783f5b4dce.svg" alt="\dot u=w,\qquad \dot w=F_xF+F_yG=\Phi(u,w;\nu)."></p>
<p>On <img src="equations/inline-adfbe2a303f9.svg" alt="w=0" align="middle" />, we have <img src="equations/inline-88cdc318ca26.svg" alt="y=Y_F(x)=\beta f(x)/(m-f(x))" align="middle" />. Substitution into <img src="equations/inline-333e0a1e2781.svg" alt="G" align="middle" /> gives</p>
<p><img src="equations/math-0c95d9582c0d.svg" alt="G(x,Y_F)=\frac{eY_F}{\beta}P(x;m)."></p>
<p>Hence</p>
<p><img src="equations/math-2aae4e4a59bc.svg" alt="\Phi(u,0;\nu)=-q(x;m)P(x;m), \qquad q(x;m)=\frac{emxY_F(x)}{(\beta+Y_F(x))^2}&gt;0."></p>
<p>At contact, put <img src="equations/inline-8c38c32110e3.svg" alt="\theta=1-s/z\gt 0" align="middle" />. Then <img src="equations/inline-d86ddfa9b202.svg" alt="q(z;m_f)=d\theta" align="middle" />. A smooth change of state coordinates preserves the trace of the linearisation at equilibrium, so <img src="equations/inline-7bb9f33ec873.svg" alt="\Phi_w=T" align="middle" />. The local expansion is</p>
<p><img src="equations/math-36e09304594a.svg" alt="\dot w=-d\theta\left(P_m\nu+\frac12P_{XX}u^2\right) +Tw+\text{higher-order terms}."></p>
<h6>Retain the leading terms on the centre manifold</h6>
<p>Adjoin <img src="equations/inline-c896cf9ba396.svg" alt="\dot\nu=0" align="middle" /> and write the local centre manifold as <img src="equations/inline-9a80eaa2f881.svg" alt="w=h(u,\nu)" align="middle" />. Invariance requires</p>
<p><img src="equations/math-fe3e7e6ff7da.svg" alt="h_u h=\Phi(u,h;\nu)."></p>
<p>Match the standalone <img src="equations/inline-84eb2b123d11.svg" alt="\nu" align="middle" /> term and the <img src="equations/inline-c3517972a563.svg" alt="u^2" align="middle" /> term. The left-hand side has no contribution at either of these orders, so</p>
<p><img src="equations/math-0567f6e999f5.svg" alt="Th=d\theta\left(P_m\nu+\frac12P_{XX}u^2\right) +\text{higher-order terms}."></p>
<p>We obtain the report's normal form in the <strong>original time</strong>:</p>
<p><img src="equations/math-78682e068065.svg" alt="\boxed{\dot u=\frac{d(1-s/z)}{T} \left(P_m\nu+\frac12P_{XX}u^2\right) +O(\nu^2+|u\nu|+|u|^3).}"></p>
<p>This formula requires <img src="equations/inline-35722fd8ef50.svg" alt="T\ne0" align="middle" />. The case <img src="equations/inline-e30c674dbe7d.svg" alt="T=0" align="middle" /> needs a separate degenerate analysis, as discussed in Slide 08.</p>
<p>For our examples it becomes</p>
<p><img src="equations/math-7c006c39d2b6.svg" alt="\begin{aligned} (m_f,z)&amp;=(12,1),\\ \dot u&amp;=\frac7{17}\nu-\frac{35}{51}u^2 +O(\nu^2+|u\nu|+|u|^3), \end{aligned}"></p>
<p><img src="equations/math-a5a61feb42b8.svg" alt="\begin{aligned} (m_f,z)&amp;=\left(\frac{37}{3},2\right),\\ \dot u&amp;=\frac{198}{49}\nu+\frac{132}{49}u^2 +O(\nu^2+|u\nu|+|u|^3). \end{aligned}"></p>
<p>Each equation has a nonzero parameter term and a nonzero quadratic term, describing the appearance or disappearance of an equilibrium pair.</p>
<h6>Are the colliding equilibria stable in this example?</h6>
<p>Both contacts have <img src="equations/inline-19730db3e4cb.svg" alt="T\gt 0" align="middle" />, so each already has a positive eigenvalue and is unstable. The nearby pair consists of a <strong>saddle and a repelling node</strong>. We therefore do not colour all outer branches as stable; away from contact, the trace must be checked separately.</p>
<p>In the general case <img src="equations/inline-48e595890bca.svg" alt="T\lt 0" align="middle" />, the nearby nonsaddle is an attracting node. The contact itself is still unstable because its quadratic centre term repels on one side.</p>
</details>
</td>
</tr></tbody>
</table>

### 6.5 · Reproduce the figure and separate adjacent questions

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998), Figures 3.2–3.3 and 5.8–5.9.</strong> Reconstruct the field, branch and planar spectra from source equations.</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>Which calculation produces each source figure?</h4>
<p><strong>Kuznetsov (1998), Figures 3.2–3.3 and 5.8–5.9.</strong> <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf">Text</a>. These show different objects: a scalar vector field, a parameter–equilibrium curve, and planar phase portraits.</p>
<h4>Step 1: plot the vector field at fixed parameter</h4>
<p>For <img src="equations/inline-99c4feec4a21.svg" alt="F(u,\mu)=\mu+u^2" align="middle" />, examples are</p>
<p><img src="equations/math-ae19c484e46b.svg" alt="\mu=-1:\ F=u^2-1;\qquad\mu=0:\ F=u^2;\qquad\mu=1:\ F=u^2+1." /></p>
<p>The horizontal axis is state <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" /> and the vertical axis is velocity <img src="equations/inline-f67ab10ad4e4.svg" alt="F" align="middle" />. Intersections with the horizontal axis are equilibria. At <img src="equations/inline-e380572303dc.svg" alt="\mu=-1" align="middle" /> the roots <img src="equations/inline-8a918b5bada6.svg" alt="-1,1" align="middle" /> have slopes <img src="equations/inline-a37aacb6740f.svg" alt="-2,2" align="middle" />.</p>
<h4>Step 2: plot parameter against equilibrium state</h4>
<p>Sample <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" />, calculate <img src="equations/inline-f90e19091824.svg" alt="\mu=-u^2" align="middle" />, and plot <img src="equations/inline-65d438e47e37.svg" alt="(\mu,u)" align="middle" />. Branch stability is marked by the derivative <img src="equations/inline-8c702347646d.svg" alt="2u" align="middle" />:</p>
<p><img src="equations/math-5aeaf16f153e.svg" alt="u&lt;0\Rightarrow F_u&lt;0\quad\text{attracting branch},\qquad
u&gt;0\Rightarrow F_u&gt;0\quad\text{repelling branch}." /></p>
<p>The vertical axis now represents equilibrium position, not velocity or a time trace. A vertical parameter slice counts the equilibria at that parameter.</p>
<h4>Step 3: add transverse dynamics for the planar portrait</h4>
<p>For the source equation <img src="equations/inline-882b77d3a881.svg" alt="\dot v=-v" align="middle" />, <img src="equations/inline-50b0df7e37d8.svg" alt="v(t)=v_0e^{-t}" align="middle" /> contracts toward the center direction. At <img src="equations/inline-e380572303dc.svg" alt="\mu=-1" align="middle" />, the spectra at <img src="equations/inline-30d8d0bd4713.svg" alt="(-1,0),(1,0)" align="middle" /> are <img src="equations/inline-ac7dc49cad28.svg" alt="(-2,-1)" align="middle" /> and <img src="equations/inline-6d4cdd1bf35e.svg" alt="(2,-1)" align="middle" />, giving an attracting node and a saddle.</p>
<p>If the transverse equation is <img src="equations/inline-f9faba6a0034.svg" alt="\dot v=+v" align="middle" />, the spectra become <img src="equations/inline-b385a33e6841.svg" alt="(-2,1)" align="middle" /> and <img src="equations/inline-46f4187705d9.svg" alt="(2,1)" align="middle" />, giving a saddle and a repelling node. Our two folds have this latter transverse sign. Their line styles must therefore come from the actual <img src="equations/inline-f894108826c6.svg" alt="T,D" align="middle" />, rather than being copied from a source figure.</p>
<h4>Step 4: identify the next mathematical calculation</h4>
<p>A fold analysis determines local creation or loss of a pair of equilibria. Stability farther along a branch requires new eigenvalue calculations; global destination requires basin analysis. Our explicit polynomial, parameter values and plotting code make the inputs and conclusions of these different figures checkable.</p>

</details>
</td>
<td width="50%" valign="top">
<p>We plot the entire curve from the same m=μ(X) formula. A vertical slice fixes m and its intersection count equals the number of feasible equilibria; source code and parameters accompany the page. P6 establishes 1→3→1 from equilibrium counts; P7 independently classifies stability using T and D.</p>
<details><summary><strong>Mathematical Details: 6.5 complete matched derivation</strong></summary>
<p><strong>What distinguishes Slides 05 and 06?</strong></p>
<p>Slide 05 fixes the parameters and counts feasible roots. Slide 06 varies <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> continuously and explains why the count changes. The discriminant vanishes at each fold, and the root contacts connect the algebraic cases into an equilibrium-branch diagram.</p>
<p><strong>How does a fold differ from the transcritical bifurcation in Slide 04?</strong></p>
<p>Here a fold has two feasible equilibria on one side of a parameter value and neither of that pair on the other side. In Slide 04, the prey-only branch persists; another branch crosses it and exchanges local stability. Feasibility then also depends on the sign of predator density.</p>
<p><strong>Does a double root mean two equilibria?</strong></p>
<p>No. A double root has algebraic multiplicity two but occupies one location. The additional simple root makes two distinct coexistence equilibria at either fold in this example.</p>
<p><strong>If only one equilibrium remains, must trajectories converge to it?</strong></p>
<p>Existence and uniqueness are algebraic statements. Attraction is a dynamical statement and needs the stability analysis in Slide 07. Global convergence needs further conditions.</p>
<p><strong>How can Figure 6.1 be reproduced?</strong></p>
<p>Each SVG has a Python source file with the same stem. The scripts require NumPy and Matplotlib; the Chinese version additionally needs a CJK font such as Noto Sans CJK. The branch is computed directly from <img src="equations/inline-60876ed14289.svg" alt="m=\mu(X)" align="middle" />, and its residual in the original equilibrium polynomial is checked.</p>
<p>• <a href="figures/fold-branches.py">English figure script</a></p>
<p>• <a href="figures/fold-branches-zh.py">Chinese plotting script</a></p>
<p>From this page's directory, run:</p>
<pre><code>
python3 figures/fold-branches.py
python3 figures/fold-branches-zh.py
</code></pre>
<p>Each script writes its SVG beside itself. Text glyphs are stored as SVG paths so missing browser fonts do not change the label spacing.</p>
<h5>Report References</h5>
<p>This page follows <a href="../references/report-v9/Report_Group2_v9.pdf">**Report_Group2_v9.pdf**</a>, with substitutions and intermediate calculations expanded here:</p>
<p>• <strong>Theorem 3.3(iv)</strong>: ordinary saddle-node bifurcations; conditions <strong>(3.15)</strong> and the square-root formula <strong>(3.16)</strong>.</p>
<p>• <strong>Proof of Theorem 3.3(iv), equation (3.30)</strong>: the local centre-manifold equation in original time.</p>
<p>• <strong>§4.2.1, “The lower and upper saddle-node folds”, Figure 5</strong>: the parameter family and the two contacts used here.</p>
<p><a href="../Detailed%20Explanation%20for%20Slide%2005/README_EN.md">← Slide 05: Coexistence Equilibria</a> · <a href="../Detailed%20Explanation%20for%20Slide%2007/README_EN.md">Slide 07: Local Stability →</a></p>
<p><strong>Equation source:</strong> <a href="equations/source.json">complete LaTeX</a> · <a href="../scripts/render_equations.mjs">SVG renderer</a>. The vector formulas remain readable inside expanded notes.</p>
<p><strong>Report source:</strong> <a href="../references/report-v9/Report_Group2_v9.tex">Report_Group2_v9.tex</a> · <a href="../references/README.md">Source materials and reproduction</a></p>
</details>
</td>
</tr></tbody>
</table>



---

[Contents](../README_EN.md) · [Original report and source](../references/report-v9/README.md) · [Equation LaTeX](equations/source.json) · [Paired content source](literature.json)
