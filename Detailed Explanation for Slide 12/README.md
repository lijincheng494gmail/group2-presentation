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

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

**每一步从左往右读：**左列列出文献中的具体理论操作，右列用我们的原始有量纲方程执行同一步骤。完整证明直接附在右列对应步骤下。

### 12.1 从“不会灭绝”走到“只剩一种长期结果”

<table><thead><tr><th width="50%">左列：文献的数学分析步骤</th><th width="50%">右列：原模型的对应计算</th></tr></thead><tbody>
<tr><td><strong>1. 文献步骤</strong><p><a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf">Teschl (2012), Ordinary Differential Equations and Dynamical Systems, §8.1</a></p><p>Teschl（2012）§8.1：先用紧致正不变区域约束平面轨迹，才能通过 Poincaré–Bendixson 讨论长期极限集。</p></td><td><strong>1. 我们的数学操作</strong><p>对原模型先引用 P3 的有界性和一致持续生存结果，使严格正初值的极限集紧致、留在正象限内部。</p></td></tr>
<tr><td><strong>2. 文献步骤</strong><p>再检验唯一共存平衡点、局部吸引性，并排除周期轨道；只有补齐这些条件，才能由局部结论走向全局收敛。</p></td><td><strong>2. 我们的数学操作</strong><p>在 P(X)=0、s&lt;X&lt;k 中确认唯一简单可行根，再使用 U1 或 U2 的判据，推出每个 x₀,y₀&gt;0 都趋向 E₂。</p><details><summary><strong>具体数学说明：12.1 的完整计算</strong></summary>
<p>原始系统为</p>
<p><img src="equations/math-22cf12f0d3ca.svg" alt="数学公式"/></p>
<p>正初值的解保持为正、全局存在并最终有界。条件 <code>s&lt;k</code> 等价于 <code>emk&gt;d\beta</code>，因此 <a href="../Detailed%20Explanation%20for%20Slide%2003/README.md">P3 的持续生存证明</a> 还给出统一正下界。于是每条正轨迹的 <code>\omega</code> 极限集非空、紧致，而且完全位于正象限内部。<code>\omega</code> 极限集指轨迹在无限长时间后反复接近的所有状态。</p>
<p>假设已经证明共存平衡点 <code>E_2</code> 唯一、局部渐近稳定，且不存在正周期轨道。任取一个正初值：</p>
<p>1. 若其极限集包含 <code>E_2</code>，轨迹会进入 <code>E_2</code> 的吸引邻域，从此收敛到它。</p>
<p>2. 若其极限集不含 <code>E_2</code>，由于正象限内没有别的平衡点，这个紧致极限集没有平衡点。Poincaré–Bendixson 定理要求它是周期轨道，与已经证明的排除结果矛盾。</p>
<p>因此每个正初值都收敛到 <code>E_2</code>。再结合其局部稳定性，就得到正象限内的全局渐近稳定性。</p>
<p>这条论证使用了“唯一平衡点”和“没有周期轨道”两个不同事实。仅有“唯一且局部稳定”不能自动排除远处的周期轨道；仅有“没有周期轨道”也不能自动排除多个稳定平衡点。</p>
</details></td></tr>
</tbody></table>

### 12.2 U1：用加权散度排除持续振荡

<table><thead><tr><th width="50%">左列：文献的数学分析步骤</th><th width="50%">右列：原模型的对应计算</th></tr></thead><tbody>
<tr><td><strong>1. 文献步骤</strong><p><a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf">Teschl (2012), Poincaré–Bendixson and Bendixson–Dulac framework</a></p><p>Bendixson–Dulac 的第一步是构造正的乘子 B(x,y)，对实际向量场求 ∂ₓ(BF)+∂ᵧ(BG)。</p></td><td><strong>1. 我们的数学操作</strong><p>对原始 F、G 选 B=x⁻¹(y/β)^(κ−1)，κ=2(rα/k)s²/d，逐项计算加权散度。</p></td></tr>
<tr><td><strong>2. 文献步骤</strong><p>散度严格同号可以排除内部周期轨道，但全局吸引仍要补齐正解有界、边界排斥与平衡点唯一性。</p></td><td><strong>2. 我们的数学操作</strong><p>记 L=k−1/α，散度上界含 (rα/k)(L−2s)；U1 条件 s≥L/2 保证负号，再与 12.1 的条件合用。</p><details><summary><strong>具体数学说明：12.2 的完整计算</strong></summary>
<p><strong>第一步：先证明共存点唯一，而且是 sink。</strong></p>
<p>共存点满足</p>
<p><img src="equations/math-cc283f909763.svg" alt="数学公式"/></p>
<p>在 <code>(s,k)</code> 上定义</p>
<p><img src="equations/math-832bcce80288.svg" alt="数学公式"/></p>
<p>U1 给出 <code>s\ge x_p</code>，因此这一整段上 <code>f'(x)\le0</code>。于是</p>
<p><img src="equations/math-033e6a281769.svg" alt="数学公式"/></p>
<p>连续且严格递减的函数恰有一个零点 <code>X</code>。由于 <code>P(x)=-xh(x)</code>，在这个根上</p>
<p><img src="equations/math-18d6dc8faddb.svg" alt="数学公式"/></p>
<p>所以这个唯一平衡点是双曲 sink。</p>
<p><strong>第二步：计算加权散度。</strong></p>
<p>设</p>
<p><img src="equations/math-e111eb58036c.svg" alt="数学公式"/></p>
<p>这些只是辅助记号和乘子，没有改变模型的变量或时间。对任意 <code>\kappa&gt;0</code>，<code>B</code> 在正象限内正且光滑。逐项求导：</p>
<p><img src="equations/math-1fcf4c31cc8f.svg" alt="数学公式"/></p>
<p>因为 <code>y&gt;0</code>，捕食者相关的两项满足严格上界</p>
<p><img src="equations/math-bbeb1e5d3996.svg" alt="数学公式"/></p>
<p>另外，对任意 <code>x&gt;0</code>，算术—几何平均不等式给出</p>
<p><img src="equations/math-1224f44f6221.svg" alt="数学公式"/></p>
<p>所以归一到正因子 <code>q</code> 后的散度严格小于</p>
<p><img src="equations/math-c1ba7e4eefe9.svg" alt="数学公式"/></p>
<p>这里除以正因子只用于判断符号，不是重新定义时间。用 <code>em/\beta=d/s</code>，选择使该上界最小的</p>
<p><img src="equations/math-2b395c03b1b2.svg" alt="数学公式"/></p>
<p>代回得到</p>
<p><img src="equations/math-fe9a70883518.svg" alt="数学公式"/></p>
<p>因此实际加权散度处处严格为负。<strong>即使 U1 取等号，严格负性仍然成立</strong>，因为前面关于 <code>y&gt;0</code> 的估计是严格的。</p>
<p><strong>第三步：为什么负散度禁止闭合轨道？</strong></p>
<p>假设存在正周期轨道，记它围成的内部区域为 <code>A</code>。正象限是凸的，这个闭合轨道的内部仍处于正象限；<code>B</code> 在其上无奇点。向量场沿轨道切向运动，所以穿过轨道的法向通量为零；乘正函数 <code>B</code> 后仍然切向。Green 公式却给出</p>
<p><img src="equations/math-4b144a32ce02.svg" alt="数学公式"/></p>
<p>矛盾。故没有正周期轨道。结合第一步的唯一 sink 与 12.1 的紧致极限集论证，所有正初值均收敛到它。</p>
</details></td></tr>
</tbody></table>

### 12.3 U2：选择权重，让混合项抵消

<table><thead><tr><th width="50%">左列：文献的数学分析步骤</th><th width="50%">右列：原模型的对应计算</th></tr></thead><tbody>
<tr><td><strong>1. 文献步骤</strong><p><a href="https://doi.org/10.1006/jmaa.2000.7343">Cantrell &amp; Cosner (2001), Dynamics of Predator–Prey Models with Beddington–DeAngelis Response</a></p><p>Cantrell–Cosner（2001）的相关 Lyapunov 思路是构造加权相对熵函数，再选择权重使捕食者与猎物的交叉项抵消。</p></td><td><strong>1. 我们的数学操作</strong><p>对 E₂=(X,Y)，取 V=(x−X−X ln(x/X))+c(y−Y−Y ln(y/Y))，c=e(β+Y)/β，沿原方程求导抵消混合项。</p></td></tr>
<tr><td><strong>2. 文献步骤</strong><p>完整 Lyapunov 检验须验证 V 非负、零点唯一、沿轨迹严格下降及子水平集的正向不变与紧致性。</p></td><td><strong>2. 我们的数学操作</strong><p>代入 f(x)=r(1−x/k)(1+αx)，U2：s≥(k−1/α)(1−r/m) 保证 V̇ 的符号，得到正象限内向 E₂ 的全局收敛。</p><details><summary><strong>具体数学说明：12.3 的完整计算</strong></summary>
<p><strong>第一步：U2 保证存在一个 <code>X\ge L</code> 的共存点。</strong></p>
<p>若 <code>s\ge L</code>，任意可行根都满足 <code>X&gt;s\ge L</code>。若 <code>s&lt;L</code>，由于 <code>f(L)=r</code>，</p>
<p><img src="equations/math-4dc2f0cfc288.svg" alt="数学公式"/></p>
<p>介值定理给出 <code>X\in[L,k)</code>；且 <code>L&gt;s</code>，所以它可行。取对应的 <code>Y=emX/d-\beta&gt;0</code>。这一阶段不需要预先假设唯一性。</p>
<p><strong>第二步：构造一个以该平衡点为唯一最低点的函数。</strong></p>
<p>定义</p>
<p><img src="equations/math-ee098b2c4829.svg" alt="数学公式"/></p>
<p>因为 <code>H_v=1-v_*/v</code>、<code>H_{vv}=v_*/v^2&gt;0</code>，<code>H</code> 在 <code>v=v_*</code> 取得唯一最小值零。并且 <code>v\to0^+</code> 或 <code>v\to\infty</code> 时 <code>H\to\infty</code>。</p>
<p>选取正权重</p>
<p><img src="equations/math-5ae040e4d086.svg" alt="数学公式"/></p>
<p>于是 <code>V\ge0</code>，且只有在 <code>(X,Y)</code> 等于零。有限的子水平集 <code>\{V\le V_0\}</code> 有界，并与两条坐标轴保持正距离。</p>
<p><strong>第三步：为什么正好选这个权重？</strong></p>
<p>利用平衡条件写成差值形式：</p>
<p><img src="equations/math-8a300cf5bf16.svg" alt="数学公式"/></p>
<p>沿轨迹求导，</p>
<p><img src="equations/math-40efa3cc159f.svg" alt="数学公式"/></p>
<p>含有 <code>(x-X)(y-Y)</code> 的两项之和为</p>
<p><img src="equations/math-6d2869bdf553.svg" alt="数学公式"/></p>
<p>等号正是由 <code>c=e(\beta+Y)/\beta</code> 保证的。因此</p>
<p><img src="equations/math-14e8f67369a7.svg" alt="数学公式"/></p>
<p><strong>第四步：弱阿利项为何需要 <code>X\ge L</code>？</strong></p>
<p>由 <code>f(x)=r+bx-ax^2</code>、<code>b=aL</code>，有</p>
<p><img src="equations/math-83d435307baf.svg" alt="数学公式"/></p>
<p>所以完整导数是</p>
<p><img src="equations/math-1028d5ff1156.svg" alt="数学公式"/></p>
<p>在正象限内，<code>X\ge L</code> 保证 <code>x+X-L\ge x&gt;0</code>。其余系数也严格为正，故</p>
<p><img src="equations/math-d28489fc6311.svg" alt="数学公式"/></p>
<p><strong>U2 取等号也没有问题。</strong> 即使得到 <code>X=L</code>，上述因子仍是 <code>x&gt;0</code>。</p>
<p><strong>第五步：唯一性与全局渐近稳定性。</strong></p>
<p>若还有另一个正平衡点，它作为常值解应满足 <code>\dot V=0</code>，与上面的唯一零点矛盾，故共存点唯一。任意正初值所在的 <code>V</code> 子水平集紧致且正向不变；严格 Lyapunov 判据或 LaSalle 不变性原理使轨迹收敛到唯一的零导数点。<code>V</code> 在它附近正定也给出稳定性，因此得到全局渐近稳定性。</p>
<p>文献提供的是加权消项的方法。本模型的增长函数、权重、参数条件与上述导数都已在这里重新代入并验证。</p>
</details></td></tr>
</tbody></table>

### 12.4 如何读懂“两个充分条件”与“九个检验”

<table><thead><tr><th width="50%">左列：文献的数学分析步骤</th><th width="50%">右列：原模型的对应计算</th></tr></thead><tbody>
<tr><td><strong>1. 文献步骤</strong><p><a href="../references/report-v9/Report_Group2_v9.pdf">Group 2 Report v9, Theorem 3.3 and nine sufficient tests</a></p><p>文献中的全局稳定条件是附带假设的充分判据；某项检验失败，并不意味着系统一定振荡或失稳。</p></td><td><strong>1. 我们的数学操作</strong><p>小组报告列出 U1–U9 九项检验：U1–U4、U7 同时保证唯一性；U5、U6、U8、U9 还需独立核查唯一简单可行根。</p></td></tr>
<tr><td><strong>2. 文献步骤</strong><p>比较实际参数不等式覆盖范围，而不是仅把两个证明方法的名称并列。</p></td><td><strong>2. 我们的数学操作</strong><p>U1：s≥L/2；U2：s≥L(1−r/m)。m&lt;2r 时 U2 更宽松，m&gt;2r 时 U1 更宽松；展开处保留完整比较与符号核验。</p><details><summary><strong>具体数学说明：12.4 的完整计算</strong></summary>
<p>因为 <code>L&gt;0</code>，U1 的下界是 <code>L/2</code>，U2 的下界是 <code>L(1-r/m)</code>。</p>
<p>- 若 <code>m&lt;2r</code>，U2 的下界更低，覆盖更多 <code>s</code>。</p>
<p>- 若 <code>m&gt;2r</code>，U1 的下界更低。</p>
<p>- 若 <code>m=2r</code>，两者相同。</p>
<p>- 若 <code>m\le r</code>，U2 的下界非正，所以只要 <code>0&lt;s&lt;k</code>，U2 自动满足。</p>
<p>两种检验都失败，仅表示这两条证明不能判定；不能据此断言一定振荡或不稳定。报告九个检验中，U1–U4、U7 自带唯一性结论；U5、U6、U8、U9 还需检查唯一简单可行根等各行条件。P13 会在多个平衡点的情形单独使用 U9 的“排除周期轨道”部分，不把它误写成唯一平衡点的全局稳定性。</p>
<p><a href="verify_global_tests.py">符号核验脚本</a> 精确检查 U1 散度、U2 混合项抵消及完整导数、U9 散度恒等式；<a href="figures/global-convergence.py">双语绘图代码</a> 使用原始时间求解模型，并检查三条轨迹的终点误差和 <code>V</code> 的下降。<a href="figures/global-convergence-values.json">示例参数与平衡点数据</a> 可直接复算。</p>
</details></td></tr>
</tbody></table>

