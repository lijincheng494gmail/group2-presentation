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

**Read each row horizontally:** the cited mathematical operation on the left is immediately applied to our original-dimensional model on the right. Open the corresponding right cell for the preserved full derivation; generic theory is distinguished from the model-specific proof.

### 6.1 · Find branches in the original parameter family

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>In the fold workflow, continue the full equilibrium equation P(X;m)=0; when m is solved as a function of X, folds are turning points.</p></td><td><strong>1. Substitution / result</strong><p>Solve our equilibrium relation as m=μ(X); differentiate and factor μ'(X). The only feasible stationary points are X=1 and X=2.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>Substitute turning states into the parameter branch and use monotone segments to count the equilibria on either side.</p></td><td><strong>2. Substitution / result</strong><p>This gives m₁=12 and m₂=37/3; vertical parameter slices have 1, 3, and 1 distinct coexistence equilibria in the successive ranges.</p><details><summary><strong>Mathematical Details: 6.1 complete matched derivation</strong></summary>
<h6>Start from the original equilibrium equations</h6>
<p>The original system is</p>
<p><img src="equations/math-33ec4437b724.svg" alt="\dot x=F(x,y)=xf(x)-\frac{mxy}{\beta+y}," /></p>
<p><img src="equations/math-233545f539b1.svg" alt="\dot y=G(x,y) =y\left(\frac{emx}{\beta+y}-d\right), \qquad f(x)=r(1-x/k)(1+\alpha x)." /></p>
<p>We retain the original density, parameter and time variables. For a coexistence equilibrium <code>(X,Y)</code>, the predator nullcline gives</p>
<p><img src="equations/math-93819f06e2d4.svg" alt="Y=\frac{em}{d}X-\beta." /></p>
<p>Substitution into the prey equation yields</p>
<p><img src="equations/math-d6955a69177b.svg" alt="P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0." /></p>
<p>For the chosen parameters,</p>
<p><img src="equations/math-acc82b2ae370.svg" alt="f(X)=\left(\frac{17}{3}-X\right)(1+X) =\frac{17}{3}+\frac{14}{3}X-X^2." /></p>
<p>Hence</p>
<p><img src="equations/math-c5df965f13ad.svg" alt="P(X;m)=X^3-\frac{14}{3}X^2 +\left(m-\frac{17}{3}\right)X-\frac83, \qquad Y=mX-\frac83." /></p>
<h6>Express the parameter as a function of equilibrium density</h6>
<p>Dividing <code>P=0</code> by <code>X\gt 0</code> gives</p>
<p><img src="equations/math-01f0b6e0e6fb.svg" alt="\boxed{m=\mu(X) =\frac{17}{3}+\frac{14}{3}X-X^2+\frac{8}{3X}.}" /></p>
<p>We can therefore plot the branch exactly as <code>(\mu(X),X)</code>. This representation includes the vertical tangent at a fold without forcing <code>X</code> to be a single-valued function of <code>m</code>.</p>
<p>Along the branch,</p>
<p><img src="equations/math-a16671550070.svg" alt="Y=\mu(X)X-\frac83=Xf(X)." /></p>
<p>Thus <code>0\lt X\lt k=17/3</code> gives <code>Y\gt 0</code>, so this entire branch segment is feasible. Its invasion endpoint is</p>
<p><img src="equations/math-beae9683108c.svg" alt="\mu(k)=\frac{8}{3k}=\frac8{17}=m_c." /></p>
<h6>Solve the fold conditions</h6>
<p>Differentiate the identity <code>P(X;\mu(X))=0</code>:</p>
<p><img src="equations/math-2a7c75b1541f.svg" alt="P_X+P_m\mu'(X)=0." /></p>
<p>Since <code>P_m=X\gt 0</code>, the condition <code>P_X=0</code> is equivalent to <code>\mu'(X)=0</code>. Note that <code>s=8/(3m)</code> changes with <code>m</code>; differentiating <code>P=mX-8/3-Xf(X)</code> makes clear that <code>P_m=X</code>, not <code>X-s</code>.</p>
<p>Now</p>
<p><img src="equations/math-c814f7a2f041.svg" alt="\begin{aligned} \mu'(X) &amp;=\frac{14}{3}-2X-\frac{8}{3X^2}\\ &amp;=-\frac{2(X-1)(X-2)(3X+2)}{3X^2}. \end{aligned}" /></p>
<p>The algebraic solution <code>X=-2/3</code> is infeasible. The only positive solutions are</p>
<p><img src="equations/math-9f47b59669ba.svg" alt="z_1=1,\qquad z_2=2." /></p>
<p>Substitution gives</p>
<p><img src="equations/math-bb9ebf00c5e3.svg" alt="\mu(1)=12,\qquad \mu(2)=\frac{37}{3}." /></p>
<p>Also,</p>
<p><img src="equations/math-f656bb1da683.svg" alt="\mu''(X)=-2+\frac{16}{3X^3}, \qquad \mu''(1)=\frac{10}{3}&gt;0, \quad \mu''(2)=-\frac43&lt;0." /></p>
<p>Thus <code>X=1</code> is a strict local minimum of <code>\mu</code>, and <code>X=2</code> is a strict local maximum. With coordinates ordered as <code>(m,X)</code>, these become the two turning points in Figure 6.1.</p>
<h6>Monotonicity gives the complete count</h6>
<p>• On <code>0\lt X\lt 1</code>, <code>\mu'\lt 0</code>: the parameter decreases from <code>+\infty</code> to <code>12</code>.</p>
<p>• On <code>1\lt X\lt 2</code>, <code>\mu'\gt 0</code>: the parameter increases from <code>12</code> to <code>37/3</code>.</p>
<p>• On <code>2\lt X\lt 17/3</code>, <code>\mu'\lt 0</code>: the parameter decreases from <code>37/3</code> to <code>8/17</code>.</p>
<p>Each interval is strictly monotone, so a fixed value of <code>m</code> gives at most one solution in each. This proves all five counts in the main table and excludes additional feasible roots. On the <code>(m,X)</code> diagram, fixing <code>m</code> is exactly the vertical-line intersection test.</p>
</details></td></tr>
</tbody>
</table>

### 6.2 · Identify the colliding roots

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>At a fold two simple roots merge. Factor the critical equilibrium polynomial (or use repeated-root tests) and identify the third branch that persists.</p></td><td><strong>1. Substitution / result</strong><p>At m=12 and m=37/3 we factor P exactly, obtaining one double root and one simple root; ordering by X identifies the low–middle and middle–high collisions.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>Away from criticality, recount all feasible roots; a double root at the fold is one distinct equilibrium, not two.</p></td><td><strong>2. Substitution / result</strong><p>Each fold itself has two distinct equilibria; between them there are three, outside only one. Numerical roots are checked against algebraic multiplicity.</p><details><summary><strong>Mathematical Details: 6.2 complete matched derivation</strong></summary>
<h6>Lower fold: the low and middle branches meet</h6>
<p>At <code>m=12</code>,</p>
<p><img src="equations/math-9049e45f2263.svg" alt="\boxed{P(X;12)=(X-1)^2\left(X-\frac83\right).}" /></p>
<p>The two distinct prey coordinates are <code>X=1</code> and <code>X=8/3</code>, giving</p>
<p><img src="equations/math-17bbbc5214ae.svg" alt="E_{\mathrm{double}}=\left(1,\frac{28}{3}\right), \qquad E_{\mathrm{simple}}=\left(\frac83,\frac{88}{3}\right)." /></p>
<p>The repeated root at <code>X=1</code> is one location shared by two branches. Algebraic multiplicity two does not mean two distinct equilibria occupy that location.</p>
<h6>Upper fold: the middle and high branches meet</h6>
<p>At <code>m=37/3</code>,</p>
<p><img src="equations/math-fed4981fb106.svg" alt="\boxed{P\left(X;\frac{37}{3}\right) =(X-2)^2\left(X-\frac23\right).}" /></p>
<p>The equilibria are</p>
<p><img src="equations/math-de85b8e59082.svg" alt="E_{\mathrm{double}}=(2,22), \qquad E_{\mathrm{simple}}=\left(\frac23,\frac{50}{9}\right)." /></p>
<p>All these points satisfy <code>s\lt X\lt k</code> and <code>Y\gt 0</code>. Specifically, <code>s=2/9</code> at the lower fold and <code>s=8/37</code> at the upper fold.</p>
<h6>Check against the discriminant from Slide 05</h6>
<p>Substituting the cubic coefficients and factoring gives</p>
<p><img src="equations/math-827f9daac794.svg" alt="\boxed{\Delta_P =-\frac4{27}(m-12)(3m-37)(9m+17).}" /></p>
<p>For <code>m\gt 0</code>, the last factor is positive. Therefore:</p>
<p>• For <code>m\lt 12</code> or <code>m\gt 37/3</code>, <code>\Delta_P\lt 0</code> and there is one simple real root.</p>
<p>• For <code>12\lt m\lt 37/3</code>, <code>\Delta_P\gt 0</code> and there are three distinct real roots.</p>
<p>• At the two endpoints, <code>\Delta_P=0</code>. The exact factorizations above identify a double root and a simple root, not a triple root.</p>
<p>Coexistence also requires <code>m\gt m_c=8/17</code>. For <code>0\lt m\lt m_c</code>, the cubic still has a positive real root, but it fails the coexistence condition <code>X\lt k</code>.</p>
<h6>Direct numerical root calculation</h6>
<p>These values check the algebra; the count has already been proved by monotonicity and the discriminant.</p>
<table><tbody><tr><td><code>m</code></td><td>Distinct feasible prey coordinates <code>X</code></td></tr><tr><td><code>11.95</code></td><td><code>2.7128984154</code></td></tr><tr><td><code>73/6</code></td><td><code>0.7456525678,\ 1.4434943590,\ 2.4775197399</code></td></tr><tr><td><code>12.4</code></td><td><code>0.6433623360</code></td></tr></tbody></table>
<p>The predator coordinate is always <code>Y=mX-8/3</code>. The vertical sample lines in Figure 6.1 use <code>m=11.92,\ 73/6,\ 12.42</code> to display the same one–three–one count.</p>
</details></td></tr>
</tbody>
</table>

### 6.3 · Calculate the direction and rate of splitting

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>The local square-root fold law comes from Taylor expanding P(z+u,m_f+ν): since P=P_X=0, the leading terms are P_m ν+(P_XX/2)u².</p></td><td><strong>1. Substitution / result</strong><p>We compute P_m=z&gt;0 and P_XX at both folds, giving u≈±√[−2P_m ν/P_XX] and determining the side of existence and separation.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>The square-root law explains why X cannot remain a smooth single-valued graph with finite slope through the fold.</p></td><td><strong>2. Substitution / result</strong><p>Implicit differentiation gives dX/dm=−P_m/P_X; P_X=0 at the fold reflects the geometric turning point, not a failure of algebra.</p><details><summary><strong>Mathematical Details: 6.3 complete matched derivation</strong></summary>
<p>Near a fold <code>(z,m_f)</code>, write</p>
<p><img src="equations/math-6f853169c424.svg" alt="u=X-z,\qquad \nu=m-m_f." /></p>
<p>Here <code>u</code> is the equilibrium-density displacement and <code>\nu</code> is the parameter displacement. Because <code>P=P_X=0</code>, the Taylor expansion starts with</p>
<p><img src="equations/math-bcebc2f218b3.svg" alt="P(z+u;m_f+\nu) =P_m\nu+\frac12P_{XX}u^2 +O(|u\nu|+|u|^3)." /></p>
<p>For this polynomial, which is linear in <code>m</code> and cubic in <code>X</code>, the expansion is exactly</p>
<p><img src="equations/math-6a04a4fd972e.svg" alt="\boxed{P(z+u;m_f+\nu) =z\nu+\nu u+\frac12P_{XX}u^2+u^3.}" /></p>
<p>On the side where two nearby roots exist, the leading balance is</p>
<p><img src="equations/math-830390c8a33e.svg" alt="u^2\sim-\frac{2P_m\nu}{P_{XX}}." /></p>
<p>Consequently,</p>
<p><img src="equations/math-5e69f1e95028.svg" alt="\boxed{X_\pm =z\pm\sqrt{-\frac{2P_m(m-m_f)}{P_{XX}}} +O(|m-m_f|).}" /></p>
<p>The expression under the square root decides the side of existence. To justify the remainder, set <code>\nu=\pm\varepsilon^2</code> on the selected parameter side and <code>u=\varepsilon v</code>, then divide the equilibrium equation by <code>\varepsilon^2</code>. At <code>\varepsilon=0</code>, the quadratic equation for <code>v</code> has two nonzero simple roots. The implicit function theorem continues each as <code>v(\varepsilon)</code>, giving the stated error order.</p>
<h6>Lower fold</h6>
<p>At <code>(m_f,z)=(12,1)</code>,</p>
<p><img src="equations/math-0d21d49d41d2.svg" alt="P_m=1,\qquad P_{XX}=-\frac{10}{3}." /></p>
<p>The pair exists on the <code>m\gt 12</code> side:</p>
<p><img src="equations/math-fe6d1e3b65bc.svg" alt="\boxed{X_\pm=1\pm\sqrt{\frac35(m-12)}+O(m-12).}" /></p>
<p>This explains why increasing <code>m</code> creates the low and middle branches at the first contact.</p>
<h6>Upper fold</h6>
<p>At <code>(m_f,z)=(37/3,2)</code>,</p>
<p><img src="equations/math-8fd7258b1462.svg" alt="P_m=2,\qquad P_{XX}=\frac83." /></p>
<p>The pair exists on the <code>m\lt 37/3</code> side:</p>
<p><img src="equations/math-010cf9bc6adb.svg" alt="\boxed{X_\pm=2\pm \sqrt{\frac32\left(\frac{37}{3}-m\right)} +O\left(\frac{37}{3}-m\right).}" /></p>
<p>As <code>m</code> increases, the middle and high branches collide and this pair of real roots disappears.</p>
<h6>Why does the remaining simple root persist?</h6>
<p>Let <code>X_o</code> be the other root at contact. The factorization gives</p>
<p><img src="equations/math-43ef73dddb7d.svg" alt="P(X;m_f)=(X-z)^2(X-X_o), \qquad P_X(X_o;m_f)=(X_o-z)^2&gt;0." /></p>
<p>The implicit function theorem therefore continues this simple root smoothly through the parameter value, with feasibility preserved. An ordinary fold changes the number of distinct equilibria locally by <strong>two</strong>.</p>
</details></td></tr>
</tbody>
</table>

### 6.4 · From algebraic contact to an ordinary planar fold

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>A regular saddle-node/fold requires P=P_X=0, nonzero quadratic coefficient P_XX, parameter transversality, and a nonzero transverse eigenvalue.</p></td><td><strong>1. Substitution / result</strong><p>We verify P_XX≠0, P_m=X&gt;0 and T≠0, then use w=F(x,y) as a local coordinate to calculate the quadratic centre-direction term in original time.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>Algebraic root collision and dynamical type are separate checks: the sign of the nonzero eigenvalue determines transverse attraction or repulsion.</p></td><td><strong>2. Substitution / result</strong><p>For these two folds, the centre-manifold coefficient and transverse eigenvalue yield collision of a saddle with a repelling node; a generic fold must not automatically be called sink–saddle.</p><details><summary><strong>Mathematical Details: 6.4 complete matched derivation</strong></summary>
<h6>Why is a double-root test not sufficient on its own?</h6>
<p>The equations <code>P=P_X=0</code> locate an algebraic contact. To classify it as an ordinary saddle-node, or fold, of the original two-dimensional system, also check</p>
<p><img src="equations/math-c6a598c9870b.svg" alt="\boxed{P_{XX}\ne0,\qquad P_m\ne0,\qquad T\ne0.}" /></p>
<p>The first condition excludes a triple root, the second ensures that changing <code>m</code> crosses the contact, and the third ensures that the eigenvalue other than zero is nonzero.</p>
<p>At a coexistence equilibrium, Slide 07 derives</p>
<p><img src="equations/math-b32577316519.svg" alt="T=Xf'(X)-d(1-s/X), \qquad D=d(1-s/X)P_X." /></p>
<p>Thus a repeated root has <code>D=0</code> and eigenvalues <code>0,T</code>. For our two contacts:</p>
<table><tbody><tr><td>Quantity</td><td><code>(m_f,z)=(12,1)</code></td><td><code>(m_f,z)=(37/3,2)</code></td></tr><tr><td><code>P_m</code></td><td><code>1</code></td><td><code>2</code></td></tr><tr><td><code>P_{XX}</code></td><td><code>-10/3</code></td><td><code>8/3</code></td></tr><tr><td><code>T</code></td><td><code>17/9</code></td><td><code>49/111</code></td></tr></tbody></table>
<p>All three quantities are nonzero at each contact. Both are therefore ordinary folds.</p>
<h6>Choose local coordinates for the original system</h6>
<p>Set <code>u=x-z</code>, <code>w=F(x,y;m)</code> and <code>\nu=m-m_f</code>. Since</p>
<p><img src="equations/math-08f6dc4b6c90.svg" alt="F_y=-\frac{m\beta x}{(\beta+y)^2}&lt;0" /></p>
<p>at coexistence, <code>(u,w)</code> is a valid local coordinate system. In the original time,</p>
<p><img src="equations/math-f9783f5b4dce.svg" alt="\dot u=w,\qquad \dot w=F_xF+F_yG=\Phi(u,w;\nu)." /></p>
<p>On <code>w=0</code>, we have <code>y=Y_F(x)=\beta f(x)/(m-f(x))</code>. Substitution into <code>G</code> gives</p>
<p><img src="equations/math-0c95d9582c0d.svg" alt="G(x,Y_F)=\frac{eY_F}{\beta}P(x;m)." /></p>
<p>Hence</p>
<p><img src="equations/math-2aae4e4a59bc.svg" alt="\Phi(u,0;\nu)=-q(x;m)P(x;m), \qquad q(x;m)=\frac{emxY_F(x)}{(\beta+Y_F(x))^2}&gt;0." /></p>
<p>At contact, put <code>\theta=1-s/z\gt 0</code>. Then <code>q(z;m_f)=d\theta</code>. A smooth change of state coordinates preserves the trace of the linearisation at equilibrium, so <code>\Phi_w=T</code>. The local expansion is</p>
<p><img src="equations/math-36e09304594a.svg" alt="\dot w=-d\theta\left(P_m\nu+\frac12P_{XX}u^2\right) +Tw+\text{higher-order terms}." /></p>
<h6>Retain the leading terms on the centre manifold</h6>
<p>Adjoin <code>\dot\nu=0</code> and write the local centre manifold as <code>w=h(u,\nu)</code>. Invariance requires</p>
<p><img src="equations/math-fe3e7e6ff7da.svg" alt="h_u h=\Phi(u,h;\nu)." /></p>
<p>Match the standalone <code>\nu</code> term and the <code>u^2</code> term. The left-hand side has no contribution at either of these orders, so</p>
<p><img src="equations/math-0567f6e999f5.svg" alt="Th=d\theta\left(P_m\nu+\frac12P_{XX}u^2\right) +\text{higher-order terms}." /></p>
<p>We obtain the report's normal form in the <strong>original time</strong>:</p>
<p><img src="equations/math-78682e068065.svg" alt="\boxed{\dot u=\frac{d(1-s/z)}{T} \left(P_m\nu+\frac12P_{XX}u^2\right) +O(\nu^2+|u\nu|+|u|^3).}" /></p>
<p>This formula requires <code>T\ne0</code>. The case <code>T=0</code> needs a separate degenerate analysis, as discussed in Slide 08.</p>
<p>For our examples it becomes</p>
<p><img src="equations/math-7c006c39d2b6.svg" alt="\begin{aligned} (m_f,z)&amp;=(12,1),\\ \dot u&amp;=\frac7{17}\nu-\frac{35}{51}u^2 +O(\nu^2+|u\nu|+|u|^3), \end{aligned}" /></p>
<p><img src="equations/math-a5a61feb42b8.svg" alt="\begin{aligned} (m_f,z)&amp;=\left(\frac{37}{3},2\right),\\ \dot u&amp;=\frac{198}{49}\nu+\frac{132}{49}u^2 +O(\nu^2+|u\nu|+|u|^3). \end{aligned}" /></p>
<p>Each equation has a nonzero parameter term and a nonzero quadratic term, describing the appearance or disappearance of an equilibrium pair.</p>
<h6>Are the colliding equilibria stable in this example?</h6>
<p>Both contacts have <code>T\gt 0</code>, so each already has a positive eigenvalue and is unstable. The nearby pair consists of a <strong>saddle and a repelling node</strong>. We therefore do not colour all outer branches as stable; away from contact, the trace must be checked separately.</p>
<p>In the general case <code>T\lt 0</code>, the nearby nonsaddle is an attracting node. The contact itself is still unstable because its quadratic centre term repels on one side.</p>
</details></td></tr>
</tbody>
</table>

### 6.5 · Reproduce the figure and separate adjacent questions

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>A reproducible bifurcation diagram fixes the other parameters, continues the equilibrium branch, marks turning points, and states what each axis represents.</p></td><td><strong>1. Substitution / result</strong><p>We plot the entire curve from the same m=μ(X) formula. A vertical slice fixes m and its intersection count equals the number of feasible equilibria; source code and parameters accompany the page.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>Root counts and Jacobian stability are different layers; any stability-coded line style requires an additional eigenvalue test.</p></td><td><strong>2. Substitution / result</strong><p>P6 establishes 1→3→1 from equilibrium counts; P7 independently classifies stability using T and D.</p><details><summary><strong>Mathematical Details: 6.5 complete matched derivation</strong></summary>
<p><strong>What distinguishes Slides 05 and 06?</strong></p>
<p>Slide 05 fixes the parameters and counts feasible roots. Slide 06 varies <code>m</code> continuously and explains why the count changes. The discriminant vanishes at each fold, and the root contacts connect the algebraic cases into an equilibrium-branch diagram.</p>
<p><strong>How does a fold differ from the transcritical bifurcation in Slide 04?</strong></p>
<p>Here a fold has two feasible equilibria on one side of a parameter value and neither of that pair on the other side. In Slide 04, the prey-only branch persists; another branch crosses it and exchanges local stability. Feasibility then also depends on the sign of predator density.</p>
<p><strong>Does a double root mean two equilibria?</strong></p>
<p>No. A double root has algebraic multiplicity two but occupies one location. The additional simple root makes two distinct coexistence equilibria at either fold in this example.</p>
<p><strong>If only one equilibrium remains, must trajectories converge to it?</strong></p>
<p>Existence and uniqueness are algebraic statements. Attraction is a dynamical statement and needs the stability analysis in Slide 07. Global convergence needs further conditions.</p>
<p><strong>How can Figure 6.1 be reproduced?</strong></p>
<p>Each SVG has a Python source file with the same stem. The scripts require NumPy and Matplotlib; the Chinese version additionally needs a CJK font such as Noto Sans CJK. The branch is computed directly from <code>m=\mu(X)</code>, and its residual in the original equilibrium polynomial is checked.</p>
<p>• <a href="figures/fold-branches.py">English figure script</a></p>
<p>• <a href="figures/fold-branches-zh.py">中文绘图脚本</a></p>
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
</details></td></tr>
</tbody>
</table>

