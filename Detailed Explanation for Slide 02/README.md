[返回目录](../README.md) · **中文** · [English](README_EN.md)

# Slide 02 — 模型构建（Model Formulation）

> 对应 Presentation 第 2 页：Can predators establish? What happens if they do?

## 2.1 参数与变量（Parameters and Variables）

| 符号 | English | 数学及生态意义 |
| --- | --- | --- |
| t | Time | 时间 |
| x(t) | Prey density | 猎物密度，随时间变化的状态变量 |
| y(t) | Predator density | 捕食者密度，随时间变化的状态变量 |
| r | Intrinsic growth rate | 猎物在低密度、无捕食条件下的基础人均增长率 |
| k | Carrying capacity | 无捕食时的猎物环境容量 |
| α | Allee coefficient | 猎物正密度依赖的强度；αk&gt;1 时人均增长率在低密度区间上升 |
| m | Consumption rate parameter | 捕食强度参数；固定 x 时总捕食通量的饱和值为 mx |
| β | Interference scale | 干扰密度尺度；y=β 时总捕食通量达到饱和值的一半 |
| e | Conversion efficiency | 将猎物损失通量转换为捕食者增长通量的系数 |
| d | Predator mortality rate | 捕食者的单位时间自然死亡率 |

模型参数均为正，状态变量非负；讨论具有先升后降的人均增长曲线时采用 αk&gt;1。

## 2.2 数学方程构建（Mathematical Formulation）

原始模型：


![ẋ=xf(x)−(mxy)/(β+y),; ẏ=(emxy)/(β+y)−dy,; f(x)=r(1−x/k)(1+αx).](equations/eq-001.svg)


猎物自身增长，捕食使猎物减少；同一个捕食通量经 e 转换后促进捕食者增长，捕食者同时存在自然死亡。点击下面的公式入口展开详细解释。

<details>
<summary><b>① 猎物自身增长（Prey Growth）— A(x) = rx(1 − x/k)(1 + αx)</b></summary>


![A(x)=rx(1−(x)/(k))(1+αx).](equations/eq-002.svg)


### Step 1 — 指数增长（Exponential Growth）

只保留 rx，暂时不考虑捕食：


![ẋ=rx, x(t)=x_0e^(rt).](equations/eq-003.svg)


增长速度与当前种群密度成正比；每个个体平均贡献的增长率为 ẋ/x=r。若 r&gt;0，任何正初始状态都无限增长。模型尚未考虑资源限制。

**为什么叫指数增长？** 取 r = 1、x₀ = 1，每过一个单位时间，种群都乘以同一个倍数，约为 2.72。

| 时间 t | 猎物密度 x(t) |
| ---: | ---: |
| 0 | 1.00 |
| 1 | 2.72 |
| 2 | 7.39 |
| 3 | 20.09 |

![指数增长](figures/exponential-step-zh.svg)

没有环境资源限制，种群不会自行停在某个有限密度。

### Step 2 — 逻辑斯蒂增长（Logistic Growth）

在基础增长上乘以环境限制因子：


![ẋ=rx(1−(x)/(k)).](equations/eq-004.svg)


此时人均增长率变为 r(1−x/k)，随密度线性下降。因子 1−x/k 在 x=0 时等于 1，在 x=k 时等于 0，在 x&gt;k 时为负。

| 密度范围 | ẋ 的符号 | 无捕食时的变化 |
| --- | --- | --- |
| 0&lt;x&lt;k | 正 | 增长 |
| x=k | 零 | 保持环境容量 |
| x&gt;k | 负 | 减少 |

对任意 x₀&gt;0，解为


![x(t)=(k)/(1+(k/x_0−1)e^(−rt))⟶k.](equations/eq-005.svg)


![逻辑斯蒂增长](figures/logistic-step-zh.svg)

**加入 1 − x/k 改变了什么？** 原来人均增长率始终为 r；现在随密度线性下降。负密度依赖（Negative Density Dependence）引入了有限环境容量。

### Step 3 — 弱阿利效应增长（Weak Allee Growth）

继续乘以正密度依赖因子 1+αx：


![ẋ=rx(1−(x)/(k))(1+αx).](equations/eq-006.svg)


该因子在零密度时为 1，随密度增加而增加，可以表示低密度下的合作、繁殖或其他密度促进机制。

人均增长率成为


![f(x)=r(1−x/k)(1+αx).](equations/eq-007.svg)


当 αk&gt;1 时，低密度下正密度依赖超过环境限制的影响，使人均增长率先升后降。由于 1+αx&gt;0（x≥0），总增长的符号仍由 x(1−x/k) 决定：无捕食时，任意正初始猎物密度最终趋于 k，没有正的灭绝阈值。严格的导数证明见 2.3。

**数值演示：** r = 1、k = 10、α = 0.4。比较加入阿利因子前后的人均增长率：

| 猎物密度 x | Logistic | Weak Allee |
| ---: | ---: | ---: |
| 0（极限） | 1.00 | 1.00 |
| 1 | 0.90 | 1.26 |
| 4 | 0.60 | 1.56 |
| 8 | 0.20 | 0.84 |
| 10 | 0.00 | 0.00 |

![人均增长率对比](figures/per-capita-growth-zh.svg)

Logistic 从一开始就下降；Weak Allee 先升后降。两者都在 k 处为零，所以环境容量不变。

### 三种模型的图像对照

![三个增长模型的时间轨迹](figures/growth-trajectories-zh.svg)

*教学演示：r=1, k=10, α=0.4, x₀=1。横轴为时间，纵轴为猎物密度。指数与 Logistic 曲线为解析解，Weak Allee 曲线为 RK4 数值积分。*

![三种模型的人均增长率](figures/per-capita-growth-zh.svg)

*横轴为猎物密度，纵轴为人均增长率。指数模型为常数，Logistic 线性下降，Weak Allee 在低密度先升后降。*

| 逐步加入的部分 | 新引入的数学性质 |
| --- | --- |
| rx | 指数增长；人均增长率为常数 |
| 1−x/k | 负密度依赖与有限环境容量 |
| 1+αx | 正密度依赖；αk&gt;1 时低密度人均增长率上升 |

</details>

<details>
<summary><b>② 捕食造成的猎物损失（Predation Flux）— P(x,y) = mxy/(β + y)</b></summary>


![P(x,y)=(mxy)/(β+y)=(m)/(β)xy(1)/(1+y/β).](equations/eq-008.svg)


### Step 1 — 质量作用捕食（Mass-action Predation）

从简单的均匀混合模型开始：


![P_0(x,y)=axy, a&gt;0.](equations/eq-009.svg)


**为什么是 xy？** 捕食行为需要猎物与捕食者相遇。在简单的均匀混合、固定面积假设下，潜在相遇机会与两个种群密度的乘积成正比。

- 猎物密度翻倍，相遇机会翻倍。
- 捕食者密度翻倍，相遇机会翻倍。
- 两个种群密度同时翻倍，相遇机会变为四倍。

![潜在猎物与捕食者配对](figures/mass-action-pairs-zh.svg)

*示意：3 个猎物与 2 个捕食者有 6 种潜在配对，6 个猎物与 2 个捕食者有 12 种。配对只是解释乘积形式，并非每次相遇都会发生捕食。*

质量作用模型的人均捕食量为


![(P_0(x,y))/(y)=ax.](equations/eq-010.svg)


这就是经典 Lotka–Volterra 模型采用的捕食机制。但它有一个特点：固定 x 时，个体平均捕食量完全不受捕食者数量影响。

**即使捕食者越来越多，也不会发生个体捕食效率下降。** 接下来引入干扰因子。

### Step 2 — 捕食者干扰因子（Predator Interference Factor）

引入一个随捕食者密度下降的修正因子：


![H(y)=(1)/(1+y/β)=(β)/(β+y).](equations/eq-011.svg)


对 β&gt;0，有


![H(0)=1, H(β)=(1)/(2), H'(y)=−(β)/((β+y)^(2))&lt;0, lim_y→∞H(y)=0.](equations/eq-012.svg)


**数学意义：** 捕食者越多，对基础捕食效率的折减越大。

**生态意义：** 捕食者可能争夺食物、相互干扰或占用彼此的捕食空间。

β 决定干扰发生的密度尺度。特别地，当 y = β 时，基础捕食效率剩下 50%。例如 β = 4：

| 捕食者密度 y | H(y) | 保留的基础捕食效率 |
| ---: | ---: | ---: |
| 0（极限） | 1 | 100% |
| 4 | 0.5 | 50% |
| 12 | 0.25 | 25% |
| 36 | 0.1 | 10% |

![捕食者干扰因子](figures/interference-factor-zh.svg)

*比较不同 β 值；曲线始终从 1 开始，并在 y=β 处降到 1/2。此处比较的是归一化修正因子本身。*

### Step 3 — 饱和捕食（Saturating Predation）

把基础捕食通量乘以干扰修正因子：


![P(x,y)=axyH(y)=axy(β)/(β+y).](equations/eq-013.svg)


令基础捕食系数 a=m/β，即得到原始模型：


![P(x,y)=(m)/(β)xy(β)/(β+y)=(mxy)/(β+y).](equations/eq-014.svg)


固定 x&gt;0，总捕食通量不再随 y 线性无限增长，而是趋于饱和值 mx。当 y=β 时，P(x,β)=mx/2。

![质量作用捕食与饱和捕食对照](figures/total-intake-zh.svg)

*教学演示：固定 x=10, m=2, β=4，基础模型取相同的低密度捕食系数 a=m/β=0.5。虚线标出的饱和值是 mx；在这组数值中，mx = 2 × 10 = 20。*

### Step 4 — 总捕食量与个体捕食量（Total vs Per-capita Intake）

总捕食量和每个捕食者的平均捕食量分别为


![P(x,y)=(mxy)/(β+y), I(x,y)=(P(x,y))/(y)=(mx)/(β+y) (y&gt;0).](equations/eq-015.svg)


![总捕食量与个体捕食量并排对比](figures/intake-comparison-zh.svg)

**左图：** 总捕食量增加，但趋于饱和。**右图：** 个体平均捕食量持续下降。

在 x=10, m=2, β=4 的教学例子中：

| 捕食者密度 y | 总捕食量 P | 个体平均捕食量 I |
| ---: | ---: | ---: |
| 1 | 4 | 4 |
| 4 | 10 | 2.5 |
| 12 | 15 | 1.25 |
| 36 | 18 | 0.5 |
| 趋于无穷 | 趋于 20 | 趋于 0 |

固定猎物密度时，更多捕食者可以增加总捕食量，但个体平均捕食量持续下降。严格的偏导与极限证明见 2.4。

### 公式构建总结


![axy](equations/eq-016.svg)


基础质量作用捕食

↓ 加入干扰修正因子


![axy×(1)/(1+y/β)](equations/eq-017.svg)


↓ 令 a = m/β


![P(x,y)=(mxy)/(β+y)](equations/eq-018.svg)


得到原模型的饱和捕食通量。以上是原方程的等价分解和教学构建。

</details>

<details>
<summary><b>③ 捕食带来的捕食者增长（Predator Growth）— emxy/(β + y)</b></summary>


![eP(x,y)=(emxy)/(β+y).](equations/eq-019.svg)


*详细构建与教学演示待补充。*

</details>

<details>
<summary><b>④ 捕食者自然死亡（Predator Mortality）— dy</b></summary>


![D(y)=dy.](equations/eq-020.svg)


*详细构建与教学演示待补充。*

</details>

## 2.3 弱阿利效应增长（Weak Allee Growth）

Slide 2 的陈述：在 αk&gt;1 时，无捕食的稀少猎物仍能增长，人均增长率先升后降。


![f(x)=r(1−x/k)(1+αx).](equations/eq-007.svg)


**结论 1：稀少猎物仍然能够增长。** 无捕食时 ẋ=xf(x)。由于 f(0)=r&gt;0 且 f 连续，对于足够小的 x&gt;0 有 ẋ&gt;0。事实上，对所有 0&lt;x&lt;k 都有 f(x)&gt;0。这与强阿利效应中的低密度灭绝阈值不同。

<details>
<summary><b>结论 2、3：为什么 αk &gt; 1 时，人均增长率先升后降？（完整推导）</b></summary>

展开：


![f(x)=r(1+(α−(1)/(k))x−(α)/(k)x^(2)).](equations/eq-021.svg)


求一阶和二阶导数：


![f'(x)=r(α−(1)/(k)−(2αx)/(k)), f''(x)=−(2rα)/(k)&lt;0.](equations/eq-022.svg)


因此


![f'(0)&gt;0⇔αk&gt;1.](equations/eq-023.svg)


令 f'(x)=0 得到唯一极大值点：


![x_max=(k−1/α)/(2).](equations/eq-024.svg)


当 αk&gt;1 时，0&lt;x_max&lt;k。在 0&lt;x&lt;x_max 时 f'(x)&gt;0；在 x&gt;x_max 时 f'(x)&lt;0。

若 αk≤1，则 f'(x)&lt;0 对所有 x&gt;0 成立（等号情形仅在 x=0 有零斜率）。此时没有低密度人均增长率上升区间。

**注意：** f(0)=r&gt;0 说明稀少猎物仍能增长；αk&gt;1 说明人均增长率在低密度下上升。这是两个不同的数学结论。

</details>

![人均增长率比较](figures/per-capita-growth-zh.svg)

## 2.4 捕食者干扰（Predator Interference）

Slide 2 的陈述：捕食者越拥挤，个体捕食量越少；接近猎物独存状态时，个体捕食量趋于 mk/β。


![I(x,y)=(mx)/(β+y).](equations/eq-025.svg)


<details>
<summary><b>结论 1：个体捕食量下降（单调性证明）</b></summary>

固定猎物密度 x&gt;0，对 y 求偏导：


![(∂I)/(∂y)=−(mx)/((β+y)^(2))&lt;0.](equations/eq-026.svg)


另一方面，总捕食通量的变化为


![(∂P)/(∂y)=(mxβ)/((β+y)^(2))&gt;0, (∂^(2)P)/(∂y^(2))=−(2mxβ)/((β+y)^(3))&lt;0.](equations/eq-027.svg)


总捕食量增加但边际增量递减；个体平均捕食量下降。固定 x 时，


![lim_y→∞P(x,y)=mx, lim_y→∞I(x,y)=0.](equations/eq-028.svg)


</details>

<details>
<summary><b>结论 2：猎物独存状态附近的极限</b></summary>

在捕食者稀少的条件下，由 β&gt;0：


![lim_y→0^(+)I(x,y)=(mx)/(β).](equations/eq-029.svg)


没有捕食者时，正的猎物种群趋于环境容量 k（见 2.2）。接近该状态即 x→k, y→0^(+)，所以


![lim_x→k; y→0^(+)I(x,y)=(mk)/(β).](equations/eq-030.svg)


这是个体捕食量，不是捕食者人均净增长率。后者还要考虑转化系数 e 和死亡率 d，将在 Slide 03 讨论。

</details>

![个体捕食量随密度下降](figures/per-capita-intake-zh.svg)

**参考文献：** Slide 2 引用 Ahrens, R. N. M., Walters, C. J., & Christensen, V. (2012). *Foraging arena theory*. Fish and Fisheries, 13(1), 41–59. [DOI: 10.1111/j.1467-2979.2011.00432.x](https://doi.org/10.1111/j.1467-2979.2011.00432.x)。

以上数值和图像均为补充教学演示，不是原报告的数值实验。模型含分母中的捕食者干扰，不含额外的直接竞争死亡项 −hy²。
