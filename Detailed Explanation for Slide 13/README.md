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

两列都提供可独立阅读的完整计算。左列注明原文位置，展开来源中的方程、证明与必要的中间代数；右列保留我们原模型的全部对应推导。点击两边的“具体数学说明”即可并排阅读。

### 13.1 先确认有两个 sink 和一个 saddle

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Teschl，§9.2，Problem 9.5（Duffing 方程），p. 261；§9.1 线性稳定性</strong>：<a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=272">作者原文</a>。原文给出方程并要求分类平衡点；左侧把该习题的实际 Jacobian 和特征值计算展开，右侧对 Case A 做同层次的计算。</p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>1. 原文给出的方程与本栏采用的情形。</strong> Problem 9.5 给出
<img src="equations/math-ccfcfdebc7d7.svg" alt="\ddot u=-\delta\dot u+u-u^3,\qquad\delta\ge0." />
为比较“两吸引点加一鞍点”，这里取其中的 <img src="equations/inline-28c5f4f559bc.svg" alt="\delta&gt;0" align="middle" /> 情形。令 <img src="equations/inline-ed8bbbce4e30.svg" alt="v=\dot u" align="middle" />，写成
<img src="equations/math-9f6ec0aa5e51.svg" alt="\dot u=v,\qquad\dot v=u-u^3-\delta v." />
下面是对原文所要求计算的逐步解答，不把这个 Duffing 方程当成我们的生态模型。</p>
<p><strong>2. 先求全部平衡点。</strong> 两个右端同时为零要求
<img src="equations/math-b29858a888ec.svg" alt="v=0,\qquad u-u^3=u(1-u)(1+u)=0." />
所以恰有
<img src="equations/math-60325b5f99d8.svg" alt="Q_- =(-1,0),\qquad Q_0=(0,0),\qquad Q_+=(1,0)." />
这一步只得到位置，尚未得到稳定性。</p>
<p><strong>3. 对原方程求 Jacobian。</strong> 四个偏导为 <img src="equations/inline-008ae38b46cb.svg" alt="\partial_u\dot u=0" align="middle" />、<img src="equations/inline-5618ab5d89b3.svg" alt="\partial_v\dot u=1" align="middle" />、<img src="equations/inline-bd5d95cebb13.svg" alt="\partial_u\dot v=1-3u^2" align="middle" />、<img src="equations/inline-1cf0d148ed27.svg" alt="\partial_v\dot v=-\delta" align="middle" />，故
<img src="equations/math-81beb73cbdc1.svg" alt="J_D(u,v)=\begin{pmatrix}0&amp;1\\1-3u^2&amp;-\delta\end{pmatrix}." />
在中间点，
<img src="equations/math-332f42f8632b.svg" alt="J_D(Q_0)=\begin{pmatrix}0&amp;1\\1&amp;-\delta\end{pmatrix},\quad T_0=-\delta,\quad D_0=-1." />
特征多项式与根为
<img src="equations/math-f6a75b02e3eb.svg" alt="\lambda^2+\delta\lambda-1=0,\qquad\lambda_\pm=\frac{-\delta\pm\sqrt{\delta^2+4}}2." />
由于 <img src="equations/inline-e3e301fef30f.svg" alt="\sqrt{\delta^2+4}&gt;\delta" align="middle" />，一根正、一根负，所以 <img src="equations/inline-f9d31c937ed8.svg" alt="Q_0" align="middle" /> 是双曲鞍点。</p>
<p><strong>4. 再计算两外侧点。</strong> 在 <img src="equations/inline-13b0bfcfc072.svg" alt="u=\pm1" align="middle" />，
<img src="equations/math-709841618369.svg" alt="J_D(Q_\pm)=\begin{pmatrix}0&amp;1\\-2&amp;-\delta\end{pmatrix},\quad T_\pm=-\delta&lt;0,\quad D_\pm=2&gt;0," />
<img src="equations/math-f45c4164c717.svg" alt="\lambda^2+\delta\lambda+2=0,\qquad\lambda_{1,2}=\frac{-\delta\pm\sqrt{\delta^2-8}}2." />
当 <img src="equations/inline-a7c526a00e75.svg" alt="0&lt;\delta&lt;2\sqrt2" align="middle" /> 时为吸引焦点；<img src="equations/inline-3e2fda155f4e.svg" alt="\delta&gt;2\sqrt2" align="middle" /> 时为吸引节点；等号时为重负特征值的吸引节点。三种情况下都是双曲 sink，因为所有特征值实部严格为负。<img src="equations/inline-24ed25c6587e.svg" alt="\delta=0" align="middle" /> 不属于这里讨论的两 sink 情形。</p>
<p><strong>5. 对应到右列。</strong> 原文方程中的三个根是 <img src="equations/inline-134f7be29b90.svg" alt="-1,0,1" align="middle" />，所以计算直接代入；我们模型的三个根来自可行区间内的三次平衡式，还要检查捕食者坐标为正。随后两边都计算 <img src="equations/inline-e7524e4f4fe3.svg" alt="T,D,T^2-4D" align="middle" />，先确定局部类型。吸引域的完整边界仍需 13.2–13.3 的全局论证。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们实际的数学计算</strong>
<p>我们在 Case A 把平衡三次式精确分解成三个可行根；逐点计算 D_j=d(1−s/X_j)P′(X_j) 和 T_j，得到两个外侧吸引焦点和中间鞍点。</p>
<strong>2. 我们实际的数学计算</strong>
<p>将三点记为 E_L、E_S、E_H，保存实际坐标；接下来通过加权散度排除周期运动，再用稳定流形划分吸引域。</p>
<details><summary><strong>具体数学说明：13.1 的完整计算与依据</strong></summary>
<p>沿用原模型</p>
<p><img src="equations/math-d88d82f0bf98.svg" alt="数学公式"></p>
<p>本例中</p>
<p><img src="equations/math-bb51071943d1.svg" alt="数学公式"></p>
<p>三个根都位于 <code>(s,k)</code>，且捕食者坐标满足</p>
<p><img src="equations/math-59301fff79be.svg" alt="数学公式"></p>
<p>逐一代入，得到 <img src="equations/inline-3d3cb3cb90f1.svg" alt="E_L,E_S,E_H" align="middle" /> 的表中坐标。由 <a href="../Detailed%20Explanation%20for%20Slide%2007/README.md">P7 的恒等式</a>，</p>
<p><img src="equations/math-7b7c042c7447.svg" alt="数学公式"></p>
<p>精确计算为</p>
<table><tbody><tr><td>点</td><td>迹 <img src="equations/inline-e632b7095b0b.svg" alt="T" align="middle" /></td><td>行列式 <img src="equations/inline-3f39d5c348e5.svg" alt="D" align="middle" /></td><td>特征值判别量 <img src="equations/inline-db5528716486.svg" alt="T^2-4D" align="middle" /></td></tr><tr><td><img src="equations/inline-146a7740d8a8.svg" alt="E_L" align="middle" /></td><td><code>-3163/4900</code></td><td><img src="equations/inline-572f89452577.svg" alt="38/245&gt;0" align="middle" /></td><td><img src="equations/inline-35be3d4712c9.svg" alt="-4891431/24010000&lt;0" align="middle" /></td></tr><tr><td><img src="equations/inline-c23f8c6cbb98.svg" alt="E_S" align="middle" /></td><td><code>-9631/14700</code></td><td><img src="equations/inline-dd0e9bf100ed.svg" alt="-544/3675&lt;0" align="middle" /></td><td><img src="equations/inline-d5b376542708.svg" alt="220704961/216090000&gt;0" align="middle" /></td></tr><tr><td><img src="equations/inline-92780dc9a20a.svg" alt="E_H" align="middle" /></td><td><code>-8573/4900</code></td><td><img src="equations/inline-b81cd37b0e0b.svg" alt="192/245&gt;0" align="middle" /></td><td><img src="equations/inline-8f4ff67540eb.svg" alt="-1767671/24010000&lt;0" align="middle" /></td></tr></tbody></table>
<p>因此外侧两点的特征值为实部负的共轭复数，属于吸引焦点；中间点的两个实特征值异号，属于鞍点。外侧的“局部吸引”还没有告诉我们整个吸引域有多大，需要后面的全局论证。</p>
</details>
</td>
</tr></tbody>
</table>

### 13.2 用严格负的加权散度排除循环

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，Lemma 3.2.3(ii)，p. 4；Teschl，Problems 7.11–7.12 与 9.5</strong>：<a href="https://doi.org/10.1016/j.mbs.2011.07.003">论文 DOI</a>、<a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=238">Green 公式判据</a>。先列论文真正使用的乘子与散度，再用原文阻尼振子例子展开闭轨道、鞍点环与有界性的区别。</p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>先核对生态学论文的实际操作。</strong> Haque (2011) 对 <img src="equations/inline-7d1386e57839.svg" alt="Q=au+bv+c" align="middle" /> 与
<img src="equations/math-09673d2963fb.svg" alt="F_1=ru(1-u/k)-muv/Q,\qquad F_2=emuv/Q-dv-hv^2" />
取 <img src="equations/inline-ae8ed8b421ff.svg" alt="B_H=1/(uv)" align="middle" />。乘进去得到
<img src="equations/math-daf52fddb4ca.svg" alt="B_HF_1=r(1-u/k)/v-m/Q,\qquad B_HF_2=em/Q-d/u-hv/u." />
所以直接求导为
<img src="equations/math-9260288bb44a.svg" alt="\partial_u(B_HF_1)=-r/(kv)+ma/Q^2,\qquad\partial_v(B_HF_2)=-emb/Q^2-h/u," />
<img src="equations/math-91e14c3bb8b8.svg" alt="\mathcal D_H=-r/(kv)+m(a-eb)/Q^2-h/u&lt;0\quad\text{若 }a\le eb." />
论文用这一步排除正周期轨道；其 p. 4 显示式的因子问题与逐项核对见 <a href="../Detailed%20Explanation%20for%20Slide%2012/README.md">12.2</a>。右侧 U9 使用另一种乘子，所以需要重新算出最大值条件，而不能照搬 <img src="equations/inline-0ed0ccd6a9db.svg" alt="a\le eb" align="middle" />。</p>
<p>下面用 Teschl 原文中的具体阻尼方程完整展开通量证明和其他必要步骤；方程与证明来源分别注明。</p>
<p><strong>1. 将原文两个问题接起来。</strong> Problem 7.11 要求证明阻尼振子 <img src="equations/inline-d410e9c97114.svg" alt="\ddot u+p(u)\dot u+q(u)=0" align="middle" /> 在 <img src="equations/inline-6e8b8084ffa5.svg" alt="p(u)&gt;0" align="middle" /> 时无周期轨道。Problem 9.5 的 Duffing 方程是 <img src="equations/inline-46c8c1aab70e.svg" alt="p(u)=\delta&gt;0" align="middle" />、<img src="equations/inline-a1a8b7a2e9ad.svg" alt="q(u)=u^3-u" align="middle" /> 的具体情形：
<img src="equations/math-26f3b68a1713.svg" alt="F_D(u,v)=\bigl(v,\ u-u^3-\delta v\bigr)." />
以下是按原文 Green 公式提示完成的计算。</p>
<p><strong>2. 乘子与散度的完整计算。</strong> 取 <img src="equations/inline-d51e2c1bd3e0.svg" alt="B_D=1" align="middle" />，则
<img src="equations/math-b449328f5b07.svg" alt="\partial_u(B_DF_{D,1})=\partial_u v=0," />
<img src="equations/math-612055957207.svg" alt="\partial_v(B_DF_{D,2})=\partial_v(u-u^3-\delta v)=-\delta." />
于是整个平面上
<img src="equations/math-9fc3686de648.svg" alt="\nabla\cdot(B_DF_D)=-\delta&lt;0." />
整个平面单连通，乘子没有奇点，所以无需另找区域来避开分母。</p>
<p><strong>3. 排除周期轨道。</strong> 若轨道围成正面积区域 <img src="equations/inline-559aead08264.svg" alt="A" align="middle" />，沿该轨道的法向通量为零。Green 公式却要求
<img src="equations/math-f0afa2edd23c.svg" alt="0=\oint_{\partial A}F_D\cdot n\,ds=\iint_A(-\delta)\,du\,dv=-\delta\,\operatorname{Area}(A)&lt;0." />
矛盾。因此没有非平凡周期轨道。</p>
<p><strong>4. 为什么同样排除鞍点环？</strong> 对通过鞍点的闭合轨道图，在平衡点周围删去半径 <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" /> 的小圆。剩余轨道弧上仍没有法向通量；圆弧长度为 <img src="equations/inline-13fbb8825534.svg" alt="O(\varepsilon)" align="middle" />，而光滑向量场在平衡点附近为 <img src="equations/inline-13fbb8825534.svg" alt="O(\varepsilon)" align="middle" />，额外通量是 <img src="equations/inline-d69836d6d5db.svg" alt="O(\varepsilon^2)" align="middle" />。令 <img src="equations/inline-86ea710e4645.svg" alt="\varepsilon\to0" align="middle" />，仍得到上一式的矛盾。这里把同一散度论证对带平衡端点的曲线补展开。</p>
<p><strong>5. 有界性必须另算。</strong> 取 Duffing 方程的能量
<img src="equations/math-8277f2fcf2e2.svg" alt="\mathcal E(u,v)=\frac12v^2+\frac14(u^2-1)^2." />
链式法则给出
<img src="equations/math-8123ce00636c.svg" alt="\dot{\mathcal E}=v(u-u^3-\delta v)+(u^3-u)v=-\delta v^2\le0." />
因为 <img src="equations/inline-d14c98fbfc11.svg" alt="\mathcal E\to\infty" align="middle" /> 当 <img src="equations/inline-852fceb4ad6c.svg" alt="|u|+|v|\to\infty" align="middle" />，每个有限能量子水平集紧致且正向不变。故正向解有界。若一条轨道一直在 <img src="equations/inline-1e99317a40c3.svg" alt="\dot{\mathcal E}=0" align="middle" /> 上，则 <img src="equations/inline-a5ecca8e99a5.svg" alt="v\equiv0" align="middle" />；再代入 <img src="equations/inline-1267e28c11a2.svg" alt="\dot v=u-u^3" align="middle" />，得到 <img src="equations/inline-ea04a3324edb.svg" alt="u\in\{-1,0,1\}" align="middle" />。零导数集中的最大不变集就是三个平衡点。</p>
<p><strong>6. 两个来源计算与右列的逐步对应。</strong> 左列的散度直接为常数 <img src="equations/inline-6cfa5b8666c3.svg" alt="-\delta" align="middle" />；右列的原始散度无法直接给出所需结论，因此必须选择 <img src="equations/inline-eb666d209b10.svg" alt="B=(\beta+y)/(xyf(x))" align="middle" />、确认无奇点的区域、逐项求导，再求 <img src="equations/inline-acf33d4f8277.svg" alt="xf&#x27;(x)/f(x)" align="middle" /> 的最大值。左侧把来源例子的短计算完整给出；右侧保留本模型真正增加的代数步骤。两边都验证通量矛盾所需的区域和光滑性。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们实际的数学计算</strong>
<p>对原始 F、G 构造 B=(β+y)/(xy f(x))，加权散度的符号可化为 xf′(x)/f(x)−d/m 的符号。</p>
<strong>2. 我们实际的数学计算</strong>
<p>代入 f(x)=r(1−x/k)(1+αx)，验证 Case A 满足报告 U9 不等式；结合 P3 的 Permanence 限制正初值的长期极限集。</p>
<details><summary><strong>具体数学说明：13.2 的完整计算与依据</strong></summary>
<p><strong>第一步：确认可能的闭合轨道位于 <img src="equations/inline-eeff63c71e69.svg" alt="0&lt;x&lt;k" align="middle" />。</strong></p>
<p>在正周期轨道的猎物最大值处，<img src="equations/inline-76a1a8765f27.svg" alt="\dot x=0" align="middle" /> 且 <img src="equations/inline-0dcb2824833a.svg" alt="y&gt;0" align="middle" />，因此</p>
<p><img src="equations/math-1ad5056b9848.svg" alt="数学公式"></p>
<p>所以该最大值小于 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />。鞍点同宿环的非平衡部分也有相同的最大值约束；其平衡端点本身满足 <img src="equations/inline-4cd7511fc6fc.svg" alt="X&lt;k" align="middle" />。因此相关闭合曲线及其内部均处于 <img src="equations/inline-71215063e8fd.svg" alt="0&lt;x&lt;k,\ y&gt;0" align="middle" />，那里 <img src="equations/inline-c81faed22d3a.svg" alt="f(x)&gt;0" align="middle" />。</p>
<p><strong>第二步：选乘子并逐项求导。</strong></p>
<p>取</p>
<p><img src="equations/math-0f5ca73b359f.svg" alt="数学公式"></p>
<p>直接化简原向量场得到</p>
<p><img src="equations/math-2d5374a0bce8.svg" alt="数学公式"></p>
<p>于是</p>
<p><img src="equations/math-3b2ce0996680.svg" alt="数学公式"></p>
<p>分母为正；只需控制</p>
<p><img src="equations/math-7c9c029037d2.svg" alt="数学公式"></p>
<p><strong>第三步：求这个函数的最大值。</strong></p>
<p>求导得</p>
<p><img src="equations/math-4e725cb6901b.svg" alt="数学公式"></p>
<p>由 <img src="equations/inline-e620be98bb37.svg" alt="\alpha k&gt;1" align="middle" />，在 <code>(0,k)</code> 内只有一个临界点</p>
<p><img src="equations/math-c253bab7e459.svg" alt="数学公式"></p>
<p><img src="equations/inline-8c2574892063.svg" alt="R" align="middle" /> 先增后减，且 <img src="equations/inline-93fee305cc14.svg" alt="R(0)=0" align="middle" />、<img src="equations/inline-7520bce3738b.svg" alt="R(x)\to-\infty" align="middle" /> 当 <img src="equations/inline-b834a1bd79fa.svg" alt="x\to k^-" align="middle" />。代入临界点得到</p>
<p><img src="equations/math-167ce6a2acb3.svg" alt="数学公式"></p>
<p>所以 PPT 的严格条件保证加权散度处处严格为负。本例 <img src="equations/inline-081aed048ef3.svg" alt="\alpha k=4" align="middle" />，最大值是 <code>1/5</code>，而 <img src="equations/inline-3dfd4e4011fd.svg" alt="d/m=100/147&gt;1/5" align="middle" />。</p>
<p><strong>第四步：排除周期轨道和鞍点环。</strong></p>
<p>若闭合轨道或由鞍点与同宿轨迹组成的环围成区域 <img src="equations/inline-559aead08264.svg" alt="A" align="middle" />，沿边界的加权向量场是切向的，所以法向通量为零。但是</p>
<p><img src="equations/math-aae45b9a2ec1.svg" alt="数学公式"></p>
<p>Green 公式产生矛盾。对于经过鞍点的环，可先挖去一个半径趋零的小圆，再取极限；向量场及 <img src="equations/inline-df7e70e50215.svg" alt="B" align="middle" /> 在鞍点附近光滑，小圆上的额外通量趋零。因此两类循环都不可能存在。</p>
<p>这个不等式本身不保证平衡点唯一。它与 Case A 的三个根共同使用，得到的是两个吸引域的分类；与唯一简单根共同使用时，才可用于 P12 型的单一全局吸引结论。</p>
</details>
</td>
</tr></tbody>
</table>

### 13.3 为什么边界正是鞍点的稳定流形

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Teschl，§9.2，式 (9.11)–(9.22)，Theorems 9.3–9.5，pp. 256–259</strong>：<a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=268">作者原文</a>。左侧展开稳定流形原文证明中的积分方程、消除不稳定分量及压缩估计；右侧再结合本模型的全局结构证明吸引域边界。 另以明确标注的补充推导，完成原文 Duffing 例子的整个吸引域证明。</p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>1. 原文如何把非线性方程拆开？</strong> 将平衡点平移到零，原文式 (9.8) 写成
<img src="equations/math-4c5eaf90897c.svg" alt="\dot z=Az+g(z),\qquad g(0)=0,\quad Dg(0)=0." />
<img src="equations/inline-559aead08264.svg" alt="A" align="middle" /> 双曲。以 <img src="equations/inline-d7b43d3ff7a3.svg" alt="P_s,P_u" align="middle" /> 表示稳定和不稳定谱投影；它们对应书中 <img src="equations/inline-2560c6b61e08.svg" alt="P^+,P^-" align="middle" />。给定稳定初始分量 <img src="equations/inline-3349254e768c.svg" alt="a=P_sz(0)" align="middle" />，要确定哪个不稳定初始分量使轨道正向留在原点附近。</p>
<p><strong>2. 先写变常数公式，而不是直接假定曲线存在。</strong> 原文 (9.11) 为
<img src="equations/math-575705be5f35.svg" alt="z(t)=e^{At}z(0)+\int_0^t e^{A(t-r)}g(z(r))\,dr." />
投影到不稳定子空间并左乘 <img src="equations/inline-20f8f5ea38b8.svg" alt="e^{-At}" align="middle" />，得到
<img src="equations/math-f987fe7999ae.svg" alt="P_uz(0)=e^{-At}P_uz(t)-\int_0^t e^{-Ar}P_ug(z(r))\,dr." />
如果 <img src="equations/inline-f7eacb47ec21.svg" alt="z(t)" align="middle" /> 在正向有界，不稳定子空间上的 <img src="equations/inline-20f8f5ea38b8.svg" alt="e^{-At}" align="middle" /> 随 <img src="equations/inline-b76f360f5219.svg" alt="t\to\infty" align="middle" /> 衰减，所以
<img src="equations/math-8fb26751ea5a.svg" alt="P_uz(0)=-\int_0^\infty e^{-Ar}P_ug(z(r))\,dr." />
这就是原文 (9.12)–(9.13)：不稳定初值不是任意的，而必须满足这个积分关系。</p>
<p><strong>3. 代回得到要解的积分方程。</strong> 消去 <img src="equations/inline-3f04af47bea0.svg" alt="P_uz(0)" align="middle" />，得到原文 (9.14)：
<img src="equations/math-f562b0d85d26.svg" alt="z(t)=e^{At}a+\int_0^t e^{A(t-r)}P_sg(z(r))\,dr-\int_t^\infty e^{A(t-r)}P_ug(z(r))\,dr." />
记右端为 <img src="equations/inline-020b46e55377.svg" alt="K_a[z](t)" align="middle" />。有限上限积分处理稳定方向，指向无穷远的积分恰好消去会增长的不稳定模态。</p>
<p><strong>4. 为什么这个方程能解？</strong> 双曲性给出某个 <img src="equations/inline-08a6fb1c88a9.svg" alt="C,\eta&gt;0" align="middle" />，使两个相应半轴上的核满足指数界 <img src="equations/inline-a7c80f91c404.svg" alt="Ce^{-\eta|t-r|}" align="middle" />。又因 <img src="equations/inline-7816ccf38ba2.svg" alt="Dg(0)=0" align="middle" />，把邻域缩小后可以令
<img src="equations/math-e7e3ae09e07c.svg" alt="|g(z)-g(w)|\le\epsilon|z-w|." />
在有界连续函数的上确界范数下，原文的估计是
<img src="equations/math-38f4611d261b.svg" alt="\|K_a[z]-K_a[w]\|_\infty\le C\epsilon\sup_{t\ge0}\int_0^\infty e^{-\eta|t-r|}\,dr\,\|z-w\|_\infty," />
<img src="equations/math-56b611f52d76.svg" alt="\|K_a[z]-K_a[w]\|_\infty\le\frac{2C\epsilon}{\eta}\|z-w\|_\infty." />
取 <img src="equations/inline-2ef93db7dc6b.svg" alt="2C\epsilon/\eta&lt;1" align="middle" />，并将 <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /> 取得足够小，使算子保持所选闭球，压缩映射定理得到唯一解 <img src="equations/inline-9b465ed0a656.svg" alt="z=\psi(t,a)" align="middle" />。</p>
<p><strong>5. 从解读出稳定流形及其切线。</strong> 定义
<img src="equations/math-b2afa30756eb.svg" alt="h_s(a)=P_u\psi(0,a),\qquad W^s_{\rm loc}(0)=\{a+h_s(a)\}." />
原文接着对积分方程关于 <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /> 求导。在 <img src="equations/inline-e93d3c89fb4a.svg" alt="a=0" align="middle" /> 时，<img src="equations/inline-974c3109e970.svg" alt="\psi(t,0)=0" align="middle" /> 且 <img src="equations/inline-7816ccf38ba2.svg" alt="Dg(0)=0" align="middle" />，所以所有积分中的线性修正项消失，得到
<img src="equations/math-333f749fc75f.svg" alt="h_s(0)=0,\qquad Dh_s(0)=0." />
因此非线性流形在原点与稳定特征子空间相切。Theorem 9.5 进一步表明：双曲情形中，所有始终留在足够小邻域并正向趋向平衡点的轨道，正是这条局部流形上的轨道。</p>
<p><strong>6. 原文还有一个可核对的显式例子。</strong> 式 (9.23) 给出
<img src="equations/math-7b6c7aa11c69.svg" alt="\dot u=-u+v+3v^2,\qquad\dot v=v." />
先解 <img src="equations/inline-b945f1e0fe3e.svg" alt="v=v_0e^t" align="middle" />，再对第一式使用积分因子 <img src="equations/inline-1fe69fafa50d.svg" alt="e^t" align="middle" />，得到
<img src="equations/math-0068a5f4dfe7.svg" alt="u(t)=\left(u_0-\frac{v_0}2-v_0^2\right)e^{-t}+\frac{v_0}2e^t+v_0^2e^{2t}." />
正向收敛要求 <img src="equations/inline-a08d41fc614c.svg" alt="v_0=0" align="middle" />；负向收敛要求增长的 <img src="equations/inline-3f6dc0c78382.svg" alt="e^{-t}" align="middle" /> 项系数为零。因此
<img src="equations/math-654a8a1d8593.svg" alt="W^s(0)=\{v=0\},\qquad W^u(0)=\{u=v/2+v^2\}." />
线性化矩阵是 <img src="equations/inline-84a40956fd18.svg" alt="\bigl(\begin{smallmatrix}-1&amp;1\\0&amp;1\end{smallmatrix}\bigr)" align="middle" />，线性不稳定方向为 <img src="equations/inline-2860748c2a9d.svg" alt="u=v/2" align="middle" />，正好是曲线 <img src="equations/inline-2ee783a3c409.svg" alt="u=v/2+v^2" align="middle" /> 在原点的切线。这对应原文 (9.24)–(9.27)。</p>
<p><strong>7. 在原文的 Duffing 方程上，把吸引域证明也补完整。</strong> 以下是将上面的稳定流形定理和 13.2 的能量计算应用到原文 Problem 9.5 的补充推导，不是原书已写出的习题答案。固定 <img src="equations/inline-28c5f4f559bc.svg" alt="\delta&gt;0" align="middle" />，记解为 <img src="equations/inline-301c7d86f15e.svg" alt="\Phi^D_t" align="middle" />，定义
<img src="equations/math-9d1e7dc11190.svg" alt="\mathcal A_\pm=\{z:\Phi^D_t(z)\to Q_\pm\},\qquad
W_D^s(Q_0)=\{z:\Phi^D_t(z)\to Q_0\}." />
能量 <img src="equations/inline-4b7231f5fda8.svg" alt="\mathcal E=\tfrac12v^2+\tfrac14(u^2-1)^2" align="middle" /> 的子水平集紧致，且 <img src="equations/inline-a1af4a4f5449.svg" alt="\dot{\mathcal E}=-\delta v^2" align="middle" />。<a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=213">Teschl 的 Theorem 6.15，p. 202</a> 说明下降且有下界的能量在极限集上恒定。极限集不变，故其上每条轨道都有 <img src="equations/inline-1e99317a40c3.svg" alt="\dot{\mathcal E}=0" align="middle" />，即 <img src="equations/inline-a5ecca8e99a5.svg" alt="v\equiv0" align="middle" />；由 <img src="equations/inline-1267e28c11a2.svg" alt="\dot v=u-u^3" align="middle" />，只剩 <img src="equations/inline-2c30541a8bfa.svg" alt="\{Q_-,Q_0,Q_+\}" align="middle" />。极限集连通而这三个点孤立，所以它恰好是其中一个点。因此
<img src="equations/math-9fb486570158.svg" alt="\mathbb R^2=\mathcal A_-\,\dot\cup\,W_D^s(Q_0)\,\dot\cup\,\mathcal A_+." /></p>
<p><strong>8. 原文例子的两条不稳定分支究竟去哪里？</strong> 在 <img src="equations/inline-f9d31c937ed8.svg" alt="Q_0" align="middle" /> 的正特征值为 <img src="equations/inline-c8fcbd1f4382.svg" alt="\lambda_u=(-\delta+\sqrt{\delta^2+4})/2&gt;0" align="middle" />，特征向量可取 <img src="equations/inline-cddacf0eeffc.svg" alt="(1,\lambda_u)" align="middle" />。两条不稳定分支近原点分别位于 <img src="equations/inline-db7dd4e33fa2.svg" alt="u&gt;0" align="middle" /> 与 <img src="equations/inline-58ff1ed479e3.svg" alt="u&lt;0" align="middle" />。沿任一非平凡分支，负向极限是 <img src="equations/inline-f9d31c937ed8.svg" alt="Q_0" align="middle" />，故在任意有限时刻
<img src="equations/math-1754b0e93ae4.svg" alt="\mathcal E(u(t),v(t))=\frac14-\delta\int_{-\infty}^{t}v(s)^2\,ds&lt;\frac14." />
积分收敛由离开双曲鞍点时的负向指数收敛保证；严格小于来自分支非平凡。若分支穿过 <img src="equations/inline-953a947a0a53.svg" alt="u=0" align="middle" />，能量至少为 <img src="equations/inline-f70b94aeb67d.svg" alt="1/4" align="middle" />，矛盾；它也不可能正向趋向能量为 <img src="equations/inline-f70b94aeb67d.svg" alt="1/4" align="middle" /> 的 <img src="equations/inline-f9d31c937ed8.svg" alt="Q_0" align="middle" />。所以正侧分支趋向 <img src="equations/inline-c364e9f08430.svg" alt="Q_+" align="middle" />，负侧分支趋向 <img src="equations/inline-22244099d34f.svg" alt="Q_-" align="middle" />。</p>
<p><strong>9. 从两个不同去向推出共同边界。</strong> 在每条不稳定分支上取一个已经进入相应 sink 吸引邻域的点。连续依赖保证该点附近也属于同一吸引域。局部双曲鞍点结构使稳定流形两侧的近邻轨迹分别沿两个不稳定方向离开，并经过上述两个邻域。故局部稳定流形的每一点都同时被两个开吸引域逼近。对任意全局稳定流形点，用有限时间流映射把它送入该局部邻域，再用流映射的局部逆拉回，仍得到两侧逼近。反过来，两吸引域均开，结合三分解，它们的边界不能属于任一吸引域，只能属于 <img src="equations/inline-d1510525606f.svg" alt="W_D^s(Q_0)" align="middle" />。因此
<img src="equations/math-c1174e6ca1bc.svg" alt="\partial\mathcal A_- =\partial\mathcal A_+ =W_D^s(Q_0)." />
左列在来源方程上完成了“紧致极限集 → 三种去向 → 两支分别到达不同 sink → 共同边界”。右列没有可用的 Duffing 能量，改用自己的加权散度证明两支不能去同一个 sink；其额外论证必须独立完成。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们实际的数学计算</strong>
<p>对于中间平衡点 E_S，定义 W^s(E_S)={z₀:Φ_t(z₀)→E_S}，在正相空间追踪它的两条分支。</p>
<strong>2. 我们实际的数学计算</strong>
<p>在本 Case A 中，稳定流形将趋向 E_L 的 B_L 与趋向 E_H 的 B_H 分开；恰好处于稳定流形上的点趋向 E_S。</p>
<details><summary><strong>具体数学说明：13.3 的完整计算与依据</strong></summary>
<p>记原系统的解映射为 <img src="equations/inline-d8471d62c120.svg" alt="\phi_t(z_0)" align="middle" />，其中 <img src="equations/inline-63848513c0dc.svg" alt="z_0=(x_0,y_0)\in\Omega" align="middle" />。定义</p>
<p><img src="equations/math-4e91043a66e9.svg" alt="数学公式"></p>
<p><strong>先证明每个正初值一定属于这三者之一。</strong> 本例 <img src="equations/inline-08505cdbd469.svg" alt="s=11/980&lt;1=k" align="middle" />，P3 保证紧致且位于内部的极限集。若一个极限集包含任一 sink，轨迹进入其吸引邻域并收敛。如果它不含平衡点，Poincaré–Bendixson 要求它是周期轨道，已被排除。若它只包含鞍点 <img src="equations/inline-c23f8c6cbb98.svg" alt="E_S" align="middle" /> 及其他非平衡轨迹，广义平面极限集定理要求构成返回该鞍点的连接图；这里只有一个鞍点，因而需要鞍点同宿环，也已被排除。最后只剩单点极限 <img src="equations/inline-146a7740d8a8.svg" alt="E_L" align="middle" />、<img src="equations/inline-c23f8c6cbb98.svg" alt="E_S" align="middle" /> 或 <img src="equations/inline-92780dc9a20a.svg" alt="E_H" align="middle" />。</p>
<p>解的极限唯一，故三个集合互不相交，并覆盖 <img src="equations/inline-d6aef031749d.svg" alt="\Omega" align="middle" />。</p>
<p><strong>再证明这条稳定流形确实是两吸引域的共同边界。</strong></p>
<p>1. 鞍点的两支不稳定流形离开 <img src="equations/inline-c23f8c6cbb98.svg" alt="E_S" align="middle" /> 后，各自必须趋向一个 sink。它们不可能返回 <img src="equations/inline-c23f8c6cbb98.svg" alt="E_S" align="middle" />，否则会构成已排除的同宿环。</p>
<p>2. 两支不能趋向同一个 sink。若它们都趋向 <img src="equations/inline-146a7740d8a8.svg" alt="E_L" align="middle" />（或都趋向 <img src="equations/inline-92780dc9a20a.svg" alt="E_H" align="middle" />），两条互不相交的异宿弧连同鞍点和该 sink 会构成一条闭合 Jordan 曲线。沿两条轨道的加权场法向通量为零，而内部的加权散度严格为负，再次与 Green 公式矛盾。端点可用趋零的小邻域截断；在焦点处可选局部正定 Lyapunov 函数的小椭圆，额外通量趋零。因此两支分别趋向两个不同的 sink。</p>
<p><strong>上述闭合曲线论证的区域与端点。</strong> 每条假设的异宿弧在两端分别趋向内点鞍点与 sink，连同端点是紧致弧；两弧除端点外不交，由解的唯一性构成简单闭曲线。它的猎物最大值若在端点，已小于 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />；若在弧内部，则 <img src="equations/inline-5e0edc1378d1.svg" alt="F=0" align="middle" /> 给出 <img src="equations/inline-c81faed22d3a.svg" alt="f(x)&gt;0" align="middle" />，仍小于 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />。因此曲线和内部位于乘子光滑的凸区域 <img src="equations/inline-8d4458527a58.svg" alt="0&lt;x&lt;k, y&gt;0" align="middle" />。</p>
<p>为处理趋向焦点时的旋转，取其线性化的正定二次 Lyapunov 函数：令 <img src="equations/inline-559aead08264.svg" alt="A" align="middle" /> 为该 sink 的 Jacobian，解 <img src="equations/inline-ba059b4fbed5.svg" alt="A^\mathsf{T}H+HA=-I" align="middle" />，则 <img src="equations/inline-fbc1fa023d95.svg" alt="H&gt;0" align="middle" />，小椭圆 <img src="equations/inline-a9e5cdaf706f.svg" alt="\xi^\mathsf{T}H\xi=\varepsilon^2" align="middle" /> 上原流严格向内。每条尾弧只穿过该椭圆一次；在鞍点处同样截去小邻域。剩余轨道弧与短连接弧构成分段光滑闭曲线，附加弧长度为 <img src="equations/inline-13fbb8825534.svg" alt="O(\varepsilon)" align="middle" />，加权场为 <img src="equations/inline-13fbb8825534.svg" alt="O(\varepsilon)" align="middle" />，通量为 <img src="equations/inline-d69836d6d5db.svg" alt="O(\varepsilon^2)" align="middle" />。令 <img src="equations/inline-86ea710e4645.svg" alt="\varepsilon\to0" align="middle" />，左侧通量趋零，但极限区域有正面积、加权散度处处严格负，矛盾。这样处理不要求通向焦点的曲线在端点有固定切线。</p>
<p>3. 局部鞍点结构使稳定流形两侧的点经不同的不稳定方向离开，分别进入两个 sink 的开吸引域。对任意 <img src="equations/inline-24f73bd52208.svg" alt="z\in W^s(E_S)" align="middle" />，沿正时间把它送入这个局部邻域，再利用有限时间流映射的局部可逆性拉回，即知 <img src="equations/inline-594e519ae499.svg" alt="z" align="middle" /> 的任意邻域都包含两个吸引域的点。</p>
<p>4. 反过来，两个 sink 的吸引域都开：进入吸引邻域的轨迹，其足够接近的初值也会在有限时间后进入。同三分解结合，任一吸引域的内部边界点只能属于 <img src="equations/inline-5dff7f3b517e.svg" alt="W^s(E_S)" align="middle" />。</p>
<p>这给出</p>
<p><img src="equations/math-ed45333f946d.svg" alt="数学公式"></p>
<p>“鞍点不稳定”和“边界上的轨迹趋向鞍点”可以同时成立：稳定流形只占一条曲线；离开这条曲线的任意小扰动可以被不稳定方向放大，随后走向某个 sink。</p>
</details>
</td>
</tr></tbody>
</table>

### 13.4 图上的边界和轨迹如何计算

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Teschl，§9.2，Problem 9.6，p. 261</strong>：<a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=272">作者原文中的可显式求解系统</a>。左列解出真实稳定流形，并精确算出“切线种子＋反向积分”的误差；右列解释我们如何用同一原理生成数值边界。</p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>1. 原文要求计算什么？</strong> Problem 9.6 给出
<img src="equations/math-d4319a121a5f.svg" alt="\dot u=-u,\qquad\dot v=v+u^2," />
要求先求流，再找稳定与不稳定流形并与线性化比较。下面完成这些运算，随后用所得显式解检查反向积分的方法。</p>
<p><strong>2. 先求完整解。</strong> 第一式立即给出 <img src="equations/inline-9ffeab1a520d.svg" alt="u(t)=u_0e^{-t}" align="middle" />。第二式乘以积分因子 <img src="equations/inline-3f6dc0c78382.svg" alt="e^{-t}" align="middle" />：
<img src="equations/math-6915e2bf88d0.svg" alt="\frac{d}{dt}(e^{-t}v)=u_0^2e^{-3t}." />
从 <img src="equations/inline-5feceb66ffc8.svg" alt="0" align="middle" /> 到 <img src="equations/inline-e3b98a4da31a.svg" alt="t" align="middle" /> 积分，
<img src="equations/math-1303913c7597.svg" alt="e^{-t}v(t)-v_0=\frac{u_0^2}{3}(1-e^{-3t})," />
所以
<img src="equations/math-3d0f4c5cdba5.svg" alt="v(t)=\left(v_0+\frac{u_0^2}{3}\right)e^t-\frac{u_0^2}{3}e^{-2t}." /></p>
<p><strong>3. 哪些初值真的趋向鞍点？</strong> 当 <img src="equations/inline-b76f360f5219.svg" alt="t\to\infty" align="middle" />，第一分量总是趋零，但第二分量中 <img src="equations/inline-1fe69fafa50d.svg" alt="e^t" align="middle" /> 的系数必须为零。因此
<img src="equations/math-bf34ecff3a64.svg" alt="W^s(0)=\{(u_0,v_0):v_0=-u_0^2/3\}." />
当 <img src="equations/inline-234e59f29128.svg" alt="t\to-\infty" align="middle" />，第一分量要趋零必须有 <img src="equations/inline-2bdd0049c5ee.svg" alt="u_0=0" align="middle" />；此时 <img src="equations/inline-750608025a88.svg" alt="v=v_0e^t\to0" align="middle" />，故
<img src="equations/math-5c806e2a6832.svg" alt="W^u(0)=\{u=0\}." />
Jacobian 为 <img src="equations/inline-f6fc5e4fca75.svg" alt="\operatorname{diag}(-1,1)" align="middle" />，稳定特征向量为 <img src="equations/inline-5af86a98fe16.svg" alt="(1,0)" align="middle" />；因此线性稳定方向是 <img src="equations/inline-6b8a9dc1308e.svg" alt="v=0" align="middle" />，它只在原点与真实抛物线相切。</p>
<p><strong>4. 切线种子误差具体有多大？</strong> 取切线上的种子 <img src="equations/inline-9e2afc5f6d4a.svg" alt="(\varepsilon,0)" align="middle" />，真实流形对应点是 <img src="equations/inline-61f2c3d75607.svg" alt="(\varepsilon,-\varepsilon^2/3)" align="middle" />，初始纵向偏差为 <img src="equations/inline-f929f228604d.svg" alt="\varepsilon^2/3" align="middle" />。沿原方程向负时间积分，写 <img src="equations/inline-afa7cd7aba95.svg" alt="t=-\tau" align="middle" />，显式解成为
<img src="equations/math-4e73ed6be230.svg" alt="u=\varepsilon e^\tau,\qquad v=\frac{\varepsilon^2}{3}e^{-\tau}-\frac{\varepsilon^2}{3}e^{2\tau}." />
真实稳定流形在同一横坐标的值是 <img src="equations/inline-03db4ce9e5b3.svg" alt="-u^2/3" align="middle" />，故误差恰为
<img src="equations/math-4f54e7dc8c5e.svg" alt="v+\frac{u^2}{3}=\frac{\varepsilon^2}{3}e^{-\tau}." />
这直接展示：反向积分把小段曲线拉长，同时该例中的法向误差衰减。</p>
<p><strong>5. 在同一截面比较，而不是比较不同时间。</strong> 固定 <img src="equations/inline-15c245049e1e.svg" alt="u=a&gt;\varepsilon&gt;0" align="middle" />，到达它时 <img src="equations/inline-d76a8a79bcd0.svg" alt="\tau=\ln(a/\varepsilon)" align="middle" />，因此
<img src="equations/math-5bb79c5d3cb1.svg" alt="v(a)=-\frac{a^2}{3}+\frac{\varepsilon^3}{3a}." />
在 <img src="equations/inline-5ba9aece6170.svg" alt="a=0.1" align="middle" />，把 <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" /> 从 <img src="equations/inline-d40d62a5d336.svg" alt="10^{-2}" align="middle" /> 改成 <img src="equations/inline-42c69bbf2f3f.svg" alt="10^{-3}" align="middle" />，这个解析误差从约 <img src="equations/inline-3290a5eb8a13.svg" alt="3.33\times10^{-6}" align="middle" /> 降到约 <img src="equations/inline-3a59b326b414.svg" alt="3.33\times10^{-9}" align="middle" />。这些数是本栏对原文习题解的误差计算，不是小组报告的模拟数据。</p>
<p><strong>6. 对应我们的数值步骤。</strong> 我们没有稳定流形的显式公式，因此使用鞍点特征向量生成两侧种子、反向积分，并在固定截面或同一区域比较减小种子和收紧容差后的曲线。原文例子解释为何“稳定特征向量”给的是起始切线，以及为何还必须做误差检查；右列链接的 Figure 17 数据与脚本是我们自己的计算来源。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们实际的数学计算</strong>
<p>在 E_S 求负特征值 λ_s 与特征向量 v_s，从 E_S±εv_s 沿原始微分方程反向积分，得到分界两支。</p>
<strong>2. 我们实际的数学计算</strong>
<p>对选定初值正向积分，核对终点靠近 E_L 或 E_H；原始数据、轨迹图、种子与误差设置全部保留在右栏展开。</p>
<details><summary><strong>具体数学说明：13.4 的完整计算与依据</strong></summary>
<p>在 <img src="equations/inline-c23f8c6cbb98.svg" alt="E_S" align="middle" /> 计算 Jacobian 的负特征值 <img src="equations/inline-935dafc4a3ea.svg" alt="\lambda_s&lt;0" align="middle" /> 和对应向量 <img src="equations/inline-c07310b5bed0.svg" alt="v_s" align="middle" />。在鞍点两侧取小位移</p>
<p><img src="equations/math-14e80c2f1aa7.svg" alt="数学公式"></p>
<p>由于线性特征向量只给出切线，这些点是稳定流形起点的近似。将 <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" /> 减小并收紧积分容差，可以检查计算曲线是否稳定。正向时间会把稳定流形上的点压向鞍点，因此反向积分可把邻近鞍点的一小段延伸出来。这里“反向”只是让数值求解器向更小的原始时间积分，没有改变方程或进行无量纲化。</p>
<p>本页虚线使用报告 <a href="../references/report-v9/Figure_Data/Figure_17_Saddle_Manifold_at_k_1.csv">Figure 17 的稳定流形数据</a>。曲线可能弯曲；不能只凭“在鞍点左边或右边”判断所有初值的吸引域，也不能假设整条稳定流形在每个水平截面都只有一个交点。</p>
<p>图中两条轨迹从 <code>(0.12,4)</code> 和 <code>(0.24,4)</code> 出发，在原始时间积分到 <img src="equations/inline-7409530c24ec.svg" alt="t=160" align="middle" />。它们分别接近 <img src="equations/inline-146a7740d8a8.svg" alt="E_L" align="middle" />、<img src="equations/inline-92780dc9a20a.svg" alt="E_H" align="middle" />；<a href="figures/two-basins.py">绘图与核验代码</a> 还用精确有理数检查三个根和局部谱，终点误差保存在 <a href="figures/two-basins-values.json">核验结果</a>。图中时间曲线显示到 <img src="equations/inline-01dd6f340508.svg" alt="t=70" align="middle" />。</p>
<p>报告对应位置：<a href="../references/report-v9/Report_Group2_v9.pdf">Theorem 3.4(i)</a> 给出 Case A 的精确局部分类，Theorem 3.3(iii)/Table 7 的 U9 提供散度计算，§4.6/Figure 17 提供相图与数值数据。上面的 13.2–13.3 是基于这些工具补出的完整吸引域论证；报告的局部分类与数值图本身不替代这一步。</p>
</details>
</td>
</tr></tbody>
</table>

