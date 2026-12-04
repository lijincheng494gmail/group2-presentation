[Back to contents](../README.md) · [中文](README.md) · **English**

# Slide 02 — Model Formulation

> Presentation Slide 2: Can predators establish? What happens if they do?

## 2.1 Parameters and Variables

| Symbol | Name | Mathematical and ecological meaning |
| --- | --- | --- |
| $t$ | Time | Time |
| $x(t)$ | Prey density | Time-dependent prey state |
| $y(t)$ | Predator density | Time-dependent predator state |
| $r$ | Intrinsic growth rate | Baseline per-capita prey growth at low density without predators |
| $k$ | Carrying capacity | Prey carrying capacity without predators |
| $\alpha$ | Allee coefficient | Strength of positive density dependence; per-capita growth initially increases when $\alpha k>1$ |
| $m$ | Consumption rate parameter | Consumption scale; total predation approaches $mx$ at fixed $x$ |
| $\beta$ | Interference scale | Density scale; at $y=\beta$, total predation reaches half its saturation value |
| $e$ | Conversion efficiency | Converts prey loss flux into predator growth flux |
| $d$ | Predator mortality rate | Natural per-capita predator mortality per unit time |

All parameters are positive, and both state variables are nonnegative. We assume $\alpha k>1$ when discussing the initially increasing and subsequently decreasing per-capita growth curve.

## 2.2 Mathematical Formulation

The original model is

$$
\begin{aligned}
\dot x&=\underbrace{xf(x)}_{\text{1}}-\underbrace{\frac{mxy}{\beta+y}}_{\text{2}},\\
\dot y&=\underbrace{\frac{emxy}{\beta+y}}_{\text{3}}-\underbrace{dy}_{\text{4}},\\
f(x)&=r(1-x/k)(1+\alpha x).
\end{aligned}
$$

Prey grow in the absence of predation. Consumption removes prey and contributes to predator growth after conversion by $e$. Predators also experience natural mortality. Expand each formula below for its explanation.

<details>
<summary><b>① Prey Growth — A(x) = rx(1 − x/k)(1 + αx)</b></summary>

$$
A(x)=\underbrace{rx}_{\text{basic growth}}\underbrace{\left(1-\frac{x}{k}\right)}_{\text{resource limitation}}\underbrace{(1+\alpha x)}_{\text{density facilitation}}.
$$

### Step 1 — Exponential Growth

Keep only $rx$, without predation:

$$
\dot x=rx,\qquad x(t)=x_0e^{rt}.
$$

The growth rate is proportional to the current population density. Per-capita growth is constant, $\dot x/x=r$. When $r>0$, every positive initial population grows without bound. The model does not yet include resource limitation.

**Why exponential growth?** Take r = 1 and x₀ = 1. The population is multiplied by the same factor, approximately 2.72, every unit of time.

| Time t | Prey density x(t) |
| ---: | ---: |
| 0 | 1.00 |
| 1 | 2.72 |
| 2 | 7.39 |
| 3 | 20.09 |

![Exponential growth](figures/exponential-step.svg)

There is no resource limitation, so the population does not settle at a finite density.

### Step 2 — Logistic Growth

Multiply the basic growth term by a resource-limitation factor:

$$
\dot x=rx\left(1-\frac{x}{k}\right).
$$

Per-capita growth becomes $r(1-x/k)$ and decreases linearly with density. The factor $1-x/k$ equals 1 at zero density, equals zero at carrying capacity, and is negative above carrying capacity.

| Density range | Sign of $\dot x$ | Change without predators |
| --- | --- | --- |
| $0<x<k$ | Positive | Increases |
| $x=k$ | Zero | Remains at carrying capacity |
| $x>k$ | Negative | Decreases |

For any $x_0>0$, the solution is

$$
x(t)=\frac{k}{1+(k/x_0-1)e^{-rt}}\longrightarrow k.
$$

![Logistic growth](figures/logistic-step.svg)

**What changes when we add 1 − x/k?** Per-capita growth is no longer constant: it decreases linearly with density. This negative density dependence introduces a finite carrying capacity.

### Step 3 — Weak Allee Growth

Add a positive density-dependent factor, $1+\alpha x$:

$$
\dot x=rx\left(1-\frac{x}{k}\right)(1+\alpha x).
$$

This factor equals 1 at zero density and increases with density. It can represent cooperation, reproduction or other mechanisms through which individuals benefit from an increase in population density.

Per-capita growth becomes

$$
f(x)=r(1-x/k)(1+\alpha x).
$$

When $\alpha k>1$, positive density dependence dominates resource limitation at low density, so per-capita growth first increases and then decreases. Since $1+\alpha x>0$ for $x\ge0$, the sign of total growth is still determined by $x(1-x/k)$. Without predators, every positive initial prey population approaches $k$, with no positive extinction threshold. Section 2.3 provides the derivative calculation.

**Numerical example:** Set r = 1, k = 10 and α = 0.4. Compare per-capita growth before and after adding the Allee factor.

| Prey density x | Logistic | Weak Allee |
| ---: | ---: | ---: |
| 0 (limit) | 1.00 | 1.00 |
| 1 | 0.90 | 1.26 |
| 4 | 0.60 | 1.56 |
| 8 | 0.20 | 0.84 |
| 10 | 0.00 | 0.00 |

![Per-capita growth comparison](figures/per-capita-growth.svg)

Logistic growth decreases from the beginning; weak Allee growth initially rises and then falls. Both vanish at k, so carrying capacity is unchanged.

### Visual comparison of the three growth models

![Time trajectories of the three growth models](figures/growth-trajectories.svg)

*Teaching example: $r=1,\ k=10,\ \alpha=0.4,\ x_0=1$. The horizontal axis is time and the vertical axis is prey density. Exponential and logistic trajectories are analytical solutions; the Weak Allee trajectory uses RK4 numerical integration.*

![Per-capita growth rates of the three models](figures/per-capita-growth.svg)

*Prey density is on the horizontal axis. Exponential growth has a constant per-capita rate; logistic growth has a decreasing linear rate; weak Allee growth initially increases and then decreases.*

| Factor added | New mathematical property |
| --- | --- |
| $rx$ | Exponential growth; constant per-capita rate |
| $1-x/k$ | Negative density dependence and finite carrying capacity |
| $1+\alpha x$ | Positive density dependence; increasing low-density per-capita growth when $\alpha k>1$ |

</details>

<details>
<summary><b>② Predation Flux — P(x,y) = mxy/(β + y)</b></summary>

$$
P(x,y)=\frac{mxy}{\beta+y}
=\underbrace{\frac{m}{\beta}}_{\text{basic coefficient}}
\underbrace{xy}_{\text{encounters}}
\underbrace{\frac{1}{1+y/\beta}}_{\text{interference factor}}.
$$

### Step 1 — Mass-action Predation

Start with a simple well-mixed model:

$$
P_0(x,y)=axy,\qquad a>0.
$$

**Why xy?** Feeding requires encounters between prey and predators. In a well-mixed area of fixed size, assume the potential encounter rate is proportional to the product of both densities.

- Doubling prey density doubles the potential encounter rate.
- Doubling predator density also doubles it.
- Doubling both densities multiplies it by four.

![Potential prey and predator pairs](figures/mass-action-pairs.svg)

*Illustration: three prey and two predators give six potential pairs, whereas six prey and two predators give twelve. These pairs illustrate the product structure; they are not a count of successful feeding events.*

Per-capita intake in the mass-action model is

$$
\frac{P_0(x,y)}{y}=ax.
$$

This is the response used in the classical Lotka–Volterra model. But at fixed x, the average intake of one predator is independent of predator density.

**Even when there are more predators, individual feeding efficiency does not decrease.** We now introduce interference.

### Step 2 — Predator Interference Factor

Introduce a factor that decreases with predator density:

$$
H(y)=\frac{1}{1+y/\beta}=\frac{\beta}{\beta+y}.
$$

For $\beta>0$,

$$
H(0)=1,\qquad H(\beta)=\frac12,\qquad
H'(y)=-\frac{\beta}{(\beta+y)^2}<0,\qquad
\lim_{y\to\infty}H(y)=0.
$$

**Mathematical meaning:** More predators cause a larger reduction in baseline feeding efficiency.

**Ecological meaning:** Predators may compete for food, interfere with one another or occupy the same feeding space.

β controls the density scale. At y = β, 50% of baseline feeding efficiency remains. For β = 4:

| Predator density y | H(y) | Baseline feeding efficiency retained |
| ---: | ---: | ---: |
| 0 (limit) | 1 | 100% |
| 4 | 0.5 | 50% |
| 12 | 0.25 | 25% |
| 36 | 0.1 | 10% |

![Predator interference factor](figures/interference-factor.svg)

*Comparison for different values of $\beta$. Each curve starts at 1 and reaches 1/2 when $y=\beta$. This comparison concerns the normalized correction factor itself.*

### Step 3 — Saturating Predation

Multiply the basic consumption flux by the interference factor:

$$
P(x,y)=axyH(y)=axy\frac{\beta}{\beta+y}.
$$

Set $a=m/\beta$ to obtain the original response:

$$
P(x,y)=\frac{m}{\beta}xy\frac{\beta}{\beta+y}
=\boxed{\frac{mxy}{\beta+y}}.
$$

At fixed $x>0$, total intake no longer increases without bound as predator density increases. It approaches the saturation value $mx$. At $y=\beta$, $P(x,\beta)=mx/2$.

![Mass-action and saturating predation](figures/total-intake.svg)

*Teaching example: $x=10,\ m=2,\ \beta=4$. The mass-action model uses the same low-density feeding coefficient, $a=m/\beta=0.5$.*

### Step 4 — Total vs Per-capita Intake

The total and per-capita intake rates are

$$
P(x,y)=\frac{mxy}{\beta+y},\qquad
I(x,y)=\frac{P(x,y)}{y}=\frac{mx}{\beta+y}\quad(y>0).
$$

![Total and per-capita intake side by side](figures/intake-comparison.svg)

**Left:** Total intake increases and saturates. **Right:** Individual intake continuously decreases.

For $x=10,\ m=2,\ \beta=4$:

| Predator density $y$ | Total intake $P$ | Per-capita intake $I$ |
| ---: | ---: | ---: |
| 1 | 4 | 4 |
| 4 | 10 | 2.5 |
| 12 | 15 | 1.25 |
| 36 | 18 | 0.5 |
| Approaches infinity | Approaches 20 | Approaches 0 |

At fixed prey density, more predators increase total intake but decrease per-capita intake. Section 2.4 proves these properties using partial derivatives and limits.

### Summary of the construction

$$
axy
$$

Basic mass-action predation

↓ Add the interference factor

$$
axy\times\frac{1}{1+y/\beta}
$$

↓ Set a = m/β

$$
\boxed{P(x,y)=\frac{mxy}{\beta+y}}
$$

The saturating predation flux in the original model. This equivalent decomposition explains the mechanism.

</details>

<details>
<summary><b>③ Predator Growth — emxy/(β + y)</b></summary>

$$
eP(x,y)=\frac{emxy}{\beta+y}.
$$

*Detailed construction and teaching examples to be added.*

</details>

<details>
<summary><b>④ Predator Mortality — dy</b></summary>

$$
D(y)=dy.
$$

*Detailed construction and teaching examples to be added.*

</details>

## 2.3 Weak Allee Growth

Slide 2 states that when $\alpha k>1$, rare prey still grow without predators, and growth per individual first rises and then falls.

$$
f(x)=r(1-x/k)(1+\alpha x).
$$

**Result 1: Rare prey can still grow.** Without predators, $\dot x=xf(x)$. Since $f(0)=r>0$ and $f$ is continuous, $\dot x>0$ for sufficiently small positive $x$. In fact, $f(x)>0$ for all $0<x<k$. This differs from a strong Allee effect with a positive low-density extinction threshold.

<details>
<summary><b>Results 2 and 3: Why does per-capita growth first increase and then decrease when αk &gt; 1?</b></summary>

Expand the growth function:

$$
f(x)=r\left[1+\left(\alpha-\frac1k\right)x-\frac{\alpha}{k}x^2\right].
$$

The first and second derivatives are

$$
f'(x)=r\left(\alpha-\frac1k-\frac{2\alpha x}{k}\right),\qquad
f''(x)=-\frac{2r\alpha}{k}<0.
$$

Therefore,

$$
f'(0)>0\iff\alpha k>1.
$$

Setting $f'(x)=0$ gives the unique maximum:

$$
x_{\max}=\frac{k-1/\alpha}{2}.
$$

When $\alpha k>1$, $0<x_{\max}<k$. The derivative is positive for $0<x<x_{\max}$ and negative for $x>x_{\max}$.

When $\alpha k\le1$, $f'(x)<0$ for every $x>0$ (in the equality case, the slope is zero only at $x=0$). There is then no increasing low-density segment.

**Distinction:** $f(0)=r>0$ explains why rare prey can grow. The condition $\alpha k>1$ explains why per-capita growth initially increases with density. These are different mathematical results.

</details>

![Comparison of per-capita growth curves](figures/per-capita-growth.svg)

## 2.4 Predator Interference

Slide 2 states that crowding reduces each predator's intake, and that near the prey-only state, intake approaches $mk/\beta$.

$$
I(x,y)=\frac{mx}{\beta+y}.
$$

<details>
<summary><b>Result 1: Per-capita intake decreases (monotonicity proof)</b></summary>

Fix prey density $x>0$ and differentiate with respect to predator density:

$$
\frac{\partial I}{\partial y}=-\frac{mx}{(\beta+y)^2}<0.
$$

For total intake,

$$
\frac{\partial P}{\partial y}=\frac{mx\beta}{(\beta+y)^2}>0,\qquad
\frac{\partial^2 P}{\partial y^2}=-\frac{2mx\beta}{(\beta+y)^3}<0.
$$

Total intake increases with decreasing marginal gain; per-capita intake decreases. At fixed $x$,

$$
\lim_{y\to\infty}P(x,y)=mx,\qquad
\lim_{y\to\infty}I(x,y)=0.
$$

</details>

<details>
<summary><b>Result 2: The limiting intake near the prey-only state</b></summary>

Since $\beta>0$, when predators are rare,

$$
\lim_{y\to0^+}I(x,y)=\frac{mx}{\beta}.
$$

Without predators, positive prey populations approach carrying capacity $k$ (Section 2.2). As $x\to k$ and $y\to0^+$,

$$
\boxed{\lim_{\substack{x\to k\\y\to0^+}}I(x,y)=\frac{mk}{\beta}.}
$$

This is per-capita intake, not the predator net per-capita growth rate. The latter also includes conversion efficiency $e$ and mortality $d$, discussed in Slide 03.

</details>

![Per-capita intake decreases with crowding](figures/per-capita-intake.svg)

**Reference:** Slide 2 cites Ahrens, R. N. M., Walters, C. J., & Christensen, V. (2012). *Foraging arena theory*. Fish and Fisheries, 13(1), 41–59. [DOI: 10.1111/j.1467-2979.2011.00432.x](https://doi.org/10.1111/j.1467-2979.2011.00432.x).

The numerical values and plots are supplementary teaching illustrations, not numerical results from the group report. The model includes predator interference through the denominator, but no separate direct competition mortality term $-hy^2$.
