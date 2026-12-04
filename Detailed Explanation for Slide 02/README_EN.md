[Back to contents](../README.md) · [中文](README.md) · **English**

# Slide 02 — Model Formulation

> Presentation Slide 2: Can predators establish? What happens if they do?

## 2.1 Parameters and Variables

| Symbol | Name | Mathematical and ecological meaning |
| --- | --- | --- |
| t | Time | Time |
| x(t) | Prey density | Time-dependent prey state |
| y(t) | Predator density | Time-dependent predator state |
| r | Intrinsic growth rate | Baseline per-capita prey growth at low density without predators |
| k | Carrying capacity | Prey carrying capacity without predators |
| α | Allee coefficient | Strength of positive density dependence; per-capita growth initially increases when αk&gt;1 |
| m | Consumption rate parameter | Consumption scale; total predation approaches mx at fixed x |
| β | Interference scale | Density scale; at y=β, total predation reaches half its saturation value |
| e | Conversion efficiency | Converts prey loss flux into predator growth flux |
| d | Predator mortality rate | Natural per-capita predator mortality per unit time |

All parameters are positive, and both state variables are nonnegative. We assume αk&gt;1 when discussing the initially increasing and subsequently decreasing per-capita growth curve.

## 2.2 Mathematical Formulation

The original model is


![ẋ=xf(x)−(mxy)/(β+y),; ẏ=(emxy)/(β+y)−dy,; f(x)=r(1−x/k)(1+αx).](equations/eq-001.svg)


Prey grow in the absence of predation. Consumption removes prey and contributes to predator growth after conversion by e. Predators also experience natural mortality. Expand each formula below for its explanation.

<details>
<summary><b>① Prey Growth — A(x) = rx(1 − x/k)(1 + αx)</b></summary>


![A(x)=rx(1−(x)/(k))(1+αx).](equations/eq-031.svg)


### Step 1 — Exponential Growth

Keep only rx, without predation:


![ẋ=rx, x(t)=x_0e^(rt).](equations/eq-003.svg)


The growth rate is proportional to the current population density. Per-capita growth is constant, ẋ/x=r. When r&gt;0, every positive initial population grows without bound. The model does not yet include resource limitation.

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


![ẋ=rx(1−(x)/(k)).](equations/eq-004.svg)


Per-capita growth becomes r(1−x/k) and decreases linearly with density. The factor 1−x/k equals 1 at zero density, equals zero at carrying capacity, and is negative above carrying capacity.

| Density range | Sign of ẋ | Change without predators |
| --- | --- | --- |
| 0&lt;x&lt;k | Positive | Increases |
| x=k | Zero | Remains at carrying capacity |
| x&gt;k | Negative | Decreases |

For any x₀&gt;0, the solution is


![x(t)=(k)/(1+(k/x_0−1)e^(−rt))⟶k.](equations/eq-005.svg)


![Logistic growth](figures/logistic-step.svg)

**What changes when we add 1 − x/k?** Per-capita growth is no longer constant: it decreases linearly with density. This negative density dependence introduces a finite carrying capacity.

### Step 3 — Weak Allee Growth

Add a positive density-dependent factor, 1+αx:


![ẋ=rx(1−(x)/(k))(1+αx).](equations/eq-006.svg)


This factor equals 1 at zero density and increases with density. It can represent cooperation, reproduction or other mechanisms through which individuals benefit from an increase in population density.

Per-capita growth becomes


![f(x)=r(1−x/k)(1+αx).](equations/eq-007.svg)


When αk&gt;1, positive density dependence dominates resource limitation at low density, so per-capita growth first increases and then decreases. Since 1+αx&gt;0 for x≥0, the sign of total growth is still determined by x(1−x/k). Without predators, every positive initial prey population approaches k, with no positive extinction threshold. Section 2.3 provides the derivative calculation.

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

*Teaching example: r=1, k=10, α=0.4, x₀=1. The horizontal axis is time and the vertical axis is prey density. Exponential and logistic trajectories are analytical solutions; the Weak Allee trajectory uses RK4 numerical integration.*

![Per-capita growth rates of the three models](figures/per-capita-growth.svg)

*Prey density is on the horizontal axis. Exponential growth has a constant per-capita rate; logistic growth has a decreasing linear rate; weak Allee growth initially increases and then decreases.*

| Factor added | New mathematical property |
| --- | --- |
| rx | Exponential growth; constant per-capita rate |
| 1−x/k | Negative density dependence and finite carrying capacity |
| 1+αx | Positive density dependence; increasing low-density per-capita growth when αk&gt;1 |

</details>

<details>
<summary><b>② Predation Flux — P(x,y) = mxy/(β + y)</b></summary>


![P(x,y)=(mxy)/(β+y)=(m)/(β)xy(1)/(1+y/β).](equations/eq-032.svg)


### Step 1 — Mass-action Predation

Start with a simple well-mixed model:


![P_0(x,y)=axy, a&gt;0.](equations/eq-009.svg)


**Why xy?** Feeding requires encounters between prey and predators. In a well-mixed area of fixed size, assume the potential encounter rate is proportional to the product of both densities.

- Doubling prey density doubles the potential encounter rate.
- Doubling predator density also doubles it.
- Doubling both densities multiplies it by four.

![Potential prey and predator pairs](figures/mass-action-pairs.svg)

*Illustration: three prey and two predators give six potential pairs, whereas six prey and two predators give twelve. These pairs illustrate the product structure; they are not a count of successful feeding events.*

Per-capita intake in the mass-action model is


![(P_0(x,y))/(y)=ax.](equations/eq-010.svg)


This is the response used in the classical Lotka–Volterra model. But at fixed x, the average intake of one predator is independent of predator density.

**Even when there are more predators, individual feeding efficiency does not decrease.** We now introduce interference.

### Step 2 — Predator Interference Factor

Introduce a factor that decreases with predator density:


![H(y)=(1)/(1+y/β)=(β)/(β+y).](equations/eq-011.svg)


For β&gt;0,


![H(0)=1, H(β)=(1)/(2), H'(y)=−(β)/((β+y)^(2))&lt;0, lim_y→∞H(y)=0.](equations/eq-012.svg)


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

*Comparison for different values of β. Each curve starts at 1 and reaches 1/2 when y=β. This comparison concerns the normalized correction factor itself.*

### Step 3 — Saturating Predation

Multiply the basic consumption flux by the interference factor:


![P(x,y)=axyH(y)=axy(β)/(β+y).](equations/eq-013.svg)


Set a=m/β to obtain the original response:


![P(x,y)=(m)/(β)xy(β)/(β+y)=(mxy)/(β+y).](equations/eq-014.svg)


At fixed x&gt;0, total intake no longer increases without bound as predator density increases. It approaches the saturation value mx. At y=β, P(x,β)=mx/2.

![Mass-action and saturating predation](figures/total-intake.svg)

*Teaching example: x=10, m=2, β=4. The mass-action model uses the same low-density feeding coefficient, a=m/β=0.5. The saturation line denotes mx; in this example, mx = 2 × 10 = 20.*

### Step 4 — Total vs Per-capita Intake

The total and per-capita intake rates are


![P(x,y)=(mxy)/(β+y), I(x,y)=(P(x,y))/(y)=(mx)/(β+y) (y&gt;0).](equations/eq-015.svg)


![Total and per-capita intake side by side](figures/intake-comparison.svg)

**Left:** Total intake increases and saturates. **Right:** Individual intake continuously decreases.

For x=10, m=2, β=4:

| Predator density y | Total intake P | Per-capita intake I |
| ---: | ---: | ---: |
| 1 | 4 | 4 |
| 4 | 10 | 2.5 |
| 12 | 15 | 1.25 |
| 36 | 18 | 0.5 |
| Approaches infinity | Approaches 20 | Approaches 0 |

At fixed prey density, more predators increase total intake but decrease per-capita intake. Section 2.4 proves these properties using partial derivatives and limits.

### Summary of the construction


![axy](equations/eq-016.svg)


Basic mass-action predation

↓ Add the interference factor


![axy×(1)/(1+y/β)](equations/eq-017.svg)


↓ Set a = m/β


![P(x,y)=(mxy)/(β+y)](equations/eq-018.svg)


The saturating predation flux in the original model. This equivalent decomposition explains the mechanism.

</details>

<details>
<summary><b>③ Predator Growth — emxy/(β + y)</b></summary>


![eP(x,y)=(emxy)/(β+y).](equations/eq-019.svg)


*Detailed construction and teaching examples to be added.*

</details>

<details>
<summary><b>④ Predator Mortality — dy</b></summary>


![D(y)=dy.](equations/eq-020.svg)


*Detailed construction and teaching examples to be added.*

</details>

## 2.3 Weak Allee Growth

Slide 2 states that when αk&gt;1, rare prey still grow without predators, and growth per individual first rises and then falls.


![f(x)=r(1−x/k)(1+αx).](equations/eq-007.svg)


**Result 1: Rare prey can still grow.** Without predators, ẋ=xf(x). Since f(0)=r&gt;0 and f is continuous, ẋ&gt;0 for sufficiently small positive x. In fact, f(x)&gt;0 for all 0&lt;x&lt;k. This differs from a strong Allee effect with a positive low-density extinction threshold.

<details>
<summary><b>Results 2 and 3: Why does per-capita growth first increase and then decrease when αk &gt; 1?</b></summary>

Expand the growth function:


![f(x)=r(1+(α−(1)/(k))x−(α)/(k)x^(2)).](equations/eq-021.svg)


The first and second derivatives are


![f'(x)=r(α−(1)/(k)−(2αx)/(k)), f''(x)=−(2rα)/(k)&lt;0.](equations/eq-022.svg)


Therefore,


![f'(0)&gt;0⇔αk&gt;1.](equations/eq-023.svg)


Setting f'(x)=0 gives the unique maximum:


![x_max=(k−1/α)/(2).](equations/eq-024.svg)


When αk&gt;1, 0&lt;x_max&lt;k. The derivative is positive for 0&lt;x&lt;x_max and negative for x&gt;x_max.

When αk≤1, f'(x)&lt;0 for every x&gt;0 (in the equality case, the slope is zero only at x=0). There is then no increasing low-density segment.

**Distinction:** f(0)=r&gt;0 explains why rare prey can grow. The condition αk&gt;1 explains why per-capita growth initially increases with density. These are different mathematical results.

</details>

![Comparison of per-capita growth curves](figures/per-capita-growth.svg)

## 2.4 Predator Interference

Slide 2 states that crowding reduces each predator's intake, and that near the prey-only state, intake approaches mk/β.


![I(x,y)=(mx)/(β+y).](equations/eq-025.svg)


<details>
<summary><b>Result 1: Per-capita intake decreases (monotonicity proof)</b></summary>

Fix prey density x&gt;0 and differentiate with respect to predator density:


![(∂I)/(∂y)=−(mx)/((β+y)^(2))&lt;0.](equations/eq-026.svg)


For total intake,


![(∂P)/(∂y)=(mxβ)/((β+y)^(2))&gt;0, (∂^(2)P)/(∂y^(2))=−(2mxβ)/((β+y)^(3))&lt;0.](equations/eq-027.svg)


Total intake increases with decreasing marginal gain; per-capita intake decreases. At fixed x,


![lim_y→∞P(x,y)=mx, lim_y→∞I(x,y)=0.](equations/eq-028.svg)


</details>

<details>
<summary><b>Result 2: The limiting intake near the prey-only state</b></summary>

Since β&gt;0, when predators are rare,


![lim_y→0^(+)I(x,y)=(mx)/(β).](equations/eq-029.svg)


Without predators, positive prey populations approach carrying capacity k (Section 2.2). As x→k and y→0^(+),


![lim_x→k; y→0^(+)I(x,y)=(mk)/(β).](equations/eq-030.svg)


This is per-capita intake, not the predator net per-capita growth rate. The latter also includes conversion efficiency e and mortality d, discussed in Slide 03.

</details>

![Per-capita intake decreases with crowding](figures/per-capita-intake.svg)

**Reference:** Slide 2 cites Ahrens, R. N. M., Walters, C. J., & Christensen, V. (2012). *Foraging arena theory*. Fish and Fisheries, 13(1), 41–59. [DOI: 10.1111/j.1467-2979.2011.00432.x](https://doi.org/10.1111/j.1467-2979.2011.00432.x).

The numerical values and plots are supplementary teaching illustrations, not numerical results from the group report. The model includes predator interference through the denominator, but no separate direct competition mortality term −hy².
