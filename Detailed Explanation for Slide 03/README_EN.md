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

Each step pairs the work we reviewed with its application to our equations. The calculation beneath that step includes the intermediate reasoning and all assumptions. General references provide methods; the model-specific conclusions are established by the calculations and the linked group report.

### 3.1 · Boundary equilibria and axial dynamics

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [M. Haque (2011), *A detailed study of the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2011.07.003)<br><br>Sections 3.1.1 and 3.2.1 first locate boundary equilibria and then evaluate the Jacobian: a workflow for related population models. | Set x=0 or y=0 to obtain E₀=(0,0) and E₁=(k,0). At E₀ the eigenvalues are r and −d; on y=0, the growth-rate signs give x(t)→k. |

<details>
<summary><strong>Mathematical Details: 3.1 Boundary Equilibria</strong></summary>

> E₀ = (0,0) is a saddle. In the absence of predators, a positive prey population approaches E₁ = (k,0).

#### 3.1.1 Derivation of the Boundary Equilibria

For our model,

![Original predator–prey equations and f(x)](equations/eq-001.svg)

All parameters are positive. At an equilibrium, the derivatives of both state variables must vanish simultaneously:

![dx/dt = dy/dt = 0](equations/eq-002.svg)

**Case 1: the prey axis (y = 0).** The predator equation is automatically zero, while the prey equation reduces to weak Allee growth. Setting its growth rate to zero gives:

![Setting y = 0 yields x = 0, k, or −1/α](equations/eq-003.svg)

The negative root −1/α is inadmissible because population densities must be nonnegative.

**Case 2: the predator axis (x = 0).** There is no gain from feeding. Since d > 0, the predator equation vanishes only at y = 0.

![Setting x = 0 gives dy/dt = −dy = 0, hence y = 0](equations/eq-004.svg)

Therefore, there are exactly two boundary equilibria in the nonnegative state space:

![E₀ = (0,0), E₁ = (k,0)](equations/eq-005.svg)

![Boundary versus interior equilibria](figures/boundary-equilibria.svg)

*E₀ represents the absence of both populations. E₁ is the prey-only equilibrium. The interior point E* illustrates the location of a coexistence equilibrium, if one exists.*

<details>
<summary><b>Mathematical Details: Definition of an Equilibrium Point</b></summary>

For a two-dimensional autonomous ODE, each state (x,y) has a velocity vector (F(x,y),G(x,y)). An equilibrium is a state at which this vector is zero:

![General autonomous system and equilibrium condition](equations/eq-006.svg)

![Velocity vectors at ordinary states and equilibria](figures/equilibrium-vector.svg)

Both derivatives must vanish simultaneously. If only the prey derivative is zero while the predator population continues to change, the system is not at equilibrium.

For an autonomous system with unique solutions, a solution starting at an equilibrium remains there. An equilibrium need not be stable. Stability asks whether sufficiently small perturbations remain nearby; asymptotic stability also requires convergence back to the equilibrium.

</details>
<details>
<summary><b>Mathematical Details: Boundary and Coexistence Equilibria</b></summary>

Population densities are nonnegative, so the state space of this model is

![Nonnegative quadrant Ω](equations/eq-007.svg)

| Type | Mathematical condition | Ecological meaning |
| --- | --- | --- |
| Boundary equilibrium | x = 0 or y = 0 | At least one population is absent |
| Coexistence equilibrium | x > 0 and y > 0 | Both populations are present |

Boundary equilibria lie on the boundary of the state space; strictly positive coexistence equilibria lie in its interior. Solving the equations on the axes does not determine the existence or number of interior equilibria.

</details>

#### 3.1.2 Saddle Property of the Origin E₀

**Result on Slide 03: E₀ = (0,0) is a saddle.**

For our model, the Jacobian matrix is

![Full Jacobian of the original model](equations/eq-008.svg)

<details>
<summary><b>Mathematical Details: Complete Derivation of the Jacobian</b></summary>

Define the right-hand sides F and G. The Jacobian consists of their first partial derivatives:

![F, G and the definition of J](equations/eq-009.svg)

**1. Partial derivative of F with respect to x.** Hold y fixed and apply the product rule. The predation term is linear in x, with coefficient my/(β+y).

![Product rule and Fₓ](equations/eq-010.svg)

**2. Partial derivative of F with respect to y.** Prey growth is independent of y. Apply the quotient rule to y/(β+y), then multiply by −mx.

![Quotient rule and Fᵧ](equations/eq-011.svg)

**3. Partial derivative of G with respect to x.** Hold y fixed. Feeding gain is linear in x and mortality is independent of x, giving Gₓ directly.

**4. Partial derivative of G with respect to y.** Use the same quotient rule, multiply the result by emx, and subtract the derivative d of the mortality term.

![Gₓ and Gᵧ](equations/eq-012.svg)

Placing these four partial derivatives in the corresponding matrix positions gives the Jacobian above.

</details>

**Step 1 — Evaluate the Jacobian at the origin**

Substitute the boundary equilibrium E₀ = (0,0) from Slide 03 into the Jacobian. From the prey growth function in Slide 02, f(0) = r.

![Four Jacobian entries evaluated at the origin](equations/eq-013.svg)

Therefore,

![J(E₀) = diag(r,−d)](equations/eq-014.svg)

**Step 2 — Compute the eigenvalues**

Solve the characteristic equation det(J(E₀) − λI) = 0:

![Characteristic equation of J(E₀)](equations/eq-015.svg)

Since r and d are positive, we obtain two real eigenvalues of opposite signs and their corresponding eigenvectors:

![λ₁ = r > 0, λ₂ = −d < 0 and corresponding eigenvectors](equations/eq-016.svg)

**Step 3 — Classify the equilibrium**

Both eigenvalues are nonzero and have opposite signs. Hence E₀ is a hyperbolic equilibrium, and the linearisation theorem for hyperbolic equilibria implies that it is a saddle point.

![Local saddle structure near the origin](figures/saddle-quadrant.svg)

*Phase portrait of the linearised system in the nonnegative quadrant with r = d = 1. Orange indicates the unstable direction, and blue the stable direction. The curves are trajectories of this illustrative linear system.*

| Perturbation direction | Mathematical behaviour | Ecological meaning |
| --- | --- | --- |
| Prey direction | Exponential growth direction | Rare prey can grow in the absence of predators |
| Predator direction | Exponential decay direction | Predators decline when prey are absent |

**Conclusion: E₀ = (0,0) is a saddle point and is unstable.**

<details>
<summary><b>Mathematical Details: Mathematical Properties of a Saddle Point</b></summary>

Consider a simple two-dimensional linear system. One variable grows exponentially and the other decays exponentially:

![Linear saddle system and its analytical solutions](equations/eq-017.svg)

![Full-plane phase portrait of a linear saddle](figures/saddle-full-plane.svg)

*For this linear example, uv is constant along trajectories. The full plane illustrates the mathematical geometry; the ecological model is restricted to the nonnegative quadrant.*

Set u₀ = v₀ = 0.1:

| Time t | u(t) | v(t) |
| ---: | ---: | ---: |
| 0 | 0.1000 | 0.1000 |
| 1 | 0.2718 | 0.0368 |
| 2 | 0.7389 | 0.0135 |
| 3 | 2.0086 | 0.0050 |

Perturbations along the v-axis decay, while those along the u-axis grow. Even though the v component tends to zero, a trajectory with nonzero initial u eventually moves away from the origin in this linear system. A saddle has both stable and unstable directions and is unstable as an equilibrium.

</details>
<details>
<summary><b>Mathematical Details: Linearisation and the Jacobian</b></summary>

For a general nonlinear autonomous system, introduce small perturbations u and v around an equilibrium E* = (x*,y*). Since both right-hand sides vanish at E*, a first-order Taylor expansion gives

![First-order Taylor expansion around an equilibrium](equations/eq-018.svg)

All partial derivatives are evaluated at E*. For a twice continuously differentiable system, the remainders are of second order in the perturbation. In matrix form,

![Perturbation equation in Jacobian matrix form](equations/eq-019.svg)

![Meaning of the four Jacobian entries](figures/jacobian-meaning.svg)

The rows identify the affected growth rates, while the columns identify the perturbed state variables. For instance, Fᵧ describes the local effect of a small change in predator density on the prey growth rate.

Linearisation therefore approximates the nonlinear motion near an equilibrium by a linear system. If the equilibrium is hyperbolic, meaning that every eigenvalue has nonzero real part, linearisation determines its local dynamical type. The origin in our model satisfies this condition, with eigenvalues r > 0 and −d < 0.

</details>
<details>
<summary><b>Mathematical Details: Eigenvalues and Local Stability</b></summary>

For a linear system, let z be the perturbation vector, v an eigenvector of J, and λ its associated eigenvalue. The solution along this eigenvector has an exponential form:

![Linear system, eigenvector condition and eigenmode solution](equations/eq-020.svg)

Differentiate this expression and apply the eigenvector relation to verify that it solves the linear ODE:

![Verification of the eigenmode solution](equations/eq-021.svg)

![Effect of real eigenvalues on perturbations](figures/eigenvalue-growth.svg)

*An initial perturbation of amplitude 1 under three different real eigenvalues.*

| Real eigenvalue | Perturbation along the eigenvector |
| --- | --- |
| λ > 0 | Exponential growth |
| λ < 0 | Exponential decay |
| λ = 0 | Constant along this direction in the linear system |

For complex eigenvalues, the real part determines the exponential envelope. Eigenvalues with zero real part do not generally allow the stability of the nonlinear system to be decided by linearisation alone. For the origin of our model, two real eigenvalues of opposite signs already establish the saddle property.

</details>

#### 3.1.3 Convergence of the Prey-only State

**Result on Slide 03: in the absence of predators, every positive initial prey population approaches E₁ = (k,0).**

Set y = 0. The predator derivative vanishes, and the prey axis is invariant. On this axis, the original system reduces to

![One-dimensional prey-only ODE](equations/eq-022.svg)

For x > 0, both rx and 1 + αx are positive. The sign of h(x) is therefore determined by the resource-limitation factor 1 − x/k:

![Sign classification of the prey growth rate](equations/eq-023.svg)

![Phase line of the prey-only equation](figures/prey-phase-line.svg)

Below carrying capacity, prey density increases monotonically; above it, prey density decreases monotonically. Combining uniqueness of solutions with monotone convergence gives

![Every solution with x(0)>0 and y(0)=0 tends to (k,0)](equations/eq-024.svg)

![Prey trajectories from different positive initial densities](figures/prey-trajectories.svg)

*Numerical example: r = 1, k = 10, α = 0.4, and y₀ = 0, with initial prey densities 1, 6 and 14. The curves are integrated using fourth-order Runge–Kutta (RK4, step size 0.01).*

<details>
<summary><b>Mathematical Details: Phase Line Analysis</b></summary>

For a scalar autonomous ODE dx/dt = h(x), the sign of h(x) at each state gives its instantaneous direction of motion.

| Sign of the derivative | Direction on the phase line |
| --- | --- |
| h(x) > 0 | Right, increasing state |
| h(x) < 0 | Left, decreasing state |
| h(x) = 0 | Equilibrium |

Phase line analysis does not require an analytical solution. For our model, h(x) is positive on (0,k) and negative on (k,∞), so arrows on both sides point toward k. The origin repels trajectories along the positive prey axis. This phase line describes the dynamics restricted to the prey axis.

</details>
<details>
<summary><b>Mathematical Details: Rigorous Convergence Proof</b></summary>

**Case 1: initial density below carrying capacity.** Suppose 0 < x₀ < k. Then h(x) > 0. By uniqueness of solutions, the trajectory cannot cross the equilibrium k. It is therefore monotonically increasing and bounded above by k. The right-hand side is smooth and the trajectory is bounded, so the solution extends to all positive times. Monotone convergence gives a limit L:

![Monotonicity, boundedness and existence of a limit below k](equations/eq-025.svg)

Suppose L < k. Since L ≥ x₀ > 0, we have h(L) > 0:

![If L < k, then h(L)>0](equations/eq-026.svg)

By continuity of h, there are a constant c > 0 and a time T such that the derivative is at least c for t ≥ T. Integrating gives

![A strictly positive lower bound on the derivative contradicts boundedness](equations/eq-027.svg)

This contradicts x(t) ≤ k. Thus L = k.

**Case 2: initial density above carrying capacity.** Suppose x₀ > k. Then h(x) < 0. By uniqueness, the trajectory cannot cross k. It decreases monotonically and is bounded below by k. The bounded trajectory extends to all positive times and converges to some L ≥ k:

![Monotonicity, boundedness and existence of a limit above k](equations/eq-028.svg)

If L > k, then h(L) < 0. By continuity, there are c > 0 and T such that h(x(t)) ≤ −c for t ≥ T. Integrating gives

![A strictly negative upper bound on the derivative contradicts the lower bound](equations/eq-029.svg)

This contradicts x(t) ≥ k. Therefore L = k.

**Case 3: initial density at carrying capacity.** If x₀ = k, then h(k) = 0 and uniqueness gives x(t) = k for all time.

In all three cases, x(t) tends to k for every x₀ > 0. The prey axis is invariant, so y(t) remains zero.

![Convergence to (k,0)](equations/eq-024.svg)

This completes the proof.

</details>

#### 3.1.4 Boundary Stability and Full-system Stability

For every positive initial prey density with zero initial predator density,

![Global convergence on the positive prey axis](equations/eq-024.svg)

This establishes global asymptotic stability of E₁ relative to the positive prey axis: trajectories on both sides move toward k, and every positive initial state eventually enters any neighbourhood of k.

![Stability on the boundary versus stability of the full system](figures/boundary-vs-full.svg)

However, stability along an invariant boundary does not imply stability in the full two-dimensional system. The latter also depends on the response to perturbations in predator density.

#### Summary of Section 3.1

| Result on Slide 03 | Mathematical basis |
| --- | --- |
| E₀ = (0,0) | Solving the boundary equations |
| E₁ = (k,0) | Solving the boundary equations |
| E₀ is a saddle | Two real Jacobian eigenvalues of opposite signs |
| Prey approach k in the absence of predators | Phase line analysis and monotone convergence |

</details>

### 3.2 · The rare-predator invasion threshold

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [M. Haque (2011), *A detailed study of the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2011.07.003)<br><br>Section 3.2.2 examines the predator-direction eigenvalue at the prey-only equilibrium. Its functional response differs from ours, so the threshold must be recalculated. | Evaluate the per-capita net growth rate as (x,y)→(k,0⁺), giving λinv=emk/β−d, and match it to the spectrum of J(E₁). Equality needs a nonlinear argument. |

<details>
<summary><strong>Mathematical Details: 3.2 Predator Invasion Threshold</strong></summary>

**Result on Slide 03:** Net growth per rare predator at E₁.

The net per-capita growth rate of rare predators near the prey-only equilibrium E₁ = (k,0) approaches emk/β − d. Its sign determines the local invasion ability of the predator.

#### 3.2.1 Net Per-capita Growth Rate

In our model, total net predator growth is feeding gain minus natural mortality. Factor out y and divide by the strictly positive predator density to define the net per-capita growth function g(x,y):

![Predator equation and net per-capita growth function](equations/eq-030.svg)

When y > 0, dy/dt has the same sign as g(x,y).

| Per-capita growth | Total growth | Population change |
| --- | --- | --- |
| g > 0 | dy/dt > 0 | Increases |
| g = 0 | dy/dt = 0 | Instantaneously unchanged |
| g < 0 | dy/dt < 0 | Decreases |

<details>
<summary><b>Mathematical Details: Total and Per-capita Growth Rates</b></summary>

Total growth is the rate of change of the whole population; per-capita growth is the average rate per unit of population density. Consider the simple system:

![Total growth equals 0.5y and per-capita growth equals 0.5](equations/eq-031.svg)

| Predator density y | Total growth dy/dt | Per-capita growth |
| --- | --- | --- |
| 100 | 50 | 0.5 |
| 10 | 5 | 0.5 |
| 1 | 0.5 | 0.5 |
| 0.01 | 0.005 | 0.5 |

![Comparison of total and per-capita growth](figures/s32-total-percapita.svg)

Even when predator density is very low and total growth approaches zero, per-capita growth can remain substantial. The two rates have different units and are shown on separate vertical axes. Invasion analysis therefore uses per-capita growth.

</details>

#### 3.2.2 Derivation of the Invasion Growth Rate

By Section 3.1, every positive initial state on the prey axis approaches E₁ = (k,0). Introduce a small predator population near this equilibrium and examine per-capita growth as x → k and y → 0⁺.

![Invasion analysis near the prey-only equilibrium](figures/s32-invasion-neighborhood.svg)

Substitute x = k into g(x,y). Since β > 0, this function extends continuously to y = 0. Taking the limit gives:

![Derivation of the invasion growth rate λinv = emk/β − d](equations/eq-032.svg)

This limit defines the predator invasion growth rate λ_inv. Continuity also gives the same result for the joint limit x → k and y → 0⁺ from the interior.

<details>
<summary><b>Mathematical Details: Rare-predator Limit</b></summary>

Setting y = 0 makes the predator derivative zero for every parameter value, because an absent population cannot appear spontaneously. Invasion analysis concerns the growth ability of a population after a small positive density has been introduced. The original quotient is undefined at y = 0, but the cancelled expression g extends continuously to the boundary.

![Zero total growth at y=0 and nonzero limiting per-capita growth](equations/eq-033.svg)

![Total predator growth and its rare-density linear approximation](figures/s32-rare-limit.svg)

For a positive invasion growth rate, total growth is zero at y = 0 but its initial slope is positive. Fixing x = k is the boundary condition for the invasion calculation; x generally changes after predators are introduced into the full coupled system.

</details>

#### 3.2.3 Mathematical Classification

Since β is positive, the sign of λ_inv is determined entirely by emk − dβ.

![Sign of the invasion growth rate and critical condition](equations/eq-034.svg)

| Condition | Invasion growth rate | Local meaning |
| --- | --- | --- |
| emk > dβ | Positive | Rare predators increase |
| emk = dβ | Zero | Critical at first order |
| emk < dβ | Negative | Rare predators decline |

![Linearised behaviour for positive, zero and negative invasion rates](figures/s32-linear-modes.svg)

The curves are solutions of the local linearisation. A zero eigenvalue gives a constant first-order solution, not a constant solution of the original nonlinear system. The threshold compares potential feeding gain per predator, emk/β, with per-capita mortality d.

| Parameter (others fixed) | Effect of increasing the parameter |
| --- | --- |
| e: conversion efficiency | λ_inv increases |
| m: consumption parameter | λ_inv increases |
| k: carrying capacity | λ_inv increases |
| β: interference scale | λ_inv decreases |
| d: mortality rate | λ_inv decreases |

<details>
<summary><b>Mathematical Details: Parameter Dependence</b></summary>

Differentiate the invasion growth rate with respect to each parameter:

![Parameter derivatives of the invasion growth rate](equations/eq-035.svg)

The same threshold can be expressed in terms of different parameters.

![Critical consumption, carrying capacity and mortality](equations/eq-036.svg)

Neither r nor α appears directly in λ_inv because the boundary prey population is at k. They still affect prey recovery and other dynamical properties. The negative dependence on β assumes that m is fixed.

</details>

#### 3.2.4 Connection with the Jacobian

From Section 3.1, the Jacobian of our model is:

![Full Jacobian of the original model](equations/eq-008.svg)

Substitute E₁ = (k,0). Using f(k) = 0 and the derivative f'(k) gives the upper triangular matrix:

![Evaluation of the Jacobian at E₁](equations/eq-037.svg)

The eigenvalues of an upper triangular matrix are its diagonal entries.

![The two eigenvalues and the invasion eigenvalue](equations/eq-038.svg)

The first eigenvalue describes contraction along the prey axis; the second governs the first-order growth or decay of predator density perturbations.

| λ_inv | Eigenvalue signs | Local property of E₁ |
| --- | --- | --- |
| < 0 | (−,−) | Locally asymptotically stable |
| > 0 | (−,+) | Saddle |
| = 0 | (−,0) | Nonhyperbolic equilibrium |

<details>
<summary><b>Mathematical Details: Characteristic Equation at the Prey-only Equilibrium</b></summary>

Set det(J(E₁) − λI) = 0. The determinant of the upper triangular matrix is the product of its diagonal entries:

![Characteristic equation at E₁](equations/eq-039.svg)

This gives the two eigenvalues above. Set u = x − k and v = y. The linearised perturbation equations and analytical solution for the predator component are:

![Linearised perturbation equations for prey and predators](equations/eq-040.svg)

This establishes the direct mathematical connection between λ_inv and rare-predator growth. Predator perturbations can also affect the prey component u, although the first-order equation for v is decoupled.

</details>

#### 3.2.5 Numerical Illustration

Fix e = 0.4, m = 2, k = 10 and β = 4 while varying d:

![Numerical example: λinv = 2 − d, critical mortality 2](equations/eq-041.svg)

![Mortality and the invasion growth rate](figures/s32-threshold.svg)

Compare three parameter scenarios using the local linearised solution y(t)/y₀ ≈ exp[(2 − d)t].

![Rare-predator local trajectories at three mortality rates](figures/s32-local-trajectories.svg)

| Mortality d | λ_inv | y(2)/y₀ | y(4)/y₀ |
| --- | --- | --- | --- |
| 1.5 | +0.5 | 2.7183 | 7.3891 |
| 2.0 | 0.0 | 1.0000 | 1.0000 |
| 2.5 | -0.5 | 0.3679 | 0.1353 |

These values come from the analytical solution of the local linearisation, not long-time integration of the nonlinear system.

#### 3.2.6 Local Invasion and Global Dynamics

| Mathematical property | Scope |
| --- | --- |
| Invasion growth rate | Near the prey-only equilibrium |
| Local stability | A neighbourhood of an equilibrium |
| Extinction | Long-term disappearance and global convergence |
| Uniform permanence | Common long-term bounds for all strictly positive starts |

When emk = dβ, λ_inv = 0. First-order linearisation alone does not determine the nonlinear long-term behaviour. Extinction and permanence are global results that require their own mathematical proofs.

#### Summary of Section 3.2

![The invasion growth rate equals the second eigenvalue at E₁](equations/eq-038.svg)

Report correspondence: Report Group 2 v9, Theorem 3.2(i)–(ii), [original LaTeX](../references/report-v9/Report_Group2_v9.tex), label `thm:boundary-dynamics`. Related invasion analysis cited on Slide 03: M. Haque (2011), *A detailed study of the Beddington–DeAngelis predator–prey model*, Mathematical Biosciences 234, 1–16. [DOI](https://doi.org/10.1016/j.mbs.2011.07.003).

</details>

### 3.3 · From the local threshold to global extinction

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [G. Teschl (2012), *Ordinary Differential Equations and Dynamical Systems*](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf)<br><br>Section 6.6, Theorems 6.14–6.15: use a Lyapunov function, its change along trajectories and compact invariant sets to identify the limit set. | Take V=x−k−k ln(x/k)+y/e. For emk≤dβ its derivative vanishes only at E₁; compact sublevels give convergence for every x₀>0, y₀≥0. |

<details>
<summary><strong>Mathematical Details: 3.3 Global Extinction Proof</strong></summary>

**Result on Slide 03:**

> Predators die out. Every population starting with prey present approaches (k,0).

Assume all model parameters are positive. When emk ≤ dβ, every initial state with x₀ > 0 and y₀ ≥ 0 has the following global long-term behaviour:

![Convergence to E₁ under the extinction condition](equations/eq-042.svg)

#### 3.3.1 Mathematical Meaning of Extinction

Predator extinction means y(t) → 0, while prey recovery means x(t) → k. The result concerns convergence from all stated feasible initial conditions, not merely local stability near E₁.

![Predator extinction and prey recovery in the nonlinear model](figures/s33-extinction-trajectories.svg)

*Numerical example: r = 1, k = 10, α = 0.4, m = 2, β = 4, e = 0.4, d = 2.5, initial state (14,4). Full nonlinear ODE integrated using RK4 (step size 0.01).*

<details>
<summary><b>Mathematical Details: Positivity and Extinction</b></summary>

In the mortality-only model, a positive initial population remains positive at every finite time, but tends to zero as time tends to infinity:

![Finite-time positivity and asymptotic extinction](equations/eq-043.svg)

![Positive at finite times, tending to zero](figures/s33-positive-decay.svg)

Strict positivity and asymptotic extinction are therefore compatible.

</details>

#### 3.3.2 Construction of the Lyapunov Function

Report v9 constructs the following Lyapunov function for the target equilibrium E₁ = (k,0), on the domain x > 0 and y ≥ 0:

![Lyapunov function used in the extinction proof](equations/eq-044.svg)

The term H(x) = x − k − k ln(x/k) measures the prey deviation from carrying capacity, while y/e weights the predator density. V(k,0) = 0 and V > 0 at every other feasible state.

![Prey and predator components of the Lyapunov function](figures/s33-lyapunov-parts.svg)

<details>
<summary><b>Mathematical Details: Mathematical Principle of a Lyapunov Function</b></summary>

A Lyapunov function is a scalar function used to study equilibrium stability. It can be viewed as a general measure of deviation, but need not represent physical energy or geometric distance. Consider a scalar linear system with a > 0:

![Lyapunov function and derivative for a scalar system](equations/eq-045.svg)

![A quadratic Lyapunov function decreasing along trajectories](figures/s33-simple-lyapunov.svg)

V(z) = z²/2 is nonnegative and vanishes only at equilibrium; its derivative is strictly negative elsewhere. The auxiliary function decreases along solutions. In general, verify positivity, non-increase along trajectories, appropriate boundedness and the invariant structures in the zero-derivative set. These properties can establish long-term behaviour without solving the original ODE explicitly.

</details>

<details>
<summary><b>Mathematical Details: Nonnegativity of the Model Lyapunov Function</b></summary>

Compute the first and second derivatives of the prey deviation function H(x).

![Strict convexity and the minimum of H](equations/eq-046.svg)

Since H''(x)>0, H is strictly convex; its unique stationary point is x=k, and H(k)=0. Equivalently, apply the logarithm inequality with z=x/k, giving H(x)=k(z−1−ln z) ≥ 0. As y/e ≥ 0, both terms vanish simultaneously only at (k,0).

![Logarithm inequality and positive definiteness of V](equations/eq-047.svg)

</details>

#### 3.3.3 Derivative along Trajectories

By the multivariable chain rule, the time derivative of V is the sum of its partial derivatives multiplied by the corresponding state derivatives. Vₓ = 1 − k/x and Vᵧ = 1/e.

![Chain rule for the time derivative of V](equations/eq-048.svg)

Substitute the original equations and expand term by term. The shared feeding fluxes −mxy/(β+y) and +mxy/(β+y) cancel:

![Substitution, expansion and cancellation of the feeding terms](equations/eq-049.svg)

<details>
<summary><b>Mathematical Details: Construction of the Lyapunov Function</b></summary>

Begin with V=H(x)+cy. Its derivative is H'(x) dx/dt+c dy/dt. The shared feeding flux P=mxy/(β+y) appears as −P in the prey equation and +eP in the predator equation. Taking c=1/e cancels the −P contribution of the constant part 1 of H'(x) with +P, leaving kP/x. Choose H'(x)=1−k/x so the deviation term is minimised at k and multiplication by prey growth produces (x−k)f(x). Integrate and use H(k)=0 to obtain H.

![Construction from H' and the normalisation H(k)=0](equations/eq-050.svg)

![Cancellation of shared feeding flux in the Lyapunov derivative](figures/s33-lyapunov-cancel.svg)

This explains the choice of the function used in the report. A Lyapunov function is not unique.

</details>

Substitute f(x) into the prey-growth part and put the remaining predator terms over a common denominator:

![Algebraic simplification of the two parts](equations/eq-051.svg)

Combining the two parts gives the central identity in the report:

![Central identity for the Lyapunov derivative](equations/eq-052.svg)

#### 3.3.4 Strict Decrease under the Extinction Condition

The extinction condition emk ≤ dβ implies emk − dβ − dy ≤ −dy. Multiplication by the nonnegative factor y/[e(β+y)] preserves the inequality.

![Strict negativity of the Lyapunov derivative under extinction](equations/eq-053.svg)

The first term −(r/k)(x−k)²(1+αx) is nonpositive and vanishes only at x=k. The second term −dy²/[e(β+y)] is nonpositive and vanishes only at y=0. Thus V decreases strictly along every feasible trajectory outside E₁.

![Decrease of V along strict and critical extinction trajectories](figures/s33-lyapunov-decay.svg)

*V is evaluated along RK4 trajectories of the full nonlinear ODE. Initial state (14,4); remaining parameters as in 3.3.1; compare d=2.5 and d=2.*

#### 3.3.5 Proof of Global Convergence

For any initial state (x₀,y₀), set C=V(x₀,y₀). Positivity and non-increase of V keep the forward orbit inside the initial sublevel set. The multiplicative ODE preserves positive x; y=0 is invariant and positive y remains positive at finite times.

![Forward-invariant Lyapunov sublevel set](equations/eq-054.svg)

![Nested Lyapunov sublevel sets](figures/s33-sublevels.svg)

Since H(x) tends to positive infinity as x → 0⁺ and x → ∞, and y/e grows without bound as y increases, each sublevel set is compact and stays a positive distance from x=0. Bounded trajectories extend to all positive times.

<details>
<summary><b>Mathematical Details: Compact Sublevel Sets</b></summary>

The two components of V=H(x)+y/e are nonnegative. If V ≤ C, each component is at most C. Continuity and divergence of H at both ends imply the existence of finite positive constants a_C and b_C bounding every x with H(x)≤C.

![A bounded rectangle containing the sublevel set](equations/eq-055.svg)

Continuity of V makes the sublevel set a closed subset of this closed bounded rectangle, hence compact. The vector field is smooth in its neighbourhood, so solutions cannot blow up or reach x=0 in finite time. Non-increase of V ensures forward invariance.

</details>

**Apply LaSalle's invariance principle.** On the compact forward-invariant sublevel set, V is continuously differentiable and its derivative along the vector field is nonpositive. LaSalle's principle gives convergence toward the largest invariant subset of the zero-derivative set. Strict negativity outside E₁ implies that the zero-derivative set is the singleton E₁:

![LaSalle's principle and global convergence](equations/eq-056.svg)

E₁ itself is invariant, so this proves global attraction. The strict minimum of V at E₁ and forward invariance of small sublevel sets also imply Lyapunov stability. Hence E₁ is globally asymptotically stable relative to the feasible domain x>0 and y≥0.

<details>
<summary><b>Mathematical Details: LaSalle's Invariance Principle</b></summary>

If an orbit remains in a compact forward-invariant set and the derivative of V is nonpositive, V(t) is non-increasing and bounded below, so it has a limit. The omega-limit set is nonempty, compact and invariant. V is constant on it, so it lies in the largest invariant subset of V̇=0. LaSalle does not generally guarantee convergence to a single equilibrium; the zero-derivative set may contain other invariant structures. Here it contains only E₁, so the whole trajectory converges to this point.

![Logical structure of LaSalle's invariance principle](figures/s33-lasalle.svg)

</details>

#### 3.3.6 Extinction at the Critical Threshold

At emk=dβ, λ_inv=0. E₁ has one negative and one zero eigenvalue and is nonhyperbolic. First-order linearisation alone cannot determine its stability. However, emk−dβ is exactly zero in the central Lyapunov identity, so the derivative upper bound in Section 3.3.4 is attained as an equality.

![The derivative remains strictly negative outside E₁ at criticality](equations/eq-053.svg)

The critical case satisfies all the same conditions for LaSalle's principle, so the extinction result remains valid.

![Predator trajectories under strict and critical extinction](figures/s33-critical-predator.svg)

| Time t | y(t), d=2.5 | y(t), d=2 |
| --- | --- | --- |
| 0 | 4.000000 | 4.000000 |
| 1 | 1.106687 | 1.648351 |
| 2 | 0.437516 | 0.875129 |
| 5 | 0.066579 | 0.333500 |
| 10 | 0.005025 | 0.158543 |
| 20 | 0.000034 | 0.076228 |
| 25 | 0.000003 | 0.060392 |

Both curves are RK4 integrations of the full nonlinear system. Decay is markedly slower at the critical parameter value, while global convergence is guaranteed by the Lyapunov proof rather than a finite-time plot.

<details>
<summary><b>Mathematical Details: Zero Eigenvalue and Nonlinear Terms</b></summary>

Consider two scalar nonlinear equations dz/dt=−z² and dz/dt=z². Both have zero derivative at z=0, and both linearise to dz/dt=0, but their behaviour from positive initial states differs.

![Analytical solutions of two systems with zero linear term](equations/eq-057.svg)

![Opposite nonlinear behaviours with zero eigenvalue](figures/s33-zero-eigenvalue.svg)

The negative quadratic term drives positive states toward zero; the positive quadratic term drives them away and gives finite-time blow-up. Only the pre-blow-up interval is plotted. In the predator–prey model, −dy²/[e(β+y)] remains strictly negative when y>0, so a zero invasion rate does not imply a constant predator density.

</details>

#### 3.3.7 Basin of Attraction

When emk≤dβ, every feasible state with prey initially present approaches E₁. On the predator axis x=0, the mortality-only equation gives y(t)→0.

![Basins under the extinction condition](figures/s33-extinction-basin.svg)

| Initial state | Long-term result |
| --- | --- |
| x₀>0, y₀>0 | (k,0) |
| x₀>0, y₀=0 | (k,0) |
| x₀=0, y₀>0 | (0,0) |
| x₀=y₀=0 | (0,0) |

Thus the basin of E₁ is (0,∞) × [0,∞), and the basin of E₀ is {0} × [0,∞), relative to the nonnegative state space.

#### Summary of Section 3.3

![Mathematical structure of the extinction proof](figures/s33-proof-summary.svg)

![Extinction and prey recovery result](equations/eq-042.svg)

Report correspondence: Report Group 2 v9, Theorem 3.2(ii), Basin and persistence, [original LaTeX](../references/report-v9/Report_Group2_v9.tex), label `fnd:extinctionV` and the subsequent proof. The motivation, intermediate algebra, plots and numerical examples are supplementary mathematical explanations.

</details>

### 3.4 · From boundedness to uniform permanence

| Literature We Reviewed | Application to Our Model |
| --- | --- |
| [M. Haque (2011), *A detailed study of the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2011.07.003)<br><br>Section 3.1.2 studies boundedness and permanence using an average Lyapunov method. Our report instead uses explicit low-density recovery estimates. | Use W=ex+y for uniform ultimate upper bounds, obtain a positive prey lower bound, then bound predator losses before recovery to construct εx and εy independent of initial conditions. |

<details>
<summary><strong>Mathematical Details: 3.4 Uniform Permanence Proof</strong></summary>

**Result on Slide 03:**

> From every strictly positive start, both species eventually stay above positive bounds shared by all such starts.

When emk > dβ, every strictly positive initial state eventually satisfies positive lower and finite upper bounds that are independent of the initial state. The entry time T may depend on the initial state.

![Uniform permanence and its quantifiers](equations/eq-058.svg)

All bounds are fixed once the model parameters are specified; a sufficiently large time is then chosen for each strictly positive initial state. This property is called uniform permanence.

#### 3.4.1 Mathematical Meaning of Permanence

Permanence means that both populations remain positive at finite times and eventually stay away from the extinction boundary and infinity.

![Geometric illustration of a common long-term bounded region](figures/s34-permanent-region.svg)

*This is a geometric illustration of the definition, not a phase portrait for arbitrary parameters or a proof that the rectangle itself is forward invariant.*

| Property | Mathematical requirement |
| --- | --- |
| Positivity | Strictly positive at finite times |
| Ultimate boundedness | Eventually bounded above |
| Uniform permanence | Common positive lower and finite upper bounds for all strictly positive starts |

<details>
<summary><b>Mathematical Details: Positivity, Boundedness and Permanence</b></summary>

Compare z₁(t)=exp(t), z₂(t)=exp(−t) and z₃(t)=2+sin(t). All three functions are positive, but their long-term bounds differ.

![Exponential growth, exponential decay and bounded oscillations](figures/s34-basic-properties.svg)

| Function | Positive | Bounded | Eventually away from zero |
| --- | --- | --- | --- |
| exp(t) | Yes | No | Yes |
| exp(−t) | Yes | Yes | No |
| 2+sin(t) | Yes | Yes | Yes |

The third function oscillates indefinitely but always satisfies 1≤z₃(t)≤3. Permanence does not require convergence to a single equilibrium. Uniform permanence of an entire dynamical system additionally requires bounds that apply to all strictly positive initial states.

</details>

#### 3.4.2 Invasion Condition and Critical Prey Density

Following Report v9, define the critical consumption parameter m_c and the critical prey density s. The following three invasion conditions are equivalent:

![s, m_c and the three equivalent invasion conditions](equations/eq-059.svg)

The density s is the prey density at which the per-capita growth rate of a rare predator is zero. At a finite positive predator density, the prey density required for zero growth is higher.

![Rare-predator per-capita growth versus prey density](figures/s34-prey-invasion-threshold.svg)

Under s<k, choose the auxiliary prey densities a=s/2 and b=(s+k)/2 for the prey-low and predator-low interval estimates, respectively:

![Relation between the auxiliary thresholds a, s, b and k](equations/eq-060.svg)

![Auxiliary prey thresholds used in the proof](figures/s34-auxiliary-thresholds.svg)

| Threshold | Role in the proof |
| --- | --- |
| a=s/2 | Below this prey density, predators decline at a per-capita rate of at least d/2 |
| b=(s+k)/2 | Once prey reach this density, sufficiently rare predators have positive per-capita growth |

The values a and b are auxiliary constants in the proof, not new equilibria or bifurcation points.

#### 3.4.3 Positivity and Uniform Upper Bounds

**Step 1 — Positivity.** The original right-hand sides contain factors x and y, respectively. For strictly positive initial states, integration of the logarithmic derivatives on the maximal existence interval yields:

![Exponential integral representations of positive solutions](equations/eq-061.svg)

The exponential factors are strictly positive, so x(t), y(t)>0 at every finite time for which the solution exists. The vector field is smooth near the nonnegative quadrant; uniqueness makes both axes invariant.

**Step 2 — Weighted population total.** The report defines W=ex+y. On differentiation, the feeding terms −eP and +eP cancel, leaving a simple scalar rate of change.

![Cancellation of feeding flux in the weighted total](figures/s34-weighted-flux.svg)

![Construction of W, cancellation and differential inequality](equations/eq-062.svg)

**Step 3 — Differential inequality.** Adding dW gives ex[f(x)+d] on the right. Since f is a quadratic with negative leading coefficient, eu[f(u)+d] is a cubic with negative leading coefficient and has a finite maximum C_W on the nonnegative half-line. Thus Ẇ+dW≤C_W. Applying the integrating factor exp(dt) yields:

![Explicit comparison upper bound for the weighted total](equations/eq-063.svg)

<details>
<summary><b>Mathematical Details: Differential Inequality and Integrating Factor</b></summary>

Multiply Ẇ+dW≤C_W by the positive factor exp(dt), preserving the inequality. By the product rule, the left-hand side is d[exp(dt)W(t)]/dt. Integrating from 0 to t gives exp(dt)W(t)−W(0)≤(C_W/d)(exp(dt)−1). Divide by exp(dt) to obtain the comparison bound.

Equivalently, compare with the scalar linear ODE U̇=C_W−dU, U(0)=W(0). The weighted total W(t) never exceeds U(t).

</details>

**Step 4 — Uniform ultimate upper bounds.** As exp(−dt)→0, the upper limit of W is at most C_W/d. Fix any M_W>C_W/d. Every trajectory eventually satisfies W(t)≤M_W. Since ex≤W and y≤W, both populations have common ultimate upper bounds:

![Ultimate bound for W and bounds Mₓ, Mᵧ](equations/eq-064.svg)

![Comparison upper bounds for different initial totals](figures/s34-weighted-bound.svg)

The finite-time bound excludes finite-time blow-up. Together with invariance of the quadrant and smoothness of the vector field, it allows continuation to all t≥0. This establishes positivity, global existence and uniform ultimate boundedness; strictly positive lower bounds remain to be proved.

#### 3.4.4 Uniform Positive Lower Bound for Prey

**Step 1 — Predator decline at low prey density.** Fix a=s/2. When 0<x≤a, use β+y≥β and s=dβ/(em) to show that the net per-capita predator growth rate is at most −d/2.

![Exponential upper bound for predators on a low-prey interval](equations/eq-065.svg)

Let t₀ be the start of this low-prey interval, after the common ultimate bounds have become valid, so y(t₀)≤M_y. The estimate holds throughout the interval as long as x≤a.

**Step 2 — A uniform bound on cumulative prey loss.** Per-capita prey loss satisfies my/(β+y)≤my/β. Substitute the exponential upper bound for y and integrate:

![Cumulative per-capita prey loss is at most Cₓ](equations/eq-066.svg)

![Finite area under the exponential loss bound](figures/s34-cumulative-loss.svg)

C_x=2mM_y/(βd) is independent of the initial state. Even a long low-prey interval cannot accumulate more than this bound in per-capita prey loss.

**Step 3 — Prey must leave the low-density region.** Since a<k, f is continuous and strictly positive on [0,a]. Let q_a be its positive minimum. Integrate the inequality for per-capita prey growth:

![Logarithmic prey-growth inequality and exponential lower bound](equations/eq-067.svg)

If x(t) never exceeds a, the lower bound grows without limit as t→∞ because x(t₀)>0 and q_a>0. This contradicts x≤a. Thus every positive prey population eventually leaves the low-density region in finite time. If x<a at the start of the ultimately bounded stage, the first exit time may depend on the initial state.

**Step 4 — A common lower bound on all later low-prey intervals.** For each later interval with x<a, continuity gives x(t₀)=a at entry. Step 3 implies x(t)≥a exp[q_a(t−t₀)−C_x]≥a exp(−C_x). Define:

![Explicit uniform positive prey lower bound εₓ](equations/eq-068.svg)

Outside these intervals, x≥a≥ε_x. Thus, after the first low-density interval has ended, x(t)≥ε_x at every future time.

![Later low-prey excursions and a common positive lower bound](figures/s34-prey-excursions.svg)

<details>
<summary><b>Mathematical Details: Excursion Argument</b></summary>

An excursion argument partitions a trajectory into intervals of entry and exit from a low-density set. For one completed low-prey excursion, let t₀ be the entry time and t₁ the exit time. Then x(t₀)=a, x(t)<a for t₀<t<t₁, and x(t₁)=a. An interval with no exit is excluded by the preceding contradiction.

![Entry and exit of a single low-prey excursion](figures/s34-single-excursion.svg)

Each sufficiently late entry has the same prey density a and the same predator upper bound M_y. The same cumulative-loss constant C_x therefore applies. Initial recovery times may differ, but all later intervals share the positive lower bound.

</details>

#### 3.4.5 Uniform Positive Lower Bound for Predators

The long-term prey lower bound x(t)≥ε_x has been established. To bound predators below, show that a low predator density allows prey to recover within a common bounded time, restoring positive predator growth.

**Step 1 — Choose a low-predator threshold.** Let b=(s+k)/2, so s<b<k. Since f is continuous and strictly positive on [0,b], define the positive minimum q_b. Choose η>0 small enough that predation pressure is at most q_b/2 and that rare predators have positive growth when prey reach b. One explicit choice is:

![Explicit choice of q_b and η and the two inequalities](equations/eq-069.svg)

This η is positive because q_b>0 and emb/d>β (since b>s). The first part of the minimum gives mη/(β+η)≤mη/β≤q_b/2; the second gives β+η<emb/d, so the second growth rate is strictly positive.

**Step 2 — A uniform estimate of prey recovery time.** While y≤η and prey have not reached b, the net per-capita prey growth rate is at least γ=q_b/2>0. After the uniform prey lower bound has become valid, the initial prey density on the interval satisfies x(t₀)≥ε_x. Integrating gives:

![Exponential prey recovery bound and time bound T_b](equations/eq-070.svg)

![Comparison lower bound and upper recovery time to b](figures/s34-prey-recovery.svg)

If predators leave the low-density region before T_b, the excursion has already ended. Otherwise prey reach b within T_b (or require no recovery if x≥b initially). At x=b and y≤η, ẋ≥γb>0, so prey cannot cross below b again while y≤η.

**Step 3 — Predator recovery after prey have recovered.** When x≥b and 0<y≤η, the per-capita predator growth rate has a positive lower bound ρ:

![Positive per-capita predator growth during recovery](equations/eq-071.svg)

Let t_r be the time prey reach b (or t_r=t₀ if already there). While predators remain in the low-density interval, y(t) grows at least as exp[ρ(t−t_r)]. Since y(t_r)>0, predators cannot remain below η indefinitely and reach η in finite time.

![Recovery mechanism at low predator density](figures/s34-recovery-mechanism.svg)

**Step 4 — Bound the maximum loss before recovery.** At any nonnegative state, the net per-capita predator growth rate is at least −d. Starting from the entry y(t₀)=η of a later low-predator excursion, predator density cannot fall below η exp(−dT_b) during the prey recovery time of at most T_b. If the interval ends sooner, the same bound holds; if prey reach b, predators then increase until the excursion ends.

![Explicit uniform positive predator lower bound εᵧ](equations/eq-072.svg)

![Uniform lower bound during a low-predator excursion](figures/s34-predator-excursion.svg)

If y<η at the start of this argument, the first recovery time can depend on the initial state, but Steps 2–3 show that the interval must end. Every later low-density excursion has entry density η and recovery time at most T_b. The same ε_y applies throughout; outside these intervals y≥η≥ε_y. Hence every strictly positive initial state eventually satisfies y(t)≥ε_y>0.

<details>
<summary><b>Mathematical Details: Bounded Recovery Time and Positive Lower Bound</b></summary>

Consider a population starting at density η. Its maximum decay rate is d during the first stage, which lasts at most T; thereafter it grows. Even with the worst-case mortality-only estimate, the first stage satisfies:

![Worst-case decay lower bound over a finite interval](equations/eq-073.svg)

![Conservative lower bounds for different recovery times and decay rates](figures/s34-recovery-parameter.svg)

| η | d | T | η exp(−dT) |
| --- | --- | --- | --- |
| 1 | 0.2 | 2 | 0.670320 |
| 1 | 0.5 | 4 | 0.135335 |
| 1 | 0.5 | 8 | 0.018316 |
| 1 | 1 | 8 | 0.000335 |

The key is that d and T are finite constants independent of the initial state, making the lower bound strictly positive. In the model, T_b follows from the uniform prey lower bound and growth rate, not from observing a single simulated trajectory.

</details>

#### 3.4.6 Proof of Uniform Permanence

Section 3.4.3 gives M_x=M_W/e and M_y=M_W; Section 3.4.4 gives ε_x=a exp(−C_x)>0; Section 3.4.5 gives ε_y=η exp(−dT_b)>0. All four bounds depend only on parameters and fixed auxiliary constants, not on the initial state. Choose a sufficiently late time T(x₀,y₀) so that every estimate holds simultaneously:

![Common long-term bounds for every strictly positive initial state](equations/eq-058.svg)

The corresponding lower- and upper-limit formulation is:

![Limit inferior and limit superior conditions for uniform permanence](equations/eq-074.svg)

Thus emk>dβ is sufficient for uniform permanence of this model. By Section 3.3, predators converge to zero when emk≤dβ, so the condition is also necessary. This completes the proof.

<details>
<summary><b>Mathematical Details: Limit Superior and Limit Inferior</b></summary>

An ordinary limit may not exist for an indefinitely oscillating function. Consider z(t)=3+sin(t). On every sufficiently late tail interval, the supremum is 4 and the infimum is 2. The limit superior and limit inferior are therefore:

![Definitions of limsup and liminf and an oscillatory example](equations/eq-075.svg)

![Limit superior and limit inferior of bounded oscillations](figures/s34-limsup-liminf.svg)

Permanence allows indefinite oscillation. Common positive lower limits and finite upper limits for both populations imply uniform permanence, with slightly relaxed bounds if necessary to obtain eventual interval inequalities.

</details>

#### 3.4.7 Numerical Illustration

Fix r=1, k=10, α=0.4, m=2, β=4, e=0.4 and d=1.5.

![The numerical example satisfies the invasion condition](equations/eq-076.svg)

Take three strictly positive initial states A=(1,0.2), B=(14,4), C=(3,8), and integrate the full nonlinear ODE using RK4 (step size 0.01).

![Prey trajectories for three initial states](figures/s34-prey-trajectories.svg)

![Predator trajectories for three initial states](figures/s34-predator-trajectories.svg)

Initial state A illustrates predator decline at low prey density, followed by predator recovery after prey increase.

| Time t | Prey x(t) | Predator y(t) |
| --- | --- | --- |
| 0 | 1.0000 | 0.2000 |
| 1 | 3.9208 | 0.0668 |
| 2 | 9.6336 | 0.0628 |
| 5 | 9.8056 | 0.2166 |
| 10 | 9.4049 | 0.6785 |
| 20 | 9.2123 | 0.9057 |
| 40 | 9.2079 | 0.9109 |

These finite-time trajectories illustrate the recovery mechanism; they do not prove uniform permanence. The preceding inequalities establish the global conclusion.

**Calculation of theoretical bounds.** Substitution gives s=7.5, a=3.75 and b=8.75. For C_W, differentiate the cubic and take its positive critical point, which is the unique maximum on the nonnegative half-line.

![Calculation of the maximum C_W](equations/eq-077.svg)

Fix M_W=C_W/d+1. Since f is concave on [0,b], its minimum is at an endpoint, q_b=min{f(0),f(b)}. The formulas in Sections 3.4.3–3.4.5 then give:

| Mathematical constant | Value |
| --- | --- |
| M_W | 6.006851 |
| M_x | 15.017127 |
| M_y | 6.006851 |
| C_x | 4.004567 |
| ε_x | 0.06837067 |
| q_b | 0.562500 |
| γ | 0.281250 |
| η | 0.333333 |
| ρ | 0.115385 |
| T_b | 17.251076 |
| ε_y | 1.926673e-12 |

<details>
<summary><b>Mathematical Details: Conservativeness of Theoretical Bounds</b></summary>

The explicit bounds use several worst-case estimates: y≤M_y, my/(β+y)≤my/β, and ẏ/y≥−d. Each estimate sacrifices precision to obtain a statement valid for all strictly positive initial states. For example, the calculation of ε_y assumes no feeding gain during the entire maximum prey recovery time.

Thus ε_y≈1.93×10⁻¹² does not mean that actual trajectories reach this value. It is a strictly positive guaranteed bound, not an optimal lower bound or a prediction of the actual minimum population density.

</details>

#### 3.4.8 Boundary Dynamics under Permanence

Uniform permanence applies only to strictly positive initial states. Both coordinate axes are invariant, so an initially absent population does not appear spontaneously. When emk>dβ, the long-term behaviour in the nonnegative state space is as follows:

![Boundary and interior states under permanence](figures/s34-boundary-behaviour.svg)

| Initial state | Long-term behaviour |
| --- | --- |
| x₀>0, y₀>0 | Both populations satisfy common positive long-term lower bounds |
| x₀>0, y₀=0 | Converges to E₁=(k,0) |
| x₀=0, y₀>0 | Converges to E₀=(0,0) |
| x₀=y₀=0 | Remains at the origin |

Interior trajectories have common positive lower bounds and cannot converge to E₁. Combining this with the extinction result in Section 3.3 gives the basin of E₁ (the set of initial states converging to E₁) in both parameter regimes:

![Basin of E₁ in the two invasion regimes](equations/eq-078.svg)

#### Summary of Section 3.4

![Complete proof structure for uniform permanence](figures/s34-proof-summary.svg)

For this model with positive parameters, uniform permanence from every strictly positive initial state holds if and only if:

![Necessary and sufficient threshold for uniform permanence](equations/eq-079.svg)

Report correspondence: Report Group 2 v9, Theorem 3.2(ii), Basin and persistence, the proof of `thm:boundary-dynamics` in the [original LaTeX](../references/report-v9/Report_Group2_v9.tex). The explicit constants, intermediate excursion estimates and numerical examples expand the proof route used in the report.

</details>

### Report and reproducible sources

The boundary result and both global proofs correspond to Proposition 3.1 and Theorem 3.2(i)–(ii) in [Group 2, *Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf).


---

[Previous：Slide 02](../Detailed%20Explanation%20for%20Slide%2002/README_EN.md) · [Next：Slide 04](../Detailed%20Explanation%20for%20Slide%2004/README_EN.md)

**Equation source:** [complete LaTeX](equations/source.json) · [SVG renderer](../scripts/render_equations.mjs). The vector formulas remain readable inside expanded notes.

**Report source:** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [Source materials and reproduction](../references/README.md)
