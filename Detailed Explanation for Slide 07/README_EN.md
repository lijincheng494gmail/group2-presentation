[Back to contents](../README_EN.md) · [中文](README.md) · **English**

[Previous：Slide 06](../Detailed%20Explanation%20for%20Slide%2006/README_EN.md) · [Next：Slide 08](../Detailed%20Explanation%20for%20Slide%2008/README_EN.md)

# Slide 07 — Local Stability from the Linearisation

> What happens after a small disturbance near an equilibrium?

This page studies trajectories near one equilibrium at fixed parameters. Local stability describes the fate of nearby perturbations.

## 01 — Mathematical Questions

- Given an equilibrium, how do we tell whether small perturbations decay or grow?
- Why do the Jacobian trace and determinant classify the hyperbolic cases?
- What does the slope of the equilibrium polynomial tell us, and what still needs a separate test?

## 02 — Main Results

### Write the motion near an equilibrium

At $`E^{(j)}=(X_j,Y_j)`$, set $`u=x-X_j`$ and $`v=y-Y_j`$. The Jacobian describes the first-order change of these small disturbances:

![\begin{pmatrix}\dot u\\\dot v\end{pmatrix} =J_j\begin{pmatrix}u\\v\end{pmatrix} +O\!\left(\lVert(u,v)\rVert^2\right).](equations/math-37a0c7c95d5a.svg)

The real parts of the eigenvalues describe growth or decay in the corresponding directions. If both real parts are nonzero, the equilibrium is **hyperbolic**, and linearisation determines its local stability.

### Summarise the eigenvalues with two numbers

Define the trace and determinant:

![T_j=\operatorname{tr}J_j,\qquad D_j=\det J_j.](equations/math-83b4909a88a1.svg)

The eigenvalues satisfy

![\lambda^2-T_j\lambda+D_j=0.](equations/math-9a11a5e24a97.svg)

| Condition | Local type | Meaning of a small disturbance |
|:---|:---|:---|
| $`D_j\lt 0`$ | Saddle | One attracting direction and one repelling direction |
| $`D_j\gt 0,\ T_j\lt 0`$ | Sink | Sufficiently small disturbances eventually decay |
| $`D_j\gt 0,\ T_j\gt 0`$ | Source | Nearby nonstationary trajectories move away |

Attraction here is **local**. It does not assert convergence from every initial state, and it is different from permanence in Slide 03.

### The cubic already gives part of the answer

Recall the equilibrium polynomial $`P(X)=m(X-s)-Xf(X)`$, where $`s=d\beta/(em)`$. For this model,

![\boxed{D_j=d\left(1-\frac{s}{X_j}\right)P'(X_j).}](equations/math-d5bf61d10889.svg)

Since every coexistence root satisfies $`X_j\gt s`$, the prefactor is positive: **the determinant has the same sign as the slope at the root.** At three distinct roots, the slopes are positive, negative and positive from left to right.

![Root slopes and determinant signs for an actual parameter example](figures/root-slopes.svg)

**The middle coexistence equilibrium is therefore always a saddle. The outer equilibria have positive determinants, so their traces must still be checked.** This is the graph of a polynomial, rather than a time trajectory or a parameter bifurcation diagram. The parameters and numerical values are given in 7.4.

If $`D_j=0`$, or $`D_j\gt 0`$ and $`T_j=0`$, continue to the [nonlinear analysis in Slide 08](../Detailed%20Explanation%20for%20Slide%2008/README_EN.md).

## 03 — Literature & Mathematical Analysis

Both columns contain expandable mathematical details. The left follows the actual source equations and theorem locations; the right retains the full calculations for our model. Intermediate algebra added to explain a source is identified where it is used.

### 7.1 · Apply linearisation to this model

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), §3.2, Lemma 3.2.3(i).</strong> Four derivatives, equilibrium cancellations, coexistence Jacobian, trace and determinant.</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>Actual source calculation</h4>
<p><strong>Haque (2011), the general Jacobian in §3.2 and Lemma 3.2.3(i), printed pp. 3–4.</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">Paper</a>. We differentiate the source vector field and then substitute its coexistence relations.</p>
<h4>Step 1: shift to the source coexistence equilibrium</h4>
<p>With <img src="equations/inline-99166a718fca.svg" alt="Q=ax+by+c" align="middle" />,</p>
<p><img src="equations/math-2434127598f2.svg" alt="F_1=rx(1-x/k)-mxy/Q,\qquad F_2=emxy/Q-dy-hy^2." /></p>
<p>Let <img src="equations/inline-73fb4209a4b2.svg" alt="E_*=(X,Y)" align="middle" /> be a positive equilibrium and set <img src="equations/inline-d62bf0faa197.svg" alt="u=x-X,v=y-Y" align="middle" />. Since both right-hand sides vanish at <img src="equations/inline-239d2a60fb95.svg" alt="E_*" align="middle" />,</p>
<p><img src="equations/math-a54a9f1c6ec3.svg" alt="\begin{pmatrix}\dot u\\\dot v\end{pmatrix}
=J_*\begin{pmatrix}u\\v\end{pmatrix}+O(u^2+v^2)." /></p>
<p>These are state derivatives at fixed parameters, not derivatives of the equilibrium coordinates along a parameter branch.</p>
<h4>Step 2: calculate all four entries</h4>
<p>Using <img src="equations/inline-31d8d77b38bb.svg" alt="Q_x=a,Q_y=b" align="middle" />,</p>
<p><img src="equations/math-943922dbf693.svg" alt="\begin{aligned}
F_{1x}&amp;=r(1-2x/k)-my/Q+amxy/Q^2,\\
F_{1y}&amp;=-mx/Q+bmxy/Q^2=-mx(ax+c)/Q^2,\\
F_{2x}&amp;=emy/Q-aemxy/Q^2=emy(by+c)/Q^2,\\
F_{2y}&amp;=emx/Q-bemxy/Q^2-d-2hy.
\end{aligned}" /></p>
<p>For example, the numerator and denominator contributions in <img src="equations/inline-f2ea19a6a542.svg" alt="F_{1y}" align="middle" /> combine to produce <img src="equations/inline-360a309ffa4d.svg" alt="ax+c" align="middle" />.</p>
<h4>Step 3: use the actual equilibrium identities</h4>
<p>With <img src="equations/inline-009991db8c0d.svg" alt="Q_*=aX+bY+c" align="middle" />,</p>
<p><img src="equations/math-df2ef39b8c82.svg" alt="r(1-X/k)=mY/Q_*,\qquad emX/Q_*=d+hY." /></p>
<p>The first cancels the net-growth terms in <img src="equations/inline-cf1d14baa90f.svg" alt="F_{1x}" align="middle" />, and the second changes <img src="equations/inline-68ed44896b31.svg" alt="emX/Q_*-d-2hY" align="middle" /> into <img src="equations/inline-75a3aeaa6669.svg" alt="-hY" align="middle" />. Thus</p>
<p><img src="equations/math-474b8e0fdad5.svg" alt="J_*=\begin{pmatrix}
-rX/k+amXY/Q_*^2&amp;-mX(aX+c)/Q_*^2\\
emY(bY+c)/Q_*^2&amp;-bemXY/Q_*^2-hY
\end{pmatrix}." /></p>
<h4>Step 4: extract trace and determinant</h4>
<p><img src="equations/math-0745cac6c5a5.svg" alt="T=-rX/k+mXY(a-eb)/Q_*^2-hY," /></p>
<p><img src="equations/math-b9dfe8503abe.svg" alt="\begin{aligned}
D={}&amp;\left(-\frac{rX}k+\frac{amXY}{Q_*^2}\right)
\left(-\frac{bemXY}{Q_*^2}-hY\right)\\
&amp;+\frac{em^2XY(aX+c)(bY+c)}{Q_*^4}.
\end{aligned}" /></p>
<p>The final term is positive, but the first product still depends on the prey diagonal entry. Opposite signs of the off-diagonal entries alone do not determine stability.</p>
<h4>Step 5: relate the matrix to perturbations</h4>
<p>If <img src="equations/inline-a3e5d1b1d316.svg" alt="J_*q=\lambda q" align="middle" />, then <img src="equations/inline-2a6d03a53e73.svg" alt="z(t)=e^{\lambda t}q" align="middle" /> solves <img src="equations/inline-08ca1679ab5b.svg" alt="\dot z=J_*z" align="middle" />. Negative real part gives decay of the exponential envelope; positive real part gives growth. For hyperbolic equilibria these signs determine the local type. The right column differentiates our weak-Allee growth and denominator independently to obtain our own <img src="equations/inline-f5a6fda3b4e8.svg" alt="T_j,D_j" align="middle" />.</p>

</details>
</td>
<td width="50%" valign="top">
<p>Our smooth F(x,y)=xf(x)−mxy/(β+y) and G(x,y)=y(emx/(β+y)−d) yield J_j from four partial derivatives at each coexistence equilibrium. Use emX/(β+Y)=d and f(X)=mY/(β+Y) to simplify J_j before computing T_j and D_j.</p>
<details><summary><strong>Mathematical Details: 7.1 complete matched derivation</strong></summary>
<h6>Start with the original system</h6>
<p>We keep the original state variables and time throughout, without nondimensionalisation. Write</p>
<p><img src="equations/math-f3b2c181cd88.svg" alt="\begin{aligned} F(x,y)&amp;=xf(x)-\frac{mxy}{\beta+y},\\ G(x,y)&amp;=y\left(\frac{emx}{\beta+y}-d\right),\\ f(x)&amp;=r(1-x/k)(1+\alpha x). \end{aligned}"></p>
<p>All parameters are positive, and the report assumes the weak Allee condition <img src="equations/inline-979466357c2e.svg" alt="\alpha k\gt 1" align="middle" />. The Jacobian differentiates the vector field with respect to the state variables:</p>
<p><img src="equations/math-92f5e4cd6623.svg" alt="J(x,y)= \begin{pmatrix} F_x&amp;F_y\\G_x&amp;G_y \end{pmatrix}."></p>
<p>The product and quotient rules give</p>
<p><img src="equations/math-64e6633cd165.svg" alt="\begin{aligned} F_x&amp;=f(x)+xf'(x)-\frac{my}{\beta+y},\\ F_y&amp;=-\frac{m\beta x}{(\beta+y)^2},\\ G_x&amp;=\frac{em y}{\beta+y},\\ G_y&amp;=\frac{em\beta x}{(\beta+y)^2}-d. \end"></p>
<p>For example, <img src="equations/inline-fff8da11f02a.svg" alt="\partial_y[y/(\beta+y)]=\beta/(\beta+y)^2" align="middle" />, which explains the factor <img src="equations/inline-f3f3804480e8.svg" alt="\beta" align="middle" /> in <img src="equations/inline-4125bda2018b.svg" alt="F_y" align="middle" />.</p>
<h6>Use both equilibrium conditions</h6>
<p>At <img src="equations/inline-0379963dca13.svg" alt="E^{(j)}=(X_j,Y_j)" align="middle" /> with <img src="equations/inline-228856d0603e.svg" alt="X_j,Y_j\gt 0" align="middle" />,</p>
<p><img src="equations/math-b0a4a963d4ed.svg" alt="\frac{emX_j}{\beta+Y_j}=d, \qquad f(X_j)=\frac{mY_j}{\beta+Y_j}."></p>
<p>Setting <img src="equations/inline-1c38970ee1ca.svg" alt="s=d\beta/(em)" align="middle" /> gives</p>
<p><img src="equations/math-a5bfb2718496.svg" alt="\frac{\beta}{\beta+Y_j}=\frac{s}{X_j}, \qquad \frac{Y_j}{\beta+Y_j}=1-\frac{s}{X_j}."></p>
<p>Simplify each entry separately:</p>
<p>• In <img src="equations/inline-0848fd096ea5.svg" alt="F_x" align="middle" />, the equilibrium growth term cancels the predation term, leaving <img src="equations/inline-3ebd013f9d29.svg" alt="X_jf&#x27;(X_j)" align="middle" />.</p>
<p>• <img src="equations/inline-f7e45a105ee4.svg" alt="F_y=-m\beta X_j/(emX_j/d)^2=-ds/(eX_j)" align="middle" />.</p>
<p>• <img src="equations/inline-69354a6a88ec.svg" alt="G_x=em(1-s/X_j)" align="middle" />.</p>
<p>• <img src="equations/inline-6d6d10e75abd.svg" alt="G_y=d\beta/(\beta+Y_j)-d=-d(1-s/X_j)" align="middle" />.</p>
<p>Consequently,</p>
<p><img src="equations/math-43d7ab3d2d20.svg" alt="Mathematical formula" /></p>
<p>The upper-left entry describes the local feedback in the prey direction. The lower-right entry is negative. The off-diagonal entries are negative and positive, reflecting the negative effect of more predators on prey and the positive effect of more prey on predators. Stability depends on the full matrix, rather than any single entry.</p>
<h6>An explicit trace formula</h6>
<p>Adding the diagonal entries gives</p>
<p><img src="equations/math-16a276a87c9c.svg" alt="T_j=X_jf'(X_j)-d\left(1-\frac{s}{X_j}\right)."></p>
<p>Since</p>
<p><img src="equations/math-d5a4f1f9dab0.svg" alt="f'(x)=r\left(\alpha-\frac1k-\frac{2\alpha x}{k}\right),"></p>
<p>we can also write</p>
<p><img src="equations/math-33b03970d95d.svg" alt="\begin{aligned} T_j={}&amp;rX_j\left(\alpha-\frac1k-\frac{2\alpha X_j}{k}\right)\\ &amp;-d\left(1-\frac{d\beta}{emX_j}\right). \end{aligned}"></p>
</details>
</td>
</tr></tbody>
</table>

### 7.2 · Connect the equilibrium polynomial to the determinant

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), its cubic and Jacobian connected explicitly.</strong> Nullcline differentiation gives the source model’s own positive-prefactor identity.</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>Connect the source cubic and source Jacobian</h4>
<p><strong>Haque (2011), Eqs. (3.1)–(3.2) and the Jacobian in §3.2.</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">Paper</a>. The source lists these objects separately. The following expanded identity connects its actual equations, corresponding to our <img src="equations/inline-6dda0065e0ea.svg" alt="D_j\propto P&#x27;(X_j)" align="middle" />.</p>
<h4>Step 1: parametrize the source predator nullcline</h4>
<p>For the source equation independently define</p>
<p><img src="equations/math-b79e9ebd9a5d.svg" alt="M=em-a(d+hz),\quad N=(d+hz)(bz+c),\quad X(z)=N/M," /></p>
<p>with <img src="equations/inline-6eae2f05c945.svg" alt="0&lt;z&lt;(em-ad)/(ah)" align="middle" />. Along this curve <img src="equations/inline-51184f03e977.svg" alt="F_2(X(z),z)=0" align="middle" /> and</p>
<p><img src="equations/math-05021d605a1d.svg" alt="Q(X(z),z)=\frac{em(bz+c)}M." /></p>
<h4>Step 2: express the remaining equation as a multiple of the cubic</h4>
<p>Define the source cubic explicitly, in this section's notation:</p>
<p><img src="equations/math-9e22a99fe978.svg" alt="\mathcal C(z)=kzM(z)^2-re(bz+c)[kM(z)-N(z)]." /></p>
<p>Substitution into the original prey equation gives</p>
<p><img src="equations/math-725c563acefb.svg" alt="\frac{F_1(X(z),z)}{X(z)}
=-\frac{\mathcal C(z)}{keM(bz+c)}." /></p>
<p>Multiplication by <img src="equations/inline-1fd84547c93d.svg" alt="X=N/M" align="middle" /> yields</p>
<p><img src="equations/math-b339132c1c99.svg" alt="\Gamma(z):=F_1(X(z),z)
=-\frac{d+hz}{keM^2}\mathcal C(z)." /></p>
<p>At a feasible root <img src="equations/inline-10c7caeba58a.svg" alt="z_*" align="middle" />, differentiation eliminates the term proportional to <img src="equations/inline-045a12046cd4.svg" alt="\mathcal C(z_*)" align="middle" />:</p>
<p><img src="equations/math-b7c387f981de.svg" alt="\Gamma&#x27;(z_*)=-\frac{d+hz_*}{keM(z_*)^2}\mathcal C&#x27;(z_*)." /></p>
<h4>Step 3: differentiate the nullcline identity</h4>
<p><img src="equations/math-172064104304.svg" alt="F_{2x}X&#x27;(z)+F_{2y}=0." /></p>
<p>Since <img src="equations/inline-dd96abf6e36c.svg" alt="F_{2x}=emy(by+c)/Q^2&gt;0" align="middle" />, <img src="equations/inline-2d1364102d43.svg" alt="X&#x27;=-F_{2y}/F_{2x}" align="middle" />. Therefore</p>
<p><img src="equations/math-e5dee4555704.svg" alt="\Gamma&#x27;=F_{1x}X&#x27;+F_{1y}
=\frac{-F_{1x}F_{2y}+F_{1y}F_{2x}}{F_{2x}}
=-\frac{\det J_*}{F_{2x}}." /></p>
<p>This is the direct link between a one-dimensional nullcline derivative and the planar determinant.</p>
<h4>Step 4: simplify the positive factor</h4>
<p>On the nullcline,</p>
<p><img src="equations/math-f6ff5bb26d96.svg" alt="F_{2x}=\frac{emz(bz+c)}{Q^2}
=\frac{zM^2}{em(bz+c)}." /></p>
<p>Combining the expressions gives</p>
<p><img src="equations/math-1cc99eb64a09.svg" alt="\boxed{\det J_*=
\frac{z_*(d+hz_*)}{ke^2m(bz_*+c)}\mathcal C&#x27;(z_*).}" /></p>
<p>The prefactor is strictly positive for a feasible equilibrium. The source cubic slope therefore determines the determinant sign exactly.</p>
<h4>Step 5: evaluate slopes at three feasible simple roots</h4>
<p>If <img src="equations/inline-418be29456c0.svg" alt="z_1&lt;z_2&lt;z_3" align="middle" /> are all feasible,</p>
<p><img src="equations/math-ef9e342ae14c.svg" alt="\mathcal C(z)=\theta_1(z-z_1)(z-z_2)(z-z_3),\qquad\theta_1&gt;0," /></p>
<p><img src="equations/math-9545d9228126.svg" alt="\mathcal C&#x27;(z_j)=\theta_1\prod_{\ell\ne j}(z_j-z_\ell)." /></p>
<p>The signs are <img src="equations/inline-f830e916d61b.svg" alt="+,-,+" align="middle" />. The middle root is a saddle; the outer roots require a separate trace check. At double or triple roots the determinant vanishes. Our right column derives its own prefactor from <img src="equations/inline-82bda20a2817.svg" alt="P(X)" align="middle" /> instead of copying the source factor.</p>

</details>
</td>
<td width="50%" valign="top">
<p>Expanding det(J_j) and substituting P'=m−f(X)−Xf'(X) gives D_j=d(1−s/X_j)P'(X_j). Thus D₂&lt;0 forces the middle equilibrium to be a saddle. The outer determinants are positive, but their sink/source type still depends on T.</p>
<details><summary><strong>Mathematical Details: 7.2 complete matched derivation</strong></summary>
<h6>Step 1: expand the determinant</h6>
<p>Temporarily write <img src="equations/inline-6a6b4aac5471.svg" alt="\theta_j=1-s/X_j\gt 0" align="middle" />. From the matrix in 7.1,</p>
<p><img src="equations/math-a0fa7fca9800.svg" alt="\begin{aligned} D_j &amp;=(X_jf'(X_j))(-d\theta_j) -\left(-\frac{ds}{eX_j}\right)(em\theta_j)\\ &amp;=-d\theta_jX_jf'(X_j)+\frac{dms}{X_j}\theta_j\\ &amp;=d\theta_j\left(\frac{ms}{"></p>
<h6>Step 2: differentiate the equilibrium polynomial</h6>
<p>The parameters are fixed when differentiating with respect to <img src="equations/inline-4b68ab3847fe.svg" alt="X" align="middle" />, so <img src="equations/inline-043a718774c5.svg" alt="s" align="middle" /> is constant:</p>
<p><img src="equations/math-213b104ce019.svg" alt="P(X)=m(X-s)-Xf(X), \qquad P'(X)=m-f(X)-Xf'(X)."></p>
<p>At a root <img src="equations/inline-2a1409e6c836.svg" alt="X_j" align="middle" />, the equation <img src="equations/inline-86dec1e53a81.svg" alt="P(X_j)=0" align="middle" /> gives</p>
<p><img src="equations/math-18ed0e67eb80.svg" alt="f(X_j)=m\left(1-\frac{s}{X_j}\right)."></p>
<p>Substitution yields</p>
<p><img src="equations/math-c08d08b0ca57.svg" alt="P'(X_j)=\frac{ms}{X_j}-X_jf'(X_j)."></p>
<p>This is precisely the bracket in the determinant calculation. Hence</p>
<p><img src="equations/math-d5bf61d10889.svg" alt="\boxed{D_j=d\left(1-\frac{s}{X_j}\right)P'(X_j).}"></p>
<p>Here <img src="equations/inline-b1670fb43275.svg" alt="D_j" align="middle" /> denotes the Jacobian determinant. It is different from the constant coefficient <img src="equations/inline-3f39d5c348e5.svg" alt="D" align="middle" /> in Slide 05's notation <img src="equations/inline-b5b00514e4f1.svg" alt="AX^3+BX^2+CX+D" align="middle" />.</p>
<h6>Step 3: prove the positive–negative–positive slope pattern</h6>
<p>Let <img src="equations/inline-4781e61d2465.svg" alt="X_1\lt X_2\lt X_3" align="middle" />, with leading coefficient <img src="equations/inline-e51459652a45.svg" alt="A=r\alpha/k\gt 0" align="middle" />. Then</p>
<p><img src="equations/math-c1af49cb3e32.svg" alt="P(X)=A(X-X_1)(X-X_2)(X-X_3)."></p>
<p>At each root, only the differentiated factor associated with that root contributes:</p>
<p><img src="equations/math-5264cd32cf81.svg" alt="\begin{aligned} P'(X_1)&amp;=A(X_1-X_2)(X_1-X_3)&gt;0,\\ P'(X_2)&amp;=A(X_2-X_1)(X_2-X_3)&lt;0,\\ P'(X_3)&amp;=A(X_3-X_1)(X_3-X_2)&gt;0. \end{aligned}"></p>
<p>Thus <img src="equations/inline-57cb3c618fa6.svg" alt="D_2\lt 0" align="middle" />. Its two eigenvalues are real and have opposite signs, making the middle point a saddle. The inequalities <img src="equations/inline-346a225df887.svg" alt="D_1,D_3\gt 0" align="middle" /> exclude saddles at the outer points, but still allow sinks, sources or a zero-trace critical case.</p>
<h6>The other root configurations</h6>
<p><strong>A sole simple feasible root.</strong> Slide 05 gives <img src="equations/inline-f98fdf38ddba.svg" alt="P(s)\lt 0\lt P(k)" align="middle" />. With just one root in this interval, the curve must cross from negative to positive. Simplicity excludes zero derivative, so <img src="equations/inline-06dec1c9f650.svg" alt="P&#x27;(X_j)\gt 0" align="middle" /> and <img src="equations/inline-b61353984c90.svg" alt="D_j\gt 0" align="middle" />.</p>
<p><strong>A double root and a simple companion.</strong> If</p>
<p><img src="equations/math-e558eb150238.svg" alt="P(X)=A(X-z)^2(X-w),\qquad z\ne w,"></p>
<p>then</p>
<p><img src="equations/math-4fd2b0b72519.svg" alt="P'(w)=A(w-z)^2&gt;0."></p>
<p>The simple equilibrium therefore has positive determinant. At the double root, <img src="equations/inline-b19de9f54435.svg" alt="P&#x27;(z)=0" align="middle" /> and the determinant is zero.</p>
<p><strong>A triple root.</strong> The factorisation <img src="equations/inline-68b237644b88.svg" alt="P(X)=A(X-z)^3" align="middle" /> also gives <img src="equations/inline-b19de9f54435.svg" alt="P&#x27;(z)=0" align="middle" />. Multiplicity identifies the need for Slide 08; <img src="equations/inline-e7e45e952d4a.svg" alt="D=0" align="middle" /> alone does not determine attraction or repulsion.</p>
</details>
</td>
</tr></tbody>
</table>

### 7.3 · Classify the hyperbolic cases with trace and determinant

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), Lemma 3.2.3(i).</strong> The actual denominator estimate, sufficient stability condition and eigenvalue-sign proof. Megretski’s Theorem 8.1 is then proved through its Lyapunov matrix equation and checked remainder hypothesis.</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>How does the source infer stability from matrix entries?</h4>
<p><strong>Haque (2011), proof of Lemma 3.2.3(i), printed p. 4.</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">Paper</a>. The source bounds the prey diagonal entry and combines it with the fixed signs of the other entries.</p>
<h4>Step 1: expand the key estimate</h4>
<p>At coexistence,</p>
<p><img src="equations/math-f7d66838efa2.svg" alt="J_{11}=-\frac{rX}k+\frac{amXY}{Q_*^2},\qquad Q_*=aX+bY+c." /></p>
<p>Since <img src="equations/inline-98480de3ae3a.svg" alt="Q_*&gt;bY" align="middle" /> and <img src="equations/inline-b952512c33cd.svg" alt="Q_*&gt;c" align="middle" />, <img src="equations/inline-5ca8086fb995.svg" alt="Q_*^2&gt;bcY" align="middle" />. Therefore</p>
<p><img src="equations/math-c93a8e7d1942.svg" alt="\frac{amXY}{Q_*^2}&lt;\frac{amX}{bc},\qquad
J_{11}&lt;X\left(-\frac rk+\frac{am}{bc}\right)." /></p>
<p>The source condition</p>
<p><img src="equations/math-ba08a717ca76.svg" alt="m&lt;m^{[g]}:=\frac{rbc}{ak}" /></p>
<p>makes the right side negative, proving <img src="equations/inline-6a095417cd16.svg" alt="J_{11}&lt;0" align="middle" />.</p>
<h4>Step 2: verify the remaining signs</h4>
<p><img src="equations/math-7e72a0595c58.svg" alt="J_{12}=-\frac{mX(aX+c)}{Q_*^2}&lt;0,
\quad J_{21}=\frac{emY(bY+c)}{Q_*^2}&gt;0," /></p>
<p><img src="equations/math-d51c81d45d8c.svg" alt="J_{22}=-\frac{bemXY}{Q_*^2}-hY&lt;0." /></p>
<p>Hence</p>
<p><img src="equations/math-63c8f634d709.svg" alt="T=J_{11}+J_{22}&lt;0,\qquad
D=J_{11}J_{22}-J_{12}J_{21}&gt;0." /></p>
<p>Both determinant contributions are positive: a product of two negative entries, and subtraction of a negative off-diagonal product.</p>
<h4>Step 3: derive the eigenvalue implication</h4>
<p>For <img src="equations/inline-fdf6b38c0aa0.svg" alt="J=\begin{pmatrix}a_0&amp;b_0\\c_0&amp;d_0\end{pmatrix}" align="middle" />,</p>
<p><img src="equations/math-47e29a898a3b.svg" alt="\det(\lambda I-J)=(\lambda-a_0)(\lambda-d_0)-b_0c_0
=\lambda^2-T\lambda+D," /></p>
<p><img src="equations/math-6031db5ef02e.svg" alt="\lambda_{\pm}=\frac{T\pm\sqrt{T^2-4D}}2." /></p>
<p>Real roots have the same sign because their product is positive, and both are negative because their sum is negative. Nonreal roots have common real part <img src="equations/inline-037d402bfea5.svg" alt="T/2&lt;0" align="middle" />. This completes the source's local stability argument.</p>
<h4>Step 4: continue when the sufficient bound fails</h4>
<p><img src="equations/inline-c7924f15bf63.svg" alt="m\ge m^{[g]}" align="middle" /> only means that this estimate does not ensure <img src="equations/inline-6a095417cd16.svg" alt="J_{11}&lt;0" align="middle" />. Actual <img src="equations/inline-f894108826c6.svg" alt="T,D" align="middle" /> still classify the equilibrium: <img src="equations/inline-7d857db4f9d6.svg" alt="D&lt;0" align="middle" /> gives a saddle; <img src="equations/inline-f3c9e56e5705.svg" alt="D&gt;0,T&lt;0" align="middle" /> a sink; <img src="equations/inline-6a1f37818a57.svg" alt="D&gt;0,T&gt;0" align="middle" /> a source. The sign of <img src="equations/inline-db5528716486.svg" alt="T^2-4D" align="middle" /> then separates real-eigenvalue nodes from complex-eigenvalue foci. Our right column uses these pointwise tests instead of importing the source's parameter bound into a different growth model.</p>
<h4>Step 5: why a negative-real-part spectrum controls the nonlinear system</h4>
<p><strong>Megretski (2003), Lecture 8, §8.1.1, Theorem 8.1(a), p. 2, and its proof in §8.1.2, p. 3.</strong> <a href="https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/da3ee58a1bcd2becd6920e201eeea7b1_lec8_6243_2003.pdf#page=2">Original MIT lecture</a>. The source actually studies <img src="equations/inline-0345f7acd102.svg" alt="\dot z=a(z)" align="middle" /> at an equilibrium translated to zero, and writes</p>
<p><img src="equations/math-af46125b4cfb.svg" alt="\dot z=Az+R(z),\qquad \frac{\|R(z)\|}{\|z\|}\longrightarrow0." /></p>
<p>Its proof chooses a symmetric positive matrix <img src="equations/inline-5c62e091b8c0.svg" alt="P" align="middle" /> satisfying the Lyapunov equation <img src="equations/inline-c1f177f215e0.svg" alt="PA+A^TP=-I" align="middle" />. Here is the complete estimate, with the intermediate norm bounds expanded. If <img src="equations/inline-559aead08264.svg" alt="A" align="middle" /> is Hurwitz, define</p>
<p><img src="equations/math-1afe3bad34af.svg" alt="P=\int_0^\infty e^{A^Tt}e^{At}\,dt." /></p>
<p>The exponential decay of <img src="equations/inline-aca07db19a31.svg" alt="e^{At}" align="middle" /> makes the integral finite. For <img src="equations/inline-2aaf8c0d5398.svg" alt="z\ne0" align="middle" />, <img src="equations/inline-ffdbe0141be4.svg" alt="z^TPz=\int_0^\infty\|e^{At}z\|^2dt&gt;0" align="middle" />. Integrating the derivative of <img src="equations/inline-70f1d3a8e73f.svg" alt="e^{A^Tt}e^{At}" align="middle" /> gives</p>
<p><img src="equations/math-568c9b1db9ea.svg" alt="A^TP+PA=[e^{A^Tt}e^{At}]_0^\infty=-I." /></p>
<p>Take <img src="equations/inline-7ef4186fd186.svg" alt="V(z)=z^TPz" align="middle" />, and let <img src="equations/inline-40345fe27adb.svg" alt="p_{\min},p_{\max}&gt;0" align="middle" /> be the extreme eigenvalues of <img src="equations/inline-5c62e091b8c0.svg" alt="P" align="middle" />. Then</p>
<p><img src="equations/math-270ca2635e34.svg" alt="p_{\min}\|z\|^2\le V(z)\le p_{\max}\|z\|^2," /></p>
<p><img src="equations/math-98585ed3735e.svg" alt="\dot V=-\|z\|^2+2z^TPR(z)
\le-\|z\|^2+2p_{\max}\|z\|\|R(z)\|." /></p>
<p>Choose a small ball where <img src="equations/inline-48fbfc88092e.svg" alt="\|R(z)\|\le\|z\|/(4p_{\max})" align="middle" />. It follows that</p>
<p><img src="equations/math-c3e9588202c7.svg" alt="\dot V\le-\frac12\|z\|^2\le-\frac{V}{2p_{\max}}." /></p>
<p>A sufficiently small sublevel set of <img src="equations/inline-de5a6f78116e.svg" alt="V" align="middle" /> lies inside this ball and cannot be exited because <img src="equations/inline-de5a6f78116e.svg" alt="V" align="middle" /> decreases on its boundary. Therefore the estimate holds for every future time for starts in that sublevel set, and integration yields</p>
<p><img src="equations/math-0e87358ae0c4.svg" alt="\|z(t)\|\le\sqrt{\frac{p_{\max}}{p_{\min}}}\,
e^{-t/(4p_{\max})}\|z(0)\|." /></p>
<p>This proves local exponential stability, rather than merely inferring decay from a linear picture. The integral representation and explicit norm estimates supply intermediate algebra for the lecture's Lyapunov-equation proof. In Haque's model <img src="equations/inline-37dc0bba21bf.svg" alt="Q&gt;0" align="middle" /> makes the vector field smooth and <img src="equations/inline-a0a39c18cd3c.svg" alt="R=O(\|z\|^2)" align="middle" />, so the remainder hypothesis is satisfied. The preceding <img src="equations/inline-0509d19663b1.svg" alt="T&lt;0,D&gt;0" align="middle" /> calculation makes <img src="equations/inline-0503e083758a.svg" alt="A=J_*" align="middle" /> Hurwitz. The same smoothness check applies to the right column's <img src="equations/inline-e947cc206d71.svg" alt="\beta+y&gt;0" align="middle" />.</p>
<p>Theorem 8.1(c) separately establishes instability if any eigenvalue has positive real part. Thus the source/saddle instability conclusion is justified by that part of the theorem; the quadratic Lyapunov estimate above is specifically the sink proof. A repeated eigenvalue with negative real part does not invalidate it: a Jordan block adds a polynomial factor such as <img src="equations/inline-c8cd5ed07380.svg" alt="t e^{\lambda t}" align="middle" />, which still decays exponentially at any slightly slower rate when <img src="equations/inline-38b154d6fe0b.svg" alt="\operatorname{Re}\lambda&lt;0" align="middle" />.</p>

</details>
</td>
<td width="50%" valign="top">
<p>Evaluate T_j,D_j for each of our coexistence roots: D&lt;0 is saddle, D&gt;0,T&lt;0 sink, and D&gt;0,T&gt;0 source. Our eigenvalues are real when T²−4D≥0 and complex otherwise; D=0 or T=0,D&gt;0 leads to Slide 08.</p>
<details><summary><strong>Mathematical Details: 7.3 complete matched derivation</strong></summary>
<h6>Why do trace and determinant suffice?</h6>
<p>Write</p>
<p><img src="equations/math-7da419c0b720.svg" alt="J_j=\begin{pmatrix}a&amp;b\\c&amp;d_0\end{pmatrix}."></p>
<p>Here <img src="equations/inline-86bc40a9dfa0.svg" alt="d_0" align="middle" /> is a matrix entry, not the mortality parameter. Then</p>
<p><img src="equations/math-f9eca28365b9.svg" alt="\begin{aligned} \det(\lambda I-J_j) &amp;=(\lambda-a)(\lambda-d_0)-bc\\ &amp;=\lambda^2-(a+d_0)\lambda+(ad_0-bc)\\ &amp;=\lambda^2-T_j\lambda+D_j. \end{aligned}"></p>
<p>It follows that</p>
<p><img src="equations/math-3a2b02a235a6.svg" alt="\lambda_j^{\pm} =\frac{T_j\pm\sqrt{T_j^2-4D_j}}{2}, \qquad \lambda_j^++\lambda_j^-=T_j, \qquad \lambda_j^+\lambda_j^-=D_j."></p>
<p>• <strong><img src="equations/inline-c4171282aabd.svg" alt="D_j\lt 0" align="middle" />.</strong> The roots are real and have opposite signs. Equivalently, <img src="equations/inline-c963f38d55b0.svg" alt="T_j^2-4D_j\gt T_j^2" align="middle" />, so one root is positive and one is negative. The equilibrium is a saddle.</p>
<p>• <strong><img src="equations/inline-b61353984c90.svg" alt="D_j\gt 0" align="middle" />, <img src="equations/inline-733ad5a6a65c.svg" alt="T_j\lt 0" align="middle" />.</strong> If the eigenvalues are real, they have the same sign and a negative sum, so both are negative. If they are a complex conjugate pair, their common real part is <img src="equations/inline-8f7375043cc7.svg" alt="T_j/2\lt 0" align="middle" />. The equilibrium is a locally asymptotically stable sink.</p>
<p>• <strong><img src="equations/inline-b61353984c90.svg" alt="D_j\gt 0" align="middle" />, <img src="equations/inline-d330464f9150.svg" alt="T_j\gt 0" align="middle" />.</strong> The same argument gives positive real parts, so the equilibrium is a source.</p>
<h6>Node or focus?</h6>
<p>First check <img src="equations/inline-b61353984c90.svg" alt="D_j\gt 0" align="middle" /> and <img src="equations/inline-052c95dd063b.svg" alt="T_j\ne0" align="middle" />. Define the characteristic discriminant</p>
<p><img src="equations/math-9f2c12eba1ba.svg" alt="Q_j=T_j^2-4D_j."></p>
<p>This quantity is different from the cubic discriminant <img src="equations/inline-0161800ae8be.svg" alt="\Delta_P" align="middle" /> in Slide 05.</p>
<table><tbody><tr><td><img src="equations/inline-a05d3c840afe.svg" alt="Q_j" align="middle" /></td><td>Eigenvalues</td><td>Local type</td></tr><tr><td><img src="equations/inline-51a270dcbfc4.svg" alt="Q_j\gt 0" align="middle" /></td><td>Distinct real eigenvalues of the same sign</td><td>Node</td></tr><tr><td><img src="equations/inline-742afe0c7001.svg" alt="Q_j\lt 0" align="middle" /></td><td>A complex conjugate pair with nonzero real part</td><td>Focus</td></tr><tr><td><img src="equations/inline-484618d990f6.svg" alt="Q_j=0" align="middle" /></td><td>A repeated real eigenvalue <img src="equations/inline-e8ec1f9aedd7.svg" alt="T_j/2\ne0" align="middle" /></td><td>Repeated-eigenvalue node</td></tr></tbody></table>
<p>For this model, <img src="equations/inline-0ac39d8c5c3e.svg" alt="J_{12}=-ds/(eX_j)\ne0" align="middle" />. At <img src="equations/inline-484618d990f6.svg" alt="Q_j=0" align="middle" />, the matrix cannot equal the scalar matrix <img src="equations/inline-fbb6ed96142b.svg" alt="(T_j/2)I" align="middle" />, so there is only one independent eigendirection. The linear solution contains terms such as <img src="equations/inline-a7fc279384c0.svg" alt="t e^{(T_j/2)t}" align="middle" />, but the sign of the exponential rate still determines decay or growth.</p>
<p><strong>A repeated eigenvalue does not imply a nonhyperbolic equilibrium.</strong> Linearisation still determines stability when the common real part is nonzero. The issue in Slide 08 is a zero real part.</p>
<h6>What does linearisation guarantee?</h6>
<p>Writing <img src="equations/inline-232569b971e3.svg" alt="\xi=(u,v)^{\mathsf T}" align="middle" />, the original system near the equilibrium is</p>
<p><img src="equations/math-eef99437deba.svg" alt="\dot\xi=J_j\xi+R(\xi),\qquad R(\xi)=O(\lVert\xi\rVert^2)."></p>
<p>If all eigenvalues have negative real parts, sufficiently small nonlinear terms preserve local asymptotic stability. A positive real part implies instability. For the hyperbolic cases on this page, these results give the sink, source and saddle classification.</p>
<p>This remains a local conclusion. A saddle has attracting directions, but every sufficiently small neighbourhood also contains trajectories that leave it; the equilibrium is therefore unstable.</p>
</details>
</td>
</tr></tbody>
</table>

### 7.4 · Check the classification in an original-parameter example

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), a source-table parameter recalculation.</strong> Entry-by-entry Jacobian, eigenvalues and independent cubic-slope determinant check.</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>Recompute the source equations numerically</h4>
<p><strong>Haque (2011), Table 7, Eqs. (3.1)–(3.2), and §3.2.</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">Paper</a>. As an independent worked example, choose <img src="equations/inline-514e56edc509.svg" alt="k=100,m=20" align="middle" /> within the ranges in source Table 7 and use its other listed parameter values:</p>
<p><img src="equations/math-4a87afa96338.svg" alt="(r,k,a,b,c,e,d,h,m)=(0.806,100,15,16,17,0.333,0.3,0.01,20)." /></p>
<p>Every value below is recalculated from these source-model inputs.</p>
<h4>Step 1: find and filter the cubic roots</h4>
<p><img src="equations/math-58499ef26d2d.svg" alt="\mathcal C(z)=2.93709888z^3+21.68857152z^2-348.00377418z-962.2873494." /></p>
<p>Its roots are approximately <img src="equations/inline-88478488204d.svg" alt="-14.129094,-2.506519,9.251261" align="middle" />, of which only the last is positive. The denominator <img src="equations/inline-7adc6ad39ac8.svg" alt="M=2.16-0.15z" align="middle" /> requires <img src="equations/inline-40c7d9b6cc0e.svg" alt="0&lt;z&lt;14.4" align="middle" />. Reconstruction gives</p>
<p><img src="equations/math-88513588303c.svg" alt="Y=9.251260741,\qquad X=83.868425094." /></p>
<h4>Step 2: evaluate every source Jacobian entry</h4>
<p>First calculate <img src="equations/inline-d9f7a42e68bb.svg" alt="Q_*=15X+16Y+17" align="middle" />. Then</p>
<p><img src="equations/math-bdb07b2dce2a.svg" alt="\begin{aligned}
J_{11}&amp;=-0.806X/100+300XY/Q_*^2\approx-0.5610365265,\\
J_{12}&amp;=-20X(15X+17)/Q_*^2\approx-1.0561106937,\\
J_{21}&amp;=6.66Y(16Y+17)/Q_*^2\approx0.0050208122,\\
J_{22}&amp;=-106.56XY/Q_*^2-0.01Y\approx-0.1333403538.
\end{aligned}" /></p>
<p>The constants <img src="equations/inline-71c883768049.svg" alt="300=am" align="middle" />, <img src="equations/inline-fd8b2ec426c5.svg" alt="6.66=em" align="middle" />, and <img src="equations/inline-650790cbab29.svg" alt="106.56=ebm" align="middle" /> make the conversion and interference factors checkable.</p>
<h4>Step 3: calculate the spectrum</h4>
<p><img src="equations/math-3a54c364eb2a.svg" alt="T\approx-0.6943768803,\qquad D\approx0.0801113424," /></p>
<p><img src="equations/math-c1d330cd4203.svg" alt="T^2-4D\approx0.1617138825&gt;0," /></p>
<p><img src="equations/math-d9590fed29ae.svg" alt="\lambda_1\approx-0.5482567634,\qquad\lambda_2\approx-0.1461201169." /></p>
<p>Two distinct negative real eigenvalues give a locally attracting node.</p>
<h4>Step 4: independently check the determinant using the cubic slope</h4>
<p><img src="equations/math-eff7ac8ef5fb.svg" alt="\mathcal C&#x27;(Y)=3(2.93709888)Y^2+2(21.68857152)Y-348.00377418
\approx807.411581169." /></p>
<p>The positive factor in 7.2 is</p>
<p><img src="equations/math-e5ef1e311c29.svg" alt="\frac{Y(d+hY)}{ke^2m(bY+c)}\approx0.0000992199570." /></p>
<p>Their product is <img src="equations/inline-350f0484fd56.svg" alt="0.0801113424" align="middle" />, matching the direct matrix determinant.</p>
<h4>Step 5: distinguish a sufficient bound from the actual classification</h4>
<p>The source sufficient bound is <img src="equations/inline-6ce9988bb7ab.svg" alt="m^{[g]}=rbc/(ak)\approx0.146154667" align="middle" />. Although <img src="equations/inline-c3607eb55f4d.svg" alt="m=20" align="middle" /> does not satisfy it, the actual matrix gives a stable node. Failure of a sufficient estimate does not imply instability. The three-equilibrium calculation in our right column likewise evaluates each actual trace and determinant.</p>

</details>
</td>
<td width="50%" valign="top">
<p>At m=73/6, calculate all three feasible coexistence roots and evaluate T_j,D_j: the middle is a saddle, the low-density outer point repelling, and the high-density outer point attracting. The expanded model calculation retains exact roots, traces, determinants, eigenvalues and plotting code, demonstrating that outer D&gt;0 alone does not ensure a sink.</p>
<details><summary><strong>Mathematical Details: 7.4 complete matched derivation</strong></summary>
<p>Use the parameter family from Slide 06 and choose <img src="equations/inline-35fd37936641.svg" alt="m=73/6" align="middle" /> between its two folds:</p>
<p><img src="equations/math-682c4eca17af.svg" alt="(r,k,\alpha,\beta,e,d) =\left(\frac{17}{3},\frac{17}{3},1,\frac83,1,1\right), \qquad m=\frac{73}{6}."></p>
<p>Then</p>
<p><img src="equations/math-d3c7bbd8af37.svg" alt="s=\frac{16}{73},\qquad P(X)=X^3-\frac{14}{3}X^2+\frac{13}{2}X-\frac83,"></p>
<p><img src="equations/math-a220df09de00.svg" alt="Y=\frac{73}{6}X-\frac83, \qquad f'(X)=\frac{14}{3}-2X."></p>
<p>Find the three real roots, substitute each into <img src="equations/inline-18f5384d58bc.svg" alt="Y" align="middle" />, <img src="equations/inline-e632b7095b0b.svg" alt="T" align="middle" /> and <img src="equations/inline-3f39d5c348e5.svg" alt="D" align="middle" />, and compute the eigenvalues. The table displays rounded results; the calculation uses the unrounded roots.</p>
<table><tbody><tr><td>Equilibrium</td><td><img src="equations/inline-2a1409e6c836.svg" alt="X_j" align="middle" /></td><td><img src="equations/inline-27bd33e3fbb9.svg" alt="Y_j" align="middle" /></td><td><img src="equations/inline-d4eaf8258978.svg" alt="P&#x27;(X_j)" align="middle" /></td></tr><tr><td><img src="equations/inline-4b3bf73cd9ab.svg" alt="E^{(1)}" align="middle" /></td><td>0.745653</td><td>6.405440</td><td>1.208569</td></tr><tr><td><img src="equations/inline-1b3b4a74941d.svg" alt="E^{(2)}" align="middle" /></td><td>1.443494</td><td>14.895848</td><td>−0.721586</td></tr><tr><td><img src="equations/inline-39b02f4cbf12.svg" alt="E^{(3)}" align="middle" /></td><td>2.477520</td><td>27.476490</td><td>1.790795</td></tr></tbody></table>
<p>Here <img src="equations/inline-a21758b1f2df.svg" alt="E^{(j)}" align="middle" /> indexes the coexistence roots in increasing order, separately from the boundary-equilibrium names in Slide 03.</p>
<table><tbody><tr><td>Equilibrium</td><td><img src="equations/inline-b48a351441ab.svg" alt="T_j" align="middle" /></td><td><img src="equations/inline-b1670fb43275.svg" alt="D_j" align="middle" /></td><td>Classification</td></tr><tr><td><img src="equations/inline-4b3bf73cd9ab.svg" alt="E^{(1)}" align="middle" /></td><td>1.661658</td><td>0.853321</td><td>Repelling focus</td></tr><tr><td><img src="equations/inline-1b3b4a74941d.svg" alt="E^{(2)}" align="middle" /></td><td>1.720794</td><td>−0.612022</td><td>Saddle</td></tr><tr><td><img src="equations/inline-39b02f4cbf12.svg" alt="E^{(3)}" align="middle" /></td><td>−1.625983</td><td>1.632369</td><td>Attracting focus</td></tr></tbody></table>
<p>The corresponding eigenvalues are</p>
<p><img src="equations/math-8b7ea7a9911e.svg" alt="\begin{aligned} E^{(1)}:&amp;\quad 0.830829\pm0.403787\,i,\\ E^{(2)}:&amp;\quad 2.023283,\;-0.302489,\\ E^{(3)}:&amp;\quad -0.812991\pm0.985603\,i. \end{aligned}"></p>
<p>Both outer roots have positive slopes, yet the low-density equilibrium repels while the high-density equilibrium attracts. Their traces distinguish these outcomes. There are not two stable equilibria in this example: three equilibria alone do not guarantee bistability.</p>
<p><strong>Reproduce the figure and values.</strong> Use either standalone script: <a href="figures/root-slopes.py">root-slopes.py</a> or <a href="figures/root-slopes-zh.py">root-slopes-zh.py</a>. Install <code>numpy</code>, <code>matplotlib</code> and a Chinese font such as Noto Sans CJK, then run:</p>
<pre><code>
python root-slopes.py
</code></pre>
<p>The script prints the numerical values and generates <code>root-slopes.svg</code> and <code>root-slopes-zh.svg</code>. Running the Chinese companion script generates the same pair. The curve comes directly from the stated polynomial, and each short tangent uses its actual derivative. The script also checks that the determinant computed from the matrix agrees with the root-slope identity.</p>
</details>
</td>
</tr></tbody>
</table>

### 7.5 · State the scope of the criterion

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), Lemma 3.2.3(i)–(iv).</strong> Trace range, critical spectra, third-order expansion and the separate Dulac calculation.</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>How does the source separate stable regions, critical points and global conclusions?</h4>
<p><strong>Haque (2011), §3.1.3, Lemma 3.2.3(i)–(iv), Eq. (3.7), printed pp. 3–5.</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">Paper</a>. We use the source trace and determinant to identify which calculations linearization completes and which require further work.</p>
<h4>Step 1: find a range where the source trace is negative</h4>
<p><img src="equations/math-1920463a1d4e.svg" alt="T=-\frac{rX}k+\frac{mXY(a-eb)}{Q_*^2}-hY." /></p>
<p>If <img src="equations/inline-0ed0ccd6a9db.svg" alt="a\le eb" align="middle" />, the trace is strictly negative. An additional <img src="equations/inline-d45123816b8e.svg" alt="D&gt;0" align="middle" /> makes the equilibrium a sink; if <img src="equations/inline-7d857db4f9d6.svg" alt="D&lt;0" align="middle" /> it is still a saddle. The condition on <img src="equations/inline-3a7494d19787.svg" alt="a-eb" align="middle" /> controls the trace only.</p>
<p>For <img src="equations/inline-f99f23b3531d.svg" alt="a&gt;eb" align="middle" />, the positive middle term can balance the negative terms. Setting <img src="equations/inline-e30c674dbe7d.svg" alt="T=0" align="middle" /> gives the source candidate Hopf relation:</p>
<p><img src="equations/math-49eac7c52d71.svg" alt="\frac{mXY(a-eb)}{Q_*^2}=\frac{rX}k+hY," /></p>
<p><img src="equations/math-f728cd7d6de5.svg" alt="m=\frac{(rX+hkY)Q_*^2}{kXY(a-eb)}." /></p>
<p>The coordinates <img src="equations/inline-8e18362ff3f5.svg" alt="X,Y" align="middle" /> depend on the parameters, so this relation must be solved together with both equilibrium equations.</p>
<h4>Step 2: solve the two zero-real-part spectral cases</h4>
<p>For <img src="equations/inline-e7e45e952d4a.svg" alt="D=0" align="middle" />, the characteristic equation is <img src="equations/inline-331060adc69b.svg" alt="\lambda(\lambda-T)=0" align="middle" />. Lemma 3.2.3(iii) then examines eigenvector projections and nonlinear quadratic terms to test for a fold.</p>
<p>For <img src="equations/inline-2d2b7da63708.svg" alt="T=0,D&gt;0" align="middle" />,</p>
<p><img src="equations/math-c3a29a274a64.svg" alt="\lambda^2+D=0\quad\Longrightarrow\quad\lambda_\pm=\pm i\sqrt D." /></p>
<p>The linear exponential envelope neither grows nor decays. In Lemma 3.2.3(iv), the source shifts the equilibrium to the origin and writes its third-order expansion, Eq. (3.7):</p>
<p><img src="equations/math-13c95ca49689.svg" alt="\dot u=\sum_{1\le i+j\le3}a_{ij}u^iv^j+O(\|(u,v)\|^4),\qquad
\dot v=\sum_{1\le i+j\le3}b_{ij}u^iv^j+O(\|(u,v)\|^4)." /></p>
<p>Here <img src="equations/inline-8d52415a9794.svg" alt="a_{ij}=(\partial_x^i\partial_y^jF_1)(E_*)/(i!j!)" align="middle" />, and similarly for <img src="equations/inline-b7b4d4f8db80.svg" alt="b_{ij}" align="middle" />. The first Lyapunov coefficient uses these actual quadratic and cubic derivatives. Parameter crossing must also be checked along the real equilibrium branch.</p>
<h4>Step 3: identify the separate global calculation</h4>
<p>Lemma 3.2.3(ii) uses <img src="equations/inline-59db745fcec7.svg" alt="B_1=1/(xy)" align="middle" />. Direct differentiation of the source equations gives</p>
<p><img src="equations/math-bcd7f5c5dafc.svg" alt="B_1F_1=\frac r y(1-x/k)-\frac m Q,\qquad
B_1F_2=\frac{em}Q-\frac d x-\frac{hy}x," /></p>
<p><img src="equations/math-80483533a54e.svg" alt="\partial_x(B_1F_1)+\partial_y(B_1F_2)
=-\frac r{ky}+\frac{m(a-eb)}{Q^2}-\frac h x." /></p>
<p>For <img src="equations/inline-0ed0ccd6a9db.svg" alt="a\le eb" align="middle" /> this is strictly negative and excludes positive periodic orbits. The source combines this extra global argument with permanence and local stability. A single Jacobian calculation does not contain this step.</p>
<p>Our right column follows the same distinction: P7 classifies the local spectrum, P8 analyses nonhyperbolic directions, and later pages add global arguments. The scope of each result is determined by its actual calculations.</p>
<h4>Source example: the same zero eigenvalue gives three different outcomes</h4>
<p><strong>Megretski, Lecture 8, Example 8.2, p. 2</strong>, provides the actual scalar equation</p>
<p><img src="equations/math-bce6f37fed1a.svg" alt="\dot z=\alpha z+\beta z^3." /></p>
<p>Here <img src="equations/inline-99839e6e8a30.svg" alt="\alpha,\beta" align="middle" /> are the lecture's coefficients, not our population parameters. At <img src="equations/inline-25417ad19824.svg" alt="z=0" align="middle" />, the Jacobian is <img src="equations/inline-7b2b10641b18.svg" alt="A=\alpha" align="middle" />. Theorem 8.1 gives exponential attraction for <img src="equations/inline-48be07cac675.svg" alt="\alpha&lt;0" align="middle" /> and instability for <img src="equations/inline-bfec8edd5df0.svg" alt="\alpha&gt;0" align="middle" />. At <img src="equations/inline-e473b453e391.svg" alt="\alpha=0" align="middle" /> the lecture distinguishes the signs of <img src="equations/inline-f3f3804480e8.svg" alt="\beta" align="middle" />; the explicit solutions below fill in that calculation:</p>
<p><img src="equations/math-a916e3732d92.svg" alt="\frac{d}{dt}(z^{-2})=-2\beta,\qquad
z(t)=\frac{z_0}{\sqrt{1-2\beta z_0^2t}}\quad(z_0\ne0)." /></p>
<p>For <img src="equations/inline-50df9d7f10d7.svg" alt="\beta&lt;0" align="middle" />, <img src="equations/inline-26b2722f071a.svg" alt="|z(t)|" align="middle" /> decreases to zero like <img src="equations/inline-f14c0fef09af.svg" alt="t^{-1/2}" align="middle" />, proving asymptotic stability with algebraic rather than exponential decay. For <img src="equations/inline-60b4b332f2da.svg" alt="\beta&gt;0" align="middle" />, every nonzero sufficiently small start leaves a fixed small neighbourhood in finite time, proving instability. For <img src="equations/inline-9b7b364de4bf.svg" alt="\beta=0" align="middle" />, every solution is constant, giving stability without asymptotic attraction. All three cases have the same zero linear eigenvalue. This is a calculation on the lecture's own model and directly explains why the zero-real-part cases in the right column require P8's nonlinear work.</p>

</details>
</td>
<td width="50%" valign="top">
<p>Use f'(X) and the equilibrium identities to obtain sufficient conditions for negative T; then classify each D&gt;0 root as sink/source. P7 proves the middle saddle; P8 handles D=0 and T=0,D&gt;0; P12 establishes global convergence only with additional hypotheses.</p>
<details><summary><strong>Mathematical Details: 7.5 complete matched derivation</strong></summary>
<h6>When is the trace automatically negative?</h6>
<p>First restrict attention to <img src="equations/inline-b61353984c90.svg" alt="D_j\gt 0" align="middle" />. The trace is</p>
<p><img src="equations/math-2398b19d605c.svg" alt="T_j=X_jf'(X_j)-d\frac{X_j-s}{X_j}."></p>
<p>The second term is strictly negative. The per capita prey-growth function <img src="equations/inline-252f10c83610.svg" alt="f" align="middle" /> reaches its maximum at</p>
<p><img src="equations/math-5dc680d328e1.svg" alt="x_p=\frac{k-1/\alpha}{2}."></p>
<p>If <img src="equations/inline-2829e8b28acd.svg" alt="X_j\ge x_p" align="middle" />, then <img src="equations/inline-c38063cb144a.svg" alt="f&#x27;(X_j)\le0" align="middle" />, so <img src="equations/inline-733ad5a6a65c.svg" alt="T_j\lt 0" align="middle" /> and the equilibrium is a hyperbolic sink. If <img src="equations/inline-855f1c250cfc.svg" alt="s\lt X_j\lt x_p" align="middle" />, positive prey feedback competes with the negative predator diagonal term:</p>
<p><img src="equations/math-adfd1c5716a7.svg" alt="\begin{aligned} T_j&lt;0 &amp;\iff d&gt;\frac{X_j^2f'(X_j)}{X_j-s},\\ T_j&gt;0 &amp;\iff d&lt;\frac{X_j^2f'(X_j)}{X_j-s}. \end{aligned}"></p>
<p>Equality gives zero trace. This is a <strong>pointwise test at a specified equilibrium and parameter vector</strong>. When <img src="equations/inline-18ac3e7343f0.svg" alt="d" align="middle" /> varies, both <img src="equations/inline-2a1409e6c836.svg" alt="X_j" align="middle" /> and <img src="equations/inline-043a718774c5.svg" alt="s" align="middle" /> generally vary as well; the right-hand side is not a constant threshold independent of <img src="equations/inline-18ac3e7343f0.svg" alt="d" align="middle" />.</p>
<h6>Which cases belong to Slide 08?</h6>
<p><strong>A repeated root has zero determinant.</strong> If <img src="equations/inline-b19de9f54435.svg" alt="P&#x27;(z)=0" align="middle" />, then</p>
<p><img src="equations/math-3751ebc64b9b.svg" alt="D=0,\qquad \lambda_1=0,\quad\lambda_2=T."></p>
<p>The linear term does not resolve attraction or repulsion in the zero-eigenvalue direction. If <img src="equations/inline-19730db3e4cb.svg" alt="T\gt 0" align="middle" />, the positive eigenvalue already establishes instability, although nonlinear terms are still needed to describe the critical direction. If <img src="equations/inline-c9a3345d0b97.svg" alt="T\le0" align="middle" />, these eigenvalues alone do not complete the stability classification either.</p>
<p><strong>Positive determinant and zero trace give purely imaginary eigenvalues.</strong> If <img src="equations/inline-7b353b9931a9.svg" alt="D\gt 0,T=0" align="middle" />, then</p>
<p><img src="equations/math-c6b3c7c5aa6f.svg" alt="\lambda_{1,2}=\pm i\sqrt D."></p>
<p>The linear system has critical oscillatory behaviour, but the nonlinear system may attract or repel nearby trajectories. Slide 08 examines the first nonzero nonlinear coefficient in the amplitude equation. Purely imaginary eigenvalues alone also do not establish a Hopf bifurcation; parameter-crossing conditions belong to the subsequent bifurcation analysis.</p>
<h6>Four useful distinctions for Q&amp;A</h6>
<p>• <strong>Existence and stability are separate questions.</strong> Slide 05 finds roots; Slide 07 studies disturbances near them.</p>
<p>• <strong>A positive cubic slope guarantees a positive determinant.</strong> It does not replace the trace test.</p>
<p>• <strong>A sink gives local attraction; permanence gives long-term separation from the extinction boundary.</strong> Permanence does not require convergence to one equilibrium.</p>
<p>• <strong>Repeated nonzero real eigenvalues can still be hyperbolic.</strong> Nonhyperbolicity concerns a zero real part, rather than equality of the eigenvalues.</p>
<h5>Sources and connections</h5>
<p>This page corresponds to Slide 07 of <img src="equations/inline-196472ec36af.svg" alt="MATH3082_Group_Presentation_v4.pdf" align="middle" /> and <strong>Theorem 3.3(i)</strong> of <a href="../references/report-v9/Report_Group2_v9.pdf">Report_Group2_v9.pdf</a>, with equations <strong>(3.13)</strong> (trace, determinant and eigenvalues), <strong>(3.26)</strong> (the coexistence Jacobian) and <strong>(3.27)</strong> (the trace in original parameters). These numbers have been checked against v9; earlier report versions may use different numbers. The figure uses the parameter family from report §4.2.1 and includes independent reproduction code on this page.</p>
<p><a href="../Detailed%20Explanation%20for%20Slide%2006/README_EN.md">Slide 06: creation and loss of equilibria through folds</a> · <a href="../Detailed%20Explanation%20for%20Slide%2008/README_EN.md">Slide 08: nonlinear analysis in zero-real-part directions</a> · <a href="../README.md">Contents</a></p>
<p><strong>Equation source:</strong> <a href="equations/source.json">complete LaTeX</a> · <a href="../scripts/render_equations.mjs">SVG renderer</a>. The vector formulas remain readable inside expanded notes.</p>
<p><strong>Report source:</strong> <a href="../references/report-v9/Report_Group2_v9.tex">Report_Group2_v9.tex</a> · <a href="../references/README.md">Source materials and reproduction</a></p>
</details>
</td>
</tr></tbody>
</table>



---

[Contents](../README_EN.md) · [Original report and source](../references/report-v9/README.md) · [Equation LaTeX](equations/source.json) · [Paired content source](literature.json) · [Source algebra and numerical checks](../Detailed%20Explanation%20for%20Slide%2003/verify_source_boundary.py)
