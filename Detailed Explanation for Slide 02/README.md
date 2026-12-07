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
<summary><b>③ 捕食带来的捕食者增长（Predator Growth） — emxy/(β + y)</b></summary>

![捕食者增长 G = eP = emxy/(β+y)](equations/eq-033.svg)

这个公式只需要在前面建立的捕食通量 P(x,y) 上乘以转化系数 e。两部分分别代表 **捕食通量（Predation Flux）** 和 **转化效率（Conversion Efficiency）**。

### Step 1 — 共享捕食通量（Shared Predation Flux）

前面我们已经建立了猎物被捕食而损失的通量：

![P(x,y) = mxy/(β+y)](equations/eq-018.svg)

它表示单位时间内由于捕食而损失的猎物密度。对于捕食者而言，同一次捕食过程又提供了自身增长的资源。

![猎物损失 −P 经捕食转化产生捕食者增长 +eP](figures/conversion-flow-zh.svg)

*同一个捕食过程同时造成猎物损失与捕食者增长。图中未转化资源的含义采用相同生物量单位的教学情景。*

因此，猎物方程包含 −P，捕食者方程包含 +eP。这是两个常微分方程之间的**耦合关系（Coupling Relationship）**。不是两个互不相关的捕食项，而是同一个通量在两个种群中产生不同效果。

### Step 2 — 转化效率（Conversion Efficiency）

为什么需要乘以 e？

被消耗的猎物并不能直接按照一比一的数量关系转换为捕食者。例如，假设两个种群采用相同生物量单位，捕食者每单位时间消耗 10 单位猎物生物量，其中 4 单位转化为捕食者新增生物量。

![e = 4/10 = 0.4, G = eP = 4](equations/eq-034.svg)

![不同转化效率下的生物量分配](figures/conversion-efficiency-zh.svg)

固定猎物损失通量 P = 10：

| 转化效率 e | 捕食带来的增长 eP | 未转化量（相同生物量单位） |
| ---: | ---: | ---: |
| 0.2 | 2 | 8 |
| 0.4 | 4 | 6 |
| 0.8 | 8 | 2 |
| 1.0 | 10 | 0 |

**数学意义：** 固定 P 时，捕食增长与 e 成正比。改变 e 只改变增长通量的尺度。

**生态意义：** 一部分摄入的资源可用于新增生物量，另一部分可能用于代谢或未被同化。

注意：原模型要求 e > 0，并未规定 e ≤ 1。若 x、y 使用不同的种群密度单位，e 还包含单位转换的作用，其数值不一定小于 1。上述比例分配只是同一生物量单位下的教学示例。

### Step 3 — 从基础模型构建捕食者增长项

沿用 ② 中的构建过程：

1. 基础质量作用捕食 P₀(x,y) = axy。
2. 加入转化系数，得到基础捕食者增长 G₀(x,y) = eaxy。
3. 加入捕食者干扰修正因子 H(y) = 1/(1+y/β)。
4. 令 a = m/β，得到原始模型。

![从质量作用捕食逐步构建 G(x,y)](equations/eq-035.svg)

捕食者增长项没有引入另一套捕食机制，而是将原有捕食通量乘以转化系数。

### Step 4 — 总增长与人均增长（Total vs Per-capita Growth）

这里的“增长”仅指通过捕食获得的正贡献，暂时不考虑死亡。

![捕食贡献 G 与人均捕食贡献 G/y](equations/eq-036.svg)

![捕食者总增长与人均增长并排对比](figures/predator-gain-comparison-zh.svg)

*固定 x = 10、m = 2、β = 4、e = 0.4。左图总增长随捕食者密度增加而趋于 emx；右图人均增长随捕食者密度增加而下降。*

![总增长饱和值 emx；人均增长趋于零](equations/eq-037.svg)

与原来的捕食通量相比，乘以正数 e 不改变函数的单调性，只改变纵向尺度（Vertical Scaling）。

这还不是捕食者的净增长率（Net Growth Rate）：是否真正增长，还要扣除下一部分的自然死亡项。

</details>

<details>
<summary><b>④ 捕食者自然死亡（Predator Mortality） — dy</b></summary>

![自然死亡通量 D(y)=dy](equations/eq-020.svg)

这是经典的**线性死亡模型（Linear Mortality Model）**。

### Step 1 — 为什么死亡通量与种群密度成正比？

假设每个捕食者具有相同且恒定的瞬时人均死亡率 d。整个种群的死亡通量就是人均死亡率乘以种群密度。

![D(y)=dy；D(y)/y=d](equations/eq-038.svg)

取 d = 0.2：

| 捕食者密度 y | 人均死亡率 d | 总死亡通量 dy |
| ---: | ---: | ---: |
| 50 | 0.2 | 10 |
| 100 | 0.2 | 20 |
| 200 | 0.2 | 40 |

![线性死亡通量随捕食者密度增长](figures/linear-mortality-zh.svg)

种群密度翻倍，总死亡通量也翻倍，但瞬时人均死亡率仍然是 d。

注意：d 是单位时间的瞬时死亡率，而不是某个有限时间区间内必然死亡的比例。

### Step 2 — 指数衰减（Exponential Decay）

如果完全没有猎物（x = 0），捕食增长为零，只剩自然死亡。此时可以使用分离变量法（Separation of Variables）直接求解。

![分离变量得到 y(t)=y₀ exp(−dt)](equations/eq-039.svg)

积分后得到 ln y = −dt + C，代入初始条件 y(0) = y₀ > 0，便得到解析解。固定初始捕食者密度 y₀ = 100，比较不同死亡率：

![不同死亡率下的指数衰减曲线](figures/mortality-decay-zh.svg)

| 死亡率 d | y(0) | y(5) | y(10) |
| ---: | ---: | ---: | ---: |
| 0.1 | 100 | 60.65 | 36.79 |
| 0.2 | 100 | 36.79 | 13.53 |
| 0.5 | 100 | 8.21 | 0.67 |
| 1.0 | 100 | 0.67 | 0.0045 |

d 越大，无食物时的种群衰减越快。注意这里的死亡通量是线性函数，但随时间变化的种群密度是指数函数。

### Step 3 — 半衰期（Half-life）

半衰期指种群密度下降到初始值一半所需的时间。令 y(t₁/₂) = y₀/2，然后取自然对数。

![半衰期 t₁/₂ = ln(2)/d](equations/eq-040.svg)

| 死亡率 d | 半衰期 t₁/₂ |
| ---: | ---: |
| 0.1 | 6.931 |
| 0.2 | 3.466 |
| 0.5 | 1.386 |
| 1.0 | 0.693 |

死亡率翻倍，半衰期减半。在指数衰减图中，水平虚线 y = 50 标记了初始密度的一半，曲线与虚线的交点对应各自半衰期。

对于任何有限时间，只要初始种群严格为正，指数衰减的种群仍为正；但是长时间极限为零。

![有限时间正性与长期趋零](equations/eq-041.svg)

这正好连接了严格正性（Strict Positivity）与灭绝（Extinction）的区别。以上讨论仅针对无猎物的死亡子系统；完整耦合系统还要考虑捕食增长。

</details>


<details>
<summary><b>⑤ 捕食者增长与死亡的结合（Net Predator Growth）— eP − dy</b></summary>

捕食者方程包含两个相互竞争的机制：通过捕食获得增长，以及由于自然死亡而减少。

### 数值演示（Numerical Example）

仍使用前面的参数 x = 10、m = 2、β = 4，并固定当前捕食者密度 y = 4。由此得到：

![P(10,4)=10，捕食者净增长 = 10e − 4d](equations/eq-042.svg)

例如固定 e = 0.4，捕食贡献为 4 单位。现在比较三个不同死亡率。

| 转化效率 e | 死亡率 d | 捕食增长 eP | 自然死亡 dy | 净增长 dy/dt | 当前趋势 |
| ---: | ---: | ---: | ---: | ---: | --- |
| 0.4 | 0.5 | 4 | 2 | +2 | 增长 |
| 0.4 | 1.0 | 4 | 4 | 0 | 瞬时平衡 |
| 0.4 | 1.5 | 4 | 6 | −2 | 减少 |
| 0.8 | 0.5 | 8 | 2 | +6 | 增长 |

![捕食增长与自然死亡的数值对比](figures/net-growth-zh.svg)

这些是当前状态下的瞬时变化率，不是完整耦合系统的长期预测。瞬时 dy/dt = 0 也并不保证整个系统处在平衡点，因为猎物仍可能变化。

### 人均净增长率（Net Per-capita Growth Rate）

将捕食者方程提取公因子 y：

![捕食者净增长及人均净增长率](equations/eq-043.svg)

括号内的量是捕食者的**人均净增长率**：个体捕食带来的增长减去人均自然死亡率。这正是 Slide 03 推导捕食者入侵阈值所使用的公式。

</details>

### 整体模型的构建总结（Model Construction Summary）

![猎物增长、捕食损失、捕食转化与自然死亡的整体耦合图](figures/model-construction-zh.svg)

![完整模型：猎物增长减捕食；捕食者转化增长减死亡](equations/eq-044.svg)

| 数学组成部分 | 引入的机制 |
| --- | --- |
| rx | 基础指数增长 |
| 1 − x/k | 环境资源限制 |
| 1 + αx | 正密度依赖（当 αk > 1 时产生低密度人均促进） |
| xy | 种群相遇 |
| 1/(1+y/β) | 捕食者干扰 |
| e | 捕食转化 |
| dy | 线性自然死亡 |

完整的二维非线性 ODE 是这些数学机制的组合。以下 2.3 和 2.4 再证明 Slide 02 中关于弱阿利效应与捕食者干扰的两个陈述。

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


## 2.5 模型来源与相关文献（Model Origins and Biological References）

本页的**完整 ODE 与参数定义直接来自 Mainul 提供的 Project 3H (Version B)，§1.1.1, Eq. (1.1)**。下面文献分别提供生态机制及相关模型的研究背景，**并不意味着各篇论文都采用了本页完全相同的两条方程**。关于从指定论文提炼出的整体研究问题，见 [Slide 00 — Research Ideas](../Detailed%20Explanation%20for%20Slide%2000/README.md)。

- **弱阿利效应的增长项 — Guin et al. (2023).** [*Influence of Allee effect on the spatiotemporal behavior of a diffusive predator–prey model with Crowley–Martin type response function*](https://doi.org/10.1038/s41598-023-28419-0), *Scientific Reports* **13**, 4710。其常见猎物增长项可写为 $Rx(1-x/K)(x-l)$；令 $R=r\alpha$, $K=k$, $l=-1/\alpha$，便与本页的 $rx(1-x/k)(1+\alpha x)$ **代数等价**。对应的是**增长项**，不是完整的摄食函数或空间扩散模型。
- **Foraging-arena 的生态机制 — Ahrens, Walters & Christensen (2012).** [*Foraging arena theory*](https://doi.org/10.1111/j.1467-2979.2011.00432.x), *Fish and Fisheries* **13**, 41–59。讨论猎物脆弱／受保护状态及其交换如何限制捕食流量，支持本页的觅食机制解释；**不是本模型精确分母的直接公式来源**。
- **捕食者相互干扰 — Beddington (1975).** [*Mutual Interference Between Parasites or Predators and its Effect on Searching Efficiency*](https://doi.org/10.2307/3866), *Journal of Animal Ecology* **44**, 331–340。说明搜索效率可能随捕食者密度增加而下降，是捕食者干扰的经典研究背景。
- **相关捕食模型与动力学 — Haque (2011).** [*A detailed study of the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2011.07.003), *Mathematical Biosciences* **234**, 1–16。研究含捕食者竞争的相关模型，但其猎物增长律和完整摄食分母与本页不同，不应直接将其结果当作本模型的定理。

**指定手稿说明：** Project Brief 的 References [2] 还列出 Khan et al. 的离散时间 Foraging-arena 手稿，并将本页摄食响应的模型来源联系到该手稿；由于确切公开版本尚未核实，这里依据任务书标注，不补写未经确认的 DOI 或具体定理。以上是文献补充，**本页原有模型、教学图、计算与结论没有调整**。
