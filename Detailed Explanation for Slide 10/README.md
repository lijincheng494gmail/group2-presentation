[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 09](../Detailed%20Explanation%20for%20Slide%2009/README.md) · [下一页：Slide 11](../Detailed%20Explanation%20for%20Slide%2011/README.md)

# Slide 10 — 两条折叠曲线怎样汇合成尖点

> Two Fold Curves Meet at a Cusp

## 01 — Mathematical Questions（数学问题）

- P6 中改变一个参数会经过两个折点；同时改变两个参数时，这些折点怎样排列？
- 为什么尖点区域里面有三个共存平衡点，外面只有一个？
- 尖点处的三重根只是代数现象，还是能判断种群是否向它靠近？

**先辨认图的空间。** 左图横轴 m 和纵轴 β 都是模型参数；一个点表示一套模型。曲线表示“这套参数下有两个平衡点正在碰撞”。它们汇合的 cusp（尖点）表示三个平衡点同时碰到一起。平衡点本身的种群坐标另写为 (X,Y)。

## 02 — Main Results（核心结果）

本页固定 $`(r,k,\alpha,e,d)=(1,1,10,1,2)`$，让原始参数 m、β 独立变化。尖点的位置及其种群状态是

![数学公式](equations/math-763dbc6e710c.svg)

本页下标 c 表示 cusp，与 P4 的入侵阈值符号属于不同情境。

![原始参数平面中的尖点与固定捕食强度截面](figures/cusp-curves-zh.svg)

| 尖点附近的参数位置 | 不同共存平衡点的数量 |
| --- | --- |
| 两条曲线夹成的区域内部 | 3 个简单平衡点 |
| 区域外部 | 1 个简单平衡点 |
| 曲线上，尚未到尖点 | 2 个不同平衡点：一个二重根和一个简单根 |
| 尖点本身 | 1 个位置，重数为 3 |

**读图：** 左图绿色区域有三个平衡点。右图沿左图的竖虚线固定 m = 3.4，只改变 β；一条竖线与平衡分支的交点数给出该参数下的平衡点数。曲线颜色用来区分碰撞分支，不单独表示稳定性。

尖点处满足 $`P=P_X=P_{XX}=0`$。进一步计算得到一个负的横向特征值与一个向内的中心三次项，所以**这个三重平衡点局部渐近稳定**。这并不声称所有正初始状态都趋向它。

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

左列展开所引原文的方程、变换、代入和条件检验；右列保留我们原模型对应的完整计算。两侧均可独立展开，来源、符号和中间步骤分别写清。

### 10.1 从平衡多项式定位三重根

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），第二版。</strong> 下方给出对应章节和公式位置，并展开原文的具体数学运算。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=322">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov（1998），§8.2.1，式 (8.11)、Lemma 8.1，pp.301–303。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=322">原文 PDF，第322页</a>。书中从一个实际写出的标量两参数方程开始，而不是把“有三重根”直接当作全部分岔结论。</p>
<h4>1. 写出原文的待分析方程和临界等式</h4>
<p><img src="equations/math-1c56cb16a420.svg" alt="\dot x=f(x,\alpha),\qquad x\in\mathbb R,\quad\alpha=(\alpha_1,\alpha_2)\in\mathbb R^2." /></p>
<p>临界点移到 <img src="equations/inline-542a5efddf6d.svg" alt="(x,\alpha)=(0,0)" align="middle" /> 后，三个条件为</p>
<p><img src="equations/math-c0aed451dc72.svg" alt="f(0,0)=0,\qquad f_x(0,0)=0,\qquad f_{xx}(0,0)=0." /></p>
<p>第一条保证它是平衡点；第二条使线性系数为零；第三条使普通 fold 中决定流向的二次项也为零。Taylor 展开成为</p>
<p><img src="equations/math-217baadabeac.svg" alt="f(x,\alpha)=f_0(\alpha)+f_1(\alpha)x+f_2(\alpha)x^2+f_3(\alpha)x^3+O(x^4)," /></p>
<p>其中 <img src="equations/inline-43dc4850a783.svg" alt="f_j(\alpha)=\partial_x^jf(0,\alpha)/j!" align="middle" />。于是 <img src="equations/inline-98a9e0edb5fa.svg" alt="f_0(0)=f_1(0)=f_2(0)=0" align="middle" />。</p>
<h4>2. 检查留下来的三次项</h4>
<p>原文的条件 (C.1) 是</p>
<p><img src="equations/math-674a04fd8631.svg" alt="f_3(0)=\frac16f_{xxx}(0,0)\ne0." /></p>
<p>这保证首个非零状态项确实为三次。若它也为零，就不能使用这里的 cusp 定理。右列以 <img src="equations/inline-ef27688f691c.svg" alt="P_{XXX}" align="middle" /> 检查根的三重性，还要通过实际动力学核对横向方向和中心三次系数。</p>
<h4>3. 原文怎样验证两参数确实独立？</h4>
<p>条件 (C.2) 为</p>
<p><img src="equations/math-3afd56f5d106.svg" alt="\det\begin{pmatrix}f_{\alpha_1}&amp;f_{\alpha_2}\\f_{x\alpha_1}&amp;f_{x\alpha_2}\end{pmatrix}_{(0,0)}\ne0." /></p>
<p>第一行衡量参数怎样改变常数项，第二行衡量怎样改变一次项。这两行独立，才能分别控制“平衡条件偏离零”和“线性系数偏离零”。</p>
<p>书中 p.303 的 Remark2 将全部检验合为</p>
<p><img src="equations/math-27d2a946ae48.svg" alt="\Phi(x,\alpha)=(f,f_x,f_{xx})." /></p>
<p>在临界点，对 <img src="equations/inline-d5c539a03124.svg" alt="(x,\alpha_1,\alpha_2)" align="middle" /> 求 Jacobian：</p>
<p><img src="equations/math-95b38ba858bc.svg" alt="D\Phi=\begin{pmatrix}0&amp;f_{\alpha_1}&amp;f_{\alpha_2}\\0&amp;f_{x\alpha_1}&amp;f_{x\alpha_2}\\f_{xxx}&amp;f_{xx\alpha_1}&amp;f_{xx\alpha_2}\end{pmatrix}." /></p>
<p>沿第一列展开得到</p>
<p><img src="equations/math-1ef45b104821.svg" alt="\det D\Phi=f_{xxx}\,(f_{\alpha_1}f_{x\alpha_2}-f_{\alpha_2}f_{x\alpha_1})." /></p>
<p>所以 (C.1) 与 (C.2) 共同保证临界三方程在三个未知量中正则。该行列式展开是对原文 Remark2 的补充计算；下一小节再实际消去二次项。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们对原方程做的工作</strong>
<p>联立本模型 P、P_X、P_XX，精确得到 X=0.30、(m,β)=(3.7,0.135)；代入 Y=emX/d−β 得 Y=0.42，位于正象限。</p>
<strong>2. 我们对原方程做的工作</strong>
<p>对本模型 P_XXX=6rα/k&gt;0；横向谱由重根处的 T 表示，在 10.4 的中心流形计算中具体核对。</p>
<details><summary><strong>具体数学说明：10.1 的完整推导</strong></summary>
<p>共存条件先给出</p>
<p><img src="equations/math-7348daf136ef.svg" alt="数学公式"></p>
<p>三重根意味着三条等式在同一个位置成立：</p>
<p><img src="equations/math-2b22fd291675.svg" alt="数学公式"></p>
<p>从最后一条开始逐步代入：</p>
<p><img src="equations/math-4b3860e1437d.svg" alt="数学公式"></p>
<p><img src="equations/math-388af34ece72.svg" alt="数学公式"></p>
<p>这不是不可行的代数根。此时</p>
<p><img src="equations/math-f309cc70c630.svg" alt="数学公式"></p>
<p>而且</p>
<p><img src="equations/math-cfe7fea08920.svg" alt="数学公式"></p>
<p>因此它恰好是三重根，不是更高阶退化。下面还要核对：两个参数是否真正提供两个独立变化方向，以及二维动力学是否具有一维中心方向。</p>
</details>
</td>
</tr></tbody>
</table>

### 10.2 两个参数怎样展开这个三重根？

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），第二版。</strong> 下方给出对应章节和公式位置，并展开原文的具体数学运算。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=322">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov（1998），§8.2.1，式 (8.12)–(8.14)，pp.301–303。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=322">原文 PDF，第322页</a>。这里按原文顺序实际完成“平移 → 参数变换 → 三次正规形”。</p>
<h4>1. 展开参数依赖的平移</h4>
<p>沿用 <img src="equations/inline-34c47658b0b0.svg" alt="f=f_0+f_1x+f_2x^2+f_3x^3+O(x^4)" align="middle" />。令 <img src="equations/inline-ac8d870d7717.svg" alt="\xi=x+\delta(\alpha)" align="middle" />，即 <img src="equations/inline-360968d327cd.svg" alt="x=\xi-\delta" align="middle" />。前三次多项式逐项展开：</p>
<p><img src="equations/math-e3bf83856841.svg" alt="\begin{aligned}f_0+f_1(\xi-\delta)+f_2(\xi-\delta)^2+f_3(\xi-\delta)^3={}&amp;(f_0-f_1\delta+f_2\delta^2-f_3\delta^3)\\&amp;+(f_1-2f_2\delta+3f_3\delta^2)\xi\\&amp;+(f_2-3f_3\delta)\xi^2+f_3\xi^3.\end{aligned}" /></p>
<p>高阶项还给这些系数增加光滑的小修正。原文将二次系数记作</p>
<p><img src="equations/math-ce4e2093ebd3.svg" alt="\mathcal Q(\alpha,\delta)=f_2(\alpha)-3f_3(\alpha)\delta+\delta^2\psi(\alpha,\delta)." /></p>
<h4>2. 用隐函数定理真正消掉二次项</h4>
<p>在临界点，<img src="equations/inline-2b8d9037be70.svg" alt="\mathcal Q(0,0)=0" align="middle" />，且</p>
<p><img src="equations/math-f8990da23d8f.svg" alt="\mathcal Q_\delta(0,0)=-3f_3(0)\ne0." /></p>
<p>所以存在唯一局部光滑 <img src="equations/inline-cc1e77e2c792.svg" alt="\delta(\alpha)" align="middle" /> 使 <img src="equations/inline-08f94a73914b.svg" alt="\mathcal Q=0" align="middle" />。最低阶有 <img src="equations/inline-d349bded9172.svg" alt="\delta\approx f_2/(3f_3)" align="middle" />；原文使用完整隐函数而不只保留这个近似。</p>
<h4>3. 把剩余常数项、一次项定义为新参数</h4>
<p>式 (8.13) 取 <img src="equations/inline-ac6cb0666585.svg" alt="\mu_1" align="middle" /> 为常数项、<img src="equations/inline-a202073a149b.svg" alt="\mu_2" align="middle" /> 为 <img src="equations/inline-70c52efae897.svg" alt="\xi" align="middle" /> 系数，因此</p>
<p><img src="equations/math-321163311b1a.svg" alt="\dot\xi=\mu_1(\alpha)+\mu_2(\alpha)\xi+c(\alpha)\xi^3+O(\xi^4)." /></p>
<p>因临界点处 <img src="equations/inline-02d354e1de02.svg" alt="f_0=f_1=f_2=\delta=0" align="middle" />，对参数求一阶导时所有含两个小量的项都消失：</p>
<p><img src="equations/math-946bcf6c905c.svg" alt="D_\alpha(\mu_1,\mu_2)(0)=\begin{pmatrix}f_{\alpha_1}&amp;f_{\alpha_2}\\f_{x\alpha_1}&amp;f_{x\alpha_2}\end{pmatrix}_{(0,0)}." /></p>
<p>条件 (C.2) 使这一矩阵可逆，故 <img src="equations/inline-9a86f1408601.svg" alt="(\mu_1,\mu_2)" align="middle" /> 是有效的局部参数坐标。</p>
<h4>4. 三次项如何化为正负一？</h4>
<p>按照<a href="https://webspace.science.uu.nl/~kouzn101/BOOK_ERR2.pdf#page=16">作者官方勘误，第16页</a>对原书第302页的更正，取 <img src="equations/inline-99a5c870f97f.svg" alt="\eta=\sqrt{|c|}\,\xi" align="middle" />，参数固定时 <img src="equations/inline-2e7d2c03a950.svg" alt="c" align="middle" /> 为常数。乘以 <img src="equations/inline-290337e0cb82.svg" alt="\sqrt{|c|}" align="middle" /> 后有</p>
<p><img src="equations/math-240ad335b5ed.svg" alt="\dot\eta=\sqrt{|c|}\mu_1+\mu_2\eta+\frac{c}{|c|}\eta^3+O(\eta^4)." /></p>
<p>令 <img src="equations/inline-09268eaccd24.svg" alt="\beta_1=\sqrt{|c|}\mu_1" align="middle" />、<img src="equations/inline-4a7141637db8.svg" alt="\beta_2=\mu_2" align="middle" />、<img src="equations/inline-ac39f6d88be0.svg" alt="s=\operatorname{sign}c(0)" align="middle" />，便得到书中式 (8.14) 的形式</p>
<p><img src="equations/math-885a8f6bacd2.svg" alt="\dot\eta=\beta_1+\beta_2\eta+s\eta^3+O(\eta^4)." /></p>
<p>本列的坐标计算解释文献定理；右列仍直接使用原模型平移后的精确三次平衡式和原始参数，并计算实际参数映射的行列式。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们对原方程做的工作</strong>
<p>令 b=β−0.135、v=m−3.7，原平衡多项式恰化为 10u³+vu+(3v/10−2b)=0；这是代数平移而非原微分方程无量纲化。</p>
<strong>2. 我们对原方程做的工作</strong>
<p>本模型系数映射行列式为 −2≠0，故 (m,β) 真正提供了两个独立的 Cusp 展开方向。</p>
<details><summary><strong>具体数学说明：10.2 的完整推导</strong></summary>
<p>取局部位移</p>
<p><img src="equations/math-7c6e1e55d788.svg" alt="数学公式"></p>
<p>这只是记录“离临界值多远”，没有对原始状态、参数或时间做无量纲化。直接展开得到精确恒等式</p>
<p><img src="equations/math-0bea5e5a9865.svg" alt="数学公式"></p>
<p>令一次项系数为 <img src="equations/inline-7b96488e4992.svg" alt="a_1=v" align="middle" />，常数项系数为 <img src="equations/inline-cef55b20c8a0.svg" alt="a_0=3v/10-2b" align="middle" />。它们对原始参数位移的导数是</p>
<p><img src="equations/math-650ce19fba8a.svg" alt="数学公式"></p>
<p>因此改变 m、β 确实能够独立改变这两个系数。它们不是两个看似不同、实际上只沿同一方向变化的控制量。</p>
<p>三次式 <img src="equations/inline-31d21d06904d.svg" alt="10u^3+vu+a_0" align="middle" /> 的判别式为</p>
<p><img src="equations/math-94373ca3c810.svg" alt="数学公式"></p>
<p>于是 <img src="equations/inline-6a1b31e8fd2e.svg" alt="\Delta&gt;0" align="middle" /> 给出三个不同实根，<img src="equations/inline-21c7b4df690c.svg" alt="\Delta&lt;0" align="middle" /> 给出一个实根。在临界参数附近，这些根都接近 <img src="equations/inline-7ce39aae27ac.svg" alt="X_c=3/10" align="middle" />；由于临界点严格满足 <img src="equations/inline-269cf8c46ece.svg" alt="s&lt;X&lt;k,Y&gt;0" align="middle" />，足够小邻域中的实根也都保持可行。因此这里的实根数量就是共存平衡点数量。</p>
<p>边界上 <img src="equations/inline-ecbffc87b953.svg" alt="\Delta=0" align="middle" />。除原点外是一个二重根加一个简单根；<img src="equations/inline-f234d0ee2b52.svg" alt="v=a_0=0" align="middle" /> 处三者合并为三重根。几何上的尖区域由</p>
<p><img src="equations/math-02de7241895d.svg" alt="数学公式"></p>
<p>描述，因此它只能出现在 <img src="equations/inline-330c90ea281c.svg" alt="v&lt;0" align="middle" />，即 <img src="equations/inline-27ab86454cdc.svg" alt="m&lt;3.7" align="middle" /> 一侧。上面的参数坐标换算会倾斜这个区域，形成左图所见的尖点。</p>
</details>
</td>
</tr></tbody>
</table>

### 10.3 两条折叠曲线及一条可复算的截面

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），第二版。</strong> 下方给出对应章节和公式位置，并展开原文的具体数学运算。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=324">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov（1998），§8.2.2，式 (8.15)、Figures 8.3–8.5，pp.303–305。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=324">原文 PDF，第324页</a>。原文在这里实际分析负三次项的 cusp 正规形。</p>
<h4>1. 联立平衡条件与重根条件</h4>
<p><img src="equations/math-fc1733703e3f.svg" alt="\dot\eta=q(\eta)=\beta_1+\beta_2\eta-\eta^3." /></p>
<p>重根 <img src="equations/inline-78fc35b950fd.svg" alt="\eta=z" align="middle" /> 要求 <img src="equations/inline-2ade71ff6d9e.svg" alt="q(z)=q&#x27;(z)=0" align="middle" />。第二式给 <img src="equations/inline-dbdfcc4c0174.svg" alt="\beta_2=3z^2" align="middle" />，代回第一式得到 <img src="equations/inline-bb4d44dbbef4.svg" alt="\beta_1=-2z^3" align="middle" />，所以折叠边界的参数表示为</p>
<p><img src="equations/math-20c96d807480.svg" alt="\Gamma:z\longmapsto(\beta_1,\beta_2)=(-2z^3,3z^2)." /></p>
<p>消去 <img src="equations/inline-594e519ae499.svg" alt="z" align="middle" />：<img src="equations/inline-eead5958a028.svg" alt="\beta_1^2=4z^6" align="middle" />、<img src="equations/inline-06a4b28a225b.svg" alt="\beta_2^3=27z^6" align="middle" />，故</p>
<p><img src="equations/math-9cea7fde12e2.svg" alt="4\beta_2^3-27\beta_1^2=0." /></p>
<p>这就是原文的半三次抛物线。<img src="equations/inline-827b6e1b6678.svg" alt="z&gt;0" align="middle" /> 和 <img src="equations/inline-bfe71e47702e.svg" alt="z&lt;0" align="middle" /> 给两支；在 <img src="equations/inline-25417ad19824.svg" alt="z=0" align="middle" /> 两支相接。</p>
<h4>2. 为什么临界点是尖点？</h4>
<p><img src="equations/math-de34eb76e076.svg" alt="\frac{d\beta_1}{dz}=-6z^2,\qquad\frac{d\beta_2}{dz}=6z." /></p>
<p>二者在零处同时消失，但最低阶分别是三次、二次。相反，在任何 <img src="equations/inline-2aaf8c0d5398.svg" alt="z\ne0" align="middle" /> 的边界点，<img src="equations/inline-0fe4ce2c3b08.svg" alt="q&#x27;&#x27;(z)=-6z\ne0" align="middle" />，所以它仍是普通 fold。只有原点满足 <img src="equations/inline-4c184d0a5a0d.svg" alt="q=q&#x27;=q&#x27;&#x27;=0" align="middle" /> 且 <img src="equations/inline-1a618de359bf.svg" alt="q^{(3)}=-6\ne0" align="middle" />。</p>
<h4>3. 实际数根并判断方向</h4>
<p>把 <img src="equations/inline-e5fdc81ec9e0.svg" alt="q=0" align="middle" /> 乘以 <img src="equations/inline-1bad6b8cf971.svg" alt="-1" align="middle" /> 得首一三次式 <img src="equations/inline-c678833f97bd.svg" alt="\eta^3-\beta_2\eta-\beta_1=0" align="middle" />。判别式为</p>
<p><img src="equations/math-07629d799e3c.svg" alt="\Delta=4\beta_2^3-27\beta_1^2." /></p>
<p><img src="equations/inline-6a1b31e8fd2e.svg" alt="\Delta&gt;0" align="middle" /> 有三个简单实根，<img src="equations/inline-21c7b4df690c.svg" alt="\Delta&lt;0" align="middle" /> 有一个，<img src="equations/inline-ecbffc87b953.svg" alt="\Delta=0" align="middle" /> 有重根。对三个有序根 <img src="equations/inline-418be29456c0.svg" alt="z_1&lt;z_2&lt;z_3" align="middle" />，</p>
<p><img src="equations/math-1a565d8da2b8.svg" alt="q&#x27;(z_i)=-\prod_{j\ne i}(z_i-z_j)." /></p>
<p>因此符号依次为负、正、负，外侧两根吸引、中间根排斥。这是书中 Figure 8.3 的一维稳定性配置。</p>
<h4>4. 展开原文图的一条可核验截面</h4>
<p>固定 <img src="equations/inline-3c843283dac0.svg" alt="\beta_2=3a^2" align="middle" />，其中 <img src="equations/inline-b115af0d0023.svg" alt="a&gt;0" align="middle" /> 可以任意小。两个 fold 值是 <img src="equations/inline-fa259d7dd36f.svg" alt="\beta_1=\pm2a^3" align="middle" />。在它们上方程分别因式分解为</p>
<p><img src="equations/math-ada45e4f7757.svg" alt="\begin{aligned}q\big|_{\beta_1=2a^3}&amp;=-(\eta-2a)(\eta+a)^2,\\q\big|_{\beta_1=-2a^3}&amp;=-(\eta+2a)(\eta-a)^2.\end{aligned}" /></p>
<p>在中间截面 <img src="equations/inline-40d5b78df226.svg" alt="\beta_1=0" align="middle" />，三根为 <img src="equations/inline-60d33ac26c12.svg" alt="-\sqrt3a,0,\sqrt3a" align="middle" />，对应导数 <img src="equations/inline-c6b3a9953e37.svg" alt="-6a^2,3a^2,-6a^2" align="middle" />。这段因式分解是对原文图的补充计算：它展示哪两根在两条边界上分别碰撞。右列以同一操作得到我们自己的 <img src="equations/inline-099bb0f4222c.svg" alt="m(z),\beta(z)" align="middle" /> 和具体数值截面。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们对原方程做的工作</strong>
<p>以碰撞根 z 参数化本模型 P(z;m,β)=P_X(z;m,β)=0，得到可直接画出的 m(z)、β(z)；两支在 z=0.3 处汇合。</p>
<strong>2. 我们对原方程做的工作</strong>
<p>我们重新检查每组参数下满足 s&lt;X&lt;k 的根：尖点楔内三个可行共存点，外部一个，普通 Fold 曲线上二重根加单根。</p>
<details><summary><strong>具体数学说明：10.3 的完整推导</strong></summary>
<p>设 z 是二重根。由 <img src="equations/inline-fd04d7a67f86.svg" alt="P_X(z)=0" align="middle" /> 解得</p>
<p><img src="equations/math-47106af6ffc7.svg" alt="数学公式"></p>
<p>代回 <img src="equations/inline-53f07bf1661b.svg" alt="P(z)=0" align="middle" />，得到</p>
<p><img src="equations/math-989e4927ec26.svg" alt="数学公式"></p>
<p>左图用这两条精确代数公式绘制，未凭视觉手画曲线。z 小于 0.3 的一侧对应低密度两根碰撞；z 大于 0.3 的一侧对应高密度两根碰撞。因为</p>
<p><img src="equations/math-6748d6a4a375.svg" alt="数学公式"></p>
<p>两者在 z = 0.3 同时为零。局部平移形式进一步给出</p>
<p><img src="equations/math-e50f3a6b3abd.svg" alt="数学公式"></p>
<p>这就是尖点的二次／三次参数关系。附近非尖点处 <img src="equations/inline-8550543492a1.svg" alt="P_{XX}\ne0" align="middle" />，迹由连续性保持负值，因此相应碰撞确实是普通 saddle-node。</p>
<p>在图中的截面 m = 3.4 上，两个碰撞分别是</p>
<p><img src="equations/math-4e94892ac469.svg" alt="数学公式"></p>
<p>因此 β 从 0.07 增到 0.11 时，不同共存平衡点的数量依次为</p>
<table><tbody><tr><td>β</td><td>0.07</td><td>0.08</td><td>0.09</td><td>0.10</td><td>0.11</td></tr><tr><td>不同平衡点数</td><td>1</td><td>2</td><td>3</td><td>2</td><td>1</td></tr></tbody></table>
<p>例如 β = 0.09 时，三个猎物坐标为 <img src="equations/inline-db6e207c61a4.svg" alt="(3-\sqrt3)/10" align="middle" />、<code>3/10</code>、<img src="equations/inline-8953d43cc05c.svg" alt="(3+\sqrt3)/10" align="middle" />。每个坐标再通过 <img src="equations/inline-7be3639374b5.svg" alt="Y=1.7X-\beta" align="middle" /> 恢复相应捕食者密度。</p>
</details>
</td>
</tr></tbody>
</table>

### 10.4 为什么三重平衡点局部吸引？

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），第二版。</strong> 下方给出对应章节和公式位置，并展开原文的具体数学运算。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=324">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov（1998），§8.2.2 的式 (8.15)，§8.2.3 的 Lemma 8.2 与 Theorem 8.1，pp.303–306；横向方向的处理见 §5.1.1，Theorem 5.2，pp.155–156。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=324">cusp 原文</a> · <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=176">约化原理</a>。</p>
<h4>1. 先在书中的临界正规形上判断</h4>
<p>在 <img src="equations/inline-22003f443e5d.svg" alt="(\beta_1,\beta_2)=(0,0)" align="middle" />，负号 cusp 为</p>
<p><img src="equations/math-c3c0c96de3e6.svg" alt="\dot\eta=-\eta^3." /></p>
<p><img src="equations/inline-ae1c26bac518.svg" alt="\eta&gt;0" align="middle" /> 时导数负，<img src="equations/inline-77dc2cf19784.svg" alt="\eta&lt;0" align="middle" /> 时导数正，两个方向都向零。分离变量得到</p>
<p><img src="equations/math-4dd8a0084f66.svg" alt="\frac{d}{dt}\eta^{-2}=2,\qquad\eta(t)=\frac{\eta_0}{\sqrt{1+2\eta_0^2t}}." /></p>
<p>这个对书中方程的补充显式计算说明：零特征值也可以伴随渐近吸引，但衰减并非指数。</p>
<h4>2. 保留高阶项后，为什么符号判断仍然成立？</h4>
<p>Lemma 8.2 处理 <img src="equations/inline-2c7d6fee06da.svg" alt="\dot\eta=-\eta^3+O(\eta^4)" align="middle" />。写余项为 <img src="equations/inline-b090889d2625.svg" alt="R(\eta)" align="middle" />，在小邻域内有 <img src="equations/inline-19dba6e0d792.svg" alt="|R(\eta)|\le C|\eta|^4" align="middle" />。选邻域使 <img src="equations/inline-d10c8a31c893.svg" alt="C|\eta|\le1/2" align="middle" />，则</p>
<p><img src="equations/math-ccf4ed8cff57.svg" alt="\eta\dot\eta=-\eta^4+\eta R(\eta)\le-\tfrac12\eta^4&lt;0\quad(\eta\ne0)." /></p>
<p>于是 <img src="equations/inline-e5745580f332.svg" alt="W=\eta^2/2" align="middle" /> 严格下降。若 <img src="equations/inline-81a9e0ad9d55.svg" alt="|\eta|" align="middle" /> 趋于正数，导数将持续被一个负常数控制，产生矛盾，所以 <img src="equations/inline-e38f924e426d.svg" alt="\eta\to0" align="middle" />。这是对原文高阶项结论的直接稳定性估计。</p>
<h4>3. 原文的约化原理怎样把一维结论放回二维？</h4>
<p>Theorem 5.2 将附近系统与“中心动力学＋横向线性动力学”的乘积联系起来。若横向特征值为 <img src="equations/inline-f9decb5db369.svg" alt="-\gamma&lt;0" align="middle" />，对应形式为</p>
<p><img src="equations/math-23784b36d6d8.svg" alt="\dot\eta=-\eta^3+O(\eta^4),\qquad\dot v=-\gamma v." /></p>
<p>第二式的解 <img src="equations/inline-a0cf0b38efd3.svg" alt="v(t)=v_0e^{-\gamma t}" align="middle" /> 趋零；第一式由上一步渐近趋零。两者都稳定，才可推出整个二维平衡点局部渐近稳定。若改为 <img src="equations/inline-6e1ea7ead98e.svg" alt="\dot v=+\gamma v" align="middle" />，即使中心方向吸引，整个平衡点也不稳定。</p>
<h4>4. 为什么需要右列自己的中心系数？</h4>
<p>一般中心约化首项写成 <img src="equations/inline-bcf8e45d8285.svg" alt="\dot u=a_3u^3+O(u^4)" align="middle" />。书中的负号形式要求实际算出 <img src="equations/inline-0164645d5819.svg" alt="a_3&lt;0" align="middle" />；这不能由“平衡多项式的三次系数为正”直接替代。右列通过局部坐标与不变性方程算出 <img src="equations/inline-71066a0c3644.svg" alt="a_3=-5600/227" align="middle" />，再配合横向特征值 <img src="equations/inline-1708104948ad.svg" alt="-227/370" align="middle" />，才与上述两个吸引方向对应。</p>
<p>原文定理提供从这些已核验系数到局部分类的逻辑；两个数及其推导属于我们模型的计算。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们对原方程做的工作</strong>
<p>我们在尖点计算 T=−227/370&lt;0，并在原时间中得到 u̇=−(5600/227)u³+O(u⁴)，两个方向都收缩。</p>
<strong>2. 我们对原方程做的工作</strong>
<p>因此本模型的 (X,Y)=(0.30,0.42) 局部吸引；完整展开保留 Jacobian、中心系数和可行性验证。</p>
<details><summary><strong>具体数学说明：10.4 的完整推导</strong></summary>
<p>在临界平衡点，Jacobian 为</p>
<p><img src="equations/math-330259c63927.svg" alt="数学公式"></p>
<p>其行列式为零，迹为</p>
<p><img src="equations/math-45dac6970647.svg" alt="数学公式"></p>
<p>两个特征值是 <code>0,-227/370</code>。非零特征值方向已经收缩；零特征值方向需要三次项。</p>
<p>记原始猎物方程为 <img src="equations/inline-7ccc9a59467f.svg" alt="\dot x=F(x,y)" align="middle" />。由于 <img src="equations/inline-2526ae0ae1d6.svg" alt="F_y(E_c)\ne0" align="middle" />，<img src="equations/inline-3ebf0d1ebf87.svg" alt="u=x-X_c,w=F(x,y)" align="middle" /> 是有效局部坐标，且 <img src="equations/inline-b777f5f6e9b2.svg" alt="\dot u=w" align="middle" />。在 <img src="equations/inline-adfbe2a303f9.svg" alt="w=0" align="middle" /> 上，第二个方程具有</p>
<p><img src="equations/math-87dc6ab51d41.svg" alt="数学公式"></p>
<p>在原点附近，<img src="equations/inline-60e5e5cbe336.svg" alt="\dot w" align="middle" /> 的线性 w 项为 <img src="equations/inline-ce1f6a21b1af.svg" alt="T_cw" align="middle" />。把中心流形写成 <img src="equations/inline-f9bb52e46015.svg" alt="w=h(u)=a_3u^3+O(u^4)" align="middle" />，代入不变性条件 <img src="equations/inline-7a1244acdb00.svg" alt="h&#x27;(u)h(u)=\dot w" align="middle" />。三次项必须满足</p>
<p><img src="equations/math-81e129cbdafd.svg" alt="数学公式"></p>
<p>于是中心方向的原始时间动力学为</p>
<p><img src="equations/math-473461c1c351.svg" alt="数学公式"></p>
<p>u 为正时主项使它减小，为负时使它增大，双方均朝原点运动。加上横向方向的收缩，就得到局部渐近稳定性。</p>
<p>附近三简单根区域内，迹继续为负；根处斜率依次为正、负、正，故两个外侧点局部吸引，中间点为鞍点。这是临界点附近的进一步结论。尖点本身的吸引并不等于全局吸引，也不适用于 P8 中“横向特征值也为零”的另一类三重根。</p>
<p><strong>报告对应与复算：</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">报告 PDF</a> 的 Theorem 3.4(iii)，<a href="../references/report-v9/Report_Group2_v9.tex">TeX 原稿</a> 中 <code>prop:cusp-example</code> 与 <code>eq:local-centre</code>。运行 <a href="verify_cusp.py">verify_cusp.py</a> 可精确核验三重根、展开秩、横向特征值和中心三次系数；<a href="figures/cusp-curves.py">绘图脚本</a> 直接从上述多项式生成两种语言的图。</p>
</details>
</td>
</tr></tbody>
</table>

