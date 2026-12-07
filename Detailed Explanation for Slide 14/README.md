[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 13](../Detailed%20Explanation%20for%20Slide%2013/README.md) · [返回总目录](../README.md)

# Slide 14 — 环境容量改变时，吸引域边界越过同一个初值

> Enrichment Moves the Basin Boundary

## 01 — Mathematical Questions（数学问题）

- 初始种群完全相同，为什么只改变环境容量 $`k`$ 就会改变最终到达的共存状态？
- 两个稳定平衡点是否发生了失稳，还是它们吸引的初始状态范围改变了？
- $`k_*\approx1.084977`$ 怎样算出？参数恰好处于边界与只保留六位小数有什么区别？

## 02 — Main Results（核心结果）

沿用 P13 的参数，但让环境容量 $`k`$ 变化：

![数学公式](equations/math-69bb121aa17e.svg)

**每一次运行都把 $`k`$ 固定。** 比较的是几套不同环境容量下的自治系统，从同一个初值出发；这里没有令 $`k=k(t)`$ 随时间改变。

在整个参数区间，低密度 sink、鞍点、高密度 sink 都持续存在。变动的 $`k`$ 会同时移动它们的位置和鞍点的稳定流形，也就移动了两吸引域的边界。

![环境容量变化时稳定流形在固定初始状态附近的位置](figures/boundary-zoom-zh.svg)

**读图：**三个小图都放大同一个相空间区域。横纵轴仍是猎物与捕食者的原始密度；黑点始终固定在 $`(0.12,4)`$，虚线是当前 $`k`$ 下的数值稳定流形。图像只取与这个初值邻近的边界分支。

| 环境容量 | 固定初值所在位置 | 长期结果 |
| --- | --- | --- |
| $`k=1.08`$ | 低密度吸引域 | $`(x,y)\to E_L(k)`$ |
| 精确边界穿越值 $`k=k_*`$，数值估计约 $`1.084977`$ | 鞍点稳定流形 | 若精确位于该流形，则 $`(x,y)\to E_S(k_*)`$ |
| $`k=1.09`$ | 高密度吸引域 | $`(x,y)\to E_H(k)`$ |

**这一变化发生时两个 sink 都保持稳定。** 核心问题是固定初值被分到哪个吸引域。阈值位置来自数值延拓；所提供的报告与代码支持一次观察到的边界穿越，但没有给出整个 $`[1,1.25]`$ 上“恰好一次”的严格证明。下面保留计算和证据范围。

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

**左列是文献的具体方法及前提，右列逐行对照我们的原方程和实际计算。** 完整解析证明、稳定流形积分、精度核对就在对应的右栏展开。数值穿越结果与严格唯一性证明明确分开。

### 14.1 先证明整个区间内三个平衡点都没有消失或失稳

<table><thead><tr><th width="50%">左列：文献的分析路径</th><th width="50%">右列：本模型的对应数学操作</th></tr></thead><tbody>
<tr><td><strong>1. 文献方法 / 数值步骤</strong><p><a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf">Teschl (2012), Ordinary Differential Equations and Dynamical Systems, local stability and invariant manifolds</a></p><p>Teschl（2012）§§7.1–7.2：判断整个参数区间的平衡分支是否保持存在，须证明根始终分离且双曲，不能只检验几张数值截图。</p></td><td><strong>1. 我们的实际操作</strong><p>对每个 k∈[1,5/4]，用本模型 P_k(X) 的三个不相交变号区间证明各有一个简单可行根，因此整个区间没有 Fold 碰撞。</p></td></tr>
<tr><td><strong>2. 文献方法 / 数值步骤</strong><p>稳定性验证要在所有三个分支上计算 T 和 D 的符号，不能从少数参数点直接推断整个区间。</p></td><td><strong>2. 我们的实际操作</strong><p>利用 P_k(X)=0 化简迹，证明全部三个根上 T&lt;0；三次根斜率使 D 为 +,−,+，所以两个外侧点始终是 Sink，中间点始终是 Saddle。</p><details><summary><strong>具体数学说明：14.1 的详细证明与数值证据</strong></summary>
<p>在这条参数路径上，<code>s=11/980</code> 不随 <code>k</code> 改变。平衡条件为</p>
<p><img src="equations/math-fbf105fbaf3f.svg" alt="数学公式" /></p>
<p>为简化根的符号计算，把多项式乘以正数 <code>k</code>：</p>
<p><img src="equations/math-4759d5363c25.svg" alt="数学公式" /></p>
<p>这不改变根，也没有改变原微分方程的变量或时间。</p>
<p><strong>三个分开的变号区间。</strong> 对所有 <code>1\le k\le5/4</code>，有</p>
<p><img src="equations/math-321f77dc9785.svg" alt="数学公式" /></p>
<p>因此三个互不重叠的区间</p>
<p><img src="equations/math-adaf9611f7d0.svg" alt="数学公式" /></p>
<p>各自至少有一个根。三次多项式最多有三个根，所以每段恰有一个，且全部简单。它们都满足 <code>s&lt;X&lt;k</code>，对应正的捕食者密度。于是整个区间都存在 <code>E_L(k),E_S(k),E_H(k)</code>，没有 fold 碰撞。</p>
<p><strong>稳定性也可一次证明。</strong> 在任意根上，</p>
<p><img src="equations/math-530a91dab3b9.svg" alt="数学公式" /></p>
<p>使用 <code>P_k(X)=0</code> 消去三次项，可得到精确恒等式</p>
<p><img src="equations/math-16b59f1332d8.svg" alt="数学公式" /></p>
<p>因为 <code>k\ge1</code>、<code>X&gt;0</code>，右端严格为负，所以所有三个平衡点的迹都为负。又由</p>
<p><img src="equations/math-d1d50ca3f9ad.svg" alt="数学公式" /></p>
<p>以及三个根处斜率依次为正、负、正，得到</p>
<p><img src="equations/math-bda7e3d86c5a.svg" alt="数学公式" /></p>
<p>两外分支在整个区间都是双曲 sink，中间始终是双曲鞍点。它们的节点／焦点外形可以变化，但不会失去吸引性；本次切换也没有经历 Hopf 失稳。</p>
<p><strong>两吸引域的全局结构同样保留。</strong> 因为 <code>4\le\alpha k\le5</code>，</p>
<p><img src="equations/math-27a99fe15d51.svg" alt="数学公式" /></p>
<p>P13 的负加权散度仍严格成立，<code>s&lt;k</code> 保证持续生存。将 P13 的极限集与边界论证逐个用于每个固定 <code>k</code>，仍得到两个吸引域及其共同的鞍点稳定流形边界。</p>
</details></td></tr>
</tbody></table>

### 14.2 把“边界越过初值”转成一个交点问题

<table><thead><tr><th width="50%">左列：文献的分析路径</th><th width="50%">右列：本模型的对应数学操作</th></tr></thead><tbody>
<tr><td><strong>1. 文献方法 / 数值步骤</strong><p><a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf">Teschl (2012), Stable Manifold Theory §7.2</a></p><p>Teschl（2012）§7.2：双曲鞍点的稳定流形可随参数连续追踪；与固定横截面的交点把吸引域边界几何问题转为标量方程。</p></td><td><strong>1. 我们的实际操作</strong><p>固定 y=4，只追踪靠近初值 z₀=(3/25,4) 的那支 W^s(E_S(k))，记交点横坐标为 χ(4,k)，阈值条件是 χ(4,k)=3/25。</p></td></tr>
<tr><td><strong>2. 文献方法 / 数值步骤</strong><p>必须区分“初值精确落在不变稳定流形上”和“把临界参数四舍五入”的数值近似；后者的轨迹最终可能离开鞍点。</p></td><td><strong>2. 我们的实际操作</strong><p>计算 χ(4,1.08)≈0.120664406652、χ(4,1.09)≈0.119343157133，估计阈值 k*≈1.084976819222；六位小数取值不能当成精确稳定流形条件。</p><details><summary><strong>具体数学说明：14.2 的详细证明与数值证据</strong></summary>
<p>对于每个固定 <code>k</code>，记解为 <code>\phi_t^{(k)}(z_0)</code>，稳定流形为</p>
<p><img src="equations/math-39abb5cb0204.svg" alt="数学公式" /></p>
<p>取同一条水平截面</p>
<p><img src="equations/math-8728338bb651.svg" alt="数学公式" /></p>
<p>本页追踪的是与 <code>(0.12,4)</code> 邻近的那一支交点，记为</p>
<p><img src="equations/math-2653d6dc814c.svg" alt="数学公式" /></p>
<p>这只是选定分支的记号；不声称整条稳定流形在每个截面上只有一个交点。只要所追踪的交点横截且该分支持续存在，稳定流形和解的参数依赖就使该交点随 <code>k</code> 连续变化。</p>
<p>固定初值 <code>z_0=(3/25,4)</code> 保持不动，因此边界通过它的条件为</p>
<p><img src="equations/math-71fd4310e7f0.svg" alt="数学公式" /></p>
<p>数值结果为</p>
<table><tbody><tr><td><code>k</code></td><td><code>\chi(4,k)</code> 的数值</td><td>与固定 <code>x_0=0.12</code> 的关系</td></tr><tr><td><code>1.08</code></td><td><code>0.120664406652</code></td><td>相关交点在初值右侧</td></tr><tr><td><code>1.084976819222\ldots</code></td><td><code>0.12</code></td><td>边界穿过初值</td></tr><tr><td><code>1.09</code></td><td><code>0.119343157133</code></td><td>相关交点在初值左侧</td></tr></tbody></table>
<p>结合 P13 的两个吸引域，初值相对于这条局部分界的位置改变，对应从低密度结果切换到高密度结果。这里比较的是<strong>初始位置相对边界的变化</strong>，不是把初值当作平衡点来计算特征值。</p>
<p>若一个精确参数 <code>k_*</code> 使 <code>z_0\in W^s(E_S(k_*))</code>，按稳定流形的定义，它的轨迹就趋向鞍点。十进制近似 <code>k=1.084977</code> 一般不使初值精确落在流形上；轨迹可能在鞍点附近停留很久，最后仍沿不稳定方向走向某个 sink。因此不能用四舍五入后的参数和长时间停留现象代替“精确趋向鞍点”的数学条件。</p>
</details></td></tr>
</tbody></table>

### 14.3 从稳定特征方向出发，数值定位阈值

<table><thead><tr><th width="50%">左列：文献的分析路径</th><th width="50%">右列：本模型的对应数学操作</th></tr></thead><tbody>
<tr><td><strong>1. 文献方法 / 数值步骤</strong><p><a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html">SciPy solve_ivp and brentq; Group 2 Figure 17 recomputation</a></p><p>数值分析先由鞍点负特征值对应的稳定特征向量构造近点，再以事件函数反向积分到截面，最后对交点残差作括区间求根。</p></td><td><strong>1. 我们的实际操作</strong><p>对每个 k 先求 E_S(k) 与稳定特征向量 v_s，从 E_S±εv_s 反向积分到 y=4，再用 Brent 法求 χ(4,k)−0.12=0。</p></td></tr>
<tr><td><strong>2. 文献方法 / 数值步骤</strong><p>SciPy solve_ivp 的事件积分与 brentq 的括区间求根给出数值估计；两种求解器一致以及有限网格单调，不能证明整个连续区间唯一穿越。</p></td><td><strong>2. 我们的实际操作</strong><p>DOP853、Radau 和两组 ε 得到近似相同的 k*≈1.084976819222。37 个 k 点的扫描支持一次穿越，但不足以严格证明整个 [1,1.25] 只穿越一次；页面明确标为数值证据。</p><details><summary><strong>具体数学说明：14.3 的详细证明与数值证据</strong></summary>
<p><strong>步骤一：对给定 <code>k</code> 求鞍点。</strong> 求出 <code>P_k</code> 的三个可行根，取中间根 <code>X_S(k)</code>，由 <code>Y_S=980X_S/11-1</code> 恢复捕食者坐标。计算原向量场的 Jacobian，取其负特征值对应向量 <code>v_s</code>。</p>
<p><strong>步骤二：从稳定切线近似出发反向积分。</strong> 采用一个按捕食者坐标控制的种子位移：</p>
<p><img src="equations/math-4a3244fe5faf.svg" alt="数学公式" /></p>
<p>沿原方程向更小的时间积分，直到第一次到达所选截面 <code>y=4</code>，以事件定位得到猎物坐标 <code>\chi(4,k)</code>。种子位于流形的切线上，因而带有截断误差；使用不同 <code>\varepsilon</code> 进行检查。</p>
<p><strong>步骤三：对交点残差求根。</strong> 使用</p>
<p><img src="equations/math-2c48d92122e5.svg" alt="数学公式" /></p>
<p>作为标量残差，在已观察到异号的区间上使用 Brent 法。原报告用两个紧邻参数形成括区间；本页在 <code>[1.0849,1.0851]</code> 上重算。</p>
<table><tbody><tr><td>检查组</td><td>积分器</td><td>稳定切线种子位移</td><td>相对／绝对容差</td><td>最大时间步长</td></tr><tr><td>主计算</td><td>DOP853</td><td><code>10^{-5}</code></td><td><code>10^{-10}/10^{-13}</code></td><td><code>0.1</code></td></tr><tr><td>加密检查</td><td>Radau</td><td><code>10^{-6}</code></td><td><code>10^{-11}/10^{-14}</code></td><td><code>0.05</code></td></tr></tbody></table>
<p>本页重算得到</p>
<p><img src="equations/math-ada32052c771.svg" alt="数学公式" /></p>
<p>两值相差约 <code>3.5\times10^{-13}</code>，并与报告保存的估计一致。这是数值一致性检查，不是严格区间误差界。<code>k=1.08</code> 和 <code>1.09</code> 的正向轨迹积分到 <code>t=160</code>，分别接近</p>
<p><img src="equations/math-77363236f17c.svg" alt="数学公式" /></p>
<p><strong>如何理解 slide 的“整个区间恰好穿越一次”？</strong> 原重算脚本在 <code>[1,1.25]</code> 上保存了 37 个截面采样点；它检查这些点的 <code>\chi</code> 依次下降，并检查两种求解器的交点差异小于 <code>10^{-8}</code>。这些结果支持图示中的单次切换。有限采样上的下降不能证明采样点之间处处单调，也不能单独证明整个连续区间没有其他零点。当前报告 §4.6、所附数据与脚本没有提供进一步的解析单调性或严格区间验证，因此这里把该部分标为<strong>数值证据</strong>。</p>
<p>已经解析证明的是 14.1 的“整个区间保持三点、两个 sink 稳定、无周期轨道及鞍点环”；已经数值复算的是相关稳定流形的交点、显示出的阈值和两个初值结果。两种结论各有明确的支撑步骤。</p>
<p><a href="figures/basin-switching.py">本页绘图与核验程序</a> · <a href="figures/basin-switching-checks.json">本页重算结果</a> · <a href="../references/report-v9/Figure_Data/Figure_17_Numerical_Switching_Threshold.json">报告原始阈值记录</a> · <a href="../references/report-v9/Figure_Data/Figure_17_Basin_Boundary_Section_Crossings.csv">报告原始截面数据</a> · <a href="../references/report-v9/Report_Group2_v9.pdf">报告 §4.6 / Figure 17</a></p>
</details></td></tr>
</tbody></table>

