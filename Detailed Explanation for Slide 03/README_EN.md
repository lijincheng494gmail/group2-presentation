[Back to contents](../README.md) · [中文](README.md) · **English**

# Slide 03 — Predator Invasion, Extinction and Permanence

> One threshold for predator invasion and permanence

## 3.1 Boundary Equilibria

> E₀ = (0,0) is a saddle. In the absence of predators, a positive prey population approaches E₁ = (k,0).

### 3.1.1 Derivation of the Boundary Equilibria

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

### 3.1.2 Saddle Property of the Origin E₀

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

### 3.1.3 Convergence of the Prey-only State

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

### 3.1.4 Boundary Stability and Full-system Stability

For every positive initial prey density with zero initial predator density,

![Global convergence on the positive prey axis](equations/eq-024.svg)

This establishes global asymptotic stability of E₁ relative to the positive prey axis: trajectories on both sides move toward k, and every positive initial state eventually enters any neighbourhood of k.

![Stability on the boundary versus stability of the full system](figures/boundary-vs-full.svg)

However, stability along an invariant boundary does not imply stability in the full two-dimensional system. The latter also depends on the response to perturbations in predator density.

### Summary of Section 3.1

| Result on Slide 03 | Mathematical basis |
| --- | --- |
| E₀ = (0,0) | Solving the boundary equations |
| E₁ = (k,0) | Solving the boundary equations |
| E₀ is a saddle | Two real Jacobian eigenvalues of opposite signs |
| Prey approach k in the absence of predators | Phase line analysis and monotone convergence |

---

## 3.2 Predator Invasion Threshold

## 3.3 Extinction

## 3.4 Permanence
