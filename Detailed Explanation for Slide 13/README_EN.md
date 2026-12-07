[Back to index](../README_EN.md) · [中文](README.md) · **English**

[Previous: Slide 12](../Detailed%20Explanation%20for%20Slide%2012/README_EN.md) · [Next: Slide 14](../Detailed%20Explanation%20for%20Slide%2014/README_EN.md)

# Slide 13 — Which initial states approach each of two stable coexistence states?

> Two Basins of Attraction in Case A

## 01 — Mathematical Questions

- If the same parameters admit two attracting coexistence equilibria, which one does a given trajectory approach?
- What is the dashed curve through the saddle, and why does it separate the outcomes?
- How do we exclude additional long-term outcomes such as periodic oscillations?

## 02 — Main Results

A **basin of attraction** consists of all initial states that eventually approach a specified attracting equilibrium. The **stable manifold of a saddle** consists of initial states that approach the saddle; in this planar problem it is a curve with no two-dimensional interior.

Fix the report's Case A parameters:

![Mathematical formula](equations/math-2a7355bc1c5f.svg)

| Equilibrium | Coordinates | Local type |
| --- | --- | --- |
| $`E_L`$: low-density coexistence | $`(1/20,38/11)`$ | Attracting focus |
| $`E_S`$: middle coexistence | $`(3/20,136/11)`$ | Saddle |
| $`E_H`$: high-density coexistence | $`(11/20,48)`$ | Attracting focus |

These parameters satisfy

![Mathematical formula](equations/math-a9ac48e62623.svg)

Together with the three-equilibrium structure, this strict inequality excludes periodic orbits and saddle loops. The resulting classification of the positive quadrant is

![Mathematical formula](equations/math-c8cbdbede9d3.svg)

The symbol $`\dot\cup`$ means a disjoint union; $`\partial_\Omega`$ means the boundary relative to the positive quadrant. The two sides approach the two sinks, and points on the boundary approach the saddle.

![The saddle stable manifold and two different destinations in Case A](figures/two-basins-en.svg)

**Reading the figure:** the left axes give the current population densities. The dashed curve is the numerically computed $`W^s(E_S)`$; solid curves are trajectories. A piecewise logarithmic vertical scale displays both low and high predator densities; the values remain the original densities. The right panel shows the prey density of the same two solutions against original time. At fixed $`y_0=4`$, $`x_0=0.12`$ approaches $`E_L`$, while $`x_0=0.24`$ approaches $`E_H`$.

## 03 — Literature & Mathematical Analysis

Both columns provide self-contained calculations. The left identifies the source location and expands its equations, proof steps, and intermediate algebra; the right retains the full derivation for our original model. Open the mathematical details on both sides to read them together.

### 13.1 Establish two sinks and one saddle

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Teschl, §9.2, Problem 9.5 (Duffing equation), p. 261; linear stability in §9.1</strong>: <a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=272">author's text</a>. The source supplies the equation and asks for its equilibrium classification. The requested Jacobian and eigenvalue calculations are supplied here, alongside the corresponding Case A calculations.</p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>1. The equation in the source.</strong> Problem 9.5 states
<img src="equations/math-ccfcfdebc7d7.svg" alt="\ddot u=-\delta\dot u+u-u^3,\qquad\delta\ge0." />
For comparison with two sinks and a saddle, take its <img src="equations/inline-28c5f4f559bc.svg" alt="\delta&gt;0" align="middle" /> case. With <img src="equations/inline-ed8bbbce4e30.svg" alt="v=\dot u" align="middle" />,
<img src="equations/math-9f6ec0aa5e51.svg" alt="\dot u=v,\qquad\dot v=u-u^3-\delta v." />
The steps below solve the calculation requested by the source exercise. This Duffing system remains distinct from our ecological model.</p>
<p><strong>2. Find all equilibria.</strong> Both components vanish precisely when
<img src="equations/math-b29858a888ec.svg" alt="v=0,\qquad u-u^3=u(1-u)(1+u)=0." />
Hence the three equilibria are
<img src="equations/math-60325b5f99d8.svg" alt="Q_- =(-1,0),\qquad Q_0=(0,0),\qquad Q_+=(1,0)." />
This determines their positions, not their stability.</p>
<p><strong>3. Differentiate the source vector field.</strong> Its four derivatives are <img src="equations/inline-180c0616c841.svg" alt="0,1,1-3u^2,-\delta" align="middle" />, giving
<img src="equations/math-81beb73cbdc1.svg" alt="J_D(u,v)=\begin{pmatrix}0&amp;1\\1-3u^2&amp;-\delta\end{pmatrix}." />
At the middle equilibrium,
<img src="equations/math-332f42f8632b.svg" alt="J_D(Q_0)=\begin{pmatrix}0&amp;1\\1&amp;-\delta\end{pmatrix},\quad T_0=-\delta,\quad D_0=-1." />
Thus
<img src="equations/math-f6a75b02e3eb.svg" alt="\lambda^2+\delta\lambda-1=0,\qquad\lambda_\pm=\frac{-\delta\pm\sqrt{\delta^2+4}}2." />
Since <img src="equations/inline-e3e301fef30f.svg" alt="\sqrt{\delta^2+4}&gt;\delta" align="middle" />, the eigenvalues have opposite signs. The origin is a hyperbolic saddle.</p>
<p><strong>4. Calculate at the two outer equilibria.</strong> For <img src="equations/inline-13b0bfcfc072.svg" alt="u=\pm1" align="middle" />,
<img src="equations/math-709841618369.svg" alt="J_D(Q_\pm)=\begin{pmatrix}0&amp;1\\-2&amp;-\delta\end{pmatrix},\quad T_\pm=-\delta&lt;0,\quad D_\pm=2&gt;0," />
<img src="equations/math-f45c4164c717.svg" alt="\lambda^2+\delta\lambda+2=0,\qquad\lambda_{1,2}=\frac{-\delta\pm\sqrt{\delta^2-8}}2." />
They are attracting foci when <img src="equations/inline-a7c526a00e75.svg" alt="0&lt;\delta&lt;2\sqrt2" align="middle" />, attracting nodes when <img src="equations/inline-3e2fda155f4e.svg" alt="\delta&gt;2\sqrt2" align="middle" />, and attracting nodes with a repeated negative eigenvalue at equality. Every case has strictly negative real parts, so both equilibria are hyperbolic sinks. The undamped case <img src="equations/inline-24ed25c6587e.svg" alt="\delta=0" align="middle" /> is outside this two-sink conclusion.</p>
<p><strong>5. Correspondence with our model.</strong> The source roots are directly available as <img src="equations/inline-134f7be29b90.svg" alt="-1,0,1" align="middle" />. Our roots come from a cubic and require an additional biological feasibility check. Both calculations then evaluate <img src="equations/inline-e7524e4f4fe3.svg" alt="T,D,T^2-4D" align="middle" /> to determine local type. The complete basin boundary still requires the global arguments in 13.2–13.3.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Model calculation</strong>
<p>For Case A factor the coexistence cubic into three distinct feasible roots. Evaluate D_j=d(1−s/X_j)P′(X_j) and T_j; the outer roots give attracting foci and the middle root a saddle.</p>
<strong>2. Model calculation</strong>
<p>Name E_L, E_S, E_H and retain their actual coordinates. The next stages establish the no-cycle structure and the saddle separatrix.</p>
<details><summary><strong>Mathematical Details: full calculation of 13.1</strong></summary>
<p>Use the original-model quantities</p>
<p><img src="equations/math-d88d82f0bf98.svg" alt="Mathematical formula"></p>
<p>For these parameters,</p>
<p><img src="equations/math-bb51071943d1.svg" alt="Mathematical formula"></p>
<p>All three roots lie in <code>(s,k)</code>. Predator density satisfies</p>
<p><img src="equations/math-e212cb3f4138.svg" alt="Mathematical formula"></p>
<p>which gives the displayed coordinates of <img src="equations/inline-3d3cb3cb90f1.svg" alt="E_L,E_S,E_H" align="middle" />. The <a href="../Detailed%20Explanation%20for%20Slide%2007/README_EN.md">identities proved on P7</a> are</p>
<p><img src="equations/math-7b7c042c7447.svg" alt="Mathematical formula"></p>
<p>The exact values are</p>
<table><tbody><tr><td>Point</td><td>Trace <img src="equations/inline-e632b7095b0b.svg" alt="T" align="middle" /></td><td>Determinant <img src="equations/inline-3f39d5c348e5.svg" alt="D" align="middle" /></td><td>Spectral discriminant <img src="equations/inline-db5528716486.svg" alt="T^2-4D" align="middle" /></td></tr><tr><td><img src="equations/inline-146a7740d8a8.svg" alt="E_L" align="middle" /></td><td><code>-3163/4900</code></td><td><img src="equations/inline-572f89452577.svg" alt="38/245&gt;0" align="middle" /></td><td><img src="equations/inline-35be3d4712c9.svg" alt="-4891431/24010000&lt;0" align="middle" /></td></tr><tr><td><img src="equations/inline-c23f8c6cbb98.svg" alt="E_S" align="middle" /></td><td><code>-9631/14700</code></td><td><img src="equations/inline-dd0e9bf100ed.svg" alt="-544/3675&lt;0" align="middle" /></td><td><img src="equations/inline-d5b376542708.svg" alt="220704961/216090000&gt;0" align="middle" /></td></tr><tr><td><img src="equations/inline-92780dc9a20a.svg" alt="E_H" align="middle" /></td><td><code>-8573/4900</code></td><td><img src="equations/inline-b81cd37b0e0b.svg" alt="192/245&gt;0" align="middle" /></td><td><img src="equations/inline-8f4ff67540eb.svg" alt="-1767671/24010000&lt;0" align="middle" /></td></tr></tbody></table>
<p>The outer points have conjugate eigenvalues with negative real part, so they are attracting foci. The middle point has real eigenvalues of opposite signs, so it is a saddle. Local attraction alone does not determine the whole basin; that needs the global argument below.</p>
</details>
</td>
</tr></tbody>
</table>

### 13.2 Exclude cyclic behaviour with strictly negative weighted divergence

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), Lemma 3.2.3(ii), p. 4; Teschl, Problems 7.11–7.12 and 9.5</strong>: <a href="https://doi.org/10.1016/j.mbs.2011.07.003">paper DOI</a>, <a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=238">Green-theorem criterion</a>. We first show the paper's actual multiplier and divergence, then use the source oscillator to distinguish closed-orbit exclusion, saddle-loop exclusion, and boundedness.</p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>First, the actual calculation in the ecological paper.</strong> Haque (2011) uses <img src="equations/inline-7d1386e57839.svg" alt="Q=au+bv+c" align="middle" /> and
<img src="equations/math-195670064292.svg" alt="F_1=ru(1-u/k)-muv/Q,\qquad F_2=emuv/Q-dv-hv^2." />
With <img src="equations/inline-ae8ed8b421ff.svg" alt="B_H=1/(uv)" align="middle" />,
<img src="equations/math-daf52fddb4ca.svg" alt="B_HF_1=r(1-u/k)/v-m/Q,\qquad B_HF_2=em/Q-d/u-hv/u." />
Direct differentiation yields
<img src="equations/math-9260288bb44a.svg" alt="\partial_u(B_HF_1)=-r/(kv)+ma/Q^2,\qquad\partial_v(B_HF_2)=-emb/Q^2-h/u," />
<img src="equations/math-0f769397859d.svg" alt="\mathcal D_H=-r/(kv)+m(a-eb)/Q^2-h/u&lt;0\quad\text{if }a\le eb." />
The paper uses this to exclude positive periodic orbits. The factor discrepancy in its printed expression is checked term by term in <a href="../Detailed%20Explanation%20for%20Slide%2012/README_EN.md">12.2</a>. Our U9 uses a different multiplier and therefore needs its own maximization condition.</p>
<p>The source oscillator below makes the flux proof and the additional steps explicit, with the source of each equation and argument identified.</p>
<p><strong>1. Connect the two source problems.</strong> Problem 7.11 asks for exclusion of periodic solutions of <img src="equations/inline-d410e9c97114.svg" alt="\ddot u+p(u)\dot u+q(u)=0" align="middle" /> when <img src="equations/inline-6e8b8084ffa5.svg" alt="p(u)&gt;0" align="middle" />. The Duffing equation in Problem 9.5 is its case <img src="equations/inline-46c8c1aab70e.svg" alt="p(u)=\delta&gt;0" align="middle" />, <img src="equations/inline-a1a8b7a2e9ad.svg" alt="q(u)=u^3-u" align="middle" />:
<img src="equations/math-26f3b68a1713.svg" alt="F_D(u,v)=\bigl(v,\ u-u^3-\delta v\bigr)." />
The following calculation follows the source's Green-theorem hint.</p>
<p><strong>2. Compute the multiplier and divergence.</strong> Choose <img src="equations/inline-d51e2c1bd3e0.svg" alt="B_D=1" align="middle" />. Then
<img src="equations/math-b449328f5b07.svg" alt="\partial_u(B_DF_{D,1})=\partial_u v=0," />
<img src="equations/math-77c092b5d9d0.svg" alt="\partial_v(B_DF_{D,2})=\partial_v(u-u^3-\delta v)=-\delta," />
so throughout the plane,
<img src="equations/math-9fc3686de648.svg" alt="\nabla\cdot(B_DF_D)=-\delta&lt;0." />
The plane is simply connected and this multiplier has no singularity.</p>
<p><strong>3. Exclude periodic orbits.</strong> If a trajectory enclosed a region <img src="equations/inline-559aead08264.svg" alt="A" align="middle" /> of positive area, its normal flux would vanish. Green's theorem would instead give
<img src="equations/math-f0afa2edd23c.svg" alt="0=\oint_{\partial A}F_D\cdot n\,ds=\iint_A(-\delta)\,du\,dv=-\delta\,\operatorname{Area}(A)&lt;0." />
This contradiction excludes every nonconstant periodic orbit.</p>
<p><strong>4. Extend the calculation to a saddle loop.</strong> Remove a disk of radius <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" /> around each equilibrium on a closed trajectory graph. Flux along the remaining orbit segments is zero. The added circular arc has length <img src="equations/inline-13fbb8825534.svg" alt="O(\varepsilon)" align="middle" /> and the smooth vector field is <img src="equations/inline-13fbb8825534.svg" alt="O(\varepsilon)" align="middle" /> near the equilibrium, so its flux is <img src="equations/inline-d69836d6d5db.svg" alt="O(\varepsilon^2)" align="middle" />. Letting <img src="equations/inline-86ea710e4645.svg" alt="\varepsilon\to0" align="middle" /> reproduces the contradiction above. This supplies the endpoint argument for the same divergence calculation.</p>
<p><strong>5. Boundedness is a separate calculation.</strong> For the Duffing equation, use
<img src="equations/math-8277f2fcf2e2.svg" alt="\mathcal E(u,v)=\frac12v^2+\frac14(u^2-1)^2." />
The chain rule gives
<img src="equations/math-8123ce00636c.svg" alt="\dot{\mathcal E}=v(u-u^3-\delta v)+(u^3-u)v=-\delta v^2\le0." />
Because <img src="equations/inline-d14c98fbfc11.svg" alt="\mathcal E\to\infty" align="middle" /> as <img src="equations/inline-852fceb4ad6c.svg" alt="|u|+|v|\to\infty" align="middle" />, every finite sublevel set is compact and positively invariant. Forward solutions are bounded. A trajectory that remains in <img src="equations/inline-1e99317a40c3.svg" alt="\dot{\mathcal E}=0" align="middle" /> has <img src="equations/inline-a5ecca8e99a5.svg" alt="v\equiv0" align="middle" />; substituting into <img src="equations/inline-1267e28c11a2.svg" alt="\dot v=u-u^3" align="middle" /> leaves only <img src="equations/inline-b54b120915ff.svg" alt="u=-1,0,1" align="middle" />. Thus the largest invariant subset of the zero-derivative set consists of the three equilibria.</p>
<p><strong>6. Match the two source calculations to our model.</strong> The source example has constant divergence <img src="equations/inline-6cfa5b8666c3.svg" alt="-\delta" align="middle" />. Our right column needs <img src="equations/inline-eb666d209b10.svg" alt="B=(\beta+y)/(xyf(x))" align="middle" />, a domain avoiding its singularities, both partial derivatives, and a maximization of <img src="equations/inline-acf33d4f8277.svg" alt="xf&#x27;(x)/f(x)" align="middle" />. The source's calculation is fully displayed, while the extra algebra genuinely introduced by our model remains on the right. Both sides verify the domain and smoothness required by the flux contradiction.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Model calculation</strong>
<p>For our F,G use B=(β+y)/(xy f(x)); the weighted divergence sign reduces to that of xf′(x)/f(x)−d/m.</p>
<strong>2. Model calculation</strong>
<p>Substitute f(x)=r(1−x/k)(1+αx), verify the report's U9 inequality for Case A, and combine with Slide 03 permanence to control positive limit sets.</p>
<details><summary><strong>Mathematical Details: full calculation of 13.2</strong></summary>
<p><strong>Step 1: any candidate closed orbit lies in <img src="equations/inline-eeff63c71e69.svg" alt="0&lt;x&lt;k" align="middle" />.</strong></p>
<p>At the prey maximum of a positive periodic orbit, <img src="equations/inline-76a1a8765f27.svg" alt="\dot x=0" align="middle" /> and <img src="equations/inline-0dcb2824833a.svg" alt="y&gt;0" align="middle" />. Hence</p>
<p><img src="equations/math-1ad5056b9848.svg" alt="Mathematical formula"></p>
<p>so that maximum is below <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />. A saddle homoclinic loop has the same bound at any nonequilibrium maximum; its equilibrium endpoint is already strictly below <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />. Thus the relevant closed curve and its interior lie in <img src="equations/inline-71215063e8fd.svg" alt="0&lt;x&lt;k,\ y&gt;0" align="middle" />, where <img src="equations/inline-c81faed22d3a.svg" alt="f(x)&gt;0" align="middle" />.</p>
<p><strong>Step 2: choose a multiplier and differentiate.</strong></p>
<p>Set</p>
<p><img src="equations/math-0f5ca73b359f.svg" alt="Mathematical formula"></p>
<p>Simplifying the original field gives</p>
<p><img src="equations/math-2d5374a0bce8.svg" alt="Mathematical formula"></p>
<p>Therefore</p>
<p><img src="equations/math-3b2ce0996680.svg" alt="Mathematical formula"></p>
<p>The denominator is positive, leaving the function</p>
<p><img src="equations/math-7c9c029037d2.svg" alt="Mathematical formula"></p>
<p><strong>Step 3: find the maximum of this function.</strong></p>
<p>Its derivative is</p>
<p><img src="equations/math-4e725cb6901b.svg" alt="Mathematical formula"></p>
<p>As <img src="equations/inline-e620be98bb37.svg" alt="\alpha k&gt;1" align="middle" />, the only stationary point in <code>(0,k)</code> is</p>
<p><img src="equations/math-c253bab7e459.svg" alt="Mathematical formula"></p>
<p>The function increases and then decreases, with <img src="equations/inline-93fee305cc14.svg" alt="R(0)=0" align="middle" /> and <img src="equations/inline-7520bce3738b.svg" alt="R(x)\to-\infty" align="middle" /> as <img src="equations/inline-b834a1bd79fa.svg" alt="x\to k^-" align="middle" />. Substitution gives</p>
<p><img src="equations/math-167ce6a2acb3.svg" alt="Mathematical formula"></p>
<p>The slide's strict inequality therefore makes the weighted divergence strictly negative everywhere. For Case A, <img src="equations/inline-081aed048ef3.svg" alt="\alpha k=4" align="middle" />, giving maximum <code>1/5</code>, below <img src="equations/inline-797789ae943c.svg" alt="d/m=100/147" align="middle" />.</p>
<p><strong>Step 4: exclude periodic orbits and saddle loops.</strong></p>
<p>If a periodic orbit or a saddle together with a homoclinic trajectory encloses a region <img src="equations/inline-559aead08264.svg" alt="A" align="middle" />, the weighted field is tangent to the boundary and has zero outward flux. Yet</p>
<p><img src="equations/math-75d7ebc1cdf7.svg" alt="Mathematical formula"></p>
<p>contradicting Green's theorem. For a loop passing through the saddle, remove a small disk around the saddle first and let its radius tend to zero. Smoothness of the field and multiplier near the saddle makes the extra circular-boundary flux tend to zero. Both kinds of cyclic invariant sets are excluded.</p>
<p>The inequality itself does not imply equilibrium uniqueness. Combined with the three Case A equilibria it gives the two-basin classification. With a unique simple root it can instead support the P12 type of global stability conclusion.</p>
</details>
</td>
</tr></tbody>
</table>

### 13.3 Why the boundary is exactly the saddle's stable manifold

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Teschl, §9.2, equations (9.11)–(9.22), Theorems 9.3–9.5, pp. 256–259</strong>: <a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=268">author's text</a>. The source proof's integral equation, cancellation of the unstable component, and contraction estimate are expanded here. Our global basin-boundary argument appears on the right. A clearly identified supplementary derivation also completes the basin proof for the source Duffing example.</p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>1. The decomposition in the source.</strong> Translate the equilibrium to zero. Equation (9.8) is
<img src="equations/math-4c5eaf90897c.svg" alt="\dot z=Az+g(z),\qquad g(0)=0,\quad Dg(0)=0." />
The matrix <img src="equations/inline-559aead08264.svg" alt="A" align="middle" /> is hyperbolic. Write <img src="equations/inline-d7b43d3ff7a3.svg" alt="P_s,P_u" align="middle" /> for the stable and unstable projections, corresponding to the source's <img src="equations/inline-2560c6b61e08.svg" alt="P^+,P^-" align="middle" />. Given the stable initial component <img src="equations/inline-3349254e768c.svg" alt="a=P_sz(0)" align="middle" />, the problem is to determine the unstable component that keeps the forward trajectory near the equilibrium.</p>
<p><strong>2. Start with variation of constants.</strong> Source equation (9.11) is
<img src="equations/math-575705be5f35.svg" alt="z(t)=e^{At}z(0)+\int_0^t e^{A(t-r)}g(z(r))\,dr." />
Projecting onto the unstable space and multiplying by <img src="equations/inline-20f8f5ea38b8.svg" alt="e^{-At}" align="middle" /> gives
<img src="equations/math-f987fe7999ae.svg" alt="P_uz(0)=e^{-At}P_uz(t)-\int_0^t e^{-Ar}P_ug(z(r))\,dr." />
If the forward solution is bounded, <img src="equations/inline-20f8f5ea38b8.svg" alt="e^{-At}" align="middle" /> decays on this unstable space. Letting <img src="equations/inline-b76f360f5219.svg" alt="t\to\infty" align="middle" /> yields
<img src="equations/math-8fb26751ea5a.svg" alt="P_uz(0)=-\int_0^\infty e^{-Ar}P_ug(z(r))\,dr." />
These are source equations (9.12)–(9.13). The unstable initial component is constrained by the entire future trajectory.</p>
<p><strong>3. Substitute the constraint into the original formula.</strong> Eliminating <img src="equations/inline-3f04af47bea0.svg" alt="P_uz(0)" align="middle" /> gives source equation (9.14):
<img src="equations/math-f562b0d85d26.svg" alt="z(t)=e^{At}a+\int_0^t e^{A(t-r)}P_sg(z(r))\,dr-\int_t^\infty e^{A(t-r)}P_ug(z(r))\,dr." />
Denote the right side by <img src="equations/inline-020b46e55377.svg" alt="K_a[z](t)" align="middle" />. The finite integral handles the stable directions, while the tail integral removes the growing unstable mode.</p>
<p><strong>4. Why the integral equation has a solution.</strong> Hyperbolicity supplies constants <img src="equations/inline-08a6fb1c88a9.svg" alt="C,\eta&gt;0" align="middle" /> bounding the appropriate kernels by <img src="equations/inline-a7c80f91c404.svg" alt="Ce^{-\eta|t-r|}" align="middle" />. Since <img src="equations/inline-7816ccf38ba2.svg" alt="Dg(0)=0" align="middle" />, shrinking the neighborhood makes
<img src="equations/math-2b65317d45c0.svg" alt="|g(z)-g(w)|\le\epsilon|z-w|" />
with arbitrarily small <img src="equations/inline-8bc4bfc2bdeb.svg" alt="\epsilon" align="middle" />. In the supremum norm on bounded continuous functions, the source estimate becomes
<img src="equations/math-38f4611d261b.svg" alt="\|K_a[z]-K_a[w]\|_\infty\le C\epsilon\sup_{t\ge0}\int_0^\infty e^{-\eta|t-r|}\,dr\,\|z-w\|_\infty," />
<img src="equations/math-56b611f52d76.svg" alt="\|K_a[z]-K_a[w]\|_\infty\le\frac{2C\epsilon}{\eta}\|z-w\|_\infty." />
Choose <img src="equations/inline-2ef93db7dc6b.svg" alt="2C\epsilon/\eta&lt;1" align="middle" />, and choose <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /> small enough that the operator preserves the selected closed ball. The contraction principle gives a unique fixed point <img src="equations/inline-9b465ed0a656.svg" alt="z=\psi(t,a)" align="middle" />.</p>
<p><strong>5. Recover the manifold and its tangent.</strong> Define
<img src="equations/math-b2afa30756eb.svg" alt="h_s(a)=P_u\psi(0,a),\qquad W^s_{\rm loc}(0)=\{a+h_s(a)\}." />
The source differentiates the integral equation with respect to <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" />. At <img src="equations/inline-e93d3c89fb4a.svg" alt="a=0" align="middle" />, both <img src="equations/inline-974c3109e970.svg" alt="\psi(t,0)=0" align="middle" /> and <img src="equations/inline-7816ccf38ba2.svg" alt="Dg(0)=0" align="middle" />, so the integral correction to the first derivative vanishes. Therefore
<img src="equations/math-333f749fc75f.svg" alt="h_s(0)=0,\qquad Dh_s(0)=0." />
The nonlinear manifold is tangent to the stable eigenspace. Theorem 9.5 identifies, in the hyperbolic case, the trajectories remaining sufficiently close and converging forward with the trajectories on this local manifold.</p>
<p><strong>6. An explicit source example.</strong> Equation (9.23) is
<img src="equations/math-7b6c7aa11c69.svg" alt="\dot u=-u+v+3v^2,\qquad\dot v=v." />
First <img src="equations/inline-b945f1e0fe3e.svg" alt="v=v_0e^t" align="middle" />. Applying the integrating factor <img src="equations/inline-1fe69fafa50d.svg" alt="e^t" align="middle" /> to the first equation gives
<img src="equations/math-0068a5f4dfe7.svg" alt="u(t)=\left(u_0-\frac{v_0}2-v_0^2\right)e^{-t}+\frac{v_0}2e^t+v_0^2e^{2t}." />
Forward convergence requires <img src="equations/inline-a08d41fc614c.svg" alt="v_0=0" align="middle" />. Backward convergence requires the coefficient of <img src="equations/inline-3f6dc0c78382.svg" alt="e^{-t}" align="middle" /> to vanish. Thus
<img src="equations/math-654a8a1d8593.svg" alt="W^s(0)=\{v=0\},\qquad W^u(0)=\{u=v/2+v^2\}." />
The linearization is <img src="equations/inline-84a40956fd18.svg" alt="\bigl(\begin{smallmatrix}-1&amp;1\\0&amp;1\end{smallmatrix}\bigr)" align="middle" />, whose unstable direction is <img src="equations/inline-2860748c2a9d.svg" alt="u=v/2" align="middle" />, exactly the tangent to <img src="equations/inline-2ee783a3c409.svg" alt="u=v/2+v^2" align="middle" /> at zero. These calculations recover source equations (9.24)–(9.27).</p>
<p><strong>7. Complete the basin argument for the source Duffing equation.</strong> The following is a supplementary application of the stable-manifold theorem and the energy calculation in 13.2 to Problem 9.5. It is not presented as a solution printed in the book. Fix <img src="equations/inline-28c5f4f559bc.svg" alt="\delta&gt;0" align="middle" />, denote the flow by <img src="equations/inline-301c7d86f15e.svg" alt="\Phi^D_t" align="middle" />, and define
<img src="equations/math-9d1e7dc11190.svg" alt="\mathcal A_\pm=\{z:\Phi^D_t(z)\to Q_\pm\},\qquad
W_D^s(Q_0)=\{z:\Phi^D_t(z)\to Q_0\}." />
The energy <img src="equations/inline-4b7231f5fda8.svg" alt="\mathcal E=\tfrac12v^2+\tfrac14(u^2-1)^2" align="middle" /> has compact sublevel sets and <img src="equations/inline-a1af4a4f5449.svg" alt="\dot{\mathcal E}=-\delta v^2" align="middle" />. <a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=213">Teschl's Theorem 6.15, p. 202</a> makes this decreasing, bounded-below energy constant on every limit set. Invariance implies <img src="equations/inline-1e99317a40c3.svg" alt="\dot{\mathcal E}=0" align="middle" /> along every trajectory in that set, hence <img src="equations/inline-a5ecca8e99a5.svg" alt="v\equiv0" align="middle" />. Substitution into <img src="equations/inline-1267e28c11a2.svg" alt="\dot v=u-u^3" align="middle" /> leaves only <img src="equations/inline-2c30541a8bfa.svg" alt="\{Q_-,Q_0,Q_+\}" align="middle" />. A limit set is connected and these points are isolated, so it is exactly one of them. Consequently,
<img src="equations/math-9fb486570158.svg" alt="\mathbb R^2=\mathcal A_-\,\dot\cup\,W_D^s(Q_0)\,\dot\cup\,\mathcal A_+." /></p>
<p><strong>8. Determine the destinations of the two source unstable branches.</strong> At <img src="equations/inline-f9d31c937ed8.svg" alt="Q_0" align="middle" />, the positive eigenvalue is <img src="equations/inline-c8fcbd1f4382.svg" alt="\lambda_u=(-\delta+\sqrt{\delta^2+4})/2&gt;0" align="middle" />, with eigenvector <img src="equations/inline-cddacf0eeffc.svg" alt="(1,\lambda_u)" align="middle" />. Near the origin, the two unstable branches have opposite signs of <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" />. Their backward limit is <img src="equations/inline-f9d31c937ed8.svg" alt="Q_0" align="middle" />, so at every finite time on either nonconstant branch,
<img src="equations/math-1754b0e93ae4.svg" alt="\mathcal E(u(t),v(t))=\frac14-\delta\int_{-\infty}^{t}v(s)^2\,ds&lt;\frac14." />
Backward exponential convergence at the hyperbolic saddle makes the integral finite. It is strictly positive because the branch is nonconstant. A crossing of <img src="equations/inline-953a947a0a53.svg" alt="u=0" align="middle" /> would require energy at least <img src="equations/inline-f70b94aeb67d.svg" alt="1/4" align="middle" />, which is impossible. Forward convergence to <img src="equations/inline-f9d31c937ed8.svg" alt="Q_0" align="middle" />, whose energy is <img src="equations/inline-f70b94aeb67d.svg" alt="1/4" align="middle" />, is impossible as well. The positive branch therefore approaches <img src="equations/inline-c364e9f08430.svg" alt="Q_+" align="middle" /> and the negative branch approaches <img src="equations/inline-22244099d34f.svg" alt="Q_-" align="middle" />.</p>
<p><strong>9. Deduce the common boundary from the distinct destinations.</strong> Choose a point on each unstable branch after it enters the respective sink's attracting neighborhood. By continuous dependence, nearby points also belong to that open basin. Local hyperbolic saddle dynamics sends trajectories sufficiently close to opposite sides of the stable manifold along the two unstable directions and through these two neighborhoods. Thus both basins accumulate at every local stable-manifold point. Map any global stable-manifold point forward into this neighborhood and pull back by the local inverse of the finite-time flow: both basins accumulate there as well. Conversely, the basins are open, so their boundaries cannot belong to either basin. The three-way partition places them in <img src="equations/inline-d1510525606f.svg" alt="W_D^s(Q_0)" align="middle" />. Therefore
<img src="equations/math-c1174e6ca1bc.svg" alt="\partial\mathcal A_- =\partial\mathcal A_+ =W_D^s(Q_0)." />
For the source equation, the full chain is now compact limit sets, three possible destinations, distinct destinations of the unstable branches, and a common boundary. Our model has no Duffing energy of this form; its own weighted-divergence argument must establish the distinct destinations separately.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Model calculation</strong>
<p>For our middle equilibrium E_S, define W^s(E_S)={z_0: Φ_t(z_0)→E_S} and locate its two branches in the positive state plane.</p>
<strong>2. Model calculation</strong>
<p>Under Case A, the stable manifold separates the basin B_L leading to E_L from basin B_H leading to E_H; points exactly on the manifold converge to E_S.</p>
<details><summary><strong>Mathematical Details: full calculation of 13.3</strong></summary>
<p>Let <img src="equations/inline-d8471d62c120.svg" alt="\phi_t(z_0)" align="middle" /> be the original system's solution from <img src="equations/inline-63848513c0dc.svg" alt="z_0=(x_0,y_0)\in\Omega" align="middle" />. Define</p>
<p><img src="equations/math-4e91043a66e9.svg" alt="Mathematical formula"></p>
<p><strong>First, every positive initial state belongs to one of these sets.</strong> Here <img src="equations/inline-08505cdbd469.svg" alt="s=11/980&lt;1=k" align="middle" />, so P3 supplies compact interior limit sets. A limit set containing either sink forces the trajectory into its attracting neighbourhood and hence convergence. A limit set without equilibria would be periodic by Poincaré–Bendixson, already excluded. If it contains only the saddle <img src="equations/inline-c23f8c6cbb98.svg" alt="E_S" align="middle" /> plus nonequilibrium trajectories, the generalized planar limit-set theorem requires a connection graph returning to that saddle. There is only one saddle, so a homoclinic loop would be required, also excluded. The remaining possibilities are the singleton limits <img src="equations/inline-146a7740d8a8.svg" alt="E_L" align="middle" />, <img src="equations/inline-c23f8c6cbb98.svg" alt="E_S" align="middle" />, or <img src="equations/inline-92780dc9a20a.svg" alt="E_H" align="middle" />.</p>
<p>A trajectory cannot have two distinct singleton limits, so these sets are disjoint and cover <img src="equations/inline-d6aef031749d.svg" alt="\Omega" align="middle" />.</p>
<p><strong>Next, show that the stable manifold is the common basin boundary.</strong></p>
<p>1. Each unstable branch leaving <img src="equations/inline-c23f8c6cbb98.svg" alt="E_S" align="middle" /> must approach a sink. It cannot return to <img src="equations/inline-c23f8c6cbb98.svg" alt="E_S" align="middle" />, because that would form an excluded homoclinic loop.</p>
<p>2. The two branches cannot approach the same sink. If both approached <img src="equations/inline-146a7740d8a8.svg" alt="E_L" align="middle" /> (or both <img src="equations/inline-92780dc9a20a.svg" alt="E_H" align="middle" />), the two disjoint heteroclinic arcs and their equilibrium endpoints would form a closed Jordan curve. The weighted field has zero normal flux on the orbit segments, but strictly negative divergence inside, contradicting Green's theorem again. Truncate near the endpoints and let the neighbourhoods shrink; at a focus, use small ellipses of a local positive-definite Lyapunov function. The additional flux tends to zero. The two unstable branches must therefore approach different sinks.</p>
<p><strong>Domain and endpoints in this closed-curve argument.</strong> Each hypothetical heteroclinic orbit approaches the interior saddle and sink at its two ends, so its closure is a compact arc. Uniqueness makes the two arcs disjoint except at the endpoints, forming a simple closed curve. Its prey maximum is below <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />: this holds at either equilibrium endpoint, and an interior maximum has <img src="equations/inline-5e0edc1378d1.svg" alt="F=0" align="middle" />, hence <img src="equations/inline-c81faed22d3a.svg" alt="f(x)&gt;0" align="middle" />. The curve and its interior therefore lie in the convex region <img src="equations/inline-8d4458527a58.svg" alt="0&lt;x&lt;k, y&gt;0" align="middle" />, where the multiplier is smooth.</p>
<p>To handle rotation near a focus, let <img src="equations/inline-559aead08264.svg" alt="A" align="middle" /> be its Jacobian and solve <img src="equations/inline-ba059b4fbed5.svg" alt="A^\mathsf{T}H+HA=-I" align="middle" /> for <img src="equations/inline-fbc1fa023d95.svg" alt="H&gt;0" align="middle" />. For sufficiently small <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" />, the original flow points strictly inward on <img src="equations/inline-a9e5cdaf706f.svg" alt="\xi^\mathsf{T}H\xi=\varepsilon^2" align="middle" />. Each orbit tail crosses that ellipse once. Also truncate near the saddle. The remaining orbit arcs and short connecting arcs form a piecewise smooth closed curve. Added arc lengths are <img src="equations/inline-13fbb8825534.svg" alt="O(\varepsilon)" align="middle" /> and the weighted field is <img src="equations/inline-13fbb8825534.svg" alt="O(\varepsilon)" align="middle" />, so added flux is <img src="equations/inline-d69836d6d5db.svg" alt="O(\varepsilon^2)" align="middle" />. As <img src="equations/inline-86ea710e4645.svg" alt="\varepsilon\to0" align="middle" />, flux tends to zero but the limiting region has positive area and strictly negative weighted divergence. This gives the contradiction without assuming a limiting tangent at the focus.</p>
<p>3. Local saddle dynamics sends points on opposite sides of the stable manifold along different unstable directions and into the two open sink basins. For any <img src="equations/inline-24f73bd52208.svg" alt="z\in W^s(E_S)" align="middle" />, a finite forward time takes it into this local neighbourhood. Pulling back by the locally invertible finite-time flow shows that every neighbourhood of <img src="equations/inline-594e519ae499.svg" alt="z" align="middle" /> meets both basins.</p>
<p>4. Conversely, both sink basins are open: nearby initial states also enter an attracting neighbourhood after a suitable finite time. Together with the three-way decomposition, this means that an interior boundary point of either basin must lie in <img src="equations/inline-5dff7f3b517e.svg" alt="W^s(E_S)" align="middle" />.</p>
<p>Consequently,</p>
<p><img src="equations/math-ed45333f946d.svg" alt="Mathematical formula"></p>
<p>An unstable saddle can attract the points on its stable manifold. That set is only a curve; arbitrarily small perturbations off it can grow in the unstable direction and eventually approach a sink.</p>
</details>
</td>
</tr></tbody>
</table>

### 13.4 Computing the plotted boundary and trajectories

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Teschl, §9.2, Problem 9.6, p. 261</strong>: <a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=272">explicitly solvable system in the source</a>. The exact stable manifold and the error of a tangent seed under backward integration are calculated here. Our numerical boundary uses the same principle on the right.</p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>1. What the source asks.</strong> Problem 9.6 gives
<img src="equations/math-d4319a121a5f.svg" alt="\dot u=-u,\qquad\dot v=v+u^2," />
and asks for the flow, stable and unstable manifolds, and a comparison with the linearization. We solve those calculations first, then use the exact answer to examine backward integration.</p>
<p><strong>2. Solve the system.</strong> The first equation gives <img src="equations/inline-9ffeab1a520d.svg" alt="u(t)=u_0e^{-t}" align="middle" />. Multiply the second equation by <img src="equations/inline-3f6dc0c78382.svg" alt="e^{-t}" align="middle" />:
<img src="equations/math-6915e2bf88d0.svg" alt="\frac{d}{dt}(e^{-t}v)=u_0^2e^{-3t}." />
Integration from zero to <img src="equations/inline-e3b98a4da31a.svg" alt="t" align="middle" /> gives
<img src="equations/math-1303913c7597.svg" alt="e^{-t}v(t)-v_0=\frac{u_0^2}{3}(1-e^{-3t})," />
and therefore
<img src="equations/math-3d0f4c5cdba5.svg" alt="v(t)=\left(v_0+\frac{u_0^2}{3}\right)e^t-\frac{u_0^2}{3}e^{-2t}." /></p>
<p><strong>3. Identify the exact manifolds.</strong> For forward convergence, the coefficient of <img src="equations/inline-1fe69fafa50d.svg" alt="e^t" align="middle" /> must vanish:
<img src="equations/math-bf34ecff3a64.svg" alt="W^s(0)=\{(u_0,v_0):v_0=-u_0^2/3\}." />
For backward convergence, <img src="equations/inline-36e020d7b527.svg" alt="u_0" align="middle" /> must vanish; then <img src="equations/inline-750608025a88.svg" alt="v=v_0e^t\to0" align="middle" /> as <img src="equations/inline-234e59f29128.svg" alt="t\to-\infty" align="middle" />. Thus
<img src="equations/math-5c806e2a6832.svg" alt="W^u(0)=\{u=0\}." />
The Jacobian is <img src="equations/inline-f6fc5e4fca75.svg" alt="\operatorname{diag}(-1,1)" align="middle" /> with stable eigenvector <img src="equations/inline-5af86a98fe16.svg" alt="(1,0)" align="middle" />. Its stable line <img src="equations/inline-6b8a9dc1308e.svg" alt="v=0" align="middle" /> is only the tangent to the true parabola at the origin.</p>
<p><strong>4. Calculate the tangent-seed error.</strong> Start from <img src="equations/inline-9e2afc5f6d4a.svg" alt="(\varepsilon,0)" align="middle" /> on the tangent. The corresponding point on the true manifold is <img src="equations/inline-61f2c3d75607.svg" alt="(\varepsilon,-\varepsilon^2/3)" align="middle" />, so the initial vertical discrepancy is <img src="equations/inline-f929f228604d.svg" alt="\varepsilon^2/3" align="middle" />. Write backward time as <img src="equations/inline-afa7cd7aba95.svg" alt="t=-\tau" align="middle" />. The exact solution is
<img src="equations/math-4e73ed6be230.svg" alt="u=\varepsilon e^\tau,\qquad v=\frac{\varepsilon^2}{3}e^{-\tau}-\frac{\varepsilon^2}{3}e^{2\tau}." />
At the same horizontal coordinate, the true manifold has value <img src="equations/inline-03db4ce9e5b3.svg" alt="-u^2/3" align="middle" />. The discrepancy is therefore exactly
<img src="equations/math-4f54e7dc8c5e.svg" alt="v+\frac{u^2}{3}=\frac{\varepsilon^2}{3}e^{-\tau}." />
In this example, backward integration stretches the local segment while its normal discrepancy decays.</p>
<p><strong>5. Compare at the same section.</strong> Fix <img src="equations/inline-15c245049e1e.svg" alt="u=a&gt;\varepsilon&gt;0" align="middle" />. The arrival time is <img src="equations/inline-d76a8a79bcd0.svg" alt="\tau=\ln(a/\varepsilon)" align="middle" />, giving
<img src="equations/math-5bb79c5d3cb1.svg" alt="v(a)=-\frac{a^2}{3}+\frac{\varepsilon^3}{3a}." />
For <img src="equations/inline-5ba9aece6170.svg" alt="a=0.1" align="middle" />, reducing <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" /> from <img src="equations/inline-d40d62a5d336.svg" alt="10^{-2}" align="middle" /> to <img src="equations/inline-42c69bbf2f3f.svg" alt="10^{-3}" align="middle" /> reduces this exact error from approximately <img src="equations/inline-3290a5eb8a13.svg" alt="3.33\times10^{-6}" align="middle" /> to <img src="equations/inline-3a59b326b414.svg" alt="3.33\times10^{-9}" align="middle" />. These values are calculations for the source exercise, not simulation results from our report.</p>
<p><strong>6. Correspondence with our computation.</strong> Our stable manifold has no supplied closed formula. We use its stable eigenvector to generate two local seeds, integrate backward, and compare curves or section intersections after reducing the seed size and tightening tolerances. The source example explains both the role of the tangent and the need for an error check. The Figure 17 data and scripts linked on the right are our own computational sources.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Model calculation</strong>
<p>Compute the negative eigenpair (λ_s,v_s) at E_S. Integrate original equations backward from E_S±εv_s to obtain the two boundary branches.</p>
<strong>2. Model calculation</strong>
<p>Integrate selected initial states in forward time and compare their endpoints to E_L,E_H. The saved figures, seeds, numerical tolerances and scripts remain in the expanded calculation.</p>
<details><summary><strong>Mathematical Details: full calculation of 13.4</strong></summary>
<p>At <img src="equations/inline-c23f8c6cbb98.svg" alt="E_S" align="middle" />, compute the Jacobian's negative eigenvalue <img src="equations/inline-935dafc4a3ea.svg" alt="\lambda_s&lt;0" align="middle" /> and an eigenvector <img src="equations/inline-c07310b5bed0.svg" alt="v_s" align="middle" />. Take small displacements on both sides:</p>
<p><img src="equations/math-14e80c2f1aa7.svg" alt="Mathematical formula"></p>
<p>The eigenvector describes only the tangent, so these are approximate manifold seeds. Reducing <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" /> and tightening solver tolerances checks numerical stability of the traced curve. Forward time contracts the stable manifold toward the saddle; backward integration extends a short near-saddle segment away from it. “Backward” means integrating the original equations toward smaller original times; no nondimensionalisation or change of equations is involved.</p>
<p>The dashed curve uses the report's <a href="../references/report-v9/Figure_Data/Figure_17_Saddle_Manifold_at_k_1.csv">Figure 17 stable-manifold data</a>. The full curve can bend. Being merely to the left or right of the saddle does not classify every initial state, and the full stable manifold need not have only one intersection with every horizontal section.</p>
<p>The trajectories start at <code>(0.12,4)</code> and <code>(0.24,4)</code> and are integrated to original time <img src="equations/inline-7409530c24ec.svg" alt="t=160" align="middle" />. They approach <img src="equations/inline-146a7740d8a8.svg" alt="E_L" align="middle" /> and <img src="equations/inline-92780dc9a20a.svg" alt="E_H" align="middle" />, respectively. The <a href="figures/two-basins.py">plotting and verification script</a> also checks the roots and local spectra using exact rational arithmetic; endpoint errors are saved in the <a href="figures/two-basins-values.json">verification results</a>. The plotted time series shows the interval through <img src="equations/inline-01dd6f340508.svg" alt="t=70" align="middle" />.</p>
<p>Source mapping: <a href="../references/report-v9/Report_Group2_v9.pdf">report Theorem 3.4(i)</a> gives the exact Case A local classification; U9 in Theorem 3.3(iii)/Table 7 provides the divergence calculation; §4.6/Figure 17 supplies phase portraits and numerical data. Sections 13.2–13.3 supply the complete basin argument by combining these tools; the report’s local classification and numerical plot alone do not replace that argument.</p>
</details>
</td>
</tr></tbody>
</table>

