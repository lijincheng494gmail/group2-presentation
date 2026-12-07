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

**Read each row horizontally:** the cited mathematical operation on the left is immediately applied to our original-dimensional model on the right. Open the corresponding right cell for the preserved full derivation; generic theory is distinguished from the model-specific proof.

### 7.1 · Apply linearisation to this model

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/resources/lec8_6243_2003/">Megretski (2003), MIT 6.243J Lecture 8: Local Behavior at Equilibria</a></p><p>Megretski (MIT Lecture 8, Theorem 8.1) uses the Hurwitz spectrum of a Jacobian for local exponential stability, under the stated first-order approximation hypothesis.</p></td><td><strong>1. Substitution / result</strong><p>Our smooth F(x,y)=xf(x)−mxy/(β+y) and G(x,y)=y(emx/(β+y)−d) yield J_j from four partial derivatives at each coexistence equilibrium.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>Simplify the Jacobian with the equilibrium identities before analyzing the spectrum.</p></td><td><strong>2. Substitution / result</strong><p>Use emX/(β+Y)=d and f(X)=mY/(β+Y) to simplify J_j before computing T_j and D_j.</p><details><summary><strong>Mathematical Details: 7.1 complete matched derivation</strong></summary>
<h6>Start with the original system</h6>
<p>We keep the original state variables and time throughout, without nondimensionalisation. Write</p>
<p><img src="equations/math-f3b2c181cd88.svg" alt="\begin{aligned} F(x,y)&amp;=xf(x)-\frac{mxy}{\beta+y},\\ G(x,y)&amp;=y\left(\frac{emx}{\beta+y}-d\right),\\ f(x)&amp;=r(1-x/k)(1+\alpha x). \end{aligned}" /></p>
<p>All parameters are positive, and the report assumes the weak Allee condition <code>\alpha k\gt 1</code>. The Jacobian differentiates the vector field with respect to the state variables:</p>
<p><img src="equations/math-92f5e4cd6623.svg" alt="J(x,y)= \begin{pmatrix} F_x&amp;F_y\\G_x&amp;G_y \end{pmatrix}." /></p>
<p>The product and quotient rules give</p>
<p><img src="equations/math-64e6633cd165.svg" alt="\begin{aligned} F_x&amp;=f(x)+xf'(x)-\frac{my}{\beta+y},\\ F_y&amp;=-\frac{m\beta x}{(\beta+y)^2},\\ G_x&amp;=\frac{em y}{\beta+y},\\ G_y&amp;=\frac{em\beta x}{(\beta+y)^2}-d. \end" /></p>
<p>For example, <code>\partial_y[y/(\beta+y)]=\beta/(\beta+y)^2</code>, which explains the factor <code>\beta</code> in <code>F_y</code>.</p>
<h6>Use both equilibrium conditions</h6>
<p>At <code>E^{(j)}=(X_j,Y_j)</code> with <code>X_j,Y_j\gt 0</code>,</p>
<p><img src="equations/math-b0a4a963d4ed.svg" alt="\frac{emX_j}{\beta+Y_j}=d, \qquad f(X_j)=\frac{mY_j}{\beta+Y_j}." /></p>
<p>Setting <code>s=d\beta/(em)</code> gives</p>
<p><img src="equations/math-a5bfb2718496.svg" alt="\frac{\beta}{\beta+Y_j}=\frac{s}{X_j}, \qquad \frac{Y_j}{\beta+Y_j}=1-\frac{s}{X_j}." /></p>
<p>Simplify each entry separately:</p>
<p>• In <code>F_x</code>, the equilibrium growth term cancels the predation term, leaving <code>X_jf'(X_j)</code>.</p>
<p>• <code>F_y=-m\beta X_j/(emX_j/d)^2=-ds/(eX_j)</code>.</p>
<p>• <code>G_x=em(1-s/X_j)</code>.</p>
<p>• <code>G_y=d\beta/(\beta+Y_j)-d=-d(1-s/X_j)</code>.</p>
<p>Consequently,</p>
<p>![\boxed{ J_j= \begin{pmatrix} X_jf'(X_j)&amp;-\dfrac{ds}{eX_j}\\\[6pt\] em\left(1-\dfrac{s}{X_j}\right)&amp;-d\left(1-\dfrac{s}{X_j}\right) \end{pmatrix}.}](equations/math-43d7ab3d2d20.svg)</p>
<p>The upper-left entry describes the local feedback in the prey direction. The lower-right entry is negative. The off-diagonal entries are negative and positive, reflecting the negative effect of more predators on prey and the positive effect of more prey on predators. Stability depends on the full matrix, rather than any single entry.</p>
<h6>An explicit trace formula</h6>
<p>Adding the diagonal entries gives</p>
<p><img src="equations/math-16a276a87c9c.svg" alt="T_j=X_jf'(X_j)-d\left(1-\frac{s}{X_j}\right)." /></p>
<p>Since</p>
<p><img src="equations/math-d5a4f1f9dab0.svg" alt="f'(x)=r\left(\alpha-\frac1k-\frac{2\alpha x}{k}\right)," /></p>
<p>we can also write</p>
<p><img src="equations/math-33b03970d95d.svg" alt="\begin{aligned} T_j={}&amp;rX_j\left(\alpha-\frac1k-\frac{2\alpha X_j}{k}\right)\\ &amp;-d\left(1-\frac{d\beta}{emX_j}\right). \end{aligned}" /></p>
</details></td></tr>
</tbody>
</table>

### 7.2 · Connect the equilibrium polynomial to the determinant

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Mainul Haque (2011), Detailed Study of the Beddington–DeAngelis Predator–Prey Model</a></p><p>The equilibrium polynomial P(X)=0 comes from nullcline elimination; P'(X) measures its slope and must be related explicitly to the Jacobian determinant.</p></td><td><strong>1. Substitution / result</strong><p>Expanding det(J_j) and substituting P'=m−f(X)−Xf'(X) gives D_j=d(1−s/X_j)P'(X_j).</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>On feasible roots the prefactor is strictly positive; the determinant sign equals the slope sign, and three simple cubic roots have slopes +,−,+.</p></td><td><strong>2. Substitution / result</strong><p>Thus D₂&lt;0 forces the middle equilibrium to be a saddle. The outer determinants are positive, but their sink/source type still depends on T.</p><details><summary><strong>Mathematical Details: 7.2 complete matched derivation</strong></summary>
<h6>Step 1: expand the determinant</h6>
<p>Temporarily write <code>\theta_j=1-s/X_j\gt 0</code>. From the matrix in 7.1,</p>
<p><img src="equations/math-a0fa7fca9800.svg" alt="\begin{aligned} D_j &amp;=(X_jf'(X_j))(-d\theta_j) -\left(-\frac{ds}{eX_j}\right)(em\theta_j)\\ &amp;=-d\theta_jX_jf'(X_j)+\frac{dms}{X_j}\theta_j\\ &amp;=d\theta_j\left(\frac{ms}{" /></p>
<h6>Step 2: differentiate the equilibrium polynomial</h6>
<p>The parameters are fixed when differentiating with respect to <code>X</code>, so <code>s</code> is constant:</p>
<p><img src="equations/math-213b104ce019.svg" alt="P(X)=m(X-s)-Xf(X), \qquad P'(X)=m-f(X)-Xf'(X)." /></p>
<p>At a root <code>X_j</code>, the equation <code>P(X_j)=0</code> gives</p>
<p><img src="equations/math-18ed0e67eb80.svg" alt="f(X_j)=m\left(1-\frac{s}{X_j}\right)." /></p>
<p>Substitution yields</p>
<p><img src="equations/math-c08d08b0ca57.svg" alt="P'(X_j)=\frac{ms}{X_j}-X_jf'(X_j)." /></p>
<p>This is precisely the bracket in the determinant calculation. Hence</p>
<p><img src="equations/math-d5bf61d10889.svg" alt="\boxed{D_j=d\left(1-\frac{s}{X_j}\right)P'(X_j).}" /></p>
<p>Here <code>D_j</code> denotes the Jacobian determinant. It is different from the constant coefficient <code>D</code> in Slide 05's notation <code>AX^3+BX^2+CX+D</code>.</p>
<h6>Step 3: prove the positive–negative–positive slope pattern</h6>
<p>Let <code>X_1\lt X_2\lt X_3</code>, with leading coefficient <code>A=r\alpha/k\gt 0</code>. Then</p>
<p><img src="equations/math-c1af49cb3e32.svg" alt="P(X)=A(X-X_1)(X-X_2)(X-X_3)." /></p>
<p>At each root, only the differentiated factor associated with that root contributes:</p>
<p><img src="equations/math-5264cd32cf81.svg" alt="\begin{aligned} P'(X_1)&amp;=A(X_1-X_2)(X_1-X_3)&gt;0,\\ P'(X_2)&amp;=A(X_2-X_1)(X_2-X_3)&lt;0,\\ P'(X_3)&amp;=A(X_3-X_1)(X_3-X_2)&gt;0. \end{aligned}" /></p>
<p>Thus <code>D_2\lt 0</code>. Its two eigenvalues are real and have opposite signs, making the middle point a saddle. The inequalities <code>D_1,D_3\gt 0</code> exclude saddles at the outer points, but still allow sinks, sources or a zero-trace critical case.</p>
<h6>The other root configurations</h6>
<p><strong>A sole simple feasible root.</strong> Slide 05 gives <code>P(s)\lt 0\lt P(k)</code>. With just one root in this interval, the curve must cross from negative to positive. Simplicity excludes zero derivative, so <code>P'(X_j)\gt 0</code> and <code>D_j\gt 0</code>.</p>
<p><strong>A double root and a simple companion.</strong> If</p>
<p><img src="equations/math-e558eb150238.svg" alt="P(X)=A(X-z)^2(X-w),\qquad z\ne w," /></p>
<p>then</p>
<p><img src="equations/math-4fd2b0b72519.svg" alt="P'(w)=A(w-z)^2&gt;0." /></p>
<p>The simple equilibrium therefore has positive determinant. At the double root, <code>P'(z)=0</code> and the determinant is zero.</p>
<p><strong>A triple root.</strong> The factorisation <code>P(X)=A(X-z)^3</code> also gives <code>P'(z)=0</code>. Multiplicity identifies the need for Slide 08; <code>D=0</code> alone does not determine attraction or repulsion.</p>
</details></td></tr>
</tbody>
</table>

### 7.3 · Classify the hyperbolic cases with trace and determinant

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/resources/lec8_6243_2003/">Megretski (2003), MIT 6.243J Lecture 8: Local Behavior at Equilibria</a></p><p>For a 2×2 Jacobian, use λ²−Tλ+D=0, with T=tr J=λ₁+λ₂ and D=det J=λ₁λ₂.</p></td><td><strong>1. Substitution / result</strong><p>Evaluate T_j,D_j for each of our coexistence roots: D&lt;0 is saddle, D&gt;0,T&lt;0 sink, and D&gt;0,T&gt;0 source.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>To distinguish node and focus, check T²−4D; zero real-part eigenvalues require additional nonlinear analysis.</p></td><td><strong>2. Substitution / result</strong><p>Our eigenvalues are real when T²−4D≥0 and complex otherwise; D=0 or T=0,D&gt;0 leads to Slide 08.</p><details><summary><strong>Mathematical Details: 7.3 complete matched derivation</strong></summary>
<h6>Why do trace and determinant suffice?</h6>
<p>Write</p>
<p><img src="equations/math-7da419c0b720.svg" alt="J_j=\begin{pmatrix}a&amp;b\\c&amp;d_0\end{pmatrix}." /></p>
<p>Here <code>d_0</code> is a matrix entry, not the mortality parameter. Then</p>
<p><img src="equations/math-f9eca28365b9.svg" alt="\begin{aligned} \det(\lambda I-J_j) &amp;=(\lambda-a)(\lambda-d_0)-bc\\ &amp;=\lambda^2-(a+d_0)\lambda+(ad_0-bc)\\ &amp;=\lambda^2-T_j\lambda+D_j. \end{aligned}" /></p>
<p>It follows that</p>
<p><img src="equations/math-3a2b02a235a6.svg" alt="\lambda_j^{\pm} =\frac{T_j\pm\sqrt{T_j^2-4D_j}}{2}, \qquad \lambda_j^++\lambda_j^-=T_j, \qquad \lambda_j^+\lambda_j^-=D_j." /></p>
<p>• <strong><code>D_j\lt 0</code>.</strong> The roots are real and have opposite signs. Equivalently, <code>T_j^2-4D_j\gt T_j^2</code>, so one root is positive and one is negative. The equilibrium is a saddle.</p>
<p>• <strong><code>D_j\gt 0</code>, <code>T_j\lt 0</code>.</strong> If the eigenvalues are real, they have the same sign and a negative sum, so both are negative. If they are a complex conjugate pair, their common real part is <code>T_j/2\lt 0</code>. The equilibrium is a locally asymptotically stable sink.</p>
<p>• <strong><code>D_j\gt 0</code>, <code>T_j\gt 0</code>.</strong> The same argument gives positive real parts, so the equilibrium is a source.</p>
<h6>Node or focus?</h6>
<p>First check <code>D_j\gt 0</code> and <code>T_j\ne0</code>. Define the characteristic discriminant</p>
<p><img src="equations/math-9f2c12eba1ba.svg" alt="Q_j=T_j^2-4D_j." /></p>
<p>This quantity is different from the cubic discriminant <code>\Delta_P</code> in Slide 05.</p>
<table><tbody><tr><td><code>Q_j</code></td><td>Eigenvalues</td><td>Local type</td></tr><tr><td><code>Q_j\gt 0</code></td><td>Distinct real eigenvalues of the same sign</td><td>Node</td></tr><tr><td><code>Q_j\lt 0</code></td><td>A complex conjugate pair with nonzero real part</td><td>Focus</td></tr><tr><td><code>Q_j=0</code></td><td>A repeated real eigenvalue <code>T_j/2\ne0</code></td><td>Repeated-eigenvalue node</td></tr></tbody></table>
<p>For this model, <code>J_{12}=-ds/(eX_j)\ne0</code>. At <code>Q_j=0</code>, the matrix cannot equal the scalar matrix <code>(T_j/2)I</code>, so there is only one independent eigendirection. The linear solution contains terms such as <code>t e^{(T_j/2)t}</code>, but the sign of the exponential rate still determines decay or growth.</p>
<p><strong>A repeated eigenvalue does not imply a nonhyperbolic equilibrium.</strong> Linearisation still determines stability when the common real part is nonzero. The issue in Slide 08 is a zero real part.</p>
<h6>What does linearisation guarantee?</h6>
<p>Writing <code>\xi=(u,v)^{\mathsf T}</code>, the original system near the equilibrium is</p>
<p><img src="equations/math-eef99437deba.svg" alt="\dot\xi=J_j\xi+R(\xi),\qquad R(\xi)=O(\lVert\xi\rVert^2)." /></p>
<p>If all eigenvalues have negative real parts, sufficiently small nonlinear terms preserve local asymptotic stability. A positive real part implies instability. For the hyperbolic cases on this page, these results give the sink, source and saddle classification.</p>
<p>This remains a local conclusion. A saddle has attracting directions, but every sufficiently small neighbourhood also contains trajectories that leave it; the equilibrium is therefore unstable.</p>
</details></td></tr>
</tbody>
</table>

### 7.4 · Check the classification in an original-parameter example

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/resources/lec8_6243_2003/">Megretski (2003), MIT 6.243J Lecture 8: Local Behavior at Equilibria</a></p><p>A reproducible worked case fixes one parameter set, solves every feasible root, and tabulates T, D and the eigenvalue discriminant at each.</p></td><td><strong>1. Substitution / result</strong><p>At m=73/6, calculate all three feasible coexistence roots and evaluate T_j,D_j: the middle is a saddle, the low-density outer point repelling, and the high-density outer point attracting.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>The numerical case checks the analytic test; a finite collection of trajectories is not a proof for every parameter value.</p></td><td><strong>2. Substitution / result</strong><p>The expanded model calculation retains exact roots, traces, determinants, eigenvalues and plotting code, demonstrating that outer D&gt;0 alone does not ensure a sink.</p><details><summary><strong>Mathematical Details: 7.4 complete matched derivation</strong></summary>
<p>Use the parameter family from Slide 06 and choose <code>m=73/6</code> between its two folds:</p>
<p><img src="equations/math-682c4eca17af.svg" alt="(r,k,\alpha,\beta,e,d) =\left(\frac{17}{3},\frac{17}{3},1,\frac83,1,1\right), \qquad m=\frac{73}{6}." /></p>
<p>Then</p>
<p><img src="equations/math-d3c7bbd8af37.svg" alt="s=\frac{16}{73},\qquad P(X)=X^3-\frac{14}{3}X^2+\frac{13}{2}X-\frac83," /></p>
<p><img src="equations/math-a220df09de00.svg" alt="Y=\frac{73}{6}X-\frac83, \qquad f'(X)=\frac{14}{3}-2X." /></p>
<p>Find the three real roots, substitute each into <code>Y</code>, <code>T</code> and <code>D</code>, and compute the eigenvalues. The table displays rounded results; the calculation uses the unrounded roots.</p>
<table><tbody><tr><td>Equilibrium</td><td><code>X_j</code></td><td><code>Y_j</code></td><td><code>P'(X_j)</code></td></tr><tr><td><code>E^{(1)}</code></td><td>0.745653</td><td>6.405440</td><td>1.208569</td></tr><tr><td><code>E^{(2)}</code></td><td>1.443494</td><td>14.895848</td><td>−0.721586</td></tr><tr><td><code>E^{(3)}</code></td><td>2.477520</td><td>27.476490</td><td>1.790795</td></tr></tbody></table>
<p>Here <code>E^{(j)}</code> indexes the coexistence roots in increasing order, separately from the boundary-equilibrium names in Slide 03.</p>
<table><tbody><tr><td>Equilibrium</td><td><code>T_j</code></td><td><code>D_j</code></td><td>Classification</td></tr><tr><td><code>E^{(1)}</code></td><td>1.661658</td><td>0.853321</td><td>Repelling focus</td></tr><tr><td><code>E^{(2)}</code></td><td>1.720794</td><td>−0.612022</td><td>Saddle</td></tr><tr><td><code>E^{(3)}</code></td><td>−1.625983</td><td>1.632369</td><td>Attracting focus</td></tr></tbody></table>
<p>The corresponding eigenvalues are</p>
<p><img src="equations/math-8b7ea7a9911e.svg" alt="\begin{aligned} E^{(1)}:&amp;\quad 0.830829\pm0.403787\,i,\\ E^{(2)}:&amp;\quad 2.023283,\;-0.302489,\\ E^{(3)}:&amp;\quad -0.812991\pm0.985603\,i. \end{aligned}" /></p>
<p>Both outer roots have positive slopes, yet the low-density equilibrium repels while the high-density equilibrium attracts. Their traces distinguish these outcomes. There are not two stable equilibria in this example: three equilibria alone do not guarantee bistability.</p>
<p><strong>Reproduce the figure and values.</strong> Use either standalone script: <a href="figures/root-slopes.py">root-slopes.py</a> or <a href="figures/root-slopes-zh.py">root-slopes-zh.py</a>. Install <code>numpy</code>, <code>matplotlib</code> and a Chinese font such as Noto Sans CJK, then run:</p>
<pre><code>
python root-slopes.py
</code></pre>
<p>The script prints the numerical values and generates <code>root-slopes.svg</code> and <code>root-slopes-zh.svg</code>. Running the Chinese companion script generates the same pair. The curve comes directly from the stated polynomial, and each short tangent uses its actual derivative. The script also checks that the determinant computed from the matrix agrees with the root-slope identity.</p>
</details></td></tr>
</tbody>
</table>

### 7.5 · State the scope of the criterion

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://radon.mat.univie.ac.at/~gerald/ftp/book-ode/">Teschl (2012), Ordinary Differential Equations and Dynamical Systems</a></p><p>Hyperbolic spectral tests are local: zero real-part eigenvalues require higher-order analysis, while global convergence requires separate arguments.</p></td><td><strong>1. Substitution / result</strong><p>Use f'(X) and the equilibrium identities to obtain sufficient conditions for negative T; then classify each D&gt;0 root as sink/source.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>Keep the analytical levels separate: root count → local stability → nonhyperbolic criticality → global attraction.</p></td><td><strong>2. Substitution / result</strong><p>P7 proves the middle saddle; P8 handles D=0 and T=0,D&gt;0; P12 establishes global convergence only with additional hypotheses.</p><details><summary><strong>Mathematical Details: 7.5 complete matched derivation</strong></summary>
<h6>When is the trace automatically negative?</h6>
<p>First restrict attention to <code>D_j\gt 0</code>. The trace is</p>
<p><img src="equations/math-2398b19d605c.svg" alt="T_j=X_jf'(X_j)-d\frac{X_j-s}{X_j}." /></p>
<p>The second term is strictly negative. The per capita prey-growth function <code>f</code> reaches its maximum at</p>
<p><img src="equations/math-5dc680d328e1.svg" alt="x_p=\frac{k-1/\alpha}{2}." /></p>
<p>If <code>X_j\ge x_p</code>, then <code>f'(X_j)\le0</code>, so <code>T_j\lt 0</code> and the equilibrium is a hyperbolic sink. If <code>s\lt X_j\lt x_p</code>, positive prey feedback competes with the negative predator diagonal term:</p>
<p><img src="equations/math-adfd1c5716a7.svg" alt="\begin{aligned} T_j&lt;0 &amp;\iff d&gt;\frac{X_j^2f'(X_j)}{X_j-s},\\ T_j&gt;0 &amp;\iff d&lt;\frac{X_j^2f'(X_j)}{X_j-s}. \end{aligned}" /></p>
<p>Equality gives zero trace. This is a <strong>pointwise test at a specified equilibrium and parameter vector</strong>. When <code>d</code> varies, both <code>X_j</code> and <code>s</code> generally vary as well; the right-hand side is not a constant threshold independent of <code>d</code>.</p>
<h6>Which cases belong to Slide 08?</h6>
<p><strong>A repeated root has zero determinant.</strong> If <code>P'(z)=0</code>, then</p>
<p><img src="equations/math-3751ebc64b9b.svg" alt="D=0,\qquad \lambda_1=0,\quad\lambda_2=T." /></p>
<p>The linear term does not resolve attraction or repulsion in the zero-eigenvalue direction. If <code>T\gt 0</code>, the positive eigenvalue already establishes instability, although nonlinear terms are still needed to describe the critical direction. If <code>T\le0</code>, these eigenvalues alone do not complete the stability classification either.</p>
<p><strong>Positive determinant and zero trace give purely imaginary eigenvalues.</strong> If <code>D\gt 0,T=0</code>, then</p>
<p><img src="equations/math-c6b3c7c5aa6f.svg" alt="\lambda_{1,2}=\pm i\sqrt D." /></p>
<p>The linear system has critical oscillatory behaviour, but the nonlinear system may attract or repel nearby trajectories. Slide 08 examines the first nonzero nonlinear coefficient in the amplitude equation. Purely imaginary eigenvalues alone also do not establish a Hopf bifurcation; parameter-crossing conditions belong to the subsequent bifurcation analysis.</p>
<h6>Four useful distinctions for Q&amp;A</h6>
<p>• <strong>Existence and stability are separate questions.</strong> Slide 05 finds roots; Slide 07 studies disturbances near them.</p>
<p>• <strong>A positive cubic slope guarantees a positive determinant.</strong> It does not replace the trace test.</p>
<p>• <strong>A sink gives local attraction; permanence gives long-term separation from the extinction boundary.</strong> Permanence does not require convergence to one equilibrium.</p>
<p>• <strong>Repeated nonzero real eigenvalues can still be hyperbolic.</strong> Nonhyperbolicity concerns a zero real part, rather than equality of the eigenvalues.</p>
<h5>Sources and connections</h5>
<p>This page corresponds to Slide 07 of <code>MATH3082_Group_Presentation_v4.pdf</code> and <strong>Theorem 3.3(i)</strong> of <a href="../references/report-v9/Report_Group2_v9.pdf">Report_Group2_v9.pdf</a>, with equations <strong>(3.13)</strong> (trace, determinant and eigenvalues), <strong>(3.26)</strong> (the coexistence Jacobian) and <strong>(3.27)</strong> (the trace in original parameters). These numbers have been checked against v9; earlier report versions may use different numbers. The figure uses the parameter family from report §4.2.1 and includes independent reproduction code on this page.</p>
<p><a href="../Detailed%20Explanation%20for%20Slide%2006/README_EN.md">Slide 06: creation and loss of equilibria through folds</a> · <a href="../Detailed%20Explanation%20for%20Slide%2008/README_EN.md">Slide 08: nonlinear analysis in zero-real-part directions</a> · <a href="../README.md">Contents</a></p>
<p><strong>Equation source:</strong> <a href="equations/source.json">complete LaTeX</a> · <a href="../scripts/render_equations.mjs">SVG renderer</a>. The vector formulas remain readable inside expanded notes.</p>
<p><strong>Report source:</strong> <a href="../references/report-v9/Report_Group2_v9.tex">Report_Group2_v9.tex</a> · <a href="../references/README.md">Source materials and reproduction</a></p>
</details></td></tr>
</tbody>
</table>

