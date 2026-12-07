[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 10](../Detailed%20Explanation%20for%20Slide%2010/README.md) · [下一页：Slide 12](../Detailed%20Explanation%20for%20Slide%2012/README.md)

# Slide 11 — 折叠与 Hopf 在哪里汇合

> A Fold and a Hopf Curve Meet at a Bogdanov–Takens Point

## 01 — Mathematical Questions（数学问题）

- 一个平衡点既可能参与碰撞，又可能失去稳定性；这两种变化怎样在参数平面里联系起来？
- “两个零特征值”为什么还不足以宣布 Bogdanov–Takens（BT）分岔？
- 沿图中的 k = 0.98 增加 m，哪些平衡点发生变化，哪一个一直存在？

**先区分两类曲线。** Fold 曲线表示两个平衡点相遇的参数组合；Hopf 曲线表示一个简单平衡点的特征值以非零频率穿过虚轴的参数组合。BT 点是特定的二重零特征值退化点，经过非退化检验后，它能把附近这两种分岔组织在一起。

## 02 — Main Results（核心结果）

固定原始参数

![数学公式](equations/math-7fc38b97515d.svg)

独立改变环境容量 k 和捕食强度 m。本例的 BT 参数与对应种群坐标为

![数学公式](equations/math-40bb7aa5848c.svg)

![BT 参数平面、两条曲线及其相切的放大图](figures/bt-curves-zh.svg)

**读图：** 两个坐标轴都是参数。竖虚线 k = 0.98 固定环境容量，沿它向上移动代表增加 m。右图放大两条曲线在 BT 的共同切线。Hopf 曲线内部满足 D > 0；它的 BT 端点满足 D = 0，端点本身不是一个非零频率 Hopf 点。

| 沿 k = 0.98 的位置 | 低密度平衡点 | 中间平衡点 | 高密度平衡点 |
| --- | --- | --- | --- |
| A：m = 3.385，尚未过 fold | 不存在 | 不存在 | sink |
| B：m = 3.389，fold 与 Hopf 之间 | 新产生的 sink | 新产生的 saddle | 仍是 sink |
| C：m = 3.399，已过 Hopf | 变成 source | 仍是 saddle | 仍是 sink |

这张表的计算来自 [样本数据](figures/bt-samples.json)。**发生两次变化的是低密度附近的结构；高密度吸引点保留。** 本页 BT 点本身也是不稳定的二重平衡点。

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

左列展开所引原文的方程、变换、代入和条件检验；右列保留我们原模型对应的完整计算。两侧均可独立展开，来源、符号和中间步骤分别写清。

### 11.1 先定位二重零特征值

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），第二版。</strong> 下方给出对应章节和公式位置，并展开原文的具体数学运算。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=336">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov（1998），§8.4.1，Step 0，式 (8.28)–(8.37)，pp.314–316。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=336">原文 PDF，第336页</a>。这里按作者的实际次序构造双零点的 Jordan 坐标。</p>
<h4>1. 原系统与必须分别检查的三个条件</h4>
<p>原文从 <img src="equations/inline-ae4afe4256be.svg" alt="\dot x=f(x,\alpha)" align="middle" />、<img src="equations/inline-dd1585bbbc12.svg" alt="x,\alpha\in\mathbb R^2" align="middle" /> 出发，在临界点令 <img src="equations/inline-1e079d3f2570.svg" alt="f(0,0)=0" align="middle" />，并写</p>
<p><img src="equations/math-1cc3af409783.svg" alt="\dot x=A_0x+F(x),\qquad F(x)=O(\|x\|^2)." /></p>
<p>双零谱给出 <img src="equations/inline-919b620ebe2b.svg" alt="\det A_0=\operatorname{tr}A_0=0" align="middle" />。Cayley–Hamilton 恒等式进一步给 <img src="equations/inline-5747b8a9468e.svg" alt="A_0^2=0" align="middle" />。作者还单独要求 (BT.0)：<img src="equations/inline-eb567118bcf6.svg" alt="A_0\ne0" align="middle" />。因而 <img src="equations/inline-993220b6cfa7.svg" alt="A_0" align="middle" /> 是秩1的幂零矩阵，有一个特征向量和一个广义特征向量。</p>
<h4>2. 求右 Jordan 链和对偶链</h4>
<p>式 (8.30)–(8.33) 选取</p>
<p><img src="equations/math-3b80b75594cf.svg" alt="A_0v_0=0,\quad A_0v_1=v_0,\qquad A_0^Tw_1=0,\quad A_0^Tw_0=w_1," /></p>
<p>并归一化为</p>
<p><img src="equations/math-b4ec3afebdad.svg" alt="w_0^Tv_0=w_1^Tv_1=1,\qquad w_0^Tv_1=w_1^Tv_0=0." /></p>
<p>这相当于构造基矩阵 <img src="equations/inline-6e405ad5f602.svg" alt="S=(v_0,v_1)" align="middle" /> 与逆矩阵 <img src="equations/inline-cf8c7f65df69.svg" alt="S^{-1}" align="middle" /> 的两行。任何状态都写成 <img src="equations/inline-215eb26de46c.svg" alt="x=y_1v_0+y_2v_1" align="middle" />，所以 <img src="equations/inline-9965b9c40ef9.svg" alt="y_1=w_0^Tx,y_2=w_1^Tx" align="middle" />。</p>
<h4>3. 逐项代入得到原文的线性标准形</h4>
<p><img src="equations/math-0c9fbb89229e.svg" alt="\begin{aligned}\dot y_1&amp;=w_0^TA_0(y_1v_0+y_2v_1)+w_0^TF(x)=y_2+w_0^TF(x),\\\dot y_2&amp;=w_1^TA_0(y_1v_0+y_2v_1)+w_1^TF(x)=w_1^TF(x).\end{aligned}" /></p>
<p>因此式 (8.35) 为</p>
<p><img src="equations/math-0456b59eb618.svg" alt="\dot y=\begin{pmatrix}0&amp;1\\0&amp;0\end{pmatrix}y+\begin{pmatrix}w_0^TF(y_1v_0+y_2v_1)\\w_1^TF(y_1v_0+y_2v_1)\end{pmatrix}." /></p>
<p>这不只是“特征值都为零”：剩下的线性项 <img src="equations/inline-cf2c46141bff.svg" alt="\dot y_1=y_2" align="middle" /> 仍然影响动力学。</p>
<h4>4. 为什么零谱还不等于 regular BT？</h4>
<p>书中下一步展开二次项并检验两个非零系数，再检验两参数映射的秩。举例，在临界正规形 <img src="equations/inline-ac98ba425dff.svg" alt="\dot y_1=y_2,\dot y_2=y_1^2-y_1y_2" align="middle" /> 中，二次项确实存在；若把第二式改成 <img src="equations/inline-b598131bfe7e.svg" alt="-y_1^3" align="middle" />，线性矩阵完全相同，但二次项退化，已不是同一个 regular BT 情形。这个比较直接显示后两行计算的必要性。</p>
<p>右列用 <img src="equations/inline-3072ed49e7e8.svg" alt="(u,v)=(x-z,F)" align="middle" /> 构造同一种非零幂零块，再实际计算自己方程中的系数。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们对原方程做的工作</strong>
<p>在 (k,m)=(1,17/5) 处，我们的平衡三次式具有 X=1/5 的二重根；其 Jacobian 满足 T=D=0、J≠0、J²=0。</p>
<strong>2. 我们对原方程做的工作</strong>
<p>同一三次方程另有 X=1/2 的简单根，它对应独立的高密度吸引平衡点，不参与低密度 BT 退化。</p>
<details><summary><strong>具体数学说明：11.1 的完整推导</strong></summary>
<p>本参数族的猎物人均增长率及平衡多项式为</p>
<p><img src="equations/math-f941a3e5418b.svg" alt="数学公式"></p>
<p><img src="equations/math-6088b3e4101f.svg" alt="数学公式"></p>
<p>在 <img src="equations/inline-d920b5c11645.svg" alt="k=1,m=17/5" align="middle" /> 有精确因式分解</p>
<p><img src="equations/math-21d6c057c534.svg" alt="数学公式"></p>
<p>由捕食者零增长线</p>
<p><img src="equations/math-3e5bb824a2d8.svg" alt="数学公式"></p>
<p>分别恢复</p>
<p><img src="equations/math-9023ef621161.svg" alt="数学公式"></p>
<p>两者都严格位于正象限。对于二重根，P8 已给出</p>
<p><img src="equations/math-f158abcfa8b8.svg" alt="数学公式"></p>
<p>这里 <img src="equations/inline-19e9090c427c.svg" alt="s=1/17" align="middle" />，所以 <img src="equations/inline-f889aa10a1c1.svg" alt="s+\beta/e=1/5" align="middle" />，在低密度二重根处 T 也为零。直接代入原始 Jacobian 得到</p>
<p><img src="equations/math-006bbbfa7fc6.svg" alt="数学公式"></p>
<p>因此两个特征值均为零，但矩阵并非零矩阵：它有一个长度为二的零特征值 Jordan 链。这里不能套用 P9 的 <img src="equations/inline-151c70693249.svg" alt="\pm i\omega,\omega&gt;0" align="middle" /> 判断。</p>
<p>更一般地，令 z、w 是该模型的 BT 候选状态，二重根条件与零迹条件给出</p>
<p><img src="equations/math-625fe715d9f9.svg" alt="数学公式"></p>
<p>这些是定位候选点的方程。确认 regular BT 还要完成以下两个非退化检验。</p>
</details>
</td>
</tr></tbody>
</table>

### 11.2 二次非线性项是否退化？

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），第二版。</strong> 下方给出对应章节和公式位置，并展开原文的具体数学运算。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=337">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov（1998），§8.4.1，式 (8.37)–(8.39)、(8.43)–(8.48)，pp.316–320。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=337">原文 PDF，第337页</a>。本列用原文的系数记号；它们与右列已经转换后的 <img src="equations/inline-90347946a8f0.svg" alt="a_{20},b_{11}" align="middle" /> 不同。</p>
<h4>1. 把原文二次展开完整写出</h4>
<p>先固定临界参数。Jordan 坐标中的式 (8.37) 为</p>
<p><img src="equations/math-b9fee87a1414.svg" alt="\begin{aligned}\dot y_1&amp;=y_2+\tfrac12a_{20}y_1^2+a_{11}y_1y_2+\tfrac12a_{02}y_2^2+O(\|y\|^3),\\\dot y_2&amp;=\tfrac12b_{20}y_1^2+b_{11}y_1y_2+\tfrac12b_{02}y_2^2+O(\|y\|^3).\end{aligned}" /></p>
<p>例如 <img src="equations/inline-dd395738ec9b.svg" alt="a_{20}=w_0^TD^2f(0)[v_0,v_0]" align="middle" />、<img src="equations/inline-887fea1bfd3a.svg" alt="b_{20}=w_1^TD^2f(0)[v_0,v_0]" align="middle" />、<img src="equations/inline-4f9a03ce6bf9.svg" alt="b_{11}=w_1^TD^2f(0)[v_0,v_1]" align="middle" />。它们来自投影后的实际二阶导数。</p>
<h4>2. 作者选择“第一分量及其导数”作为坐标</h4>
<p>Step 1 设 <img src="equations/inline-80a10d288dd9.svg" alt="u_1=y_1" align="middle" />、<img src="equations/inline-ed1cf2c6bdbf.svg" alt="u_2=\dot y_1" align="middle" />，所以第一条新方程严格为 <img src="equations/inline-e4c28d1fbfaa.svg" alt="\dot u_1=u_2" align="middle" />。这个变换在零点的 Jacobian 为单位阵，故局部可逆。对第二坐标用链式法则：</p>
<p><img src="equations/math-d71a2b43b06d.svg" alt="\dot u_2=\frac{\partial\dot y_1}{\partial y_1}\dot y_1+\frac{\partial\dot y_1}{\partial y_2}\dot y_2." /></p>
<p>保留二次项，第一项贡献 <img src="equations/inline-9a84cc564f3f.svg" alt="a_{20}y_1y_2+a_{11}y_2^2" align="middle" />；第二项贡献 <img src="equations/inline-7efa4e3a7421.svg" alt="\tfrac12b_{20}y_1^2+b_{11}y_1y_2+\tfrac12b_{02}y_2^2" align="middle" />。因 <img src="equations/inline-0658828af2a4.svg" alt="y_1=u_1,y_2=u_2+O(\|u\|^2)" align="middle" />，得到</p>
<p><img src="equations/math-fbbe43291c24.svg" alt="\dot u_2=\tfrac12b_{20}u_1^2+(a_{20}+b_{11})u_1u_2+\tfrac12(b_{02}+2a_{11})u_2^2+O(\|u\|^3)." /></p>
<p>这就是书中式 (8.39)：<img src="equations/inline-323c4cadc9bd.svg" alt="g_{20}=b_{20}" align="middle" />、<img src="equations/inline-8ab74ad0ef60.svg" alt="g_{11}=a_{20}+b_{11}" align="middle" />、<img src="equations/inline-4464ad3d76fa.svg" alt="g_{02}=b_{02}+2a_{11}" align="middle" />。</p>
<h4>3. 真正消去速度平方项</h4>
<p>在参数依赖的平移后，书中将系数记为 <img src="equations/inline-337d24221003.svg" alt="h_{20},h_{11},h_{02}" align="middle" />。Step 3 使用正的局部时间因子 <img src="equations/inline-ca3eba72c5e6.svg" alt="dt=(1+\theta v_1)d\tau" align="middle" />，再取 <img src="equations/inline-ed49eda225c5.svg" alt="\xi_1=v_1,\xi_2=(1+\theta v_1)v_2" align="middle" />。在临界参数，链式法则给二次系数</p>
<p><img src="equations/math-3fb4c0320ff3.svg" alt="\xi&#x27;_1=\xi_2,\qquad\xi&#x27;_2=\tfrac12h_{20}\xi_1^2+h_{11}\xi_1\xi_2+\tfrac12(h_{02}+2\theta)\xi_2^2+O(\|\xi\|^3)." /></p>
<p>选 <img src="equations/inline-bee1dec9b364.svg" alt="\theta=-h_{02}/2" align="middle" />，速度平方项消失，而两个关键系数成为</p>
<p><img src="equations/math-9fee02faf6c4.svg" alt="A_{\rm NF}=\tfrac12b_{20},\qquad B_{\rm NF}=a_{20}+b_{11}." /></p>
<h4>4. 哪两个非零条件真正进入定理？</h4>
<p>书中 (BT.1)、(BT.2) 要求 <img src="equations/inline-76ace0598784.svg" alt="B_{\rm NF}\ne0" align="middle" /> 和 <img src="equations/inline-5ced28943412.svg" alt="A_{\rm NF}\ne0" align="middle" />。进一步作非零可逆缩放后，Theorem 8.4 给</p>
<p><img src="equations/math-169d8779cac3.svg" alt="\eta&#x27;_1=\eta_2,\qquad\eta&#x27;_2=\beta_1+\beta_2\eta_1+\eta_1^2+s\eta_1\eta_2+O(\|\eta\|^3),\qquad s=\operatorname{sign}(A_{\rm NF}B_{\rm NF})." /></p>
<p>右列同样先令速度坐标为原始 <img src="equations/inline-f67ab10ad4e4.svg" alt="F" align="middle" />，再算出实际 <img src="equations/inline-d5cc39ec2a82.svg" alt="a_{20}=3,b_{11}=-13/12" align="middle" />。它们对应本列的最终 <img src="equations/inline-6cdf789832f3.svg" alt="A_{\rm NF},B_{\rm NF}" align="middle" />；不能与本列最开始的未转换 Taylor 系数直接按名字相等。</p>
<p><strong>对原文 BT 正规形补出的外流扇区计算。</strong> 临界参数下，原文 <img src="equations/inline-23d6f9b37783.svg" alt="s=-1" align="middle" /> 的方程是 <img src="equations/inline-b4b39c915f2b.svg" alt="\dot u=v" align="middle" />、<img src="equations/inline-f27a1dac1c2c.svg" alt="\dot v=u^2-uv" align="middle" />。在 <img src="equations/inline-db7dd4e33fa2.svg" alt="u&gt;0" align="middle" /> 的曲线 <img src="equations/inline-ebdac088b440.svg" alt="v=cu^{3/2}" align="middle" /> 上，</p>
<p><img src="equations/math-8fa4a27d4ed8.svg" alt="\frac d{dt}(v-cu^{3/2})=\left(1-\frac32c^2\right)u^2-cu^{5/2}." /></p>
<p>选 <img src="equations/inline-af18562042eb.svg" alt="c_-=1/2,c_+=1" align="middle" />。充分小的 <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" /> 下，向量场在下边界向上、上边界向下。所得外流扇区内 <img src="equations/inline-7ef2d154c1cd.svg" alt="\dot u\ge u^{3/2}/2&gt;0" align="middle" />，因此任意接近原点的初值都能离开一个固定邻域。三次余项在此扇区上仍为更高阶。这给出右列二重根论证在原文正规形上的具体对应；右列在原始时间中重新计算自己模型的扇区系数。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们对原方程做的工作</strong>
<p>我们在局部速度坐标 u=x−z、v=F(x,y) 及原始时间下求二次项，计算 a₂₀=3、b₁₁=−13/12，并在报告对应约定下核对条件。</p>
<strong>2. 我们对原方程做的工作</strong>
<p>本模型得到相关非退化乘积 −13/4≠0；具体系数源于原始 F、G 的 Taylor 展开，保留在右栏完整计算。</p>
<details><summary><strong>具体数学说明：11.2 的完整推导</strong></summary>
<p>记 <img src="equations/inline-2a2a372c27f5.svg" alt="F=g(x;k)-mxy/(\beta+y)" align="middle" />，<img src="equations/inline-8dc7faab6282.svg" alt="G=y(mx/(\beta+y)-d)" align="middle" />。本页 e = 1。由于 <img src="equations/inline-22817e9ef57c.svg" alt="F_y(E_B)=-5/12\ne0" align="middle" />，可以用</p>
<p><img src="equations/math-270af48d595c.svg" alt="数学公式"></p>
<p>作局部坐标。这是位置与速度的坐标变换，时间没有重标度。反解 y：</p>
<p><img src="equations/math-1590100c5494.svg" alt="数学公式"></p>
<p>由链式法则 <img src="equations/inline-ada5ca9d4705.svg" alt="\dot v=F_xF+F_yG" align="middle" /> 得到精确表达式</p>
<p><img src="equations/math-fc3c1b83b80c.svg" alt="数学公式"></p>
<p>在 <img src="equations/inline-c45c9db3914a.svg" alt="x=z=1/5,v=0,k=1,m=17/5" align="middle" /> 求导：</p>
<p><img src="equations/math-fd1d7bcc6f9f.svg" alt="数学公式"></p>
<p>所以在临界参数下，局部场是</p>
<p><img src="equations/math-598a672d4b77.svg" alt="数学公式"></p>
<p>近恒等变换</p>
<p><img src="equations/math-ab3ece1e1434.svg" alt="数学公式"></p>
<p>消去二阶 <img src="equations/inline-759397de5506.svg" alt="V^2" align="middle" /> 项，并保留 <img src="equations/inline-dd31a8fe1855.svg" alt="\dot U=V" align="middle" />，两个关键二次系数仍为 3 和 <code>-13/12</code>。因此 regular BT 所需的 <img src="equations/inline-a1d1b2fc0cdc.svg" alt="a_{20}b_{11}\ne0" align="middle" /> 成立。这里没有把任何原始参数设成 1，也没有把时间或关键系数重新归一化。</p>
<p><strong>为什么临界点本身不稳定？</strong> 在 u &gt; 0 且 v 介于 <img src="equations/inline-b8539308e0ca.svg" alt="u^{3/2}" align="middle" /> 与 <img src="equations/inline-c4a5b556c12f.svg" alt="2u^{3/2}" align="middle" /> 之间，考察边界函数 <img src="equations/inline-ae250271cbc0.svg" alt="v-cu^{3/2}" align="middle" /> 的时间导数。其最低阶为</p>
<p><img src="equations/math-9ff65a001da5.svg" alt="数学公式"></p>
<p>在下边界 c = 1 它为正，在上边界 c = 2 它为负。因此足够靠近原点时，这两条边界夹住一片向外流动的区域；其中 <img src="equations/inline-95051f12ca4a.svg" alt="\dot u=v\ge u^{3/2}&gt;0" align="middle" />，轨迹最终离开固定的小邻域。可以从任意靠近原点的位置进入这片区域，所以该 BT 平衡点不稳定。</p>
</details>
</td>
</tr></tbody>
</table>

### 11.3 k 和 m 是否真正给出两个独立展开方向？

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），第二版。</strong> 下方给出对应章节和公式位置，并展开原文的具体数学运算。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=338">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov（1998），§8.4.1，Steps 2–4，式 (8.40)–(8.47)、Lemma 8.6 和 Theorem 8.4，pp.317–321。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=338">原文 PDF，第338页</a>。本列写出作者怎样把原参数转换成两个真正独立的展开参数。</p>
<h4>1. 保留临界点附近的参数项</h4>
<p>在 <img src="equations/inline-e4c28d1fbfaa.svg" alt="\dot u_1=u_2" align="middle" /> 坐标下，书中的第二式为</p>
<p><img src="equations/math-4f7a564dedf7.svg" alt="\dot u_2=g_{00}(\alpha)+g_{10}(\alpha)u_1+g_{01}(\alpha)u_2+\tfrac12g_{20}u_1^2+g_{11}u_1u_2+\tfrac12g_{02}u_2^2+\cdots." /></p>
<p>在临界点 <img src="equations/inline-6b5472122771.svg" alt="g_{00}=g_{10}=g_{01}=0" align="middle" />。前一节已要求 <img src="equations/inline-0870455dee64.svg" alt="g_{20}(0)g_{11}(0)\ne0" align="middle" />。</p>
<h4>2. 实际求出消去一次速度项的平移</h4>
<p>令 <img src="equations/inline-fe284366f970.svg" alt="u_1=v_1+\delta(\alpha),u_2=v_2" align="middle" />。<img src="equations/inline-8c90cb56cd9a.svg" alt="v_2" align="middle" /> 的系数成为 <img src="equations/inline-05da1620eb95.svg" alt="g_{01}+g_{11}\delta+O(\delta^2)" align="middle" />，所以隐函数定理给</p>
<p><img src="equations/math-ea37b7844c5d.svg" alt="\delta(\alpha)=-\frac{g_{01}(\alpha)}{g_{11}(0)}+O(\|\alpha\|^2)." /></p>
<p>书中式 (8.42) 的常数项、一次位移项随后为</p>
<p><img src="equations/math-837e2fb129b4.svg" alt="h_{00}=g_{00}+O(\|\alpha\|^2),\qquad h_{10}=g_{10}-\frac{g_{20}(0)}{g_{11}(0)}g_{01}+O(\|\alpha\|^2)." /></p>
<p>这说明新展开参数并非随意挑两个原始系数：平移已经把一次速度项混入一次位移项。</p>
<h4>3. 时间因子怎样修改展开参数？——按作者勘误完整求导</h4>
<p>原书第二版第319页式 (8.44)、(8.46) 的这一处系数已由<a href="https://webspace.science.uu.nl/~kouzn101/BOOK_ERR2.pdf#page=17">作者官方勘误，第17页</a>修正。下面保留全部链式项，采用勘误后的结果。</p>
<p>记平移后的第二式为 <img src="equations/inline-5bed11a1efe0.svg" alt="\dot v_2=H(v_1,v_2)" align="middle" />。作原文的时间变化 <img src="equations/inline-ca3eba72c5e6.svg" alt="dt=(1+\theta v_1)d\tau" align="middle" />，并定义 <img src="equations/inline-bc31887b79f1.svg" alt="\xi_1=v_1" align="middle" />、<img src="equations/inline-fbfe381c410b.svg" alt="\xi_2=(1+\theta v_1)v_2" align="middle" />，则</p>
<p><img src="equations/math-c41059a72577.svg" alt="\begin{aligned}\frac{d\xi_2}{d\tau}&amp;=\theta\frac{dv_1}{d\tau}v_2+(1+\theta v_1)\frac{dv_2}{d\tau}\\&amp;=\theta(1+\theta v_1)v_2^2+(1+\theta v_1)^2H(v_1,v_2).\end{aligned}" /></p>
<p>将 <img src="equations/inline-b65cea7ea735.svg" alt="v_2=\xi_2/(1+\theta\xi_1)" align="middle" /> 代回并收集二次以内各项：</p>
<p><img src="equations/math-bde99e242daa.svg" alt="\begin{aligned}\frac{d\xi_2}{d\tau}={}&amp;h_{00}+(h_{10}+2\theta h_{00})\xi_1\\&amp;+\left(\tfrac12h_{20}+2\theta h_{10}+\theta^2h_{00}\right)\xi_1^2\\&amp;+h_{11}\xi_1\xi_2+\left(\tfrac12h_{02}+\theta\right)\xi_2^2+O(\|\xi\|^3).\end{aligned}" /></p>
<p>因此取 <img src="equations/inline-bee1dec9b364.svg" alt="\theta=-h_{02}/2" align="middle" /> 后，勘误版式 (8.46) 为</p>
<p><img src="equations/math-1e6304d55f18.svg" alt="\mu_1=h_{00},\qquad\mu_2=h_{10}-h_{00}h_{02}." /></p>
<p>原书未勘误版本在最后一项前多印了 <img src="equations/inline-d939926f0544.svg" alt="1/2" align="middle" />；上面的平方因子说明为什么正确线性修正必须包含 <img src="equations/inline-5e28ed6f9610.svg" alt="2\theta h_{00}" align="middle" />。相应二次系数是</p>
<p><img src="equations/math-a2fafbb11a6b.svg" alt="A=\tfrac12h_{20}-h_{10}h_{02}+\tfrac14h_{00}h_{02}^2,\qquad B=h_{11}." /></p>
<p>记 <img src="equations/inline-7e5a387586df.svg" alt="D_\alpha g_{jk}" align="middle" /> 为临界点处对两参数求导的行向量，则</p>
<p><img src="equations/math-59f395ace489.svg" alt="\begin{aligned}D_\alpha\mu_1&amp;=D_\alpha g_{00},\\D_\alpha\mu_2&amp;=D_\alpha g_{10}-\frac{g_{20}(0)}{g_{11}(0)}D_\alpha g_{01}-g_{02}(0)D_\alpha g_{00}.\end{aligned}" /></p>
<p>必须检查这两行组成的 <img src="equations/inline-565a97af54e3.svg" alt="2\times2" align="middle" /> 矩阵行列式非零。其后把二次系数归一化只会作非零光滑缩放，不改变局部满秩性质。</p>
<h4>4. 原文还给出哪个独立可核查的等价测试？</h4>
<p>Lemma 8.6 把参数秩条件等价写成四维映射</p>
<p><img src="equations/math-c8b6d22f9f64.svg" alt="\Psi(x_1,x_2,\alpha_1,\alpha_2)=\bigl(f_1,f_2,\operatorname{tr}D_xf,\det D_xf\bigr)" /></p>
<p>在临界点的 Jacobian 可逆。对实际正规形 <img src="equations/inline-f4645090234b.svg" alt="f=(y,\beta_1+\beta_2x+x^2+sxy)" align="middle" />，</p>
<p><img src="equations/math-72f39a802ae2.svg" alt="T=sx,\qquad D=-\beta_2-2x-sy." /></p>
<p>在零点，按 <img src="equations/inline-e0004d516ba7.svg" alt="(x,y,\beta_1,\beta_2)" align="middle" /> 排列，</p>
<p><img src="equations/math-62c79601cd7e.svg" alt="D\Psi=\begin{pmatrix}0&amp;1&amp;0&amp;0\\0&amp;0&amp;1&amp;0\\s&amp;0&amp;0&amp;0\\-2&amp;-s&amp;0&amp;-1\end{pmatrix},\qquad\det D\Psi=-s\ne0." /></p>
<p>最后一个矩阵是对原文等价判据的直接代入例子。右列对自己的原始参数 <img src="equations/inline-e4fd2042199a.svg" alt="(k,m)" align="middle" /> 计算相应展开矩阵，而不是引用正规形的满秩结果替代模型验证。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们对原方程做的工作</strong>
<p>在本模型以 (k,m) 为参数，对局部方程的相应常数与线性项求导，得到展开矩阵，行列式 271/1224≠0。</p>
<strong>2. 我们对原方程做的工作</strong>
<p>我们将这三项都代回同一个原始模型，所以 (k,m)=(1,3.4) 在报告条件下为 Regular BT，而不仅是两条曲线视觉相接。</p>
<details><summary><strong>具体数学说明：11.3 的完整推导</strong></summary>
<p>沿用精确 H，在固定基准位置 z = 1/5 定义</p>
<p><img src="equations/math-c9da021064fe.svg" alt="数学公式"></p>
<p>先消去二次 <img src="equations/inline-759397de5506.svg" alt="V^2" align="middle" /> 项，再平移 U 消去一次位移项后，局部展开参数的一阶部分为</p>
<p><img src="equations/math-89cf9d4e3601.svg" alt="数学公式"></p>
<p>这里的 μ 是原始参数位移的局部组合，不是无量纲化变量。由于只计算一阶参数导数，式中的 <img src="equations/inline-eafeb95bc184.svg" alt="a_{20},b_{11},c_{02}" align="middle" /> 取临界值即可。在 (k,m) = (1,17/5) 处得到</p>
<p><img src="equations/math-503f6d76e4c8.svg" alt="数学公式"></p>
<p>所以这两个实际参数能够独立调节局部展开。作为原始坐标下的另一个代数交叉检查，直接计算</p>
<p><img src="equations/math-9711c20f527c.svg" alt="数学公式"></p>
<p>后一个等式支持临界方程的正则性，但不能替代上一节的二次系数检验。完整逻辑是：<strong>非零幂零线性部分 → 两个关键二次系数非零 → 二参数展开满秩。</strong> 这些条件共同允许使用 regular BT 定理。</p>
<p>该定理描述 BT 附近 fold、Hopf 和鞍同宿曲线在闭包中的汇合。当前图绘出前两条；它没有计算远离 BT 的某个具体同宿连接，也没有给出所有全局周期轨道。</p>
<p><a href="verify_bt.py">verify_bt.py</a> 从原始 F、G 自动构造 H，并用 SymPy 的精确有理数检查上述二次系数、展开矩阵和两个行列式。</p>
</details>
</td>
</tr></tbody>
</table>

### 11.4 为什么图上的两条曲线相切，又为何先 fold、再 Hopf？

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），第二版。</strong> 下方给出对应章节和公式位置，并展开原文的具体数学运算。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=342">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov（1998），§8.4.2，式 (8.50)–(8.54)、Figure 8.8，pp.321–324。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=342">原文 PDF，第342页</a>。这是作者实际求出的 fold、Hopf 与同宿边界。</p>
<h4>1. 从原文正规形重新求平衡点</h4>
<p>取书中 <img src="equations/inline-23d6f9b37783.svg" alt="s=-1" align="middle" /> 的截断系统：</p>
<p><img src="equations/math-2a64102517bf.svg" alt="\dot u=v,\qquad\dot v=\beta_1+\beta_2u+u^2-uv." /></p>
<p>平衡点必须有 <img src="equations/inline-6b8a9dc1308e.svg" alt="v=0" align="middle" />，并满足 <img src="equations/inline-9c45b9219c50.svg" alt="u^2+\beta_2u+\beta_1=0" align="middle" />。令 <img src="equations/inline-66a01838ff76.svg" alt="\Delta_b=\beta_2^2-4\beta_1" align="middle" />，则</p>
<p><img src="equations/math-54f512618c10.svg" alt="u_\pm=\frac{-\beta_2\pm\sqrt{\Delta_b}}2." /></p>
<p><img src="equations/inline-6a6469af109b.svg" alt="\Delta_b=0" align="middle" /> 对应折叠曲线 <img src="equations/inline-451e01d8ffc1.svg" alt="T:\beta_1=\beta_2^2/4" align="middle" />。临界原点两参数都为零时是双零点。</p>
<h4>2. 实际计算两条根分支的谱</h4>
<p><img src="equations/math-d4f707b2a78c.svg" alt="J(u,0)=\begin{pmatrix}0&amp;1\\\beta_2+2u&amp;-u\end{pmatrix},\qquad T_J=-u,\quad D_J=-(\beta_2+2u)." /></p>
<p>因此 <img src="equations/inline-c439c2fb9105.svg" alt="D_J(u_-) =+\sqrt{\Delta_b}" align="middle" />，<img src="equations/inline-c3df50fc7b79.svg" alt="D_J(u_+)=-\sqrt{\Delta_b}" align="middle" />。右侧根始终为鞍点；左侧根可能吸引或排斥，需要继续看迹。</p>
<h4>3. 从零迹条件筛选真正 Hopf 曲线</h4>
<p><img src="equations/inline-eae6172e3156.svg" alt="T_J=0" align="middle" /> 要求 <img src="equations/inline-953a947a0a53.svg" alt="u=0" align="middle" />，代入平衡式得 <img src="equations/inline-40d5b78df226.svg" alt="\beta_1=0" align="middle" />。此时 <img src="equations/inline-408e0291f0a9.svg" alt="D_J=-\beta_2" align="middle" />，所以只有</p>
<p><img src="equations/math-9a552c574304.svg" alt="H:\beta_1=0,\qquad\beta_2&lt;0" /></p>
<p>属于纯虚谱。<img src="equations/inline-86274042b9b6.svg" alt="\beta_2&gt;0" align="middle" /> 的另一半零迹轴是鞍点，不是 Hopf。对固定负 <img src="equations/inline-05f6c598f663.svg" alt="\beta_2" align="middle" />，隐式求导给</p>
<p><img src="equations/math-c7caf2d69848.svg" alt="\frac{du_-}{d\beta_1}=-\frac1{\beta_2+2u_-},\qquad\left.\frac{dT_J}{d\beta_1}\right|_H=\frac1{\beta_2}&lt;0." /></p>
<p>因此减小 <img src="equations/inline-1bac3c7ce6eb.svg" alt="\beta_1" align="middle" /> 穿过零时，非鞍点从负迹变为正迹。书中计算的 <img src="equations/inline-7b715d040490.svg" alt="\ell_1&lt;0" align="middle" /> 给出 <img src="equations/inline-c4f7932332b9.svg" alt="\beta_1&lt;0" align="middle" /> 一侧的稳定小周期。</p>
<h4>4. 为什么两条曲线相切？怎样读“先 fold、再 Hopf”？</h4>
<p>以 <img src="equations/inline-05f6c598f663.svg" alt="\beta_2" align="middle" /> 为局部横坐标，fold 是 <img src="equations/inline-2d8100e23b02.svg" alt="\beta_1=\beta_2^2/4" align="middle" />，Hopf 是 <img src="equations/inline-40d5b78df226.svg" alt="\beta_1=0" align="middle" />，两者在零处的一阶导数都为零。它们的间距是二阶小量。</p>
<p>固定一个小的 <img src="equations/inline-c5eb4fcccfc9.svg" alt="\beta_2&lt;0" align="middle" />，从 <img src="equations/inline-1915b6985d40.svg" alt="\beta_1&gt;\beta_2^2/4" align="middle" /> 向下扫描：先无平衡点；经过 fold 后出现左侧吸引点和右侧鞍点；再经过 <img src="equations/inline-40d5b78df226.svg" alt="\beta_1=0" align="middle" />，左侧点失稳并产生稳定小周期。这就是原文 Figure 8.8 中的一条具体参数截面。</p>
<h4>5. 同宿曲线的结论来自哪里？</h4>
<p>Lemma 8.7 另外证明</p>
<p><img src="equations/math-335b924bd973.svg" alt="P:\beta_1=-\frac6{25}\beta_2^2+o(\beta_2^2),\qquad\beta_2&lt;0." /></p>
<p>书中将其证明放在§8.8，使用缩放后的 Hamilton 系统及分裂积分。它不是仅由 <img src="equations/inline-eae6172e3156.svg" alt="T_J=0" align="middle" /> 推出的。右列展示的 fold/Hopf 曲线需在本模型参数中重新计算；本页图没有据这个渐近式直接画出未经本模型计算的远处同宿轨道。</p>
<p><strong>对原文 Hopf 分支补出的系数验算。</strong> 第3步使用的负 Lyapunov 符号也可以直接算出。令 <img src="equations/inline-6e9569854a11.svg" alt="\beta_2=-b" align="middle" />、<img src="equations/inline-2748bdd25691.svg" alt="b&gt;0" align="middle" />、<img src="equations/inline-40d5b78df226.svg" alt="\beta_1=0" align="middle" />，在 <img src="equations/inline-d886f14fbbe8.svg" alt="(u,v)=(0,0)" align="middle" /> 展开，则</p>
<p><img src="equations/math-de79576719b5.svg" alt="A=\begin{pmatrix}0&amp;1\\-b&amp;0\end{pmatrix},\qquad\omega=\sqrt b,\qquad q=(1,i\omega)^T,\qquad p=(1/2,i/(2\omega))^T." /></p>
<p>这里 <img src="equations/inline-b860e60b9734.svg" alt="\bar p^Tq=1" align="middle" />、<img src="equations/inline-191ba0621d8c.svg" alt="C=0" align="middle" />，且 <img src="equations/inline-3b0de0bdfec0.svg" alt="B(z,w)=(0,2z_1w_1-z_1w_2-z_2w_1)^T" align="middle" />。二次修正为</p>
<p><img src="equations/math-5eee22c73569.svg" alt="h_{11}=(2/b,0)^T,\qquad h_{20}=\left(-\frac2{3b}+\frac{2i}{3\omega},-\frac43-\frac{4i}{3\omega}\right)^T." /></p>
<p>代入张量组合得到</p>
<p><img src="equations/math-d1a3e1bf9791.svg" alt="2B(q,h_{11})+B(\bar q,h_{20})=\begin{pmatrix}0\\\frac23+\frac{20}{3b}-\frac{2i}{\omega}\end{pmatrix},\qquad\operatorname{Re}G_{21}=-\frac1b." /></p>
<p>因此，在所声明的 <img src="equations/inline-dc9cc7d952ba.svg" alt="q_1=1" align="middle" /> 约定下，<img src="equations/inline-b5473a1259a7.svg" alt="c_B=-1/(2b)" align="middle" />、<img src="equations/inline-39f197a283a3.svg" alt="\ell_1=-1/(2b^{3/2})&lt;0" align="middle" />。这实际证明原文正规形的符号，没有把该数值移用于右列原始捕食模型。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们对原方程做的工作</strong>
<p>对本模型的 P、T 联立求得两条临界曲线，BT 处两者均有 dm/dk=3/5；在 BT 本身 D=0，不属于普通 Hopf 点。</p>
<strong>2. 我们对原方程做的工作</strong>
<p>固定 k=0.98 增大 m，先经过 Fold 产生低密度 Sink 与 Saddle，再经过 Hopf 使新 Sink 失稳。</p>
<details><summary><strong>具体数学说明：11.4 的完整推导</strong></summary>
<p>在 BT 点，平衡多项式的偏导数是</p>
<p><img src="equations/math-9307058a1502.svg" alt="数学公式"></p>
<p>不论沿 fold 还是零迹曲线，都满足 <img src="equations/inline-1345de2b193d.svg" alt="P(X(k),k,m(k))=0" align="middle" />。对 k 求导后，在临界点有</p>
<p><img src="equations/math-6e78e6f379b9.svg" alt="数学公式"></p>
<p>因此两条曲线在参数平面具有同一条切线。继续分别微分它们的第二条约束，得到</p>
<p><img src="equations/math-af11d7155a59.svg" alt="数学公式"></p>
<p>沿零迹曲线再求行列式的总导数：</p>
<p><img src="equations/math-9c0ce887085f.svg" alt="数学公式"></p>
<p>所以在 BT 附近的 k &lt; 1 一侧，零迹曲线有 D &gt; 0，可对应 Hopf；向 k &gt; 1 延伸的零迹曲线具有 D &lt; 0，不能称为 Hopf。图中只把符合正行列式条件的一侧画成 Hopf 曲线。</p>
<p>固定 k = 0.98 后，使用原始参数求根得到</p>
<p><img src="equations/math-4ef35dbc079c.svg" alt="数学公式"></p>
<p>在 fold 附近 <img src="equations/inline-1e3002ccfc6b.svg" alt="P_m=X&gt;0,P_{XX}&lt;0" align="middle" />，因此新的一对根出现在 m 较大的一侧。较小根有 <img src="equations/inline-aefb424c702c.svg" alt="P_X&gt;0" align="middle" />，较大根有 <img src="equations/inline-5c75530876fe.svg" alt="P_X&lt;0" align="middle" />，后者是鞍点。前者在初生时迹为负，随后经过 Hopf 变为正迹。</p>
<p>对这个有限距离截面的 Hopf 点独立计算，得到</p>
<p><img src="equations/math-2a79134096aa.svg" alt="数学公式"></p>
<p><img src="equations/math-7b40930130e8.svg" alt="数学公式"></p>
<p>这三个数采用与 P9 相同的“原始时间、<img src="equations/inline-dc9cc7d952ba.svg" alt="q_1=1" align="middle" />”约定，但对本参数族重新求导和计算。其符号独立确认该切片的穿越非退化，并在 Hopf 阈值略大的一侧产生吸引小周期轨道。<a href="verify_bt_slice.py">verify_bt_slice.py</a> 给出计算设置；这些小数是数值交叉检查，BT 点本身的正则性由前面的精确计算建立。</p>
<p>图中 A、B、C 的各根都重新计算了迹和行列式；详见 <a href="figures/bt-samples.json">样本数据</a>。这说明两次穿越分别改变“平衡点数”和“已有平衡点的稳定性”。</p>
</details>
</td>
</tr></tbody>
</table>

### 11.5 为什么高密度吸引点不受这两次碰撞影响？

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），第二版。</strong> 下方给出对应章节和公式位置，并展开原文的具体数学运算。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=343">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov（1998），§8.4.2，pp.322–323，式 (8.50)–(8.53)。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=343">原文 PDF，第343页</a>。书中明确分析了“一个平衡点发生 Hopf，而另一个平衡点仍保持双曲”的情况。原文留下的是鞍点；我们右列留下的是高密度吸引点，不能混淆两者类型。</p>
<h4>1. 在同一参数值明确写出两个不同平衡点</h4>
<p>对原文系统</p>
<p><img src="equations/math-34ac2da6cebd.svg" alt="\dot u=v,\qquad\dot v=\beta_1+\beta_2u+u^2-uv," /></p>
<p>固定 <img src="equations/inline-6e9569854a11.svg" alt="\beta_2=-b" align="middle" />，<img src="equations/inline-2748bdd25691.svg" alt="b&gt;0" align="middle" />。在 Hopf 参数 <img src="equations/inline-40d5b78df226.svg" alt="\beta_1=0" align="middle" />，平衡多项式为</p>
<p><img src="equations/math-f51ebbb6a082.svg" alt="u(u-b)=0." /></p>
<p>所以两个点分别是 <img src="equations/inline-550d5afcae17.svg" alt="E_1=(0,0)" align="middle" /> 和 <img src="equations/inline-2fa7d68b5982.svg" alt="E_2=(b,0)" align="middle" />，其距离为正。<img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" /> 处 <img src="equations/inline-26fe96a7cf81.svg" alt="T=0,D=b&gt;0" align="middle" />，是需要进一步进行 Hopf 检验的点。</p>
<h4>2. 对另一个点独立计算，不沿用前一个点的谱</h4>
<p>在 <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" />，</p>
<p><img src="equations/math-015282ddea1b.svg" alt="J(E_2)=\begin{pmatrix}0&amp;1\\b&amp;-b\end{pmatrix},\qquad T=-b,\quad D=-b&lt;0." /></p>
<p>它的特征值为</p>
<p><img src="equations/math-15b89089d5d1.svg" alt="\lambda_\pm=\frac{-b\pm\sqrt{b^2+4b}}2." /></p>
<p>因为 <img src="equations/inline-2a516497ffba.svg" alt="\sqrt{b^2+4b}&gt;b" align="middle" />，一个为正、一个为负，且都非零。故它是双曲鞍点，完全没有出现 <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" /> 的纯虚谱。</p>
<h4>3. 实际延续这条非临界分支</h4>
<p>对固定 <img src="equations/inline-6e9569854a11.svg" alt="\beta_2=-b" align="middle" />，较大根为</p>
<p><img src="equations/math-150ab184eb5e.svg" alt="u_+(\beta_1)=\frac{b+\sqrt{b^2-4\beta_1}}2." /></p>
<p>在 <img src="equations/inline-5a5b387d6eaf.svg" alt="|\beta_1|&lt;b^2/8" align="middle" />，根号始终为正，且</p>
<p><img src="equations/math-f818fde09871.svg" alt="D(E_2(\beta_1))=-\sqrt{b^2-4\beta_1}&lt;0." /></p>
<p>因此该分支在 <img src="equations/inline-40d5b78df226.svg" alt="\beta_1=0" align="middle" /> 两侧都光滑存在，并始终是鞍点。隐函数定理也给同一结论：平衡式对 <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" /> 的导数在 <img src="equations/inline-8af468f8f4de.svg" alt="(u,\beta_1)=(b,0)" align="middle" /> 为 <img src="equations/inline-a82639b9fe98.svg" alt="2b-b=b\ne0" align="middle" />。</p>
<h4>4. 为什么这能与右列对应？</h4>
<p>原文这段计算的逻辑是：先把另一个平衡点找出来，再在它自己的坐标上验证谱远离临界，最后证明分支可延续。右列对我们的高密度点执行同样三步，得到的是严格负迹、严格正行列式与非零 <img src="equations/inline-c22beacde70b.svg" alt="P_X" align="middle" />，所以延续的是 sink。</p>
<p>两列保留不同的具体稳定性类型，但共同说明局部分岔只改变参与该事件的分支。我们的高密度支能否穿过图中实际 A、B、C 参数位置，仍由右列的逐点计算核对。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们对原方程做的工作</strong>
<p>在 BT 参数处我们单独检查 X=1/2 的高密度共存点，T&lt;0、D&gt;0，因而局部为 Sink。</p>
<strong>2. 我们对原方程做的工作</strong>
<p>因为高密度根与 BT 重根分离并保持双曲，k=0.98 邻域中这条 Sink 分支跨越上述两事件仍然存在。</p>
<details><summary><strong>具体数学说明：11.5 的完整推导</strong></summary>
<p>在 BT 参数下，另一个平衡点是</p>
<p><img src="equations/math-5bd6d834abbf.svg" alt="数学公式"></p>
<p>原始 Jacobian 给出</p>
<p><img src="equations/math-6d89077513cc.svg" alt="数学公式"></p>
<p>所以它是双曲吸引焦点。又因为</p>
<p><img src="equations/math-6a41c09e70ee.svg" alt="数学公式"></p>
<p>隐函数定理保证这条高密度平衡分支随参数光滑延续。严格负迹与正行列式在足够小邻域内保持；A、B、C 三个实际样本也分别核验了这些符号。</p>
<p>因此，低密度附近发生 fold 和 Hopf，并不意味着整个模型只剩振荡，或高密度平衡也失稳。不同吸引状态可以同时存在，初始条件的作用由 P13–P14 的吸引域分析继续说明。</p>
<p><strong>报告对应与复算：</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">报告 PDF</a> 的 Theorem 3.3(vi)、Theorem 3.4(iv)，<a href="../references/report-v9/Report_Group2_v9.tex">TeX 原稿</a> 中 <code>bt:candidate</code>、<code>bt:rank</code>、<code>bt:exact-rank</code>。精确推导见 <a href="verify_bt.py">verify_bt.py</a>，有限切片检验见 <a href="verify_bt_slice.py">verify_bt_slice.py</a>，双语曲线与样本由 <a href="figures/bt-curves.py">bt-curves.py</a> 生成。</p>
</details>
</td>
</tr></tbody>
</table>

