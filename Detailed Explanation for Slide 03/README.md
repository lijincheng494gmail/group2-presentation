[返回目录](../README.md) · **中文** · [English](README_EN.md)

# Slide 03 — 捕食者入侵、灭绝与持续生存

> One threshold for predator invasion and permanence

## 3.1 边界平衡点（Boundary Equilibria）

> E₀ = (0,0) is a saddle. In the absence of predators, a positive prey population approaches E₁ = (k,0).

### 3.1.1 边界平衡点的求解（Boundary Equilibria）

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

### 3.1.2 原点 E₀ 的鞍点性质（Saddle Point）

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

### 3.1.3 猎物独存状态的收敛性（Prey-only Dynamics）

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

### 3.1.4 边界稳定性与完整系统稳定性（Boundary and Full-system Stability）

对于任意正的猎物初始密度和零捕食者初始密度，已有：

![猎物轴上的全局收敛结论](equations/eq-024.svg)

这一结果确立了 E₁ 在正猎物轴上的全局渐近稳定性：相线上两侧的轨迹朝 k 运动，并且任意正初始状态最终到达该点的任意邻域。

![边界方向的稳定性与完整系统的稳定性](figures/boundary-vs-full-zh.svg)

然而，沿不变边界的稳定性不能直接推出完整二维系统的稳定性。后者还取决于系统对捕食者方向扰动的响应。

### 3.1 数学结论总结

| Slide 03 中的结论 | 数学依据 |
| --- | --- |
| E₀ = (0,0) | 求解边界方程 |
| E₁ = (k,0) | 求解边界方程 |
| E₀ 是鞍点 | Jacobian 的两个异号实特征值 |
| 无捕食者时猎物趋于 k | 相线分析与单调收敛证明 |

---

## 3.2 捕食者入侵阈值（Predator Invasion Threshold）

## 3.3 灭绝（Extinction）

## 3.4 持续生存性（Permanence）
