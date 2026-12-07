[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 08](../Detailed%20Explanation%20for%20Slide%2008/README.md) · [下一页：Slide 10](../Detailed%20Explanation%20for%20Slide%2010/README.md)

# Slide 09 — 捕食增强怎样产生周期振荡

> Increasing Consumption Destabilises Coexistence · Hopf Bifurcation

## 01 — Mathematical Questions（数学问题）

- 共存平衡点一直存在，为什么附近的种群会从“回到平衡”变成“持续振荡”？
- 怎样确认这是 Hopf 分岔，并判断新出现的周期轨道是否吸引？
- 图上的两排橙点代表什么？PPT 提到的两个环境容量阈值属于哪组参数？

**先辨认三个对象。** 平衡点是两个种群都不再变化的一个状态；周期轨道是一整圈重复发生的种群状态；分岔图把不同参数下的平衡点与周期轨道特征画在同一张图上。横轴是捕食强度参数 m，不是时间。

## 02 — Main Results（核心结果）

本页固定原始参数 $`(r,k,\alpha,\beta,e,d)=(1,1,10,6/25,1,2)`$，只改变 m。临界值及临界平衡点是

![数学公式](equations/math-59d0708fbae6.svg)

| m 在临界值附近的位置 | 平衡点附近的运动 |
| --- | --- |
| 小于 4.8 | 小扰动衰减，共存平衡点是 sink。 |
| 等于 4.8 | 线性特征值纯虚；非线性三次项使它成为吸引弱焦点。 |
| 略大于 4.8 | 平衡点成为 source；附近出现一条小的吸引周期轨道。 |

![捕食强度变化下的平衡分支与数值周期极值](figures/hopf-consumption-zh.svg)

**读图：** 蓝色曲线给出平衡猎物密度，实线吸引、虚线排斥。同一 m 下的上下两个橙点是**同一条周期轨道**上猎物密度的最大值和最小值；它们不是两个额外的平衡点。橙点来自原始微分方程的数值积分，见 [绘图脚本](figures/hopf-consumption.py) 与 [极值数据](figures/hopf-consumption-data.csv)。

本模型在临界点满足

![数学公式](equations/math-a3314e24cbe1.svg)

迹穿过零说明平衡点由吸引变为排斥；负的三次系数说明旁边产生的是吸引周期轨道。这是本参数方向上的**超临界 Hopf 分岔**。小周期轨道结论适用于临界值附近，不直接给出远处所有周期轨道的数量。

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

左列展开所引原文的方程、变换、代入和条件检验；右列保留我们原模型对应的完整计算。两侧均可独立展开，来源、符号和中间步骤分别写清。

### 9.1 先跟踪平衡点，再检查线性特征值

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），Example3.1：实际捕食模型的 Hopf 计算。</strong> 原系统 → 移动平衡点 → Jacobian → 横截性 → 张量与特征向量 → 三次系数与周期轨道。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=122">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>实际算例与位置。</strong> Kuznetsov（1998），Example 3.1，pp.101–104，式 (3.22)–(3.24)。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=122">原文 PDF，第122页</a>。本列把原文控制参数 <img src="equations/inline-4893e9df8b54.svg" alt="\alpha" align="middle" /> 记为 <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" />；它不是我们模型的弱阿利系数。</p>
<h4>1. 先写出作者实际分析的系统</h4>
<p><img src="equations/math-b3de35f8d93f.svg" alt="\frac{dx_1}{dt}=rx_1(1-x_1)-\frac{cx_1x_2}{a+x_1},\qquad\frac{dx_2}{dt}=-dx_2+\frac{cx_1x_2}{a+x_1}." /></p>
<p>假设 <img src="equations/inline-8deb1e259789.svg" alt="r&gt;0,c&gt;d&gt;0,a&gt;0" align="middle" />。作者用正时间因子 <img src="equations/inline-50122a9c06c5.svg" alt="dt=(a+x_1)d\tau" align="middle" />，把它改写为式 (3.23)：</p>
<p><img src="equations/math-8073f7630c9d.svg" alt="x_1&#x27;=rx_1(a+x_1)(1-x_1)-cx_1x_2,\qquad x_2&#x27;=[-ad+(c-d)x_1]x_2." /></p>
<p>本列所有谱和系数都属于这个 <img src="equations/inline-55d1823545b5.svg" alt="\tau" align="middle" /> 系统。右列不执行这一时间变换。</p>
<h4>2. 从两个平衡方程解出同一条分支</h4>
<p>对于正平衡点，第二式给 <img src="equations/inline-62139973dfae.svg" alt="x_1^*=ad/(c-d)" align="middle" />。第一式除以 <img src="equations/inline-bb45b8262362.svg" alt="x_1^*" align="middle" /> 后给 <img src="equations/inline-c071efe14ecb.svg" alt="cx_2^*=r(a+x_1^*)(1-x_1^*)" align="middle" />。由于 <img src="equations/inline-3d254fe062bd.svg" alt="a+x_1^*=ac/(c-d)" align="middle" />，</p>
<p><img src="equations/math-aa702902aab3.svg" alt="E(a)=\left(\frac{ad}{c-d},\frac{ra}{c-d}\left[1-\frac{ad}{c-d}\right]\right)." /></p>
<p>可行区间为 <img src="equations/inline-ec613aa6117b.svg" alt="0&lt;a&lt;(c-d)/d" align="middle" />。这条显式分支让后面所有矩阵都在随 <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /> 移动的平衡点上计算。</p>
<h4>3. 逐项求导再代入平衡关系</h4>
<p>记多项式右端为 <img src="equations/inline-a5ac7022eae7.svg" alt="F_1,F_2" align="middle" />。有</p>
<p><img src="equations/math-18f2df9b9adc.svg" alt="\begin{aligned}(F_1)_{x_1}&amp;=r[(a+2x_1)(1-x_1)-x_1(a+x_1)]-cx_2,\\(F_1)_{x_2}&amp;=-cx_1,\quad(F_2)_{x_1}=(c-d)x_2,\quad(F_2)_{x_2}=-ad+(c-d)x_1.\end{aligned}" /></p>
<p>在 <img src="equations/inline-0894315c9118.svg" alt="E(a)" align="middle" />，使用 <img src="equations/inline-c071efe14ecb.svg" alt="cx_2^*=r(a+x_1^*)(1-x_1^*)" align="middle" />，第一项化成 <img src="equations/inline-1b088cb5238f.svg" alt="rx_1^*(1-a-2x_1^*)" align="middle" />，最后一项为零。因此书中的矩阵为</p>
<p><img src="equations/math-874c87abc4b5.svg" alt="A(a)=\begin{pmatrix}\dfrac{ard(c+d)}{(c-d)^2}\left(\dfrac{c-d}{c+d}-a\right)&amp;-\dfrac{acd}{c-d}\\[3pt]\dfrac{ar[c-d(1+a)]}{c-d}&amp;0\end{pmatrix}." /></p>
<h4>4. 检查纯虚谱</h4>
<p>令 <img src="equations/inline-f211268d39c3.svg" alt="a_0=(c-d)/(c+d)" align="middle" />，则 <img src="equations/inline-450d0217a319.svg" alt="\operatorname{tr}A(a_0)=0" align="middle" />。此时</p>
<p><img src="equations/math-d09277e633e2.svg" alt="E(a_0)=\left(\frac d{c+d},\frac{rc}{(c+d)^2}\right),\qquad\det A(a_0)=\frac{rc^2d(c-d)}{(c+d)^3}=\omega_0^2&gt;0." /></p>
<p>特征方程成为 <img src="equations/inline-fe4e2deb3084.svg" alt="\lambda^2+\omega_0^2=0" align="middle" />，得到 <img src="equations/inline-937212ede384.svg" alt="\lambda=\pm i\omega_0" align="middle" />。这里确立的是临界候选；下一行继续算穿越速度和非线性系数。</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. 我们的代入 / 验证</strong>

<p>固定 (r,k,α,β,e,d)=(1,1,10,6/25,1,2)，变化 m；P(X;m)=0、Y=mX/2−6/25，在 m_H=24/5 得 (X,Y)=(1/5,6/25)。</p>

<strong>2. 我们的代入 / 验证</strong>

<p>对原模型 Jacobian 得到 T=0、D=7/5&gt;0，所以特征值是 ±i√(7/5)；后面还要验证横截性与三次系数。</p>

<details><summary><strong>具体数学说明：9.1 的完整计算</strong></summary>
<p>记原始右端为 F、G。本页不改变变量尺度或时间：</p>
<p><img src="equations/math-9cdad4ba1a19.svg" alt="数学公式"></p>
<p>在共存平衡点，第二个方程给出</p>
<p><img src="equations/math-4c41afeaa784.svg" alt="数学公式"></p>
<p>把它代入猎物方程，得到 P5 的三次多项式：</p>
<p><img src="equations/math-2fedaff92476.svg" alt="数学公式"></p>
<p>可行性要求 <img src="equations/inline-8d0a2b78b026.svg" alt="s&lt;X&lt;1" align="middle">，其中 <img src="equations/inline-633d73431494.svg" alt="s=12/(25m)" align="middle">。区间两端有 <img src="equations/inline-2f3fa7e2355f.svg" alt="P(s)=-sf(s)&lt;0&lt;P(1)=m(1-s)" align="middle">。此外</p>
<p><img src="equations/math-69050e6b4c49.svg" alt="数学公式"></p>
<p>因此在 m = 4.8 附近，导数严格为正，恰有一个可行简单根。这里先确认“同一个平衡点分支”能够光滑跟踪，后面才能讨论沿分支的迹怎样变化。</p>
<p>把 <img src="equations/inline-a781e34b2f7d.svg" alt="m=24/5,X=1/5" align="middle"> 代入，P 为零，且 <img src="equations/inline-1d2aad1723e6.svg" alt="Y=6/25&gt;0" align="middle">。临界 Jacobian 是</p>
<p><img src="equations/math-a9b9839a2a56.svg" alt="数学公式"></p>
<p>所以</p>
<p><img src="equations/math-ba0d4228d61e.svg" alt="数学公式"></p>
<p>这一步只找到了 Hopf 候选点。横穿条件和非线性系数仍要分别检查。</p>
</details>

</td>
</tr></tbody>
</table>

### 9.2 迹是否真正穿过零？

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），Example3.1：实际捕食模型的 Hopf 计算。</strong> 原系统 → 移动平衡点 → Jacobian → 横截性 → 张量与特征向量 → 三次系数与周期轨道。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=123">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov（1998），Example 3.1，pp.101–102；一般横截条件见 Theorem 3.3，p.100。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=123">原文 PDF，第123页</a>。继续上一行的实际模型和移动平衡点。</p>
<h4>1. 原文的特征值实部已经包含平衡点移动</h4>
<p>书中先代入 <img src="equations/inline-0894315c9118.svg" alt="E(a)" align="middle" /> 再取迹的一半：</p>
<p><img src="equations/math-3e60adf42d52.svg" alt="\mu(a)=\frac{\operatorname{tr}A(a)}2=\frac{rd(c+d)}{2(c-d)^2}\,a(a_0-a),\qquad a_0=\frac{c-d}{c+d}." /></p>
<p>设前面的正常数为 <img src="equations/inline-a20db09b4ab0.svg" alt="C_0" align="middle" />，则 <img src="equations/inline-a13a708d1c4c.svg" alt="\mu(a)=C_0a(a_0-a)" align="middle" />。乘积求导得到</p>
<p><img src="equations/math-56cbcc3f5089.svg" alt="\mu&#x27;(a)=C_0(a_0-2a),\qquad\mu&#x27;(a_0)=-C_0a_0=-\frac{rd}{2(c-d)}&lt;0." /></p>
<p>这就是 p.102 的穿越速度，已同时包含 <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /> 的直接作用与平衡坐标的变化。</p>
<h4>2. 把隐藏在显式式子里的链式法则展开</h4>
<p>在平衡分支上，迹可以写成 <img src="equations/inline-6b5d155782cb.svg" alt="\mathcal T(x_1,a)=rx_1(1-a-2x_1)" align="middle" />，且</p>
<p><img src="equations/math-9ce525b21164.svg" alt="\frac{dx_1^*}{da}=\frac d{c-d},\qquad\mathcal T_{x_1}=r(1-a-4x_1),\qquad\mathcal T_a=-rx_1." /></p>
<p>因此</p>
<p><img src="equations/math-6645dd7f1f6f.svg" alt="\frac{d\mathcal T(x_1^*(a),a)}{da}=r(1-a-4x_1^*)\frac d{c-d}-rx_1^*." /></p>
<p>在 <img src="equations/inline-241d658a47ae.svg" alt="a_0" align="middle" />，<img src="equations/inline-0c1b11b6ef61.svg" alt="x_1^*=d/(c+d)" align="middle" />、<img src="equations/inline-61bee4c39edb.svg" alt="1-a_0=2d/(c+d)" align="middle" />。代入后</p>
<p><img src="equations/math-d20ea8269009.svg" alt="\mathcal T&#x27;(a_0)=-\frac{2rd^2}{(c+d)(c-d)}-\frac{rd}{c+d}=-\frac{rd}{c-d}." /></p>
<p>再除以2，恢复同一个 <img src="equations/inline-880974d4b558.svg" alt="\mu&#x27;(a_0)" align="middle" />。这一段是对书中显式结果的逐项展开，展示如何处理移动平衡点。</p>
<h4>3. 负号怎样对应图像中的稳定性变化？</h4>
<p>在临界点附近 <img src="equations/inline-b115af0d0023.svg" alt="a&gt;0" align="middle" />，<img src="equations/inline-3a7e470a004a.svg" alt="\operatorname{sign}\mu(a)=\operatorname{sign}(a_0-a)" align="middle" />。所以 <img src="equations/inline-e08688ae4390.svg" alt="a&lt;a_0" align="middle" /> 的平衡点为排斥焦点，<img src="equations/inline-b15b3abbe7b4.svg" alt="a&gt;a_0" align="middle" /> 为吸引焦点。零增长曲线也给出同一结论：</p>
<p><img src="equations/math-1d3cccc96e7d.svg" alt="x_2=\frac r c(a+x_1)(1-x_1),\qquad x_1=\frac{ad}{c-d}." /></p>
<p>第一条曲线的顶点在 <img src="equations/inline-a21ab82737ed.svg" alt="x_1=(1-a)/2" align="middle" />；第二条竖线穿过顶点时恰满足 <img src="equations/inline-c7fa3874fc8e.svg" alt="a=a_0" align="middle" />。书中 Figure 3.10 正是按这个几何关系展示临界位置。</p>
<p><strong>与右列对应。</strong> 我们的穿越速度是正值，书中此例是负值；两列都通过完整分支求导得到方向，不能只按“增大参数会失稳”套用结论。</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. 我们的代入 / 验证</strong>

<p>隐式求导 P(X(m);m)=0 得 X′(m_H)=−1/7，继续用链式法则得 T̂′(m_H)=61/168&gt;0。</p>

<strong>2. 我们的代入 / 验证</strong>

<p>本模型 d(Re λ)/dm=61/336&gt;0，与图中蓝色分支在 m=4.8 从实线变虚线对应。</p>

<details><summary><strong>具体数学说明：9.2 的完整计算</strong></summary>
<p>平衡点的迹可以写成两个自变量的函数：</p>
<p><img src="equations/math-10372cf8a3da.svg" alt="数学公式"></p>
<p>真正关心的是 <img src="equations/inline-117717ae2f3b.svg" alt="\widehat T(m)=T_{\rm br}(X(m),m)" align="middle">。m 变化时，公式中的 m 和平衡坐标 X 都在变化，因此</p>
<p><img src="equations/math-0df14584abcd.svg" alt="数学公式"></p>
<p>由 <img src="equations/inline-6de4e2017558.svg" alt="P(X(m);m)=0" align="middle"> 得</p>
<p><img src="equations/math-4dc6a17e5782.svg" alt="数学公式"></p>
<p>在临界点，两个偏导数分别是</p>
<p><img src="equations/math-a8b80ef09cf6.svg" alt="数学公式"></p>
<p>于是</p>
<p><img src="equations/math-6c2e281ff085.svg" alt="数学公式"></p>
<p>临界点附近两个特征值仍为共轭复数，共同实部是 <img src="equations/inline-322193ea12b0.svg" alt="\widehat T/2" align="middle">。因此平衡点在 m 增大经过 4.8 时，由 sink 变为 source。仅固定 <img src="equations/inline-c70d8bb2bdc5.svg" alt="X=1/5" align="middle"> 对 m 求偏导会得到负数 <code>-5/24</code>，并错误地判断穿越方向。</p>
<p><strong>为什么这是这条消费路径上唯一的可行零迹点？</strong> 在平衡分支上先消去 m：</p>
<p><img src="equations/math-2008ac58d02e.svg" alt="数学公式"></p>
<p>直接因式分解得到</p>
<p><img src="equations/math-807e376d54ea.svg" alt="数学公式"></p>
<p>可行的零迹点必须在 <img src="equations/inline-8f2524de3a44.svg" alt="0&lt;X&lt;x_p=9/20" align="middle">，因为零迹要求 <img src="equations/inline-a7bf799b4bdf.svg" alt="Xf'(X)=2f(X)/m&gt;0" align="middle">。上式三次因子的判别式为 <img src="equations/inline-25ec2937618d.svg" alt="-214501937500&lt;0" align="middle">，故只有一个实根；它在 1 与 2 之间，因为两端值异号。因此这个因子在所需区间内没有零点，唯一候选点就是 <img src="equations/inline-c70d8bb2bdc5.svg" alt="X=1/5" align="middle">。</p>
</details>

</td>
</tr></tbody>
</table>

### 9.3 非线性项怎样决定新轨道吸引还是排斥？

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），Example3.1：实际捕食模型的 Hopf 计算。</strong> 原系统 → 移动平衡点 → Jacobian → 横截性 → 张量与特征向量 → 三次系数与周期轨道。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=122">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov（1998），Example 3.1，式 (3.22)–(3.24)，pp.101–104。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=122">原文 PDF，第122页</a>。这是书中实际完成高阶求导、特征向量投影和 Lyapunov 系数计算的捕食模型。以下把书中的分岔参数 <img src="equations/inline-4893e9df8b54.svg" alt="\alpha" align="middle" /> 改记为 <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" />。</p>
<h4>1. 原方程、计算时间与临界平衡点</h4>
<p><img src="equations/math-b3de35f8d93f.svg" alt="\frac{dx_1}{dt}=rx_1(1-x_1)-\frac{cx_1x_2}{a+x_1},\qquad\frac{dx_2}{dt}=-dx_2+\frac{cx_1x_2}{a+x_1}." /></p>
<p>书中假设 <img src="equations/inline-ad9b60d8e297.svg" alt="c&gt;d&gt;0,r&gt;0" align="middle" />，用 <img src="equations/inline-50122a9c06c5.svg" alt="dt=(a+x_1)d\tau" align="middle" /> 得到式 (3.23)：</p>
<p><img src="equations/math-336336e0e714.svg" alt="\frac{dx_1}{d\tau}=rx_1(a+x_1)(1-x_1)-cx_1x_2,\qquad\frac{dx_2}{d\tau}=-ad x_2+(c-d)x_1x_2." /></p>
<p>本列的系数按书中的 <img src="equations/inline-55d1823545b5.svg" alt="\tau" align="middle" /> 计算；右列依然采用我们原始时间。书中的临界值及平衡点为</p>
<p><img src="equations/math-613c0e67be0d.svg" alt="a_0=\frac{c-d}{c+d},\qquad E_0=\left(\frac d{c+d},\frac{rc}{(c+d)^2}\right),\qquad\omega^2=\frac{rc^2d(c-d)}{(c+d)^3}." /></p>
<h4>2. 平移后直接看出二阶、三阶项</h4>
<p>令 <img src="equations/inline-49d230f1a0b9.svg" alt="\xi=x-E_0" align="middle" />，式 (3.23) 精确成为</p>
<p><img src="equations/math-fb7fd080b5fb.svg" alt="\begin{aligned}\xi&#x27;_1&amp;=-\frac{cd}{c+d}\xi_2-\frac{rd}{c+d}\xi_1^2-c\xi_1\xi_2-r\xi_1^3,\\\xi&#x27;_2&amp;=\frac{cr(c-d)}{(c+d)^2}\xi_1+(c-d)\xi_1\xi_2.\end{aligned}" /></p>
<p>因此</p>
<p><img src="equations/math-ed3cbfcb39de.svg" alt="A=\begin{pmatrix}0&amp;-cd/(c+d)\\cr(c-d)/(c+d)^2&amp;0\end{pmatrix}." /></p>
<p>对于任意向量 <img src="equations/inline-f0d5267ecac6.svg" alt="u,v,w" align="middle" />，由二阶及三阶导数得到</p>
<p><img src="equations/math-6bdeceaf8cb0.svg" alt="B(u,v)=\begin{pmatrix}-\frac{2rd}{c+d}u_1v_1-c(u_1v_2+u_2v_1)\\(c-d)(u_1v_2+u_2v_1)\end{pmatrix},\qquad C(u,v,w)=\begin{pmatrix}-6r u_1v_1w_1\\0\end{pmatrix}." /></p>
<p>因子 <img src="equations/inline-a44c8a6613d9.svg" alt="2,6" align="middle" /> 来自求导，展开本身仍写成 <img src="equations/inline-f951f3f1b882.svg" alt="A\xi+B(\xi,\xi)/2+C(\xi,\xi,\xi)/6" align="middle" />。</p>
<h4>3. 原文选取的左右特征向量</h4>
<p><img src="equations/math-e18caccca897.svg" alt="q=\begin{pmatrix}cd\\-i\omega(c+d)\end{pmatrix},\qquad p=\frac1{2\omega cd(c+d)}\begin{pmatrix}\omega(c+d)\\-icd\end{pmatrix}." /></p>
<p>直接算得 <img src="equations/inline-e7b06c0eebe8.svg" alt="Aq=i\omega q" align="middle" />、<img src="equations/inline-1e87ecb3da0a.svg" alt="A^Tp=-i\omega p" align="middle" />，而</p>
<p><img src="equations/math-e6bbd0ca6ab1.svg" alt="\bar p^Tq=\frac12+\frac12=1." /></p>
<p>这里 <img src="equations/inline-7f80b823f78b.svg" alt="q_1=cd" align="middle" />；右列固定 <img src="equations/inline-dc9cc7d952ba.svg" alt="q_1=1" align="middle" />，所以不能要求两个模型的数值系数相同。</p>
<h4>4. 把向量真正代入张量</h4>
<p>先有</p>
<p><img src="equations/math-48e3be3e4546.svg" alt="\begin{aligned}B(q,q)&amp;=\begin{pmatrix}-2rc^2d^3/(c+d)+2ic^2d\omega(c+d)\\-2icd\omega(c^2-d^2)\end{pmatrix},\\B(q,\bar q)&amp;=\begin{pmatrix}-2rc^2d^3/(c+d)\\0\end{pmatrix},\qquad C(q,q,\bar q)=\begin{pmatrix}-6rc^3d^3\\0\end{pmatrix}.\end{aligned}" /></p>
<p>再乘 <img src="equations/inline-7c8d64ad96d1.svg" alt="\bar p^T" align="middle" />，得到书中 p.103–104 的三个实际系数：</p>
<p><img src="equations/math-c80cabe769e3.svg" alt="\begin{aligned}g_{20}&amp;=\frac{cd(c^2-d^2-rd)}{c+d}+i\omega c(c+d),\\g_{11}&amp;=-\frac{rcd^2}{c+d},\qquad g_{21}=-3rc^2d^2.\end{aligned}" /></p>
<h4>5. 最后一步实部计算</h4>
<p>设 <img src="equations/inline-bfdb11f0ad2b.svg" alt="g_{20}=U+iV" align="middle" />、<img src="equations/inline-2d7a8fa06104.svg" alt="g_{11}=W\in\mathbb R" align="middle" />。则 <img src="equations/inline-d139b6ceaf68.svg" alt="\operatorname{Re}(ig_{20}g_{11})=-VW" align="middle" />。这里</p>
<p><img src="equations/math-97986acd6d94.svg" alt="-VW=-[\omega c(c+d)]\left[-\frac{rcd^2}{c+d}\right]=\omega rc^2d^2." /></p>
<p>因此式 (3.20) 给出</p>
<p><img src="equations/math-003416e8deb3.svg" alt="\ell_1=\frac{\operatorname{Re}(ig_{20}g_{11}+\omega g_{21})}{2\omega^2}=\frac{\omega rc^2d^2-3\omega rc^2d^2}{2\omega^2}=-\frac{rc^2d^2}{\omega}&lt;0." /></p>
<p>这里从完整方程一直算到最终负号；中间张量向量和实部运算是为复算而补展开的代数。书中再结合 <img src="equations/inline-0fc04db9accb.svg" alt="\mu&#x27;(a_0)&lt;0" align="middle" /> 得到 <img src="equations/inline-e08688ae4390.svg" alt="a&lt;a_0" align="middle" /> 一侧的稳定小周期轨道。右列执行对应计算，但使用我们的分母 <img src="equations/inline-ced5e520079a.svg" alt="\beta+y" align="middle" />、原时间、实际导数和独立归一化。</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. 我们的代入 / 验证</strong>

<p>我们对 F、G 作二三阶求导，采用 q₁=1、⟨p,q⟩=1，计算 c_H=Re(G₂₁)/2=−1525/168。</p>

<strong>2. 我们的代入 / 验证</strong>

<p>结合前一步 T̂′&gt;0，证明 m&gt;m_H 一侧出现稳定小极限环；右栏保留所有具体高阶导数和独立核验。</p>

<details><summary><strong>具体数学说明：9.3 的完整计算</strong></summary>
<p>在临界平衡点作局部平移 <img src="equations/inline-ee1f2fe515dd.svg" alt="\xi=(x-1/5,y-6/25)^{\mathsf T}" align="middle">，把向量场记为 <img src="equations/inline-c19f6c0d7c77.svg" alt="\mathcal F=(F,G)^{\mathsf T}" align="middle">。Taylor 展开为</p>
<p><img src="equations/math-af41eba69a99.svg" alt="数学公式"></p>
<p><img src="equations/inline-b3b3732c9a3a.svg" alt="\mathcal B" align="middle">、<img src="equations/inline-db3c7ac27862.svg" alt="\mathcal C" align="middle"> 分别收集二阶与三阶偏导数，本身不再包含 <code>1/2</code>、<code>1/6</code>。例如</p>
<p><img src="equations/math-d222e6fe03b9.svg" alt="数学公式"></p>
<p>本模型的二阶导数是</p>
<p><img src="equations/math-9da084f95230.svg" alt="数学公式"></p>
<p>非零三阶导数及其对称排列是</p>
<p><img src="equations/math-945a8c81ef3a.svg" alt="数学公式"></p>
<p>令 <img src="equations/inline-0958583e949b.svg" alt="\omega=\sqrt{7/5}" align="middle">。可选择</p>
<p><img src="equations/math-e73618d6fc1e.svg" alt="数学公式"></p>
<p>它们满足 <img src="equations/inline-e7b06c0eebe8.svg" alt="Aq=i\omega q" align="middle">、<img src="equations/inline-b1a306e7fbfd.svg" alt="A^{\mathsf T}p=-i\omega p" align="middle"> 与 <img src="equations/inline-97a5bfa0253b.svg" alt="\bar p^{\,T}q=1" align="middle">。这确定了复振幅坐标的尺度。</p>
<p>先计算消去二阶项所需的两个向量：</p>
<p><img src="equations/math-3bcb1c102e27.svg" alt="数学公式"></p>
<p>再把三阶项与二阶项引起的修正一起投影到临界模态：</p>
<p><img src="equations/math-729bd7bc99fc.svg" alt="数学公式"></p>
<p>因此，原始时间中的振幅三次系数是</p>
<p><img src="equations/math-a2d002adf627.svg" alt="数学公式"></p>
<p>不同资料可能使用 <img src="equations/inline-2dcc373892ce.svg" alt="\ell_1=c_H/\omega" align="middle">，或者使用实振幅 <img src="equations/inline-a5b0c7b7c130.svg" alt="R=2\rho" align="middle"> 下的系数 <img src="equations/inline-fc46d46339db.svg" alt="c_R=c_H/4" align="middle">。这些数值不能直接混用。本页固定原始时间和 <img src="equations/inline-5bfb0d96aa8b.svg" alt="\rho=|w|" align="middle"> 的约定；局部坐标展开以 <img src="equations/inline-066c3f64fe2c.svg" alt="\xi=wq+\bar w\bar q+O(|w|^2)" align="middle"> 开始。</p>
<p>运行 <code>python3 verify_hopf.py</code> 可逐一检查平衡点、特征向量归一化、张量、两个中间向量及上述有理数结果。它验证代数代入，局部周期轨道的存在结论仍来自满足条件后的 Hopf 定理。</p>
</details>

</td>
</tr></tbody>
</table>

### 9.4 合并检验，得到周期轨道的方向与稳定性

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），Example3.1：实际捕食模型的 Hopf 计算。</strong> 原系统 → 移动平衡点 → Jacobian → 横截性 → 张量与特征向量 → 三次系数与周期轨道。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=108">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov（1998），§3.4 的式 (3.6)–(3.9)、§3.5 的 Lemma 3.7 与 Theorem 3.3，以及 Example 3.1。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=108">原文 PDF，第108页</a>。本列先完成原文正规形的周期轨道计算，再代回前面实际捕食算例的系数。</p>
<h4>1. 书中正规形的非零振幅怎样求？</h4>
<p>对 <img src="equations/inline-8dc19a8295c1.svg" alt="\dot z=(b+i)z-z|z|^2" align="middle" />，极坐标给 <img src="equations/inline-5eac5b688682.svg" alt="\dot\rho=\rho(b-\rho^2),\dot\varphi=1" align="middle" />。在 <img src="equations/inline-f88d8f2850cd.svg" alt="\rho&gt;0" align="middle" /> 上令径向右端为零：</p>
<p><img src="equations/math-f5a3d8a7efe6.svg" alt="b-\rho^2=0,\qquad\rho_*=\sqrt b." /></p>
<p>因此只有 <img src="equations/inline-2748bdd25691.svg" alt="b&gt;0" align="middle" /> 存在这一周期圆。它的周期为 <img src="equations/inline-fac740b460f4.svg" alt="2\pi" align="middle" />。对径向函数求导：</p>
<p><img src="equations/math-8a30191f6797.svg" alt="\frac{d}{d\rho}[\rho(b-\rho^2)]_{\rho=\sqrt b}=b-3b=-2b&lt;0." /></p>
<p>这给出周期轨道的吸引性。原点的径向导数为 <img src="equations/inline-3e23e8160039.svg" alt="b" align="middle" />，故它同时变成排斥。</p>
<h4>2. 对实际算例保留尚未归一化的系数</h4>
<p>书中 Example 3.1 已得到</p>
<p><img src="equations/math-9bab838d34c3.svg" alt="\mu&#x27;(a_0)=-\frac{rd}{2(c-d)},\qquad\ell_1=-\frac{rc^2d^2}{\omega_0}." /></p>
<p>在书中多项式系统的 <img src="equations/inline-55d1823545b5.svg" alt="\tau" align="middle" /> 时间下，<img src="equations/inline-c2974d2cde8b.svg" alt="c_{\tau}=\omega_0\ell_1=-rc^2d^2" align="middle" />。令 <img src="equations/inline-0a11cd55eb07.svg" alt="\delta a=a-a_0" align="middle" />，则未缩放振幅的主部为</p>
<p><img src="equations/math-e2ccb25d1878.svg" alt="\rho&#x27;=\rho\left[-\frac{rd}{2(c-d)}\delta a-rc^2d^2\rho^2+\cdots\right]." /></p>
<p>求非零振幅，补展开得到</p>
<p><img src="equations/math-6d624993e711.svg" alt="\rho_*^2=-\frac{\delta a}{2c^2d(c-d)}+o(|\delta a|)." /></p>
<p>它要求 <img src="equations/inline-e08688ae4390.svg" alt="a&lt;a_0" align="middle" />，与书中的结论完全一致。这一侧 <img src="equations/inline-342ea2f0e679.svg" alt="\mu&gt;0" align="middle" />，平衡点排斥，而非零径向平衡的导数为 <img src="equations/inline-6866ade847e5.svg" alt="-2\mu+o(|\delta a|)&lt;0" align="middle" />，所以小周期轨道吸引。</p>
<h4>3. 原文时间变换对周期有什么影响？</h4>
<p>书中频率 <img src="equations/inline-c21a9164798a.svg" alt="\omega_0" align="middle" /> 对应 <img src="equations/inline-55d1823545b5.svg" alt="\tau" align="middle" />。原始时间满足 <img src="equations/inline-50122a9c06c5.svg" alt="dt=(a+x_1)d\tau" align="middle" />，因此当周期轨道缩向临界平衡点时，</p>
<p><img src="equations/math-03a74fc29a91.svg" alt="T_t\longrightarrow(a_0+x_1^*)\frac{2\pi}{\omega_0}=\frac c{c+d}\frac{2\pi}{\omega_0}." /></p>
<p>正时间因子保持轨道及稳定性，但周期数值必须换算。这是对书中 p.102 脚注3的明确计算。我们的右列直接保留原时间，因此使用自己的 <img src="equations/inline-7fb512ffda83.svg" alt="2\pi/\sqrt D" align="middle" />。</p>
<h4>4. 为什么图中要画一对极值？</h4>
<p>复坐标投影有 <img src="equations/inline-c02fcc9b1019.svg" alt="x-E(a)=zq+\bar z\bar q+O(|z|^2)" align="middle" />。书中 <img src="equations/inline-7f80b823f78b.svg" alt="q_1=cd" align="middle" />，所以猎物分量最低阶为</p>
<p><img src="equations/math-742968c01d45.svg" alt="x_1-x_1^*(a)=2cd\rho\cos\varphi+O(\rho^2)." /></p>
<p>于是同一周期轨道对应 <img src="equations/inline-95700abd863b.svg" alt="x_{1,\max/\min}=x_1^*(a)\pm2cd\rho+O(\rho^2)" align="middle" />。这里是对原文坐标变换的补充读图推导；两个极值来自同一条周期轨道。</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. 我们的代入 / 验证</strong>

<p>当 m&gt;m_H，μ&gt;0、c_H&lt;0；原 Sink 变成 Source，同时出现稳定的小振幅周期轨道。</p>

<strong>2. 我们的代入 / 验证</strong>

<p>图中橙色空心圆是某个 m 下同一周期轨道的猎物上、下极值，不是两个新的平衡点；数值轨迹与复算图保留。</p>

<details><summary><strong>具体数学说明：9.4 的完整计算</strong></summary>
<p>令 <img src="equations/inline-5411f5dc619d.svg" alt="\Delta m=m-m_H" align="middle">。正规形在原始时间中给出</p>
<p><img src="equations/math-aeda97e73f2c.svg" alt="数学公式"></p>
<p><img src="equations/inline-c379b4617b75.svg" alt="\rho=0" align="middle"> 对应平衡点；正的恒定振幅对应一条周期轨道。令非零振幅处的括号为零，得到</p>
<p><img src="equations/math-cbe8cb49eb65.svg" alt="数学公式"></p>
<p>所以足够接近临界点时，只有 <img src="equations/inline-84ffe2d6637f.svg" alt="\Delta m&gt;0" align="middle"> 一侧存在这一支正振幅小周期轨道。在该振幅处，径向导数的主项是</p>
<p><img src="equations/math-f80c97684dc2.svg" alt="数学公式"></p>
<p>意味着振幅偏大时回落、偏小时增加，这就是周期轨道吸引的含义。其周期趋于</p>
<p><img src="equations/math-76012a22de77.svg" alt="数学公式"></p>
<p>临界参数 <img src="equations/inline-804d8fd273ac.svg" alt="\Delta m=0" align="middle"> 时，首个有效径向项为 <img src="equations/inline-a1a75d9569e2.svg" alt="c_H\rho^3&lt;0" align="middle">，所以原来的平衡点是局部渐近稳定的弱焦点；不能因线性实部为零就称它为“中心”。</p>
<p>由于 <img src="equations/inline-dc9cc7d952ba.svg" alt="q_1=1" align="middle">，猎物振荡在最低阶有 <img src="equations/inline-3712a187efe2.svg" alt="x-X(m)=2\rho\cos\phi+O(\rho^2)" align="middle">。这解释了周期轨道为什么在分岔图上对应一对极值。数值图直接积分原方程计算极值；图中远离临界点的橙点没有套用这个局部近似式。</p>
<p><strong>结论的范围。</strong> Hopf 定理给出临界点附近的一支小周期轨道。报告另外利用唯一平衡点、持续生存和 Poincaré–Bendixson 理论证明：本消费路径上每个 <img src="equations/inline-6c55d6b4e698.svg" alt="m&gt;24/5" align="middle"> 的非平衡正轨迹均有周期极限。但这些结论仍不确定全部周期轨道的总数，也不把每个数值轨道自动认定为同一支全局延拓。</p>
</details>

</td>
</tr></tbody>
</table>

### 9.5 PPT 下方的两个 k 阈值来自另一条参数路径

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），Example8.3：Bazykin 模型的两段 Hopf 曲线。</strong> 写出原方程、消元平衡式、零迹曲线及不同参数截面的检查步骤。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=346">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>对应的实际文献算例。</strong> Kuznetsov（1998），Example 8.3（Bazykin 捕食模型），pp.325–328、Figures 8.9–8.10。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=346">原文 PDF，第346页</a>。该例实际出现两段 Hopf 曲线，适合说明为什么要沿选定参数路径分别计算，而不能把两次阈值混成同一个参数族。以下保留文献参数 <img src="equations/inline-f92819cfb3f2.svg" alt="a,\delta,\varepsilon" align="middle" />；<img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /> 对应原文 <img src="equations/inline-4893e9df8b54.svg" alt="\alpha" align="middle" />。</p>
<h4>1. 原文系统与正平衡条件</h4>
<p>书中固定 <img src="equations/inline-3f1b7ee5d03b.svg" alt="\gamma=1" align="middle" />，并采用足够小的正 <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" />（原文写 <img src="equations/inline-cd6251a77813.svg" alt="0&lt;\varepsilon\ll1" align="middle" />）；<img src="equations/inline-5884d0e4f177.svg" alt="a,\delta" align="middle" /> 是非负参数。下面讨论两者为正的内部参数区域：</p>
<p><img src="equations/math-dd2996f7803b.svg" alt="\dot x=x-\frac{xy}{1+ax}-\varepsilon x^2,\qquad\dot y=-y+\frac{xy}{1+ax}-\delta y^2." /></p>
<p>对正平衡点，两式分别除以 <img src="equations/inline-968e772cf168.svg" alt="x,y" align="middle" />，得到</p>
<p><img src="equations/math-55c9e5b76041.svg" alt="y=(1+ax)(1-\varepsilon x),\qquad\delta y=\frac{x}{1+ax}-1." /></p>
<p>消去 <img src="equations/inline-a1fce4363854.svg" alt="y" align="middle" />，形成实际三次平衡式</p>
<p><img src="equations/math-f6fe981d63b8.svg" alt="Q(x;a,\delta)=\delta(1+ax)^2(1-\varepsilon x)-(1-a)x+1=0." /></p>
<p>这一消元是对书中算例的补充展开。可行性要求 <img src="equations/inline-17be29a8a74e.svg" alt="x&gt;0" align="middle" />、<img src="equations/inline-f427bfaaaa4e.svg" alt="1-\varepsilon x&gt;0" align="middle" />，且第二条等式右端为正。</p>
<h4>2. 对同一个平衡点计算零迹条件</h4>
<p>直接求 Jacobian，并用上面两个平衡关系化简：</p>
<p><img src="equations/math-0e3b937c9af7.svg" alt="T=1-2\varepsilon x-\frac{y}{(1+ax)^2}-\delta y=\frac{1+(2a-\varepsilon-1)x-2a\varepsilon x^2}{1+ax}." /></p>
<p>因此零迹点满足 <img src="equations/inline-3b6d2681a313.svg" alt="Q=0" align="middle" /> 和</p>
<p><img src="equations/math-b1f34eb5f92a.svg" alt="1+(2a-\varepsilon-1)x-2a\varepsilon x^2=0." /></p>
<p>把平衡坐标消去后，书中 p.326 给出参数曲线 <img src="equations/inline-aaa9402664f1.svg" alt="h" align="middle" />：</p>
<p><img src="equations/math-98aa5691f7d4.svg" alt="\begin{aligned}0={}&amp;4\varepsilon[a(a-1)+\varepsilon(a+1)]\\&amp;+[2(\varepsilon+1)a^2+(3\varepsilon^2-2\varepsilon-1)a+\varepsilon(\varepsilon^2-2\varepsilon+5)]\delta\\&amp;+(a+\varepsilon-1)^2\delta^2.\end{aligned}" /></p>
<p>记上式的多项式为 <img src="equations/inline-e7a707c4346d.svg" alt="h(a,\delta)" align="middle" />，迹的分子为 <img src="equations/inline-c90d4d79707e.svg" alt="N(x)=1+(2a-\varepsilon-1)x-2a\varepsilon x^2" align="middle" />。对上述两个多项式直接计算消元式，可核对</p>
<p><img src="equations/math-80fed46f1c83.svg" alt="\operatorname{Res}_x(Q,N)=-a^2\varepsilon\,h(a,\delta)." /></p>
<p>在 <img src="equations/inline-15e930a88311.svg" alt="a&gt;0,\varepsilon&gt;0" align="middle" /> 区域，这个非零因子可以除去，给出原文的零迹候选曲线；仍须把根代回检验正平衡的可行性。</p>
<h4>3. 原文怎样从一条零迹曲线分出两段 Hopf？</h4>
<p>在上述固定小 <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" /> 的参数图景中，书中在每个候选点继续检查行列式。零迹曲线与 fold 曲线在两个 BT 点相切；两个 BT 点之间的一段对应零迹鞍点，<img src="equations/inline-7d857db4f9d6.svg" alt="D&lt;0" align="middle" />，两侧满足 <img src="equations/inline-d45123816b8e.svg" alt="D&gt;0" align="middle" /> 的部分才标为 <img src="equations/inline-797bc465d422.svg" alt="h_1,h_2" align="middle" /> 两段 Hopf 曲线。书中进一步检查 <img src="equations/inline-8a05e9794981.svg" alt="\ell_1" align="middle" />：其中一段还经过 <img src="equations/inline-ce2717113c12.svg" alt="\ell_1=0" align="middle" /> 的 Bautin 点，因此连“小周期是否吸引”也需要在所选位置重新计算。</p>
<h4>4. 固定一条参数路径时怎样实际验证穿越？</h4>
<p>若路径写为 <img src="equations/inline-3949ee14ed27.svg" alt="(a(s),\delta(s))" align="middle" />，从 <img src="equations/inline-3b6d2681a313.svg" alt="Q=0" align="middle" /> 隐式求导得</p>
<p><img src="equations/math-837b6a95605a.svg" alt="x&#x27;(s)=-\frac{Q_a a&#x27;(s)+Q_\delta\delta&#x27;(s)}{Q_x}." /></p>
<p>把它代入迹的链式法则：</p>
<p><img src="equations/math-7bed7d09bf23.svg" alt="\frac{dT}{ds}=T_xx&#x27;(s)+T_a a&#x27;(s)+T_\delta\delta&#x27;(s)." /></p>
<p>这两行是对原文二维参数曲线的单参数截面计算展开。每个交点都必须满足可行性、<img src="equations/inline-d45123816b8e.svg" alt="D&gt;0" align="middle" />、<img src="equations/inline-8b7fa3cc4b11.svg" alt="dT/ds\ne0" align="middle" />、<img src="equations/inline-83ec10506476.svg" alt="\ell_1\ne0" align="middle" />，才是该路径上的非退化 Hopf。</p>
<p><strong>与右列对应。</strong> 文献的两段曲线属于 Bazykin 的 <img src="equations/inline-87532b758a39.svg" alt="(a,\delta)" align="middle" /> 参数平面；我们右列的两个阈值来自另外一条、明确固定其余参数的 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" /> 路径。右列重新给出两次谱与三次系数计算，不从文献图或本页主图的 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 路径移植数值。</p>
<h4>5. 在实际 Bazykin 方程中完整计算两次穿越</h4>
<p>下面是根据 Example8.3 独立复算的参数截面，明确作为对书中图像的补充计算。固定 <img src="equations/inline-713b220b8915.svg" alt="\varepsilon=1/100" align="middle" />、<img src="equations/inline-ea0a7e034ada.svg" alt="\delta=1/5" align="middle" />，改变原文参数 <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" />，不使用我们模型的任何系数。此时零迹多项式化为</p>
<p><img src="equations/math-195d91e74cb1.svg" alt="2420000a^2-1613700a+247821=0,\qquad a_\pm=\frac{1467}{4400}\pm\frac{\sqrt{1401}}{400}." /></p>
<p><img src="equations/inline-4ae81572f06e.svg" alt="Q" align="middle" /> 除以 <img src="equations/inline-8ce86a6ae65d.svg" alt="N" align="middle" /> 的余式为 <img src="equations/inline-30a7a68b90a1.svg" alt="[(22000a-11801)x+12100]/2000" align="middle" />，因此无需猜测平衡分支就能求公共根：</p>
<p><img src="equations/math-2827591c92e2.svg" alt="x_\pm=\frac{12100}{11801-22000a_\pm},\qquad y_\pm=(1+a_\pm x_\pm)(1-x_\pm/100)." /></p>
<p>两点均为正，且 <img src="equations/inline-528a253971f0.svg" alt="x&lt;100" align="middle" />。记 <img src="equations/inline-97677e287148.svg" alt="S=1+ax" align="middle" />，直接求导得到原文模型实际的 Jacobian</p>
<p><img src="equations/math-d0bdbb948d8c.svg" alt="J=\begin{pmatrix}1-y/S^2-2\varepsilon x&amp;-x/S\\y/S^2&amp;-1+x/S-2\delta y\end{pmatrix}." /></p>
<p>在共存点，右下元素为 <img src="equations/inline-61e53eb45edf.svg" alt="-\delta y" align="middle" />，所以</p>
<p><img src="equations/math-2634e577c1a1.svg" alt="D=-\delta y(1-y/S^2-2\varepsilon x)+\frac{xy}{S^3}." /></p>
<p>使用 <img src="equations/inline-b0fea506ee9f.svg" alt="x_a=-Q_a/Q_x" align="middle" /> 与 <img src="equations/inline-210e49686d29.svg" alt="T_a^{\rm total}=T_a-T_xQ_a/Q_x" align="middle" />。两个点都有 <img src="equations/inline-19054e96a3f6.svg" alt="Q_x\ne0" align="middle" />；代入得到以下<strong>补充数值计算</strong>：</p>
<table>
<thead>
<tr>
<th>量</th>
<th style="text-align:right">较低穿越点 <img src="equations/inline-5754d847337c.svg" alt="a_-" align="middle" /></th>
<th style="text-align:right">较高穿越点 <img src="equations/inline-c2e5d94d09de.svg" alt="a_+" align="middle" /></th>
</tr>
</thead>
<tbody>
<tr>
<td><img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /></td>
<td style="text-align:right">0.239834254548</td>
<td style="text-align:right">0.426983927270</td>
</tr>
<tr>
<td><img src="equations/inline-2d711642b726.svg" alt="x" align="middle" /></td>
<td style="text-align:right">1.854506628912</td>
<td style="text-align:right">5.026266186951</td>
</tr>
<tr>
<td><img src="equations/inline-a1fce4363854.svg" alt="y" align="middle" /></td>
<td style="text-align:right">1.417980781311</td>
<td style="text-align:right">2.988001762541</td>
</tr>
<tr>
<td><img src="equations/inline-3f39d5c348e5.svg" alt="D" align="middle" /></td>
<td style="text-align:right">0.791537688694</td>
<td style="text-align:right">0.125148344723</td>
</tr>
<tr>
<td><img src="equations/inline-81ff74683ff9.svg" alt="T_a^{\rm total}" align="middle" /></td>
<td style="text-align:right">0.764671048672</td>
<td style="text-align:right">−7.249929201145</td>
</tr>
<tr>
<td>原时间三次系数 <img src="equations/inline-c609f244935c.svg" alt="c_B" align="middle" />，取 <img src="equations/inline-dc9cc7d952ba.svg" alt="q_1=1" align="middle" /></td>
<td style="text-align:right">−0.004650328706</td>
<td style="text-align:right">−0.014992431965</td>
</tr>
</tbody>
</table>
<h4>6. 复算表中的非线性系数</h4>
<p>仍对同一套原文有理方程求导，二阶导数为</p>
<p><img src="equations/math-58515113319f.svg" alt="\begin{aligned}F_{xx}&amp;=2ay/S^3-2\varepsilon,&amp;F_{xy}&amp;=-S^{-2},&amp;F_{yy}&amp;=0,\\G_{xx}&amp;=-2ay/S^3,&amp;G_{xy}&amp;=S^{-2},&amp;G_{yy}&amp;=-2\delta.\end{aligned}" /></p>
<p>非零三阶导数及其对称排列为</p>
<p><img src="equations/math-116e933dd54a.svg" alt="F_{xxx}=-6a^2y/S^4,\quad F_{xxy}=2a/S^3,\qquad G_{xxx}=6a^2y/S^4,\quad G_{xxy}=-2a/S^3." /></p>
<p>用这些原始导数组装 <img src="equations/inline-d8568ab81c0e.svg" alt="B,C" align="middle" />，Taylor 系数 <img src="equations/inline-af021b0b3f5f.svg" alt="1/2,1/6" align="middle" /> 保留在外。在任一穿越点，令 <img src="equations/inline-d52503f50a8b.svg" alt="\omega=\sqrt D" align="middle" />，取</p>
<p><img src="equations/math-583d674943dc.svg" alt="q=\begin{pmatrix}1\\(i\omega-J_{11})/J_{12}\end{pmatrix},\qquad\bar p^T=\frac{(-\bar q_2,1)}{q_2-\bar q_2}." /></p>
<p>于是 <img src="equations/inline-b860e60b9734.svg" alt="\bar p^Tq=1" align="middle" />、<img src="equations/inline-182522cda107.svg" alt="\bar p^T\bar q=0" align="middle" />。Cayley–Hamilton 给 <img src="equations/inline-d890f4be678e.svg" alt="J^2=-\omega^2I" align="middle" />，因此需要求解的两个线性系统可直接写成</p>
<p><img src="equations/math-954146e9a5b0.svg" alt="h_{11}=\frac{J B(q,\bar q)}{\omega^2},\qquad h_{20}=-\frac{(2i\omega I+J)B(q,q)}{3\omega^2}." /></p>
<p>较低、较高穿越点的计算结果依次为</p>
<p><img src="equations/math-77d1998f7e88.svg" alt="\begin{aligned}h_{11,-}&amp;\approx\binom{0.36353063}{0.07552133},\\h_{20,-}&amp;\approx\binom{0.58420715-0.36745933i}{-0.38510828-0.37365614i},\\h_{11,+}&amp;\approx\binom{0.98085698}{0.35836089},\\h_{20,+}&amp;\approx\binom{-0.07571817+0.04607167i}{-0.01645924+0.07877282i}.\end{aligned}" /></p>
<p>最后计算</p>
<p><img src="equations/math-476d24d811c1.svg" alt="G_{21}=\bar p^T[C(q,q,\bar q)+2B(q,h_{11})+B(\bar q,h_{20})],\qquad c_B=\tfrac12\operatorname{Re}G_{21}." /></p>
<p>分别得到 <img src="equations/inline-4686c2af1939.svg" alt="G_{21,-}\approx-0.009300657413-0.139298582079i" align="middle" /> 与 <img src="equations/inline-5d1f3fd5700f.svg" alt="G_{21,+}\approx-0.029984863929-0.206641771367i" align="middle" />，故两个 <img src="equations/inline-c609f244935c.svg" alt="c_B" align="middle" /> 都负。结合迹穿越方向相反，便得到 <img src="equations/inline-5754d847337c.svg" alt="a_-" align="middle" /> 稍右侧与 <img src="equations/inline-c2e5d94d09de.svg" alt="a_+" align="middle" /> 稍左侧的稳定小周期轨道。这证明的是两个局部事件，不是两条周期族的全局连接。<a href="verify_bazykin_source.py">源模型复算脚本</a> 独立对原方程求导，核验根式与可行性，求移动平衡点导数，并以 60 位精度计算张量投影。</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. 我们的代入 / 验证</strong>

<p>主图扫描 m；另一个族固定 (r,α,m,β,e,d)=(8/3,2,6,1,1,1)，只扫描 k。</p>

<strong>2. 我们的代入 / 验证</strong>

<p>第二族得到 k=2 与 k≈2.51408 两次 Hopf crossing，具体参数和谱检验在右栏展开。</p>

<details><summary><strong>具体数学说明：9.5 的完整计算</strong></summary>
<p>这里使用另一组固定参数。将平衡条件解为 k 关于猎物平衡密度 X 的函数，得到</p>
<p><img src="equations/math-f400ffedb230.svg" alt="数学公式"></p>
<p>沿分支的迹为</p>
<p><img src="equations/math-057c2f2e437c.svg" alt="数学公式"></p>
<p>两个正零点为 <img src="equations/inline-4f7a8ee68bab.svg" alt="X_1=1/2" align="middle"> 与 <img src="equations/inline-a0ced5b24564.svg" alt="X_2=(9+\sqrt{241})/32" align="middle">。代入平衡条件得到</p>
<p><img src="equations/math-ae4a94ec5465.svg" alt="数学公式"></p>
<p>报告研究的区间为 <img src="equations/inline-3084c0d952ac.svg" alt="19/10\le k\le13/5" align="middle">。在此区间，<img src="equations/inline-c22beacde70b.svg" alt="P_X" align="middle"> 的判别式为 <img src="equations/inline-bb036067a770.svg" alt="128(8k^2-23k+2)/(9k^2)&lt;0" align="middle">，且首项系数为正，所以平衡点唯一而简单，<img src="equations/inline-059dd88dd4be.svg" alt="X'(k)&gt;0" align="middle">。上面的迹因式分解随后给出：两个阈值之间是 source，区间内两侧是 sink。</p>
<p>两次穿越处原始时间的完整检验值是</p>
<p><img src="equations/math-3ad058f19372.svg" alt="数学公式"></p>
<p><img src="equations/math-a3c80d229f58.svg" alt="数学公式"></p>
<p>因此小吸引周期轨道分别出现在 <img src="equations/inline-1bdfdabfb7cc.svg" alt="k_1" align="middle"> 的右侧和 <img src="equations/inline-a8cd867fa822.svg" alt="k_2" align="middle"> 的左侧；两个临界点本身都是吸引弱焦点。两支局部周期轨道是否连接成同一全局分支，以及恢复局部稳定后远处是否仍有周期轨道，不能只由这两次局部检验决定。</p>
<p><strong>报告对应与复算：</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">报告 PDF</a> 的 Theorem 3.3(v)、Theorem 3.5(i)–(ii)，以及 <a href="../references/report-v9/Report_Group2_v9.tex">TeX 原稿</a> 中 <code>hopf:total</code>、<code>hopf:tensor</code>、<code>hopf:shared</code>、<code>hopf:kvalues</code>。本页精确检查见 <a href="verify_hopf.py">verify_hopf.py</a>；另见 <a href="verify_enrichment.py">verify_enrichment.py</a>：以精确的分支／谱代数和 60 位张量计算独立核验两次富营养化事件；数值曲线的复算条件写在 <a href="figures/hopf-consumption.py">绘图脚本</a> 中。</p>
</details>

</td>
</tr></tbody>
</table>

