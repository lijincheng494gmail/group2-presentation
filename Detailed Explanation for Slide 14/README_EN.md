[Back to index](../README_EN.md) · [中文](README.md) · **English**

[Previous: Slide 13](../Detailed%20Explanation%20for%20Slide%2013/README_EN.md) · [Back to index](../README_EN.md)

# Slide 14 — Changing carrying capacity moves the basin boundary past one initial state

> Enrichment Moves the Basin Boundary

## 01 — Mathematical Questions

- Why can changing only carrying capacity $`k`$ change the final coexistence state reached from exactly the same initial populations?
- Do the two stable equilibria lose stability, or do the sets they attract change?
- How is $`k_*\approx1.084977`$ computed? How does lying exactly on the boundary differ from using a six-decimal parameter value?

## 02 — Main Results

Retain the P13 parameters and vary carrying capacity:

![Mathematical formula](equations/math-69bb121aa17e.svg)

**Each run holds $`k`$ constant.** We compare different autonomous systems, each started at the same initial state. This is not a trajectory with a time-dependent carrying capacity $`k(t)`$.

Throughout the parameter interval, the low-density sink, saddle and high-density sink persist. Changing $`k`$ moves both the equilibria and the saddle's stable manifold, hence the boundary between the two basins.

![The stable manifold near one fixed initial state at three carrying capacities](figures/boundary-zoom-en.svg)

**Reading the figure:** all three panels magnify the same part of phase space. The axes remain original prey and predator densities. The black dot stays at $`(0.12,4)`$; the dashed curve is the numerically computed stable manifold for that value of $`k`$. Only the boundary branch near this initial state is shown.

| Carrying capacity | Location of the fixed initial state | Long-term outcome |
| --- | --- | --- |
| $`k=1.08`$ | Low-density basin | $`(x,y)\to E_L(k)`$ |
| Exact boundary-crossing value $`k=k_*`$, numerically estimated near $`1.084977`$ | Saddle stable manifold | Exact membership implies $`(x,y)\to E_S(k_*)`$ |
| $`k=1.09`$ | High-density basin | $`(x,y)\to E_H(k)`$ |

**Both sinks remain stable during this change.** The issue is which basin contains the fixed initial state. The threshold is located numerically. The supplied report and code support one observed crossing, but do not provide a rigorous proof of exactly one crossing on the whole interval $`[1,1.25]`$. The calculation and its scope are retained below.

## 03 — Literature & Mathematical Analysis

Both columns provide self-contained calculations. The left identifies the source location and expands its equations, proof steps, and intermediate algebra; the right retains the full derivation for our original model. Open the mathematical details on both sides to read them together.

### 14.1 Establish that no equilibrium disappears or loses stability across the interval

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Teschl, §9.2, equations (9.28)–(9.29), Theorem 9.6, p. 260</strong>: <a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=271">author's text</a>. The source combines the implicit-function theorem, smooth spectral projections, and a parameter-dependent integral equation. Those calculations are expanded here; our whole-interval checks are on the right.</p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>1. The source's starting condition.</strong> Consider <img src="equations/inline-487a342b2a88.svg" alt="\dot z=F(z,\mu)" align="middle" /> with <img src="equations/inline-0a329f963426.svg" alt="F(z_0,0)=0" align="middle" />. The source assumes
<img src="equations/math-f6b5370ffec5.svg" alt="A_0=D_zF(z_0,0)\quad\text{has no eigenvalue with zero real part}." />
In particular, zero is not an eigenvalue, so <img src="equations/inline-993220b6cfa7.svg" alt="A_0" align="middle" /> is invertible.</p>
<p><strong>2. The equation solved by the implicit-function theorem.</strong> The equation is
<img src="equations/math-a45ec2c5f82d.svg" alt="F(z_*(\mu),\mu)=0,\qquad z_*(0)=z_0." />
Invertibility of the derivative with respect to <img src="equations/inline-594e519ae499.svg" alt="z" align="middle" /> gives a unique smooth local equilibrium branch. Differentiating this identity yields
<img src="equations/math-7bbbc1acc029.svg" alt="A(\mu)z_*&#x27;(\mu)+F_\mu(z_*(\mu),\mu)=0," />
<img src="equations/math-680106f0885b.svg" alt="z_*&#x27;(\mu)=-A(\mu)^{-1}F_\mu(z_*(\mu),\mu)." />
The source invokes the implicit-function theorem; the displayed calculation expands that step. It also shows why this argument fails if <img src="equations/inline-559aead08264.svg" alt="A" align="middle" /> becomes singular.</p>
<p><strong>3. Recover source equation (9.28).</strong> Center the expansion at the equilibrium corresponding to each parameter:
<img src="equations/math-7517a037a25a.svg" alt="\dot\xi=A(\mu)\xi+g(\xi,\mu),\qquad g(0,\mu)=0,\quad D_\xi g(0,\mu)=0." />
Continuity of eigenvalues preserves a positive distance from the imaginary axis on a sufficiently small parameter neighborhood. The dimensions of the stable and unstable spaces therefore remain unchanged.</p>
<p><strong>4. Explicit spectral projections for a planar saddle.</strong> If <img src="equations/inline-0833f76e071d.svg" alt="\lambda_s&lt;0&lt;\lambda_u" align="middle" /> are the real eigenvalues,
<img src="equations/math-c67db1552f02.svg" alt="\lambda_{s,u}=\frac{T\mp\sqrt{T^2-4D}}2," />
<img src="equations/math-8b274c6bee90.svg" alt="P_s=\frac{A-\lambda_u I}{\lambda_s-\lambda_u},\qquad P_u=\frac{A-\lambda_s I}{\lambda_u-\lambda_s}." />
Applying these matrices to the eigenvectors verifies that <img src="equations/inline-78aa8f72acca.svg" alt="P_s" align="middle" /> preserves the stable direction and kills the unstable one, while <img src="equations/inline-7cd951ba120b.svg" alt="P_u" align="middle" /> does the reverse. Their denominators do not vanish, so smooth dependence of <img src="equations/inline-559aead08264.svg" alt="A" align="middle" /> and its separated eigenvalues gives smooth dependence of the projections. This expands the projection step used in the source.</p>
<p><strong>5. The integral equation behind parameter dependence.</strong> Replace <img src="equations/inline-c62d1e7621e9.svg" alt="A,P_s,P_u,g" align="middle" /> in the construction of 13.3 by their parameter-dependent values:
<img src="equations/math-2b4d90a059b3.svg" alt="K_{a,\mu}[\xi](t)=e^{A(\mu)t}P_s(\mu)a+\int_0^t e^{A(\mu)(t-r)}P_s(\mu)g(\xi(r),\mu)\,dr" />
<img src="equations/math-7992898487ce.svg" alt="\hspace{10mm}-\int_t^\infty e^{A(\mu)(t-r)}P_u(\mu)g(\xi(r),\mu)\,dr." />
On a sufficiently small common neighborhood, the spectral gap and nonlinear derivative bounds can be chosen uniformly, keeping the contraction constant below one. The parameter-dependent contraction result then gives a smooth solution and graph function <img src="equations/inline-bdee9e932b74.svg" alt="h_s(a,\mu)" align="middle" />. Theorem 9.6 writes the local stable manifold as
<img src="equations/math-580de6505142.svg" alt="W^s_{\rm loc}(z_*(\mu))=\{z_*(\mu)+P_s(\mu)a+h_s(a,\mu)\}." />
The equilibrium, tangent, and nonlinear correction all vary with the parameter.</p>
<p><strong>6. Scope and our additional calculation.</strong> This is a local parameter theorem. To cover the full interval <img src="equations/inline-00bed47d8621.svg" alt="k\in[1,5/4]" align="middle" />, the right column proves that three roots remain separated, that <img src="equations/inline-deb2aa357890.svg" alt="T&lt;0" align="middle" />, and that each determinant keeps its sign throughout the interval. These calculations supply the hyperbolicity required at each parameter and prevent an unnoticed branch collision.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Our calculation</strong>
<p>For every k∈[1,5/4] show three disjoint sign-changing intervals for our cubic P_k(X). Each contains exactly one simple feasible root, so no fold collision occurs.</p>
<strong>2. Our calculation</strong>
<p>Use P_k(X)=0 to simplify T and show T&lt;0 throughout; D signs are +,−,+ because the three cubic slopes alternate. The two outer equilibria remain sinks and the middle one remains a saddle.</p>
<details><summary><strong>Mathematical Details: 14.1 full proof and numerical evidence</strong></summary>
<p>Along this path <img src="equations/inline-5617229ccff1.svg" alt="s=11/980" align="middle" /> is independent of <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />. The equilibrium equation is</p>
<p><img src="equations/math-fbf105fbaf3f.svg" alt="Mathematical formula"></p>
<p>Multiply the polynomial by the positive number <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" /> to simplify sign calculations:</p>
<p><img src="equations/math-4759d5363c25.svg" alt="Mathematical formula"></p>
<p>This preserves its roots and does not change the original differential equation's variables or time.</p>
<p><strong>Three disjoint sign-changing intervals.</strong> For every <img src="equations/inline-daba9c77d539.svg" alt="1\le k\le5/4" align="middle" />,</p>
<p><img src="equations/math-321f77dc9785.svg" alt="Mathematical formula"></p>
<p>Therefore each of</p>
<p><img src="equations/math-adaf9611f7d0.svg" alt="Mathematical formula"></p>
<p>contains at least one root. A cubic has at most three roots, so there is exactly one in each interval and all are simple. All satisfy <img src="equations/inline-df9422f42501.svg" alt="s&lt;X&lt;k" align="middle" /> and have positive predator density. Thus <img src="equations/inline-afdf12b3b479.svg" alt="E_L(k),E_S(k),E_H(k)" align="middle" /> exist throughout the interval; no fold collision occurs.</p>
<p><strong>Stability can also be proved for the whole interval.</strong> At a root,</p>
<p><img src="equations/math-530a91dab3b9.svg" alt="Mathematical formula"></p>
<p>Eliminating the cubic term using <img src="equations/inline-fe3fe9e1d7c4.svg" alt="P_k(X)=0" align="middle" /> gives the exact identity</p>
<p><img src="equations/math-16b59f1332d8.svg" alt="Mathematical formula"></p>
<p>As <img src="equations/inline-0180d4d07bf2.svg" alt="k\ge1" align="middle" /> and <img src="equations/inline-e48e46c22575.svg" alt="X&gt;0" align="middle" />, every term on the right is negative, so all three traces are negative. Moreover,</p>
<p><img src="equations/math-2315541fdcc0.svg" alt="Mathematical formula"></p>
<p>and the root slopes have signs positive, negative, positive. Hence</p>
<p><img src="equations/math-bda7e3d86c5a.svg" alt="Mathematical formula"></p>
<p>The two outer branches remain hyperbolic sinks, while the middle branch remains a hyperbolic saddle. Node versus focus can change without losing attraction; the switch here does not pass through a Hopf loss of stability.</p>
<p><strong>The two-basin global structure persists as well.</strong> Since <img src="equations/inline-c23fdb82fe0f.svg" alt="4\le\alpha k\le5" align="middle" />,</p>
<p><img src="equations/math-27a99fe15d51.svg" alt="Mathematical formula"></p>
<p>The P13 weighted divergence remains strictly negative, and <img src="equations/inline-e7710039d743.svg" alt="s&lt;k" align="middle" /> ensures permanence. Apply the P13 limit-set and boundary argument at each fixed <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />: there are still two attracting basins with the saddle's stable manifold as their common boundary.</p>
</details>
</td>
</tr></tbody>
</table>

### 14.2 Convert “the boundary crosses the initial state” into an intersection equation

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Teschl, §6.4, Lemma 6.9, p. 197; §9.2, Theorem 9.6</strong>: <a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=208">source transverse-section lemma</a>. The source's implicit-function argument is written explicitly and differentiated with respect to a parameter. Our chosen section is <img src="equations/inline-06edc5335a98.svg" alt="y=4" align="middle" /> on the right.</p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>1. The source definition of a transverse section.</strong> Represent the section by a smooth function:
<img src="equations/math-93929f32703b.svg" alt="\Sigma=\{z:S(z)=0\}." />
At a crossing <img src="equations/inline-c4793e73b1ff.svg" alt="q=\Phi(T,z_0)" align="middle" />, transversality means
<img src="equations/math-b061faf1fa4b.svg" alt="DS(q)F(q)\ne0." />
This is the speed of crossing the section. If it vanishes, tangency can prevent smooth dependence of the intersection.</p>
<p><strong>2. The actual implicit equation in the source proof.</strong> Lemma 6.9 uses
<img src="equations/math-6d9ec30ff324.svg" alt="H(t,z)=S(\Phi(t,z))=0." />
At the known crossing,
<img src="equations/math-c99ace189440.svg" alt="\partial_tH(T,z_0)=DS(q)F(q)\ne0." />
The implicit-function theorem therefore gives a unique local arrival time <img src="equations/inline-590f054846e3.svg" alt="t=\tau(z)" align="middle" /> for nearby initial points, satisfying
<img src="equations/math-9c6fa1fb08be.svg" alt="S\bigl(\Phi(\tau(z),z)\bigr)=0." />
The source then constructs the section map <img src="equations/inline-78f0e53828ad.svg" alt="\Phi(\tau(z),z)" align="middle" />. This tracks a selected local crossing rather than every possible intersection with an entire manifold.</p>
<p><strong>3. Apply the proof to a parameter-dependent stable manifold.</strong> Theorem 9.6 provides a smooth local manifold point <img src="equations/inline-dddb1a0f586a.svg" alt="q_s(\mu)" align="middle" />. Let
<img src="equations/math-db0d7edc830b.svg" alt="Z(t,\mu)=\Phi_t^\mu(q_s(\mu))." />
The crossing satisfies <img src="equations/inline-d853d8d86d95.svg" alt="S(Z(\tau(\mu),\mu))=0" align="middle" />. Differentiating gives
<img src="equations/math-bfd8aebc7462.svg" alt="DS(Z)\,[Z_\mu+F(Z,\mu)\tau&#x27;(\mu)]=0," />
and hence
<img src="equations/math-a1cf846f78b0.svg" alt="\tau&#x27;(\mu)=-\frac{DS(Z)Z_\mu}{DS(Z)F(Z,\mu)}." />
This expands the chain-rule step of the source argument for a varying parameter. The nonzero denominator remains essential.</p>
<p><strong>4. A horizontal section gives a scalar intersection coordinate.</strong> Write <img src="equations/inline-bd9715b22f46.svg" alt="Z=(U,V)" align="middle" /> and <img src="equations/inline-e2684cbca4a6.svg" alt="S(U,V)=V-\bar v" align="middle" />. Transversality becomes <img src="equations/inline-ad078258e8fa.svg" alt="F_2\ne0" align="middle" />. For <img src="equations/inline-6fa5f7be7204.svg" alt="\chi(\mu)=U(\tau(\mu),\mu)" align="middle" />,
<img src="equations/math-f9d57a89db36.svg" alt="\chi&#x27;(\mu)=U_\mu+F_1\tau&#x27;(\mu)=U_\mu-\frac{F_1}{F_2}V_\mu." />
The formula makes clear that smooth dependence does not imply monotonicity. Monotonicity requires a sign argument for this expression.</p>
<p><strong>5. Compute parameter derivatives from a variational equation.</strong> Differentiate <img src="equations/inline-d33b73a9a8a8.svg" alt="Z_t=F(Z,\mu)" align="middle" />:
<img src="equations/math-2e70e6e56378.svg" alt="\frac{dZ_\mu}{dt}=D_zF(Z,\mu)Z_\mu+F_\mu(Z,\mu),\qquad Z_\mu(0,\mu)=q_s&#x27;(\mu)." />
The initial derivative includes variation of the equilibrium, eigenvector, and nonlinear manifold graph. Differences of finitely many computed crossings do not by themselves establish a derivative sign along an entire parameter interval.</p>
<p><strong>6. The condition for crossing a fixed initial state.</strong> With a fixed target <img src="equations/inline-bd1407a8c7ac.svg" alt="(u_0,\bar v)" align="middle" /> on the section,
<img src="equations/math-f41866490210.svg" alt="g(\mu)=\chi(\mu)-u_0=0." />
If <img src="equations/inline-221b40c78269.svg" alt="g&#x27;(\mu_*)\ne0" align="middle" />, the local crossing is simple. A proof that <img src="equations/inline-02b0b5ff2a25.svg" alt="g&#x27;" align="middle" /> keeps one strict sign throughout an interval, together with opposite endpoint signs, would give exactly one root on that interval. Our right column locates the root numerically and keeps this global uniqueness condition distinct from the available evidence.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Our calculation</strong>
<p>Fix section y=4, track the branch of W^s(E_S(k)) near z₀=(3/25,4), and denote its prey coordinate by χ(4,k). The crossing condition is χ(4,k)=3/25.</p>
<strong>2. Our calculation</strong>
<p>We compute χ(4,1.08)≈0.120664406652 and χ(4,1.09)≈0.119343157133; the estimated zero is k*≈1.084976819222. A six-decimal k* is not exact stable-manifold membership.</p>
<details><summary><strong>Mathematical Details: 14.2 full proof and numerical evidence</strong></summary>
<p>For each fixed <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />, write the solution as <img src="equations/inline-988797c81f02.svg" alt="\phi_t^{(k)}(z_0)" align="middle" /> and define</p>
<p><img src="equations/math-39abb5cb0204.svg" alt="Mathematical formula"></p>
<p>Use the fixed section</p>
<p><img src="equations/math-8728338bb651.svg" alt="Mathematical formula"></p>
<p>Follow the intersection on the branch near <code>(0.12,4)</code>, denoted by</p>
<p><img src="equations/math-2653d6dc814c.svg" alt="Mathematical formula"></p>
<p>This notation selects one branch; it does not assert that the entire stable manifold intersects every horizontal section only once. As long as this intersection remains transverse and the selected branch persists, parameter dependence of the stable manifold and flow makes the intersection continuous in <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />.</p>
<p>The initial state <img src="equations/inline-a4473c4aa36c.svg" alt="z_0=(3/25,4)" align="middle" /> remains fixed, so the boundary passes through it when</p>
<p><img src="equations/math-71fd4310e7f0.svg" alt="Mathematical formula"></p>
<p>Numerical values are</p>
<table><tbody><tr><td><img src="equations/inline-8254c329a928.svg" alt="k" align="middle" /></td><td>Computed <img src="equations/inline-268c17fd3c31.svg" alt="\chi(4,k)" align="middle" /></td><td>Relative to the fixed <img src="equations/inline-e166a17646f4.svg" alt="x_0=0.12" align="middle" /></td></tr><tr><td><code>1.08</code></td><td><code>0.120664406652</code></td><td>Relevant intersection is to its right</td></tr><tr><td><img src="equations/inline-64db0fedbdbd.svg" alt="1.084976819222\ldots" align="middle" /></td><td><code>0.12</code></td><td>Boundary passes through it</td></tr><tr><td><code>1.09</code></td><td><code>0.119343157133</code></td><td>Relevant intersection is to its left</td></tr></tbody></table>
<p>With the P13 basin classification, the changing position relative to this local boundary explains the switch from the low-density destination to the high-density destination. The comparison concerns the <strong>initial state's position relative to the boundary</strong>; the initial state is not itself treated as an equilibrium for an eigenvalue calculation.</p>
<p>If an exact parameter <code>k_*</code> places <img src="equations/inline-1f0b48345dde.svg" alt="z_0" align="middle" /> in <img src="equations/inline-e7e9788a22fa.svg" alt="W^s(E_S(k_*))" align="middle" />, convergence to the saddle follows by definition. The rounded value <img src="equations/inline-a2cd81cd0c74.svg" alt="k=1.084977" align="middle" /> will generally not put the initial state exactly on the manifold. A trajectory can remain near the saddle for a long time and then depart toward a sink along an unstable direction. Rounded parameters and a long residence near the saddle therefore do not establish exact convergence to it.</p>
</details>
</td>
</tr></tbody>
</table>

### 14.3 Numerically locate the threshold from the stable eigendirection

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Brent (1973), Chapters 3–4; official SciPy algorithm and implementation</strong>: <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.brentq.html">Brent method and reference</a>, <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html">event integration</a>, <a href="https://github.com/scipy/scipy/blob/v1.16.3/scipy/optimize/Zeros/brentq.c">version-pinned brentq.c</a>. The event equation, interpolation formulas, bisection safeguard, and stopping rule are expanded here. Our inputs and accuracy checks are on the right.</p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<p><strong>1. Source and scope of the calculation.</strong> SciPy cites Chapters 3–4 of Brent (1973) for the root-finding method and notes that its extrapolation formula differs from some standard presentations. The formulas below follow the version-pinned <code>brentq.c</code> implementation. These are numerical algorithms, not ecological stability theorems.</p>
<p><strong>2. An event first requires a root in time.</strong> For a numerical trajectory <img src="equations/inline-f7eacb47ec21.svg" alt="z(t)" align="middle" /> and section function <img src="equations/inline-bffcd9000114.svg" alt="S(z)" align="middle" />, the event equation is
<img src="equations/math-de5a6bf276a2.svg" alt="h(t)=S(z(t))=0." />
The solver detects a sign change over a step and uses the continuous numerical interpolant <img src="equations/inline-c6267d697df5.svg" alt="\widehat z(t)" align="middle" /> to solve
<img src="equations/math-6ec282858a54.svg" alt="S(\widehat z(t_*))=0,\qquad t_*\in[\min(t_n,t_{n+1}),\max(t_n,t_{n+1})]." />
Thus the crossing is located within a step rather than replaced by the nearest output point. The official DOP853 documentation specifies a seventh-order dense-output polynomial. Integration may proceed from a larger original time to a smaller one.</p>
<p><strong>3. The concrete event example in the documentation.</strong> The official <code>solve_ivp</code> example uses a projectile:
<img src="equations/math-167ae11f1a9f.svg" alt="\dot q=v,\quad\dot v=-\tfrac12,\quad q(0)=0,\quad v(0)=10." />
Its solution is <img src="equations/inline-6329c9fbb67a.svg" alt="v(t)=10-t/2" align="middle" /> and <img src="equations/inline-cf88e3b72aff.svg" alt="q(t)=10t-t^2/4" align="middle" />. A downward ground crossing <img src="equations/inline-bb0990d08d50.svg" alt="S(q,v)=q" align="middle" /> occurs at <img src="equations/inline-c9860d436afd.svg" alt="t=40" align="middle" />; the apex event <img src="equations/inline-be8eccc12dfd.svg" alt="S(q,v)=v" align="middle" /> occurs at <img src="equations/inline-f94bc257eba2.svg" alt="t=20" align="middle" /> with <img src="equations/inline-4d88b6a45dd2.svg" alt="q=100" align="middle" />. The same event mechanism on the right uses <img src="equations/inline-40445da942a1.svg" alt="S(x,y)=y-4" align="middle" /> with our own vector field.</p>
<p><strong>4. The outer parameter solve requires a bracket.</strong> For a continuous residual <img src="equations/inline-cc5f2c2fc115.svg" alt="g(\mu)" align="middle" />, choose <img src="equations/inline-1eb7c54d5283.svg" alt="a,b" align="middle" /> satisfying
<img src="equations/math-7d4bfcca4df7.svg" alt="g(a)g(b)&lt;0." />
The algorithm retains a sign-changing bracket at each step. Our residual on the right is <img src="equations/inline-a7dd0c5f507f.svg" alt="g(k)=\chi(4,k)-0.12" align="middle" />.</p>
<p><strong>5. The actual interpolation formulas.</strong> Rename the source variables <code>xpre,xcur,xblk</code> as <img src="equations/inline-205830ca5b23.svg" alt="a,b,c" align="middle" />, with function values <img src="equations/inline-a517fda4e8df.svg" alt="g_a,g_b,g_c" align="middle" />. The current estimate is <img src="equations/inline-3e23e8160039.svg" alt="b" align="middle" /> and the opposite-sign bracket endpoint is <img src="equations/inline-2e7d2c03a950.svg" alt="c" align="middle" />. Define
<img src="equations/math-b68d68f7b782.svg" alt="\delta_{\rm tol}=\frac{\mathrm{xtol}+\mathrm{rtol}|b|}{2},\qquad s_{\rm bis}=\frac{c-b}{2}." />
When the previous step is sufficiently large and the current residual is smaller than the preceding one, the code attempts a fast step. If <img src="equations/inline-5d428c324800.svg" alt="a=c" align="middle" />, it uses the secant formula
<img src="equations/math-f82d9f4621b7.svg" alt="s_{\rm try}=-g_b\frac{b-a}{g_b-g_a}." />
With three distinct points, it forms
<img src="equations/math-d4200de7ad16.svg" alt="d_a=\frac{g_a-g_b}{a-b},\qquad d_c=\frac{g_c-g_b}{c-b}," />
and the extrapolation step
<img src="equations/math-eb03f68172f7.svg" alt="s_{\rm try}=-g_b\frac{g_cd_c-g_ad_a}{d_cd_a(g_c-g_a)}." />
This is the inverse-quadratic interpolation expression used by this implementation.</p>
<p><strong>6. Acceptance and bisection safeguards.</strong> Let <img src="equations/inline-1898a06f40f1.svg" alt="s_{\rm prev}" align="middle" /> denote the preceding step scale retained by the code. It accepts interpolation only if
<img src="equations/math-2af46c0de27f.svg" alt="2|s_{\rm try}|&lt;\min\bigl(|s_{\rm prev}|,\ 3|s_{\rm bis}|-\delta_{\rm tol}\bigr)." />
Otherwise it uses <img src="equations/inline-ae5aabba4b36.svg" alt="s_{\rm bis}" align="middle" />; it also bisects when the prerequisites for interpolation fail. A step smaller than <img src="equations/inline-2425aa43e327.svg" alt="\delta_{\rm tol}" align="middle" /> is replaced by a step of that size toward the bracket endpoint. The code then reevaluates <img src="equations/inline-d230c9e7fd4e.svg" alt="g_b" align="middle" /> and updates the sign-changing bracket.</p>
<p><strong>7. Stopping and the two layers of error.</strong> The code returns if <img src="equations/inline-2c7288c58205.svg" alt="g_b=0" align="middle" /> or <img src="equations/inline-d794ea670b67.svg" alt="|s_{\rm bis}|&lt;\delta_{\rm tol}" align="middle" />. This tolerance controls the root of the supplied residual function. In our calculation the residual itself is obtained from a tangent seed, ODE integration, and event location, so seed size, integration tolerances, and integrator must also be varied. If the exact residual satisfies <img src="equations/inline-90c49e428495.svg" alt="g&#x27;(k_*)\ne0" align="middle" />, a small residual error <img src="equations/inline-59a94416a2a3.svg" alt="\eta" align="middle" /> gives the first-order relation
<img src="equations/math-9bb03407f2d5.svg" alt="\Delta k\approx-\frac{\eta}{g&#x27;(k_*)}." />
A small outer root tolerance therefore does not remove inner manifold-computation error. The DOP853/Radau comparison on the right checks consistency of these two numerical layers.</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. Our calculation</strong>
<p>For each k solve the middle root E_S(k), find its stable eigenvector v_s, integrate backward from E_S±εv_s to the y=4 section, and solve the scalar residual by Brent's method.</p>
<strong>2. Our calculation</strong>
<p>DOP853 and Radau with two ε seed scales agree near k*≈1.084976819222. A grid of 37 k values displays one crossing, but no rigorous proof of exactly one crossing over all k∈[1,1.25] is supplied; the page labels this explicitly as numerical evidence.</p>
<details><summary><strong>Mathematical Details: 14.3 full proof and numerical evidence</strong></summary>
<p><strong>Step 1: find the saddle at the selected <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />.</strong> Compute the three feasible roots of <img src="equations/inline-d4737801d499.svg" alt="P_k" align="middle" />, select the middle root <img src="equations/inline-32fa5179c2d2.svg" alt="X_S(k)" align="middle" />, and recover <img src="equations/inline-88b72e5b860d.svg" alt="Y_S=980X_S/11-1" align="middle" />. Compute the original vector field's Jacobian and an eigenvector <img src="equations/inline-c07310b5bed0.svg" alt="v_s" align="middle" /> of its negative eigenvalue.</p>
<p><strong>Step 2: integrate backward from an approximate stable-manifold seed.</strong> Use a displacement controlled in predator density:</p>
<p><img src="equations/math-4a3244fe5faf.svg" alt="Mathematical formula"></p>
<p>Integrate the original equations toward smaller times until the first selected event <img src="equations/inline-06edc5335a98.svg" alt="y=4" align="middle" />, obtaining the prey coordinate <img src="equations/inline-268c17fd3c31.svg" alt="\chi(4,k)" align="middle" />. The seed lies on the tangent line and introduces a truncation error; changing <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" /> checks its influence.</p>
<p><strong>Step 3: solve for the section residual.</strong> Use</p>
<p><img src="equations/math-2c48d92122e5.svg" alt="Mathematical formula"></p>
<p>in Brent's method on a bracket with opposite computed signs. The report uses two nearby bracketing parameters; this page recomputes on <code>[1.0849,1.0851]</code>.</p>
<table><tbody><tr><td>Check</td><td>Integrator</td><td>Stable-tangent seed displacement</td><td>Relative / absolute tolerance</td><td>Maximum time step</td></tr><tr><td>Main calculation</td><td>DOP853</td><td><img src="equations/inline-5d943cc54cfb.svg" alt="10^{-5}" align="middle" /></td><td><img src="equations/inline-b6e32a066db0.svg" alt="10^{-10}/10^{-13}" align="middle" /></td><td><code>0.1</code></td></tr><tr><td>Refined calculation</td><td>Radau</td><td><img src="equations/inline-01c970e4aa1a.svg" alt="10^{-6}" align="middle" /></td><td><img src="equations/inline-0828afa57732.svg" alt="10^{-11}/10^{-14}" align="middle" /></td><td><code>0.05</code></td></tr></tbody></table>
<p>The recomputed values are</p>
<p><img src="equations/math-ada32052c771.svg" alt="Mathematical formula"></p>
<p>They differ by about <img src="equations/inline-5d6560a3e10d.svg" alt="3.5\times10^{-13}" align="middle" /> and agree with the report's saved estimates. This is a numerical consistency check, not a rigorous interval error bound. Forward integration to <img src="equations/inline-7409530c24ec.svg" alt="t=160" align="middle" /> at <img src="equations/inline-af7af9f7a879.svg" alt="k=1.08" align="middle" /> and <code>1.09</code> approaches, respectively,</p>
<p><img src="equations/math-77363236f17c.svg" alt="Mathematical formula"></p>
<p><strong>What supports the slide's “exactly once on the whole interval”?</strong> The original recomputation script saves 37 section samples across <code>[1,1.25]</code>. It checks that the sampled <img src="equations/inline-8d50b5beb7fe.svg" alt="\chi" align="middle" /> values decrease and that the two solvers' intersection estimates differ by less than <img src="equations/inline-95f0d33190cd.svg" alt="10^{-8}" align="middle" />. These observations support the pictured single switch. Decrease on a finite sample cannot prove monotonicity between all sample points or exclude additional zeros on the continuous interval. The supplied report §4.6, data and code do not provide a further analytic monotonicity proof or validated interval computation. This part is therefore recorded here as <strong>numerical evidence</strong>.</p>
<p>The analytic results in 14.1 establish three equilibria, two stable sinks, and absence of cycles and saddle loops across the full interval. The recomputed numerical results establish the displayed manifold intersections, threshold estimate and two trajectory outcomes. Their respective supporting calculations are explicit.</p>
<p><a href="figures/basin-switching.py">Plotting and verification code</a> · <a href="figures/basin-switching-checks.json">Recomputed results</a> · <a href="../references/report-v9/Figure_Data/Figure_17_Numerical_Switching_Threshold.json">Report's saved threshold</a> · <a href="../references/report-v9/Figure_Data/Figure_17_Basin_Boundary_Section_Crossings.csv">Report's section data</a> · <a href="../references/report-v9/Report_Group2_v9.pdf">Report §4.6 / Figure 17</a></p>
</details>
</td>
</tr></tbody>
</table>

