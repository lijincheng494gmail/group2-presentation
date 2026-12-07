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

**Literature workflow ↔ matching original-model calculation.** Follow the same numbered row horizontally. Open the right-hand mathematical details for each preserved derivation, exact coefficients and evidence.

### 10.1 Locate the triple root from the equilibrium polynomial

<table><thead><tr><th width="50%">Literature — theoretical procedure</th><th width="50%">Our model — exact analysis</th></tr></thead><tbody>
<tr><td><strong>1. Theory step</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>Kuznetsov §8.2 starts from a degenerate fold: P=P_X=P_XX=0, with nonzero P_XXX establishing a cubic degeneracy.</p></td><td><strong>1. Model step</strong><p>Solving our P,P_X,P_XX yields X=0.30, (m,β)=(3.7,0.135); substitution into Y=emX/d−β gives Y=0.42&gt;0.</p></td></tr>
<tr><td><strong>2. Theory step</strong><p>A triple algebraic root still requires a nonzero cubic coefficient and nonzero transverse eigenvalue for the dynamical classification.</p></td><td><strong>2. Model step</strong><p>In our model P_XXX=6rα/k&gt;0; the transverse eigenvalue is T, evaluated explicitly in the centre-manifold calculation of 10.4.</p><details><summary><strong>Mathematical Details: 10.1 complete derivation</strong></summary>
<p>The coexistence conditions give</p>
<p><img src="equations/math-7348daf136ef.svg" alt="Mathematical formula" /></p>
<p>A triple root requires three equations at the same position:</p>
<p><img src="equations/math-2b22fd291675.svg" alt="Mathematical formula" /></p>
<p>Starting with the last equation and substituting back gives</p>
<p><img src="equations/math-4b3860e1437d.svg" alt="Mathematical formula" /></p>
<p><img src="equations/math-388af34ece72.svg" alt="Mathematical formula" /></p>
<p>This algebraic root is feasible, since</p>
<p><img src="equations/math-f309cc70c630.svg" alt="Mathematical formula" /></p>
<p>Furthermore,</p>
<p><img src="equations/math-cfe7fea08920.svg" alt="Mathematical formula" /></p>
<p>The root is exactly triple rather than more degenerate. We must still check whether the parameters supply two independent directions and whether the full dynamics has a one-dimensional centre direction.</p>
</details></td></tr>
</tbody></table>

### 10.2 How do two parameters unfold the triple root?

<table><thead><tr><th width="50%">Literature — theoretical procedure</th><th width="50%">Our model — exact analysis</th></tr></thead><tbody>
<tr><td><strong>1. Theory step</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>The cusp unfolding translates u=X−z and requires two independent parameters controlling the constant and linear-in-u terms.</p></td><td><strong>1. Model step</strong><p>With b=β−0.135 and v=m−3.7, our equilibrium polynomial becomes exactly 10u³+vu+(3v/10−2b)=0; this is an algebraic translation, not nondimensionalization.</p></td></tr>
<tr><td><strong>2. Theory step</strong><p>Check that the Jacobian of the map from physical parameters to the constant and linear coefficients is nonsingular.</p></td><td><strong>2. Model step</strong><p>Our coefficient-map determinant is −2≠0, so (m,β) genuinely unfold both cusp directions.</p><details><summary><strong>Mathematical Details: 10.2 complete derivation</strong></summary>
<p>Introduce local displacements</p>
<p><img src="equations/math-7c6e1e55d788.svg" alt="Mathematical formula" /></p>
<p>These record distance from the critical values. They do not nondimensionalize the state, parameters or time. Direct expansion gives the exact identity</p>
<p><img src="equations/math-0bea5e5a9865.svg" alt="Mathematical formula" /></p>
<p>Let the linear coefficient be <code>a_1=v</code> and the constant coefficient <code>a_0=3v/10-2b</code>. Their parameter derivative is</p>
<p><img src="equations/math-650ce19fba8a.svg" alt="Mathematical formula" /></p>
<p>Thus m and β genuinely provide independent changes of those coefficients.</p>
<p>The discriminant of <code>10u^3+vu+a_0</code> is</p>
<p><img src="equations/math-94373ca3c810.svg" alt="Mathematical formula" /></p>
<p>It gives three distinct real roots for <code>\Delta&gt;0</code> and one real root for <code>\Delta&lt;0</code>. Near the critical parameters these roots remain near <code>X_c=3/10</code>. Strict feasibility at the collision, <code>s&lt;X&lt;k,Y&gt;0</code>, means that all nearby real roots remain feasible. The real-root count is therefore the coexistence-equilibrium count locally.</p>
<p>The boundary has <code>\Delta=0</code>. Away from the origin it consists of a double root and a simple root; at <code>v=a_0=0</code> they merge into a triple root. The cusp region is</p>
<p><img src="equations/math-cd30c1adf7b6.svg" alt="Mathematical formula" /></p>
<p>It can occur only for <code>v&lt;0</code>, or <code>m&lt;3.7</code>. Converting these coefficient coordinates back to the original parameters tilts this region into the cusp seen in the figure.</p>
</details></td></tr>
</tbody></table>

### 10.3 The two fold curves and a reproducible section

<table><thead><tr><th width="50%">Literature — theoretical procedure</th><th width="50%">Our model — exact analysis</th></tr></thead><tbody>
<tr><td><strong>1. Theory step</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>Fold curves in two parameters come from P=P_X=0 after eliminating equilibrium density, and the cusp is their common tip.</p></td><td><strong>1. Model step</strong><p>Parameterize our P(z;m,β)=P_X(z;m,β)=0 by the colliding root z to obtain plotting functions m(z),β(z); the branches join at z=0.3.</p></td></tr>
<tr><td><strong>2. Theory step</strong><p>Kuznetsov's cubic normal form divides parameter space into three real roots inside the cusp wedge and one outside, with repeated roots on its boundaries.</p></td><td><strong>2. Model step</strong><p>We count roots satisfying s&lt;X&lt;k at every parameter pair: three feasible coexistence states inside the wedge, one outside, and a double plus simple root on regular fold curves.</p><details><summary><strong>Mathematical Details: 10.3 complete derivation</strong></summary>
<p>If z is the double root, <code>P_X(z)=0</code> gives</p>
<p><img src="equations/math-47106af6ffc7.svg" alt="Mathematical formula" /></p>
<p>Substitution in <code>P(z)=0</code> gives</p>
<p><img src="equations/math-989e4927ec26.svg" alt="Mathematical formula" /></p>
<p>The figure evaluates these exact algebraic formulas. The side with z below 0.3 describes collision of the two lower roots, and the side above 0.3 the two higher roots. Both derivatives</p>
<p><img src="equations/math-ffc7a9850fc0.svg" alt="Mathematical formula" /></p>
<p>vanish at z = 0.3. The translated equation also gives</p>
<p><img src="equations/math-e50f3a6b3abd.svg" alt="Mathematical formula" /></p>
<p>the quadratic/cubic parameter relation of a cusp. At nearby non-tip points, <code>P_{XX}\ne0</code> and the trace remains negative by continuity, so the collisions are ordinary saddle-nodes.</p>
<p>On the section m = 3.4, the two contacts are</p>
<p><img src="equations/math-4e94892ac469.svg" alt="Mathematical formula" /></p>
<p>As β increases from 0.07 to 0.11, the distinct coexistence counts are</p>
<table><tbody><tr><td>β</td><td>0.07</td><td>0.08</td><td>0.09</td><td>0.10</td><td>0.11</td></tr><tr><td>Distinct equilibria</td><td>1</td><td>2</td><td>3</td><td>2</td><td>1</td></tr></tbody></table>
<p>For example, β = 0.09 gives prey coordinates <code>(3-\sqrt3)/10</code>, <code>3/10</code> and <code>(3+\sqrt3)/10</code>. Recover each predator coordinate using <code>Y=1.7X-\beta</code>.</p>
</details></td></tr>
</tbody></table>

### 10.4 Why does the triple equilibrium attract locally?

<table><thead><tr><th width="50%">Literature — theoretical procedure</th><th width="50%">Our model — exact analysis</th></tr></thead><tbody>
<tr><td><strong>1. Theory step</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, Ch. 8</a></p><p>A triple root does not by itself prove stability. Centre-manifold theory examines both the transverse eigenvalue and the cubic centre-direction term.</p></td><td><strong>1. Model step</strong><p>At the cusp, our transverse eigenvalue is T=−227/370&lt;0 and the original-time centre equation is u̇=−(5600/227)u³+O(u⁴), contracting in both directions.</p></td></tr>
<tr><td><strong>2. Theory step</strong><p>Only transverse exponential decay plus centre-direction nonlinear attraction establish local asymptotic stability of the full planar equilibrium.</p></td><td><strong>2. Model step</strong><p>Thus our (X,Y)=(0.30,0.42) is locally attracting; the expanded work retains its Jacobian, centre coefficient, and feasibility check.</p><details><summary><strong>Mathematical Details: 10.4 complete derivation</strong></summary>
<p>The critical Jacobian is</p>
<p><img src="equations/math-330259c63927.svg" alt="Mathematical formula" /></p>
<p>Its determinant is zero and its trace is</p>
<p><img src="equations/math-45dac6970647.svg" alt="Mathematical formula" /></p>
<p>The eigenvalues are <code>0,-227/370</code>. The nonzero direction contracts; the zero direction requires a cubic calculation.</p>
<p>Write the original prey equation as <code>\dot x=F(x,y)</code>. Since <code>F_y(E_c)\ne0</code>, the pair <code>u=x-X_c,w=F(x,y)</code> is a valid local coordinate system, with <code>\dot u=w</code>. On <code>w=0</code> the second equation has</p>
<p><img src="equations/math-87dc6ab51d41.svg" alt="Mathematical formula" /></p>
<p>The linear w term in <code>\dot w</code> is <code>T_cw</code>. Write the centre manifold as <code>w=h(u)=a_3u^3+O(u^4)</code> and substitute into its invariance equation <code>h'(u)h(u)=\dot w</code>. Cubic terms give</p>
<p><img src="equations/math-81e129cbdafd.svg" alt="Mathematical formula" /></p>
<p>The centre dynamics in original time is therefore</p>
<p><img src="equations/math-473461c1c351.svg" alt="Mathematical formula" /></p>
<p>For positive u the leading term decreases u; for negative u it increases u. Both sides approach zero. Combining this with transverse contraction establishes local asymptotic stability.</p>
<p>In the nearby three-simple-root region the trace remains negative, while root slopes have signs positive, negative, positive. Thus both outer points attract locally and the middle point is a saddle. These are local conclusions near this cusp. Attraction at the cusp is not a global convergence theorem, and this case differs from the zero-trace triple root in P8, where the transverse eigenvalue also vanishes.</p>
<p><strong>Report correspondence and reproduction:</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">report PDF</a>, Theorem 3.4(iii); <a href="../references/report-v9/Report_Group2_v9.tex">TeX source</a>, labels <code>prop:cusp-example</code> and <code>eq:local-centre</code>. Run <a href="verify_cusp.py">verify_cusp.py</a> to check the triple root, unfolding rank, transverse eigenvalue and cubic coefficient exactly. The <a href="figures/cusp-curves.py">plotting script</a> generates both language figures directly from the polynomial.</p>
</details></td></tr>
</tbody></table>

