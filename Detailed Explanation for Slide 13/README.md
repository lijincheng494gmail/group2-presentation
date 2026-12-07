[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 12](../Detailed%20Explanation%20for%20Slide%2012/README.md) · [下一页：Slide 14](../Detailed%20Explanation%20for%20Slide%2014/README.md)

# Slide 13 — 两个稳定共存状态，各自吸引哪些初值

> Two Basins of Attraction in Case A

## 01 — Mathematical Questions（数学问题）

- 同一组参数可以有两个稳定共存点，那么一条轨迹最后去哪个？
- 图中穿过鞍点的虚线是什么，为什么它能分隔两种结果？
- 怎样证明除了两个吸引域和这条边界，没有周期振荡等其他长期去向？

## 02 — Main Results（核心结果）

**吸引域（basin of attraction）**是所有最终走向某个吸引平衡点的初始状态的集合。**鞍点的稳定流形**则由最终走向鞍点的初始状态组成；它在相平面中是一条曲线，没有二维的内部。

这里固定报告的 Case A 参数：

![数学公式](equations/math-2a7355bc1c5f.svg)

| 平衡点 | 坐标 | 局部类型 |
| --- | --- | --- |
| $`E_L`$：低密度共存点 | $`(1/20,38/11)`$ | 吸引焦点 |
| $`E_S`$：中间共存点 | $`(3/20,136/11)`$ | 鞍点 |
| $`E_H`$：高密度共存点 | $`(11/20,48)`$ | 吸引焦点 |

这一组参数满足

![数学公式](equations/math-a9ac48e62623.svg)

配合三个平衡点的结构，该严格不等式排除周期轨道与鞍点环，得到完整的正象限分解：

![数学公式](equations/math-c8cbdbede9d3.svg)

$`\dot\cup`$ 表示互不重叠的并集；$`\partial_\Omega`$ 表示只考虑正象限内部的边界。两侧的轨迹分别趋向两个 sink，边界上的轨迹趋向鞍点。

![Case A中的鞍点稳定流形与两个不同初值的长期去向](figures/two-basins-zh.svg)

**读图：**左图每个点代表两种群当前密度，虚线是数值计算的 $`W^s(E_S)`$，实线是随时间演化的轨迹。纵轴用分段对数刻度兼顾低密度和高密度，轴上数值仍是原始密度。右图把同两条轨迹的猎物密度按原始时间画出。固定 $`y_0=4`$，$`x_0=0.12`$ 趋向 $`E_L`$，$`x_0=0.24`$ 趋向 $`E_H`$。

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

**每行左侧给出文献理论与具体计算顺序，右侧按相同顺序展示我们的方程、谱判定、稳定流形计算和数值核查。** 完整推导就在右栏步骤下面展开。

### 13.1 先确认有两个 sink 和一个 saddle

<table><thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：本模型的对应步骤</th></tr></thead><tbody>
<tr><td><strong>1. 文献方法 / 适用条件</strong><p><a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf">Teschl (2012), Ordinary Differential Equations and Dynamical Systems, §7.1</a></p><p>Teschl（2012）§7.1：先求所有共存平衡点，再分别用 Jacobian 的迹、行列式和特征值判断 Sink 与 Saddle。</p></td><td><strong>1. 我们实际的数学计算</strong><p>我们在 Case A 把平衡三次式精确分解成三个可行根；逐点计算 D_j=d(1−s/X_j)P′(X_j) 和 T_j，得到两个外侧吸引焦点和中间鞍点。</p></td></tr>
<tr><td><strong>2. 文献方法 / 适用条件</strong><p>两个 Sink 说明存在两个局部吸引子，但不能单凭它们的存在就确定整个相平面的吸引域。</p></td><td><strong>2. 我们实际的数学计算</strong><p>将三点记为 E_L、E_S、E_H，保存实际坐标；接下来通过加权散度排除周期运动，再用稳定流形划分吸引域。</p><details><summary><strong>具体数学说明：13.1 的完整计算与依据</strong></summary>
<p>沿用原模型</p>
<p><img src="equations/math-d88d82f0bf98.svg" alt="数学公式" /></p>
<p>本例中</p>
<p><img src="equations/math-bb51071943d1.svg" alt="数学公式" /></p>
<p>三个根都位于 <code>(s,k)</code>，且捕食者坐标满足</p>
<p><img src="equations/math-59301fff79be.svg" alt="数学公式" /></p>
<p>逐一代入，得到 <code>E_L,E_S,E_H</code> 的表中坐标。由 <a href="../Detailed%20Explanation%20for%20Slide%2007/README.md">P7 的恒等式</a>，</p>
<p><img src="equations/math-7b7c042c7447.svg" alt="数学公式" /></p>
<p>精确计算为</p>
<table><tbody><tr><td>点</td><td>迹 <code>T</code></td><td>行列式 <code>D</code></td><td>特征值判别量 <code>T^2-4D</code></td></tr><tr><td><code>E_L</code></td><td><code>-3163/4900</code></td><td><code>38/245&gt;0</code></td><td><code>-4891431/24010000&lt;0</code></td></tr><tr><td><code>E_S</code></td><td><code>-9631/14700</code></td><td><code>-544/3675&lt;0</code></td><td><code>220704961/216090000&gt;0</code></td></tr><tr><td><code>E_H</code></td><td><code>-8573/4900</code></td><td><code>192/245&gt;0</code></td><td><code>-1767671/24010000&lt;0</code></td></tr></tbody></table>
<p>因此外侧两点的特征值为实部负的共轭复数，属于吸引焦点；中间点的两个实特征值异号，属于鞍点。外侧的“局部吸引”还没有告诉我们整个吸引域有多大，需要后面的全局论证。</p>
</details></td></tr>
</tbody></table>

### 13.2 用严格负的加权散度排除循环

<table><thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：本模型的对应步骤</th></tr></thead><tbody>
<tr><td><strong>1. 文献方法 / 适用条件</strong><p><a href="../references/report-v9/Report_Group2_v9.pdf">Bendixson–Dulac framework; Case A multiplier derived in Group 2 Report v9</a></p><p>Bendixson–Dulac 分析首先针对实际向量场选取乘子 B，再计算 ∂ₓ(BF)+∂ᵧ(BG) 的符号。</p></td><td><strong>1. 我们实际的数学计算</strong><p>对原始 F、G 构造 B=(β+y)/(xy f(x))，加权散度的符号可化为 xf′(x)/f(x)−d/m 的符号。</p></td></tr>
<tr><td><strong>2. 文献方法 / 适用条件</strong><p>严格负散度用来排除选定区域内的闭合轨道及相关鞍点环，但还需证明轨迹有界与边界不能吸引内部轨迹。</p></td><td><strong>2. 我们实际的数学计算</strong><p>代入 f(x)=r(1−x/k)(1+αx)，验证 Case A 满足报告 U9 不等式；结合 P3 的 Permanence 限制正初值的长期极限集。</p><details><summary><strong>具体数学说明：13.2 的完整计算与依据</strong></summary>
<p><strong>第一步：确认可能的闭合轨道位于 <code>0&lt;x&lt;k</code>。</strong></p>
<p>在正周期轨道的猎物最大值处，<code>\dot x=0</code> 且 <code>y&gt;0</code>，因此</p>
<p><img src="equations/math-1ad5056b9848.svg" alt="数学公式" /></p>
<p>所以该最大值小于 <code>k</code>。鞍点同宿环的非平衡部分也有相同的最大值约束；其平衡端点本身满足 <code>X&lt;k</code>。因此相关闭合曲线及其内部均处于 <code>0&lt;x&lt;k,\ y&gt;0</code>，那里 <code>f(x)&gt;0</code>。</p>
<p><strong>第二步：选乘子并逐项求导。</strong></p>
<p>取</p>
<p><img src="equations/math-0f5ca73b359f.svg" alt="数学公式" /></p>
<p>直接化简原向量场得到</p>
<p><img src="equations/math-2d5374a0bce8.svg" alt="数学公式" /></p>
<p>于是</p>
<p><img src="equations/math-3b2ce0996680.svg" alt="数学公式" /></p>
<p>分母为正；只需控制</p>
<p><img src="equations/math-7c9c029037d2.svg" alt="数学公式" /></p>
<p><strong>第三步：求这个函数的最大值。</strong></p>
<p>求导得</p>
<p><img src="equations/math-4e725cb6901b.svg" alt="数学公式" /></p>
<p>由 <code>\alpha k&gt;1</code>，在 <code>(0,k)</code> 内只有一个临界点</p>
<p><img src="equations/math-c253bab7e459.svg" alt="数学公式" /></p>
<p><code>R</code> 先增后减，且 <code>R(0)=0</code>、<code>R(x)\to-\infty</code> 当 <code>x\to k^-</code>。代入临界点得到</p>
<p><img src="equations/math-167ce6a2acb3.svg" alt="数学公式" /></p>
<p>所以 PPT 的严格条件保证加权散度处处严格为负。本例 <code>\alpha k=4</code>，最大值是 <code>1/5</code>，而 <code>d/m=100/147&gt;1/5</code>。</p>
<p><strong>第四步：排除周期轨道和鞍点环。</strong></p>
<p>若闭合轨道或由鞍点与同宿轨迹组成的环围成区域 <code>A</code>，沿边界的加权向量场是切向的，所以法向通量为零。但是</p>
<p><img src="equations/math-aae45b9a2ec1.svg" alt="数学公式" /></p>
<p>Green 公式产生矛盾。对于经过鞍点的环，可先挖去一个半径趋零的小圆，再取极限；向量场及 <code>B</code> 在鞍点附近光滑，小圆上的额外通量趋零。因此两类循环都不可能存在。</p>
<p>这个不等式本身不保证平衡点唯一。它与 Case A 的三个根共同使用，得到的是两个吸引域的分类；与唯一简单根共同使用时，才可用于 P12 型的单一全局吸引结论。</p>
</details></td></tr>
</tbody></table>

### 13.3 为什么边界正是鞍点的稳定流形

<table><thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：本模型的对应步骤</th></tr></thead><tbody>
<tr><td><strong>1. 文献方法 / 适用条件</strong><p><a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf">Teschl (2012), Stable Manifold Theory §7.2</a></p><p>Teschl（2012）§7.2：双曲鞍点具有一维 Stable Manifold（稳定流形），在局部与负特征值对应特征向量相切。</p></td><td><strong>1. 我们实际的数学计算</strong><p>对于中间平衡点 E_S，定义 W^s(E_S)={z₀:Φ_t(z₀)→E_S}，在正相空间追踪它的两条分支。</p></td></tr>
<tr><td><strong>2. 文献方法 / 适用条件</strong><p>把稳定流形的局部结构与有界性、一致持续生存和无周期轨道结论组合，才能证明两类吸引域的共同边界。</p></td><td><strong>2. 我们实际的数学计算</strong><p>在本 Case A 中，稳定流形将趋向 E_L 的 B_L 与趋向 E_H 的 B_H 分开；恰好处于稳定流形上的点趋向 E_S。</p><details><summary><strong>具体数学说明：13.3 的完整计算与依据</strong></summary>
<p>记原系统的解映射为 <code>\phi_t(z_0)</code>，其中 <code>z_0=(x_0,y_0)\in\Omega</code>。定义</p>
<p><img src="equations/math-4e91043a66e9.svg" alt="数学公式" /></p>
<p><strong>先证明每个正初值一定属于这三者之一。</strong> 本例 <code>s=11/980&lt;1=k</code>，P3 保证紧致且位于内部的极限集。若一个极限集包含任一 sink，轨迹进入其吸引邻域并收敛。如果它不含平衡点，Poincaré–Bendixson 要求它是周期轨道，已被排除。若它只包含鞍点 <code>E_S</code> 及其他非平衡轨迹，广义平面极限集定理要求构成返回该鞍点的连接图；这里只有一个鞍点，因而需要鞍点同宿环，也已被排除。最后只剩单点极限 <code>E_L</code>、<code>E_S</code> 或 <code>E_H</code>。</p>
<p>解的极限唯一，故三个集合互不相交，并覆盖 <code>\Omega</code>。</p>
<p><strong>再证明这条稳定流形确实是两吸引域的共同边界。</strong></p>
<p>1. 鞍点的两支不稳定流形离开 <code>E_S</code> 后，各自必须趋向一个 sink。它们不可能返回 <code>E_S</code>，否则会构成已排除的同宿环。</p>
<p>2. 两支不能趋向同一个 sink。若它们都趋向 <code>E_L</code>（或都趋向 <code>E_H</code>），两条互不相交的异宿弧连同鞍点和该 sink 会构成一条闭合 Jordan 曲线。沿两条轨道的加权场法向通量为零，而内部的加权散度严格为负，再次与 Green 公式矛盾。端点可用趋零的小邻域截断；在焦点处可选局部正定 Lyapunov 函数的小椭圆，额外通量趋零。因此两支分别趋向两个不同的 sink。</p>
<p>3. 局部鞍点结构使稳定流形两侧的点经不同的不稳定方向离开，分别进入两个 sink 的开吸引域。对任意 <code>z\in W^s(E_S)</code>，沿正时间把它送入这个局部邻域，再利用有限时间流映射的局部可逆性拉回，即知 <code>z</code> 的任意邻域都包含两个吸引域的点。</p>
<p>4. 反过来，两个 sink 的吸引域都开：进入吸引邻域的轨迹，其足够接近的初值也会在有限时间后进入。同三分解结合，任一吸引域的内部边界点只能属于 <code>W^s(E_S)</code>。</p>
<p>这给出</p>
<p><img src="equations/math-ed45333f946d.svg" alt="数学公式" /></p>
<p>“鞍点不稳定”和“边界上的轨迹趋向鞍点”可以同时成立：稳定流形只占一条曲线；离开这条曲线的任意小扰动可以被不稳定方向放大，随后走向某个 sink。</p>
</details></td></tr>
</tbody></table>

### 13.4 图上的边界和轨迹如何计算

<table><thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：本模型的对应步骤</th></tr></thead><tbody>
<tr><td><strong>1. 文献方法 / 适用条件</strong><p><a href="../references/report-v9/Data_Generation/Figure_17_Recompute_Basin_Switching.py">Teschl (2012), §7.2; original Figure 17 numerical computations</a></p><p>数值计算稳定流形的步骤是：由鞍点的稳定特征向量在其附近生成两个种子点，再反向积分追踪两条分界曲线。</p></td><td><strong>1. 我们实际的数学计算</strong><p>在 E_S 求负特征值 λ_s 与特征向量 v_s，从 E_S±εv_s 沿原始微分方程反向积分，得到分界两支。</p></td></tr>
<tr><td><strong>2. 文献方法 / 适用条件</strong><p>还要从分界两侧分别取不同初值做正向积分，确认它们到达不同的稳定共存点，并检查数值精度与种子尺度。</p></td><td><strong>2. 我们实际的数学计算</strong><p>对选定初值正向积分，核对终点靠近 E_L 或 E_H；原始数据、轨迹图、种子与误差设置全部保留在右栏展开。</p><details><summary><strong>具体数学说明：13.4 的完整计算与依据</strong></summary>
<p>在 <code>E_S</code> 计算 Jacobian 的负特征值 <code>\lambda_s&lt;0</code> 和对应向量 <code>v_s</code>。在鞍点两侧取小位移</p>
<p><img src="equations/math-14e80c2f1aa7.svg" alt="数学公式" /></p>
<p>由于线性特征向量只给出切线，这些点是稳定流形起点的近似。将 <code>\varepsilon</code> 减小并收紧积分容差，可以检查计算曲线是否稳定。正向时间会把稳定流形上的点压向鞍点，因此反向积分可把邻近鞍点的一小段延伸出来。这里“反向”只是让数值求解器向更小的原始时间积分，没有改变方程或进行无量纲化。</p>
<p>本页虚线使用报告 <a href="../references/report-v9/Figure_Data/Figure_17_Saddle_Manifold_at_k_1.csv">Figure 17 的稳定流形数据</a>。曲线可能弯曲；不能只凭“在鞍点左边或右边”判断所有初值的吸引域，也不能假设整条稳定流形在每个水平截面都只有一个交点。</p>
<p>图中两条轨迹从 <code>(0.12,4)</code> 和 <code>(0.24,4)</code> 出发，在原始时间积分到 <code>t=160</code>。它们分别接近 <code>E_L</code>、<code>E_H</code>；<a href="figures/two-basins.py">绘图与核验代码</a> 还用精确有理数检查三个根和局部谱，终点误差保存在 <a href="figures/two-basins-values.json">核验结果</a>。图中时间曲线显示到 <code>t=70</code>。</p>
<p>报告对应位置：<a href="../references/report-v9/Report_Group2_v9.pdf">Theorem 3.4(i)</a> 给出 Case A 的精确局部分类，Theorem 3.3(iii)/Table 7 的 U9 提供散度计算，§4.6/Figure 17 提供相图与数值数据。上面的 13.2–13.3 是基于这些工具补出的完整吸引域论证；报告的局部分类与数值图本身不替代这一步。</p>
</details></td></tr>
</tbody></table>

