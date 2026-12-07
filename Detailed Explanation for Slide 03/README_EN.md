[Back to contents](../README_EN.md) · [中文](README.md) · **English**

[Previous：Slide 02](../Detailed%20Explanation%20for%20Slide%2002/README_EN.md) · [Next：Slide 04](../Detailed%20Explanation%20for%20Slide%2004/README_EN.md)

# Slide 03 — Predator Invasion, Extinction and Permanence

> One threshold for predator invasion and permanence

Start from boundary equilibria and the invasion rate, then establish the full conditions for predator extinction and uniform permanence.

## 01 — Mathematical Questions

- Which equilibria lie on the extinction boundary, and what do they represent?
- When can a rare predator increase in a prey-only population?
- How do we obtain extinction or uniform permanence for every positive initial state from this local question?

## 02 — Main Results

### Boundary Equilibria

The predator–prey system has two boundary equilibria in the nonnegative state space:

![Boundary equilibria E₀=(0,0) and E₁=(k,0)](equations/eq-005.svg)

At the origin, the Jacobian is

![Jacobian at E₀](equations/eq-014.svg)

with eigenvalues $`r\gt 0`$ and $`-d\lt 0`$. Therefore **$`E_0`$ is a saddle**. Without predators, the invariant prey axis $`y=0`$ obeys

![\dot x=rx(1-x/k)(1+\alpha x).](equations/math-5faa79203b5d.svg)

For every $`x(0)\gt 0`$, the derivative is positive on $`0\lt x\lt k`$ and negative on $`x\gt k`$. Thus

![\boxed{(x(t),0)\longrightarrow(k,0).}](equations/math-b72409c94322.svg)

This is convergence along the prey axis. Stability in the full two-dimensional system also depends on the predator direction.

### Predator Invasion Threshold

For $`y\gt 0`$, the net per-capita growth rate of predators is

![\frac{\dot y}{y}=\frac{emx}{\beta+y}-d.](equations/math-ff1f121f1b7c.svg)

Near the prey-only state $`(x,y)\to(k,0)`$, its rare-predator limit is

![Derivation of the invasion growth rate](equations/eq-032.svg)

Since $`\beta\gt 0`$, the sign depends on $`emk-d\beta`$:

| Parameter condition | Invasion eigenvalue $`\lambda_{\mathrm{inv}}`$ | Local result |
|:---|:---:|:---|
| $`emk\lt d\beta`$ | $`\lt 0`$ | Rare predators decline |
| $`emk=d\beta`$ | $`=0`$ | Nonhyperbolic threshold |
| $`emk\gt d\beta`$ | $`\gt 0`$ | Rare predators grow |

**Important distinction:** the invasion eigenvalue is a **local** statement at $`E_1`$. Global conclusions from all feasible positive starting states require additional proofs.

### Extinction vs Permanence

**Extinction.** If $`emk\le d\beta`$, every initial state with $`x_0\gt 0`$ and $`y_0\ge0`$ satisfies

![(x(t),y(t))\longrightarrow(k,0).](equations/math-a40881a0ea0e.svg)

Predators go extinct and prey approach their carrying capacity.

**Uniform permanence.** If $`emk\gt d\beta`$, there are constants $`\varepsilon_x,\varepsilon_y\gt 0`$, shared by every strictly positive initial state, such that

![\begin{aligned} \liminf_{t\to\infty}x(t)&\ge\varepsilon_x,\\ \liminf_{t\to\infty}y(t)&\ge\varepsilon_y. \end{aligned}](equations/math-948df8299c2c.svg)

Both species remain away from extinction at long times. This does not require convergence to one equilibrium; persistent oscillation is also compatible with permanence.

For extinction, use the Lyapunov function

![V(x,y)=x-k-k\ln(x/k)+y/e.](equations/math-804e99d866fc.svg)

Differentiation along trajectories of the original model gives

![\dot V=-\frac r k(x-k)^2(1+\alpha x) +\frac{y(emk-d\beta-dy)}{e(\beta+y)}.](equations/math-56c973b98b8a.svg)

When $`emk\le d\beta`$, $`\dot V\lt 0`$ except at $`E_1`$. **The extinction result also covers the equality case.**

For $`emk\gt d\beta`$, a weighted total $`W=ex+y`$ first gives a common ultimate upper bound. Low-density recovery estimates and boundary repulsion then provide positive lower bounds independent of the initial state. **A positive invasion eigenvalue alone is not a full permanence proof.**

## 03 — Literature & Mathematical Analysis

Both columns contain expandable mathematical details. The left follows the actual source equations and theorem locations; the right retains the full calculations for our model. Intermediate algebra added to explain a source is identified where it is used.

### 3.1 · Boundary equilibria and axial dynamics

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), Eq. (2.1), §§3.1.1 and 3.2.1.</strong> The actual axis equations, four derivatives, boundary Jacobians and axis solutions.</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>Source location and actual equations</h4>
<p><strong>Haque (2011), Eq. (2.1), §3.1.1, the Jacobian in §3.2, and §3.2.1, printed pp. 2–3.</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">Paper</a>. The source combines logistic prey growth, a Beddington–DeAngelis response, and predator competition:</p>
<p><img src="equations/math-35865b4b8bea.svg" alt="Q=ax+by+c,\quad F_1=rx(1-x/k)-\frac{mxy}{Q},\quad F_2=\frac{emxy}{Q}-dy-hy^2." /></p>
<p>All parameters are positive. Here <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /> measures prey saturation, <img src="equations/inline-3e23e8160039.svg" alt="b" align="middle" /> predator interference, and <img src="equations/inline-aaa9402664f1.svg" alt="h" align="middle" /> predator competition; none is our weak-Allee coefficient <img src="equations/inline-4893e9df8b54.svg" alt="\alpha" align="middle" />. The intermediate differentiation and axis solutions below expand the source's compressed calculations, using its actual equations.</p>
<h4>Step 1: solve on both axes</h4>
<p>For <img src="equations/inline-c49641d768f5.svg" alt="y=0" align="middle" />, the second equation vanishes and</p>
<p><img src="equations/math-7d8c3a15ba6e.svg" alt="F_1(x,0)=rx(1-x/k)=0\iff x=0\ \text{or}\ x=k." /></p>
<p>For <img src="equations/inline-794d66ff4ebd.svg" alt="x=0" align="middle" />, the first equation vanishes and</p>
<p><img src="equations/math-dcfb11e746f3.svg" alt="F_2(0,y)=-y(d+hy)=0." /></p>
<p>The algebraic roots are <img src="equations/inline-377aea2a1913.svg" alt="0,-d/h" align="middle" />, and only <img src="equations/inline-5feceb66ffc8.svg" alt="0" align="middle" /> is nonnegative. Thus the boundary equilibria are</p>
<p><img src="equations/math-dd6f3c3d93b9.svg" alt="E_0=(0,0),\qquad E_1=(k,0)." /></p>
<p>Both components of the velocity must vanish. One equation vanishing automatically on an axis does not remove the other equation.</p>
<h4>Step 2: compute every Jacobian entry</h4>
<p>Since <img src="equations/inline-bf69af5152a7.svg" alt="Q_x=a" align="middle" /> and <img src="equations/inline-f5266de07eb0.svg" alt="Q_y=b" align="middle" />, the quotient rule gives</p>
<p><img src="equations/math-83870d3b070a.svg" alt="\partial_x\frac{xy}{Q}=\frac{yQ-axy}{Q^2}=\frac{y(by+c)}{Q^2},\qquad
\partial_y\frac{xy}{Q}=\frac{xQ-bxy}{Q^2}=\frac{x(ax+c)}{Q^2}." /></p>
<p>Therefore</p>
<p><img src="equations/math-13172486019b.svg" alt="\begin{aligned}
F_{1x}&amp;=r(1-2x/k)-\frac{my}{Q}+\frac{amxy}{Q^2},\\
F_{1y}&amp;=-\frac{mx}{Q}+\frac{bmxy}{Q^2}=-\frac{mx(ax+c)}{Q^2},\\
F_{2x}&amp;=\frac{emy}{Q}-\frac{aemxy}{Q^2}=\frac{emy(by+c)}{Q^2},\\
F_{2y}&amp;=\frac{emx}{Q}-\frac{bemxy}{Q^2}-d-2hy.
\end{aligned}" /></p>
<p>In particular, <img src="equations/inline-75898ec86e83.svg" alt="-2hy" align="middle" /> comes from predator competition, while <img src="equations/inline-50e09407a18b.svg" alt="-d" align="middle" /> comes from mortality. These are the four entries of the source's §3.2 matrix, with rows indexed by the two equations and columns by the perturbed variable.</p>
<h4>Step 3: substitute the origin and solve its characteristic equation</h4>
<p>At the origin <img src="equations/inline-33b0fbe5f5ed.svg" alt="Q=c&gt;0" align="middle" />, and every predation contribution containing a density vanishes:</p>
<p><img src="equations/math-116491eefc2e.svg" alt="J(E_0)=\begin{pmatrix}r&amp;0\\0&amp;-d\end{pmatrix},\qquad
\det(\lambda I-J)=(\lambda-r)(\lambda+d)." /></p>
<p>The eigenvalues are <img src="equations/inline-0bb4ec6f19b1.svg" alt="r&gt;0" align="middle" /> and <img src="equations/inline-479c99761253.svg" alt="-d&lt;0" align="middle" />, with eigenvectors on the two coordinate axes. The linear perturbations satisfy</p>
<p><img src="equations/math-d1d3f98d078b.svg" alt="\dot u=ru,\quad\dot v=-dv,\qquad u(t)=u_0e^{rt},\quad v(t)=v_0e^{-dt}." /></p>
<p>One direction grows and the other decays, making the origin a hyperbolic saddle. The source identifies the predator axis as its stable manifold; the next calculation checks the dynamics on that axis directly.</p>
<h4>Step 4: solve the actual boundary equations</h4>
<p>On the prey axis the logistic equation separates:</p>
<p><img src="equations/math-25d9d021a0db.svg" alt="\frac{dx}{x(1-x/k)}=r\,dt,\qquad
\log\frac{x}{|k-x|}=rt+C," /></p>
<p><img src="equations/math-bbe0d63d00e3.svg" alt="x(t)=\frac{k}{1+(k/x_0-1)e^{-rt}}\longrightarrow k\qquad(x_0&gt;0)." /></p>
<p>The solution increases below <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />, decreases above <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />, and stays constant at <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />. Uniqueness prevents crossing of the equilibrium.</p>
<p>On the predator axis, separation of <img src="equations/inline-9bf22fda14d4.svg" alt="\dot y=-dy-hy^2" align="middle" /> gives</p>
<p><img src="equations/math-11fec8dc855d.svg" alt="y(t)=\frac{d y_0e^{-dt}}{d+h y_0(1-e^{-dt})}\longrightarrow0." /></p>
<p>Consequently every nonnegative predator-axis state approaches <img src="equations/inline-535f17963fb5.svg" alt="E_0" align="middle" />, while every positive prey-axis state approaches <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" />. This is the boundary geometry expressed through equations and their solutions.</p>
<h4>Step 5: substitute the prey-only equilibrium</h4>
<p>With <img src="equations/inline-63067773b0e6.svg" alt="q_0=ak+c" align="middle" />, the same four derivatives give</p>
<p><img src="equations/math-c6bebae16a52.svg" alt="J(E_1)=\begin{pmatrix}-r&amp;-mk/q_0\\0&amp;emk/q_0-d\end{pmatrix}." /></p>
<p>The first eigenvalue describes recovery along the prey axis; the second measures the response to rare predators. This is the starting point of the next source calculation.</p>
<p><strong>Mapping to the right column.</strong> Our denominator is <img src="equations/inline-ced5e520079a.svg" alt="\beta+y" align="middle" />, our prey growth has a weak-Allee factor, and our predator equation has no <img src="equations/inline-a1a94987fba6.svg" alt="-hy^2" align="middle" /> term. Each Jacobian must therefore be differentiated from its own equations.</p>
<h4>Supplement: verify the nonlinear-to-linear step and the axis limits</h4>
<p>The right column explains the linearization principle in detail. For the source equations the denominator is at least <img src="equations/inline-c622de46fcfe.svg" alt="c&gt;0" align="middle" />, so both components are smooth on a neighbourhood of every nonnegative state. For <img src="equations/inline-3c131a509820.svg" alt="z=(u,v)" align="middle" /> near a source equilibrium <img src="equations/inline-a9f51566bd67.svg" alt="E" align="middle" />, Taylor's formula gives</p>
<p><img src="equations/math-a09b8670a472.svg" alt="F(E+z)=F(E)+DF(E)z+R(z),\qquad \|R(z)\|\le K\|z\|^2." /></p>
<p>Here <img src="equations/inline-42ca639465c9.svg" alt="F(E)=0" align="middle" />, which is why no constant term remains. For an eigenvector <img src="equations/inline-8e35c2cd3bf6.svg" alt="q" align="middle" /> with <img src="equations/inline-392da14b1916.svg" alt="Jq=\lambda q" align="middle" />,</p>
<p><img src="equations/math-8ae428315ad1.svg" alt="\frac{d}{dt}(e^{\lambda t}q)=\lambda e^{\lambda t}q=J(e^{\lambda t}q)." /></p>
<p>Thus an eigenvalue is a growth rate for a perturbation mode, not a growth rate of the equilibrium itself. At <img src="equations/inline-535f17963fb5.svg" alt="E_0" align="middle" />, the exact nonlinear predator-axis solution above tends to zero, whereas every positive prey-axis solution tends to <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />. Arbitrarily small prey-axis perturbations therefore eventually leave a fixed small neighbourhood of the origin. This directly proves instability using the source nonlinear equations, in addition to the two-eigenvalue test.</p>
<p>The prey-axis convergence can also be proved without using its explicit solution. For <img src="equations/inline-99880f121f12.svg" alt="0&lt;x_0&lt;k" align="middle" />, uniqueness prevents crossing <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />, and <img src="equations/inline-a014f1f2d8cb.svg" alt="\dot x&gt;0" align="middle" /> gives a limit <img src="equations/inline-ff9dbd8529f1.svg" alt="\ell\in[x_0,k]" align="middle" />. If <img src="equations/inline-a90642059871.svg" alt="\ell&lt;k" align="middle" />, continuity gives <img src="equations/inline-7f717f224a3e.svg" alt="\dot x\ge r\ell(1-\ell/k)/2&gt;0" align="middle" /> eventually, contradicting boundedness. For <img src="equations/inline-e5f58406bc56.svg" alt="x_0&gt;k" align="middle" />, the solution decreases with a lower bound <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />. A limit <img src="equations/inline-47dffd315b1f.svg" alt="\ell&gt;k" align="middle" /> would give <img src="equations/inline-bbf3c5b9cef4.svg" alt="\dot x\le r\ell(1-\ell/k)/2&lt;0" align="middle" /> eventually, contradicting that lower bound. The remaining case is <img src="equations/inline-594cca1a76b3.svg" alt="x(t)\equiv k" align="middle" />.</p>
<p>This argument also shows stability relative to the positive prey axis: the solution stays between <img src="equations/inline-3078a09641b0.svg" alt="x_0" align="middle" /> and <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />, so <img src="equations/inline-0a2645da66dd.svg" alt="|x(t)-k|\le|x_0-k|" align="middle" />. Stability in the full quadrant additionally requires the predator eigenvalue in 3.2.</p>
<p>For a reproducible source-model illustration, choose <img src="equations/inline-b009f45cac79.svg" alt="r=0.806,k=100,d=0.3,h=0.01" align="middle" /> from Table 7, selecting <img src="equations/inline-fc60285c6dea.svg" alt="k=100" align="middle" /> within its range. The following values are evaluations of the exact axis solutions, not coordinates transcribed from a source figure. Each prey column assumes <img src="equations/inline-10fe1475be93.svg" alt="y_0=0" align="middle" />; the predator column separately assumes <img src="equations/inline-dce0da5bc13b.svg" alt="x_0=0,y_0=10" align="middle" />.</p>
<table>
<thead>
<tr>
<th><img src="equations/inline-e3b98a4da31a.svg" alt="t" align="middle" /></th>
<th style="text-align:right">prey, <img src="equations/inline-28f3c5f43cb0.svg" alt="x_0=10" align="middle" /></th>
<th style="text-align:right">prey, <img src="equations/inline-4b098ca9aebf.svg" alt="x_0=60" align="middle" /></th>
<th style="text-align:right">prey, <img src="equations/inline-4cf2c9fd016c.svg" alt="x_0=140" align="middle" /></th>
<th style="text-align:right">predator, <img src="equations/inline-d0e213320474.svg" alt="y_0=10" align="middle" /></th>
</tr>
</thead>
<tbody>
<tr>
<td><img src="equations/inline-5feceb66ffc8.svg" alt="0" align="middle" /></td>
<td style="text-align:right">10</td>
<td style="text-align:right">60</td>
<td style="text-align:right">140</td>
<td style="text-align:right">10</td>
</tr>
<tr>
<td><img src="equations/inline-ef2d127de37b.svg" alt="5" align="middle" /></td>
<td style="text-align:right">86.209203</td>
<td style="text-align:right">98.828921</td>
<td style="text-align:right">100.510430</td>
<td style="text-align:right">1.772342</td>
</tr>
<tr>
<td><img src="equations/inline-4a44dc153642.svg" alt="10" align="middle" /></td>
<td style="text-align:right">99.716472</td>
<td style="text-align:right">99.978943</td>
<td style="text-align:right">100.009027</td>
<td style="text-align:right">0.378109</td>
</tr>
</tbody>
</table>
<p>The formulas prove the limits for every admissible initial density; the table illustrates those proven limits for particular starts.</p>

</details>
</td>
<td width="50%" valign="top">
<p>In our model set y=0 and solve x f(x)=0 to obtain nonnegative x=0,k; on x=0, ẏ=−dy permits only y=0. Here J(E₀)=diag(r,−d), making E₀ a saddle. On the prey axis, ẋ&gt;0 below k and ẋ&lt;0 above k, so every positive prey-only solution approaches E₁=(k,0).</p>
<details><summary><strong>Mathematical Details: 3.1 complete matched derivation</strong></summary>
<blockquote>E₀ = (0,0) is a saddle. In the absence of predators, a positive prey population approaches E₁ = (k,0).</blockquote>
<h6>3.1.1 Derivation of the Boundary Equilibria</h6>
<p>For our model,</p>
<p><img src="equations/eq-001.svg" alt="Original predator–prey equations and f(x)"></p>
<p>All parameters are positive. At an equilibrium, the derivatives of both state variables must vanish simultaneously:</p>
<p><img src="equations/eq-002.svg" alt="dx/dt = dy/dt = 0"></p>
<p><strong>Case 1: the prey axis (y = 0).</strong> The predator equation is automatically zero, while the prey equation reduces to weak Allee growth. Setting its growth rate to zero gives:</p>
<p><img src="equations/eq-003.svg" alt="Setting y = 0 yields x = 0, k, or −1/α"></p>
<p>The negative root −1/α is inadmissible because population densities must be nonnegative.</p>
<p><strong>Case 2: the predator axis (x = 0).</strong> There is no gain from feeding. Since d &gt; 0, the predator equation vanishes only at y = 0.</p>
<p><img src="equations/eq-004.svg" alt="Setting x = 0 gives dy/dt = −dy = 0, hence y = 0"></p>
<p>Therefore, there are exactly two boundary equilibria in the nonnegative state space:</p>
<p><img src="equations/eq-005.svg" alt="E₀ = (0,0), E₁ = (k,0)"></p>
<p><img src="figures/boundary-equilibria.svg" alt="Boundary versus interior equilibria"></p>
<p><em>E₀ represents the absence of both populations. E₁ is the prey-only equilibrium. The interior point E</em> illustrates the location of a coexistence equilibrium, if one exists.*</p>
<details>
<summary><b>Mathematical Details: Definition of an Equilibrium Point</b></summary>
<p>For a two-dimensional autonomous ODE, each state (x,y) has a velocity vector (F(x,y),G(x,y)). An equilibrium is a state at which this vector is zero:</p>
<p><img src="equations/eq-006.svg" alt="General autonomous system and equilibrium condition"></p>
<p><img src="figures/equilibrium-vector.svg" alt="Velocity vectors at ordinary states and equilibria"></p>
<p>Both derivatives must vanish simultaneously. If only the prey derivative is zero while the predator population continues to change, the system is not at equilibrium.</p>
<p>For an autonomous system with unique solutions, a solution starting at an equilibrium remains there. An equilibrium need not be stable. Stability asks whether sufficiently small perturbations remain nearby; asymptotic stability also requires convergence back to the equilibrium.</p>
</details>
<details>
<summary><b>Mathematical Details: Boundary and Coexistence Equilibria</b></summary>
<p>Population densities are nonnegative, so the state space of this model is</p>
<p><img src="equations/eq-007.svg" alt="Nonnegative quadrant Ω"></p>
<table><tbody><tr><td>Type</td><td>Mathematical condition</td><td>Ecological meaning</td></tr><tr><td>Boundary equilibrium</td><td>x = 0 or y = 0</td><td>At least one population is absent</td></tr><tr><td>Coexistence equilibrium</td><td>x &gt; 0 and y &gt; 0</td><td>Both populations are present</td></tr></tbody></table>
<p>Boundary equilibria lie on the boundary of the state space; strictly positive coexistence equilibria lie in its interior. Solving the equations on the axes does not determine the existence or number of interior equilibria.</p>
</details>
<h6>3.1.2 Saddle Property of the Origin E₀</h6>
<p><strong>Result on Slide 03: E₀ = (0,0) is a saddle.</strong></p>
<p>For our model, the Jacobian matrix is</p>
<p><img src="equations/eq-008.svg" alt="Full Jacobian of the original model"></p>
<details>
<summary><b>Mathematical Details: Complete Derivation of the Jacobian</b></summary>
<p>Define the right-hand sides F and G. The Jacobian consists of their first partial derivatives:</p>
<p><img src="equations/eq-009.svg" alt="F, G and the definition of J"></p>
<p><strong>1. Partial derivative of F with respect to x.</strong> Hold y fixed and apply the product rule. The predation term is linear in x, with coefficient my/(β+y).</p>
<p><img src="equations/eq-010.svg" alt="Product rule and Fₓ"></p>
<p><strong>2. Partial derivative of F with respect to y.</strong> Prey growth is independent of y. Apply the quotient rule to y/(β+y), then multiply by −mx.</p>
<p><img src="equations/eq-011.svg" alt="Quotient rule and Fᵧ"></p>
<p><strong>3. Partial derivative of G with respect to x.</strong> Hold y fixed. Feeding gain is linear in x and mortality is independent of x, giving Gₓ directly.</p>
<p><strong>4. Partial derivative of G with respect to y.</strong> Use the same quotient rule, multiply the result by emx, and subtract the derivative d of the mortality term.</p>
<p><img src="equations/eq-012.svg" alt="Gₓ and Gᵧ"></p>
<p>Placing these four partial derivatives in the corresponding matrix positions gives the Jacobian above.</p>
</details>
<p><strong>Step 1 — Evaluate the Jacobian at the origin</strong></p>
<p>Substitute the boundary equilibrium E₀ = (0,0) from Slide 03 into the Jacobian. From the prey growth function in Slide 02, f(0) = r.</p>
<p><img src="equations/eq-013.svg" alt="Four Jacobian entries evaluated at the origin"></p>
<p>Therefore,</p>
<p><img src="equations/eq-014.svg" alt="J(E₀) = diag(r,−d)"></p>
<p><strong>Step 2 — Compute the eigenvalues</strong></p>
<p>Solve the characteristic equation det(J(E₀) − λI) = 0:</p>
<p><img src="equations/eq-015.svg" alt="Characteristic equation of J(E₀)"></p>
<p>Since r and d are positive, we obtain two real eigenvalues of opposite signs and their corresponding eigenvectors:</p>
<p><img src="equations/eq-016.svg" alt="λ₁ = r &gt; 0, λ₂ = −d &lt; 0 and corresponding eigenvectors"></p>
<p><strong>Step 3 — Classify the equilibrium</strong></p>
<p>Both eigenvalues are nonzero and have opposite signs. Hence E₀ is a hyperbolic equilibrium, and the linearisation theorem for hyperbolic equilibria implies that it is a saddle point.</p>
<p><img src="figures/saddle-quadrant.svg" alt="Local saddle structure near the origin"></p>
<p><em>Phase portrait of the linearised system in the nonnegative quadrant with r = d = 1. Orange indicates the unstable direction, and blue the stable direction. The curves are trajectories of this illustrative linear system.</em></p>
<table><tbody><tr><td>Perturbation direction</td><td>Mathematical behaviour</td><td>Ecological meaning</td></tr><tr><td>Prey direction</td><td>Exponential growth direction</td><td>Rare prey can grow in the absence of predators</td></tr><tr><td>Predator direction</td><td>Exponential decay direction</td><td>Predators decline when prey are absent</td></tr></tbody></table>
<p><strong>Conclusion: E₀ = (0,0) is a saddle point and is unstable.</strong></p>
<details>
<summary><b>Mathematical Details: Mathematical Properties of a Saddle Point</b></summary>
<p>Consider a simple two-dimensional linear system. One variable grows exponentially and the other decays exponentially:</p>
<p><img src="equations/eq-017.svg" alt="Linear saddle system and its analytical solutions"></p>
<p><img src="figures/saddle-full-plane.svg" alt="Full-plane phase portrait of a linear saddle"></p>
<p><em>For this linear example, uv is constant along trajectories. The full plane illustrates the mathematical geometry; the ecological model is restricted to the nonnegative quadrant.</em></p>
<p>Set u₀ = v₀ = 0.1:</p>
<table><tbody><tr><td>Time t</td><td>u(t)</td><td>v(t)</td></tr><tr><td>0</td><td>0.1000</td><td>0.1000</td></tr><tr><td>1</td><td>0.2718</td><td>0.0368</td></tr><tr><td>2</td><td>0.7389</td><td>0.0135</td></tr><tr><td>3</td><td>2.0086</td><td>0.0050</td></tr></tbody></table>
<p>Perturbations along the v-axis decay, while those along the u-axis grow. Even though the v component tends to zero, a trajectory with nonzero initial u eventually moves away from the origin in this linear system. A saddle has both stable and unstable directions and is unstable as an equilibrium.</p>
</details>
<details>
<summary><b>Mathematical Details: Linearisation and the Jacobian</b></summary>
<p>For a general nonlinear autonomous system, introduce small perturbations u and v around an equilibrium E<em> = (x</em>,y<em>). Since both right-hand sides vanish at E</em>, a first-order Taylor expansion gives</p>
<p><img src="equations/eq-018.svg" alt="First-order Taylor expansion around an equilibrium"></p>
<p>All partial derivatives are evaluated at E*. For a twice continuously differentiable system, the remainders are of second order in the perturbation. In matrix form,</p>
<p><img src="equations/eq-019.svg" alt="Perturbation equation in Jacobian matrix form"></p>
<p><img src="figures/jacobian-meaning.svg" alt="Meaning of the four Jacobian entries"></p>
<p>The rows identify the affected growth rates, while the columns identify the perturbed state variables. For instance, Fᵧ describes the local effect of a small change in predator density on the prey growth rate.</p>
<p>Linearisation therefore approximates the nonlinear motion near an equilibrium by a linear system. If the equilibrium is hyperbolic, meaning that every eigenvalue has nonzero real part, linearisation determines its local dynamical type. The origin in our model satisfies this condition, with eigenvalues r &gt; 0 and −d &lt; 0.</p>
</details>
<details>
<summary><b>Mathematical Details: Eigenvalues and Local Stability</b></summary>
<p>For a linear system, let z be the perturbation vector, v an eigenvector of J, and λ its associated eigenvalue. The solution along this eigenvector has an exponential form:</p>
<p><img src="equations/eq-020.svg" alt="Linear system, eigenvector condition and eigenmode solution"></p>
<p>Differentiate this expression and apply the eigenvector relation to verify that it solves the linear ODE:</p>
<p><img src="equations/eq-021.svg" alt="Verification of the eigenmode solution"></p>
<p><img src="figures/eigenvalue-growth.svg" alt="Effect of real eigenvalues on perturbations"></p>
<p><em>An initial perturbation of amplitude 1 under three different real eigenvalues.</em></p>
<table><tbody><tr><td>Real eigenvalue</td><td>Perturbation along the eigenvector</td></tr><tr><td>λ &gt; 0</td><td>Exponential growth</td></tr><tr><td>λ &lt; 0</td><td>Exponential decay</td></tr><tr><td>λ = 0</td><td>Constant along this direction in the linear system</td></tr></tbody></table>
<p>For complex eigenvalues, the real part determines the exponential envelope. Eigenvalues with zero real part do not generally allow the stability of the nonlinear system to be decided by linearisation alone. For the origin of our model, two real eigenvalues of opposite signs already establish the saddle property.</p>
</details>
<h6>3.1.3 Convergence of the Prey-only State</h6>
<p><strong>Result on Slide 03: in the absence of predators, every positive initial prey population approaches E₁ = (k,0).</strong></p>
<p>Set y = 0. The predator derivative vanishes, and the prey axis is invariant. On this axis, the original system reduces to</p>
<p><img src="equations/eq-022.svg" alt="One-dimensional prey-only ODE"></p>
<p>For x &gt; 0, both rx and 1 + αx are positive. The sign of h(x) is therefore determined by the resource-limitation factor 1 − x/k:</p>
<p><img src="equations/eq-023.svg" alt="Sign classification of the prey growth rate"></p>
<p><img src="figures/prey-phase-line.svg" alt="Phase line of the prey-only equation"></p>
<p>Below carrying capacity, prey density increases monotonically; above it, prey density decreases monotonically. Combining uniqueness of solutions with monotone convergence gives</p>
<p><img src="equations/eq-024.svg" alt="Every solution with x(0)&gt;0 and y(0)=0 tends to (k,0)"></p>
<p><img src="figures/prey-trajectories.svg" alt="Prey trajectories from different positive initial densities"></p>
<p><em>Numerical example: r = 1, k = 10, α = 0.4, and y₀ = 0, with initial prey densities 1, 6 and 14. The curves are integrated using fourth-order Runge–Kutta (RK4, step size 0.01).</em></p>
<details>
<summary><b>Mathematical Details: Phase Line Analysis</b></summary>
<p>For a scalar autonomous ODE dx/dt = h(x), the sign of h(x) at each state gives its instantaneous direction of motion.</p>
<table><tbody><tr><td>Sign of the derivative</td><td>Direction on the phase line</td></tr><tr><td>h(x) &gt; 0</td><td>Right, increasing state</td></tr><tr><td>h(x) &lt; 0</td><td>Left, decreasing state</td></tr><tr><td>h(x) = 0</td><td>Equilibrium</td></tr></tbody></table>
<p>Phase line analysis does not require an analytical solution. For our model, h(x) is positive on (0,k) and negative on (k,∞), so arrows on both sides point toward k. The origin repels trajectories along the positive prey axis. This phase line describes the dynamics restricted to the prey axis.</p>
</details>
<details>
<summary><b>Mathematical Details: Rigorous Convergence Proof</b></summary>
<p><strong>Case 1: initial density below carrying capacity.</strong> Suppose 0 &lt; x₀ &lt; k. Then h(x) &gt; 0. By uniqueness of solutions, the trajectory cannot cross the equilibrium k. It is therefore monotonically increasing and bounded above by k. The right-hand side is smooth and the trajectory is bounded, so the solution extends to all positive times. Monotone convergence gives a limit L:</p>
<p><img src="equations/eq-025.svg" alt="Monotonicity, boundedness and existence of a limit below k"></p>
<p>Suppose L &lt; k. Since L ≥ x₀ &gt; 0, we have h(L) &gt; 0:</p>
<p><img src="equations/eq-026.svg" alt="If L &lt; k, then h(L)&gt;0"></p>
<p>By continuity of h, there are a constant c &gt; 0 and a time T such that the derivative is at least c for t ≥ T. Integrating gives</p>
<p><img src="equations/eq-027.svg" alt="A strictly positive lower bound on the derivative contradicts boundedness"></p>
<p>This contradicts x(t) ≤ k. Thus L = k.</p>
<p><strong>Case 2: initial density above carrying capacity.</strong> Suppose x₀ &gt; k. Then h(x) &lt; 0. By uniqueness, the trajectory cannot cross k. It decreases monotonically and is bounded below by k. The bounded trajectory extends to all positive times and converges to some L ≥ k:</p>
<p><img src="equations/eq-028.svg" alt="Monotonicity, boundedness and existence of a limit above k"></p>
<p>If L &gt; k, then h(L) &lt; 0. By continuity, there are c &gt; 0 and T such that h(x(t)) ≤ −c for t ≥ T. Integrating gives</p>
<p><img src="equations/eq-029.svg" alt="A strictly negative upper bound on the derivative contradicts the lower bound"></p>
<p>This contradicts x(t) ≥ k. Therefore L = k.</p>
<p><strong>Case 3: initial density at carrying capacity.</strong> If x₀ = k, then h(k) = 0 and uniqueness gives x(t) = k for all time.</p>
<p>In all three cases, x(t) tends to k for every x₀ &gt; 0. The prey axis is invariant, so y(t) remains zero.</p>
<p><img src="equations/eq-024.svg" alt="Convergence to (k,0)"></p>
<p>This completes the proof.</p>
</details>
<h6>3.1.4 Boundary Stability and Full-system Stability</h6>
<p>For every positive initial prey density with zero initial predator density,</p>
<p><img src="equations/eq-024.svg" alt="Global convergence on the positive prey axis"></p>
<p>This establishes global asymptotic stability of E₁ relative to the positive prey axis: trajectories on both sides move toward k, and every positive initial state eventually enters any neighbourhood of k.</p>
<p><img src="figures/boundary-vs-full.svg" alt="Stability on the boundary versus stability of the full system"></p>
<p>However, stability along an invariant boundary does not imply stability in the full two-dimensional system. The latter also depends on the response to perturbations in predator density.</p>
<h6>Summary of Section 3.1</h6>
<table><tbody><tr><td>Result on Slide 03</td><td>Mathematical basis</td></tr><tr><td>E₀ = (0,0)</td><td>Solving the boundary equations</td></tr><tr><td>E₁ = (k,0)</td><td>Solving the boundary equations</td></tr><tr><td>E₀ is a saddle</td><td>Two real Jacobian eigenvalues of opposite signs</td></tr><tr><td>Prey approach k in the absence of predators</td><td>Phase line analysis and monotone convergence</td></tr></tbody></table>
</details>
</td>
</tr></tbody>
</table>

### 3.2 · The rare-predator invasion threshold

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), Lemma 3.2.2(i).</strong> Derive its invasion threshold from per-capita growth and from the characteristic polynomial.</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>Source location</h4>
<p><strong>Haque (2011), Lemma 3.2.2(i), printed pp. 3–4.</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">Paper</a>. We retain the source equations from 3.1 and expand its threshold calculation.</p>
<h4>Step 1: isolate predator per-capita growth</h4>
<p><img src="equations/math-64724bded795.svg" alt="\dot y=y\left(\frac{emx}{ax+by+c}-d-hy\right),\qquad
g(x,y)=\frac{emx}{ax+by+c}-d-hy." /></p>
<p>For positive <img src="equations/inline-a1fce4363854.svg" alt="y" align="middle" />, <img src="equations/inline-cc805f910dc2.svg" alt="g=\dot y/y" align="middle" /> is net growth per unit predator density. It extends continuously to the boundary because <img src="equations/inline-c622de46fcfe.svg" alt="c&gt;0" align="middle" />.</p>
<h4>Step 2: place rare predators in the prey-only environment</h4>
<p>Taking <img src="equations/inline-ff53b8d3a14f.svg" alt="x\to k,y\to0^+" align="middle" /> gives</p>
<p><img src="equations/math-a17ff07ec30d.svg" alt="g(k,0)=\frac{emk}{ak+c}-d
=\frac{emk-d(ak+c)}{ak+c}." /></p>
<p>Both <img src="equations/inline-02b9fee20b66.svg" alt="hy" align="middle" /> and <img src="equations/inline-a7e2d26e8d15.svg" alt="by" align="middle" /> disappear in this limit, but the prey-saturation term <img src="equations/inline-7f093592aebb.svg" alt="ak" align="middle" /> remains. This explains why the threshold contains <img src="equations/inline-c4b3419db762.svg" alt="a,c" align="middle" /> but not <img src="equations/inline-465b29c731aa.svg" alt="b,h" align="middle" />.</p>
<h4>Step 3: recover the same quantity from the Jacobian</h4>
<p><img src="equations/math-14dff51ce4eb.svg" alt="\det(\lambda I-J(E_1))=(\lambda+r)\left(\lambda-\frac{emk}{ak+c}+d\right)." /></p>
<p>Thus</p>
<p><img src="equations/math-364d7e33885b.svg" alt="\lambda_1=-r&lt;0,\qquad \lambda_2=\frac{ek}{ak+c}(m-m^{[tc]}),\qquad
m^{[tc]}=\frac{d(ak+c)}{ek}." /></p>
<p>The growth-rate and eigenvalue calculations agree because <img src="equations/inline-a1f6e600c42f.svg" alt="F_2=yg" align="middle" /> implies <img src="equations/inline-9a82d35632d4.svg" alt="F_{2y}(k,0)=g(k,0)" align="middle" /> and <img src="equations/inline-e1363bc1e6a9.svg" alt="F_{2x}(k,0)=0" align="middle" />.</p>
<h4>Step 4: interpret each sign</h4>
<table>
<thead>
<tr>
<th>Parameter range</th>
<th>Eigenvalues</th>
<th>Local planar type</th>
</tr>
</thead>
<tbody>
<tr>
<td><img src="equations/inline-ae95786b1381.svg" alt="m&lt;m^{[tc]}" align="middle" /></td>
<td>both negative</td>
<td>locally asymptotically stable sink</td>
</tr>
<tr>
<td><img src="equations/inline-0ce6c0f71367.svg" alt="m&gt;m^{[tc]}" align="middle" /></td>
<td>opposite signs</td>
<td>saddle</td>
</tr>
<tr>
<td><img src="equations/inline-19c021b39435.svg" alt="m=m^{[tc]}" align="middle" /></td>
<td><img src="equations/inline-46b9be475632.svg" alt="-r,0" align="middle" /></td>
<td>nonlinear terms required</td>
</tr>
</tbody>
</table>
<p>Near the threshold, the linear rare-predator approximation is</p>
<p><img src="equations/math-45fcff5578bc.svg" alt="\eta(t)\approx\eta_0e^{\lambda_2t}." /></p>
<p>A negative exponent gives decay and a positive exponent gives growth. At equality the vanishing exponent only says that the linear term disappears. The transcritical conclusion comes from the additional calculation in Lemma 3.2.2(ii), expanded on P4.</p>
<h4>Step 5: check crossing and scope</h4>
<p>With the other parameters fixed,</p>
<p><img src="equations/math-0d4388ef40ff.svg" alt="\frac{d\lambda_2}{dm}=\frac{ek}{ak+c}&gt;0." /></p>
<p>The eigenvalue crosses zero with nonzero speed. This proves a local change in boundary stability. The global claim uses the separate Lyapunov calculation in Lemma 3.2.2(iii).</p>
<p>Our corresponding boundary denominator is <img src="equations/inline-f3f3804480e8.svg" alt="\beta" align="middle" />, giving <img src="equations/inline-98e5b155c617.svg" alt="emk/\beta-d" align="middle" /> in the right column. The biological operation is the same; the denominator must come from the actual model being analysed.</p>
<h4>Supplement: the actual rare-predator perturbation and its prey response</h4>
<p>Write <img src="equations/inline-b8f5288a9c40.svg" alt="u=x-k" align="middle" /> and <img src="equations/inline-a14807c295a4.svg" alt="\eta=y" align="middle" />. The full source linearization, not only its predator component, is</p>
<p><img src="equations/math-b97fe6a89681.svg" alt="\dot u=-ru-\frac{mk}{q_0}\eta,\qquad \dot\eta=\lambda_2\eta,\qquad q_0=ak+c." /></p>
<p>Solving successively gives, when <img src="equations/inline-ad16eb4c7447.svg" alt="\lambda_2\ne-r" align="middle" />,</p>
<p><img src="equations/math-007167290326.svg" alt="\eta(t)=\eta_0e^{\lambda_2t},\qquad
u(t)=u_0e^{-rt}-\frac{mk\eta_0}{q_0(r+\lambda_2)}(e^{\lambda_2t}-e^{-rt})." /></p>
<p>At the exceptional repeated eigenvalue <img src="equations/inline-a381a19e0a29.svg" alt="\lambda_2=-r" align="middle" />, the integrating factor instead gives <img src="equations/inline-98f273c25409.svg" alt="u(t)=e^{-rt}[u_0-(mk/q_0)\eta_0t]" align="middle" />. This still decays. The coupling makes the prey respond to predators even though the predator mode is solved independently. At <img src="equations/inline-c89eedf67af3.svg" alt="\lambda_2=0" align="middle" />, only the linear approximation has constant <img src="equations/inline-59a94416a2a3.svg" alt="\eta" align="middle" />; the quadratic term computed in P4 decides the nonlinear motion.</p>
<p>Invasion at the prey-only environment does not mean predators grow at every state. For an arbitrary positive predator density, their zero per-capita growth condition is</p>
<p><img src="equations/math-03312f46047a.svg" alt="[em-a(d+hy)]x=(d+hy)(by+c)." /></p>
<p>If <img src="equations/inline-e0b4262355e5.svg" alt="em-a(d+hy)&gt;0" align="middle" />, the critical prey density is</p>
<p><img src="equations/math-b5da806a5b61.svg" alt="x_{\mathrm{crit}}(y)=\frac{(d+hy)(by+c)}{em-a(d+hy)}." /></p>
<p>Predators grow above this curve and decline below it. If its denominator is nonpositive, the per-capita growth is negative for every finite nonnegative <img src="equations/inline-2d711642b726.svg" alt="x" align="middle" />. In the rare-predator limit, <img src="equations/inline-6f2836e56d9c.svg" alt="s_H=dc/(em-ad)" align="middle" /> exists when <img src="equations/inline-57122724dd05.svg" alt="em&gt;ad" align="middle" />, and</p>
<p><img src="equations/math-0b771b430060.svg" alt="s_H&lt;k\iff emk&gt;d(ak+c)\iff m&gt;m^{[tc]}." /></p>
<p>This explicitly connects the source's boundary threshold with its state-dependent growth region. It also explains why an interior trajectory may initially lose predators even in the invasion regime.</p>
<p>Using Table 7 with <img src="equations/inline-9b39aa055e7e.svg" alt="k=100,a=15,c=17,e=0.333,d=0.3" align="middle" /> gives <img src="equations/inline-df069ed5a02d.svg" alt="m^{[tc]}=13.666666667" align="middle" />. At <img src="equations/inline-26d7962988d7.svg" alt="m=13" align="middle" /> the invasion exponent is <img src="equations/inline-6777ad92b67d.svg" alt="-0.01463414634" align="middle" />; at <img src="equations/inline-154c467bf9c6.svg" alt="m=14" align="middle" /> it is <img src="equations/inline-932e240d5593.svg" alt="0.00731707317" align="middle" />. The linear predator-density multipliers over 50 source time units are respectively <img src="equations/inline-e66079329f12.svg" alt="e^{50\lambda_2}=0.48108692" align="middle" /> and <img src="equations/inline-375d68ca7771.svg" alt="1.44174424" align="middle" />. These are local linear predictions; the exact nonlinear transient must use the evolving <img src="equations/inline-968e772cf168.svg" alt="x,y" align="middle" /> in <img src="equations/inline-cd0aa9856147.svg" alt="g" align="middle" />.</p>

</details>
</td>
<td width="50%" valign="top">
<p>Our ẏ/y=emx/(β+y)−d; at E₁=(k,0) and y→0⁺ this becomes λ_inv=emk/β−d. In J(E₁), this growth rate is exactly the second eigenvalue. Predators decay locally for emk&lt;dβ, grow locally for emk&gt;dβ, and require nonlinear/global analysis at equality.</p>
<details><summary><strong>Mathematical Details: 3.2 complete matched derivation</strong></summary>
<p><strong>Result on Slide 03:</strong> Net growth per rare predator at E₁.</p>
<p>The net per-capita growth rate of rare predators near the prey-only equilibrium E₁ = (k,0) approaches emk/β − d. Its sign determines the local invasion ability of the predator.</p>
<h6>3.2.1 Net Per-capita Growth Rate</h6>
<p>In our model, total net predator growth is feeding gain minus natural mortality. Factor out y and divide by the strictly positive predator density to define the net per-capita growth function g(x,y):</p>
<p><img src="equations/eq-030.svg" alt="Predator equation and net per-capita growth function"></p>
<p>When y &gt; 0, dy/dt has the same sign as g(x,y).</p>
<table><tbody><tr><td>Per-capita growth</td><td>Total growth</td><td>Population change</td></tr><tr><td>g &gt; 0</td><td>dy/dt &gt; 0</td><td>Increases</td></tr><tr><td>g = 0</td><td>dy/dt = 0</td><td>Instantaneously unchanged</td></tr><tr><td>g &lt; 0</td><td>dy/dt &lt; 0</td><td>Decreases</td></tr></tbody></table>
<details>
<summary><b>Mathematical Details: Total and Per-capita Growth Rates</b></summary>
<p>Total growth is the rate of change of the whole population; per-capita growth is the average rate per unit of population density. Consider the simple system:</p>
<p><img src="equations/eq-031.svg" alt="Total growth equals 0.5y and per-capita growth equals 0.5"></p>
<table><tbody><tr><td>Predator density y</td><td>Total growth dy/dt</td><td>Per-capita growth</td></tr><tr><td>100</td><td>50</td><td>0.5</td></tr><tr><td>10</td><td>5</td><td>0.5</td></tr><tr><td>1</td><td>0.5</td><td>0.5</td></tr><tr><td>0.01</td><td>0.005</td><td>0.5</td></tr></tbody></table>
<p><img src="figures/s32-total-percapita.svg" alt="Comparison of total and per-capita growth"></p>
<p>Even when predator density is very low and total growth approaches zero, per-capita growth can remain substantial. The two rates have different units and are shown on separate vertical axes. Invasion analysis therefore uses per-capita growth.</p>
</details>
<h6>3.2.2 Derivation of the Invasion Growth Rate</h6>
<p>By Section 3.1, every positive initial state on the prey axis approaches E₁ = (k,0). Introduce a small predator population near this equilibrium and examine per-capita growth as x → k and y → 0⁺.</p>
<p><img src="figures/s32-invasion-neighborhood.svg" alt="Invasion analysis near the prey-only equilibrium"></p>
<p>Substitute x = k into g(x,y). Since β &gt; 0, this function extends continuously to y = 0. Taking the limit gives:</p>
<p><img src="equations/eq-032.svg" alt="Derivation of the invasion growth rate λinv = emk/β − d"></p>
<p>This limit defines the predator invasion growth rate λ_inv. Continuity also gives the same result for the joint limit x → k and y → 0⁺ from the interior.</p>
<details>
<summary><b>Mathematical Details: Rare-predator Limit</b></summary>
<p>Setting y = 0 makes the predator derivative zero for every parameter value, because an absent population cannot appear spontaneously. Invasion analysis concerns the growth ability of a population after a small positive density has been introduced. The original quotient is undefined at y = 0, but the cancelled expression g extends continuously to the boundary.</p>
<p><img src="equations/eq-033.svg" alt="Zero total growth at y=0 and nonzero limiting per-capita growth"></p>
<p><img src="figures/s32-rare-limit.svg" alt="Total predator growth and its rare-density linear approximation"></p>
<p>For a positive invasion growth rate, total growth is zero at y = 0 but its initial slope is positive. Fixing x = k is the boundary condition for the invasion calculation; x generally changes after predators are introduced into the full coupled system.</p>
</details>
<h6>3.2.3 Mathematical Classification</h6>
<p>Since β is positive, the sign of λ_inv is determined entirely by emk − dβ.</p>
<p><img src="equations/eq-034.svg" alt="Sign of the invasion growth rate and critical condition"></p>
<table><tbody><tr><td>Condition</td><td>Invasion growth rate</td><td>Local meaning</td></tr><tr><td>emk &gt; dβ</td><td>Positive</td><td>Rare predators increase</td></tr><tr><td>emk = dβ</td><td>Zero</td><td>Critical at first order</td></tr><tr><td>emk &lt; dβ</td><td>Negative</td><td>Rare predators decline</td></tr></tbody></table>
<p><img src="figures/s32-linear-modes.svg" alt="Linearised behaviour for positive, zero and negative invasion rates"></p>
<p>The curves are solutions of the local linearisation. A zero eigenvalue gives a constant first-order solution, not a constant solution of the original nonlinear system. The threshold compares potential feeding gain per predator, emk/β, with per-capita mortality d.</p>
<table><tbody><tr><td>Parameter (others fixed)</td><td>Effect of increasing the parameter</td></tr><tr><td>e: conversion efficiency</td><td>λ_inv increases</td></tr><tr><td>m: consumption parameter</td><td>λ_inv increases</td></tr><tr><td>k: carrying capacity</td><td>λ_inv increases</td></tr><tr><td>β: interference scale</td><td>λ_inv decreases</td></tr><tr><td>d: mortality rate</td><td>λ_inv decreases</td></tr></tbody></table>
<details>
<summary><b>Mathematical Details: Parameter Dependence</b></summary>
<p>Differentiate the invasion growth rate with respect to each parameter:</p>
<p><img src="equations/eq-035.svg" alt="Parameter derivatives of the invasion growth rate"></p>
<p>The same threshold can be expressed in terms of different parameters.</p>
<p><img src="equations/eq-036.svg" alt="Critical consumption, carrying capacity and mortality"></p>
<p>Neither r nor α appears directly in λ_inv because the boundary prey population is at k. They still affect prey recovery and other dynamical properties. The negative dependence on β assumes that m is fixed.</p>
</details>
<h6>3.2.4 Connection with the Jacobian</h6>
<p>From Section 3.1, the Jacobian of our model is:</p>
<p><img src="equations/eq-008.svg" alt="Full Jacobian of the original model"></p>
<p>Substitute E₁ = (k,0). Using f(k) = 0 and the derivative f'(k) gives the upper triangular matrix:</p>
<p><img src="equations/eq-037.svg" alt="Evaluation of the Jacobian at E₁"></p>
<p>The eigenvalues of an upper triangular matrix are its diagonal entries.</p>
<p><img src="equations/eq-038.svg" alt="The two eigenvalues and the invasion eigenvalue"></p>
<p>The first eigenvalue describes contraction along the prey axis; the second governs the first-order growth or decay of predator density perturbations.</p>
<table><tbody><tr><td>λ_inv</td><td>Eigenvalue signs</td><td>Local property of E₁</td></tr><tr><td>&lt; 0</td><td>(−,−)</td><td>Locally asymptotically stable</td></tr><tr><td>&gt; 0</td><td>(−,+)</td><td>Saddle</td></tr><tr><td>= 0</td><td>(−,0)</td><td>Nonhyperbolic equilibrium</td></tr></tbody></table>
<details>
<summary><b>Mathematical Details: Characteristic Equation at the Prey-only Equilibrium</b></summary>
<p>Set det(J(E₁) − λI) = 0. The determinant of the upper triangular matrix is the product of its diagonal entries:</p>
<p><img src="equations/eq-039.svg" alt="Characteristic equation at E₁"></p>
<p>This gives the two eigenvalues above. Set u = x − k and v = y. The linearised perturbation equations and analytical solution for the predator component are:</p>
<p><img src="equations/eq-040.svg" alt="Linearised perturbation equations for prey and predators"></p>
<p>This establishes the direct mathematical connection between λ_inv and rare-predator growth. Predator perturbations can also affect the prey component u, although the first-order equation for v is decoupled.</p>
</details>
<h6>3.2.5 Numerical Illustration</h6>
<p>Fix e = 0.4, m = 2, k = 10 and β = 4 while varying d:</p>
<p><img src="equations/eq-041.svg" alt="Numerical example: λinv = 2 − d, critical mortality 2"></p>
<p><img src="figures/s32-threshold.svg" alt="Mortality and the invasion growth rate"></p>
<p>Compare three parameter scenarios using the local linearised solution y(t)/y₀ ≈ exp[(2 − d)t].</p>
<p><img src="figures/s32-local-trajectories.svg" alt="Rare-predator local trajectories at three mortality rates"></p>
<table><tbody><tr><td>Mortality d</td><td>λ_inv</td><td>y(2)/y₀</td><td>y(4)/y₀</td></tr><tr><td>1.5</td><td>+0.5</td><td>2.7183</td><td>7.3891</td></tr><tr><td>2.0</td><td>0.0</td><td>1.0000</td><td>1.0000</td></tr><tr><td>2.5</td><td>-0.5</td><td>0.3679</td><td>0.1353</td></tr></tbody></table>
<p>These values come from the analytical solution of the local linearisation, not long-time integration of the nonlinear system.</p>
<h6>3.2.6 Local Invasion and Global Dynamics</h6>
<table><tbody><tr><td>Mathematical property</td><td>Scope</td></tr><tr><td>Invasion growth rate</td><td>Near the prey-only equilibrium</td></tr><tr><td>Local stability</td><td>A neighbourhood of an equilibrium</td></tr><tr><td>Extinction</td><td>Long-term disappearance and global convergence</td></tr><tr><td>Uniform permanence</td><td>Common long-term bounds for all strictly positive starts</td></tr></tbody></table>
<p>When emk = dβ, λ_inv = 0. First-order linearisation alone does not determine the nonlinear long-term behaviour. Extinction and permanence are global results that require their own mathematical proofs.</p>
<h6>Summary of Section 3.2</h6>
<p><img src="equations/eq-038.svg" alt="The invasion growth rate equals the second eigenvalue at E₁"></p>
<p>Report correspondence: Report Group 2 v9, Theorem 3.2(i)–(ii), <a href="../references/report-v9/Report_Group2_v9.tex">original LaTeX</a>, label <code>thm:boundary-dynamics</code>. Related invasion analysis cited on Slide 03: M. Haque (2011), <em>A detailed study of the Beddington–DeAngelis predator–prey model</em>, Mathematical Biosciences 234, 1–16. <a href="https://doi.org/10.1016/j.mbs.2011.07.003">DOI</a>.</p>
</details>
</td>
</tr></tbody>
</table>

### 3.3 · From the local threshold to global extinction

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), Lemma 3.2.2(iii), Eqs. (3.4)–(3.5).</strong> The actual quadratic Lyapunov function, full derivative, parameter bounds and boundary check.</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>Actual source construction</h4>
<p><strong>Haque (2011), Lemma 3.2.2(iii), Eqs. (3.4)–(3.5), printed p. 4.</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">Paper</a>. The function used for <img src="equations/inline-b26291347a4f.svg" alt="E_1=(k,0)" align="middle" /> is</p>
<p><img src="equations/math-4824c9ec2fd4.svg" alt="L_1(x,y)=\frac12(x-k)^2+\frac12y^2+y." /></p>
<p>It is a quadratic function, unlike our logarithmic construction. The calculations below expand the source's products and its boundary argument.</p>
<h4>Step 1: positivity and derivatives</h4>
<p>On <img src="equations/inline-4b44ac8c53d4.svg" alt="x&gt;0,y\ge0" align="middle" />, all three terms are nonnegative and vanish together only at <img src="equations/inline-d200f798e496.svg" alt="(k,0)" align="middle" />, while</p>
<p><img src="equations/math-7f7dc1c95642.svg" alt="L_{1x}=x-k,\qquad L_{1y}=y+1." /></p>
<p>The first term measures prey displacement from carrying capacity. The predator part increases on the nonnegative axis. Its linear term produces the useful contribution <img src="equations/inline-7e8bfb1dbe7f.svg" alt="-dy" align="middle" /> in the derivative.</p>
<h4>Step 2: substitute the source equations completely</h4>
<p>With <img src="equations/inline-99166a718fca.svg" alt="Q=ax+by+c" align="middle" />, the chain rule gives</p>
<p><img src="equations/math-c9a41adc66d8.svg" alt="\begin{aligned}
\dot L_1&amp;=(x-k)\left[rx(1-x/k)-\frac{mxy}{Q}\right]\\
&amp;\quad +(y+1)\left[\frac{emxy}{Q}-dy-hy^2\right].
\end{aligned}" /></p>
<p>The prey-growth contribution is</p>
<p><img src="equations/math-1d47643639a4.svg" alt="rx(x-k)(1-x/k)=-\frac r kx(x-k)^2." /></p>
<p>The predation contributions combine as</p>
<p><img src="equations/math-bf74011b4125.svg" alt="-\frac{mxy(x-k)}Q+\frac{emxy(y+1)}Q
=-\frac{mx^2y}Q+\frac{m(k+e)xy}Q+\frac{emxy^2}Q." /></p>
<p>The mortality and competition contributions are</p>
<p><img src="equations/math-55de3cf39e65.svg" alt="-(y+1)(dy+hy^2)=-dy-(d+h)y^2-hy^3." /></p>
<p>Adding these gives the first equality in source Eq. (3.5):</p>
<p><img src="equations/math-7f2803a4b385.svg" alt="\begin{aligned}
\dot L_1={}&amp;-\frac r kx(x-k)^2-\frac{mx^2y}Q
+\frac{m(k+e)xy}Q+\frac{emxy^2}Q\\
&amp;-dy-(d+h)y^2-hy^3.
\end{aligned}" /></p>
<h4>Step 3: bound each positive term</h4>
<p>Since <img src="equations/inline-0b58b38a1b94.svg" alt="Q\ge ax" align="middle" /> and <img src="equations/inline-17be29a8a74e.svg" alt="x&gt;0" align="middle" />,</p>
<p><img src="equations/math-4df70ac355c3.svg" alt="0&lt;\frac{x}{Q}\le\frac1a." /></p>
<p>Apply this bound to the two positive terms and discard the nonpositive <img src="equations/inline-72d7e3c155f9.svg" alt="-hy^3" align="middle" /> term:</p>
<p><img src="equations/math-04c85bb9fe6e.svg" alt="\dot L_1\le-\frac r kx(x-k)^2-\frac{mx^2y}Q
-\left[d-\frac{m(k+e)}a\right]y
-\left[d+h-\frac{em}a\right]y^2." /></p>
<p>Both brackets are nonnegative if <img src="equations/inline-71fd9b12e41a.svg" alt="d\ge m(k+e)/a" align="middle" />, because</p>
<p><img src="equations/math-d13d8df7f6e5.svg" alt="\frac{m(k+e)}a-\left(\frac{em}a-h\right)=\frac{mk}a+h&gt;0." /></p>
<p>This is the source's sufficient global condition. It is stronger than its local invasion condition.</p>
<h4>Step 4: identify equality and complete the boundary check</h4>
<p>Within <img src="equations/inline-17be29a8a74e.svg" alt="x&gt;0" align="middle" />, the first negative term is strict when <img src="equations/inline-d4972e4cdf37.svg" alt="x\ne k" align="middle" />, and the second is strict when <img src="equations/inline-d0794792e9e5.svg" alt="x=k,y&gt;0" align="middle" />. Thus</p>
<p><img src="equations/math-ea9478ab2b22.svg" alt="\dot L_1=0\iff(x,y)=(k,0)\qquad(x&gt;0,y\ge0)." /></p>
<p>The quadratic function does not diverge as <img src="equations/inline-386b614adf82.svg" alt="x\to0" align="middle" />, however. Its closed sublevel set may contain the origin, which also has zero derivative. The source works on <img src="equations/inline-17be29a8a74e.svg" alt="x&gt;0" align="middle" />; the following comparison calculation supplies the missing explicit reason why an orbit with prey present cannot approach the origin.</p>
<p>Set</p>
<p><img src="equations/math-8e64c4c366c2.svg" alt="\gamma=d-\frac{em}a\ge\frac{mk}a&gt;0." /></p>
<p>Then</p>
<p><img src="equations/math-6d77ba7efdee.svg" alt="\frac{\dot y}{y}=\frac{emx}Q-d-hy\le-\gamma,
\qquad y(t)\le y_0e^{-\gamma t}\longrightarrow0." /></p>
<p>Given any <img src="equations/inline-c21aad663b5a.svg" alt="\varepsilon\in(0,r)" align="middle" />, eventually <img src="equations/inline-48951abdf39b.svg" alt="my/c\le\varepsilon" align="middle" />. Since <img src="equations/inline-1ab899e64df8.svg" alt="Q\ge c" align="middle" />,</p>
<p><img src="equations/math-996a671dc4db.svg" alt="r(1-x/k)-\varepsilon\le\frac{\dot x}{x}\le r(1-x/k)." /></p>
<p>The two comparison logistic equations approach <img src="equations/inline-e25a2f93389d.svg" alt="k(1-\varepsilon/r)" align="middle" /> and <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />, respectively. Hence</p>
<p><img src="equations/math-067ac6fbcef3.svg" alt="k(1-\varepsilon/r)\le\liminf x(t)\le\limsup x(t)\le k." /></p>
<p>Letting <img src="equations/inline-3a75125c5b56.svg" alt="\varepsilon\downarrow0" align="middle" /> proves <img src="equations/inline-e603167240a5.svg" alt="x(t)\to k" align="middle" /> and excludes convergence to the origin.</p>
<h4>Step 5: justify the invariance argument</h4>
<p>The closed nonnegative sublevel set <img src="equations/inline-d4419804e7fc.svg" alt="L_1\le C_0" align="middle" /> is bounded: <img src="equations/inline-81ae7f7973ad.svg" alt="|x-k|\le\sqrt{2C_0}" align="middle" /> and <img src="equations/inline-4a4d59d2879c.svg" alt="0\le y\le\sqrt{2C_0}" align="middle" />. The preceding lower bound eventually separates each prey-present trajectory from <img src="equations/inline-794d66ff4ebd.svg" alt="x=0" align="middle" />. Its tail therefore lies in a compact region where the vector field is smooth and <img src="equations/inline-aacfb5e5cd28.svg" alt="L_1" align="middle" /> is nonincreasing. Within that region the largest invariant set with zero derivative is <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" />. This completes the source's Lyapunov–LaSalle argument. The strict local minimum of <img src="equations/inline-aacfb5e5cd28.svg" alt="L_1" align="middle" /> also supplies Lyapunov stability.</p>
<h4>Step 6: compare the actual constructions</h4>
<p>The source controls positive cross terms with <img src="equations/inline-4292ac5dbe5b.svg" alt="x/Q\le1/a" align="middle" />, producing a sufficient condition. Our derivative <img src="equations/inline-659ec846b59a.svg" alt="H&#x27;(x)=1-k/x" align="middle" /> and weight <img src="equations/inline-9d57bbe2bb2e.svg" alt="1/e" align="middle" /> cancel the shared predation flux directly, giving the exact threshold <img src="equations/inline-076e2be40904.svg" alt="emk\le d\beta" align="middle" />, including equality. Both columns show the full construction, derivative, sign estimate and invariant-set argument, with the function and conditions appropriate to their own equations.</p>
<h4>Supplement: solve the two comparison equations and spell out stability</h4>
<p>Fix <img src="equations/inline-c21aad663b5a.svg" alt="\varepsilon\in(0,r)" align="middle" /> and choose <img src="equations/inline-e632b7095b0b.svg" alt="T" align="middle" /> with <img src="equations/inline-ae42da3a3c48.svg" alt="my(t)/c\le\varepsilon" align="middle" /> for <img src="equations/inline-c9adcaa4a292.svg" alt="t\ge T" align="middle" />. Put <img src="equations/inline-609f2c963130.svg" alt="x_T=x(T)&gt;0" align="middle" />. The lower comparison equation is <img src="equations/inline-a35f21a1a0bb.svg" alt="\dot z=(r-\varepsilon)z-(r/k)z^2" align="middle" /> and the upper one is <img src="equations/inline-35faeb8c46f2.svg" alt="\dot w=rw-(r/k)w^2" align="middle" />, both starting at <img src="equations/inline-606b2175123b.svg" alt="x_T" align="middle" />. Their exact solutions are</p>
<p><img src="equations/math-052635892274.svg" alt="z(t)=\frac{k(1-\varepsilon/r)}{1+[k(1-\varepsilon/r)/x_T-1]e^{-(r-\varepsilon)(t-T)}}," /></p>
<p><img src="equations/math-8150e12c17b5.svg" alt="w(t)=\frac{k}{1+(k/x_T-1)e^{-r(t-T)}}." /></p>
<p>Scalar comparison gives <img src="equations/inline-6028df9a26fc.svg" alt="z(t)\le x(t)\le w(t)" align="middle" />. Taking their limits proves the bounds in Step 4 with no assumption that <img src="equations/inline-0bedda108305.svg" alt="x(t)" align="middle" /> is monotone in the full predator–prey system. For example, taking <img src="equations/inline-139db8b5face.svg" alt="\varepsilon=r/2" align="middle" /> already places the late prey density above a positive number such as <img src="equations/inline-79f3da73042f.svg" alt="k/4" align="middle" />, which gives the compact interior tail needed in Step 5.</p>
<p>For Lyapunov stability at <img src="equations/inline-d200f798e496.svg" alt="(k,0)" align="middle" />, use <img src="equations/inline-9122e871ff9e.svg" alt="L_1\ge[(x-k)^2+y^2]/2" align="middle" />. Given a radius <img src="equations/inline-a7d0e6117a0f.svg" alt="R&gt;0" align="middle" />, choose <img src="equations/inline-28c5f4f559bc.svg" alt="\delta&gt;0" align="middle" /> such that <img src="equations/inline-3abcb88b85df.svg" alt="\delta^2/2+\delta&lt;R^2/2" align="middle" />. If <img src="equations/inline-ef394c6ae96f.svg" alt="(x_0-k)^2+y_0^2&lt;\delta^2" align="middle" /> with <img src="equations/inline-b8b8b779f49b.svg" alt="y_0\ge0" align="middle" />, then <img src="equations/inline-593f9b7d1252.svg" alt="L_1(x_0,y_0)&lt;R^2/2" align="middle" />. Its nonincrease gives <img src="equations/inline-c0b6d3578dd2.svg" alt="(x(t)-k)^2+y(t)^2&lt;R^2" align="middle" /> at all later times. Combining stability with the proved attraction yields global asymptotic stability on <img src="equations/inline-cb1cf8244f8f.svg" alt="x_0&gt;0,y_0\ge0" align="middle" />.</p>
<p>The sufficient source bound includes its own equality: when <img src="equations/inline-1ddabc4d2738.svg" alt="d=m(k+e)/a" align="middle" />, the first bracket in Step 3 is zero but the remaining negative terms still force strict decrease away from <img src="equations/inline-d200f798e496.svg" alt="(k,0)" align="middle" /> for <img src="equations/inline-17be29a8a74e.svg" alt="x&gt;0" align="middle" />. It is not the equality <img src="equations/inline-19c021b39435.svg" alt="m=m^{[tc]}" align="middle" />: indeed</p>
<p><img src="equations/math-07cfa9133a51.svg" alt="\frac{emk}{ak+c}&lt;\frac{em}{a}&lt;\frac{m(k+e)}a\le d." /></p>
<p>Thus this proof stays strictly on the source's negative-invasion side. It does not establish a global result at the source's invasion threshold; the right column's exact extinction threshold comes from its different derivative identity.</p>

</details>
</td>
<td width="50%" valign="top">
<p>For our x&gt;0 system, construct V=x−k−k ln(x/k)+y/e; V≥0 and vanishes only at E₁=(k,0). Our V̇=−(r/k)(x−k)²(1+αx)+y(emk−dβ−dy)/[e(β+y)]. For emk≤dβ, only E₁ has zero derivative, so every x₀&gt;0,y₀≥0 converges to E₁.</p>
<details><summary><strong>Mathematical Details: 3.3 complete matched derivation</strong></summary>
<p><strong>Result on Slide 03:</strong></p>
<blockquote>Predators die out. Every population starting with prey present approaches (k,0).</blockquote>
<p>Assume all model parameters are positive. When emk ≤ dβ, every initial state with x₀ &gt; 0 and y₀ ≥ 0 has the following global long-term behaviour:</p>
<p><img src="equations/eq-042.svg" alt="Convergence to E₁ under the extinction condition"></p>
<h6>3.3.1 Mathematical Meaning of Extinction</h6>
<p>Predator extinction means y(t) → 0, while prey recovery means x(t) → k. The result concerns convergence from all stated feasible initial conditions, not merely local stability near E₁.</p>
<p><img src="figures/s33-extinction-trajectories.svg" alt="Predator extinction and prey recovery in the nonlinear model"></p>
<p><em>Numerical example: r = 1, k = 10, α = 0.4, m = 2, β = 4, e = 0.4, d = 2.5, initial state (14,4). Full nonlinear ODE integrated using RK4 (step size 0.01).</em></p>
<details>
<summary><b>Mathematical Details: Positivity and Extinction</b></summary>
<p>In the mortality-only model, a positive initial population remains positive at every finite time, but tends to zero as time tends to infinity:</p>
<p><img src="equations/eq-043.svg" alt="Finite-time positivity and asymptotic extinction"></p>
<p><img src="figures/s33-positive-decay.svg" alt="Positive at finite times, tending to zero"></p>
<p>Strict positivity and asymptotic extinction are therefore compatible.</p>
</details>
<h6>3.3.2 Construction of the Lyapunov Function</h6>
<p>Report v9 constructs the following Lyapunov function for the target equilibrium E₁ = (k,0), on the domain x &gt; 0 and y ≥ 0:</p>
<p><img src="equations/eq-044.svg" alt="Lyapunov function used in the extinction proof"></p>
<p>The term H(x) = x − k − k ln(x/k) measures the prey deviation from carrying capacity, while y/e weights the predator density. V(k,0) = 0 and V &gt; 0 at every other feasible state.</p>
<p><img src="figures/s33-lyapunov-parts.svg" alt="Prey and predator components of the Lyapunov function"></p>
<details>
<summary><b>Mathematical Details: Mathematical Principle of a Lyapunov Function</b></summary>
<p>A Lyapunov function is a scalar function used to study equilibrium stability. It can be viewed as a general measure of deviation, but need not represent physical energy or geometric distance. Consider a scalar linear system with a &gt; 0:</p>
<p><img src="equations/eq-045.svg" alt="Lyapunov function and derivative for a scalar system"></p>
<p><img src="figures/s33-simple-lyapunov.svg" alt="A quadratic Lyapunov function decreasing along trajectories"></p>
<p>V(z) = z²/2 is nonnegative and vanishes only at equilibrium; its derivative is strictly negative elsewhere. The auxiliary function decreases along solutions. In general, verify positivity, non-increase along trajectories, appropriate boundedness and the invariant structures in the zero-derivative set. These properties can establish long-term behaviour without solving the original ODE explicitly.</p>
</details>
<details>
<summary><b>Mathematical Details: Nonnegativity of the Model Lyapunov Function</b></summary>
<p>Compute the first and second derivatives of the prey deviation function H(x).</p>
<p><img src="equations/eq-046.svg" alt="Strict convexity and the minimum of H"></p>
<p>Since H''(x)&gt;0, H is strictly convex; its unique stationary point is x=k, and H(k)=0. Equivalently, apply the logarithm inequality with z=x/k, giving H(x)=k(z−1−ln z) ≥ 0. As y/e ≥ 0, both terms vanish simultaneously only at (k,0).</p>
<p><img src="equations/eq-047.svg" alt="Logarithm inequality and positive definiteness of V"></p>
</details>
<h6>3.3.3 Derivative along Trajectories</h6>
<p>By the multivariable chain rule, the time derivative of V is the sum of its partial derivatives multiplied by the corresponding state derivatives. Vₓ = 1 − k/x and Vᵧ = 1/e.</p>
<p><img src="equations/eq-048.svg" alt="Chain rule for the time derivative of V"></p>
<p>Substitute the original equations and expand term by term. The shared feeding fluxes −mxy/(β+y) and +mxy/(β+y) cancel:</p>
<p><img src="equations/eq-049.svg" alt="Substitution, expansion and cancellation of the feeding terms"></p>
<details>
<summary><b>Mathematical Details: Construction of the Lyapunov Function</b></summary>
<p>Begin with V=H(x)+cy. Its derivative is H'(x) dx/dt+c dy/dt. The shared feeding flux P=mxy/(β+y) appears as −P in the prey equation and +eP in the predator equation. Taking c=1/e cancels the −P contribution of the constant part 1 of H'(x) with +P, leaving kP/x. Choose H'(x)=1−k/x so the deviation term is minimised at k and multiplication by prey growth produces (x−k)f(x). Integrate and use H(k)=0 to obtain H.</p>
<p><img src="equations/eq-050.svg" alt="Construction from H' and the normalisation H(k)=0"></p>
<p><img src="figures/s33-lyapunov-cancel.svg" alt="Cancellation of shared feeding flux in the Lyapunov derivative"></p>
<p>This explains the choice of the function used in the report. A Lyapunov function is not unique.</p>
</details>
<p>Substitute f(x) into the prey-growth part and put the remaining predator terms over a common denominator:</p>
<p><img src="equations/eq-051.svg" alt="Algebraic simplification of the two parts"></p>
<p>Combining the two parts gives the central identity in the report:</p>
<p><img src="equations/eq-052.svg" alt="Central identity for the Lyapunov derivative"></p>
<h6>3.3.4 Strict Decrease under the Extinction Condition</h6>
<p>The extinction condition emk ≤ dβ implies emk − dβ − dy ≤ −dy. Multiplication by the nonnegative factor y/[e(β+y)] preserves the inequality.</p>
<p><img src="equations/eq-053.svg" alt="Strict negativity of the Lyapunov derivative under extinction"></p>
<p>The first term −(r/k)(x−k)²(1+αx) is nonpositive and vanishes only at x=k. The second term −dy²/[e(β+y)] is nonpositive and vanishes only at y=0. Thus V decreases strictly along every feasible trajectory outside E₁.</p>
<p><img src="figures/s33-lyapunov-decay.svg" alt="Decrease of V along strict and critical extinction trajectories"></p>
<p><em>V is evaluated along RK4 trajectories of the full nonlinear ODE. Initial state (14,4); remaining parameters as in 3.3.1; compare d=2.5 and d=2.</em></p>
<h6>3.3.5 Proof of Global Convergence</h6>
<p>For any initial state (x₀,y₀), set C=V(x₀,y₀). Positivity and non-increase of V keep the forward orbit inside the initial sublevel set. The multiplicative ODE preserves positive x; y=0 is invariant and positive y remains positive at finite times.</p>
<p><img src="equations/eq-054.svg" alt="Forward-invariant Lyapunov sublevel set"></p>
<p><img src="figures/s33-sublevels.svg" alt="Nested Lyapunov sublevel sets"></p>
<p>Since H(x) tends to positive infinity as x → 0⁺ and x → ∞, and y/e grows without bound as y increases, each sublevel set is compact and stays a positive distance from x=0. Bounded trajectories extend to all positive times.</p>
<details>
<summary><b>Mathematical Details: Compact Sublevel Sets</b></summary>
<p>The two components of V=H(x)+y/e are nonnegative. If V ≤ C, each component is at most C. Continuity and divergence of H at both ends imply the existence of finite positive constants a_C and b_C bounding every x with H(x)≤C.</p>
<p><img src="equations/eq-055.svg" alt="A bounded rectangle containing the sublevel set"></p>
<p>Continuity of V makes the sublevel set a closed subset of this closed bounded rectangle, hence compact. The vector field is smooth in its neighbourhood, so solutions cannot blow up or reach x=0 in finite time. Non-increase of V ensures forward invariance.</p>
</details>
<p><strong>Apply LaSalle's invariance principle.</strong> On the compact forward-invariant sublevel set, V is continuously differentiable and its derivative along the vector field is nonpositive. LaSalle's principle gives convergence toward the largest invariant subset of the zero-derivative set. Strict negativity outside E₁ implies that the zero-derivative set is the singleton E₁:</p>
<p><img src="equations/eq-056.svg" alt="LaSalle's principle and global convergence"></p>
<p>E₁ itself is invariant, so this proves global attraction. The strict minimum of V at E₁ and forward invariance of small sublevel sets also imply Lyapunov stability. Hence E₁ is globally asymptotically stable relative to the feasible domain x&gt;0 and y≥0.</p>
<details>
<summary><b>Mathematical Details: LaSalle's Invariance Principle</b></summary>
<p>If an orbit remains in a compact forward-invariant set and the derivative of V is nonpositive, V(t) is non-increasing and bounded below, so it has a limit. The omega-limit set is nonempty, compact and invariant. V is constant on it, so it lies in the largest invariant subset of V̇=0. LaSalle does not generally guarantee convergence to a single equilibrium; the zero-derivative set may contain other invariant structures. Here it contains only E₁, so the whole trajectory converges to this point.</p>
<p><img src="figures/s33-lasalle.svg" alt="Logical structure of LaSalle's invariance principle"></p>
</details>
<h6>3.3.6 Extinction at the Critical Threshold</h6>
<p>At emk=dβ, λ_inv=0. E₁ has one negative and one zero eigenvalue and is nonhyperbolic. First-order linearisation alone cannot determine its stability. However, emk−dβ is exactly zero in the central Lyapunov identity, so the derivative upper bound in Section 3.3.4 is attained as an equality.</p>
<p><img src="equations/eq-053.svg" alt="The derivative remains strictly negative outside E₁ at criticality"></p>
<p>The critical case satisfies all the same conditions for LaSalle's principle, so the extinction result remains valid.</p>
<p><img src="figures/s33-critical-predator.svg" alt="Predator trajectories under strict and critical extinction"></p>
<table><tbody><tr><td>Time t</td><td>y(t), d=2.5</td><td>y(t), d=2</td></tr><tr><td>0</td><td>4.000000</td><td>4.000000</td></tr><tr><td>1</td><td>1.106687</td><td>1.648351</td></tr><tr><td>2</td><td>0.437516</td><td>0.875129</td></tr><tr><td>5</td><td>0.066579</td><td>0.333500</td></tr><tr><td>10</td><td>0.005025</td><td>0.158543</td></tr><tr><td>20</td><td>0.000034</td><td>0.076228</td></tr><tr><td>25</td><td>0.000003</td><td>0.060392</td></tr></tbody></table>
<p>Both curves are RK4 integrations of the full nonlinear system. Decay is markedly slower at the critical parameter value, while global convergence is guaranteed by the Lyapunov proof rather than a finite-time plot.</p>
<details>
<summary><b>Mathematical Details: Zero Eigenvalue and Nonlinear Terms</b></summary>
<p>Consider two scalar nonlinear equations dz/dt=−z² and dz/dt=z². Both have zero derivative at z=0, and both linearise to dz/dt=0, but their behaviour from positive initial states differs.</p>
<p><img src="equations/eq-057.svg" alt="Analytical solutions of two systems with zero linear term"></p>
<p><img src="figures/s33-zero-eigenvalue.svg" alt="Opposite nonlinear behaviours with zero eigenvalue"></p>
<p>The negative quadratic term drives positive states toward zero; the positive quadratic term drives them away and gives finite-time blow-up. Only the pre-blow-up interval is plotted. In the predator–prey model, −dy²/[e(β+y)] remains strictly negative when y&gt;0, so a zero invasion rate does not imply a constant predator density.</p>
</details>
<h6>3.3.7 Basin of Attraction</h6>
<p>When emk≤dβ, every feasible state with prey initially present approaches E₁. On the predator axis x=0, the mortality-only equation gives y(t)→0.</p>
<p><img src="figures/s33-extinction-basin.svg" alt="Basins under the extinction condition"></p>
<table><tbody><tr><td>Initial state</td><td>Long-term result</td></tr><tr><td>x₀&gt;0, y₀&gt;0</td><td>(k,0)</td></tr><tr><td>x₀&gt;0, y₀=0</td><td>(k,0)</td></tr><tr><td>x₀=0, y₀&gt;0</td><td>(0,0)</td></tr><tr><td>x₀=y₀=0</td><td>(0,0)</td></tr></tbody></table>
<p>Thus the basin of E₁ is (0,∞) × [0,∞), and the basin of E₀ is {0} × [0,∞), relative to the nonnegative state space.</p>
<h6>Summary of Section 3.3</h6>
<p><img src="figures/s33-proof-summary.svg" alt="Mathematical structure of the extinction proof"></p>
<p><img src="equations/eq-042.svg" alt="Extinction and prey recovery result"></p>
<p>Report correspondence: Report Group 2 v9, Theorem 3.2(ii), Basin and persistence, <a href="../references/report-v9/Report_Group2_v9.tex">original LaTeX</a>, label <code>fnd:extinctionV</code> and the subsequent proof. The motivation, intermediate algebra, plots and numerical examples are supplementary mathematical explanations.</p>
</details>
</td>
</tr></tbody>
</table>

### 3.4 · From boundedness to uniform permanence

<table>
<thead><tr><th width="50%">Literature We Reviewed · Detailed Mathematics in the Source</th><th width="50%">Our Model · Corresponding Detailed Mathematics</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011), §3.1.2; Cantrell–Cosner (2001), Theorem 2.1.</strong> Average Lyapunov differentiation, explicit weights, a common bound and all boundary checks. After the source average-Lyapunov argument, a labeled supplement derives explicit recovery times and population bounds from its original equations and checks source-parameter values.</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Source and location</a></p>
<details><summary><strong>Mathematical Details: source equations, calculations and conclusions</strong></summary>
<h4>Source locations and actual route</h4>
<p><strong>Haque (2011), §3.1.2 and Lemma 3.1, printed p. 3.</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">Paper</a>. The source uses the average Lyapunov function <img src="equations/inline-cfc6f37a4485.svg" alt="\mathcal L=x^{\rho_1}y^{\rho_2}" align="middle" />, assuming boundedness. We expand boundedness, boundary evaluations and the choice of weights.</p>
<p><strong>Cantrell–Cosner (2001), Theorems 2.1 and 3.1, printed pp. 208–210.</strong> <a href="https://doi.org/10.1006/jmaa.2000.7343">Paper</a>. Their persistence theorem explicitly requires dissipativity, isolated acyclic boundary limit sets, and stable sets of boundary invariant sets that do not meet the interior. These conditions supply the global part of the argument.</p>
<h4>Step 1: finite-time positivity</h4>
<p>For Haque's equations, <img src="equations/inline-530938fe26b3.svg" alt="Q=ax+by+c\ge c&gt;0" align="middle" />. On every finite existence interval,</p>
<p><img src="equations/math-3a0e3f15ac4d.svg" alt="x(t)=x_0\exp\!\int_0^t\left[r(1-x/k)-my/Q\right]ds," /></p>
<p><img src="equations/math-2f65b300c20a.svg" alt="y(t)=y_0\exp\!\int_0^t\left[emx/Q-d-hy\right]ds." /></p>
<p>Positive initial densities remain positive and the axes are invariant. This alone does not provide long-time positive lower bounds.</p>
<h4>Step 2: establish the assumed common eventual bound</h4>
<p>The shared predation flux cancels in <img src="equations/inline-7716c55eff49.svg" alt="W=ex+y" align="middle" />:</p>
<p><img src="equations/math-d99e76ad5c49.svg" alt="\dot W=eF_1+F_2=erx(1-x/k)-dy-hy^2." /></p>
<p>Choose <img src="equations/inline-4ff6f0b2db08.svg" alt="0&lt;\delta\le d" align="middle" />. Then</p>
<p><img src="equations/math-7d80c5bef98d.svg" alt="\dot W+\delta W
\le e\left[(r+\delta)x-\frac r kx^2\right]
\le \frac{ek(r+\delta)^2}{4r}=:C." /></p>
<p>The second inequality is the completed square</p>
<p><img src="equations/math-c66f296926e0.svg" alt="(r+\delta)x-\frac r kx^2
=\frac{k(r+\delta)^2}{4r}-\frac r k\left[x-\frac{k(r+\delta)}{2r}\right]^2." /></p>
<p>An integrating factor gives</p>
<p><img src="equations/math-5045c0e51ec1.svg" alt="W(t)\le W(0)e^{-\delta t}+\frac C\delta(1-e^{-\delta t})." /></p>
<p>Every positive trajectory eventually enters the same bounded triangle <img src="equations/inline-392547a30e4e.svg" alt="ex+y\le C/\delta+1" align="middle" />. Entry time may depend on the initial state, while the bound does not. Finite-time blow-up is also excluded.</p>
<h4>Step 3: differentiate the source's average Lyapunov function</h4>
<p>For positive weights,</p>
<p><img src="equations/math-b06339fc2bf5.svg" alt="\mathcal L=x^{\rho_1}y^{\rho_2},\qquad
\log\mathcal L=\rho_1\log x+\rho_2\log y." /></p>
<p>Differentiation produces the source quantity <img src="equations/inline-f1941b975ffc.svg" alt="\Delta" align="middle" />:</p>
<p><img src="equations/math-e356d9064cee.svg" alt="\begin{aligned}
\Delta(x,y):=\frac{\dot{\mathcal L}}{\mathcal L}
&amp;=\rho_1\frac{F_1}{x}+\rho_2\frac{F_2}{y}\\
&amp;=\rho_1\left[r(1-x/k)-\frac{my}Q\right]
+\rho_2\left[\frac{emx}Q-d-hy\right].
\end{aligned}" /></p>
<p>Although division by <img src="equations/inline-5bf5fbc21fc9.svg" alt="\mathcal L=0" align="middle" /> is unavailable on the boundary, the final expression extends continuously there. Its role is positive average growth near extinction states, unlike the decreasing Lyapunov function in 3.3.</p>
<h4>Step 4: evaluate both boundary equilibria and choose weights</h4>
<p><img src="equations/math-8e5eb06943cd.svg" alt="\Delta(E_0)=\rho_1r-\rho_2d,\qquad
\Delta(E_1)=\rho_2\left[\frac{emk}{ak+c}-d\right]." /></p>
<p>When <img src="equations/inline-66408f8eee1b.svg" alt="m&gt;m^{[tc]}=d(ak+c)/(ek)" align="middle" /> the second expression is positive. Choose</p>
<p><img src="equations/math-126f393354c7.svg" alt="\rho_2=1,\qquad \rho_1=1+d/r." /></p>
<p>The first expression then equals <img src="equations/inline-0bb4ec6f19b1.svg" alt="r&gt;0" align="middle" />. A single pair of positive weights therefore makes the boundary average growth positive at both limit states. This makes the source's abbreviated weight selection explicit.</p>
<h4>Step 5: verify boundary dynamics and acyclicity</h4>
<p>The axis calculations in 3.1 show that positive prey-axis states approach <img src="equations/inline-d200f798e496.svg" alt="(k,0)" align="middle" />, while predator-axis states approach <img src="equations/inline-a2c508f756fd.svg" alt="(0,0)" align="middle" />. The bounded boundary limit sets are precisely these equilibria. Under the strict threshold, the eigenvalues in 3.1–3.2 are nonzero, so both equilibria are hyperbolic and are isolated invariant sets in the full nonnegative quadrant. In this finite-dimensional system, bounded positive-time images in the absorbing region are precompact, as required by the theorem. There is no boundary connection returning from <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" /> to <img src="equations/inline-535f17963fb5.svg" alt="E_0" align="middle" />, so the boundary connection graph is acyclic.</p>
<p>Near <img src="equations/inline-535f17963fb5.svg" alt="E_0" align="middle" />, <img src="equations/inline-c841fa76e96a.svg" alt="F_1/x" align="middle" /> approaches <img src="equations/inline-0bb4ec6f19b1.svg" alt="r&gt;0" align="middle" />. A positive trajectory tending to <img src="equations/inline-535f17963fb5.svg" alt="E_0" align="middle" /> would eventually satisfy <img src="equations/inline-4ada2ad2e956.svg" alt="\dot x\ge(r/2)x" align="middle" />, contradicting <img src="equations/inline-386b614adf82.svg" alt="x\to0" align="middle" />. Near <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" />, set <img src="equations/inline-15d1bd5e1c8d.svg" alt="g_*=emk/(ak+c)-d&gt;0" align="middle" />. A positive trajectory tending to <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" /> would eventually satisfy <img src="equations/inline-7603ddc2b53c.svg" alt="\dot y\ge(g_*/2)y" align="middle" />, contradicting <img src="equations/inline-8617f48f51e9.svg" alt="y\to0" align="middle" />. Hence neither boundary stable set meets the interior.</p>
<h4>Step 6: explain the common lower bound</h4>
<p>Dissipativity supplies a compact absorbing region. The boundary is isolated and acyclic, and its invariant states repel interior trajectories. The persistence argument represented by Cantrell–Cosner Theorem 2.1 therefore yields a parameter-dependent <img src="equations/inline-ae1c26bac518.svg" alt="\eta&gt;0" align="middle" /> with</p>
<p><img src="equations/math-6de0659bc9e7.svg" alt="\liminf_{t\to\infty}\operatorname{dist}((x(t),y(t)),\partial\mathbb R_+^2)\ge\eta." /></p>
<p>The distance to the boundary in the positive quadrant is <img src="equations/inline-5b1f8f03007b.svg" alt="\min(x,y)" align="middle" />, so</p>
<p><img src="equations/math-5b293005c2b0.svg" alt="\liminf x(t)\ge\eta,\qquad\liminf y(t)\ge\eta." /></p>
<p>The same bound works for every positive initial state. Haque's Lemma 3.1 obtains permanence by the average-Lyapunov route; the boundary theorem spells out its global setting.</p>
<h4>Step 7: map the goal to our model</h4>
<p>Our calculation also begins with cancellation in <img src="equations/inline-7716c55eff49.svg" alt="W=ex+y" align="middle" /> and excludes attraction to the extinction boundary. The report then estimates prey recovery times and predator low-density excursions to obtain explicit <img src="equations/inline-18ccf6dee093.svg" alt="\varepsilon_x,\varepsilon_y" align="middle" />. Both columns establish uniform separation from extinction for all positive initial states, with the full source calculation on the left and our constructive estimates on the right.</p>
<h4>Source-equation supplement: make the lower bounds constructive</h4>
<p>The source proves permanence with an average Lyapunov function, rather than printing the excursion constants below. To match the explicit calculation on the right, this supplement derives such constants directly for <strong>Haque's original Eq. (2.1)</strong>. It is a separate expansion of the source model, not a claim that the paper used our report's proof.</p>
<p><strong>A. Fix common upper bounds and two source-specific prey thresholds.</strong> In Step 2 take <img src="equations/inline-e0ce1b70288b.svg" alt="\delta=d" align="middle" /> and set</p>
<p><img src="equations/math-f0c8e2aeb8fe.svg" alt="C_H=\frac{ek(r+d)^2}{4r},\quad M_H=C_H/d+1,\quad M_x=M_H/e,\quad M_y=M_H." /></p>
<p>All sufficiently late times satisfy <img src="equations/inline-ffe6d3960617.svg" alt="x\le M_x,y\le M_y" align="middle" />. The strict invasion condition implies <img src="equations/inline-57122724dd05.svg" alt="em&gt;ad" align="middle" /> and <img src="equations/inline-aab8d6eb18a2.svg" alt="s_H&lt;k" align="middle" />, where</p>
<p><img src="equations/math-063c592180c2.svg" alt="s_H=\frac{dc}{em-ad},\qquad x_-:=\frac{dc}{2em},\qquad x_+:=\frac{s_H+k}{2}." /></p>
<p>These constants satisfy <img src="equations/inline-887c2e73ceeb.svg" alt="0&lt;x_-&lt;s_H&lt;x_+&lt;k" align="middle" />. In particular <img src="equations/inline-d73d519839dd.svg" alt="x_-&lt;s_H" align="middle" /> follows from <img src="equations/inline-61b6f1697fd5.svg" alt="(em-ad)/(2em)&lt;1" align="middle" />. Neither auxiliary density is an equilibrium.</p>
<p><strong>B. A low-prey interval has a finite total predation loss.</strong> While <img src="equations/inline-fbff61980ee6.svg" alt="x\le x_-" align="middle" />,</p>
<p><img src="equations/math-4580a065d322.svg" alt="\frac{\dot y}{y}\le\frac{emx_-}{c}-d=-d/2," /></p>
<p>so, from any entry time <img src="equations/inline-60637919cef5.svg" alt="t_0" align="middle" /> after the upper bounds apply,</p>
<p><img src="equations/math-4478df5c5b62.svg" alt="y(t)\le M_y e^{-d(t-t_0)/2},\qquad
\int_{t_0}^{t}\frac{my(\tau)}{Q(\tau)}\,d\tau
\le\frac{2mM_y}{cd}=:A_H." /></p>
<p>On this interval <img src="equations/inline-b1e34a81ed1c.svg" alt="r(1-x/k)\ge q_-:=r(1-x_-/k)&gt;0" align="middle" />. Integrating the prey logarithmic equation gives</p>
<p><img src="equations/math-f3b00ad2bcc3.svg" alt="\log\frac{x(t)}{x(t_0)}\ge q_-(t-t_0)-A_H." /></p>
<p>If the interval had no finite exit, its right side would grow without bound, contradicting <img src="equations/inline-fbff61980ee6.svg" alt="x\le x_-" align="middle" />. The first exit may depend on the initial density. Every later low-prey excursion begins at <img src="equations/inline-c308349366d4.svg" alt="x(t_0)=x_-" align="middle" /> and therefore satisfies</p>
<p><img src="equations/math-377fa9c9e398.svg" alt="x(t)\ge x_-e^{-A_H}=:\varepsilon_x^H&gt;0." /></p>
<p>Outside those intervals <img src="equations/inline-116244ef7056.svg" alt="x\ge x_-" align="middle" />, so the same bound is eventually valid at every time, independently of the positive initial state.</p>
<p><strong>C. Choose a predator threshold that guarantees prey recovery and later predator growth.</strong> Use the source per-capita growth <img src="equations/inline-ff6eb2279734.svg" alt="g(x,y)=emx/(ax+by+c)-d-hy" align="middle" />. Write</p>
<p><img src="equations/math-e07334f47210.svg" alt="q_+=r(1-x_+/k)&gt;0,\quad Q_+=ax_++c,\quad
g_+=emx_+/Q_+-d&gt;0," /></p>
<p><img src="equations/math-fc4c23c8a762.svg" alt="K_H=h+\frac{emx_+b}{Q_+^2},\qquad
\eta_H=\min\left\{\frac{cq_+}{2m},\frac{g_+}{2K_H}\right\}&gt;0." /></p>
<p>For <img src="equations/inline-c6d17f8052d0.svg" alt="x\le x_+" align="middle" /> and <img src="equations/inline-c10fb6e6ae9b.svg" alt="y\le\eta_H" align="middle" />, predation is at most <img src="equations/inline-9929dc9199bd.svg" alt="m\eta_H/c\le q_+/2" align="middle" />. Hence</p>
<p><img src="equations/math-6f6188ea21e9.svg" alt="\frac{\dot x}{x}\ge\gamma_H:=q_+/2&gt;0." /></p>
<p>At <img src="equations/inline-8a359b5541be.svg" alt="x=x_+" align="middle" />, use</p>
<p><img src="equations/math-6335ef22e0ba.svg" alt="\frac{1}{Q_++by}\ge\frac1{Q_+}-\frac{by}{Q_+^2}" /></p>
<p>to obtain</p>
<p><img src="equations/math-5edabb03571b.svg" alt="g(x_+,y)\ge g_+-K_Hy\ge g_+/2&gt;0\qquad(0\le y\le\eta_H)." /></p>
<p>The inequality for reciprocals follows by bringing both sides to a common denominator: their difference is <img src="equations/inline-a08f80f663e5.svg" alt="(by)^2/[Q_+^2(Q_++by)]\ge0" align="middle" />. Also <img src="equations/inline-90128e16948a.svg" alt="g_x=em(by+c)/Q^2&gt;0" align="middle" />, so the same lower bound holds whenever <img src="equations/inline-bc86c7a67905.svg" alt="x\ge x_+" align="middle" />.</p>
<p><strong>D. Convert bounded recovery time into a common predator lower bound.</strong> Once <img src="equations/inline-3f8b4eae69ab.svg" alt="x\ge\varepsilon_x^H" align="middle" /> permanently, prey reach <img src="equations/inline-3b559865b485.svg" alt="x_+" align="middle" /> during a low-predator interval within at most</p>
<p><img src="equations/math-4c7dc0507a95.svg" alt="T_H=\frac1{\gamma_H}\log\frac{x_+}{\varepsilon_x^H}." /></p>
<p>If the interval ends earlier, predators have already returned to <img src="equations/inline-722df4f40030.svg" alt="\eta_H" align="middle" />; prey need not have reached <img src="equations/inline-3b559865b485.svg" alt="x_+" align="middle" /> yet. Otherwise, at <img src="equations/inline-e8f251d8c7f7.svg" alt="x=x_+,y\le\eta_H" align="middle" /> the prey derivative is positive, so prey cannot cross below <img src="equations/inline-3b559865b485.svg" alt="x_+" align="middle" /> while the interval lasts. Predator per-capita growth is then at least <img src="equations/inline-4522586e272c.svg" alt="g_+/2" align="middle" />, and the positive predator density must reach <img src="equations/inline-722df4f40030.svg" alt="\eta_H" align="middle" /> in finite additional time.</p>
<p>Before that recovery, the source competition term matters: the valid uniform estimate is</p>
<p><img src="equations/math-b1e6c207de6c.svg" alt="\frac{\dot y}{y}\ge-d-hM_y=:-D_H," /></p>
<p>not merely <img src="equations/inline-50e09407a18b.svg" alt="-d" align="middle" />. Each later low-predator interval begins at <img src="equations/inline-bf7be47d5c41.svg" alt="y(t_0)=\eta_H" align="middle" />. Its maximum loss occurs during a period of at most <img src="equations/inline-558b95d00cd6.svg" alt="T_H" align="middle" />, giving</p>
<p><img src="equations/math-c91fdfc55773.svg" alt="\boxed{\varepsilon_y^H=\eta_H e^{-D_HT_H}&gt;0.}" /></p>
<p>If the predator density starts below <img src="equations/inline-722df4f40030.svg" alt="\eta_H" align="middle" />, the first recovery time can depend on the start, but it is finite by the preceding growth argument. All subsequent excursions and all times outside them satisfy the common bound.</p>
<p><strong>E. State the quantifiers and check the numbers.</strong> The four constants <img src="equations/inline-338630ec89f9.svg" alt="\varepsilon_x^H,\varepsilon_y^H,M_x,M_y" align="middle" /> depend only on the source parameters. For every <img src="equations/inline-10678e29db88.svg" alt="x_0,y_0&gt;0" align="middle" />, there is a finite <img src="equations/inline-10b073a77824.svg" alt="T(x_0,y_0)" align="middle" /> such that</p>
<p><img src="equations/math-66cf8bdbd508.svg" alt="\varepsilon_x^H\le x(t)\le M_x,\qquad
\varepsilon_y^H\le y(t)\le M_y\qquad(t\ge T)." /></p>
<p>For the Table 7 selection <img src="equations/inline-ba2625176692.svg" alt="(r,k,a,b,c,e,d,h,m)=(0.806,100,15,16,17,0.333,0.3,0.01,20)" align="middle" />, the source invasion threshold is <img src="equations/inline-ae6a0f71cf82.svg" alt="13.666666667&lt;20" align="middle" />. Direct substitution gives:</p>
<table>
<thead>
<tr>
<th>Source-proof quantity</th>
<th style="text-align:right">Recalculated value</th>
</tr>
</thead>
<tbody>
<tr>
<td><img src="equations/inline-20c762a5ffda.svg" alt="C_H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-9976f5212bc4.svg" alt="12.634540571" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-5219f0452a9a.svg" alt="M_H=M_y" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-65142397bc33.svg" alt="43.115135236" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-8a9f605aee04.svg" alt="s_H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-31534f7bab80.svg" alt="2.361111111" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-5a1516334c53.svg" alt="x_-,x_+" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-9e363ce8b875.svg" alt="0.382882883,\ 51.180555556" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-658c399ebd16.svg" alt="A_H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-c3cf06892d0d.svg" alt="338.157923418" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-19feb91f7d6a.svg" alt="\gamma_H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-d26f3d51ab04.svg" alt="0.196742361" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-722df4f40030.svg" alt="\eta_H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-a5ed456a8619.svg" alt="0.167231007" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-2c5080f581f8.svg" alt="g(x_+,\eta_H)" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-beb5c9fc54bd.svg" alt="0.131232711&gt;g_+/2" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-a99a71cf6208.svg" alt="D_H,T_H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-57612e651c66.svg" alt="0.731151352,\ 1743.667745426" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-f5aaec7b1376.svg" alt="\log_{10}\varepsilon_x^H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-2add89040a7c.svg" alt="-147.277054201" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-656322dc9898.svg" alt="\log_{10}\varepsilon_y^H" align="middle" /></td>
<td style="text-align:right"><img src="equations/inline-f4096cc58b4b.svg" alt="-554.452216842" align="middle" /></td>
</tr>
</tbody>
</table>
<p>Logarithms are shown to avoid numerical underflow: both exact exponential bounds are strictly positive. Their small size reflects repeated worst-case estimates and is not a predicted population minimum. As in the right column, positivity at finite times, an eventual upper bound, uniform permanence and convergence to one equilibrium are distinct statements. This proof establishes permanence and allows persistent oscillation. Boundary starts still remain on their invariant axes.</p>

</details>
</td>
<td width="50%" valign="top">
<p>Our weighted total W=ex+y cancels the predation transfer and satisfies Ẇ=ex f(x)−dy≤C−δW, giving a uniform eventual bound. For emk&gt;dβ, we bound prey away from zero, control maximum predator losses during prey recovery, and derive liminf x≥εₓ and liminf y≥εᵧ. The expanded right cell retains the explicit constants.</p>
<details><summary><strong>Mathematical Details: 3.4 complete matched derivation</strong></summary>
<p><strong>Result on Slide 03:</strong></p>
<blockquote>From every strictly positive start, both species eventually stay above positive bounds shared by all such starts.</blockquote>
<p>When emk &gt; dβ, every strictly positive initial state eventually satisfies positive lower and finite upper bounds that are independent of the initial state. The entry time T may depend on the initial state.</p>
<p><img src="equations/eq-058.svg" alt="Uniform permanence and its quantifiers"></p>
<p>All bounds are fixed once the model parameters are specified; a sufficiently large time is then chosen for each strictly positive initial state. This property is called uniform permanence.</p>
<h6>3.4.1 Mathematical Meaning of Permanence</h6>
<p>Permanence means that both populations remain positive at finite times and eventually stay away from the extinction boundary and infinity.</p>
<p><img src="figures/s34-permanent-region.svg" alt="Geometric illustration of a common long-term bounded region"></p>
<p><em>This is a geometric illustration of the definition, not a phase portrait for arbitrary parameters or a proof that the rectangle itself is forward invariant.</em></p>
<table><tbody><tr><td>Property</td><td>Mathematical requirement</td></tr><tr><td>Positivity</td><td>Strictly positive at finite times</td></tr><tr><td>Ultimate boundedness</td><td>Eventually bounded above</td></tr><tr><td>Uniform permanence</td><td>Common positive lower and finite upper bounds for all strictly positive starts</td></tr></tbody></table>
<details>
<summary><b>Mathematical Details: Positivity, Boundedness and Permanence</b></summary>
<p>Compare z₁(t)=exp(t), z₂(t)=exp(−t) and z₃(t)=2+sin(t). All three functions are positive, but their long-term bounds differ.</p>
<p><img src="figures/s34-basic-properties.svg" alt="Exponential growth, exponential decay and bounded oscillations"></p>
<table><tbody><tr><td>Function</td><td>Positive</td><td>Bounded</td><td>Eventually away from zero</td></tr><tr><td>exp(t)</td><td>Yes</td><td>No</td><td>Yes</td></tr><tr><td>exp(−t)</td><td>Yes</td><td>Yes</td><td>No</td></tr><tr><td>2+sin(t)</td><td>Yes</td><td>Yes</td><td>Yes</td></tr></tbody></table>
<p>The third function oscillates indefinitely but always satisfies 1≤z₃(t)≤3. Permanence does not require convergence to a single equilibrium. Uniform permanence of an entire dynamical system additionally requires bounds that apply to all strictly positive initial states.</p>
</details>
<h6>3.4.2 Invasion Condition and Critical Prey Density</h6>
<p>Following Report v9, define the critical consumption parameter m_c and the critical prey density s. The following three invasion conditions are equivalent:</p>
<p><img src="equations/eq-059.svg" alt="s, m_c and the three equivalent invasion conditions"></p>
<p>The density s is the prey density at which the per-capita growth rate of a rare predator is zero. At a finite positive predator density, the prey density required for zero growth is higher.</p>
<p><img src="figures/s34-prey-invasion-threshold.svg" alt="Rare-predator per-capita growth versus prey density"></p>
<p>Under s&lt;k, choose the auxiliary prey densities a=s/2 and b=(s+k)/2 for the prey-low and predator-low interval estimates, respectively:</p>
<p><img src="equations/eq-060.svg" alt="Relation between the auxiliary thresholds a, s, b and k"></p>
<p><img src="figures/s34-auxiliary-thresholds.svg" alt="Auxiliary prey thresholds used in the proof"></p>
<table><tbody><tr><td>Threshold</td><td>Role in the proof</td></tr><tr><td>a=s/2</td><td>Below this prey density, predators decline at a per-capita rate of at least d/2</td></tr><tr><td>b=(s+k)/2</td><td>Once prey reach this density, sufficiently rare predators have positive per-capita growth</td></tr></tbody></table>
<p>The values a and b are auxiliary constants in the proof, not new equilibria or bifurcation points.</p>
<h6>3.4.3 Positivity and Uniform Upper Bounds</h6>
<p><strong>Step 1 — Positivity.</strong> The original right-hand sides contain factors x and y, respectively. For strictly positive initial states, integration of the logarithmic derivatives on the maximal existence interval yields:</p>
<p><img src="equations/eq-061.svg" alt="Exponential integral representations of positive solutions"></p>
<p>The exponential factors are strictly positive, so x(t), y(t)&gt;0 at every finite time for which the solution exists. The vector field is smooth near the nonnegative quadrant; uniqueness makes both axes invariant.</p>
<p><strong>Step 2 — Weighted population total.</strong> The report defines W=ex+y. On differentiation, the feeding terms −eP and +eP cancel, leaving a simple scalar rate of change.</p>
<p><img src="figures/s34-weighted-flux.svg" alt="Cancellation of feeding flux in the weighted total"></p>
<p><img src="equations/eq-062.svg" alt="Construction of W, cancellation and differential inequality"></p>
<p><strong>Step 3 — Differential inequality.</strong> Adding dW gives ex[f(x)+d] on the right. Since f is a quadratic with negative leading coefficient, eu[f(u)+d] is a cubic with negative leading coefficient and has a finite maximum C_W on the nonnegative half-line. Thus Ẇ+dW≤C_W. Applying the integrating factor exp(dt) yields:</p>
<p><img src="equations/eq-063.svg" alt="Explicit comparison upper bound for the weighted total"></p>
<details>
<summary><b>Mathematical Details: Differential Inequality and Integrating Factor</b></summary>
<p>Multiply Ẇ+dW≤C_W by the positive factor exp(dt), preserving the inequality. By the product rule, the left-hand side is d[exp(dt)W(t)]/dt. Integrating from 0 to t gives exp(dt)W(t)−W(0)≤(C_W/d)(exp(dt)−1). Divide by exp(dt) to obtain the comparison bound.</p>
<p>Equivalently, compare with the scalar linear ODE U̇=C_W−dU, U(0)=W(0). The weighted total W(t) never exceeds U(t).</p>
</details>
<p><strong>Step 4 — Uniform ultimate upper bounds.</strong> As exp(−dt)→0, the upper limit of W is at most C_W/d. Fix any M_W&gt;C_W/d. Every trajectory eventually satisfies W(t)≤M_W. Since ex≤W and y≤W, both populations have common ultimate upper bounds:</p>
<p><img src="equations/eq-064.svg" alt="Ultimate bound for W and bounds Mₓ, Mᵧ"></p>
<p><img src="figures/s34-weighted-bound.svg" alt="Comparison upper bounds for different initial totals"></p>
<p>The finite-time bound excludes finite-time blow-up. Together with invariance of the quadrant and smoothness of the vector field, it allows continuation to all t≥0. This establishes positivity, global existence and uniform ultimate boundedness; strictly positive lower bounds remain to be proved.</p>
<h6>3.4.4 Uniform Positive Lower Bound for Prey</h6>
<p><strong>Step 1 — Predator decline at low prey density.</strong> Fix a=s/2. When 0&lt;x≤a, use β+y≥β and s=dβ/(em) to show that the net per-capita predator growth rate is at most −d/2.</p>
<p><img src="equations/eq-065.svg" alt="Exponential upper bound for predators on a low-prey interval"></p>
<p>Let t₀ be the start of this low-prey interval, after the common ultimate bounds have become valid, so y(t₀)≤M_y. The estimate holds throughout the interval as long as x≤a.</p>
<p><strong>Step 2 — A uniform bound on cumulative prey loss.</strong> Per-capita prey loss satisfies my/(β+y)≤my/β. Substitute the exponential upper bound for y and integrate:</p>
<p><img src="equations/eq-066.svg" alt="Cumulative per-capita prey loss is at most Cₓ"></p>
<p><img src="figures/s34-cumulative-loss.svg" alt="Finite area under the exponential loss bound"></p>
<p>C_x=2mM_y/(βd) is independent of the initial state. Even a long low-prey interval cannot accumulate more than this bound in per-capita prey loss.</p>
<p><strong>Step 3 — Prey must leave the low-density region.</strong> Since a&lt;k, f is continuous and strictly positive on [0,a]. Let q_a be its positive minimum. Integrate the inequality for per-capita prey growth:</p>
<p><img src="equations/eq-067.svg" alt="Logarithmic prey-growth inequality and exponential lower bound"></p>
<p>If x(t) never exceeds a, the lower bound grows without limit as t→∞ because x(t₀)&gt;0 and q_a&gt;0. This contradicts x≤a. Thus every positive prey population eventually leaves the low-density region in finite time. If x&lt;a at the start of the ultimately bounded stage, the first exit time may depend on the initial state.</p>
<p><strong>Step 4 — A common lower bound on all later low-prey intervals.</strong> For each later interval with x&lt;a, continuity gives x(t₀)=a at entry. Step 3 implies x(t)≥a exp[q_a(t−t₀)−C_x]≥a exp(−C_x). Define:</p>
<p><img src="equations/eq-068.svg" alt="Explicit uniform positive prey lower bound εₓ"></p>
<p>Outside these intervals, x≥a≥ε_x. Thus, after the first low-density interval has ended, x(t)≥ε_x at every future time.</p>
<p><img src="figures/s34-prey-excursions.svg" alt="Later low-prey excursions and a common positive lower bound"></p>
<details>
<summary><b>Mathematical Details: Excursion Argument</b></summary>
<p>An excursion argument partitions a trajectory into intervals of entry and exit from a low-density set. For one completed low-prey excursion, let t₀ be the entry time and t₁ the exit time. Then x(t₀)=a, x(t)&lt;a for t₀&lt;t&lt;t₁, and x(t₁)=a. An interval with no exit is excluded by the preceding contradiction.</p>
<p><img src="figures/s34-single-excursion.svg" alt="Entry and exit of a single low-prey excursion"></p>
<p>Each sufficiently late entry has the same prey density a and the same predator upper bound M_y. The same cumulative-loss constant C_x therefore applies. Initial recovery times may differ, but all later intervals share the positive lower bound.</p>
</details>
<h6>3.4.5 Uniform Positive Lower Bound for Predators</h6>
<p>The long-term prey lower bound x(t)≥ε_x has been established. To bound predators below, show that a low predator density allows prey to recover within a common bounded time, restoring positive predator growth.</p>
<p><strong>Step 1 — Choose a low-predator threshold.</strong> Let b=(s+k)/2, so s&lt;b&lt;k. Since f is continuous and strictly positive on [0,b], define the positive minimum q_b. Choose η&gt;0 small enough that predation pressure is at most q_b/2 and that rare predators have positive growth when prey reach b. One explicit choice is:</p>
<p><img src="equations/eq-069.svg" alt="Explicit choice of q_b and η and the two inequalities"></p>
<p>This η is positive because q_b&gt;0 and emb/d&gt;β (since b&gt;s). The first part of the minimum gives mη/(β+η)≤mη/β≤q_b/2; the second gives β+η&lt;emb/d, so the second growth rate is strictly positive.</p>
<p><strong>Step 2 — A uniform estimate of prey recovery time.</strong> While y≤η and prey have not reached b, the net per-capita prey growth rate is at least γ=q_b/2&gt;0. After the uniform prey lower bound has become valid, the initial prey density on the interval satisfies x(t₀)≥ε_x. Integrating gives:</p>
<p><img src="equations/eq-070.svg" alt="Exponential prey recovery bound and time bound T_b"></p>
<p><img src="figures/s34-prey-recovery.svg" alt="Comparison lower bound and upper recovery time to b"></p>
<p>If predators leave the low-density region before T_b, the excursion has already ended. Otherwise prey reach b within T_b (or require no recovery if x≥b initially). At x=b and y≤η, ẋ≥γb&gt;0, so prey cannot cross below b again while y≤η.</p>
<p><strong>Step 3 — Predator recovery after prey have recovered.</strong> When x≥b and 0&lt;y≤η, the per-capita predator growth rate has a positive lower bound ρ:</p>
<p><img src="equations/eq-071.svg" alt="Positive per-capita predator growth during recovery"></p>
<p>Let t_r be the time prey reach b (or t_r=t₀ if already there). While predators remain in the low-density interval, y(t) grows at least as exp[ρ(t−t_r)]. Since y(t_r)&gt;0, predators cannot remain below η indefinitely and reach η in finite time.</p>
<p><img src="figures/s34-recovery-mechanism.svg" alt="Recovery mechanism at low predator density"></p>
<p><strong>Step 4 — Bound the maximum loss before recovery.</strong> At any nonnegative state, the net per-capita predator growth rate is at least −d. Starting from the entry y(t₀)=η of a later low-predator excursion, predator density cannot fall below η exp(−dT_b) during the prey recovery time of at most T_b. If the interval ends sooner, the same bound holds; if prey reach b, predators then increase until the excursion ends.</p>
<p><img src="equations/eq-072.svg" alt="Explicit uniform positive predator lower bound εᵧ"></p>
<p><img src="figures/s34-predator-excursion.svg" alt="Uniform lower bound during a low-predator excursion"></p>
<p>If y&lt;η at the start of this argument, the first recovery time can depend on the initial state, but Steps 2–3 show that the interval must end. Every later low-density excursion has entry density η and recovery time at most T_b. The same ε_y applies throughout; outside these intervals y≥η≥ε_y. Hence every strictly positive initial state eventually satisfies y(t)≥ε_y&gt;0.</p>
<details>
<summary><b>Mathematical Details: Bounded Recovery Time and Positive Lower Bound</b></summary>
<p>Consider a population starting at density η. Its maximum decay rate is d during the first stage, which lasts at most T; thereafter it grows. Even with the worst-case mortality-only estimate, the first stage satisfies:</p>
<p><img src="equations/eq-073.svg" alt="Worst-case decay lower bound over a finite interval"></p>
<p><img src="figures/s34-recovery-parameter.svg" alt="Conservative lower bounds for different recovery times and decay rates"></p>
<table><tbody><tr><td>η</td><td>d</td><td>T</td><td>η exp(−dT)</td></tr><tr><td>1</td><td>0.2</td><td>2</td><td>0.670320</td></tr><tr><td>1</td><td>0.5</td><td>4</td><td>0.135335</td></tr><tr><td>1</td><td>0.5</td><td>8</td><td>0.018316</td></tr><tr><td>1</td><td>1</td><td>8</td><td>0.000335</td></tr></tbody></table>
<p>The key is that d and T are finite constants independent of the initial state, making the lower bound strictly positive. In the model, T_b follows from the uniform prey lower bound and growth rate, not from observing a single simulated trajectory.</p>
</details>
<h6>3.4.6 Proof of Uniform Permanence</h6>
<p>Section 3.4.3 gives M_x=M_W/e and M_y=M_W; Section 3.4.4 gives ε_x=a exp(−C_x)&gt;0; Section 3.4.5 gives ε_y=η exp(−dT_b)&gt;0. All four bounds depend only on parameters and fixed auxiliary constants, not on the initial state. Choose a sufficiently late time T(x₀,y₀) so that every estimate holds simultaneously:</p>
<p><img src="equations/eq-058.svg" alt="Common long-term bounds for every strictly positive initial state"></p>
<p>The corresponding lower- and upper-limit formulation is:</p>
<p><img src="equations/eq-074.svg" alt="Limit inferior and limit superior conditions for uniform permanence"></p>
<p>Thus emk&gt;dβ is sufficient for uniform permanence of this model. By Section 3.3, predators converge to zero when emk≤dβ, so the condition is also necessary. This completes the proof.</p>
<details>
<summary><b>Mathematical Details: Limit Superior and Limit Inferior</b></summary>
<p>An ordinary limit may not exist for an indefinitely oscillating function. Consider z(t)=3+sin(t). On every sufficiently late tail interval, the supremum is 4 and the infimum is 2. The limit superior and limit inferior are therefore:</p>
<p><img src="equations/eq-075.svg" alt="Definitions of limsup and liminf and an oscillatory example"></p>
<p><img src="figures/s34-limsup-liminf.svg" alt="Limit superior and limit inferior of bounded oscillations"></p>
<p>Permanence allows indefinite oscillation. Common positive lower limits and finite upper limits for both populations imply uniform permanence, with slightly relaxed bounds if necessary to obtain eventual interval inequalities.</p>
</details>
<h6>3.4.7 Numerical Illustration</h6>
<p>Fix r=1, k=10, α=0.4, m=2, β=4, e=0.4 and d=1.5.</p>
<p><img src="equations/eq-076.svg" alt="The numerical example satisfies the invasion condition"></p>
<p>Take three strictly positive initial states A=(1,0.2), B=(14,4), C=(3,8), and integrate the full nonlinear ODE using RK4 (step size 0.01).</p>
<p><img src="figures/s34-prey-trajectories.svg" alt="Prey trajectories for three initial states"></p>
<p><img src="figures/s34-predator-trajectories.svg" alt="Predator trajectories for three initial states"></p>
<p>Initial state A illustrates predator decline at low prey density, followed by predator recovery after prey increase.</p>
<table><tbody><tr><td>Time t</td><td>Prey x(t)</td><td>Predator y(t)</td></tr><tr><td>0</td><td>1.0000</td><td>0.2000</td></tr><tr><td>1</td><td>3.9208</td><td>0.0668</td></tr><tr><td>2</td><td>9.6336</td><td>0.0628</td></tr><tr><td>5</td><td>9.8056</td><td>0.2166</td></tr><tr><td>10</td><td>9.4049</td><td>0.6785</td></tr><tr><td>20</td><td>9.2123</td><td>0.9057</td></tr><tr><td>40</td><td>9.2079</td><td>0.9109</td></tr></tbody></table>
<p>These finite-time trajectories illustrate the recovery mechanism; they do not prove uniform permanence. The preceding inequalities establish the global conclusion.</p>
<p><strong>Calculation of theoretical bounds.</strong> Substitution gives s=7.5, a=3.75 and b=8.75. For C_W, differentiate the cubic and take its positive critical point, which is the unique maximum on the nonnegative half-line.</p>
<p><img src="equations/eq-077.svg" alt="Calculation of the maximum C_W"></p>
<p>Fix M_W=C_W/d+1. Since f is concave on [0,b], its minimum is at an endpoint, q_b=min{f(0),f(b)}. The formulas in Sections 3.4.3–3.4.5 then give:</p>
<table><tbody><tr><td>Mathematical constant</td><td>Value</td></tr><tr><td>M_W</td><td>6.006851</td></tr><tr><td>M_x</td><td>15.017127</td></tr><tr><td>M_y</td><td>6.006851</td></tr><tr><td>C_x</td><td>4.004567</td></tr><tr><td>ε_x</td><td>0.06837067</td></tr><tr><td>q_b</td><td>0.562500</td></tr><tr><td>γ</td><td>0.281250</td></tr><tr><td>η</td><td>0.333333</td></tr><tr><td>ρ</td><td>0.115385</td></tr><tr><td>T_b</td><td>17.251076</td></tr><tr><td>ε_y</td><td>1.926673e-12</td></tr></tbody></table>
<details>
<summary><b>Mathematical Details: Conservativeness of Theoretical Bounds</b></summary>
<p>The explicit bounds use several worst-case estimates: y≤M_y, my/(β+y)≤my/β, and ẏ/y≥−d. Each estimate sacrifices precision to obtain a statement valid for all strictly positive initial states. For example, the calculation of ε_y assumes no feeding gain during the entire maximum prey recovery time.</p>
<p>Thus ε_y≈1.93×10⁻¹² does not mean that actual trajectories reach this value. It is a strictly positive guaranteed bound, not an optimal lower bound or a prediction of the actual minimum population density.</p>
</details>
<h6>3.4.8 Boundary Dynamics under Permanence</h6>
<p>Uniform permanence applies only to strictly positive initial states. Both coordinate axes are invariant, so an initially absent population does not appear spontaneously. When emk&gt;dβ, the long-term behaviour in the nonnegative state space is as follows:</p>
<p><img src="figures/s34-boundary-behaviour.svg" alt="Boundary and interior states under permanence"></p>
<table><tbody><tr><td>Initial state</td><td>Long-term behaviour</td></tr><tr><td>x₀&gt;0, y₀&gt;0</td><td>Both populations satisfy common positive long-term lower bounds</td></tr><tr><td>x₀&gt;0, y₀=0</td><td>Converges to E₁=(k,0)</td></tr><tr><td>x₀=0, y₀&gt;0</td><td>Converges to E₀=(0,0)</td></tr><tr><td>x₀=y₀=0</td><td>Remains at the origin</td></tr></tbody></table>
<p>Interior trajectories have common positive lower bounds and cannot converge to E₁. Combining this with the extinction result in Section 3.3 gives the basin of E₁ (the set of initial states converging to E₁) in both parameter regimes:</p>
<p><img src="equations/eq-078.svg" alt="Basin of E₁ in the two invasion regimes"></p>
<h6>Summary of Section 3.4</h6>
<p><img src="figures/s34-proof-summary.svg" alt="Complete proof structure for uniform permanence"></p>
<p>For this model with positive parameters, uniform permanence from every strictly positive initial state holds if and only if:</p>
<p><img src="equations/eq-079.svg" alt="Necessary and sufficient threshold for uniform permanence"></p>
<p>Report correspondence: Report Group 2 v9, Theorem 3.2(ii), Basin and persistence, the proof of <code>thm:boundary-dynamics</code> in the <a href="../references/report-v9/Report_Group2_v9.tex">original LaTeX</a>. The explicit constants, intermediate excursion estimates and numerical examples expand the proof route used in the report.</p>
<h5>Report and reproducible sources</h5>
<p>The boundary result and both global proofs correspond to Proposition 3.1 and Theorem 3.2(i)–(ii) in <a href="../references/report-v9/Report_Group2_v9.pdf">Group 2, *Report_Group2_v9*</a>.</p>
</details>
</td>
</tr></tbody>
</table>



---

[Contents](../README_EN.md) · [Original report and source](../references/report-v9/README.md) · [Original equation LaTeX](equations/SOURCES.md) · [Added equation LaTeX](equations/source.json) · [Paired content source](literature.json) · [Source algebra and numerical checks](verify_source_boundary.py)
