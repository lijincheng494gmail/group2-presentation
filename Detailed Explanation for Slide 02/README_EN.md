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

![Predator gain G = eP = emxy/(β+y)](equations/eq-033.svg)

The expression multiplies the feeding flux P(x,y), developed in the preceding section, by the conversion coefficient e. Its two components are the **predation flux** and **conversion efficiency**.

### Step 1 — Shared Predation Flux

We previously obtained the prey loss flux:

![P(x,y) = mxy/(β+y)](equations/eq-018.svg)

It represents prey density lost to consumption per unit time. For predators, the same feeding process provides resources for growth.

![Prey loss −P is converted into predator gain +eP](figures/conversion-flow.svg)

*The same feeding process causes prey loss and predator gain. The unconverted-resource branch illustrates a teaching example with common biomass units.*

The prey equation contains −P, while the predator equation contains +eP. This is a **coupling relationship** between the two ODEs. There are not two independent feeding processes; the same flux has different effects on the two populations.

### Step 2 — Conversion Efficiency

Why multiply by e?

Consumed prey cannot generally be converted into predators on a one-to-one numerical basis. For example, suppose both populations are measured in the same biomass units. Of 10 units of prey biomass consumed per unit time, 4 become new predator biomass.

![e = 4/10 = 0.4, G = eP = 4](equations/eq-034.svg)

![Biomass allocation at different conversion efficiencies](figures/conversion-efficiency.svg)

Fix prey loss at P = 10:

| Conversion efficiency e | Predator gain eP | Unconverted amount (common biomass units) |
| ---: | ---: | ---: |
| 0.2 | 2 | 8 |
| 0.4 | 4 | 6 |
| 0.8 | 8 | 2 |
| 1.0 | 10 | 0 |

**Mathematical meaning:** At fixed P, predator gain is proportional to e. Changing e changes the scale of the gain.

**Ecological meaning:** Part of the consumed resources may contribute to new biomass; the remainder may be used in metabolism or not assimilated.

The original model assumes e > 0, not necessarily e ≤ 1. If prey and predator densities have different units, e also performs unit conversion and its numerical value need not be below 1. The proportional allocation above assumes common biomass units.

### Step 3 — Constructing the Predator Growth Term

Follow the construction in ②:

1. Start with mass-action predation P₀(x,y) = axy.
2. Add conversion efficiency to obtain G₀(x,y) = eaxy.
3. Add the predator interference factor H(y) = 1/(1+y/β).
4. Set a = m/β to obtain the original model.

![Step-by-step construction of G(x,y) from mass action](equations/eq-035.svg)

The growth term introduces no separate feeding mechanism. It multiplies the original feeding flux by the conversion coefficient.

### Step 4 — Total vs Per-capita Growth

Here growth means the positive contribution from feeding alone, before mortality.

![Total predator gain G and per-capita gain G/y](equations/eq-036.svg)

![Total and per-capita predator gain](figures/predator-gain-comparison.svg)

*Fix x = 10, m = 2, β = 4 and e = 0.4. The total gain on the left increases and approaches emx; the per-capita gain on the right decreases as predator density increases.*

![Total gain approaches emx; per-capita gain approaches zero](equations/eq-037.svg)

Multiplication by the positive coefficient e preserves the shape and monotonicity of the original feeding response. It is a vertical scaling.

This is not yet the net predator growth rate. Natural mortality must also be subtracted.

</details>

<details>
<summary><b>④ Predator Mortality — dy</b></summary>

![Natural mortality flux D(y)=dy](equations/eq-020.svg)

This is the classical **Linear Mortality Model**.

### Step 1 — Why is mortality proportional to population density?

Assume every predator has the same constant instantaneous per-capita mortality rate d. The total mortality flux is the per-capita mortality rate multiplied by predator density.

![D(y)=dy; D(y)/y=d](equations/eq-038.svg)

Set d = 0.2:

| Predator density y | Per-capita mortality d | Total mortality flux dy |
| ---: | ---: | ---: |
| 50 | 0.2 | 10 |
| 100 | 0.2 | 20 |
| 200 | 0.2 | 40 |

![Linear mortality flux versus predator density](figures/linear-mortality.svg)

Doubling predator density doubles the total mortality flux, while instantaneous per-capita mortality remains d.

Note that d is an instantaneous rate per unit time, not the fraction that necessarily dies during a finite time interval.

### Step 2 — Exponential Decay

If prey are absent (x = 0), the feeding contribution vanishes and only mortality remains. We solve this equation by separation of variables.

![Separation of variables gives y(t)=y₀ exp(−dt)](equations/eq-039.svg)

Integration gives ln y = −dt + C. Substituting the initial condition y(0) = y₀ > 0 gives the analytical solution. Fix the initial predator density at y₀ = 100 and compare different mortality rates:

![Exponential decay at different mortality rates](figures/mortality-decay.svg)

| Mortality d | y(0) | y(5) | y(10) |
| ---: | ---: | ---: | ---: |
| 0.1 | 100 | 60.65 | 36.79 |
| 0.2 | 100 | 36.79 | 13.53 |
| 0.5 | 100 | 8.21 | 0.67 |
| 1.0 | 100 | 0.67 | 0.0045 |

A larger d produces faster decay in the absence of food. The mortality flux is linear in population density, while the population trajectory is exponential in time.

### Step 3 — Half-life

The half-life is the time needed for population density to fall to half its initial value. Set y(t₁/₂) = y₀/2 and take natural logarithms.

![Half-life t₁/₂ = ln(2)/d](equations/eq-040.svg)

| Mortality d | Half-life t₁/₂ |
| ---: | ---: |
| 0.1 | 6.931 |
| 0.2 | 3.466 |
| 0.5 | 1.386 |
| 1.0 | 0.693 |

Doubling mortality halves the half-life. The horizontal dashed line at y = 50 in the decay figure marks half of the initial density. Its intersection with each curve gives that curve's half-life.

For a strictly positive initial density, exponential decay remains positive at every finite time, but tends to zero in the long run.

![Finite-time positivity and convergence to zero](equations/eq-041.svg)

This illustrates the distinction between strict positivity and extinction. The calculation applies to the mortality-only subsystem without prey; the full coupled system also includes gain from feeding.

</details>


<details>
<summary><b>⑤ Combining Predator Growth and Mortality (Net Predator Growth) — eP − dy</b></summary>

The predator equation contains two competing mechanisms: gain through feeding and loss through natural mortality.

### Numerical Example

Use the preceding parameters x = 10, m = 2 and β = 4, and fix the current predator density at y = 4. This gives

![P(10,4)=10; net predator growth = 10e − 4d](equations/eq-042.svg)

For example, fix e = 0.4. The feeding contribution is 4 units. Compare three different mortality rates.

| Conversion e | Mortality d | Feeding gain eP | Mortality dy | Net growth dy/dt | Current trend |
| ---: | ---: | ---: | ---: | ---: | --- |
| 0.4 | 0.5 | 4 | 2 | +2 | Increases |
| 0.4 | 1.0 | 4 | 4 | 0 | Instantaneous balance |
| 0.4 | 1.5 | 4 | 6 | −2 | Decreases |
| 0.8 | 0.5 | 8 | 2 | +6 | Increases |

![Numerical comparison of predator gain and mortality](figures/net-growth.svg)

These are instantaneous rates at the stated population densities, not long-term predictions of the coupled system. An instantaneous dy/dt = 0 does not imply an equilibrium of the full system, because prey density may still change.

### Net Per-capita Growth Rate

Factor y out of the predator equation:

![Predator net growth and net per-capita growth](equations/eq-043.svg)

The term inside the parentheses is the net per-capita growth rate: per-capita gain from feeding minus per-capita natural mortality. This is the expression used on Slide 03 to derive the invasion threshold.

</details>

### Model Construction Summary

![Coupled prey growth, feeding, conversion and mortality](figures/model-construction.svg)

![Full coupled model: prey growth minus predation; converted gain minus mortality](equations/eq-044.svg)

| Mathematical component | Mechanism introduced |
| --- | --- |
| rx | Basic exponential growth |
| 1 − x/k | Resource limitation |
| 1 + αx | Positive density dependence (initial per-capita facilitation when αk > 1) |
| xy | Encounters between populations |
| 1/(1+y/β) | Predator interference |
| e | Conversion of consumed prey |
| dy | Linear natural mortality |

The two-dimensional nonlinear ODE combines these simple mathematical mechanisms. Sections 2.3 and 2.4 below prove the two statements on Slide 02 about weak Allee growth and predator interference.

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


## 2.5 Model Origins and Biological References

The **complete ODE and parameter definitions on this slide were supplied in Professor Haque's Project 3H (Version B), §1.1.1, Eq. (1.1)**. The following studies support particular ecological mechanisms or related models; **they do not all use the same complete system of equations**. For the research questions extracted from the recommended studies, see [Slide 00 — Research Ideas](../Detailed%20Explanation%20for%20Slide%2000/README_EN.md).

- **Weak Allee prey growth — Guin et al. (2023).** [*Influence of Allee effect on the spatiotemporal behavior of a diffusive predator–prey model with Crowley–Martin type response function*](https://doi.org/10.1038/s41598-023-28419-0), *Scientific Reports* **13**, 4710. Its commonly used prey growth expression is $Rx(1-x/K)(x-l)$. Under $R=r\alpha$, $K=k$, $l=-1/\alpha$, this is **algebraically identical** to the prey growth term $rx(1-x/k)(1+\alpha x)$ in our assigned model. This identifies a correspondence of the **prey growth term**, not of the full feeding response or spatial model.
- **Ecological foraging-arena interpretation — Ahrens, Walters & Christensen (2012).** [*Foraging arena theory*](https://doi.org/10.1111/j.1467-2979.2011.00432.x), *Fish and Fisheries* **13**, 41–59. Vulnerable and protected prey states and exchanges between them can limit trophic flow. The paper supports the **ecological interpretation**, not a direct derivation of our exact denominator.
- **Predator mutual interference — Beddington (1975).** [*Mutual Interference Between Parasites or Predators and its Effect on Searching Efficiency*](https://doi.org/10.2307/3866), *Journal of Animal Ecology* **44**, 331–340. A foundational study of how predator abundance can reduce searching efficiency.
- **Related predator-dependent models — Haque (2011).** [*A detailed study of the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2011.07.003), *Mathematical Biosciences* **234**, 1–16. This study includes predator competition but has a different prey growth law and full feeding denominator. Its results cannot be transferred to the assigned model without separate analysis.

**Assigned-manuscript note:** References [2] in the project brief lists a discrete-time foraging-arena model by Khan et al. and connects the assigned feeding response to that manuscript. Since its exact published or publicly accessible version has not been verified, we cite the brief without inventing a DOI or theorem. These additions are **literature notes only**; none of the original model explanations, equations, figures, or conclusions has been changed.
