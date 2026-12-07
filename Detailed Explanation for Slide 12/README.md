[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 11](../Detailed%20Explanation%20for%20Slide%2011/README.md) · [下一页：Slide 13](../Detailed%20Explanation%20for%20Slide%2013/README.md)

# Slide 12 — 一个共存平衡点怎样吸引所有正初值

> Global Stability of a Single Coexistence Equilibrium

## 01 — Mathematical Questions（数学问题）

- 局部稳定只说明“从附近出发会回来”。什么条件能让**每一个正初始状态**都走向同一个共存平衡点？
- 怎样排除始终循环的种群振荡？
- PPT 的 U1、U2 各自检查什么，为什么满足其中任何一个就够？

## 02 — Main Results（核心结果）

先区分三个对象：**轨迹**是种群随时间的运动，**平衡点**是两种群增长率同时为零的状态，**周期轨道**是不断重复的闭合轨迹。P3 的持续生存保证种群长期离开灭绝边界；本页进一步保证轨迹最终趋向一个确定的状态。

所有参数为正，沿用弱阿利条件 $`\alpha k>1`$，并设

![数学公式](equations/math-7dede7a3b5be.svg)

$`s`$ 是捕食者稀少时的猎物补偿密度；$`x_p`$ 是猎物**人均增长率**的峰值位置。下面是两个可分别使用的充分条件：

| 检验 | 参数条件 | 主要数学工具 | 得到的结论 |
| --- | --- | --- | --- |
| **U1** | $`s\ge x_p=(k-1/\alpha)/2`$ | 构造 Dulac 乘子，排除闭合轨道 | 共存点唯一，所有正初值收敛到它 |
| **U2** | $`s\ge (k-1/\alpha)(1-r/m)`$ | 加权对数 Lyapunov 函数严格下降 | 共存点唯一，所有正初值收敛到它 |

在上述前提下，**满足 U1 或 U2 中任意一个**，就有

![数学公式](equations/math-95ecd27be893.svg)

这里的“全局”相对于正象限 $`\Omega=(0,\infty)^2`$。例如 $`y_0=0`$ 时捕食者始终为零，不会走向共存点。

![三个正初值收敛到同一共存点，沿轨迹的Lyapunov函数下降](figures/global-convergence-zh.svg)

**读图：**左图横纵轴是两种群密度，空心点是不同初值，星号是同一个共存平衡点。右图横轴是原始时间，纵轴是下方 U2 构造的 $`V`$；曲线下降表示这一数学量持续减少。这里取 $`(r,k,\alpha,m,\beta,e,d)=(1,1,4,1,1,2,1)`$，同时满足 U1、U2。数值图展示三条轨迹；“所有正初值”的保证来自下方证明。

## 03 — Literature & Mathematical Analysis（文献与数学分析）

### 12.1 从“不会灭绝”走到“只剩一种长期结果”

| 我们调研的文献 · Literature We Reviewed | 我们的模型与计算 · Application to Our Model |
| --- | --- |
| **G. Teschl (2012), *Ordinary Differential Equations and Dynamical Systems***，[作者原文](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf)。§7.3 的 Poincaré–Bendixson 理论把平面系统的紧致极限集与平衡点、周期轨道联系起来。 | 先使用 P3 已证明的持续生存与有界性，再建立唯一吸引平衡点并排除正周期轨道，最后闭合全局收敛的论证。 |

<details>
<summary><strong>具体数学说明：全局收敛论证需要的假设与最后一步</strong></summary>

原始系统为

![数学公式](equations/math-22cf12f0d3ca.svg)

正初值的解保持为正、全局存在并最终有界。条件 $`s<k`$ 等价于 $`emk>d\beta`$，因此 [P3 的持续生存证明](../Detailed%20Explanation%20for%20Slide%2003/README.md) 还给出统一正下界。于是每条正轨迹的 $`\omega`$ 极限集非空、紧致，而且完全位于正象限内部。$`\omega`$ 极限集指轨迹在无限长时间后反复接近的所有状态。

假设已经证明共存平衡点 $`E_2`$ 唯一、局部渐近稳定，且不存在正周期轨道。任取一个正初值：

1. 若其极限集包含 $`E_2`$，轨迹会进入 $`E_2`$ 的吸引邻域，从此收敛到它。
2. 若其极限集不含 $`E_2`$，由于正象限内没有别的平衡点，这个紧致极限集没有平衡点。Poincaré–Bendixson 定理要求它是周期轨道，与已经证明的排除结果矛盾。

因此每个正初值都收敛到 $`E_2`$。再结合其局部稳定性，就得到正象限内的全局渐近稳定性。

这条论证使用了“唯一平衡点”和“没有周期轨道”两个不同事实。仅有“唯一且局部稳定”不能自动排除远处的周期轨道；仅有“没有周期轨道”也不能自动排除多个稳定平衡点。

</details>

### 12.2 U1：用加权散度排除持续振荡

| 我们调研的文献 · Literature We Reviewed | 我们的模型与计算 · Application to Our Model |
| --- | --- |
| **Teschl (2012)**，[§7.3，Problem 7.12：Dulac 判据](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=238)。在单连通区域内，寻找正的光滑乘子，使加权向量场散度保持严格同号；Green 公式排除闭合轨道。 | 对本模型取 $`B=x^{-1}(y/\beta)^{\kappa-1}`$，选定 $`\kappa=2(r\alpha/k)s^2/d`$。加权散度的上界变成 $`(r\alpha/k)(L-2s)`$；U1 使它非正，而实际散度严格为负。 |

<details>
<summary><strong>具体数学说明：U1 的唯一性、Dulac 计算和全局收敛</strong></summary>

**第一步：先证明共存点唯一，而且是 sink。**

共存点满足

![数学公式](equations/math-cc283f909763.svg)

在 $`(s,k)`$ 上定义

![数学公式](equations/math-832bcce80288.svg)

U1 给出 $`s\ge x_p`$，因此这一整段上 $`f'(x)\le0`$。于是

![数学公式](equations/math-033e6a281769.svg)

连续且严格递减的函数恰有一个零点 $`X`$。由于 $`P(x)=-xh(x)`$，在这个根上

![数学公式](equations/math-18d6dc8faddb.svg)

所以这个唯一平衡点是双曲 sink。

**第二步：计算加权散度。**

设

![数学公式](equations/math-e111eb58036c.svg)

这些只是辅助记号和乘子，没有改变模型的变量或时间。对任意 $`\kappa>0`$，$`B`$ 在正象限内正且光滑。逐项求导：

![数学公式](equations/math-1fcf4c31cc8f.svg)

因为 $`y>0`$，捕食者相关的两项满足严格上界

![数学公式](equations/math-bbeb1e5d3996.svg)

另外，对任意 $`x>0`$，算术—几何平均不等式给出

![数学公式](equations/math-1224f44f6221.svg)

所以归一到正因子 $`q`$ 后的散度严格小于

![数学公式](equations/math-c1ba7e4eefe9.svg)

这里除以正因子只用于判断符号，不是重新定义时间。用 $`em/\beta=d/s`$，选择使该上界最小的

![数学公式](equations/math-2b395c03b1b2.svg)

代回得到

![数学公式](equations/math-fe9a70883518.svg)

因此实际加权散度处处严格为负。**即使 U1 取等号，严格负性仍然成立**，因为前面关于 $`y>0`$ 的估计是严格的。

**第三步：为什么负散度禁止闭合轨道？**

假设存在正周期轨道，记它围成的内部区域为 $`A`$。正象限是凸的，这个闭合轨道的内部仍处于正象限；$`B`$ 在其上无奇点。向量场沿轨道切向运动，所以穿过轨道的法向通量为零；乘正函数 $`B`$ 后仍然切向。Green 公式却给出

![数学公式](equations/math-4b144a32ce02.svg)

矛盾。故没有正周期轨道。结合第一步的唯一 sink 与 12.1 的紧致极限集论证，所有正初值均收敛到它。

</details>

### 12.3 U2：选择权重，让混合项抵消

| 我们调研的文献 · Literature We Reviewed | 我们的模型与计算 · Application to Our Model |
| --- | --- |
| **R. S. Cantrell & C. Cosner (2001), *On the Dynamics of Predator–Prey Models with the Beddington–DeAngelis Functional Response***，[DOI](https://doi.org/10.1006/jmaa.2000.7343) · [作者原文](https://www.math.miami.edu/~rsc/docs/2001dynamics.pdf)。Lemma 3.3、式 (3.8)–(3.10)，pp. 212–214，以加权对数函数消去导数中的混合项。 | 沿用“选权重—消混合项—检查剩余项符号”的思路。我们的弱阿利增长需要重新计算；U2 先保证某个共存根 $`X\ge L`$，再使下方的 $`\dot V`$ 在整个正象限严格负定。 |

<details>
<summary><strong>具体数学说明：U2 怎样产生一个全局严格下降的 Lyapunov 函数</strong></summary>

**第一步：U2 保证存在一个 $`X\ge L`$ 的共存点。**

若 $`s\ge L`$，任意可行根都满足 $`X>s\ge L`$。若 $`s<L`$，由于 $`f(L)=r`$，

![数学公式](equations/math-4dc2f0cfc288.svg)

介值定理给出 $`X\in[L,k)`$；且 $`L>s`$，所以它可行。取对应的 $`Y=emX/d-\beta>0`$。这一阶段不需要预先假设唯一性。

**第二步：构造一个以该平衡点为唯一最低点的函数。**

定义

![数学公式](equations/math-ee098b2c4829.svg)

因为 $`H_v=1-v_*/v`$、$`H_{vv}=v_*/v^2>0`$，$`H`$ 在 $`v=v_*`$ 取得唯一最小值零。并且 $`v\to0^+`$ 或 $`v\to\infty`$ 时 $`H\to\infty`$。

选取正权重

![数学公式](equations/math-5ae040e4d086.svg)

于是 $`V\ge0`$，且只有在 $`(X,Y)`$ 等于零。有限的子水平集 $`\{V\le V_0\}`$ 有界，并与两条坐标轴保持正距离。

**第三步：为什么正好选这个权重？**

利用平衡条件写成差值形式：

![数学公式](equations/math-8a300cf5bf16.svg)

沿轨迹求导，

![数学公式](equations/math-40efa3cc159f.svg)

含有 $`(x-X)(y-Y)`$ 的两项之和为

![数学公式](equations/math-6d2869bdf553.svg)

等号正是由 $`c=e(\beta+Y)/\beta`$ 保证的。因此

![数学公式](equations/math-14e8f67369a7.svg)

**第四步：弱阿利项为何需要 $`X\ge L`$？**

由 $`f(x)=r+bx-ax^2`$、$`b=aL`$，有

![数学公式](equations/math-83d435307baf.svg)

所以完整导数是

![数学公式](equations/math-1028d5ff1156.svg)

在正象限内，$`X\ge L`$ 保证 $`x+X-L\ge x>0`$。其余系数也严格为正，故

![数学公式](equations/math-d28489fc6311.svg)

**U2 取等号也没有问题。** 即使得到 $`X=L`$，上述因子仍是 $`x>0`$。

**第五步：唯一性与全局渐近稳定性。**

若还有另一个正平衡点，它作为常值解应满足 $`\dot V=0`$，与上面的唯一零点矛盾，故共存点唯一。任意正初值所在的 $`V`$ 子水平集紧致且正向不变；严格 Lyapunov 判据或 LaSalle 不变性原理使轨迹收敛到唯一的零导数点。$`V`$ 在它附近正定也给出稳定性，因此得到全局渐近稳定性。

文献提供的是加权消项的方法。本模型的增长函数、权重、参数条件与上述导数都已在这里重新代入并验证。

</details>

### 12.4 如何读懂“两个充分条件”与“九个检验”

| 我们调研的文献 · Literature We Reviewed | 我们的模型与计算 · Application to Our Model |
| --- | --- |
| Cantrell–Cosner 的 Lyapunov 思路与 Teschl 的平面动力系统理论提供不同的充分性证明路线，来源见上面的具体步骤。 | [报告 v9，Theorem 3.3(iii) 与 Table 7](../references/report-v9/Report_Group2_v9.pdf) 列出九个检验。本页完整展开 PPT 实际展示的 U1、U2；其余七个检验的原始条件和证明保留在报告中。 |

<details>
<summary><strong>具体数学说明：条件比较、适用范围和可复算文件</strong></summary>

因为 $`L>0`$，U1 的下界是 $`L/2`$，U2 的下界是 $`L(1-r/m)`$。

- 若 $`m<2r`$，U2 的下界更低，覆盖更多 $`s`$。
- 若 $`m>2r`$，U1 的下界更低。
- 若 $`m=2r`$，两者相同。
- 若 $`m\le r`$，U2 的下界非正，所以只要 $`0<s<k`$，U2 自动满足。

两种检验都失败，仅表示这两条证明不能判定；不能据此断言一定振荡或不稳定。报告九个检验中，U1–U4、U7 自带唯一性结论；U5、U6、U8、U9 还需检查唯一简单可行根等各行条件。P13 会在多个平衡点的情形单独使用 U9 的“排除周期轨道”部分，不把它误写成唯一平衡点的全局稳定性。

[符号核验脚本](verify_global_tests.py) 精确检查 U1 散度、U2 混合项抵消及完整导数、U9 散度恒等式；[双语绘图代码](figures/global-convergence.py) 使用原始时间求解模型，并检查三条轨迹的终点误差和 $`V`$ 的下降。[示例参数与平衡点数据](figures/global-convergence-values.json) 可直接复算。

</details>
