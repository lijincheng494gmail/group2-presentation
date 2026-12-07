[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 07](../Detailed%20Explanation%20for%20Slide%2007/README.md) · [下一页：Slide 09](../Detailed%20Explanation%20for%20Slide%2009/README.md)

# Slide 08 — 线性化不足时，继续看非线性项

> Nonhyperbolic Equilibria and the Nonlinear Terms

本页固定临界参数，补上零实部方向的非线性判断；小周期轨道随参数产生的过程见 P9。

## 01 — Mathematical Questions（数学问题）

- 出现零实部特征值后，线性化还留下了什么没有回答？
- 二重根、三重根和纯虚特征值分别需要检查哪一种非线性项？
- 文献中的中心流形和正规形，怎样变成本模型可复算的系数及稳定性判断？

## 02 — Main Results（核心结果）

### 为什么需要这一步？

零实部特征值使线性项无法判定相应临界方向的吸引或排斥。需要补充的情形是：

| 临界情形 | 线性化给出的信息 | 接下来做什么 |
| --- | --- | --- |
| 重根：$`D=0`$ | 特征值为 $`0,T`$ | 分析零特征值方向的非线性项 |
| 单根：$`T=0,\ D\gt 0`$ | 特征值为 $`\pm i\sqrt D`$ | 分析振幅增长还是衰减 |

如果另一个特征值已经为正，**不稳定性本身已可由线性化判断**；非线性分析进一步说明临界方向的行为。

### 本模型得到什么结论？

**重根（Repeated root）。** 设共存猎物坐标为 $`z`$，且 $`s=d\beta/(em)`$。

- 二重平衡点不稳定。
- 三重平衡点在 $`z\ge s+\beta/e`$ 时局部渐近稳定，在 $`z\lt s+\beta/e`$ 时排斥。
- 等号对应双零特征值，使用单独的非线性论证。

**纯虚特征值（Purely imaginary eigenvalues）。** 正规形给出原时间下的振幅方程：

![\dot\rho=c_H\rho^3+o(\rho^3).](equations/math-4a259899bb3c.svg)

$`c_H\lt 0`$：小振幅衰减；$`c_H\gt 0`$：小振幅增长；$`c_H=0`$：继续检查更高阶项。这里 $`\rho`$ 是局部振荡幅度，不是种群密度。

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

左列展开所引原文的方程、变换、代入和条件检验；右列保留我们原模型对应的完整计算。两侧均可独立展开，来源、符号和中间步骤分别写清。

### 8.1 · 重根处的中心流形

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），第二版。</strong> 下方给出对应章节和公式位置，并展开原文的具体数学运算。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=186">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov，<em>Elements of Applied Bifurcation Theory</em>，第二版（1998），§5.1.1，Theorems 5.1–5.2，pp.152–156；§5.4.1，式 (5.15)–(5.21)，pp.165–166。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=186">原文 PDF，第186页</a>。下面沿用书中的一般系统，并补展开系数比较。</p>
<h4>1. 原文先把零谱方向和非零谱方向分开</h4>
<p>在临界参数固定后，书中式 (5.2) 写成</p>
<p><img src="equations/math-df917f95a271.svg" alt="\dot u=Bu+g(u,v),\qquad \dot v=Cv+h(u,v)." /></p>
<p>这里 <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" /> 属于零实部特征空间，<img src="equations/inline-4c94485e0c21.svg" alt="v" align="middle" /> 属于其余方向；<img src="equations/inline-c9e8974a848b.svg" alt="g,h" align="middle" /> 至少为二次。讨论一个零特征值时 <img src="equations/inline-e46c0f9f1d34.svg" alt="u\in\mathbb R" align="middle" />、<img src="equations/inline-7a6302835489.svg" alt="B=0" align="middle" />，而 <img src="equations/inline-6b23c0d5f35d.svg" alt="C" align="middle" /> 没有零实部特征值，所以 <img src="equations/inline-b0e3969b1f11.svg" alt="C^{-1}" align="middle" /> 存在。中心流形写为 <img src="equations/inline-69bf8463c4c0.svg" alt="v=V(u)" align="middle" />，其切平面条件是 <img src="equations/inline-98af6f40544c.svg" alt="V(0)=V&#x27;(0)=0" align="middle" />。</p>
<p>沿这张曲面运动必须满足链式法则：</p>
<p><img src="equations/math-3b845ec4bb31.svg" alt="V&#x27;(u)\,[Bu+g(u,V(u))]=CV(u)+h(u,V(u))." /></p>
<p>这就是具体计算的方程：左右两边都来自同一条轨迹上的 <img src="equations/inline-3ec2563613dd.svg" alt="\dot v" align="middle" />，需要展开后逐项相等。</p>
<h4>2. 书中保留哪些 Taylor 项？</h4>
<p>式 (5.15) 为</p>
<p><img src="equations/math-2eefe884c64d.svg" alt="\begin{aligned}\dot u&amp;=\tfrac12\sigma u^2+u\langle b,v\rangle+\tfrac16\delta u^3+\cdots,\\\dot v&amp;=Cv+\tfrac12a u^2+\cdots.\end{aligned}" /></p>
<p>式 (5.16)–(5.19) 明确给出 <img src="equations/inline-0f7e9783a6c0.svg" alt="\sigma=g_{uu}(0,0)" align="middle" />、<img src="equations/inline-b93bc81c774f.svg" alt="\delta=g_{uuu}(0,0)" align="middle" />、<img src="equations/inline-549a3d7cd822.svg" alt="a=h_{uu}(0,0)" align="middle" />、<img src="equations/inline-e313b4ab716e.svg" alt="b_j=g_{uv_j}(0,0)" align="middle" />。<img src="equations/inline-009e47f8d99e.svg" alt="\sigma,\delta" align="middle" /> 是标量，<img src="equations/inline-1eb7c54d5283.svg" alt="a,b" align="middle" /> 是向量。这里 <img src="equations/inline-d203ba01eef4.svg" alt="\delta" align="middle" /> 只是导数系数，不是第二个独立参数。</p>
<p>取书中式 (5.20) 的二阶未知量：</p>
<p><img src="equations/math-af326cb4b12f.svg" alt="V(u)=\tfrac12w_2u^2+O(u^3),\qquad V&#x27;(u)=w_2u+O(u^2)." /></p>
<h4>3. 真正代入不变性方程</h4>
<p>左边 <img src="equations/inline-dd455b2b9a16.svg" alt="V&#x27;(u)\dot u" align="middle" /> 从三次开始，因为 <img src="equations/inline-0b6564ce42d1.svg" alt="V&#x27;=O(u)" align="middle" />、<img src="equations/inline-dddbc589fd85.svg" alt="\dot u=O(u^2)" align="middle" />。右边的二次部分为</p>
<p><img src="equations/math-e42de2f5c271.svg" alt="CV(u)+\tfrac12au^2=\tfrac12(Cw_2+a)u^2+O(u^3)." /></p>
<p>所以二次系数必须为零：</p>
<p><img src="equations/math-6ab346dc0b1c.svg" alt="Cw_2+a=0,\qquad w_2=-C^{-1}a." /></p>
<p>这是书中实际求解的线性方程。它解释了为什么中心流形的二次弯曲由横向线性矩阵和横向二阶导数共同决定。</p>
<h4>4. 再把算出的曲面代回第一条方程</h4>
<p><img src="equations/math-b19049b3a287.svg" alt="\begin{aligned}\dot u&amp;=\tfrac12\sigma u^2+\tfrac12\langle b,w_2\rangle u^3+\tfrac16\delta u^3+O(u^4)\\&amp;=\tfrac12\sigma u^2+\tfrac16[\delta-3\langle b,C^{-1}a\rangle]u^3+O(u^4).\end{aligned}" /></p>
<p>这正是式 (5.21)。三次系数并非简单等于原方程的 <img src="equations/inline-212cd0f69327.svg" alt="g_{uuu}/6" align="middle" />；把弯曲中心流形代进去，还产生 <img src="equations/inline-ea8f25ef4fad.svg" alt="-\langle b,C^{-1}a\rangle/2" align="middle" />。</p>
<h4>5. 怎样从系数读出稳定性？</h4>
<p>若 <img src="equations/inline-ff9b26976c26.svg" alt="\sigma\ne0" align="middle" />，首项是同号的 <img src="equations/inline-c3517972a563.svg" alt="u^2" align="middle" />，两侧流向相同，至少一侧离开零。若 <img src="equations/inline-387b5b6861ac.svg" alt="\sigma=0" align="middle" />，则看</p>
<p><img src="equations/math-496ead520352.svg" alt="a_3=\tfrac16[\delta-3\langle b,C^{-1}a\rangle]." /></p>
<p><img src="equations/inline-0164645d5819.svg" alt="a_3&lt;0" align="middle" /> 时 <img src="equations/inline-db7dd4e33fa2.svg" alt="u&gt;0" align="middle" /> 向左、<img src="equations/inline-58ff1ed479e3.svg" alt="u&lt;0" align="middle" /> 向右；<img src="equations/inline-ec78521e005f.svg" alt="a_3&gt;0" align="middle" /> 时相反。这一符号说明是对书中约化式的直接展开。Theorem 5.2 还保留横向系统 <img src="equations/inline-d181f2e0867f.svg" alt="\dot v=Cv" align="middle" />：只有中心方向吸引且所有横向特征值实部为负，整个平衡点才局部渐近稳定。</p>
<p><strong>与右列对应。</strong> 右列使用适合我们方程的 <img src="equations/inline-469b286b87c3.svg" alt="(u,w)" align="middle" /> 坐标，不是照抄书中的系数；但它同样写不变性方程、比较首个非零次数、解出中心系数，再与横向特征值一起判断。</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. 我们的代入 / 验证</strong>

<p>在重根 z，P(z)=P′(z)=0，因而 D=0、谱为 0 与 T；当 T≠0 采用局部坐标 u=x−z、w=F(x,y)。</p>

<strong>2. 我们的代入 / 验证</strong>

<p>将原始 F、G 代入中心流形不变性方程；二重根的 u² 项导致非稳定，三重根的 u³ 项还需结合 T 的符号。</p>

<details><summary><strong>具体数学说明：8.1 的完整计算</strong></summary>
<h6>先明确原模型与符号</h6>
<p><img src="equations/math-22cf12f0d3ca.svg" alt="\begin{aligned} \dot x&amp;=F(x,y)=xf(x)-\frac{mxy}{\beta+y},\\ \dot y&amp;=G(x,y)=y\left(\frac{emx}{\beta+y}-d\right),\"></p>
<p>所有参数为正。由 P5，共存点满足</p>
<p><img src="equations/math-10bc3ddf8ba3.svg" alt="P(X)=mX-\frac{d\beta}{e}-Xf(X)=0, \qquad Y=\frac{emX}{d}-\beta, \qquad s&lt;X&lt;k."></p>
<p>在本节的重根处记 <img src="equations/inline-679d316d5e70.svg" alt="X=z" align="middle">，并设 <img src="equations/inline-8c38c32110e3.svg" alt="\theta=1-s/z\gt 0" align="middle">。P7 的结果是</p>
<p><img src="equations/math-af6384277b12.svg" alt="T=zf'(z)-d\theta, \qquad D=d\theta P'(z)."></p>
<p>重根条件 <img src="equations/inline-1c9385fef5e7.svg" alt="P(z)=P'(z)=0" align="middle"> 给出</p>
<p><img src="equations/math-6616bd208503.svg" alt="m-f(z)=\frac{d\beta}{ez}, \qquad P'(z)=m-f(z)-zf'(z)=0."></p>
<p>因此</p>
<p><img src="equations/math-f323bf894b8d.svg" alt="z^2f'(z)=\frac{d\beta}{e}, \qquad \boxed{T=\frac d z\left(s+\frac\beta e-z\right),\quad D=0.}"></p>
<p>特征方程成为 <img src="equations/inline-331060adc69b.svg" alt="\lambda(\lambda-T)=0" align="middle">。<strong>以下一维约化要求 <img src="equations/inline-35722fd8ef50.svg" alt="T\ne0" align="middle"></strong>：一个方向有零特征值，另一个方向仍然由非零特征值控制。对应 Kuznetsov 第 5 章的中心流形框架。</p>
<h6>为什么选取新的局部坐标？</h6>
<p>定义</p>
<p><img src="equations/math-34492cfb75ee.svg" alt="u=x-z,\qquad w=F(x,y)."></p>
<p>因为</p>
<p><img src="equations/math-ff485e8250a8.svg" alt="F_y=-\frac{m\beta x}{(\beta+y)^2}&lt;0,"></p>
<p>这个变换在共存点附近可逆，而且第一条方程直接变成 <img src="equations/inline-b777f5f6e9b2.svg" alt="\dot u=w" align="middle">。这只是局部坐标变换，没有改变时间。</p>
<p>设 <img src="equations/inline-7338186c3910.svg" alt="\dot w=\Phi(u,w)" align="middle">。在 <img src="equations/inline-adfbe2a303f9.svg" alt="w=0" align="middle"> 上，猎物零增长曲线为</p>
<p><img src="equations/math-306967d93590.svg" alt="Y_F(x)=\frac{\beta f(x)}{m-f(x)}."></p>
<p>链式法则给出 <img src="equations/inline-bec17b4143f2.svg" alt="\dot w=F_xF+F_yG" align="middle">，于是</p>
<p><img src="equations/math-3061791796d1.svg" alt="\Phi(u,0)=-q_{\mathrm{loc}}(z+u)P(z+u),"></p>
<p><img src="equations/math-99f2196ba133.svg" alt="q_{\mathrm{loc}}(x)=\frac{emxY_F(x)}{(\beta+Y_F(x))^2}, \qquad q_{\mathrm{loc}}(z)=d\theta&gt;0."></p>
<p>坐标变换后的线性矩阵为</p>
<p><img src="equations/math-fc33a77f03f2.svg" alt="\begin{pmatrix}0&amp;1\\0&amp;T\end{pmatrix},"></p>
<p>所以 <img src="equations/inline-1f5bb8ebfce5.svg" alt="\Phi_w(0,0)=T" align="middle">。</p>
<h6>在中心流形上配对系数</h6>
<p>若重数为 <img src="equations/inline-7cb3cd9df43d.svg" alt="\ell=2" align="middle"> 或 <code>3</code>，写成</p>
<p><img src="equations/math-51ed406a62bd.svg" alt="P(z+u)=p_\ell u^\ell+O(u^{\ell+1}), \qquad p_\ell\ne0."></p>
<p>取中心流形 <img src="equations/inline-b95c5ebb4b86.svg" alt="w=h(u)" align="middle">，其中 <img src="equations/inline-453cd56bdcd9.svg" alt="h(0)=h'(0)=0" align="middle">。不变性要求</p>
<p><img src="equations/math-c5bd5a243178.svg" alt="h'(u)h(u)=\Phi(u,h(u))."></p>
<p>当 <img src="equations/inline-ef8ecc986405.svg" alt="\ell=3" align="middle"> 时，二次项的系数方程先给出 <img src="equations/inline-f5b01fa29458.svg" alt="T h_2=0" align="middle">，因此 <img src="equations/inline-1de867d02667.svg" alt="h_2=0" align="middle">。两种重数都可继续写成 <img src="equations/inline-57e897b94efb.svg" alt="h(u)=a_\ell u^\ell+O(u^{\ell+1})" align="middle">。左侧起始阶数是 <img src="equations/inline-db1c6bbca8db.svg" alt="2\ell-1\gt \ell" align="middle">，右侧的 <img src="equations/inline-2fd6c5abc222.svg" alt="u^\ell" align="middle"> 系数为</p>
<p><img src="equations/math-4740384482df.svg" alt="T a_\ell-d\theta p_\ell."></p>
<p>令它为零，就得到报告 v9 的式 (3.28)：</p>
<p><img src="equations/math-15dee30ffe95.svg" alt="\boxed{\dot u=\frac{d\theta p_\ell}{T}u^\ell+O(u^{\ell+1}).}"></p>
<h6>首项怎样决定稳定性？</h6>
<p><strong>二重根：</strong> <img src="equations/inline-ba34ef42c4c5.svg" alt="p_2=P''(z)/2\ne0" align="middle">。约化式首项是 <img src="equations/inline-f223f657c3ae.svg" alt="a_2u^2" align="middle">。当 <img src="equations/inline-d3350e780687.svg" alt="a_2\gt 0" align="middle">，足够小的非零 <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle"> 都向增大的方向移动，一侧靠近零，另一侧离开零；<img src="equations/inline-e15ac85dc54c.svg" alt="a_2\lt 0" align="middle"> 时左右相反。只要有一侧离开，就不是 Lyapunov 稳定平衡点。</p>
<p><strong>三重根：</strong> 首项系数为</p>
<p><img src="equations/math-02deb6e465c1.svg" alt="p_3=\frac{r\alpha}{k}&gt;0."></p>
<p>当 <img src="equations/inline-48e595890bca.svg" alt="T\lt 0" align="middle">，约化式形如 <img src="equations/inline-31033181f914.svg" alt="\dot u=-c u^3+\cdots" align="middle">，两侧都指向零；横向特征值也为负，所以局部渐近稳定。当 <img src="equations/inline-19730db3e4cb.svg" alt="T\gt 0" align="middle">，约化式形如 <img src="equations/inline-68f510e293c5.svg" alt="\dot u=c u^3+\cdots" align="middle">，两侧离开零，横向方向也排斥。</p>
<p>由前面的迹公式，这恰好对应 <img src="equations/inline-454f4025a9be.svg" alt="z\gt s+\beta/e" align="middle"> 与 <img src="equations/inline-ee25ee0c9867.svg" alt="z\lt s+\beta/e" align="middle">。<strong>等号不能代入含 <code>1/T</code> 的公式</strong>；8.5 单独处理。</p>
<p>来源：报告 v9，Theorem 3.3(ii)，式 (3.14)、(3.28) 及其证明。</p>
</details>

</td>
</tr></tbody>
</table>

### 8.2 · 纯虚特征值下的振幅

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），第二版。</strong> 下方给出对应章节和公式位置，并展开原文的具体数学运算。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=107">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov（1998），§3.4，式 (3.6)–(3.9)，pp.86–90。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=107">原文 PDF，第107页</a>。这是书中实际完整分析的 Hopf 例子；以下把其中的极坐标计算展开。</p>
<h4>1. 原系统与线性信息</h4>
<p><img src="equations/math-4dfd17985801.svg" alt="\begin{aligned}\dot x_1&amp;=a x_1-x_2-x_1(x_1^2+x_2^2),\\\dot x_2&amp;=x_1+a x_2-x_2(x_1^2+x_2^2).\end{aligned}" /></p>
<p>本列把书中的参数 <img src="equations/inline-4893e9df8b54.svg" alt="\alpha" align="middle" /> 记为 <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" />，避免与右列的弱阿利系数混淆。原点对所有 <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /> 都是平衡点，且</p>
<p><img src="equations/math-e18c48aa4931.svg" alt="A=\begin{pmatrix}a&amp;-1\\1&amp;a\end{pmatrix},\qquad\det(\lambda I-A)=(\lambda-a)^2+1." /></p>
<p>因此 <img src="equations/inline-83e1dd8dd259.svg" alt="\lambda=a\pm i" align="middle" />。在 <img src="equations/inline-e93d3c89fb4a.svg" alt="a=0" align="middle" />，线性部分只给旋转，尚未反映三次项造成的径向运动。</p>
<h4>2. 书中怎样合并为一个复方程？</h4>
<p>令 <img src="equations/inline-18d1b8d96103.svg" alt="z=x_1+ix_2" align="middle" />，则</p>
<p><img src="equations/math-e27749910048.svg" alt="\begin{aligned}\dot z&amp;=a(x_1+ix_2)+i(x_1+ix_2)\\&amp;\quad-(x_1+ix_2)(x_1^2+x_2^2)\\&amp;=(a+i)z-z|z|^2.\end{aligned}" /></p>
<p>这里 <img src="equations/inline-1ee51507ec2e.svg" alt="|z|^2=x_1^2+x_2^2" align="middle" />，故最后一项正是复变量本身乘以振幅平方。</p>
<h4>3. 把旋转与振幅分开计算</h4>
<p>令 <img src="equations/inline-0d333cacbcf4.svg" alt="z=\rho e^{i\varphi}" align="middle" />。由乘积法则，</p>
<p><img src="equations/math-2a7f81b1cb92.svg" alt="\dot z=e^{i\varphi}(\dot\rho+i\rho\dot\varphi)." /></p>
<p>代入复方程，约去 <img src="equations/inline-cec5fe381ada.svg" alt="e^{i\varphi}" align="middle" />，比较实部和虚部：</p>
<p><img src="equations/math-fbbb04fb129f.svg" alt="\dot\rho=\rho(a-\rho^2),\qquad\dot\varphi=1." /></p>
<p>这就是书中式 (3.8)。在临界参数 <img src="equations/inline-e93d3c89fb4a.svg" alt="a=0" align="middle" />，</p>
<p><img src="equations/math-18a410e5baf0.svg" alt="\dot\rho=-\rho^3,\qquad\frac{d}{dt}\rho^{-2}=2,\qquad\rho(t)=\frac{\rho_0}{\sqrt{1+2\rho_0^2t}}." /></p>
<p>最后一个显式解是对书中径向式的补充计算：振幅趋零，但速度是代数衰减，因此原点为吸引弱焦点。</p>
<h4>4. 同一个线性部分，换三次项会怎样？</h4>
<p>书中式 (3.9) 把两个三次项改为正号，得到</p>
<p><img src="equations/math-a67e6a9ccd4f.svg" alt="\dot z=(a+i)z+z|z|^2,\qquad\dot\rho=\rho(a+\rho^2)." /></p>
<p>在 <img src="equations/inline-e93d3c89fb4a.svg" alt="a=0" align="middle" /> 时，<img src="equations/inline-0a9315c5da5d.svg" alt="\dot\rho=\rho^3&gt;0" align="middle" />，所以原点排斥。若完全删掉三次项，则 <img src="equations/inline-9662409aed0f.svg" alt="\dot\rho=a\rho" align="middle" />，在 <img src="equations/inline-e93d3c89fb4a.svg" alt="a=0" align="middle" /> 时每个小圆都保持不变，成为中心。三个系统的临界线性矩阵完全相同，非线性结果却不同。</p>
<p><strong>与右列对应。</strong> 右列先通过高阶计算得到实际 <img src="equations/inline-8c1032a0ed66.svg" alt="c_H" align="middle" />，再用相同的径向逻辑判断；不能把书中已设定的 <img src="equations/inline-1bad6b8cf971.svg" alt="-1" align="middle" /> 直接当作我们模型的系数。</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. 我们的代入 / 验证</strong>

<p>我们用 λ²−Tλ+D=0，在临界点得到 λ=±i√D；以 ρ 为振荡幅度写 ρ̇=c_Hρ³+o(ρ³)。</p>

<strong>2. 我们的代入 / 验证</strong>

<p>固定临界参数时 c_H&lt;0 对应小幅衰减、c_H&gt;0 对应小幅增长；P9 再计算本模型沿 m 的总迹导数。</p>

<details><summary><strong>具体数学说明：8.2 的完整计算</strong></summary>
<p>当 <img src="equations/inline-6bfc39666ca1.svg" alt="T=0,D\gt 0" align="middle">，特征值为 <img src="equations/inline-14fdc68e40e2.svg" alt="\pm i\omega" align="middle">，其中 <img src="equations/inline-9f95515b0326.svg" alt="\omega=\sqrt D\gt 0" align="middle">。线性系统中的小扰动绕平衡点转动，没有线性增长或衰减。</p>
<p>但原系统还含二次、三次及更高阶项。经过局部正规形变换，令复振荡坐标为 <img src="equations/inline-4a37a044a314.svg" alt="w_H" align="middle">，并写 <img src="equations/inline-2ed3e8c14015.svg" alt="\rho=|w_H|" align="middle">，则在临界参数下</p>
<p><img src="equations/math-f279bfe93be0.svg" alt="\dot\rho=c_H\rho^3+O(\rho^5), \qquad \dot\varphi=\omega+O(\rho^2)."></p>
<p>原模型在正平衡点附近是解析的，因此可以作这里所用的有限阶正规形变换。正文中较弱的写法 <img src="equations/inline-47f6e22f2958.svg" alt="\dot\rho=c_H\rho^3+o(\rho^3)" align="middle"> 已足够判断非零 <img src="equations/inline-8c1032a0ed66.svg" alt="c_H" align="middle"> 的情况。</p>
<p>这两个方程分别回答两个问题：<img src="equations/inline-959f488598ce.svg" alt="\varphi" align="middle"> 描述绕转，<img src="equations/inline-dabec2cdc19c.svg" alt="\rho" align="middle"> 描述靠近还是离开平衡点。<strong>绕转并不等于振幅保持不变。</strong></p>
<p>只看三次截断 <img src="equations/inline-120cdfe75af6.svg" alt="\dot\rho=c_H\rho^3" align="middle">，分离变量得</p>
<p><img src="equations/math-ffe43ca975c2.svg" alt="\frac{1}{\rho(t)^2}=\frac{1}{\rho_0^2}-2c_H t."></p>
<p>• <img src="equations/inline-a870c706f88a.svg" alt="c_H\lt 0" align="middle"> 时振幅缓慢趋零，临界平衡点是吸引弱焦点。</p>
<p>• <img src="equations/inline-a541b940dd73.svg" alt="c_H\gt 0" align="middle"> 时小振幅增大，平衡点是排斥弱焦点。上式只作局部说明，不能据此断言原种群会有限时间爆炸。</p>
<p>• <img src="equations/inline-db8be0351304.svg" alt="c_H=0" align="middle"> 时三次项没有结论。可能需要五次或更高阶项；这也不能直接说明它是中心。</p>
<p>这个模型是二维系统。出现一对纯虚特征值时，中心空间已经是整个二维平面；这里使用<strong>二维正规形</strong>，并非将状态空间降成一维。振幅方程只提取径向变化。</p>
<h6>怎样接到 P9？</h6>
<p>P8 先固定临界参数。若进一步改变参数 <img src="equations/inline-583cf6290785.svg" alt="\lambda" align="middle">，需要沿移动平衡点计算</p>
<p><img src="equations/math-61c4593d2617.svg" alt="\sigma_\lambda=\frac12\widehat T'(\lambda_H), \qquad \Delta\lambda=\lambda-\lambda_H."></p>
<p>原时间下的振幅方程成为</p>
<p><img src="equations/math-bf2736bcb9f1.svg" alt="Mathematical formula"></p>
<p>在可行平衡点、<img src="equations/inline-3369ee2bf3bb.svg" alt="D\gt 0" align="middle"> 的前提下，还要有 <img src="equations/inline-ff81cee885a2.svg" alt="\sigma_\lambda\ne0" align="middle"> 和 <img src="equations/inline-5e9ad0d4d283.svg" alt="c_H\ne0" align="middle">，才能使用非退化 Hopf 分岔结论。小周期轨道所在的一侧满足</p>
<p><img src="equations/math-64ca98cf5467.svg" alt="\rho^2=-\frac{\sigma_\lambda\Delta\lambda}{c_H}+o(|\Delta\lambda|)&gt;0."></p>
<p>因此“纯虚特征值”“临界点是吸引弱焦点”“沿某参数发生 Hopf 分岔”是三个有关联、但需分别检查的陈述。</p>
<p>来源：报告 v9，Theorem 3.3(i)、(v)，式 (3.31)–(3.33)；Kuznetsov (1998)，§§3.4–3.5。</p>
</details>

</td>
</tr></tbody>
</table>

### 8.3 · 把文献公式映射为可计算步骤

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov（1998），第二版。</strong> 下方给出对应章节和公式位置，并展开原文的具体数学运算。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=197">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>原文位置。</strong> Kuznetsov（1998），§3.5，Lemmas3.3–3.6 与式 (3.13)–(3.20)，pp.92–99；§5.4.2，式 (5.55)–(5.62)，pp.176–178。<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=197">原文 PDF，第197页</a>。本列把原文从投影到三次系数的计算链写全。</p>
<h4>1. 线性投影怎样定义复坐标？</h4>
<p>原文一般系统在临界平衡点展开为</p>
<p><img src="equations/math-4dc9047bbcbf.svg" alt="\dot\xi=A\xi+\tfrac12B(\xi,\xi)+\tfrac16C(\xi,\xi,\xi)+O(\|\xi\|^4)." /></p>
<p>选 <img src="equations/inline-95572218b0b5.svg" alt="Aq=i\omega_0q" align="middle" />、<img src="equations/inline-824746141c71.svg" alt="A^Tp=-i\omega_0p" align="middle" />，并令 <img src="equations/inline-04190b118b25.svg" alt="\langle p,q\rangle=\bar p^Tq=1" align="middle" />。由于 <img src="equations/inline-ca26b25f2a87.svg" alt="\langle p,\bar q\rangle=0" align="middle" />，二维系统可以写成</p>
<p><img src="equations/math-74dd7b86f4b6.svg" alt="\xi=zq+\bar z\bar q,\qquad z=\langle p,\xi\rangle." /></p>
<p>把这个表示代回 Taylor 展开，再与 <img src="equations/inline-148de9c5a7a4.svg" alt="p" align="middle" /> 作内积，便得到</p>
<p><img src="equations/math-1c53ade3a08c.svg" alt="\dot z=\lambda z+\tfrac12g_{20}z^2+g_{11}z\bar z+\tfrac12g_{02}\bar z^2+\tfrac12g_{21}z^2\bar z+\cdots," /></p>
<p>其中 <img src="equations/inline-8fb382c72ff9.svg" alt="g_{20}=\langle p,B(q,q)\rangle" align="middle" />、<img src="equations/inline-06d5b1b20fd3.svg" alt="g_{11}=\langle p,B(q,\bar q)\rangle" align="middle" />、<img src="equations/inline-3fef816ccaf8.svg" alt="g_{21}=\langle p,C(q,q,\bar q)\rangle" align="middle" />。这一步尚未消去二次项。</p>
<h4>2. 原文实际怎样消去二次项？</h4>
<p>Lemma 3.4 取</p>
<p><img src="equations/math-20f04d7a9f1f.svg" alt="z=w+\tfrac12h_{20}w^2+h_{11}w\bar w+\tfrac12h_{02}\bar w^2." /></p>
<p>对变换求导后代入 <img src="equations/inline-825f9bf75304.svg" alt="\dot z" align="middle" />，新的二次系数分别是</p>
<p><img src="equations/math-65ff37eb84d9.svg" alt="\tfrac12(g_{20}-\lambda h_{20}),\quad g_{11}-\bar\lambda h_{11},\quad\tfrac12[g_{02}-(2\bar\lambda-\lambda)h_{02}]." /></p>
<p>因此逐项取</p>
<p><img src="equations/math-3458846a5480.svg" alt="h_{20}=g_{20}/\lambda,\qquad h_{11}=g_{11}/\bar\lambda,\qquad h_{02}=g_{02}/(2\bar\lambda-\lambda)." /></p>
<p>在临界点，分母为 <img src="equations/inline-3f27b0625b17.svg" alt="i\omega_0,-i\omega_0,-3i\omega_0" align="middle" />，都非零。这里的 <img src="equations/inline-46e2d2e905a9.svg" alt="h_{ij}" align="middle" /> 是复标量；右列把同样的消元合并成向量线性方程，符号不能不加区分地混用。</p>
<h4>3. 为什么有一个三次项不能消掉？</h4>
<p>Lemma 3.5 对三次近恒等变换比较系数。<img src="equations/inline-40830a01a72e.svg" alt="w^2\bar w" align="middle" /> 的新系数为</p>
<p><img src="equations/math-4e0759e0d968.svg" alt="\tfrac12[g_{21}-(\lambda+\bar\lambda)h_{21}]." /></p>
<p>在临界点 <img src="equations/inline-c8b4fad76a1b.svg" alt="\lambda+\bar\lambda=0" align="middle" />，所以不能通过除以该数构造光滑变换；这一共振项必须留下。而 <img src="equations/inline-af9ec32740bd.svg" alt="w^3,w\bar w^2,\bar w^3" align="middle" /> 对应的分母分别为 <img src="equations/inline-d1bf8cb57a44.svg" alt="2\lambda,2\bar\lambda,3\bar\lambda-\lambda" align="middle" />，均可消去。</p>
<h4>4. 二次消元怎样修正三次系数？</h4>
<p>Lemma 3.6 的系数比较给出式 (3.18)：</p>
<p><img src="equations/math-62abbcf3cb47.svg" alt="c_1(0)=\frac{i}{2\omega_0}\left(g_{20}g_{11}-2|g_{11}|^2-\tfrac13|g_{02}|^2\right)+\frac{g_{21}}2." /></p>
<p>后两个模平方乘以纯虚数，对实部没有贡献。因此</p>
<p><img src="equations/math-6aa8399da742.svg" alt="\operatorname{Re}c_1(0)=\frac{1}{2\omega_0}\operatorname{Re}(ig_{20}g_{11}+\omega_0g_{21}),\qquad\ell_1=\frac{\operatorname{Re}c_1(0)}{\omega_0}." /></p>
<h4>5. 原文怎样得到可以直接用原坐标计算的式 (5.62)？</h4>
<p>在高维情况下，书中还要解中心流形二阶系数。式 (5.55) 的非临界分量满足</p>
<p><img src="equations/math-2ce9c8bc7c40.svg" alt="(2i\omega_0I-A)w_{20}=H_{20},\qquad -Aw_{11}=H_{11}." /></p>
<p>把它们代回临界方程，二次非线性引起两项额外修正。利用 <img src="equations/inline-8faf0a1e2c84.svg" alt="A^{-1}q=q/(i\omega_0)" align="middle" /> 等特征向量恒等式，并把纯虚项从实部中删掉，原文得到</p>
<p><img src="equations/math-91fa4e378ca5.svg" alt="\begin{aligned}\ell_1=\frac1{2\omega_0}\operatorname{Re}\langle p,\;&amp;C(q,q,\bar q)-2B(q,A^{-1}B(q,\bar q))\\&amp;+B(\bar q,(2i\omega_0I-A)^{-1}B(q,q))\rangle.\end{aligned}" /></p>
<p>右列的 <img src="equations/inline-f460beb096b6.svg" alt="h_{11},h_{20},G_{21}" align="middle" /> 正是把这一长式拆成可复算的中间量。书中的 <img src="equations/inline-8a05e9794981.svg" alt="\ell_1" align="middle" /> 包含 <img src="equations/inline-234f30d6e528.svg" alt="1/\omega_0" align="middle" />；我们保留原时间的 <img src="equations/inline-8c1032a0ed66.svg" alt="c_H" align="middle" />，所以 <img src="equations/inline-f907b86d4591.svg" alt="c_H=\omega_0\ell_1" align="middle" />。</p>
<h4>6. 展开式 (5.58)–(5.62) 中的投影抵消</h4>
<p>为使上一步可以逐项复算，区分原文约化前的大写系数与约化后的小写系数。记</p>
<p><img src="equations/math-539a0295b242.svg" alt="\begin{aligned}G_{20}&amp;=\langle p,B(q,q)\rangle,\\G_{11}&amp;=\langle p,B(q,\bar q)\rangle,\\G_{02}&amp;=\langle p,B(\bar q,\bar q)\rangle.\end{aligned}" /></p>
<p><img src="equations/math-4dc64a5d6549.svg" alt="\begin{aligned}H_{20}&amp;=B(q,q)-G_{20}q-\bar G_{02}\bar q,\\H_{11}&amp;=B(q,\bar q)-G_{11}q-\bar G_{11}\bar q.\end{aligned}" /></p>
<p>这是式 (5.61)：先扣除两个临界投影，再求横向流形。式 (5.56)、(5.58) 给约化后的三次系数</p>
<p><img src="equations/math-310c27ea0afb.svg" alt="\begin{aligned}g_{21}={}&amp;\langle p,C(q,q,\bar q)\rangle\\&amp;-2\langle p,B(q,A^{-1}H_{11})\rangle\\&amp;+\langle p,B(\bar q,(2i\omega_0I-A)^{-1}H_{20})\rangle.\end{aligned}" /></p>
<p>把该式的 <img src="equations/inline-e510eb4d3303.svg" alt="H_{11},H_{20}" align="middle" /> 换成未扣投影的 <img src="equations/inline-31ee6efdbf0d.svg" alt="B(q,\bar q),B(q,q)" align="middle" />，所得表达式记为 <img src="equations/inline-86be9a55762d.svg" alt="K" align="middle" />。除 <img src="equations/inline-8faf0a1e2c84.svg" alt="A^{-1}q=q/(i\omega_0)" align="middle" /> 外，还用</p>
<p><img src="equations/math-6bfb7b2d7529.svg" alt="\begin{aligned}A^{-1}\bar q&amp;=-\frac{\bar q}{i\omega_0},\\(2i\omega_0I-A)^{-1}q&amp;=\frac q{i\omega_0},\\(2i\omega_0I-A)^{-1}\bar q&amp;=\frac{\bar q}{3i\omega_0}.\end{aligned}" /></p>
<p>通过双线性逐项展开，得到投影修正</p>
<p><img src="equations/math-72a18db0d359.svg" alt="g_{21}=K+\frac{G_{20}G_{11}}{i\omega_0}-\frac{2|G_{11}|^2}{i\omega_0}-\frac{|G_{02}|^2}{3i\omega_0}." /></p>
<p>两个模平方项都是纯虚数。剩下的乘积项恰与平面二次消元所产生的项抵消，因为</p>
<p><img src="equations/math-225f17f18bc4.svg" alt="iG_{20}G_{11}+\omega_0\frac{G_{20}G_{11}}{i\omega_0}=0." /></p>
<p>所以 <img src="equations/inline-b4ea224489b4.svg" alt="\ell_1=(2\omega_0)^{-1}\operatorname{Re}K" align="middle" />，正是式 (5.62)。这里补写的逐项代入说明：右列的向量公式已经包含两项二次修正，不能再额外加一次平面修正。第3步中的 <img src="equations/inline-73199c0efe6d.svg" alt="g_{21}" align="middle" /> 表示该次坐标变换所在阶段的三次系数，并未假定它在消去二次项后保持不变。</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. 我们的代入 / 验证</strong>

<p>我们由原始 F,G 求 D(F,G)、D²(F,G)、D³(F,G)，解 Aq=iωq、Aᵀp=−iωp，并要求 ⟨p,q⟩=1。</p>

<strong>2. 我们的代入 / 验证</strong>

<p>我们保持原时间与特征向量归一化，采用 c_H=Re(G₂₁)/2；第一 Lyapunov 系数的其他正比例归一化不能混用数值。</p>

<details><summary><strong>具体数学说明：8.3 的完整计算</strong></summary>
<h6>文献与本模型的对应</h6>
<p>我们引用的是 *<em>Y. A. Kuznetsov, </em>Elements of Applied Bifurcation Theory<em>, 2nd edition, Springer, 1998</em>*。书中的符号是一般系统的符号，不会直接出现本模型的 <img src="equations/inline-b5b0f46b647c.svg" alt="r,k,\alpha,m,\beta,e,d" align="middle">。</p>
<table><tbody><tr><td>阅读位置</td><td>本页怎样使用</td></tr><tr><td>§5.1.1，p. 152 起</td><td>确认临界空间及中心流形；对应 8.1 的一个零特征值且 <img src="equations/inline-35722fd8ef50.svg" alt="T\ne0" align="middle"></td></tr><tr><td>§5.4，p. 165 起</td><td>展开不变性方程；对应 <img src="equations/inline-97831822eda4.svg" alt="h'h=\Phi(u,h)" align="middle"> 的系数计算</td></tr><tr><td>§§3.4–3.5，pp. 86–103</td><td>从局部正规形解释振幅与临界稳定性</td></tr><tr><td>§5.4.2，式 (5.62)，p. 178</td><td>用原向量场的二、三阶导数计算 Hopf 系数</td></tr></tbody></table>
<p>章节与页码按 <strong>1998 年第二版</strong>；<a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf">本页所读第二版原文</a> 可用于核对。双零三重根的具体回归映射计算见报告自己的证明与 8.5，不能只凭引用中心流形定理就跳过。</p>
<h6>步骤一：平移到临界平衡点</h6>
<p>设 <img src="equations/inline-515ea7a7e40f.svg" alt="E=(X,Y)" align="middle"> 为满足 <img src="equations/inline-6bfc39666ca1.svg" alt="T=0,D\gt 0" align="middle"> 的共存点，<img src="equations/inline-b75fb3fc1b2d.svg" alt="\xi=(x-X,y-Y)^{\mathsf T}" align="middle">。将原向量场记为 <img src="equations/inline-c19f6c0d7c77.svg" alt="\mathcal F=(F,G)^{\mathsf T}" align="middle">，并在 <img src="equations/inline-a9f51566bd67.svg" alt="E" align="middle"> 展开：</p>
<p><img src="equations/math-6bab50b49eea.svg" alt="\dot\xi=A\xi+\frac12\mathcal B(\xi,\xi) +\frac16\mathcal C(\xi,\xi,\xi)+O(\|\xi\|^4), \qquad A=J(E)."></p>
<p>这里 <img src="equations/inline-2ad9ee523b5e.svg" alt="\mathcal B,\mathcal C" align="middle"> 直接由原方程的导数组成：</p>
<p><img src="equations/math-df3de2df28fc.svg" alt="\mathcal B_i(a,b)=\sum_{j,k=1}^{2} \frac{\partial^2\mathcal F_i}{\partial\xi_j\partial\xi_k}(E)a_jb_k,"></p>
<p><img src="equations/math-aae4a63e9659.svg" alt="\mathcal C_i(a,b,c)=\sum_{j,k,l=1}^{2} \frac{\partial^3\mathcal F_i}{\partial\xi_j\partial\xi_k\partial\xi_l}(E)a_jb_kc_"></p>
<p>注意：因子 <code>1/2</code> 和 <code>1/6</code> 已经写在 Taylor 展开外面，不要再次放进导数张量。</p>
<h6>步骤二：固定特征向量的归一化</h6>
<p>取 <img src="equations/inline-d52503f50a8b.svg" alt="\omega=\sqrt D" align="middle">，解</p>
<p><img src="equations/math-d74006602dc2.svg" alt="Aq=i\omega q,\qquad A^{\mathsf T}p=-i\omega p, \qquad \bar p^{\mathsf T}q=1."></p>
<p>报告还固定 <img src="equations/inline-dc9cc7d952ba.svg" alt="q_1=1" align="middle">。由于本模型共存点处 <img src="equations/inline-3e371e64d24c.svg" alt="A_{12}\ne0" align="middle">，临界特征向量的第一分量不会为零，可以这样选择。复内积约定为 <img src="equations/inline-e4d9d1c7ae10.svg" alt="\langle p,v\rangle=\bar p^{\mathsf T}v" align="middle">。</p>
<h6>步骤三：计算二阶修正，再计算三阶系数</h6>
<p>定义</p>
<p><img src="equations/math-588fba8e3bc4.svg" alt="h_{11}=-A^{-1}\mathcal B(q,\bar q), \qquad h_{20}=(2i\omega I-A)^{-1}\mathcal B(q,q)."></p>
<p>这两个逆矩阵存在，因为 <img src="equations/inline-559aead08264.svg" alt="A" align="middle"> 的特征值是 <img src="equations/inline-14fdc68e40e2.svg" alt="\pm i\omega" align="middle">，<img src="equations/inline-1dc58681cf91.svg" alt="\omega\gt 0" align="middle">。然后</p>
<p><img src="equations/math-d7c04abbe729.svg" alt="\begin{aligned} G_{21}=\big\langle p,\;&amp;\mathcal C(q,q,\bar q) +2\mathcal B(q,h_{11})\\ &amp;+\mathcal B(\bar q,h_{2"></p>
<p>这把书中式 (5.62) 的三个张量项分开，便于检查每一步。</p>
<h6>步骤四：保持原时间与同一振幅约定</h6>
<p>本页使用</p>
<p><img src="equations/math-d66c2e6f8c2b.svg" alt="\boxed{c_H=\frac12\operatorname{Re}G_{21},\qquad \rho=|w_H|.}"></p>
<p>Kuznetsov 式 (5.62) 中的第一 Lyapunov 系数满足</p>
<p><img src="equations/math-92463e5df041.svg" alt="\ell_1=\frac{1}{2\omega}\operatorname{Re}G_{21} =\frac{c_H}{\omega}."></p>
<p>若改用实振幅 <img src="equations/inline-a5b0c7b7c130.svg" alt="R=2\rho" align="middle">，则其三次系数为 <img src="equations/inline-fc46d46339db.svg" alt="c_R=c_H/4" align="middle">。这些系数<strong>数值可能不同，但符号相同</strong>。这里保留原时间，以报告的 <img src="equations/inline-8c1032a0ed66.svg" alt="c_H" align="middle"> 为准；比较其他文献或软件时必须同时核对特征向量、振幅和时间约定。</p>
<p>8.4 将这些步骤实际代入一个精确参数例子，而不是只列公式。</p>
</details>

</td>
</tr></tbody>
</table>

### 8.4 · 完整代入一个临界算例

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

<p>在本模型 (X,Y)=(1/5,6/25) 处，T=0、D=7/5，全部投影得到 c_H=−1525/168&lt;0。</p>

<strong>2. 我们的代入 / 验证</strong>

<p>对原方程逐项求高阶导，使用报告的 SymPy 脚本独立核对中间向量与 c_H；全部细节放在本行右栏展开。</p>

<details><summary><strong>具体数学说明：8.4 的完整计算</strong></summary>
<p>取报告 v9 的 Theorem 3.5(i) 参数：</p>
<p><img src="equations/math-687e72a851d7.svg" alt="(r,k,\alpha,m,\beta,e,d) =\left(1,1,10,\frac{24}{5},\frac6{25},1,2\right)."></p>
<p>共存点为 <img src="equations/inline-a8bd2b3e8c8a.svg" alt="E=(1/5,6/25)" align="middle">。代入原方程可得 <img src="equations/inline-0441f03156c9.svg" alt="F(E)=G(E)=0" align="middle">，且</p>
<p><img src="equations/math-28c392ccb5dc.svg" alt="A=\begin{pmatrix}1&amp;-1\\12/5&amp;-1\end{pmatrix}, \qquad T=0, \qquad D=\frac75, \qquad \omega=\frac{\sqrt{35}}5."></p>
<h6>1. 特征向量</h6>
<p>满足 8.3 约定的一个选择是</p>
<p><img src="equations/math-ec8266acd727.svg" alt="q=\begin{pmatrix}1\\1-i\omega\end{pmatrix}, \qquad p=\begin{pmatrix}\frac12+\frac{i}{2\omega}\\-\frac{i}{2\omega}\end{pm"></p>
<p>可以直接验证 <img src="equations/inline-e7b06c0eebe8.svg" alt="Aq=i\omega q" align="middle">、<img src="equations/inline-b1a306e7fbfd.svg" alt="A^{\mathsf T}p=-i\omega p" align="middle"> 和 <img src="equations/inline-91d08281da57.svg" alt="\bar p^{\mathsf T}q=1" align="middle">。</p>
<h6>2. 二、三阶导数</h6>
<p>以下导数均在 <img src="equations/inline-a9f51566bd67.svg" alt="E" align="middle"> 计算。分成两个小表，避免把七个导数挤在同一行。</p>
<table><tbody><tr><td>分量</td><td>二阶导数：<code>xx</code></td><td><code>xy</code></td><td><code>yy</code></td></tr><tr><td><img src="equations/inline-f67ab10ad4e4.svg" alt="F" align="middle"></td><td><code>6</code></td><td><code>-5</code></td><td><code>25/6</code></td></tr><tr><td><img src="equations/inline-333e0a1e2781.svg" alt="G" align="middle"></td><td><code>0</code></td><td><code>5</code></td><td><code>-25/6</code></td></tr></tbody></table>
<table><tbody><tr><td>分量</td><td>三阶导数：<code>xxx</code></td><td><code>xxy</code></td><td><code>xyy</code></td><td><code>yyy</code></td></tr><tr><td><img src="equations/inline-f67ab10ad4e4.svg" alt="F" align="middle"></td><td><code>-60</code></td><td><code>0</code></td><td><code>125/6</code></td><td><code>-625/24</code></td></tr><tr><td><img src="equations/inline-333e0a1e2781.svg" alt="G" align="middle"></td><td><code>0</code></td><td><code>0</code></td><td><code>-125/6</code></td><td><code>625/24</code></td></tr></tbody></table>
<p>混合偏导对调次序后相等。例如</p>
<p><img src="equations/math-8223924e5945.svg" alt="\mathcal B_F(a,b) =6a_1b_1-5(a_1b_2+a_2b_1)+\frac{25}{6}a_2b_2."></p>
<p>张量的其他分量用同样方法从表中组装。</p>
<h6>3. 二阶修正</h6>
<p>代入矩阵与张量，得到</p>
<p><img src="equations/math-94d6bfdda806.svg" alt="h_{11}=\begin{pmatrix}30/7\\72/7\end{pmatrix},"></p>
<p><img src="equations/math-821f7a8f166b.svg" alt="h_{20}=\frac1{21} \begin{pmatrix}110+8i\sqrt{35}\\103-29i\sqrt{35}\end{pmatrix}."></p>
<h6>4. 三阶系数与结论</h6>
<p>将上面两向量放入 8.3 的三个张量项：</p>
<p><img src="equations/math-684f84c870fd.svg" alt="G_{21}=-\frac{1525}{84}-i\frac{1513\sqrt{35}}{588}."></p>
<p>因此</p>
<p><img src="equations/math-2b9fd6802788.svg" alt="\boxed{c_H=-\frac{1525}{168}&lt;0.}"></p>
<p>虽然线性特征值为纯虚数，非线性振幅仍然衰减。因此<strong>固定在这一临界参数时，平衡点是局部渐近稳定的弱焦点</strong>。关于穿过临界参数后的周期轨道，另外需要 P9 的横截性检查。</p>
<h6>复算</h6>
<p><a href="verify_nonlinear_terms.py">verify_nonlinear_terms.py</a> 从原始 <code>F,G</code> 自动求导，使用精确有理数与根式，验证特征向量、<img src="equations/inline-2060c4be4c66.svg" alt="h_{11}" align="middle">、<img src="equations/inline-254046d03320.svg" alt="h_{20}" align="middle">、<img src="equations/inline-1a6e2a52de2b.svg" alt="G_{21}" align="middle"> 和 <img src="equations/inline-8c1032a0ed66.svg" alt="c_H" align="middle">。装有 SymPy 的 Python 环境中，在本目录运行：</p>
<pre><code>
python verify_nonlinear_terms.py
</code></pre>
<p>同一脚本还验证 8.5 的加权展开恒等式。代数检查对应上述计算；局部动力学结论的理由仍是正文中的不变流形、正规形与回归映射论证。</p>
</details>

</td>
</tr></tbody>
</table>

### 8.5 · 单独处理两个特征值都为零

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>García–Giacomini–Grau：逆积分因子与回归映射。</strong> 展开 Theorem2 的变分方程证明、论文三次系统的具体算例，以及右列所需的缺陷积分适配。</p>
<p><a href="https://arxiv.org/abs/0710.3238v1">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>本节实际调查的两处原文。</strong> 双零线性部分的区分来自 Kuznetsov（1998），§8.4.1，式 (8.29)–(8.39)，pp.315–317；回归映射与散度的关系采用 García、Giacomini、Grau，<em>The inverse integrating factor and the Poincaré map</em>，<a href="https://arxiv.org/abs/0710.3238v1">作者预印本</a>，Definition 1、Theorem 2、§2 的证明以及§3 Example 1，式 (1)–(7)、(18)–(20)。下面展示他们的实际恒等式及推导，再说明右列如何使用带余项的版本。论文没有研究我们的三重捕食平衡点。</p>
<h4>1. 先确认为什么普通一维约化不适用</h4>
<p>Kuznetsov 对双零点要求 <img src="equations/inline-f88a40746d62.svg" alt="\operatorname{tr}A_0=\det A_0=0" align="middle" /> 且 <img src="equations/inline-eb567118bcf6.svg" alt="A_0\ne0" align="middle" />。由 Cayley–Hamilton 有 <img src="equations/inline-5747b8a9468e.svg" alt="A_0^2=0" align="middle" />。选 <img src="equations/inline-c9e3429f4424.svg" alt="A_0v_0=0" align="middle" />、<img src="equations/inline-60ea77231f2e.svg" alt="A_0v_1=v_0" align="middle" />，在 Jordan 坐标中得到</p>
<p><img src="equations/math-bde532c2ce64.svg" alt="\dot u=v+O(\|(u,v)\|^2),\qquad\dot v=O(\|(u,v)\|^2)." /></p>
<p>两个方向都处于中心空间，已没有可除的非零横向特征值。书中继续计算二次项以检验普通 BT；若该二次项也消失，就需要更高阶局部计算。这正是右列三重双零情形的任务。</p>
<p><strong>对原文 BT 正规形补出的外流扇区计算。</strong> 临界参数下，原文 <img src="equations/inline-23d6f9b37783.svg" alt="s=-1" align="middle" /> 的方程是 <img src="equations/inline-b4b39c915f2b.svg" alt="\dot u=v" align="middle" />、<img src="equations/inline-f27a1dac1c2c.svg" alt="\dot v=u^2-uv" align="middle" />。在 <img src="equations/inline-db7dd4e33fa2.svg" alt="u&gt;0" align="middle" /> 的曲线 <img src="equations/inline-ebdac088b440.svg" alt="v=cu^{3/2}" align="middle" /> 上，</p>
<p><img src="equations/math-8fa4a27d4ed8.svg" alt="\frac d{dt}(v-cu^{3/2})=\left(1-\frac32c^2\right)u^2-cu^{5/2}." /></p>
<p>选 <img src="equations/inline-af18562042eb.svg" alt="c_-=1/2,c_+=1" align="middle" />。充分小的 <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" /> 下，向量场在下边界向上、上边界向下。所得外流扇区内 <img src="equations/inline-7ef2d154c1cd.svg" alt="\dot u\ge u^{3/2}/2&gt;0" align="middle" />，因此任意接近原点的初值都能离开一个固定邻域。三次余项在此扇区上仍为更高阶。这给出右列二重根论证在原文正规形上的具体对应；下面的回归映射论证处理另一种三次退化。</p>
<h4>2. 回归映射论文研究什么对象？</h4>
<p>该文式 (1) 研究解析平面场</p>
<p><img src="equations/math-5a479c740347.svg" alt="\mathcal X=P(x,y)\partial_x+Q(x,y)\partial_y,\qquad\operatorname{div}\mathcal X=P_x+Q_y." /></p>
<p>Definition 1 的逆积分因子满足实际偏微分方程</p>
<p><img src="equations/math-122dc3ab82ca.svg" alt="\mathcal XV=V\operatorname{div}\mathcal X." /></p>
<p>沿轨道 <img src="equations/inline-83ebedd9f5d0.svg" alt="\phi(t;p)" align="middle" />，链式法则给出</p>
<p><img src="equations/math-843c20b1e5d0.svg" alt="\frac d{dt}V(\phi(t;p))=V(\phi(t;p))\operatorname{div}\mathcal X(\phi(t;p))." /></p>
<p>解这个标量线性方程便得论文式 (3)：</p>
<p><img src="equations/math-6232cc2bd25d.svg" alt="V(\phi(t;p))=V(p)\exp\left[\int_0^t\operatorname{div}\mathcal X(\phi(s;p))\,ds\right]." /></p>
<p>这是把一个二元函数沿流的变化，联系到散度积分的第一步。</p>
<h4>3. 作者怎样把平面流变成横截面映射？</h4>
<p>在一段无平衡点的轨道旁取纵向坐标 <img src="equations/inline-043a718774c5.svg" alt="s" align="middle" /> 和横向坐标 <img src="equations/inline-1b16b1df538b.svg" alt="n" align="middle" />。式 (4) 为 <img src="equations/inline-85f95c189637.svg" alt="\dot n=N(s,n),\dot s=S(s,n)" align="middle" />，因 <img src="equations/inline-e98a8d549f06.svg" alt="S\ne0" align="middle" /> 可写</p>
<p><img src="equations/math-3dc7f9484575.svg" alt="\frac{dn}{ds}=F(s,n)=\frac{N(s,n)}{S(s,n)}." /></p>
<p>令 <img src="equations/inline-d588e4003ac5.svg" alt="\Psi(s;\sigma)" align="middle" /> 满足 <img src="equations/inline-69af6b29f46c.svg" alt="\Psi(0;\sigma)=\sigma" align="middle" />。从截面 <img src="equations/inline-b10f271a7654.svg" alt="s=0" align="middle" /> 到 <img src="equations/inline-d8145008250d.svg" alt="s=L" align="middle" /> 的映射是 <img src="equations/inline-568088ed9570.svg" alt="\Pi(\sigma)=\Psi(L;\sigma)" align="middle" />。变换后的逆积分因子 <img src="equations/inline-60cd197d59c0.svg" alt="\widetilde V" align="middle" /> 满足论文式 (6)：</p>
<p><img src="equations/math-4190d9f45698.svg" alt="\widetilde V_s+F\widetilde V_n=F_n\widetilde V." /></p>
<p>注意这是在轨道的正则部分建立的关系；它不直接把幂零奇点判为稳定。</p>
<h4>4. Theorem 2 的证明：把两条线性方程作比较</h4>
<p>对 <img src="equations/inline-490f861539ba.svg" alt="\Psi_s=F(s,\Psi)" align="middle" /> 关于初始值 <img src="equations/inline-9c3245dfb4ac.svg" alt="\sigma" align="middle" /> 求导，设 <img src="equations/inline-e28c3d157f7c.svg" alt="J=\partial_\sigma\Psi" align="middle" />：</p>
<p><img src="equations/math-4d03f7578306.svg" alt="J_s=F_n(s,\Psi)J,\qquad J(0;\sigma)=1,\qquad J(s;\sigma)=\exp\int_0^sF_n(\eta,\Psi(\eta;\sigma))d\eta." /></p>
<p>同时，对 <img src="equations/inline-31415f13abd0.svg" alt="\widetilde V(s,\Psi(s;\sigma))" align="middle" /> 沿该解求导：</p>
<p><img src="equations/math-61ce4dff0f0c.svg" alt="\frac d{ds}\widetilde V(s,\Psi)=\widetilde V_s+F\widetilde V_n=F_n(s,\Psi)\widetilde V(s,\Psi)." /></p>
<p>两者满足相同线性方程，所以</p>
<p><img src="equations/math-e168ea32b113.svg" alt="\widetilde V(s,\Psi(s;\sigma))=\widetilde V(0,\sigma)J(s;\sigma)." /></p>
<p>取 <img src="equations/inline-d8145008250d.svg" alt="s=L" align="middle" /> 就得到式 (7)：</p>
<p><img src="equations/math-667a90e4e459.svg" alt="\widetilde V(L,\Pi(\sigma))=\widetilde V(0,\sigma)\Pi&#x27;(\sigma)." /></p>
<p>这段是论文实际证明的主要计算，不是只援引“Poincaré 映射”。</p>
<h4>5. 论文的具体算例怎样使用这个关系？</h4>
<p>§3 Example 1 的三次系统，取其中允许的 <img src="equations/inline-232de95e8a0f.svg" alt="m_1=-2,m_2=1" align="middle" />，并设 <img src="equations/inline-2ce388b15947.svg" alt="\lambda\ne0" align="middle" />，可整理为</p>
<p><img src="equations/math-e6829a92d7b2.svg" alt="\begin{aligned}\dot x&amp;=\lambda x(1-2R^2)-y(1-R^2),\\\dot y&amp;=x(1-R^2)+\lambda y(1-2R^2),\qquad R^2=x^2+y^2.\end{aligned}" /></p>
<p>这是原文参数族的一个明确成员；以下极坐标化为补充计算。原文式 (19) 的逆积分因子成为</p>
<p><img src="equations/math-1aff58ede24a.svg" alt="V=R^2(1-2R^2)." /></p>
<p>直接求导有 <img src="equations/inline-6dcb82316db6.svg" alt="\operatorname{div}\mathcal X=2\lambda-8\lambda R^2" align="middle" />，而</p>
<p><img src="equations/math-c73033b577b6.svg" alt="\mathcal XV=(2R-8R^3)\lambda R(1-2R^2)=(2\lambda-8\lambda R^2)V." /></p>
<p>因此它确实满足定义。极坐标给出 <img src="equations/inline-ec5f764e17c0.svg" alt="\dot R=\lambda R(1-2R^2)" align="middle" />、<img src="equations/inline-0253d8a54c13.svg" alt="\dot\theta=1-R^2" align="middle" />。非零周期轨道为 <img src="equations/inline-4a70212974e4.svg" alt="R=1/\sqrt2" align="middle" />，角速度 <img src="equations/inline-d939926f0544.svg" alt="1/2" align="middle" />，周期 <img src="equations/inline-4d0062b0bc02.svg" alt="4\pi" align="middle" />。径向导数在该圆上等于 <img src="equations/inline-91eb61cb9bbc.svg" alt="-2\lambda" align="middle" />，所以一圈横向乘子为</p>
<p><img src="equations/math-70f8bd8fb995.svg" alt="\Pi&#x27;(0)=e^{-2\lambda\,4\pi}=e^{-8\pi\lambda}." /></p>
<p>它与原文 Example 1 的 <img src="equations/inline-f4b93c97a77b.svg" alt="\beta_1=-2\lambda T" align="middle" /> 一致：<img src="equations/inline-a434656608f3.svg" alt="\lambda&gt;0" align="middle" /> 时吸引，<img src="equations/inline-de9795f4cefa.svg" alt="\lambda&lt;0" align="middle" /> 时排斥。</p>
<h4>5a. 推出论文算例的隐式回归映射</h4>
<p>仍取 <img src="equations/inline-232de95e8a0f.svg" alt="m_1=-2,m_2=1" align="middle" />，原文的截面坐标是 <img src="equations/inline-9f4f35aa7a72.svg" alt="\sigma=1-\sqrt2R" align="middle" />，周期轨道对应 <img src="equations/inline-387b5b6861ac.svg" alt="\sigma=0" align="middle" />。在它内侧，<img src="equations/inline-b03673736d75.svg" alt="0&lt;\sigma&lt;1" align="middle" />。径向方程除以角向方程得到</p>
<p><img src="equations/math-b4edc302f7ca.svg" alt="\frac{dR}{d\theta}=\frac{\lambda R(1-2R^2)}{1-R^2},\qquad\frac{1-R^2}{R(1-2R^2)}=\frac1R+\frac{R}{1-2R^2}." /></p>
<p>令起点半径为 <img src="equations/inline-9eb12de9c970.svg" alt="R_0" align="middle" />、返回半径为 <img src="equations/inline-8996cf56d8c9.svg" alt="R_1" align="middle" />，沿一周正向旋转积分：</p>
<p><img src="equations/math-6fa65b629d56.svg" alt="\log\frac{R_1}{R_0}-\frac14\log\frac{1-2R_1^2}{1-2R_0^2}=2\pi\lambda." /></p>
<p>代入 <img src="equations/inline-96d68f671f81.svg" alt="R_0=(1-\sigma)/\sqrt2" align="middle" /> 与 <img src="equations/inline-e980a7097dc9.svg" alt="R_1=(1-\Pi(\sigma))/\sqrt2" align="middle" />，取指数后得到原文式 (20) 在周期轨道内侧的实数形式：</p>
<p><img src="equations/math-f7084c7313bf.svg" alt="\frac{(1-\Pi(\sigma))^2}{\sqrt{\Pi(\sigma)(2-\Pi(\sigma))}}=e^{4\pi\lambda}\frac{(1-\sigma)^2}{\sqrt{\sigma(2-\sigma)}}." /></p>
<p>当 <img src="equations/inline-9a07a11daa25.svg" alt="\sigma\downarrow0" align="middle" />，两侧主项均为负二分之一次幂，于是 <img src="equations/inline-407b266a8daf.svg" alt="\Pi(\sigma)/\sigma\to e^{-8\pi\lambda}" align="middle" />。这通过直接积分再次得到回归乘子，是对论文实际隐式映射的补充推导，不是我们捕食模型的回归公式。</p>
<h4>6. 右列为什么需要一个含缺陷项的恒等式？</h4>
<p>我们的辅助多项式不满足精确的 <img src="equations/inline-46605777e79e.svg" alt="\mathcal XV=V\operatorname{div}\mathcal X" align="middle" />。因此保留缺陷</p>
<p><img src="equations/math-1225acc06c77.svg" alt="D_V=\frac{\mathcal XV}{V}-\operatorname{div}\mathcal X." /></p>
<p>沿一圈积分仍有完全精确的链式法则关系</p>
<p><img src="equations/math-5d8d344a24f2.svg" alt="\log\frac{V(\text{return})}{V(\text{start})}=\int\operatorname{div}\mathcal X\,dt+\int D_V\,dt." /></p>
<p>再结合平面流的截面导数公式，若截面为 <img src="equations/inline-6abb94c3b744.svg" alt="u=0,w&gt;0" align="middle" />、法向速度为 <img src="equations/inline-b777f5f6e9b2.svg" alt="\dot u=w" align="middle" />，得到</p>
<p><img src="equations/math-4fb3256635e4.svg" alt="\Pi&#x27;(w)=\frac{w}{\Pi(w)}\exp\int\operatorname{div}\mathcal X\,dt." /></p>
<p>右列构造 <img src="equations/inline-b73c6df9c383.svg" alt="V(0,w)=w^2" align="middle" />，故以上两式合并为</p>
<p><img src="equations/math-974e7965e1c0.svg" alt="\Pi&#x27;(w)=\frac{\Pi(w)}w e^{-I(w)},\qquad I(w)=\int D_V\,dt." /></p>
<p>这一步是对论文“函数沿流的变化与截面导数比较”的适配推导，不是把我们的 <img src="equations/inline-de5a6f78116e.svg" alt="V" align="middle" /> 误称为精确逆积分因子。</p>
<h4>7. 还必须由本模型完成哪些计算？</h4>
<p>需要证明小轨道确实能够绕一圈、<img src="equations/inline-2bc3e7cc8d14.svg" alt="\Pi(w)/w\to1" align="middle" />、以及 <img src="equations/inline-5a3e54420175.svg" alt="I(w)&gt;0" align="middle" />。只有这些事实都建立后，才能得到</p>
<p><img src="equations/math-4a1733c9a405.svg" alt="\frac d{dw}\log\frac{\Pi(w)}w=\frac{e^{-I(w)}-1}{w}&lt;0,\qquad0&lt;\Pi(w)&lt;w." /></p>
<p>因此右列保留加权展开、正定四次式、辅助系数、角速度及余项估计的全部计算。原文提供可核查的回归导数机制；我们三重双零点的最终收缩符号由这些额外计算给出。</p>

</details>
</td>
<td width="50%" valign="top">


<strong>1. 我们的代入 / 验证</strong>

<p>在 D=T=0 时，二重根保留非零二次项，可构造外流扇区，故平衡点不稳定；三重根则须单独使用下面的加权回归映射计算。</p>

<strong>2. 我们的代入 / 验证</strong>

<p>对三重根、双零特征值情形，正的缺陷积分使每次充分小的返回都收缩，从而证明幂零焦点局部渐近稳定。</p>

<details><summary><strong>具体数学说明：8.5 的完整计算</strong></summary>
<p>本节处理 <img src="equations/inline-31168bc0570e.svg" alt="D=T=0" align="middle">。因为 <img src="equations/inline-af642b5c5d18.svg" alt="F_y(E)\ne0" align="middle">，Jacobian 是非零的幂零矩阵；两个特征值都为零并不意味着整个 Jacobian 是零矩阵。8.1 中除以 <img src="equations/inline-e632b7095b0b.svg" alt="T" align="middle"> 的公式在这里不能使用。</p>
<h6>A. 二重根：构造向外的扇区</h6>
<p>继续使用 <img src="equations/inline-63d7574469f1.svg" alt="u=x-z,w=F(x,y)" align="middle">，有</p>
<p><img src="equations/math-a6fb862301d1.svg" alt="\dot u=w, \qquad \dot w=b_2u^2+O(|u|^3+|uw|+w^2),"></p>
<p><img src="equations/math-9b4067d4d08f.svg" alt="b_2=-\frac{d\theta P''(z)}2\ne0."></p>
<p>如有需要同时反射 <img src="equations/inline-9fcea40b24e6.svg" alt="(u,w)\mapsto(-u,-w)" align="middle">，即可令 <img src="equations/inline-0c6f2417350d.svg" alt="b_2\gt 0" align="middle">，且仍有 <img src="equations/inline-b777f5f6e9b2.svg" alt="\dot u=w" align="middle">。在曲线 <img src="equations/inline-93fe12139bdb.svg" alt="w=c u^{3/2}" align="middle">、<img src="equations/inline-eb5a30afeb53.svg" alt="u\gt 0" align="middle"> 上，计算</p>
<p><img src="equations/math-b77fd85e42cb.svg" alt="\frac{d}{dt}\left(w-c u^{3/2}\right) =\left(b_2-\frac32c^2\right)u^2+o(u^2)."></p>
<p>选取</p>
<p><img src="equations/math-84bf06e94429.svg" alt="0&lt;c_-&lt;\sqrt{2b_2/3}&lt;c_+."></p>
<p>在下边界 <img src="equations/inline-f6f7088e06ee.svg" alt="w=c_-u^{3/2}" align="middle">，向量场指向其上方；在上边界 <img src="equations/inline-2c024c25d5da.svg" alt="w=c_+u^{3/2}" align="middle">，指向其下方。因此两条曲线夹出的窄楔形在局部把轨迹向右导出。楔内有 <img src="equations/inline-5d1137f4e3a0.svg" alt="\dot u\ge c_-u^{3/2}\gt 0" align="middle">，任意靠近原点的这类初值都会离开一个固定的小邻域。</p>
<p>这证明双零二重平衡点也不稳定。结合 8.1，便覆盖“每个二重共存平衡点都不稳定”的全部情况。</p>
<h6>B. 三重根：先写出真正需要的非线性项</h6>
<p>令</p>
<p><img src="equations/math-23aa02ea0754.svg" alt="\zeta=\frac{s}{z},\qquad 0&lt;\zeta&lt;\frac13."></p>
<p>这只是证明中使用的参数比值，不替换原变量或时间。由 <img src="equations/inline-0410fa43b763.svg" alt="P(x)=a_f(x-z)^3" align="middle"> 与 <img src="equations/inline-e30c674dbe7d.svg" alt="T=0" align="middle"> 对比系数可得</p>
<p><img src="equations/math-db8a0c40c50c.svg" alt="\begin{aligned} a_f&amp;=\frac{m\zeta}{z^2},\qquad r=m(1-3\zeta),\\ \frac\beta e&amp;=z(1-\zeta),\qquad d=\frac{m\zeta}{"></p>
<p><img src="equations/math-f67aa58b02ad.svg" alt="f(z+u)=m(1-\zeta)+\frac{m\zeta}{z}u-\frac{m\zeta}{z^2}u^2."></p>
<p>例如，<img src="equations/inline-082be3bb9e5f.svg" alt="r\gt 0" align="middle"> 正是 <img src="equations/inline-11902bb8a164.svg" alt="\zeta\lt 1/3" align="middle"> 的来源。</p>
<p>为完整复现展开，令 <img src="equations/inline-9167fc5bc9ba.svg" alt="x=z+u" align="middle">、<img src="equations/inline-2d3e67eb0d5e.svg" alt="H=f(x)-w/x" align="middle">。由 <img src="equations/inline-28c8edcc2add.svg" alt="w=F(x,y)" align="middle"> 可解出 <img src="equations/inline-086adae6f242.svg" alt="y=\beta H/(m-H)" align="middle">，从而</p>
<p><img src="equations/math-5c95af263b10.svg" alt="\Phi(u,w)=\left(xf'(x)+\frac wx\right)w -\frac{xH(m-H)}m\left(\frac{ex(m-H)}\beta-d\right)."></p>
<p>给 <code>u,w</code> 分别赋予权重 <code>1,2</code>，记 <img src="equations/inline-94b5b286ddd4.svg" alt="O_{\mathrm w}(n)" align="middle"> 为加权次数至少 <img src="equations/inline-1b16b1df538b.svg" alt="n" align="middle"> 的项。于是</p>
<p><img src="equations/math-1c007bc3b980.svg" alt="\dot w=-Au^3+Buw+\Phi_4(u,w)+O_{\mathrm w}(5),"></p>
<p><img src="equations/math-14aa886581d1.svg" alt="A=\frac{m^2\zeta^2}{z^2}, \qquad B=-\frac{m\zeta}{z(1-\zeta)},"></p>
<p><img src="equations/math-1664d52e2e5b.svg" alt="Mathematical formula"></p>
<p>加权次数只是组织 Taylor 项的方法；没有作时间无量纲化。</p>
<h6>C. 一个可检验的辅助恒等式</h6>
<p>因为 <img src="equations/inline-149c7bc75aac.svg" alt="B^2/A=1/(1-\zeta)^2\lt 9/4\lt 8" align="middle">，下面的四次加权形式严格正定：</p>
<p><img src="equations/math-baf28ad0fb39.svg" alt="\begin{aligned} Q&amp;=w^2-\frac B2u^2w+\frac A2u^4\\ &amp;=\left(w-\frac B4u^2\right)^2 +\frac{8A-B^2}{16}u^4. \end{ali"></p>
<p>取 <img src="equations/inline-201070a8ac04.svg" alt="V=Q+\eta_5u^5+\eta_{31}u^3w" align="middle">。为了列全计算，设 <img src="equations/inline-251c9e640a89.svg" alt="L=25\zeta^2-50\zeta+22" align="middle">，则可选择</p>
<p><img src="equations/math-a71e5bba2312.svg" alt="\eta_5=\frac{m^2\zeta^2(30\zeta^3-57\zeta^2+21\zeta+2)} {2z^3(1-\zeta)L},"></p>
<p><img src="equations/math-302cb01d1736.svg" alt="\eta_{31}=\frac{m\zeta(60\zeta^4-213\zeta^3+280\zeta^2-164\zeta+36)} {2z^2(1-\zeta)^2L}."></p>
<p>令 <img src="equations/inline-c17f8c2f7542.svg" alt="\mathcal X=(w,\Phi)" align="middle">，<img src="equations/inline-4ca3e05c8f4f.svg" alt="\mathcal XV" align="middle"> 表示沿该向量场求导。将上面多项式代入并配对次数，得到</p>
<p><img src="equations/math-0a4dfb07f865.svg" alt="\mathcal XV-(\operatorname{div}\mathcal X)V =\Lambda u^2Q+O_{\mathrm w}(7),"></p>
<p><img src="equations/math-af23433d286c.svg" alt="\boxed{\Lambda=\frac{m\zeta(15\zeta^2-27\zeta+10)}{z^2L}&gt;0.}"></p>
<p>在 <img src="equations/inline-16159cdd0136.svg" alt="0\lt \zeta\lt 1/3" align="middle"> 上，两个相关二次多项式都递减，到 <code>1/3</code> 时仍分别为 <code>8/3</code> 和 <code>73/9</code>，所以这里的分子、分母均为正。<a href="verify_nonlinear_terms.py">复算脚本</a> 精确检查五次项全部抵消、六次项恰为 <img src="equations/inline-36b27c9cc3ed.svg" alt="\Lambda u^2Q" align="middle">。</p>
<p><strong>这里没有声称 <img src="equations/inline-a91c6ff76f82.svg" alt="\dot V\lt 0" align="middle">。</strong> 使用的是带散度的恒等式，它用来判断一整圈后的回归量。</p>
<h6>D. 从恒等式到回归收缩</h6>
<p>写</p>
<p><img src="equations/math-108c60b6e6ff.svg" alt="u=R\cos\varphi,\qquad w=\sqrt A\,R^2\sin\varphi."></p>
<p>令 <img src="equations/inline-ebfd3d331951.svg" alt="C=\cos\varphi,S=\sin\varphi" align="middle">，对上式求导并代入主导场，可得</p>
<p><img src="equations/math-0d51425551d6.svg" alt="\frac{\dot\varphi}{R} =\frac{-\sqrt A(C^4+2S^2)+BC^2S}{C^2+2S^2}+O(R)."></p>
<p>分母为正；分子的负号对应二次型 <img src="equations/inline-22821d4c2270.svg" alt="\sqrt A(a^2+2b^2)-Bab" align="middle">，其中 <img src="equations/inline-d0b453fcac30.svg" alt="a=C^2,b=S" align="middle">。由 <img src="equations/inline-b8e948366837.svg" alt="B^2\lt 8A" align="middle">，这个二次型正定，因此角速度在足够小邻域内严格为负，轨迹持续绕转。同时 <img src="equations/inline-f3b1b5c99e6f.svg" alt="\dot R=O(R^2)" align="middle">，故一圈内 <img src="equations/inline-8c2574892063.svg" alt="R" align="middle"> 保持与初值同阶。</p>
<p>主导场在 <img src="equations/inline-08fe892449e5.svg" alt="(u,w,t)\mapsto(-u,w,-t)" align="middle"> 下可逆；其一圈回归没有首阶径向漂移。于是对正 <img src="equations/inline-50e721e49c01.svg" alt="w" align="middle"> 轴上的回归映射 <img src="equations/inline-77910d733722.svg" alt="\Pi(w)" align="middle">，有 <img src="equations/inline-2bc3e7cc8d14.svg" alt="\Pi(w)/w\to1" align="middle">。</p>
<p>一圈中 <img src="equations/inline-8c2574892063.svg" alt="R" align="middle"> 与初始 <img src="equations/inline-9eb12de9c970.svg" alt="R_0" align="middle"> 同阶，时间长度为 <img src="equations/inline-810a7170204c.svg" alt="O(1/R_0)" align="middle">，因此</p>
<p><img src="equations/math-c9db1c49b222.svg" alt="I=\int\left(\frac{\mathcal XV}{V}-\operatorname{div}\mathcal X\right)dt =\int\Lambda u^2\,dt+O(R_0^2)&gt;0"></p>
<p>对足够小的非零 <img src="equations/inline-9eb12de9c970.svg" alt="R_0" align="middle"> 成立：首项为正且为 <img src="equations/inline-9eb12de9c970.svg" alt="R_0" align="middle"> 阶。另一方面，<img src="equations/inline-b73c6df9c383.svg" alt="V(0,w)=w^2" align="middle">，所以</p>
<p><img src="equations/math-6edd87cd2ccf.svg" alt="\int\frac{\mathcal XV}{V}\,dt =2\log\frac{\Pi(w)}w."></p>
<p>平面回归映射的导数满足</p>
<p><img src="equations/math-6d28302dd857.svg" alt="\Pi'(w)=\frac{w}{\Pi(w)} \exp\left(\int\operatorname{div}\mathcal X\,dt\right) =\frac{\Pi(w)}w e^{-I}."></p>
<p>因此</p>
<p><img src="equations/math-3cbdb3e257c6.svg" alt="\frac{d}{dw}\log\frac{\Pi(w)}w =\frac{e^{-I}-1}{w}&lt;0."></p>
<p>结合 <img src="equations/inline-96f87f51e058.svg" alt="w\downarrow0" align="middle"> 时对数趋零，得到 <img src="equations/inline-03536a85b4d0.svg" alt="0\lt \Pi(w)\lt w" align="middle">：每一圈都更靠近平衡点。小圈之间的轨迹同样保持局部有界且趋近，故三重双零平衡点是<strong>局部渐近稳定的幂零焦点</strong>。</p>
<p>这补上 <img src="equations/inline-f04a8e6409d2.svg" alt="z=s+\beta/e" align="middle"> 的等号情形，只证明固定参数下的局部稳定性；报告并未据此完成该三重双零点的参数展开分类。</p>
<p>来源：报告 v9，Theorem 3.3(ii) 的证明，pp. 13–14。这里补列了展开式与辅助系数，便于逐项复算。</p>
<h5>参考文献与报告对应位置</h5>
<p>1. <strong>Kuznetsov, Y. A. (1998).</strong> <em>Elements of Applied Bifurcation Theory</em>, 2nd ed., Springer. <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf">第二版原文 PDF</a> · <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=98">第 3 章</a> · <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=173">第 5 章</a>。本页对照 §§3.4–3.5、5.1.1、5.4 和式 (5.62)。</p>
<p>2. <strong>Group 2, Report_Group2_v9.</strong> §3.2.3，Theorem 3.3(i)、(ii)、(v)；式 (3.13)、(3.14)、(3.28)、(3.32)、(3.33)；具体 Hopf 算例见 Theorem 3.5(i)。版本号很重要：旧版报告的定理编号不同。</p>
<p>3. <strong>MATH3082_Group_Presentation_v4, Slide 08.</strong> 本页正文对应该页的重根与纯虚特征值两部分；推导补充自报告 v9，并由本目录的 Python 脚本复算关键代数。</p>
<p><a href="../Detailed%20Explanation%20for%20Slide%2007/">回到 Slide 07</a> · <a href="../Detailed%20Explanation%20for%20Slide%2009/">继续到 Slide 09</a></p>
<p><strong>公式源码：</strong> <a href="equations/source.json">完整 LaTeX</a> · <a href="../scripts/render_equations.mjs">SVG 生成脚本</a>。展开笔记中的大公式使用矢量图显示。</p>
<p><strong>报告源码：</strong> <a href="../references/report-v9/Report_Group2_v9.tex">Report_Group2_v9.tex</a> · <a href="../references/README.md">材料来源与复算说明</a></p>
</details>

</td>
</tr></tbody>
</table>

