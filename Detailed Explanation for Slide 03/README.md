[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 02](../Detailed%20Explanation%20for%20Slide%2002/README.md) · [下一页：Slide 04](../Detailed%20Explanation%20for%20Slide%2004/README.md)

# Slide 03 — 捕食者入侵、灭绝与持续生存

> One threshold for predator invasion and permanence

从边界平衡点和入侵增长率出发，得到捕食者灭绝与两种群一致持续生存的完整条件。

## 01 — Mathematical Questions（数学问题）

- 模型在种群灭绝边界上有哪些平衡点，各自表示什么？
- 少量捕食者进入猎物独存系统后，什么时候能够增长？
- 这个局部入侵条件，如何进一步给出所有正初始状态的灭绝或持续生存结论？

## 02 — Main Results（核心结果）

### Boundary Equilibria（边界平衡点）

猎物–捕食者模型在非负状态空间有两个边界平衡点：

![边界平衡点 E₀=(0,0) 和 E₁=(k,0)](equations/eq-005.svg)

在原点，Jacobian 及其两个特征值分别为：

![E₀ 处 Jacobian](equations/eq-014.svg)

即特征值为 $`r\gt 0`$ 和 $`-d\lt 0`$，故 **$`E_0`$ 是 Saddle（鞍点）**。在没有捕食者时，原系统限制于不变轴 $`y=0`$，化为

![\dot x=rx(1-x/k)(1+\alpha x).](equations/math-5faa79203b5d.svg)

对每个 $`x(0)\gt 0`$：在 $`0\lt x\lt k`$ 时 $`\dot x\gt 0`$，在 $`x\gt k`$ 时 $`\dot x\lt 0`$，因此

![\boxed{(x(t),0)\longrightarrow(k,0).}](equations/math-b72409c94322.svg)

这说明 $`E_1`$ 在猎物轴上吸引所有正的猎物初值；其在完整二维系统中的稳定性还取决于捕食者方向。

### Predator Invasion Threshold（捕食者入侵阈值）

对 $`y\gt 0`$，捕食者的人均净增长率为

![\frac{\dot y}{y}=\frac{emx}{\beta+y}-d.](equations/math-ff1f121f1b7c.svg)

在猎物独存状态 $`(x,y)\to(k,0)`$ 附近，其低密度极限为：

![捕食者入侵增长率的推导](equations/eq-032.svg)

由于 $`\beta\gt 0`$，该增长率的符号由 $`emk-d\beta`$ 决定：

| 参数条件 | 入侵特征值 $`\lambda_{\mathrm{inv}}`$ | 局部结果 |
|:---|:---:|:---|
| $`emk\lt d\beta`$ | $`\lt 0`$ | 稀少捕食者衰减 |
| $`emk=d\beta`$ | $`=0`$ | 非双曲临界状态 |
| $`emk\gt d\beta`$ | $`\gt 0`$ | 稀少捕食者增长 |

**关键区别：** 入侵增长率描述 $`E_1`$ 附近的**局部**行为；要推出从所有可行正初值出发的长期结论，还需要全局证明。

### Extinction vs Permanence（灭绝与持续生存）

**Extinction（灭绝）。** 若 $`emk\le d\beta`$，对任意 $`x_0\gt 0`$、$`y_0\ge0`$，都有

![(x(t),y(t))\longrightarrow(k,0).](equations/math-a40881a0ea0e.svg)

捕食者最终灭绝，猎物趋向环境容量。

**Uniform permanence（一致持续生存）。** 若 $`emk\gt d\beta`$，存在由参数决定、对所有严格正初值通用的 $`\varepsilon_x,\varepsilon_y\gt 0`$，使

![\begin{aligned} \liminf_{t\to\infty}x(t)&\ge\varepsilon_x,\\ \liminf_{t\to\infty}y(t)&\ge\varepsilon_y. \end{aligned}](equations/math-948df8299c2c.svg)

两种群长期远离灭绝边界。它们不一定收敛到一个平衡点，也可以持续振荡。

灭绝证明使用

![V(x,y)=x-k-k\ln(x/k)+y/e,](equations/math-78a86133e7a1.svg)

并沿原始模型的轨迹得到

![\dot V=-\frac r k(x-k)^2(1+\alpha x) +\frac{y(emk-d\beta-dy)}{e(\beta+y)}.](equations/math-56c973b98b8a.svg)

因此 $`emk\le d\beta`$ 时，除 $`E_1`$ 外 $`\dot V\lt 0`$，**临界等号也包含在灭绝结论中**。

对于 $`emk\gt d\beta`$，先用加权总量 $`W=ex+y`$ 建立统一最终上界，再通过低密度恢复与边界排斥性构造统一正下界。**$`\lambda_{\mathrm{inv}}\gt 0`$ 本身不能代替整个持续生存证明。**

## 03 — Literature & Mathematical Analysis（文献与数学分析）

每一步把调研文献与本模型的操作放在同一行。下方的具体数学说明保留中间推导与适用条件；文献提供方法，本模型的结论由对应计算和所链接的小组报告支撑。

### 3.1 · 边界平衡点与轴上动力学

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [M. Haque (2011), *A detailed study of the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2011.07.003)<br><br>§§3.1.1、3.2.1 先求边界平衡点，再代入 Jacobian。本文提供同类种群模型的分析顺序。 | 令 x=0 或 y=0，求得 E₀=(0,0)、E₁=(k,0)。在 E₀ 代入得特征值 r、−d；在 y=0 上用增长率符号证明 x(t)→k。 |

<details>
<summary><strong>具体数学说明：3.1 边界平衡点（Boundary Equilibria）</strong></summary>

> E₀ = (0,0) is a saddle. In the absence of predators, a positive prey population approaches E₁ = (k,0).

#### 3.1.1 边界平衡点的求解（Boundary Equilibria）

对于本模型，

![原始捕食者—猎物方程及 f(x)](equations/eq-001.svg)

所有参数为正。平衡点要求两个状态变量的导数同时为零：

![dx/dt = dy/dt = 0](equations/eq-002.svg)

**情况一：猎物轴（y = 0）。** 捕食者方程自动为零；猎物方程化为弱阿利增长模型。令其增长率为零：

![令 y = 0，求得 x = 0、k、−1/α](equations/eq-003.svg)

由于种群密度不能为负，排除负根 −1/α。

**情况二：捕食者轴（x = 0）。** 此时没有捕食增长。由于 d > 0，捕食者方程为零只可能发生在 y = 0。

![令 x = 0，则 dy/dt = −dy = 0，故 y = 0](equations/eq-004.svg)

因此，非负状态空间中恰有两个边界平衡点：

![E₀ = (0,0)，E₁ = (k,0)](equations/eq-005.svg)

![边界平衡点与内部平衡点的几何区别](figures/boundary-equilibria-zh.svg)

*E₀ 表示两个种群均不存在，E₁ 表示猎物独存。内部点 E* 仅用于说明共存平衡点的位置，并不表示所有参数下都存在共存平衡点。*

<details>
<summary><b>具体数学说明：平衡点的数学定义（Equilibrium Point）</b></summary>

对于二维自治微分方程，每一个状态 (x,y) 对应一个速度向量 (F(x,y),G(x,y))。平衡点是速度向量为零的状态：

![一般二维自治系统与平衡点条件](equations/eq-006.svg)

![普通状态与平衡状态的速度向量对比](figures/equilibrium-vector-zh.svg)

两个导数必须同时为零。若仅有猎物的瞬时变化率为零，而捕食者仍在变化，则整个系统并未达到平衡。

对于具有唯一解的自治系统，从平衡点出发的解将恒定在该点。但平衡点并不必然稳定：稳定性研究的是受到小扰动后，轨迹是否仍留在该点附近；渐近稳定性进一步要求轨迹返回该点。

</details>
<details>
<summary><b>具体数学说明：边界平衡点与共存平衡点（Boundary and Coexistence Equilibria）</b></summary>

由于种群密度非负，本模型的状态空间为：

![非负象限 Ω = [0,∞) × [0,∞)](equations/eq-007.svg)

| 平衡点类型 | 数学条件 | 生态意义 |
| --- | --- | --- |
| 边界平衡点（Boundary Equilibrium） | x = 0 或 y = 0 | 至少一个种群不存在 |
| 共存平衡点（Coexistence Equilibrium） | x > 0 且 y > 0 | 两个种群同时存在 |

边界平衡点属于状态空间的边界，严格正的共存平衡点位于内部。仅求解坐标轴上的方程不能确定内部平衡点的存在性或数量。

</details>

#### 3.1.2 原点 E₀ 的鞍点性质（Saddle Point）

**Slide 03 的结论：E₀ = (0,0) 是一个鞍点。**

对于本模型，Jacobian Matrix（雅可比矩阵）为：

![原始模型的完整 Jacobian 矩阵](equations/eq-008.svg)

<details>
<summary><b>具体数学说明：本模型 Jacobian 矩阵的完整推导（Jacobian Matrix）</b></summary>

定义两个右端函数 F、G，Jacobian 由其一阶偏导数组成：

![F、G 与 Jacobian 定义](equations/eq-009.svg)

**① 计算 F 对 x 的偏导数。** 固定 y，使用乘积求导法则（Product Rule）。捕食项关于 x 是线性的，其系数为 my/(β+y)。

![乘积求导法则与 Fₓ](equations/eq-010.svg)

**② 计算 F 对 y 的偏导数。** 猎物自身增长与 y 无关，对捕食项中的 y/(β+y) 使用商法则（Quotient Rule），再乘以 −mx。

![商法则与 Fᵧ](equations/eq-011.svg)

**③ 计算 G 对 x 的偏导数。** 固定 y，捕食增长关于 x 是线性的，死亡项与 x 无关，因此直接得到 Gₓ。

**④ 计算 G 对 y 的偏导数。** 复用上述商法则，将结果乘以 emx，再扣除死亡项的导数 d。

![Gₓ 与 Gᵧ](equations/eq-012.svg)

将四个偏导数分别放入矩阵的对应位置，即得到正文中的 Jacobian。

</details>

**Step 1 — 在原点计算 Jacobian**

将 Slide 03 的边界平衡点 E₀ = (0,0) 代入 Jacobian，并利用 Slide 02 的 f(0) = r。

![在原点计算四个偏导数](equations/eq-013.svg)

因此，

![J(E₀) = diag(r,−d)](equations/eq-014.svg)

**Step 2 — 计算特征值（Eigenvalues）**

求解特征方程 det(J(E₀) − λI) = 0：

![原点 Jacobian 的特征方程](equations/eq-015.svg)

由于 r、d 均为正，得到两个异号实特征值及其对应特征向量：

![λ₁ = r > 0、λ₂ = −d < 0 及两个特征向量](equations/eq-016.svg)

**Step 3 — 判定平衡点类型**

两个特征值均非零且符号相反。因此 E₀ 是双曲平衡点（Hyperbolic Equilibrium），根据双曲平衡点的线性化理论，它是一个鞍点（Saddle Point）。

![原点附近的局部鞍点结构](figures/saddle-quadrant-zh.svg)

*取 r = d = 1，绘制原点线性化系统在非负象限中的相图。橙色表示不稳定方向，蓝色表示稳定方向；曲线为该参数下线性化系统的轨迹。*

| 扰动方向 | 数学行为 | 生态意义 |
| --- | --- | --- |
| 猎物方向 | 指数增长方向 | 在无捕食条件下，稀少猎物能够自行增长 |
| 捕食者方向 | 指数衰减方向 | 没有猎物时，捕食者逐渐死亡 |

**结论：E₀ = (0,0) 是鞍点，且作为整体是不稳定的。**

<details>
<summary><b>具体数学说明：鞍点的数学性质（Saddle Point）</b></summary>

考虑最简单的二维线性系统，两个变量分别按指数增长和指数衰减规律变化：

![du/dt = u，dv/dt = −v 及其解析解](equations/eq-017.svg)

![线性鞍点完整平面相图](figures/saddle-full-plane-zh.svg)

*对于这个线性例子，uv 为常数。完整平面用于说明鞍点的几何结构，生态模型只考虑非负象限。*

取 u₀ = v₀ = 0.1：

| 时间 t | u(t) | v(t) |
| ---: | ---: | ---: |
| 0 | 0.1000 | 0.1000 |
| 1 | 0.2718 | 0.0368 |
| 2 | 0.7389 | 0.0135 |
| 3 | 2.0086 | 0.0050 |

沿 v 轴的扰动衰减，沿 u 轴的扰动增长。即使 v 分量逐渐趋于零，只要初始 u 分量非零，线性轨迹最终仍会远离原点。鞍点同时具有稳定与不稳定方向，因此它作为整体是不稳定的。

</details>
<details>
<summary><b>具体数学说明：线性化与 Jacobian 的数学原理（Linearisation）</b></summary>

对于一般非线性自治系统，在平衡点 E* = (x*,y*) 附近引入扰动 u、v。由于平衡点处两个右端函数均为零，一阶 Taylor 展开（Taylor Expansion）给出：

![平衡点附近扰动的一阶 Taylor 展开](equations/eq-018.svg)

这里的偏导数均在 E* 处计算；余项在二阶连续可微的条件下为二阶小量。写成矩阵形式：

![扰动方程的 Jacobian 矩阵形式](equations/eq-019.svg)

![Jacobian 四个元素的数学意义](figures/jacobian-meaning-zh.svg)

矩阵的行代表被影响的变化率，列代表发生扰动的状态变量。例如 Fᵧ 表示捕食者密度的微小变化对猎物变化速度的局部影响。

因此，线性化将复杂非线性系统在平衡点附近的运动近似为线性系统。对于双曲平衡点（全部特征值实部非零），线性化理论可以确定其局部动力学类型。原点的两个特征值分别为 r > 0 和 −d < 0，满足该条件。

</details>
<details>
<summary><b>具体数学说明：特征值与局部稳定性的关系（Eigenvalues and Local Stability）</b></summary>

对于线性系统，设 z 为扰动向量，v 为矩阵 J 的一个特征向量，λ 为对应特征值。沿该特征方向的解具有指数形式：

![线性系统、特征向量条件及指数形式的解](equations/eq-020.svg)

通过求导并利用特征向量关系，可直接验证：

![验证指数形式满足线性微分方程](equations/eq-021.svg)

![实特征值对扰动演化的影响](figures/eigenvalue-growth-zh.svg)

*初始扰动幅度为 1，对比三个实特征值对应的指数函数。*

| 实特征值 | 沿相应特征方向的扰动 |
| --- | --- |
| λ > 0 | 指数放大 |
| λ < 0 | 指数衰减 |
| λ = 0 | 在线性系统中沿该方向保持不变 |

对于复特征值，指数包络由其实部决定。零实部情形不能仅凭这一阶分析判断原非线性系统的稳定性。对于本模型的原点，异号实特征值已经足以确定鞍点性质。

</details>

#### 3.1.3 猎物独存状态的收敛性（Prey-only Dynamics）

**Slide 03 的结论：无捕食者时，任意正初始猎物种群趋于 E₁ = (k,0)。**

令 y = 0。由于捕食者轴向变化率为零，猎物轴保持不变。在这条轴上，原系统简化为：

![猎物独存的一维微分方程](equations/eq-022.svg)

对于所有 x > 0，rx 与 1 + αx 均为正。因此 h(x) 的符号完全由环境限制因子 1 − x/k 决定：

![猎物增长率的符号分类](equations/eq-023.svg)

![猎物独存模型的相线图](figures/prey-phase-line-zh.svg)

低于环境容量时，猎物密度单调增加；高于环境容量时，猎物密度单调减少。结合解的唯一性与单调收敛性，得到：

![所有正初始猎物状态且 y(0)=0 的解收敛到 (k,0)](equations/eq-024.svg)

![不同正初始猎物密度的时间轨迹](figures/prey-trajectories-zh.svg)

*数值示例：r = 1、k = 10、α = 0.4、y₀ = 0，初始猎物密度分别为 1、6、14。曲线使用四阶 Runge–Kutta 方法（RK4，时间步长 0.01）积分得到。*

<details>
<summary><b>具体数学说明：相线分析（Phase Line Analysis）</b></summary>

对于一维自治方程 dx/dt = h(x)，每一个状态上的 h(x) 给出该状态的瞬时变化速度。

| 导数符号 | 相线运动方向 |
| --- | --- |
| h(x) > 0 | 向右，状态增加 |
| h(x) < 0 | 向左，状态减少 |
| h(x) = 0 | 平衡点 |

相线分析不要求求出微分方程的解析解。对于本模型，h(x) 在 (0,k) 上为正、在 (k,∞) 上为负，因而两侧的箭头均指向 k。原点则沿正猎物轴排斥轨迹。相线描述的是限制在猎物轴上的一维动力学。

</details>
<details>
<summary><b>具体数学说明：严格收敛证明（Convergence Proof）</b></summary>

**情况一：初始密度低于环境容量。** 设 0 < x₀ < k。此时 h(x) > 0。由解的唯一性，解不能穿过平衡点 k。因此解单调递增并有上界 k。方程右端光滑、轨迹有界，解可延拓至所有正时间。由单调收敛性，存在极限 L：

![正初始密度小于 k 时的单调有界性和极限](equations/eq-025.svg)

假设 L < k。由于 L ≥ x₀ > 0，h(L) 严格为正：

![假设极限 L < k，则 h(L)>0](equations/eq-026.svg)

由 h 的连续性，当 t 足够大时，存在常数 c > 0 和时间 T，使得导数始终不小于 c。对该不等式积分：

![严格正导数下界导致 x(t) 无界增长](equations/eq-027.svg)

这与 x(t) ≤ k 矛盾。因此 L = k。

**情况二：初始密度高于环境容量。** 设 x₀ > k。此时 h(x) < 0。解不能穿过 k，因此单调递减且以下界 k 约束。轨迹有界，解同样可延拓到所有正时间并存在极限 L ≥ k：

![初始密度大于 k 时的单调有界性和极限](equations/eq-028.svg)

若 L > k，则 h(L) < 0。由连续性，存在 c > 0 与 T，使 t ≥ T 时 h(x(t)) ≤ −c。积分得到：

![严格负导数上界与有限下界矛盾](equations/eq-029.svg)

这与 x(t) ≥ k 矛盾。故 L = k。

**情况三：初始密度等于环境容量。** 若 x₀ = k，则 h(k) = 0；由唯一性，x(t) 恒等于 k。

综合三种情况，对任意 x₀ > 0，猎物密度趋于 k。由猎物轴的不变性，y(t) 恒为零。

![证明结果：x(t),y(t) 趋于 (k,0)](equations/eq-024.svg)

证毕。

</details>

#### 3.1.4 边界稳定性与完整系统稳定性（Boundary and Full-system Stability）

对于任意正的猎物初始密度和零捕食者初始密度，已有：

![猎物轴上的全局收敛结论](equations/eq-024.svg)

这一结果确立了 E₁ 在正猎物轴上的全局渐近稳定性：相线上两侧的轨迹朝 k 运动，并且任意正初始状态最终到达该点的任意邻域。

![边界方向的稳定性与完整系统的稳定性](figures/boundary-vs-full-zh.svg)

然而，沿不变边界的稳定性不能直接推出完整二维系统的稳定性。后者还取决于系统对捕食者方向扰动的响应。

#### 3.1 数学结论总结

| Slide 03 中的结论 | 数学依据 |
| --- | --- |
| E₀ = (0,0) | 求解边界方程 |
| E₁ = (k,0) | 求解边界方程 |
| E₀ 是鞍点 | Jacobian 的两个异号实特征值 |
| 无捕食者时猎物趋于 k | 相线分析与单调收敛证明 |

</details>

### 3.2 · 稀少捕食者的入侵阈值

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [M. Haque (2011), *A detailed study of the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2011.07.003)<br><br>§3.2.2 在猎物独存平衡点考察捕食者方向的特征值。该论文的摄食分母与本模型不同，阈值需由本方程重新计算。 | 把 (x,y)→(k,0⁺) 代入人均净增长率，得到 λinv=emk/β−d，再与 J(E₁) 的特征值核对；等号留给非线性判断。 |

<details>
<summary><strong>具体数学说明：3.2 捕食者入侵阈值（Predator Invasion Threshold）</strong></summary>

**Slide 03 的数学结论：** Net growth per rare predator at E₁.

稀少捕食者在猎物独存平衡点 E₁ = (k,0) 附近的人均净增长率趋于 emk/β − d。该量的符号决定捕食者在边界平衡点附近的入侵能力。

#### 3.2.1 捕食者人均净增长率（Net Per-capita Growth Rate）

对于本模型，捕食者的总净增长率由捕食带来的增长减去自然死亡构成。提取公因子 y，再对严格正的捕食者密度除以 y，定义人均净增长函数 g(x,y)：

![捕食者方程与人均净增长函数](equations/eq-030.svg)

当 y > 0 时，dy/dt 与 g(x,y) 具有相同的符号。

| 人均净增长率 | 总净增长率 | 种群变化 |
| --- | --- | --- |
| g > 0 | dy/dt > 0 | 增长 |
| g = 0 | dy/dt = 0 | 瞬时不变 |
| g < 0 | dy/dt < 0 | 减少 |

<details>
<summary><b>具体数学说明：总增长率与人均增长率的区别（Total and Per-capita Growth Rates）</b></summary>

总增长率描述整个种群单位时间内的变化；人均增长率则是单位种群密度对应的平均变化速度。考虑以下简单系统：

![总增长率为 0.5y，人均增长率为 0.5](equations/eq-031.svg)

| 捕食者密度 y | 总增长率 dy/dt | 人均增长率 |
| --- | --- | --- |
| 100 | 50 | 0.5 |
| 10 | 5 | 0.5 |
| 1 | 0.5 | 0.5 |
| 0.01 | 0.005 | 0.5 |

![总增长率与人均增长率的图像对照](figures/s32-total-percapita-zh.svg)

即使捕食者密度很低、总增长率接近零，人均增长能力仍可能很强。两种增长率具有不同单位，图中采用独立的纵轴。入侵分析考察稀少种群的增长能力，因此使用人均增长率。

</details>

#### 3.2.2 入侵增长率的推导（Derivation of the Invasion Growth Rate）

由 Section 3.1，猎物轴上的任意正初始状态趋于 E₁ = (k,0)。在该平衡点附近引入少量捕食者，考察 x → k、y → 0⁺ 时的人均净增长率。

![猎物独存状态附近的入侵分析区域](figures/s32-invasion-neighborhood-zh.svg)

将 x = k 代入 g(x,y)。由于 β > 0，该函数可连续延拓到 y = 0。计算极限：

![入侵增长率 λinv = emk/β − d 的完整推导](equations/eq-032.svg)

该极限定义捕食者入侵增长率（Invasion Growth Rate）λ_inv。由于连续性，从内部同时令 x → k 和 y → 0⁺ 得到相同结果。

<details>
<summary><b>具体数学说明：为什么使用低密度极限？（Rare-predator Limit）</b></summary>

直接令 y = 0 时，捕食者方程始终等于零，与参数无关，因为不存在的种群不会自行产生。入侵分析研究的是已经引入极少量捕食者后，其单位密度的净增长能力。原比值在 y = 0 无定义，但约去 y 后的 g 可以连续延拓到边界。

![零捕食者总增长为零，低密度人均增长极限仍可非零](equations/eq-033.svg)

![低密度下总增长率及其线性近似](figures/s32-rare-limit-zh.svg)

在正入侵增长率下，虽然 y = 0 处总增长率为零，但初始斜率为正。令 x = k 只是计算入侵增长率的边界条件；引入捕食者后，完整耦合系统中的 x 通常会发生变化。

</details>

#### 3.2.3 入侵阈值的数学判定（Mathematical Classification）

由于 β 为正，λ_inv 的符号完全由 emk − dβ 决定。

![入侵增长率的符号和临界条件](equations/eq-034.svg)

| 参数条件 | 入侵增长率 | 局部含义 |
| --- | --- | --- |
| emk > dβ | 正 | 稀少捕食者增长 |
| emk = dβ | 零 | 一阶临界 |
| emk < dβ | 负 | 稀少捕食者衰减 |

![正、零、负入侵增长率的线性化行为](figures/s32-linear-modes-zh.svg)

图中的曲线为局部线性化解，零特征值对应的一阶解保持不变，并不表示原非线性模型在临界条件下保持不变。入侵阈值比较潜在人均捕食增长 emk/β 与人均死亡率 d。

| 参数（其他参数固定） | 增加该参数的影响 |
| --- | --- |
| e：转化效率 | λ_inv 增加 |
| m：捕食强度 | λ_inv 增加 |
| k：环境容量 | λ_inv 增加 |
| β：干扰尺度 | λ_inv 减少 |
| d：自然死亡率 | λ_inv 减少 |

<details>
<summary><b>具体数学说明：入侵阈值对模型参数的依赖（Parameter Dependence）</b></summary>

分别对入侵增长率求参数偏导：

![入侵增长率的参数偏导数](equations/eq-035.svg)

同一临界条件还可以按不同参数写成不同形式。

![临界捕食强度、环境容量和死亡率](equations/eq-036.svg)

r 与 α 没有直接出现在 λ_inv 中，因为边界状态下猎物已处于 k；它们仍影响恢复速度与完整系统的其他动力学性质。β 增大时 λ_inv 减少的判断是在 m 固定的条件下成立。

</details>

#### 3.2.4 入侵增长率与 Jacobian 的关系（Connection with the Jacobian）

根据 Section 3.1，本模型的 Jacobian 为：

![原始模型 Jacobian](equations/eq-008.svg)

将 E₁ = (k,0) 代入。由 f(k) = 0 及 f'(k) 的计算，得到上三角矩阵：

![E₁ 处的 Jacobian 计算](equations/eq-037.svg)

上三角矩阵的特征值为对角线元素。

![两个特征值及入侵特征值](equations/eq-038.svg)

第一个特征值对应猎物轴上的收缩；第二个特征值控制捕食者密度扰动的一阶增长或衰减。

| λ_inv | 特征值符号 | E₁ 的局部性质 |
| --- | --- | --- |
| < 0 | (−,−) | 局部渐近稳定 |
| > 0 | (−,+) | 鞍点 |
| = 0 | (−,0) | 非双曲平衡点 |

<details>
<summary><b>具体数学说明：猎物独存平衡点的特征方程（Characteristic Equation）</b></summary>

令 det(J(E₁) − λI) = 0。上三角矩阵的行列式等于对角线元素乘积：

![E₁ 的特征方程](equations/eq-039.svg)

因此得到正文中的两个特征值。令 u = x − k、v = y，线性化扰动方程及捕食者分量的解析解为：

![猎物与捕食者扰动的线性化方程](equations/eq-040.svg)

因此 λ_inv 与捕食者低密度增长率之间存在直接的数学对应关系。一般情况下捕食者方向的扰动也会影响猎物分量 u；v 的一阶方程本身是解耦的。

</details>

#### 3.2.5 数值示例（Numerical Illustration）

固定 e = 0.4、m = 2、k = 10、β = 4，改变 d：

![数值条件下 λinv = 2 − d，临界死亡率为 2](equations/eq-041.svg)

![死亡率与入侵增长率的线性关系](figures/s32-threshold-zh.svg)

根据局部线性化解 y(t)/y₀ ≈ exp[(2 − d)t]，比较三个参数情景。

![三种死亡率下的稀少捕食者局部轨迹](figures/s32-local-trajectories-zh.svg)

| 死亡率 d | λ_inv | y(2)/y₀ | y(4)/y₀ |
| --- | --- | --- | --- |
| 1.5 | +0.5 | 2.7183 | 7.3891 |
| 2.0 | 0.0 | 1.0000 | 1.0000 |
| 2.5 | -0.5 | 0.3679 | 0.1353 |

以上数值来自局部线性化方程的解析解，而不是完整非线性系统的长期积分。

#### 3.2.6 局部入侵与全局长期行为（Local Invasion and Global Dynamics）

| 数学性质 | 研究范围 |
| --- | --- |
| 入侵增长率（Invasion Growth Rate） | 猎物独存平衡点附近 |
| 局部稳定性（Local Stability） | 平衡点的邻域 |
| 灭绝（Extinction） | 种群的长期趋零与全局收敛 |
| 一致持续生存性（Uniform Permanence） | 所有严格正初始状态的长期统一上下界 |

当 emk = dβ 时，λ_inv = 0。此时一阶线性化不足以确定非线性系统的长期行为。灭绝与持续生存是全局结论，需要各自的数学证明。

#### 3.2 数学结论总结

![入侵增长率等于 E₁ 的第二个特征值](equations/eq-038.svg)

报告对应位置：Report Group 2 v9，Theorem 3.2(i)–(ii)，[原始 LaTeX](../references/report-v9/Report_Group2_v9.tex) 中的 `thm:boundary-dynamics`。Slide 03 引用的相关入侵分析：M. Haque (2011), *A detailed study of the Beddington–DeAngelis predator–prey model*, Mathematical Biosciences 234, 1–16. [DOI](https://doi.org/10.1016/j.mbs.2011.07.003)。

</details>

### 3.3 · 从局部阈值到全局灭绝

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [G. Teschl (2012), *Ordinary Differential Equations and Dynamical Systems*](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf)<br><br>§6.6，Theorems 6.14–6.15：构造 Lyapunov 函数，检查沿轨迹的变化及紧致不变集合，再确定极限集。 | 取 V=x−k−k ln(x/k)+y/e。逐项求导后，在 emk≤dβ 时，导数只在 E₁ 为零；紧致下水平集给出所有 x₀>0、y₀≥0 的收敛。 |

<details>
<summary><strong>具体数学说明：3.3 全局灭绝证明（Extinction）</strong></summary>

**Slide 03 的数学结论：**

> Predators die out. Every population starting with prey present approaches (k,0).

设所有模型参数均为正。当 emk ≤ dβ 时，对于任意 x₀ > 0、y₀ ≥ 0，原系统的全局长期结论为：

![灭绝条件下收敛至 E₁](equations/eq-042.svg)

#### 3.3.1 灭绝的数学含义（Mathematical Meaning of Extinction）

捕食者灭绝表示 y(t) → 0，而猎物恢复到环境容量表示 x(t) → k。需要证明的是所有上述可行初始状态的收敛，而不是仅证明 E₁ 附近的局部稳定性。

![原始非线性系统的捕食者灭绝与猎物恢复](figures/s33-extinction-trajectories-zh.svg)

*数值示例：r = 1、k = 10、α = 0.4、m = 2、β = 4、e = 0.4、d = 2.5，初始状态 (14,4)。使用完整非线性模型与 RK4（时间步长 0.01）。*

<details>
<summary><b>具体数学说明：正性与灭绝的关系（Positivity and Extinction）</b></summary>

对于纯死亡模型，正初始种群在每个有限时间保持正值，但在无限时间下趋于零：

![指数衰减的正性与长期灭绝](equations/eq-043.svg)

![有限时间内为正但长期趋零](figures/s33-positive-decay-zh.svg)

因此，严格正性（Strict Positivity）与渐近灭绝（Asymptotic Extinction）并不矛盾。

</details>

#### 3.3.2 Lyapunov 函数的构造（Lyapunov Function）

Report v9 针对目标平衡点 E₁ = (k,0)，在定义域 x > 0、y ≥ 0 上构造以下 Lyapunov 函数：

![灭绝证明所使用的 Lyapunov 函数](equations/eq-044.svg)

第一项 H(x) = x − k − k ln(x/k) 度量猎物相对于环境容量的偏离；第二项 y/e 对捕食者存量进行加权。V(k,0) = 0，且在其余可行状态 V > 0。

![Lyapunov 函数的猎物项与捕食者项](figures/s33-lyapunov-parts-zh.svg)

<details>
<summary><b>具体数学说明：Lyapunov 函数的数学原理（Lyapunov Function）</b></summary>

Lyapunov 函数是用来研究平衡点稳定性的标量函数，可以理解为对偏离程度的广义度量，但不一定是物理能量或几何距离。考虑 a > 0 的一维线性系统：

![简单线性系统的 Lyapunov 函数及导数](equations/eq-045.svg)

![沿轨迹下降的二次 Lyapunov 函数](figures/s33-simple-lyapunov-zh.svg)

V(z) = z²/2 非负，只在平衡点取零；其导数在其余状态严格为负。因此辅助函数沿解持续下降。一般需要验证 V 的正定性、沿轨迹的非增性、轨迹有界性以及零导数集合中的不变结构。即使不能求得原系统的解析解，也可以利用这些性质研究长期行为。

</details>

<details>
<summary><b>具体数学说明：本模型 Lyapunov 函数的非负性（Nonnegativity）</b></summary>

对猎物偏离函数 H(x) 依次求一阶及二阶导数。

![严格凸性与最小值](equations/eq-046.svg)

因为 H''(x) > 0，H 严格凸；H'(x)=0 的唯一解为 x=k，且 H(k)=0。另一种等价证明来自对数不等式，令 z=x/k，有 H(x)=k(z−1−ln z) ≥ 0。又因为 y/e ≥ 0，两项同时为零仅当 (x,y)=(k,0)。

![对数不等式与 V 的正定性](equations/eq-047.svg)

</details>

#### 3.3.3 Lyapunov 函数沿轨迹的导数（Derivative along Trajectories）

根据多元函数链式法则，V 对时间的导数为两个偏导数分别乘以对应的状态变化率。Vₓ = 1 − k/x，Vᵧ = 1/e。

![链式法则计算 V 的时间导数](equations/eq-048.svg)

将原始方程代入并逐项展开。两个共享捕食通量 −mxy/(β+y) 和 +mxy/(β+y) 相互抵消：

![原始方程代入、展开与捕食项抵消](equations/eq-049.svg)

<details>
<summary><b>具体数学说明：Lyapunov 函数的构造动机（Construction of the Lyapunov Function）</b></summary>

从一般形式 V=H(x)+cy 出发，沿轨迹的导数为 H'(x) dx/dt+c dy/dt。原模型的共享捕食通量 P=mxy/(β+y) 在猎物方程中为 −P，在捕食者方程中为 +eP。取 c=1/e，可抵消 H'(x) 中常数部分 1 对应的 −P 与 +P，同时保留 kP/x 项。选择 H'(x)=1−k/x 可使偏离项在 k 处取得最小值，并在与猎物增长相乘时产生 (x−k)f(x)。积分并使用 H(k)=0 得到 H。

![由 H 的导数与归一化条件构造 Lyapunov 函数](equations/eq-050.svg)

![捕食通量在 Lyapunov 导数中的抵消机制](figures/s33-lyapunov-cancel-zh.svg)

这是对 Report 所用函数的构造动机的补充说明；Lyapunov 函数并不唯一。

</details>

将猎物增长部分代入 f(x)，并将剩余捕食者部分通分：

![整理猎物与捕食者两个部分](equations/eq-051.svg)

综合后得到 Report 中的核心恒等式：

![Lyapunov 导数的核心恒等式](equations/eq-052.svg)

#### 3.3.4 灭绝条件下的严格下降性质（Strict Decrease under the Extinction Condition）

由 emk ≤ dβ 可知 emk − dβ − dy ≤ −dy。由于 y/[e(β+y)] ≥ 0，乘以上述非负因子保持不等式方向。

![灭绝条件下 Lyapunov 导数的严格负性](equations/eq-053.svg)

第一项 −(r/k)(x−k)²(1+αx) 非正，且仅在 x=k 时为零；第二项 −dy²/[e(β+y)] 非正，且仅在 y=0 时为零。因此除 E₁ 外，沿所有可行轨迹 V 均严格下降。

![严格灭绝与临界灭绝条件下 V 沿轨迹下降](figures/s33-lyapunov-decay-zh.svg)

*使用完整非线性 ODE 的 RK4 数值轨迹计算 V，固定初始状态 (14,4)，其余参数同 3.3.1，比较 d=2.5 与 d=2。*

#### 3.3.5 全局收敛性的证明（Proof of Global Convergence）

对任意初始状态 (x₀,y₀)，取 C=V(x₀,y₀)。由正性及 V 的非增性，未来轨迹留在初始下水平集（Sublevel Set）内。严格正的 x 由乘法型方程保证；y=0 不变、正的 y 在有限时间内保持正性。

![正向不变的 Lyapunov 下水平集](equations/eq-054.svg)

![Lyapunov 函数的嵌套下水平集](figures/s33-sublevels-zh.svg)

由于 H(x) 在 x → 0⁺ 和 x → ∞ 时均趋于正无穷，且 y/e 随 y 无界增长，下水平集紧致并与 x=0 保持正距离。轨迹有界，可延拓至所有正时间。

<details>
<summary><b>具体数学说明：Lyapunov 下水平集的紧致性（Compact Sublevel Sets）</b></summary>

V=H(x)+y/e 的两个部分均非负。若 V ≤ C，则每个部分均不超过 C。由 H 的连续性与两端发散性，存在有限正数 a_C、b_C，使得满足 H(x)≤C 的所有 x 都在该闭区间内。

![下水平集的有界矩形与紧致性](equations/eq-055.svg)

由于 V 连续，下水平集是该闭有界矩形的闭子集，因此为紧集。向量场在其邻域光滑，解不会有限时间发散或到达 x=0；V 的非增性保证正向不变性。

</details>

**应用 LaSalle's Invariance Principle（拉萨尔不变性原理）。** 在紧致正向不变的下水平集上，V 连续可微，且其沿向量场导数非正。LaSalle 原理给出轨迹趋向零导数集合中的最大不变子集。由严格负性可知零导数集合只有 E₁：

![LaSalle 原理与全局收敛](equations/eq-056.svg)

E₁ 本身是不变集，因此上述结论证明全局吸引性。V 在 E₁ 处严格最小，小下水平集正向不变，也保证 Lyapunov 稳定性。故 E₁ 相对于 x>0、y≥0 的可行状态域全局渐近稳定。

<details>
<summary><b>具体数学说明：LaSalle 不变性原理（LaSalle's Invariance Principle）</b></summary>

若轨迹被限制在紧致正向不变集合内，且 V 的时间导数非正，则 V(t) 单调非增且有下界，因此有极限。轨迹的 ω-极限集非空、紧致且不变；V 在该集合上恒定，所以该集合包含于 V̇=0 的最大不变子集。LaSalle 不保证一般系统一定收敛到单个平衡点：零导数集合可能包含其他不变结构。本模型中该集合仅为 E₁，因而整个轨迹收敛到该点。

![LaSalle 不变性原理的逻辑结构](figures/s33-lasalle-zh.svg)

</details>

#### 3.3.6 临界条件下的灭绝（Extinction at the Critical Threshold）

当 emk=dβ 时，λ_inv=0，E₁ 有一个负特征值及一个零特征值，属于非双曲平衡点。一阶线性化本身无法判断其稳定性。但是在此条件下，核心恒等式中的 emk−dβ 恰好为零，因此式 3.3.4 的导数上界成为精确等式。

![临界条件下导数仍然严格为负（E₁ 以外）](equations/eq-053.svg)

因此临界条件也满足 LaSalle 证明的全部条件，灭绝结论仍成立。

![严格灭绝与临界灭绝的捕食者轨迹](figures/s33-critical-predator-zh.svg)

| 时间 t | y(t), d=2.5 | y(t), d=2 |
| --- | --- | --- |
| 0 | 4.000000 | 4.000000 |
| 1 | 1.106687 | 1.648351 |
| 2 | 0.437516 | 0.875129 |
| 5 | 0.066579 | 0.333500 |
| 10 | 0.005025 | 0.158543 |
| 20 | 0.000034 | 0.076228 |
| 25 | 0.000003 | 0.060392 |

两条曲线均由完整非线性系统 RK4 数值积分获得。临界参数下衰减明显较慢，但全局收敛由 Lyapunov 证明而非有限时间曲线保证。

<details>
<summary><b>具体数学说明：零特征值与非线性项（Zero Eigenvalue and Nonlinear Terms）</b></summary>

考虑两个一维非线性方程 dz/dt=−z² 与 dz/dt=z²。它们在 z=0 的一阶导数均为零，线性化均为 dz/dt=0，但对于正初始状态具有完全不同的行为。

![两个零线性项系统的解析解](equations/eq-057.svg)

![零特征值下相反的非线性行为](figures/s33-zero-eigenvalue-zh.svg)

负二次项使正状态趋零；正二次项使正状态远离零，并在有限时间发散。图中只展示发散之前的区间。对原模型，−dy²/[e(β+y)] 在 y>0 时严格为负，所以零入侵增长率并不意味着捕食者保持原有密度。

</details>

#### 3.3.7 灭绝平衡点的吸引域（Basin of Attraction）

当 emk≤dβ 时，所有初始存在猎物的可行状态趋于 E₁；在捕食者轴 x=0 上，纯死亡方程使 y(t)→0。

![灭绝条件下的吸引域划分](figures/s33-extinction-basin-zh.svg)

| 初始状态 | 长期结果 |
| --- | --- |
| x₀>0, y₀>0 | (k,0) |
| x₀>0, y₀=0 | (k,0) |
| x₀=0, y₀>0 | (0,0) |
| x₀=y₀=0 | (0,0) |

因此，E₁ 的吸引域为 (0,∞) × [0,∞)，E₀ 的吸引域为 {0} × [0,∞)，均相对于非负状态空间。

#### 3.3 数学结论总结

![灭绝证明的数学逻辑](figures/s33-proof-summary-zh.svg)

![灭绝与猎物恢复结论](equations/eq-042.svg)

报告对应位置：Report Group 2 v9，Theorem 3.2(ii)，Basin and persistence，[原始 LaTeX](../references/report-v9/Report_Group2_v9.tex) 的 `fnd:extinctionV` 及其后证明。这里的函数构造动机、额外中间步骤、图像和数值示例为补充数学说明。

</details>

### 3.4 · 从有界性到一致持续生存

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [M. Haque (2011), *A detailed study of the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2011.07.003)<br><br>§3.1.2 讨论有界性与持续生存，并采用平均 Lyapunov 方法。我们的报告采用可逐步估计的低密度恢复证明。 | 用 W=ex+y 控制统一最终上界；先构造猎物正下界，再控制捕食者恢复前的最长损失时间，得到不依赖初值的 εx、εy。 |

<details>
<summary><strong>具体数学说明：3.4 一致持续生存证明（Permanence）</strong></summary>

**Slide 03 的数学结论：**

> From every strictly positive start, both species eventually stay above positive bounds shared by all such starts.

当 emk > dβ 时，对于每个严格正初始状态，存在与初始状态无关的长期正下界和有限上界。进入该范围的时间 T 可以依赖初始状态。

![一致持续生存性及其量词](equations/eq-058.svg)

所有界限在选择模型参数之后统一固定，再针对每一个严格正的初始状态选择充分大的时间。这称为一致持续生存性（Uniform Permanence）。

#### 3.4.1 持续生存性的数学含义（Mathematical Meaning of Permanence）

持续生存性意味着两个种群不仅在有限时间内保持正值，而且在长期演化过程中远离灭绝边界与无穷远。

![不同初始状态共享统一长期界限的几何示意](figures/s34-permanent-region-zh.svg)

*图示为定义的几何说明，不是任意参数下的相图或矩形内所有点的正向不变性证明。*

| 性质 | 数学要求 |
| --- | --- |
| 正性（Positivity） | 有限时间内保持严格正值 |
| 最终有界性（Ultimate Boundedness） | 长期受到有限上界约束 |
| 一致持续生存性（Uniform Permanence） | 所有严格正初始状态共享长期正下界和有限上界 |

<details>
<summary><b>具体数学说明：正性、有界性与持续生存性的区别（Positivity, Boundedness and Permanence）</b></summary>

比较 z₁(t)=exp(t)、z₂(t)=exp(−t)、z₃(t)=2+sin(t)。三个函数均为正，但其长期上下界不同。

![指数增长、指数衰减、有界振荡的函数对比](figures/s34-basic-properties-zh.svg)

| 函数 | 正性 | 有界性 | 长期远离零 |
| --- | --- | --- | --- |
| exp(t) | 是 | 否 | 是 |
| exp(−t) | 是 | 是 | 否 |
| 2+sin(t) | 是 | 是 | 是 |

第三个函数持续振荡，但始终满足 1≤z₃(t)≤3。持续生存性不要求收敛到单个平衡点。对整个动力系统证明一致持续生存性，还需建立对所有严格正初始状态共同适用的界限。

</details>

#### 3.4.2 入侵条件与临界猎物密度（Invasion Condition and Critical Prey Density）

根据 Report v9，定义临界捕食强度 m_c 与临界猎物密度 s。三个入侵条件完全等价：

![s、m_c 及三个等价条件](equations/eq-059.svg)

s 的数学意义是：当捕食者密度趋于零，猎物密度为 s 时，捕食者人均净增长率为零。对于有限的正捕食者密度，其零增长所需的猎物密度会更高。

![稀少捕食者的人均净增长率与临界猎物密度](figures/s34-prey-invasion-threshold-zh.svg)

在 s<k 的条件下，取辅助猎物密度 a=s/2 和 b=(s+k)/2，分别用于猎物低密度区间及捕食者低密度区间的估计：

![辅助阈值 a、s、b、k 的关系](equations/eq-060.svg)

![证明所使用的辅助阈值](figures/s34-auxiliary-thresholds-zh.svg)

| 阈值 | 证明中的作用 |
| --- | --- |
| a=s/2 | 猎物过少时，捕食者至少以 d/2 的速率衰减 |
| b=(s+k)/2 | 当猎物充分恢复、捕食者足够稀少时，捕食者获得严格正增长率 |

a、b 是证明中的辅助常数，不是新平衡点或分岔点。

#### 3.4.3 正性与统一上界（Positivity and Uniform Upper Bounds）

**Step 1 — 正性（Positivity）。** 原方程的两个右端分别含有因子 x 与 y。对于严格正初始状态，在最大存在区间内，利用对数导数得到如下积分表达式：

![正解的指数积分表达式](equations/eq-061.svg)

指数因子严格为正，故在解存在的有限时间内 x(t), y(t)>0。由于向量场在非负象限附近光滑，由唯一性两条坐标轴均为不变边界。

**Step 2 — 加权种群总量。** Report 构造 W=ex+y。对时间求导，两个捕食项 −eP 与 +eP 恰好抵消，得到简单的标量变化率。

![加权种群总量中的捕食通量抵消](figures/s34-weighted-flux-zh.svg)

![构造 W、捕食项抵消与微分不等式](equations/eq-062.svg)

**Step 3 — 微分不等式。** 在等式两边加入 dW 后，右端为 ex[f(x)+d]。因 f 为最高次系数为负的二次函数，eu[f(u)+d] 为最高次系数为负的三次多项式，在非负半轴上存在有限最大值 C_W。于是 Ẇ+dW≤C_W。应用积分因子 exp(dt) 得到：

![加权种群总量的显式比较上界](equations/eq-063.svg)

<details>
<summary><b>具体数学说明：微分不等式与积分因子法（Differential Inequality and Integrating Factor）</b></summary>

将 Ẇ+dW≤C_W 两边乘以正因子 exp(dt)，不等式方向不变。根据乘积法则，左端成为 d[exp(dt)W(t)]/dt。两边从 0 积分到 t，得到 exp(dt)W(t)−W(0)≤(C_W/d)(exp(dt)−1)。除以 exp(dt)，整理得正文的比较上界。

也可将此过程理解为与一维线性比较方程 U̇=C_W−dU、U(0)=W(0) 的比较。W(t) 始终不超过 U(t)。

</details>

**Step 4 — 统一最终上界。** 由于 exp(−dt)→0，W 的上极限不超过 C_W/d。固定任意 M_W>C_W/d，则每个轨迹在充分长的时间后都满足 W(t)≤M_W。由 ex≤W、y≤W 得到两个种群的统一最终上界：

![W 的最终界限以及 Mₓ、Mᵧ](equations/eq-064.svg)

![不同初始加权总量的比较方程上界](figures/s34-weighted-bound-zh.svg)

有限时间的上界排除了有限时间发散。结合非负象限的不变性和向量场的光滑性，可将解延拓至所有 t≥0。至此已经证明正性、全局存在性以及统一最终有界性，但尚需证明两个严格正的下界。

#### 3.4.4 猎物的统一正下界（Uniform Positive Lower Bound for Prey）

**Step 1 — 猎物过少时捕食者衰减。** 固定 a=s/2。当 0<x≤a 时，利用 β+y≥β，并代入 s=dβ/(em)，得捕食者人均净增长率不超过 −d/2。

![低猎物密度区间内捕食者指数衰减上界](equations/eq-065.svg)

设 t₀ 是该低猎物密度区间的起点，且已进入统一最终有界阶段，因此 y(t₀)≤M_y。上式适用于区间内所有 t，只要 x≤a 一直成立。

**Step 2 — 累计捕食损失有统一上界。** 猎物的人均捕食损失为 my/(β+y)≤my/β。代入捕食者指数衰减估计并积分：

![累计人均捕食损失不超过 Cₓ](equations/eq-066.svg)

![指数衰减上界的有限积分面积](figures/s34-cumulative-loss-zh.svg)

C_x=2mM_y/(βd) 是与初始状态无关的常数。即使低猎物区间很长，累计人均捕食损失也不会超过这个常数。

**Step 3 — 猎物必然离开低密度区域。** 由于 a<k，f 在 [0,a] 上连续且严格为正，取 q_a 为其正最小值。对猎物人均增长率的不等式积分：

![猎物对数增长不等式与指数下界](equations/eq-067.svg)

若 x(t) 永远不超过 a，则上述下界随 t→∞ 无界增大，因为 x(t₀)>0、q_a>0。这与 x≤a 矛盾。所以每个正初始猎物种群都会在有限时间内离开该区域。若统一有界阶段开始时 x<a，第一次离开所需时间可以依赖初始状态。

**Step 4 — 后续所有低密度区间的统一下界。** 对每个后续进入 x<a 的区间，连续性给出入口时刻 x(t₀)=a。由 Step 3，x(t)≥a exp[q_a(t−t₀)−C_x]≥a exp(−C_x)。定义：

![猎物的显式统一正下界 εₓ](equations/eq-068.svg)

在低密度区间外 x≥a≥ε_x，故第一次低密度区间结束后，所有未来时刻都满足 x(t)≥ε_x。

![后续低猎物密度区间与统一正下界](figures/s34-prey-excursions-zh.svg)

<details>
<summary><b>具体数学说明：低密度区间估计（Excursion Argument）</b></summary>

Excursion Argument 将轨迹按照进入与离开低密度集合的时间划分为连续区间。对一次完整的低猎物密度区间，若入口时刻为 t₀、出口时刻为 t₁，则 x(t₀)=a、x(t)<a（t₀<t<t₁）、x(t₁)=a。若区间没有出口，上面的反证法将排除无限停留。

![一次低猎物密度区间的入口与出口](figures/s34-single-excursion-zh.svg)

每一次充分晚的入口都具有相同密度 a 及捕食者上界 M_y，因而使用同一个累计损失常数 C_x。初始区间的恢复时间可以不同，但此后的所有区间共享正下界。

</details>

#### 3.4.5 捕食者的统一正下界（Uniform Positive Lower Bound for Predators）

已经建立长期猎物下界 x(t)≥ε_x。为了建立捕食者的下界，需要证明：当捕食者数量很少时，猎物能够在统一有界的时间内充分恢复，从而使捕食者重新获得增长能力。

**Step 1 — 选取捕食者低密度阈值。** 令 b=(s+k)/2，所以 s<b<k。由于 f 在 [0,b] 上连续且严格为正，定义正最小值 q_b。选择足够小的 η>0，同时使捕食压力不超过 q_b/2，并使猎物达到 b 时稀少捕食者具有严格正增长率。以下是一个显式选择：

![q_b、η 的显式构造与两项不等式](equations/eq-069.svg)

该 η 严格为正，因为 q_b>0，且 emb/d>β（由 b>s）。由 η≤βq_b/(2m) 得 mη/(β+η)≤mη/β≤q_b/2；由 η≤(emb/d−β)/2 得 β+η<emb/d，故第二项严格为正。

**Step 2 — 猎物恢复的统一时间估计。** 在捕食者保持 y≤η 且猎物尚未达到 b 的区间，猎物人均净增长率不低于 γ=q_b/2>0。在猎物统一正下界已成立的阶段，区间起点 x(t₀)≥ε_x。积分得到：

![猎物恢复的指数下界与时间上界 T_b](equations/eq-070.svg)

![猎物恢复至 b 的比较下界和时间上界](figures/s34-prey-recovery-zh.svg)

若捕食者在 T_b 之前离开低密度区域，则该次低密度区间已经结束。否则，猎物至多经过 T_b 达到 b（若起点已经 x≥b，则无需恢复时间）。在 x=b、y≤η 时，ẋ≥γb>0，因此只要 y≤η，猎物不能再次向下穿过 b。

**Step 3 — 猎物充分恢复后捕食者重新增长。** 当 x≥b 且 0<y≤η 时，捕食者人均增长率具有正下界 ρ：

![捕食者恢复时的正人均增长率](equations/eq-071.svg)

令 t_r 为猎物达到 b 的时间（若初始已达到，取 t_r=t₀）。只要捕食者仍在低密度区间，y(t) 至少按 exp[ρ(t−t_r)] 增长。由于 y(t_r)>0，不可能永远停留于 y≤η，故它在有限时间内达到 η。

![低捕食者密度下的恢复机制](figures/s34-recovery-mechanism-zh.svg)

**Step 4 — 约束恢复之前的最大损失。** 对任意非负状态，捕食者的人均净增长率不低于 −d。因此从一次后续低密度区间的入口 y(t₀)=η 开始，在最多 T_b 的猎物恢复过程中，捕食者密度不会低于 η exp(−dT_b)。若区间提前结束，该下界仍成立；若猎物达到 b，则之后捕食者单调增长直到离开低密度区域。

![捕食者的显式统一正下界 εᵧ](equations/eq-072.svg)

![一次低捕食者密度区间中的统一正下界](figures/s34-predator-excursion-zh.svg)

如果在上述证明开始时 y<η，第一次恢复时间可以依赖初始状态，但 Step 2–3 证明该区间必然结束。对于此后每一次低密度区间，入口均为 η 且恢复时间均不超过 T_b，因此相同的 ε_y 适用于全部后续区间。区间外 y≥η≥ε_y。故所有严格正初始状态最终满足 y(t)≥ε_y>0。

<details>
<summary><b>具体数学说明：统一恢复时间与统一正下界（Bounded Recovery Time and Positive Lower Bound）</b></summary>

考虑初始密度 η 的种群，第一阶段最坏衰减率为 d，且该阶段持续时间不超过 T。随后种群增长。即使按最坏的纯死亡方程估计，在第一阶段仍满足：

![有限时间内的最坏衰减下界](equations/eq-073.svg)

![不同恢复时间与衰减率的保守正下界](figures/s34-recovery-parameter-zh.svg)

| η | d | T | η exp(−dT) |
| --- | --- | --- | --- |
| 1 | 0.2 | 2 | 0.670320 |
| 1 | 0.5 | 4 | 0.135335 |
| 1 | 0.5 | 8 | 0.018316 |
| 1 | 1 | 8 | 0.000335 |

关键在于 d、T 均为与初始状态无关的有限常数，因此该下界严格为正。对于本模型，T_b 来自猎物的统一下界与增长速度，而不是对某一条模拟轨迹的观察。

</details>

#### 3.4.6 一致持续生存性的完整证明（Proof of Uniform Permanence）

由 3.4.3 得到 M_x=M_W/e、M_y=M_W；由 3.4.4 得到 ε_x=a exp(−C_x)>0；由 3.4.5 得到 ε_y=η exp(−dT_b)>0。所有四个界限均由参数及固定辅助常数决定，不依赖初始状态。选取足够晚的时间 T(x₀,y₀)，使各项估计同时成立：

![所有严格正初始状态共享长期上下界](equations/eq-058.svg)

对应的下极限及上极限形式为：

![一致持续生存性的下极限与上极限条件](equations/eq-074.svg)

因此，emk>dβ 是本模型一致持续生存性的充分条件。由 3.3，当 emk≤dβ 时捕食者必然趋于零，所以该条件也是必要条件。证毕。

<details>
<summary><b>具体数学说明：上极限与下极限（Limit Superior and Limit Inferior）</b></summary>

对于长期振荡的函数，普通极限可能不存在。考虑 z(t)=3+sin(t)。在每个充分晚的时间尾部区间，函数的上确界为 4、下确界为 2。因此上极限与下极限分别为：

![上极限与下极限的定义及振荡函数示例](equations/eq-075.svg)

![有界振荡函数的上极限与下极限](figures/s34-limsup-liminf-zh.svg)

持续生存性允许长期振荡。只要两个种群的长期下极限都被与初始状态无关的正数约束，并具有统一有限上界，即可获得一致持续生存性（若仅知 liminf、limsup，则可适当放宽界限得到最终区间）。

</details>

#### 3.4.7 数值示例（Numerical Illustration）

固定模型参数 r=1、k=10、α=0.4、m=2、β=4、e=0.4、d=1.5。

![数值情景满足入侵条件](equations/eq-076.svg)

取三个严格正初始状态 A=(1,0.2)、B=(14,4)、C=(3,8)，利用完整非线性 ODE 进行 RK4 数值积分（时间步长 0.01）。

![三个初始状态的猎物密度轨迹](figures/s34-prey-trajectories-zh.svg)

![三个初始状态的捕食者密度轨迹](figures/s34-predator-trajectories-zh.svg)

对于初始状态 A，可由数值轨迹观察低猎物密度下捕食者先衰减、猎物恢复后捕食者重新增长的过程。

| 时间 t | 猎物 x(t) | 捕食者 y(t) |
| --- | --- | --- |
| 0 | 1.0000 | 0.2000 |
| 1 | 3.9208 | 0.0668 |
| 2 | 9.6336 | 0.0628 |
| 5 | 9.8056 | 0.2166 |
| 10 | 9.4049 | 0.6785 |
| 20 | 9.2123 | 0.9057 |
| 40 | 9.2079 | 0.9109 |

这些有限时间的数值轨迹说明恢复机制，而不是一致持续生存性的证明。全局结论由前述不等式保证。

**理论界限的计算。** 代入参数得到 s=7.5、a=3.75、b=8.75。计算 C_W 时，对三次函数求导并取正的临界点；该点为非负半轴上的唯一最大值。

![C_W 的最大值计算](equations/eq-077.svg)

固定 M_W=C_W/d+1。由于 f 在 [0,b] 上为凹函数，其最小值在端点取得，即 q_b=min{f(0),f(b)}。按照 3.4.3–3.4.5 的公式得到：

| 数学常数 | 数值 |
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
<summary><b>具体数学说明：理论下界的保守性（Conservativeness of Theoretical Bounds）</b></summary>

显式下界来自多次最坏情况估计：y≤M_y，my/(β+y)≤my/β，ẏ/y≥−d。每次估计以牺牲精确性为代价获得对所有严格正初始状态适用的统一结论。例如，在计算 ε_y 时，假设捕食者在整个最大猎物恢复时间内完全没有捕食增长。

因此 ε_y≈1.93×10⁻¹² 并不代表实际轨迹必然达到该值；它是一个严格正的保证值，而不是最优下界或实际最低种群密度的预测。

</details>

#### 3.4.8 持续生存条件下的边界行为（Boundary Dynamics under Permanence）

一致持续生存性只针对严格正初始状态。两条坐标轴均为不变边界，初始不存在的种群不会自行产生。当 emk>dβ 时，非负状态空间的长期行为如下：

![持续生存条件下的边界与内部状态](figures/s34-boundary-behaviour-zh.svg)

| 初始状态 | 长期行为 |
| --- | --- |
| x₀>0, y₀>0 | 两个种群具有统一长期正下界 |
| x₀>0, y₀=0 | 收敛至 E₁=(k,0) |
| x₀=0, y₀>0 | 收敛至 E₀=(0,0) |
| x₀=y₀=0 | 保持在原点 |

由于内部轨迹具有统一正下界，不能趋于 E₁。结合 3.3 的灭绝结论，E₁ 在两种参数区域的吸引域（即收敛至 E₁ 的初始状态集合）为：

![两种入侵条件下 E₁ 的吸引域](equations/eq-078.svg)

#### 3.4 数学结论总结

![一致持续生存性的完整证明结构](figures/s34-proof-summary-zh.svg)

对于本模型，在所有参数为正的条件下，系统从所有严格正初始状态一致持续生存，当且仅当：

![一致持续生存的充要阈值](equations/eq-079.svg)

报告对应位置：Report Group 2 v9，Theorem 3.2(ii)，Basin and persistence，[原始 LaTeX](../references/report-v9/Report_Group2_v9.tex) 的 `thm:boundary-dynamics` 证明。上述显式常数、低密度区间估计的中间推导和数值示例是对报告原有证明路线的补充展开。

</details>

### 报告与可复算来源

边界结论与两个全局证明对应 [Group 2, *Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf) 中的 Proposition 3.1 与 Theorem 3.2(i)–(ii)。


---

[上一页：Slide 02](../Detailed%20Explanation%20for%20Slide%2002/README.md) · [下一页：Slide 04](../Detailed%20Explanation%20for%20Slide%2004/README.md)

**公式源码：** [完整 LaTeX](equations/source.json) · [SVG 生成脚本](../scripts/render_equations.mjs)。展开笔记中的大公式使用矢量图显示。

**报告源码：** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [材料来源与复算说明](../references/README.md)
