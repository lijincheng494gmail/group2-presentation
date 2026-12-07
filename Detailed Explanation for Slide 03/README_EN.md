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

**Read each row horizontally:** the cited mathematical operation on the left is immediately applied to our original-dimensional model on the right. Open the corresponding right cell for the preserved full derivation; generic theory is distinguished from the model-specific proof.

### 3.1 · Boundary equilibria and axial dynamics

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Mainul Haque (2011), Detailed Study of the Beddington–DeAngelis Predator–Prey Model</a></p><p>Haque (2011) organizes the steady-state analysis by first finding equilibria on the extinction boundaries.</p></td><td><strong>1. Substitution / result</strong><p>In our model set y=0 and solve x f(x)=0 to obtain nonnegative x=0,k; on x=0, ẏ=−dy permits only y=0.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>The next operation is to evaluate the Jacobian at each boundary state and classify directions by eigenvalue signs.</p></td><td><strong>2. Substitution / result</strong><p>Here J(E₀)=diag(r,−d), making E₀ a saddle. On the prey axis, ẋ&gt;0 below k and ẋ&lt;0 above k, so every positive prey-only solution approaches E₁=(k,0).</p><details><summary><strong>Mathematical Details: 3.1 complete matched derivation</strong></summary>
<blockquote>E₀ = (0,0) is a saddle. In the absence of predators, a positive prey population approaches E₁ = (k,0).</blockquote>
<h6>3.1.1 Derivation of the Boundary Equilibria</h6>
<p>For our model,</p>
<p><img src="equations/eq-001.svg" alt="Original predator–prey equations and f(x)" /></p>
<p>All parameters are positive. At an equilibrium, the derivatives of both state variables must vanish simultaneously:</p>
<p><img src="equations/eq-002.svg" alt="dx/dt = dy/dt = 0" /></p>
<p><strong>Case 1: the prey axis (y = 0).</strong> The predator equation is automatically zero, while the prey equation reduces to weak Allee growth. Setting its growth rate to zero gives:</p>
<p><img src="equations/eq-003.svg" alt="Setting y = 0 yields x = 0, k, or −1/α" /></p>
<p>The negative root −1/α is inadmissible because population densities must be nonnegative.</p>
<p><strong>Case 2: the predator axis (x = 0).</strong> There is no gain from feeding. Since d &gt; 0, the predator equation vanishes only at y = 0.</p>
<p><img src="equations/eq-004.svg" alt="Setting x = 0 gives dy/dt = −dy = 0, hence y = 0" /></p>
<p>Therefore, there are exactly two boundary equilibria in the nonnegative state space:</p>
<p><img src="equations/eq-005.svg" alt="E₀ = (0,0), E₁ = (k,0)" /></p>
<p><img src="figures/boundary-equilibria.svg" alt="Boundary versus interior equilibria" /></p>
<p><em>E₀ represents the absence of both populations. E₁ is the prey-only equilibrium. The interior point E</em> illustrates the location of a coexistence equilibrium, if one exists.*</p>
<details>
<summary><b>Mathematical Details: Definition of an Equilibrium Point</b></summary>
<p>For a two-dimensional autonomous ODE, each state (x,y) has a velocity vector (F(x,y),G(x,y)). An equilibrium is a state at which this vector is zero:</p>
<p><img src="equations/eq-006.svg" alt="General autonomous system and equilibrium condition" /></p>
<p><img src="figures/equilibrium-vector.svg" alt="Velocity vectors at ordinary states and equilibria" /></p>
<p>Both derivatives must vanish simultaneously. If only the prey derivative is zero while the predator population continues to change, the system is not at equilibrium.</p>
<p>For an autonomous system with unique solutions, a solution starting at an equilibrium remains there. An equilibrium need not be stable. Stability asks whether sufficiently small perturbations remain nearby; asymptotic stability also requires convergence back to the equilibrium.</p>
</details>
<details>
<summary><b>Mathematical Details: Boundary and Coexistence Equilibria</b></summary>
<p>Population densities are nonnegative, so the state space of this model is</p>
<p><img src="equations/eq-007.svg" alt="Nonnegative quadrant Ω" /></p>
<table><tbody><tr><td>Type</td><td>Mathematical condition</td><td>Ecological meaning</td></tr><tr><td>Boundary equilibrium</td><td>x = 0 or y = 0</td><td>At least one population is absent</td></tr><tr><td>Coexistence equilibrium</td><td>x &gt; 0 and y &gt; 0</td><td>Both populations are present</td></tr></tbody></table>
<p>Boundary equilibria lie on the boundary of the state space; strictly positive coexistence equilibria lie in its interior. Solving the equations on the axes does not determine the existence or number of interior equilibria.</p>
</details>
<h6>3.1.2 Saddle Property of the Origin E₀</h6>
<p><strong>Result on Slide 03: E₀ = (0,0) is a saddle.</strong></p>
<p>For our model, the Jacobian matrix is</p>
<p><img src="equations/eq-008.svg" alt="Full Jacobian of the original model" /></p>
<details>
<summary><b>Mathematical Details: Complete Derivation of the Jacobian</b></summary>
<p>Define the right-hand sides F and G. The Jacobian consists of their first partial derivatives:</p>
<p><img src="equations/eq-009.svg" alt="F, G and the definition of J" /></p>
<p><strong>1. Partial derivative of F with respect to x.</strong> Hold y fixed and apply the product rule. The predation term is linear in x, with coefficient my/(β+y).</p>
<p><img src="equations/eq-010.svg" alt="Product rule and Fₓ" /></p>
<p><strong>2. Partial derivative of F with respect to y.</strong> Prey growth is independent of y. Apply the quotient rule to y/(β+y), then multiply by −mx.</p>
<p><img src="equations/eq-011.svg" alt="Quotient rule and Fᵧ" /></p>
<p><strong>3. Partial derivative of G with respect to x.</strong> Hold y fixed. Feeding gain is linear in x and mortality is independent of x, giving Gₓ directly.</p>
<p><strong>4. Partial derivative of G with respect to y.</strong> Use the same quotient rule, multiply the result by emx, and subtract the derivative d of the mortality term.</p>
<p><img src="equations/eq-012.svg" alt="Gₓ and Gᵧ" /></p>
<p>Placing these four partial derivatives in the corresponding matrix positions gives the Jacobian above.</p>
</details>
<p><strong>Step 1 — Evaluate the Jacobian at the origin</strong></p>
<p>Substitute the boundary equilibrium E₀ = (0,0) from Slide 03 into the Jacobian. From the prey growth function in Slide 02, f(0) = r.</p>
<p><img src="equations/eq-013.svg" alt="Four Jacobian entries evaluated at the origin" /></p>
<p>Therefore,</p>
<p><img src="equations/eq-014.svg" alt="J(E₀) = diag(r,−d)" /></p>
<p><strong>Step 2 — Compute the eigenvalues</strong></p>
<p>Solve the characteristic equation det(J(E₀) − λI) = 0:</p>
<p><img src="equations/eq-015.svg" alt="Characteristic equation of J(E₀)" /></p>
<p>Since r and d are positive, we obtain two real eigenvalues of opposite signs and their corresponding eigenvectors:</p>
<p><img src="equations/eq-016.svg" alt="λ₁ = r &gt; 0, λ₂ = −d &lt; 0 and corresponding eigenvectors" /></p>
<p><strong>Step 3 — Classify the equilibrium</strong></p>
<p>Both eigenvalues are nonzero and have opposite signs. Hence E₀ is a hyperbolic equilibrium, and the linearisation theorem for hyperbolic equilibria implies that it is a saddle point.</p>
<p><img src="figures/saddle-quadrant.svg" alt="Local saddle structure near the origin" /></p>
<p><em>Phase portrait of the linearised system in the nonnegative quadrant with r = d = 1. Orange indicates the unstable direction, and blue the stable direction. The curves are trajectories of this illustrative linear system.</em></p>
<table><tbody><tr><td>Perturbation direction</td><td>Mathematical behaviour</td><td>Ecological meaning</td></tr><tr><td>Prey direction</td><td>Exponential growth direction</td><td>Rare prey can grow in the absence of predators</td></tr><tr><td>Predator direction</td><td>Exponential decay direction</td><td>Predators decline when prey are absent</td></tr></tbody></table>
<p><strong>Conclusion: E₀ = (0,0) is a saddle point and is unstable.</strong></p>
<details>
<summary><b>Mathematical Details: Mathematical Properties of a Saddle Point</b></summary>
<p>Consider a simple two-dimensional linear system. One variable grows exponentially and the other decays exponentially:</p>
<p><img src="equations/eq-017.svg" alt="Linear saddle system and its analytical solutions" /></p>
<p><img src="figures/saddle-full-plane.svg" alt="Full-plane phase portrait of a linear saddle" /></p>
<p><em>For this linear example, uv is constant along trajectories. The full plane illustrates the mathematical geometry; the ecological model is restricted to the nonnegative quadrant.</em></p>
<p>Set u₀ = v₀ = 0.1:</p>
<table><tbody><tr><td>Time t</td><td>u(t)</td><td>v(t)</td></tr><tr><td>0</td><td>0.1000</td><td>0.1000</td></tr><tr><td>1</td><td>0.2718</td><td>0.0368</td></tr><tr><td>2</td><td>0.7389</td><td>0.0135</td></tr><tr><td>3</td><td>2.0086</td><td>0.0050</td></tr></tbody></table>
<p>Perturbations along the v-axis decay, while those along the u-axis grow. Even though the v component tends to zero, a trajectory with nonzero initial u eventually moves away from the origin in this linear system. A saddle has both stable and unstable directions and is unstable as an equilibrium.</p>
</details>
<details>
<summary><b>Mathematical Details: Linearisation and the Jacobian</b></summary>
<p>For a general nonlinear autonomous system, introduce small perturbations u and v around an equilibrium E<em> = (x</em>,y<em>). Since both right-hand sides vanish at E</em>, a first-order Taylor expansion gives</p>
<p><img src="equations/eq-018.svg" alt="First-order Taylor expansion around an equilibrium" /></p>
<p>All partial derivatives are evaluated at E*. For a twice continuously differentiable system, the remainders are of second order in the perturbation. In matrix form,</p>
<p><img src="equations/eq-019.svg" alt="Perturbation equation in Jacobian matrix form" /></p>
<p><img src="figures/jacobian-meaning.svg" alt="Meaning of the four Jacobian entries" /></p>
<p>The rows identify the affected growth rates, while the columns identify the perturbed state variables. For instance, Fᵧ describes the local effect of a small change in predator density on the prey growth rate.</p>
<p>Linearisation therefore approximates the nonlinear motion near an equilibrium by a linear system. If the equilibrium is hyperbolic, meaning that every eigenvalue has nonzero real part, linearisation determines its local dynamical type. The origin in our model satisfies this condition, with eigenvalues r &gt; 0 and −d &lt; 0.</p>
</details>
<details>
<summary><b>Mathematical Details: Eigenvalues and Local Stability</b></summary>
<p>For a linear system, let z be the perturbation vector, v an eigenvector of J, and λ its associated eigenvalue. The solution along this eigenvector has an exponential form:</p>
<p><img src="equations/eq-020.svg" alt="Linear system, eigenvector condition and eigenmode solution" /></p>
<p>Differentiate this expression and apply the eigenvector relation to verify that it solves the linear ODE:</p>
<p><img src="equations/eq-021.svg" alt="Verification of the eigenmode solution" /></p>
<p><img src="figures/eigenvalue-growth.svg" alt="Effect of real eigenvalues on perturbations" /></p>
<p><em>An initial perturbation of amplitude 1 under three different real eigenvalues.</em></p>
<table><tbody><tr><td>Real eigenvalue</td><td>Perturbation along the eigenvector</td></tr><tr><td>λ &gt; 0</td><td>Exponential growth</td></tr><tr><td>λ &lt; 0</td><td>Exponential decay</td></tr><tr><td>λ = 0</td><td>Constant along this direction in the linear system</td></tr></tbody></table>
<p>For complex eigenvalues, the real part determines the exponential envelope. Eigenvalues with zero real part do not generally allow the stability of the nonlinear system to be decided by linearisation alone. For the origin of our model, two real eigenvalues of opposite signs already establish the saddle property.</p>
</details>
<h6>3.1.3 Convergence of the Prey-only State</h6>
<p><strong>Result on Slide 03: in the absence of predators, every positive initial prey population approaches E₁ = (k,0).</strong></p>
<p>Set y = 0. The predator derivative vanishes, and the prey axis is invariant. On this axis, the original system reduces to</p>
<p><img src="equations/eq-022.svg" alt="One-dimensional prey-only ODE" /></p>
<p>For x &gt; 0, both rx and 1 + αx are positive. The sign of h(x) is therefore determined by the resource-limitation factor 1 − x/k:</p>
<p><img src="equations/eq-023.svg" alt="Sign classification of the prey growth rate" /></p>
<p><img src="figures/prey-phase-line.svg" alt="Phase line of the prey-only equation" /></p>
<p>Below carrying capacity, prey density increases monotonically; above it, prey density decreases monotonically. Combining uniqueness of solutions with monotone convergence gives</p>
<p><img src="equations/eq-024.svg" alt="Every solution with x(0)&gt;0 and y(0)=0 tends to (k,0)" /></p>
<p><img src="figures/prey-trajectories.svg" alt="Prey trajectories from different positive initial densities" /></p>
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
<p><img src="equations/eq-025.svg" alt="Monotonicity, boundedness and existence of a limit below k" /></p>
<p>Suppose L &lt; k. Since L ≥ x₀ &gt; 0, we have h(L) &gt; 0:</p>
<p><img src="equations/eq-026.svg" alt="If L &lt; k, then h(L)&gt;0" /></p>
<p>By continuity of h, there are a constant c &gt; 0 and a time T such that the derivative is at least c for t ≥ T. Integrating gives</p>
<p><img src="equations/eq-027.svg" alt="A strictly positive lower bound on the derivative contradicts boundedness" /></p>
<p>This contradicts x(t) ≤ k. Thus L = k.</p>
<p><strong>Case 2: initial density above carrying capacity.</strong> Suppose x₀ &gt; k. Then h(x) &lt; 0. By uniqueness, the trajectory cannot cross k. It decreases monotonically and is bounded below by k. The bounded trajectory extends to all positive times and converges to some L ≥ k:</p>
<p><img src="equations/eq-028.svg" alt="Monotonicity, boundedness and existence of a limit above k" /></p>
<p>If L &gt; k, then h(L) &lt; 0. By continuity, there are c &gt; 0 and T such that h(x(t)) ≤ −c for t ≥ T. Integrating gives</p>
<p><img src="equations/eq-029.svg" alt="A strictly negative upper bound on the derivative contradicts the lower bound" /></p>
<p>This contradicts x(t) ≥ k. Therefore L = k.</p>
<p><strong>Case 3: initial density at carrying capacity.</strong> If x₀ = k, then h(k) = 0 and uniqueness gives x(t) = k for all time.</p>
<p>In all three cases, x(t) tends to k for every x₀ &gt; 0. The prey axis is invariant, so y(t) remains zero.</p>
<p><img src="equations/eq-024.svg" alt="Convergence to (k,0)" /></p>
<p>This completes the proof.</p>
</details>
<h6>3.1.4 Boundary Stability and Full-system Stability</h6>
<p>For every positive initial prey density with zero initial predator density,</p>
<p><img src="equations/eq-024.svg" alt="Global convergence on the positive prey axis" /></p>
<p>This establishes global asymptotic stability of E₁ relative to the positive prey axis: trajectories on both sides move toward k, and every positive initial state eventually enters any neighbourhood of k.</p>
<p><img src="figures/boundary-vs-full.svg" alt="Stability on the boundary versus stability of the full system" /></p>
<p>However, stability along an invariant boundary does not imply stability in the full two-dimensional system. The latter also depends on the response to perturbations in predator density.</p>
<h6>Summary of Section 3.1</h6>
<table><tbody><tr><td>Result on Slide 03</td><td>Mathematical basis</td></tr><tr><td>E₀ = (0,0)</td><td>Solving the boundary equations</td></tr><tr><td>E₁ = (k,0)</td><td>Solving the boundary equations</td></tr><tr><td>E₀ is a saddle</td><td>Two real Jacobian eigenvalues of opposite signs</td></tr><tr><td>Prey approach k in the absence of predators</td><td>Phase line analysis and monotone convergence</td></tr></tbody></table>
</details></td></tr>
</tbody>
</table>

### 3.2 · The rare-predator invasion threshold

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Mainul Haque (2011), Detailed Study of the Beddington–DeAngelis Predator–Prey Model</a></p><p>Invasion analysis in Haque (2011) uses the rare-predator per-capita growth rate, equivalently the predator-direction eigenvalue at a boundary equilibrium, as a local criterion.</p></td><td><strong>1. Substitution / result</strong><p>Our ẏ/y=emx/(β+y)−d; at E₁=(k,0) and y→0⁺ this becomes λ_inv=emk/β−d.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>The method first linearizes, then classifies the invasion eigenvalue as positive, negative, or zero; a zero eigenvalue requires extra nonlinear analysis.</p></td><td><strong>2. Substitution / result</strong><p>In J(E₁), this growth rate is exactly the second eigenvalue. Predators decay locally for emk&lt;dβ, grow locally for emk&gt;dβ, and require nonlinear/global analysis at equality.</p><details><summary><strong>Mathematical Details: 3.2 complete matched derivation</strong></summary>
<p><strong>Result on Slide 03:</strong> Net growth per rare predator at E₁.</p>
<p>The net per-capita growth rate of rare predators near the prey-only equilibrium E₁ = (k,0) approaches emk/β − d. Its sign determines the local invasion ability of the predator.</p>
<h6>3.2.1 Net Per-capita Growth Rate</h6>
<p>In our model, total net predator growth is feeding gain minus natural mortality. Factor out y and divide by the strictly positive predator density to define the net per-capita growth function g(x,y):</p>
<p><img src="equations/eq-030.svg" alt="Predator equation and net per-capita growth function" /></p>
<p>When y &gt; 0, dy/dt has the same sign as g(x,y).</p>
<table><tbody><tr><td>Per-capita growth</td><td>Total growth</td><td>Population change</td></tr><tr><td>g &gt; 0</td><td>dy/dt &gt; 0</td><td>Increases</td></tr><tr><td>g = 0</td><td>dy/dt = 0</td><td>Instantaneously unchanged</td></tr><tr><td>g &lt; 0</td><td>dy/dt &lt; 0</td><td>Decreases</td></tr></tbody></table>
<details>
<summary><b>Mathematical Details: Total and Per-capita Growth Rates</b></summary>
<p>Total growth is the rate of change of the whole population; per-capita growth is the average rate per unit of population density. Consider the simple system:</p>
<p><img src="equations/eq-031.svg" alt="Total growth equals 0.5y and per-capita growth equals 0.5" /></p>
<table><tbody><tr><td>Predator density y</td><td>Total growth dy/dt</td><td>Per-capita growth</td></tr><tr><td>100</td><td>50</td><td>0.5</td></tr><tr><td>10</td><td>5</td><td>0.5</td></tr><tr><td>1</td><td>0.5</td><td>0.5</td></tr><tr><td>0.01</td><td>0.005</td><td>0.5</td></tr></tbody></table>
<p><img src="figures/s32-total-percapita.svg" alt="Comparison of total and per-capita growth" /></p>
<p>Even when predator density is very low and total growth approaches zero, per-capita growth can remain substantial. The two rates have different units and are shown on separate vertical axes. Invasion analysis therefore uses per-capita growth.</p>
</details>
<h6>3.2.2 Derivation of the Invasion Growth Rate</h6>
<p>By Section 3.1, every positive initial state on the prey axis approaches E₁ = (k,0). Introduce a small predator population near this equilibrium and examine per-capita growth as x → k and y → 0⁺.</p>
<p><img src="figures/s32-invasion-neighborhood.svg" alt="Invasion analysis near the prey-only equilibrium" /></p>
<p>Substitute x = k into g(x,y). Since β &gt; 0, this function extends continuously to y = 0. Taking the limit gives:</p>
<p><img src="equations/eq-032.svg" alt="Derivation of the invasion growth rate λinv = emk/β − d" /></p>
<p>This limit defines the predator invasion growth rate λ_inv. Continuity also gives the same result for the joint limit x → k and y → 0⁺ from the interior.</p>
<details>
<summary><b>Mathematical Details: Rare-predator Limit</b></summary>
<p>Setting y = 0 makes the predator derivative zero for every parameter value, because an absent population cannot appear spontaneously. Invasion analysis concerns the growth ability of a population after a small positive density has been introduced. The original quotient is undefined at y = 0, but the cancelled expression g extends continuously to the boundary.</p>
<p><img src="equations/eq-033.svg" alt="Zero total growth at y=0 and nonzero limiting per-capita growth" /></p>
<p><img src="figures/s32-rare-limit.svg" alt="Total predator growth and its rare-density linear approximation" /></p>
<p>For a positive invasion growth rate, total growth is zero at y = 0 but its initial slope is positive. Fixing x = k is the boundary condition for the invasion calculation; x generally changes after predators are introduced into the full coupled system.</p>
</details>
<h6>3.2.3 Mathematical Classification</h6>
<p>Since β is positive, the sign of λ_inv is determined entirely by emk − dβ.</p>
<p><img src="equations/eq-034.svg" alt="Sign of the invasion growth rate and critical condition" /></p>
<table><tbody><tr><td>Condition</td><td>Invasion growth rate</td><td>Local meaning</td></tr><tr><td>emk &gt; dβ</td><td>Positive</td><td>Rare predators increase</td></tr><tr><td>emk = dβ</td><td>Zero</td><td>Critical at first order</td></tr><tr><td>emk &lt; dβ</td><td>Negative</td><td>Rare predators decline</td></tr></tbody></table>
<p><img src="figures/s32-linear-modes.svg" alt="Linearised behaviour for positive, zero and negative invasion rates" /></p>
<p>The curves are solutions of the local linearisation. A zero eigenvalue gives a constant first-order solution, not a constant solution of the original nonlinear system. The threshold compares potential feeding gain per predator, emk/β, with per-capita mortality d.</p>
<table><tbody><tr><td>Parameter (others fixed)</td><td>Effect of increasing the parameter</td></tr><tr><td>e: conversion efficiency</td><td>λ_inv increases</td></tr><tr><td>m: consumption parameter</td><td>λ_inv increases</td></tr><tr><td>k: carrying capacity</td><td>λ_inv increases</td></tr><tr><td>β: interference scale</td><td>λ_inv decreases</td></tr><tr><td>d: mortality rate</td><td>λ_inv decreases</td></tr></tbody></table>
<details>
<summary><b>Mathematical Details: Parameter Dependence</b></summary>
<p>Differentiate the invasion growth rate with respect to each parameter:</p>
<p><img src="equations/eq-035.svg" alt="Parameter derivatives of the invasion growth rate" /></p>
<p>The same threshold can be expressed in terms of different parameters.</p>
<p><img src="equations/eq-036.svg" alt="Critical consumption, carrying capacity and mortality" /></p>
<p>Neither r nor α appears directly in λ_inv because the boundary prey population is at k. They still affect prey recovery and other dynamical properties. The negative dependence on β assumes that m is fixed.</p>
</details>
<h6>3.2.4 Connection with the Jacobian</h6>
<p>From Section 3.1, the Jacobian of our model is:</p>
<p><img src="equations/eq-008.svg" alt="Full Jacobian of the original model" /></p>
<p>Substitute E₁ = (k,0). Using f(k) = 0 and the derivative f'(k) gives the upper triangular matrix:</p>
<p><img src="equations/eq-037.svg" alt="Evaluation of the Jacobian at E₁" /></p>
<p>The eigenvalues of an upper triangular matrix are its diagonal entries.</p>
<p><img src="equations/eq-038.svg" alt="The two eigenvalues and the invasion eigenvalue" /></p>
<p>The first eigenvalue describes contraction along the prey axis; the second governs the first-order growth or decay of predator density perturbations.</p>
<table><tbody><tr><td>λ_inv</td><td>Eigenvalue signs</td><td>Local property of E₁</td></tr><tr><td>&lt; 0</td><td>(−,−)</td><td>Locally asymptotically stable</td></tr><tr><td>&gt; 0</td><td>(−,+)</td><td>Saddle</td></tr><tr><td>= 0</td><td>(−,0)</td><td>Nonhyperbolic equilibrium</td></tr></tbody></table>
<details>
<summary><b>Mathematical Details: Characteristic Equation at the Prey-only Equilibrium</b></summary>
<p>Set det(J(E₁) − λI) = 0. The determinant of the upper triangular matrix is the product of its diagonal entries:</p>
<p><img src="equations/eq-039.svg" alt="Characteristic equation at E₁" /></p>
<p>This gives the two eigenvalues above. Set u = x − k and v = y. The linearised perturbation equations and analytical solution for the predator component are:</p>
<p><img src="equations/eq-040.svg" alt="Linearised perturbation equations for prey and predators" /></p>
<p>This establishes the direct mathematical connection between λ_inv and rare-predator growth. Predator perturbations can also affect the prey component u, although the first-order equation for v is decoupled.</p>
</details>
<h6>3.2.5 Numerical Illustration</h6>
<p>Fix e = 0.4, m = 2, k = 10 and β = 4 while varying d:</p>
<p><img src="equations/eq-041.svg" alt="Numerical example: λinv = 2 − d, critical mortality 2" /></p>
<p><img src="figures/s32-threshold.svg" alt="Mortality and the invasion growth rate" /></p>
<p>Compare three parameter scenarios using the local linearised solution y(t)/y₀ ≈ exp[(2 − d)t].</p>
<p><img src="figures/s32-local-trajectories.svg" alt="Rare-predator local trajectories at three mortality rates" /></p>
<table><tbody><tr><td>Mortality d</td><td>λ_inv</td><td>y(2)/y₀</td><td>y(4)/y₀</td></tr><tr><td>1.5</td><td>+0.5</td><td>2.7183</td><td>7.3891</td></tr><tr><td>2.0</td><td>0.0</td><td>1.0000</td><td>1.0000</td></tr><tr><td>2.5</td><td>-0.5</td><td>0.3679</td><td>0.1353</td></tr></tbody></table>
<p>These values come from the analytical solution of the local linearisation, not long-time integration of the nonlinear system.</p>
<h6>3.2.6 Local Invasion and Global Dynamics</h6>
<table><tbody><tr><td>Mathematical property</td><td>Scope</td></tr><tr><td>Invasion growth rate</td><td>Near the prey-only equilibrium</td></tr><tr><td>Local stability</td><td>A neighbourhood of an equilibrium</td></tr><tr><td>Extinction</td><td>Long-term disappearance and global convergence</td></tr><tr><td>Uniform permanence</td><td>Common long-term bounds for all strictly positive starts</td></tr></tbody></table>
<p>When emk = dβ, λ_inv = 0. First-order linearisation alone does not determine the nonlinear long-term behaviour. Extinction and permanence are global results that require their own mathematical proofs.</p>
<h6>Summary of Section 3.2</h6>
<p><img src="equations/eq-038.svg" alt="The invasion growth rate equals the second eigenvalue at E₁" /></p>
<p>Report correspondence: Report Group 2 v9, Theorem 3.2(i)–(ii), <a href="../references/report-v9/Report_Group2_v9.tex">original LaTeX</a>, label <code>thm:boundary-dynamics</code>. Related invasion analysis cited on Slide 03: M. Haque (2011), <em>A detailed study of the Beddington–DeAngelis predator–prey model</em>, Mathematical Biosciences 234, 1–16. <a href="https://doi.org/10.1016/j.mbs.2011.07.003">DOI</a>.</p>
</details></td></tr>
</tbody>
</table>

### 3.3 · From the local threshold to global extinction

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://doi.org/10.1006/jmaa.2000.7343">Cantrell &amp; Cosner (2001), Dynamics of Predator–Prey Models with Beddington–DeAngelis Response</a></p><p>Cantrell–Cosner (2001) studies predator extinction and global dynamics for a related functional response; a local invasion sign is not by itself a global-convergence theorem.</p></td><td><strong>1. Substitution / result</strong><p>For our x&gt;0 system, construct V=x−k−k ln(x/k)+y/e; V≥0 and vanishes only at E₁=(k,0).</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>Global Lyapunov–LaSalle workflow: differentiate along the full vector field, establish the sign, control invariant sublevel sets, then identify the largest invariant subset where the derivative is zero.</p></td><td><strong>2. Substitution / result</strong><p>Our V̇=−(r/k)(x−k)²(1+αx)+y(emk−dβ−dy)/[e(β+y)]. For emk≤dβ, only E₁ has zero derivative, so every x₀&gt;0,y₀≥0 converges to E₁.</p><details><summary><strong>Mathematical Details: 3.3 complete matched derivation</strong></summary>
<p><strong>Result on Slide 03:</strong></p>
<blockquote>Predators die out. Every population starting with prey present approaches (k,0).</blockquote>
<p>Assume all model parameters are positive. When emk ≤ dβ, every initial state with x₀ &gt; 0 and y₀ ≥ 0 has the following global long-term behaviour:</p>
<p><img src="equations/eq-042.svg" alt="Convergence to E₁ under the extinction condition" /></p>
<h6>3.3.1 Mathematical Meaning of Extinction</h6>
<p>Predator extinction means y(t) → 0, while prey recovery means x(t) → k. The result concerns convergence from all stated feasible initial conditions, not merely local stability near E₁.</p>
<p><img src="figures/s33-extinction-trajectories.svg" alt="Predator extinction and prey recovery in the nonlinear model" /></p>
<p><em>Numerical example: r = 1, k = 10, α = 0.4, m = 2, β = 4, e = 0.4, d = 2.5, initial state (14,4). Full nonlinear ODE integrated using RK4 (step size 0.01).</em></p>
<details>
<summary><b>Mathematical Details: Positivity and Extinction</b></summary>
<p>In the mortality-only model, a positive initial population remains positive at every finite time, but tends to zero as time tends to infinity:</p>
<p><img src="equations/eq-043.svg" alt="Finite-time positivity and asymptotic extinction" /></p>
<p><img src="figures/s33-positive-decay.svg" alt="Positive at finite times, tending to zero" /></p>
<p>Strict positivity and asymptotic extinction are therefore compatible.</p>
</details>
<h6>3.3.2 Construction of the Lyapunov Function</h6>
<p>Report v9 constructs the following Lyapunov function for the target equilibrium E₁ = (k,0), on the domain x &gt; 0 and y ≥ 0:</p>
<p><img src="equations/eq-044.svg" alt="Lyapunov function used in the extinction proof" /></p>
<p>The term H(x) = x − k − k ln(x/k) measures the prey deviation from carrying capacity, while y/e weights the predator density. V(k,0) = 0 and V &gt; 0 at every other feasible state.</p>
<p><img src="figures/s33-lyapunov-parts.svg" alt="Prey and predator components of the Lyapunov function" /></p>
<details>
<summary><b>Mathematical Details: Mathematical Principle of a Lyapunov Function</b></summary>
<p>A Lyapunov function is a scalar function used to study equilibrium stability. It can be viewed as a general measure of deviation, but need not represent physical energy or geometric distance. Consider a scalar linear system with a &gt; 0:</p>
<p><img src="equations/eq-045.svg" alt="Lyapunov function and derivative for a scalar system" /></p>
<p><img src="figures/s33-simple-lyapunov.svg" alt="A quadratic Lyapunov function decreasing along trajectories" /></p>
<p>V(z) = z²/2 is nonnegative and vanishes only at equilibrium; its derivative is strictly negative elsewhere. The auxiliary function decreases along solutions. In general, verify positivity, non-increase along trajectories, appropriate boundedness and the invariant structures in the zero-derivative set. These properties can establish long-term behaviour without solving the original ODE explicitly.</p>
</details>
<details>
<summary><b>Mathematical Details: Nonnegativity of the Model Lyapunov Function</b></summary>
<p>Compute the first and second derivatives of the prey deviation function H(x).</p>
<p><img src="equations/eq-046.svg" alt="Strict convexity and the minimum of H" /></p>
<p>Since H''(x)&gt;0, H is strictly convex; its unique stationary point is x=k, and H(k)=0. Equivalently, apply the logarithm inequality with z=x/k, giving H(x)=k(z−1−ln z) ≥ 0. As y/e ≥ 0, both terms vanish simultaneously only at (k,0).</p>
<p><img src="equations/eq-047.svg" alt="Logarithm inequality and positive definiteness of V" /></p>
</details>
<h6>3.3.3 Derivative along Trajectories</h6>
<p>By the multivariable chain rule, the time derivative of V is the sum of its partial derivatives multiplied by the corresponding state derivatives. Vₓ = 1 − k/x and Vᵧ = 1/e.</p>
<p><img src="equations/eq-048.svg" alt="Chain rule for the time derivative of V" /></p>
<p>Substitute the original equations and expand term by term. The shared feeding fluxes −mxy/(β+y) and +mxy/(β+y) cancel:</p>
<p><img src="equations/eq-049.svg" alt="Substitution, expansion and cancellation of the feeding terms" /></p>
<details>
<summary><b>Mathematical Details: Construction of the Lyapunov Function</b></summary>
<p>Begin with V=H(x)+cy. Its derivative is H'(x) dx/dt+c dy/dt. The shared feeding flux P=mxy/(β+y) appears as −P in the prey equation and +eP in the predator equation. Taking c=1/e cancels the −P contribution of the constant part 1 of H'(x) with +P, leaving kP/x. Choose H'(x)=1−k/x so the deviation term is minimised at k and multiplication by prey growth produces (x−k)f(x). Integrate and use H(k)=0 to obtain H.</p>
<p><img src="equations/eq-050.svg" alt="Construction from H' and the normalisation H(k)=0" /></p>
<p><img src="figures/s33-lyapunov-cancel.svg" alt="Cancellation of shared feeding flux in the Lyapunov derivative" /></p>
<p>This explains the choice of the function used in the report. A Lyapunov function is not unique.</p>
</details>
<p>Substitute f(x) into the prey-growth part and put the remaining predator terms over a common denominator:</p>
<p><img src="equations/eq-051.svg" alt="Algebraic simplification of the two parts" /></p>
<p>Combining the two parts gives the central identity in the report:</p>
<p><img src="equations/eq-052.svg" alt="Central identity for the Lyapunov derivative" /></p>
<h6>3.3.4 Strict Decrease under the Extinction Condition</h6>
<p>The extinction condition emk ≤ dβ implies emk − dβ − dy ≤ −dy. Multiplication by the nonnegative factor y/[e(β+y)] preserves the inequality.</p>
<p><img src="equations/eq-053.svg" alt="Strict negativity of the Lyapunov derivative under extinction" /></p>
<p>The first term −(r/k)(x−k)²(1+αx) is nonpositive and vanishes only at x=k. The second term −dy²/[e(β+y)] is nonpositive and vanishes only at y=0. Thus V decreases strictly along every feasible trajectory outside E₁.</p>
<p><img src="figures/s33-lyapunov-decay.svg" alt="Decrease of V along strict and critical extinction trajectories" /></p>
<p><em>V is evaluated along RK4 trajectories of the full nonlinear ODE. Initial state (14,4); remaining parameters as in 3.3.1; compare d=2.5 and d=2.</em></p>
<h6>3.3.5 Proof of Global Convergence</h6>
<p>For any initial state (x₀,y₀), set C=V(x₀,y₀). Positivity and non-increase of V keep the forward orbit inside the initial sublevel set. The multiplicative ODE preserves positive x; y=0 is invariant and positive y remains positive at finite times.</p>
<p><img src="equations/eq-054.svg" alt="Forward-invariant Lyapunov sublevel set" /></p>
<p><img src="figures/s33-sublevels.svg" alt="Nested Lyapunov sublevel sets" /></p>
<p>Since H(x) tends to positive infinity as x → 0⁺ and x → ∞, and y/e grows without bound as y increases, each sublevel set is compact and stays a positive distance from x=0. Bounded trajectories extend to all positive times.</p>
<details>
<summary><b>Mathematical Details: Compact Sublevel Sets</b></summary>
<p>The two components of V=H(x)+y/e are nonnegative. If V ≤ C, each component is at most C. Continuity and divergence of H at both ends imply the existence of finite positive constants a_C and b_C bounding every x with H(x)≤C.</p>
<p><img src="equations/eq-055.svg" alt="A bounded rectangle containing the sublevel set" /></p>
<p>Continuity of V makes the sublevel set a closed subset of this closed bounded rectangle, hence compact. The vector field is smooth in its neighbourhood, so solutions cannot blow up or reach x=0 in finite time. Non-increase of V ensures forward invariance.</p>
</details>
<p><strong>Apply LaSalle's invariance principle.</strong> On the compact forward-invariant sublevel set, V is continuously differentiable and its derivative along the vector field is nonpositive. LaSalle's principle gives convergence toward the largest invariant subset of the zero-derivative set. Strict negativity outside E₁ implies that the zero-derivative set is the singleton E₁:</p>
<p><img src="equations/eq-056.svg" alt="LaSalle's principle and global convergence" /></p>
<p>E₁ itself is invariant, so this proves global attraction. The strict minimum of V at E₁ and forward invariance of small sublevel sets also imply Lyapunov stability. Hence E₁ is globally asymptotically stable relative to the feasible domain x&gt;0 and y≥0.</p>
<details>
<summary><b>Mathematical Details: LaSalle's Invariance Principle</b></summary>
<p>If an orbit remains in a compact forward-invariant set and the derivative of V is nonpositive, V(t) is non-increasing and bounded below, so it has a limit. The omega-limit set is nonempty, compact and invariant. V is constant on it, so it lies in the largest invariant subset of V̇=0. LaSalle does not generally guarantee convergence to a single equilibrium; the zero-derivative set may contain other invariant structures. Here it contains only E₁, so the whole trajectory converges to this point.</p>
<p><img src="figures/s33-lasalle.svg" alt="Logical structure of LaSalle's invariance principle" /></p>
</details>
<h6>3.3.6 Extinction at the Critical Threshold</h6>
<p>At emk=dβ, λ_inv=0. E₁ has one negative and one zero eigenvalue and is nonhyperbolic. First-order linearisation alone cannot determine its stability. However, emk−dβ is exactly zero in the central Lyapunov identity, so the derivative upper bound in Section 3.3.4 is attained as an equality.</p>
<p><img src="equations/eq-053.svg" alt="The derivative remains strictly negative outside E₁ at criticality" /></p>
<p>The critical case satisfies all the same conditions for LaSalle's principle, so the extinction result remains valid.</p>
<p><img src="figures/s33-critical-predator.svg" alt="Predator trajectories under strict and critical extinction" /></p>
<table><tbody><tr><td>Time t</td><td>y(t), d=2.5</td><td>y(t), d=2</td></tr><tr><td>0</td><td>4.000000</td><td>4.000000</td></tr><tr><td>1</td><td>1.106687</td><td>1.648351</td></tr><tr><td>2</td><td>0.437516</td><td>0.875129</td></tr><tr><td>5</td><td>0.066579</td><td>0.333500</td></tr><tr><td>10</td><td>0.005025</td><td>0.158543</td></tr><tr><td>20</td><td>0.000034</td><td>0.076228</td></tr><tr><td>25</td><td>0.000003</td><td>0.060392</td></tr></tbody></table>
<p>Both curves are RK4 integrations of the full nonlinear system. Decay is markedly slower at the critical parameter value, while global convergence is guaranteed by the Lyapunov proof rather than a finite-time plot.</p>
<details>
<summary><b>Mathematical Details: Zero Eigenvalue and Nonlinear Terms</b></summary>
<p>Consider two scalar nonlinear equations dz/dt=−z² and dz/dt=z². Both have zero derivative at z=0, and both linearise to dz/dt=0, but their behaviour from positive initial states differs.</p>
<p><img src="equations/eq-057.svg" alt="Analytical solutions of two systems with zero linear term" /></p>
<p><img src="figures/s33-zero-eigenvalue.svg" alt="Opposite nonlinear behaviours with zero eigenvalue" /></p>
<p>The negative quadratic term drives positive states toward zero; the positive quadratic term drives them away and gives finite-time blow-up. Only the pre-blow-up interval is plotted. In the predator–prey model, −dy²/[e(β+y)] remains strictly negative when y&gt;0, so a zero invasion rate does not imply a constant predator density.</p>
</details>
<h6>3.3.7 Basin of Attraction</h6>
<p>When emk≤dβ, every feasible state with prey initially present approaches E₁. On the predator axis x=0, the mortality-only equation gives y(t)→0.</p>
<p><img src="figures/s33-extinction-basin.svg" alt="Basins under the extinction condition" /></p>
<table><tbody><tr><td>Initial state</td><td>Long-term result</td></tr><tr><td>x₀&gt;0, y₀&gt;0</td><td>(k,0)</td></tr><tr><td>x₀&gt;0, y₀=0</td><td>(k,0)</td></tr><tr><td>x₀=0, y₀&gt;0</td><td>(0,0)</td></tr><tr><td>x₀=y₀=0</td><td>(0,0)</td></tr></tbody></table>
<p>Thus the basin of E₁ is (0,∞) × [0,∞), and the basin of E₀ is {0} × [0,∞), relative to the nonnegative state space.</p>
<h6>Summary of Section 3.3</h6>
<p><img src="figures/s33-proof-summary.svg" alt="Mathematical structure of the extinction proof" /></p>
<p><img src="equations/eq-042.svg" alt="Extinction and prey recovery result" /></p>
<p>Report correspondence: Report Group 2 v9, Theorem 3.2(ii), Basin and persistence, <a href="../references/report-v9/Report_Group2_v9.tex">original LaTeX</a>, label <code>fnd:extinctionV</code> and the subsequent proof. The motivation, intermediate algebra, plots and numerical examples are supplementary mathematical explanations.</p>
</details></td></tr>
</tbody>
</table>

### 3.4 · From boundedness to uniform permanence

<table>
<thead><tr><th width="50%">Literature — mathematical analysis workflow</th><th width="50%">Our model — matched calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. Method / theorem</strong><p><a href="https://doi.org/10.1006/jmaa.2000.7343">Cantrell &amp; Cosner (2001), Dynamics of Predator–Prey Models with Beddington–DeAngelis Response</a></p><p>Cantrell–Cosner (2001) studies uniform persistence for related systems: establish eventual boundedness and exclude the extinction boundary as a long-term outcome for positive trajectories.</p></td><td><strong>1. Substitution / result</strong><p>Our weighted total W=ex+y cancels the predation transfer and satisfies Ẇ=ex f(x)−dy≤C−δW, giving a uniform eventual bound.</p></td></tr>
<tr><td><strong>2. Method / theorem</strong><p>Uniform persistence is stronger than individual nonextinction: the same εₓ,εᵧ&gt;0 must work for every strictly positive start, using boundary repulsion and recovery-time estimates.</p></td><td><strong>2. Substitution / result</strong><p>For emk&gt;dβ, we bound prey away from zero, control maximum predator losses during prey recovery, and derive liminf x≥εₓ and liminf y≥εᵧ. The expanded right cell retains the explicit constants.</p><details><summary><strong>Mathematical Details: 3.4 complete matched derivation</strong></summary>
<p><strong>Result on Slide 03:</strong></p>
<blockquote>From every strictly positive start, both species eventually stay above positive bounds shared by all such starts.</blockquote>
<p>When emk &gt; dβ, every strictly positive initial state eventually satisfies positive lower and finite upper bounds that are independent of the initial state. The entry time T may depend on the initial state.</p>
<p><img src="equations/eq-058.svg" alt="Uniform permanence and its quantifiers" /></p>
<p>All bounds are fixed once the model parameters are specified; a sufficiently large time is then chosen for each strictly positive initial state. This property is called uniform permanence.</p>
<h6>3.4.1 Mathematical Meaning of Permanence</h6>
<p>Permanence means that both populations remain positive at finite times and eventually stay away from the extinction boundary and infinity.</p>
<p><img src="figures/s34-permanent-region.svg" alt="Geometric illustration of a common long-term bounded region" /></p>
<p><em>This is a geometric illustration of the definition, not a phase portrait for arbitrary parameters or a proof that the rectangle itself is forward invariant.</em></p>
<table><tbody><tr><td>Property</td><td>Mathematical requirement</td></tr><tr><td>Positivity</td><td>Strictly positive at finite times</td></tr><tr><td>Ultimate boundedness</td><td>Eventually bounded above</td></tr><tr><td>Uniform permanence</td><td>Common positive lower and finite upper bounds for all strictly positive starts</td></tr></tbody></table>
<details>
<summary><b>Mathematical Details: Positivity, Boundedness and Permanence</b></summary>
<p>Compare z₁(t)=exp(t), z₂(t)=exp(−t) and z₃(t)=2+sin(t). All three functions are positive, but their long-term bounds differ.</p>
<p><img src="figures/s34-basic-properties.svg" alt="Exponential growth, exponential decay and bounded oscillations" /></p>
<table><tbody><tr><td>Function</td><td>Positive</td><td>Bounded</td><td>Eventually away from zero</td></tr><tr><td>exp(t)</td><td>Yes</td><td>No</td><td>Yes</td></tr><tr><td>exp(−t)</td><td>Yes</td><td>Yes</td><td>No</td></tr><tr><td>2+sin(t)</td><td>Yes</td><td>Yes</td><td>Yes</td></tr></tbody></table>
<p>The third function oscillates indefinitely but always satisfies 1≤z₃(t)≤3. Permanence does not require convergence to a single equilibrium. Uniform permanence of an entire dynamical system additionally requires bounds that apply to all strictly positive initial states.</p>
</details>
<h6>3.4.2 Invasion Condition and Critical Prey Density</h6>
<p>Following Report v9, define the critical consumption parameter m_c and the critical prey density s. The following three invasion conditions are equivalent:</p>
<p><img src="equations/eq-059.svg" alt="s, m_c and the three equivalent invasion conditions" /></p>
<p>The density s is the prey density at which the per-capita growth rate of a rare predator is zero. At a finite positive predator density, the prey density required for zero growth is higher.</p>
<p><img src="figures/s34-prey-invasion-threshold.svg" alt="Rare-predator per-capita growth versus prey density" /></p>
<p>Under s&lt;k, choose the auxiliary prey densities a=s/2 and b=(s+k)/2 for the prey-low and predator-low interval estimates, respectively:</p>
<p><img src="equations/eq-060.svg" alt="Relation between the auxiliary thresholds a, s, b and k" /></p>
<p><img src="figures/s34-auxiliary-thresholds.svg" alt="Auxiliary prey thresholds used in the proof" /></p>
<table><tbody><tr><td>Threshold</td><td>Role in the proof</td></tr><tr><td>a=s/2</td><td>Below this prey density, predators decline at a per-capita rate of at least d/2</td></tr><tr><td>b=(s+k)/2</td><td>Once prey reach this density, sufficiently rare predators have positive per-capita growth</td></tr></tbody></table>
<p>The values a and b are auxiliary constants in the proof, not new equilibria or bifurcation points.</p>
<h6>3.4.3 Positivity and Uniform Upper Bounds</h6>
<p><strong>Step 1 — Positivity.</strong> The original right-hand sides contain factors x and y, respectively. For strictly positive initial states, integration of the logarithmic derivatives on the maximal existence interval yields:</p>
<p><img src="equations/eq-061.svg" alt="Exponential integral representations of positive solutions" /></p>
<p>The exponential factors are strictly positive, so x(t), y(t)&gt;0 at every finite time for which the solution exists. The vector field is smooth near the nonnegative quadrant; uniqueness makes both axes invariant.</p>
<p><strong>Step 2 — Weighted population total.</strong> The report defines W=ex+y. On differentiation, the feeding terms −eP and +eP cancel, leaving a simple scalar rate of change.</p>
<p><img src="figures/s34-weighted-flux.svg" alt="Cancellation of feeding flux in the weighted total" /></p>
<p><img src="equations/eq-062.svg" alt="Construction of W, cancellation and differential inequality" /></p>
<p><strong>Step 3 — Differential inequality.</strong> Adding dW gives ex[f(x)+d] on the right. Since f is a quadratic with negative leading coefficient, eu[f(u)+d] is a cubic with negative leading coefficient and has a finite maximum C_W on the nonnegative half-line. Thus Ẇ+dW≤C_W. Applying the integrating factor exp(dt) yields:</p>
<p><img src="equations/eq-063.svg" alt="Explicit comparison upper bound for the weighted total" /></p>
<details>
<summary><b>Mathematical Details: Differential Inequality and Integrating Factor</b></summary>
<p>Multiply Ẇ+dW≤C_W by the positive factor exp(dt), preserving the inequality. By the product rule, the left-hand side is d[exp(dt)W(t)]/dt. Integrating from 0 to t gives exp(dt)W(t)−W(0)≤(C_W/d)(exp(dt)−1). Divide by exp(dt) to obtain the comparison bound.</p>
<p>Equivalently, compare with the scalar linear ODE U̇=C_W−dU, U(0)=W(0). The weighted total W(t) never exceeds U(t).</p>
</details>
<p><strong>Step 4 — Uniform ultimate upper bounds.</strong> As exp(−dt)→0, the upper limit of W is at most C_W/d. Fix any M_W&gt;C_W/d. Every trajectory eventually satisfies W(t)≤M_W. Since ex≤W and y≤W, both populations have common ultimate upper bounds:</p>
<p><img src="equations/eq-064.svg" alt="Ultimate bound for W and bounds Mₓ, Mᵧ" /></p>
<p><img src="figures/s34-weighted-bound.svg" alt="Comparison upper bounds for different initial totals" /></p>
<p>The finite-time bound excludes finite-time blow-up. Together with invariance of the quadrant and smoothness of the vector field, it allows continuation to all t≥0. This establishes positivity, global existence and uniform ultimate boundedness; strictly positive lower bounds remain to be proved.</p>
<h6>3.4.4 Uniform Positive Lower Bound for Prey</h6>
<p><strong>Step 1 — Predator decline at low prey density.</strong> Fix a=s/2. When 0&lt;x≤a, use β+y≥β and s=dβ/(em) to show that the net per-capita predator growth rate is at most −d/2.</p>
<p><img src="equations/eq-065.svg" alt="Exponential upper bound for predators on a low-prey interval" /></p>
<p>Let t₀ be the start of this low-prey interval, after the common ultimate bounds have become valid, so y(t₀)≤M_y. The estimate holds throughout the interval as long as x≤a.</p>
<p><strong>Step 2 — A uniform bound on cumulative prey loss.</strong> Per-capita prey loss satisfies my/(β+y)≤my/β. Substitute the exponential upper bound for y and integrate:</p>
<p><img src="equations/eq-066.svg" alt="Cumulative per-capita prey loss is at most Cₓ" /></p>
<p><img src="figures/s34-cumulative-loss.svg" alt="Finite area under the exponential loss bound" /></p>
<p>C_x=2mM_y/(βd) is independent of the initial state. Even a long low-prey interval cannot accumulate more than this bound in per-capita prey loss.</p>
<p><strong>Step 3 — Prey must leave the low-density region.</strong> Since a&lt;k, f is continuous and strictly positive on [0,a]. Let q_a be its positive minimum. Integrate the inequality for per-capita prey growth:</p>
<p><img src="equations/eq-067.svg" alt="Logarithmic prey-growth inequality and exponential lower bound" /></p>
<p>If x(t) never exceeds a, the lower bound grows without limit as t→∞ because x(t₀)&gt;0 and q_a&gt;0. This contradicts x≤a. Thus every positive prey population eventually leaves the low-density region in finite time. If x&lt;a at the start of the ultimately bounded stage, the first exit time may depend on the initial state.</p>
<p><strong>Step 4 — A common lower bound on all later low-prey intervals.</strong> For each later interval with x&lt;a, continuity gives x(t₀)=a at entry. Step 3 implies x(t)≥a exp[q_a(t−t₀)−C_x]≥a exp(−C_x). Define:</p>
<p><img src="equations/eq-068.svg" alt="Explicit uniform positive prey lower bound εₓ" /></p>
<p>Outside these intervals, x≥a≥ε_x. Thus, after the first low-density interval has ended, x(t)≥ε_x at every future time.</p>
<p><img src="figures/s34-prey-excursions.svg" alt="Later low-prey excursions and a common positive lower bound" /></p>
<details>
<summary><b>Mathematical Details: Excursion Argument</b></summary>
<p>An excursion argument partitions a trajectory into intervals of entry and exit from a low-density set. For one completed low-prey excursion, let t₀ be the entry time and t₁ the exit time. Then x(t₀)=a, x(t)&lt;a for t₀&lt;t&lt;t₁, and x(t₁)=a. An interval with no exit is excluded by the preceding contradiction.</p>
<p><img src="figures/s34-single-excursion.svg" alt="Entry and exit of a single low-prey excursion" /></p>
<p>Each sufficiently late entry has the same prey density a and the same predator upper bound M_y. The same cumulative-loss constant C_x therefore applies. Initial recovery times may differ, but all later intervals share the positive lower bound.</p>
</details>
<h6>3.4.5 Uniform Positive Lower Bound for Predators</h6>
<p>The long-term prey lower bound x(t)≥ε_x has been established. To bound predators below, show that a low predator density allows prey to recover within a common bounded time, restoring positive predator growth.</p>
<p><strong>Step 1 — Choose a low-predator threshold.</strong> Let b=(s+k)/2, so s&lt;b&lt;k. Since f is continuous and strictly positive on [0,b], define the positive minimum q_b. Choose η&gt;0 small enough that predation pressure is at most q_b/2 and that rare predators have positive growth when prey reach b. One explicit choice is:</p>
<p><img src="equations/eq-069.svg" alt="Explicit choice of q_b and η and the two inequalities" /></p>
<p>This η is positive because q_b&gt;0 and emb/d&gt;β (since b&gt;s). The first part of the minimum gives mη/(β+η)≤mη/β≤q_b/2; the second gives β+η&lt;emb/d, so the second growth rate is strictly positive.</p>
<p><strong>Step 2 — A uniform estimate of prey recovery time.</strong> While y≤η and prey have not reached b, the net per-capita prey growth rate is at least γ=q_b/2&gt;0. After the uniform prey lower bound has become valid, the initial prey density on the interval satisfies x(t₀)≥ε_x. Integrating gives:</p>
<p><img src="equations/eq-070.svg" alt="Exponential prey recovery bound and time bound T_b" /></p>
<p><img src="figures/s34-prey-recovery.svg" alt="Comparison lower bound and upper recovery time to b" /></p>
<p>If predators leave the low-density region before T_b, the excursion has already ended. Otherwise prey reach b within T_b (or require no recovery if x≥b initially). At x=b and y≤η, ẋ≥γb&gt;0, so prey cannot cross below b again while y≤η.</p>
<p><strong>Step 3 — Predator recovery after prey have recovered.</strong> When x≥b and 0&lt;y≤η, the per-capita predator growth rate has a positive lower bound ρ:</p>
<p><img src="equations/eq-071.svg" alt="Positive per-capita predator growth during recovery" /></p>
<p>Let t_r be the time prey reach b (or t_r=t₀ if already there). While predators remain in the low-density interval, y(t) grows at least as exp[ρ(t−t_r)]. Since y(t_r)&gt;0, predators cannot remain below η indefinitely and reach η in finite time.</p>
<p><img src="figures/s34-recovery-mechanism.svg" alt="Recovery mechanism at low predator density" /></p>
<p><strong>Step 4 — Bound the maximum loss before recovery.</strong> At any nonnegative state, the net per-capita predator growth rate is at least −d. Starting from the entry y(t₀)=η of a later low-predator excursion, predator density cannot fall below η exp(−dT_b) during the prey recovery time of at most T_b. If the interval ends sooner, the same bound holds; if prey reach b, predators then increase until the excursion ends.</p>
<p><img src="equations/eq-072.svg" alt="Explicit uniform positive predator lower bound εᵧ" /></p>
<p><img src="figures/s34-predator-excursion.svg" alt="Uniform lower bound during a low-predator excursion" /></p>
<p>If y&lt;η at the start of this argument, the first recovery time can depend on the initial state, but Steps 2–3 show that the interval must end. Every later low-density excursion has entry density η and recovery time at most T_b. The same ε_y applies throughout; outside these intervals y≥η≥ε_y. Hence every strictly positive initial state eventually satisfies y(t)≥ε_y&gt;0.</p>
<details>
<summary><b>Mathematical Details: Bounded Recovery Time and Positive Lower Bound</b></summary>
<p>Consider a population starting at density η. Its maximum decay rate is d during the first stage, which lasts at most T; thereafter it grows. Even with the worst-case mortality-only estimate, the first stage satisfies:</p>
<p><img src="equations/eq-073.svg" alt="Worst-case decay lower bound over a finite interval" /></p>
<p><img src="figures/s34-recovery-parameter.svg" alt="Conservative lower bounds for different recovery times and decay rates" /></p>
<table><tbody><tr><td>η</td><td>d</td><td>T</td><td>η exp(−dT)</td></tr><tr><td>1</td><td>0.2</td><td>2</td><td>0.670320</td></tr><tr><td>1</td><td>0.5</td><td>4</td><td>0.135335</td></tr><tr><td>1</td><td>0.5</td><td>8</td><td>0.018316</td></tr><tr><td>1</td><td>1</td><td>8</td><td>0.000335</td></tr></tbody></table>
<p>The key is that d and T are finite constants independent of the initial state, making the lower bound strictly positive. In the model, T_b follows from the uniform prey lower bound and growth rate, not from observing a single simulated trajectory.</p>
</details>
<h6>3.4.6 Proof of Uniform Permanence</h6>
<p>Section 3.4.3 gives M_x=M_W/e and M_y=M_W; Section 3.4.4 gives ε_x=a exp(−C_x)&gt;0; Section 3.4.5 gives ε_y=η exp(−dT_b)&gt;0. All four bounds depend only on parameters and fixed auxiliary constants, not on the initial state. Choose a sufficiently late time T(x₀,y₀) so that every estimate holds simultaneously:</p>
<p><img src="equations/eq-058.svg" alt="Common long-term bounds for every strictly positive initial state" /></p>
<p>The corresponding lower- and upper-limit formulation is:</p>
<p><img src="equations/eq-074.svg" alt="Limit inferior and limit superior conditions for uniform permanence" /></p>
<p>Thus emk&gt;dβ is sufficient for uniform permanence of this model. By Section 3.3, predators converge to zero when emk≤dβ, so the condition is also necessary. This completes the proof.</p>
<details>
<summary><b>Mathematical Details: Limit Superior and Limit Inferior</b></summary>
<p>An ordinary limit may not exist for an indefinitely oscillating function. Consider z(t)=3+sin(t). On every sufficiently late tail interval, the supremum is 4 and the infimum is 2. The limit superior and limit inferior are therefore:</p>
<p><img src="equations/eq-075.svg" alt="Definitions of limsup and liminf and an oscillatory example" /></p>
<p><img src="figures/s34-limsup-liminf.svg" alt="Limit superior and limit inferior of bounded oscillations" /></p>
<p>Permanence allows indefinite oscillation. Common positive lower limits and finite upper limits for both populations imply uniform permanence, with slightly relaxed bounds if necessary to obtain eventual interval inequalities.</p>
</details>
<h6>3.4.7 Numerical Illustration</h6>
<p>Fix r=1, k=10, α=0.4, m=2, β=4, e=0.4 and d=1.5.</p>
<p><img src="equations/eq-076.svg" alt="The numerical example satisfies the invasion condition" /></p>
<p>Take three strictly positive initial states A=(1,0.2), B=(14,4), C=(3,8), and integrate the full nonlinear ODE using RK4 (step size 0.01).</p>
<p><img src="figures/s34-prey-trajectories.svg" alt="Prey trajectories for three initial states" /></p>
<p><img src="figures/s34-predator-trajectories.svg" alt="Predator trajectories for three initial states" /></p>
<p>Initial state A illustrates predator decline at low prey density, followed by predator recovery after prey increase.</p>
<table><tbody><tr><td>Time t</td><td>Prey x(t)</td><td>Predator y(t)</td></tr><tr><td>0</td><td>1.0000</td><td>0.2000</td></tr><tr><td>1</td><td>3.9208</td><td>0.0668</td></tr><tr><td>2</td><td>9.6336</td><td>0.0628</td></tr><tr><td>5</td><td>9.8056</td><td>0.2166</td></tr><tr><td>10</td><td>9.4049</td><td>0.6785</td></tr><tr><td>20</td><td>9.2123</td><td>0.9057</td></tr><tr><td>40</td><td>9.2079</td><td>0.9109</td></tr></tbody></table>
<p>These finite-time trajectories illustrate the recovery mechanism; they do not prove uniform permanence. The preceding inequalities establish the global conclusion.</p>
<p><strong>Calculation of theoretical bounds.</strong> Substitution gives s=7.5, a=3.75 and b=8.75. For C_W, differentiate the cubic and take its positive critical point, which is the unique maximum on the nonnegative half-line.</p>
<p><img src="equations/eq-077.svg" alt="Calculation of the maximum C_W" /></p>
<p>Fix M_W=C_W/d+1. Since f is concave on [0,b], its minimum is at an endpoint, q_b=min{f(0),f(b)}. The formulas in Sections 3.4.3–3.4.5 then give:</p>
<table><tbody><tr><td>Mathematical constant</td><td>Value</td></tr><tr><td>M_W</td><td>6.006851</td></tr><tr><td>M_x</td><td>15.017127</td></tr><tr><td>M_y</td><td>6.006851</td></tr><tr><td>C_x</td><td>4.004567</td></tr><tr><td>ε_x</td><td>0.06837067</td></tr><tr><td>q_b</td><td>0.562500</td></tr><tr><td>γ</td><td>0.281250</td></tr><tr><td>η</td><td>0.333333</td></tr><tr><td>ρ</td><td>0.115385</td></tr><tr><td>T_b</td><td>17.251076</td></tr><tr><td>ε_y</td><td>1.926673e-12</td></tr></tbody></table>
<details>
<summary><b>Mathematical Details: Conservativeness of Theoretical Bounds</b></summary>
<p>The explicit bounds use several worst-case estimates: y≤M_y, my/(β+y)≤my/β, and ẏ/y≥−d. Each estimate sacrifices precision to obtain a statement valid for all strictly positive initial states. For example, the calculation of ε_y assumes no feeding gain during the entire maximum prey recovery time.</p>
<p>Thus ε_y≈1.93×10⁻¹² does not mean that actual trajectories reach this value. It is a strictly positive guaranteed bound, not an optimal lower bound or a prediction of the actual minimum population density.</p>
</details>
<h6>3.4.8 Boundary Dynamics under Permanence</h6>
<p>Uniform permanence applies only to strictly positive initial states. Both coordinate axes are invariant, so an initially absent population does not appear spontaneously. When emk&gt;dβ, the long-term behaviour in the nonnegative state space is as follows:</p>
<p><img src="figures/s34-boundary-behaviour.svg" alt="Boundary and interior states under permanence" /></p>
<table><tbody><tr><td>Initial state</td><td>Long-term behaviour</td></tr><tr><td>x₀&gt;0, y₀&gt;0</td><td>Both populations satisfy common positive long-term lower bounds</td></tr><tr><td>x₀&gt;0, y₀=0</td><td>Converges to E₁=(k,0)</td></tr><tr><td>x₀=0, y₀&gt;0</td><td>Converges to E₀=(0,0)</td></tr><tr><td>x₀=y₀=0</td><td>Remains at the origin</td></tr></tbody></table>
<p>Interior trajectories have common positive lower bounds and cannot converge to E₁. Combining this with the extinction result in Section 3.3 gives the basin of E₁ (the set of initial states converging to E₁) in both parameter regimes:</p>
<p><img src="equations/eq-078.svg" alt="Basin of E₁ in the two invasion regimes" /></p>
<h6>Summary of Section 3.4</h6>
<p><img src="figures/s34-proof-summary.svg" alt="Complete proof structure for uniform permanence" /></p>
<p>For this model with positive parameters, uniform permanence from every strictly positive initial state holds if and only if:</p>
<p><img src="equations/eq-079.svg" alt="Necessary and sufficient threshold for uniform permanence" /></p>
<p>Report correspondence: Report Group 2 v9, Theorem 3.2(ii), Basin and persistence, the proof of <code>thm:boundary-dynamics</code> in the <a href="../references/report-v9/Report_Group2_v9.tex">original LaTeX</a>. The explicit constants, intermediate excursion estimates and numerical examples expand the proof route used in the report.</p>
<h5>Report and reproducible sources</h5>
<p>The boundary result and both global proofs correspond to Proposition 3.1 and Theorem 3.2(i)–(ii) in <a href="../references/report-v9/Report_Group2_v9.pdf">Group 2, *Report_Group2_v9*</a>.</p>
</details></td></tr>
</tbody>
</table>


---

[Previous：Slide 02](../Detailed%20Explanation%20for%20Slide%2002/README_EN.md) · [Next：Slide 04](../Detailed%20Explanation%20for%20Slide%2004/README_EN.md)

**Equation source:** [complete LaTeX](equations/source.json) · [SVG renderer](../scripts/render_equations.mjs). The vector formulas remain readable inside expanded notes.

**Report source:** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [Source materials and reproduction](../references/README.md)
