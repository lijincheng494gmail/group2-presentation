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

**每一步都从左往右对应。** 左列是调研的理论工作中真正使用的数学判据和计算流程；右列在同一行代入原始有量纲方程，给出我们得到的条件与系数。所有高阶推导在对应右栏直接展开。

### 8.1 · 重根处的中心流形

<table><thead><tr><th width="50%">左列：论文与专著的分析步骤</th><th width="50%">右列：原模型的对应计算</th></tr></thead><tbody>
<tr><td><strong>1. 文献中的步骤</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Kuznetsov §5.1：零特征值且横向特征值非零时，先确定中心子空间，再利用不变性方程构造中心流形。</p></td><td><strong>1. 我们的代入 / 验证</strong><p>在重根 z，P(z)=P′(z)=0，因而 D=0、谱为 0 与 T；当 T≠0 采用局部坐标 u=x−z、w=F(x,y)。</p></td></tr>
<tr><td><strong>2. 文献中的步骤</strong><p>中心方程的首个非零项决定临界方向：二次项的单侧排斥与三次项的双侧作用不同，横向 T 的符号仍需同时检查。</p></td><td><strong>2. 我们的代入 / 验证</strong><p>将原始 F、G 代入中心流形不变性方程；二重根的 u² 项导致非稳定，三重根的 u³ 项还需结合 T 的符号。</p><details><summary><strong>具体数学说明：8.1 的完整计算</strong></summary>
<h6>先明确原模型与符号</h6>
<p><img src="equations/math-22cf12f0d3ca.svg" alt="\begin{aligned} \dot x&amp;=F(x,y)=xf(x)-\frac{mxy}{\beta+y},\\ \dot y&amp;=G(x,y)=y\left(\frac{emx}{\beta+y}-d\right),\" /></p>
<p>所有参数为正。由 P5，共存点满足</p>
<p><img src="equations/math-10bc3ddf8ba3.svg" alt="P(X)=mX-\frac{d\beta}{e}-Xf(X)=0, \qquad Y=\frac{emX}{d}-\beta, \qquad s&lt;X&lt;k." /></p>
<p>在本节的重根处记 <code>X=z</code>，并设 <code>\theta=1-s/z\gt 0</code>。P7 的结果是</p>
<p><img src="equations/math-af6384277b12.svg" alt="T=zf'(z)-d\theta, \qquad D=d\theta P'(z)." /></p>
<p>重根条件 <code>P(z)=P'(z)=0</code> 给出</p>
<p><img src="equations/math-6616bd208503.svg" alt="m-f(z)=\frac{d\beta}{ez}, \qquad P'(z)=m-f(z)-zf'(z)=0." /></p>
<p>因此</p>
<p><img src="equations/math-f323bf894b8d.svg" alt="z^2f'(z)=\frac{d\beta}{e}, \qquad \boxed{T=\frac d z\left(s+\frac\beta e-z\right),\quad D=0.}" /></p>
<p>特征方程成为 <code>\lambda(\lambda-T)=0</code>。<strong>以下一维约化要求 <code>T\ne0</code></strong>：一个方向有零特征值，另一个方向仍然由非零特征值控制。对应 Kuznetsov 第 5 章的中心流形框架。</p>
<h6>为什么选取新的局部坐标？</h6>
<p>定义</p>
<p><img src="equations/math-34492cfb75ee.svg" alt="u=x-z,\qquad w=F(x,y)." /></p>
<p>因为</p>
<p><img src="equations/math-ff485e8250a8.svg" alt="F_y=-\frac{m\beta x}{(\beta+y)^2}&lt;0," /></p>
<p>这个变换在共存点附近可逆，而且第一条方程直接变成 <code>\dot u=w</code>。这只是局部坐标变换，没有改变时间。</p>
<p>设 <code>\dot w=\Phi(u,w)</code>。在 <code>w=0</code> 上，猎物零增长曲线为</p>
<p><img src="equations/math-306967d93590.svg" alt="Y_F(x)=\frac{\beta f(x)}{m-f(x)}." /></p>
<p>链式法则给出 <code>\dot w=F_xF+F_yG</code>，于是</p>
<p><img src="equations/math-3061791796d1.svg" alt="\Phi(u,0)=-q_{\mathrm{loc}}(z+u)P(z+u)," /></p>
<p><img src="equations/math-99f2196ba133.svg" alt="q_{\mathrm{loc}}(x)=\frac{emxY_F(x)}{(\beta+Y_F(x))^2}, \qquad q_{\mathrm{loc}}(z)=d\theta&gt;0." /></p>
<p>坐标变换后的线性矩阵为</p>
<p><img src="equations/math-fc33a77f03f2.svg" alt="\begin{pmatrix}0&amp;1\\0&amp;T\end{pmatrix}," /></p>
<p>所以 <code>\Phi_w(0,0)=T</code>。</p>
<h6>在中心流形上配对系数</h6>
<p>若重数为 <code>\ell=2</code> 或 <code>3</code>，写成</p>
<p><img src="equations/math-51ed406a62bd.svg" alt="P(z+u)=p_\ell u^\ell+O(u^{\ell+1}), \qquad p_\ell\ne0." /></p>
<p>取中心流形 <code>w=h(u)</code>，其中 <code>h(0)=h'(0)=0</code>。不变性要求</p>
<p><img src="equations/math-c5bd5a243178.svg" alt="h'(u)h(u)=\Phi(u,h(u))." /></p>
<p>当 <code>\ell=3</code> 时，二次项的系数方程先给出 <code>T h_2=0</code>，因此 <code>h_2=0</code>。两种重数都可继续写成 <code>h(u)=a_\ell u^\ell+O(u^{\ell+1})</code>。左侧起始阶数是 <code>2\ell-1\gt \ell</code>，右侧的 <code>u^\ell</code> 系数为</p>
<p><img src="equations/math-4740384482df.svg" alt="T a_\ell-d\theta p_\ell." /></p>
<p>令它为零，就得到报告 v9 的式 (3.28)：</p>
<p><img src="equations/math-15dee30ffe95.svg" alt="\boxed{\dot u=\frac{d\theta p_\ell}{T}u^\ell+O(u^{\ell+1}).}" /></p>
<h6>首项怎样决定稳定性？</h6>
<p><strong>二重根：</strong> <code>p_2=P''(z)/2\ne0</code>。约化式首项是 <code>a_2u^2</code>。当 <code>a_2\gt 0</code>，足够小的非零 <code>u</code> 都向增大的方向移动，一侧靠近零，另一侧离开零；<code>a_2\lt 0</code> 时左右相反。只要有一侧离开，就不是 Lyapunov 稳定平衡点。</p>
<p><strong>三重根：</strong> 首项系数为</p>
<p><img src="equations/math-02deb6e465c1.svg" alt="p_3=\frac{r\alpha}{k}&gt;0." /></p>
<p>当 <code>T\lt 0</code>，约化式形如 <code>\dot u=-c u^3+\cdots</code>，两侧都指向零；横向特征值也为负，所以局部渐近稳定。当 <code>T\gt 0</code>，约化式形如 <code>\dot u=c u^3+\cdots</code>，两侧离开零，横向方向也排斥。</p>
<p>由前面的迹公式，这恰好对应 <code>z\gt s+\beta/e</code> 与 <code>z\lt s+\beta/e</code>。<strong>等号不能代入含 <code>1/T</code> 的公式</strong>；8.5 单独处理。</p>
<p>来源：报告 v9，Theorem 3.3(ii)，式 (3.14)、(3.28) 及其证明。</p>
</details></td></tr>
</tbody></table>

### 8.2 · 纯虚特征值下的振幅

<table><thead><tr><th width="50%">左列：论文与专著的分析步骤</th><th width="50%">右列：原模型的对应计算</th></tr></thead><tbody>
<tr><td><strong>1. 文献中的步骤</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Kuznetsov §3 的 Hopf 分析先从 T=0、D&gt;0 的非零纯虚特征值出发，并给出临界振幅正规形。</p></td><td><strong>1. 我们的代入 / 验证</strong><p>我们用 λ²−Tλ+D=0，在临界点得到 λ=±i√D；以 ρ 为振荡幅度写 ρ̇=c_Hρ³+o(ρ³)。</p></td></tr>
<tr><td><strong>2. 文献中的步骤</strong><p>纯虚谱尚不足以证明非退化 Hopf：还要沿移动平衡分支检查特征值实部横截穿零，并求三次项系数。</p></td><td><strong>2. 我们的代入 / 验证</strong><p>固定临界参数时 c_H&lt;0 对应小幅衰减、c_H&gt;0 对应小幅增长；P9 再计算本模型沿 m 的总迹导数。</p><details><summary><strong>具体数学说明：8.2 的完整计算</strong></summary>
<p>当 <code>T=0,D\gt 0</code>，特征值为 <code>\pm i\omega</code>，其中 <code>\omega=\sqrt D\gt 0</code>。线性系统中的小扰动绕平衡点转动，没有线性增长或衰减。</p>
<p>但原系统还含二次、三次及更高阶项。经过局部正规形变换，令复振荡坐标为 <code>w_H</code>，并写 <code>\rho=|w_H|</code>，则在临界参数下</p>
<p><img src="equations/math-f279bfe93be0.svg" alt="\dot\rho=c_H\rho^3+O(\rho^5), \qquad \dot\varphi=\omega+O(\rho^2)." /></p>
<p>原模型在正平衡点附近是解析的，因此可以作这里所用的有限阶正规形变换。正文中较弱的写法 <code>\dot\rho=c_H\rho^3+o(\rho^3)</code> 已足够判断非零 <code>c_H</code> 的情况。</p>
<p>这两个方程分别回答两个问题：<code>\varphi</code> 描述绕转，<code>\rho</code> 描述靠近还是离开平衡点。<strong>绕转并不等于振幅保持不变。</strong></p>
<p>只看三次截断 <code>\dot\rho=c_H\rho^3</code>，分离变量得</p>
<p><img src="equations/math-ffe43ca975c2.svg" alt="\frac{1}{\rho(t)^2}=\frac{1}{\rho_0^2}-2c_H t." /></p>
<p>• <code>c_H\lt 0</code> 时振幅缓慢趋零，临界平衡点是吸引弱焦点。</p>
<p>• <code>c_H\gt 0</code> 时小振幅增大，平衡点是排斥弱焦点。上式只作局部说明，不能据此断言原种群会有限时间爆炸。</p>
<p>• <code>c_H=0</code> 时三次项没有结论。可能需要五次或更高阶项；这也不能直接说明它是中心。</p>
<p>这个模型是二维系统。出现一对纯虚特征值时，中心空间已经是整个二维平面；这里使用<strong>二维正规形</strong>，并非将状态空间降成一维。振幅方程只提取径向变化。</p>
<h6>怎样接到 P9？</h6>
<p>P8 先固定临界参数。若进一步改变参数 <code>\lambda</code>，需要沿移动平衡点计算</p>
<p><img src="equations/math-61c4593d2617.svg" alt="\sigma_\lambda=\frac12\widehat T'(\lambda_H), \qquad \Delta\lambda=\lambda-\lambda_H." /></p>
<p>原时间下的振幅方程成为</p>
<p>![\dot\rho=\rho\left\[\sigma_\lambda\Delta\lambda+c_H\rho^2 +O\!\left((\Delta\lambda)^2+|\Delta\lambda|\rho^2+\rho^4\right)\right\].](equations/math-bf2736bcb9f1.svg)</p>
<p>在可行平衡点、<code>D\gt 0</code> 的前提下，还要有 <code>\sigma_\lambda\ne0</code> 和 <code>c_H\ne0</code>，才能使用非退化 Hopf 分岔结论。小周期轨道所在的一侧满足</p>
<p><img src="equations/math-64ca98cf5467.svg" alt="\rho^2=-\frac{\sigma_\lambda\Delta\lambda}{c_H}+o(|\Delta\lambda|)&gt;0." /></p>
<p>因此“纯虚特征值”“临界点是吸引弱焦点”“沿某参数发生 Hopf 分岔”是三个有关联、但需分别检查的陈述。</p>
<p>来源：报告 v9，Theorem 3.3(i)、(v)，式 (3.31)–(3.33)；Kuznetsov (1998)，§§3.4–3.5。</p>
</details></td></tr>
</tbody></table>

### 8.3 · 把文献公式映射为可计算步骤

<table><thead><tr><th width="50%">左列：论文与专著的分析步骤</th><th width="50%">右列：原模型的对应计算</th></tr></thead><tbody>
<tr><td><strong>1. 文献中的步骤</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Kuznetsov §5.4 的投影法先计算 A、二阶双线性型 B、三阶三线性型 C，以及归一化左右特征向量 q、p。</p></td><td><strong>1. 我们的代入 / 验证</strong><p>我们由原始 F,G 求 D(F,G)、D²(F,G)、D³(F,G)，解 Aq=iωq、Aᵀp=−iωp，并要求 ⟨p,q⟩=1。</p></td></tr>
<tr><td><strong>2. 文献中的步骤</strong><p>第二步解 h₁₁=−A⁻¹B(q,q̄)、h₂₀=(2iωI−A)⁻¹B(q,q)，再投影 G₂₁=⟨p,C(q,q,q̄)+2B(q,h₁₁)+B(q̄,h₂₀)⟩。</p></td><td><strong>2. 我们的代入 / 验证</strong><p>我们保持原时间与特征向量归一化，采用 c_H=Re(G₂₁)/2；第一 Lyapunov 系数的其他正比例归一化不能混用数值。</p><details><summary><strong>具体数学说明：8.3 的完整计算</strong></summary>
<h6>文献与本模型的对应</h6>
<p>我们引用的是 *<em>Y. A. Kuznetsov, </em>Elements of Applied Bifurcation Theory<em>, 2nd edition, Springer, 1998</em>*。书中的符号是一般系统的符号，不会直接出现本模型的 <code>r,k,\alpha,m,\beta,e,d</code>。</p>
<table><tbody><tr><td>阅读位置</td><td>本页怎样使用</td></tr><tr><td>§5.1.1，p. 152 起</td><td>确认临界空间及中心流形；对应 8.1 的一个零特征值且 <code>T\ne0</code></td></tr><tr><td>§5.4，p. 165 起</td><td>展开不变性方程；对应 <code>h'h=\Phi(u,h)</code> 的系数计算</td></tr><tr><td>§§3.4–3.5，pp. 86–103</td><td>从局部正规形解释振幅与临界稳定性</td></tr><tr><td>§5.4.2，式 (5.62)，p. 178</td><td>用原向量场的二、三阶导数计算 Hopf 系数</td></tr></tbody></table>
<p>章节与页码按 <strong>1998 年第二版</strong>；<a href="https://link.springer.com/content/pdf/bfm:978-0-387-22710-8/1">Springer 的官方目录</a> 可用于核对。双零三重根的具体回归映射计算见报告自己的证明与 8.5，不能只凭引用中心流形定理就跳过。</p>
<h6>步骤一：平移到临界平衡点</h6>
<p>设 <code>E=(X,Y)</code> 为满足 <code>T=0,D\gt 0</code> 的共存点，<code>\xi=(x-X,y-Y)^{\mathsf T}</code>。将原向量场记为 <code>\mathcal F=(F,G)^{\mathsf T}</code>，并在 <code>E</code> 展开：</p>
<p><img src="equations/math-6bab50b49eea.svg" alt="\dot\xi=A\xi+\frac12\mathcal B(\xi,\xi) +\frac16\mathcal C(\xi,\xi,\xi)+O(\|\xi\|^4), \qquad A=J(E)." /></p>
<p>这里 <code>\mathcal B,\mathcal C</code> 直接由原方程的导数组成：</p>
<p><img src="equations/math-df3de2df28fc.svg" alt="\mathcal B_i(a,b)=\sum_{j,k=1}^{2} \frac{\partial^2\mathcal F_i}{\partial\xi_j\partial\xi_k}(E)a_jb_k," /></p>
<p><img src="equations/math-aae4a63e9659.svg" alt="\mathcal C_i(a,b,c)=\sum_{j,k,l=1}^{2} \frac{\partial^3\mathcal F_i}{\partial\xi_j\partial\xi_k\partial\xi_l}(E)a_jb_kc_" /></p>
<p>注意：因子 <code>1/2</code> 和 <code>1/6</code> 已经写在 Taylor 展开外面，不要再次放进导数张量。</p>
<h6>步骤二：固定特征向量的归一化</h6>
<p>取 <code>\omega=\sqrt D</code>，解</p>
<p><img src="equations/math-d74006602dc2.svg" alt="Aq=i\omega q,\qquad A^{\mathsf T}p=-i\omega p, \qquad \bar p^{\mathsf T}q=1." /></p>
<p>报告还固定 <code>q_1=1</code>。由于本模型共存点处 <code>A_{12}\ne0</code>，临界特征向量的第一分量不会为零，可以这样选择。复内积约定为 <code>\langle p,v\rangle=\bar p^{\mathsf T}v</code>。</p>
<h6>步骤三：计算二阶修正，再计算三阶系数</h6>
<p>定义</p>
<p><img src="equations/math-588fba8e3bc4.svg" alt="h_{11}=-A^{-1}\mathcal B(q,\bar q), \qquad h_{20}=(2i\omega I-A)^{-1}\mathcal B(q,q)." /></p>
<p>这两个逆矩阵存在，因为 <code>A</code> 的特征值是 <code>\pm i\omega</code>，<code>\omega\gt 0</code>。然后</p>
<p><img src="equations/math-d7c04abbe729.svg" alt="\begin{aligned} G_{21}=\big\langle p,\;&amp;\mathcal C(q,q,\bar q) +2\mathcal B(q,h_{11})\\ &amp;+\mathcal B(\bar q,h_{2" /></p>
<p>这把书中式 (5.62) 的三个张量项分开，便于检查每一步。</p>
<h6>步骤四：保持原时间与同一振幅约定</h6>
<p>本页使用</p>
<p><img src="equations/math-d66c2e6f8c2b.svg" alt="\boxed{c_H=\frac12\operatorname{Re}G_{21},\qquad \rho=|w_H|.}" /></p>
<p>Kuznetsov 式 (5.62) 中的第一 Lyapunov 系数满足</p>
<p><img src="equations/math-92463e5df041.svg" alt="\ell_1=\frac{1}{2\omega}\operatorname{Re}G_{21} =\frac{c_H}{\omega}." /></p>
<p>若改用实振幅 <code>R=2\rho</code>，则其三次系数为 <code>c_R=c_H/4</code>。这些系数<strong>数值可能不同，但符号相同</strong>。这里保留原时间，以报告的 <code>c_H</code> 为准；比较其他文献或软件时必须同时核对特征向量、振幅和时间约定。</p>
<p>8.4 将这些步骤实际代入一个精确参数例子，而不是只列公式。</p>
</details></td></tr>
</tbody></table>

### 8.4 · 完整代入一个临界算例

<table><thead><tr><th width="50%">左列：论文与专著的分析步骤</th><th width="50%">右列：原模型的对应计算</th></tr></thead><tbody>
<tr><td><strong>1. 文献中的步骤</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>Hopf 系数的研究性复算应列出临界平衡点、特征谱、p/q、B/C、二阶修正与最终投影，而非只给一个 c_H 符号。</p></td><td><strong>1. 我们的代入 / 验证</strong><p>在本模型 (X,Y)=(1/5,6/25) 处，T=0、D=7/5，全部投影得到 c_H=−1525/168&lt;0。</p></td></tr>
<tr><td><strong>2. 文献中的步骤</strong><p>同一时间尺度及 q₁=1、⟨p,q⟩=1 的约定必须贯穿符号推导与数值验证。</p></td><td><strong>2. 我们的代入 / 验证</strong><p>对原方程逐项求高阶导，使用报告的 SymPy 脚本独立核对中间向量与 c_H；全部细节放在本行右栏展开。</p><details><summary><strong>具体数学说明：8.4 的完整计算</strong></summary>
<p>取报告 v9 的 Theorem 3.5(i) 参数：</p>
<p><img src="equations/math-687e72a851d7.svg" alt="(r,k,\alpha,m,\beta,e,d) =\left(1,1,10,\frac{24}{5},\frac6{25},1,2\right)." /></p>
<p>共存点为 <code>E=(1/5,6/25)</code>。代入原方程可得 <code>F(E)=G(E)=0</code>，且</p>
<p><img src="equations/math-28c392ccb5dc.svg" alt="A=\begin{pmatrix}1&amp;-1\\12/5&amp;-1\end{pmatrix}, \qquad T=0, \qquad D=\frac75, \qquad \omega=\frac{\sqrt{35}}5." /></p>
<h6>1. 特征向量</h6>
<p>满足 8.3 约定的一个选择是</p>
<p><img src="equations/math-ec8266acd727.svg" alt="q=\begin{pmatrix}1\\1-i\omega\end{pmatrix}, \qquad p=\begin{pmatrix}\frac12+\frac{i}{2\omega}\\-\frac{i}{2\omega}\end{pm" /></p>
<p>可以直接验证 <code>Aq=i\omega q</code>、<code>A^{\mathsf T}p=-i\omega p</code> 和 <code>\bar p^{\mathsf T}q=1</code>。</p>
<h6>2. 二、三阶导数</h6>
<p>以下导数均在 <code>E</code> 计算。分成两个小表，避免把七个导数挤在同一行。</p>
<table><tbody><tr><td>分量</td><td>二阶导数：<code>xx</code></td><td><code>xy</code></td><td><code>yy</code></td></tr><tr><td><code>F</code></td><td><code>6</code></td><td><code>-5</code></td><td><code>25/6</code></td></tr><tr><td><code>G</code></td><td><code>0</code></td><td><code>5</code></td><td><code>-25/6</code></td></tr></tbody></table>
<table><tbody><tr><td>分量</td><td>三阶导数：<code>xxx</code></td><td><code>xxy</code></td><td><code>xyy</code></td><td><code>yyy</code></td></tr><tr><td><code>F</code></td><td><code>-60</code></td><td><code>0</code></td><td><code>125/6</code></td><td><code>-625/24</code></td></tr><tr><td><code>G</code></td><td><code>0</code></td><td><code>0</code></td><td><code>-125/6</code></td><td><code>625/24</code></td></tr></tbody></table>
<p>混合偏导对调次序后相等。例如</p>
<p><img src="equations/math-8223924e5945.svg" alt="\mathcal B_F(a,b) =6a_1b_1-5(a_1b_2+a_2b_1)+\frac{25}{6}a_2b_2." /></p>
<p>张量的其他分量用同样方法从表中组装。</p>
<h6>3. 二阶修正</h6>
<p>代入矩阵与张量，得到</p>
<p><img src="equations/math-94d6bfdda806.svg" alt="h_{11}=\begin{pmatrix}30/7\\72/7\end{pmatrix}," /></p>
<p><img src="equations/math-821f7a8f166b.svg" alt="h_{20}=\frac1{21} \begin{pmatrix}110+8i\sqrt{35}\\103-29i\sqrt{35}\end{pmatrix}." /></p>
<h6>4. 三阶系数与结论</h6>
<p>将上面两向量放入 8.3 的三个张量项：</p>
<p><img src="equations/math-684f84c870fd.svg" alt="G_{21}=-\frac{1525}{84}-i\frac{1513\sqrt{35}}{588}." /></p>
<p>因此</p>
<p><img src="equations/math-2b9fd6802788.svg" alt="\boxed{c_H=-\frac{1525}{168}&lt;0.}" /></p>
<p>虽然线性特征值为纯虚数，非线性振幅仍然衰减。因此<strong>固定在这一临界参数时，平衡点是局部渐近稳定的弱焦点</strong>。关于穿过临界参数后的周期轨道，另外需要 P9 的横截性检查。</p>
<h6>复算</h6>
<p><a href="verify_nonlinear_terms.py">verify_nonlinear_terms.py</a> 从原始 <code>F,G</code> 自动求导，使用精确有理数与根式，验证特征向量、<code>h_{11}</code>、<code>h_{20}</code>、<code>G_{21}</code> 和 <code>c_H</code>。装有 SymPy 的 Python 环境中，在本目录运行：</p>
<pre><code>
python verify_nonlinear_terms.py
</code></pre>
<p>同一脚本还验证 8.5 的加权展开恒等式。代数检查对应上述计算；局部动力学结论的理由仍是正文中的不变流形、正规形与回归映射论证。</p>
</details></td></tr>
</tbody></table>

### 8.5 · 单独处理两个特征值都为零

<table><thead><tr><th width="50%">左列：论文与专著的分析步骤</th><th width="50%">右列：原模型的对应计算</th></tr></thead><tbody>
<tr><td><strong>1. 文献中的步骤</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory</a></p><p>一维中心流形约化通常要求横向 T≠0；若 T=0 出现双零特征值，必须另用高退化的局部非线性方法。</p></td><td><strong>1. 我们的代入 / 验证</strong><p>二重根中心方向二次项导致非稳定；三重根在 T&lt;0 时须核查负三次项，在 T&gt;0 时正横向特征值已说明不稳定。</p></td></tr>
<tr><td><strong>2. 文献中的步骤</strong><p>等号 z=s+β/e 令 T=D=0，不能只用重根代数或零谱判定吸引性，需要分析非线性返回/更高阶项。</p></td><td><strong>2. 我们的代入 / 验证</strong><p>我们单独保留报告对等号情形的局部回归收缩分析，不与普通 T≠0 的中心流形结论混为一谈。</p><details><summary><strong>具体数学说明：8.5 的完整计算</strong></summary>
<p>本节处理 <code>D=T=0</code>。因为 <code>F_y(E)\ne0</code>，Jacobian 是非零的幂零矩阵；两个特征值都为零并不意味着整个 Jacobian 是零矩阵。8.1 中除以 <code>T</code> 的公式在这里不能使用。</p>
<h6>A. 二重根：构造向外的扇区</h6>
<p>继续使用 <code>u=x-z,w=F(x,y)</code>，有</p>
<p><img src="equations/math-a6fb862301d1.svg" alt="\dot u=w, \qquad \dot w=b_2u^2+O(|u|^3+|uw|+w^2)," /></p>
<p><img src="equations/math-9b4067d4d08f.svg" alt="b_2=-\frac{d\theta P''(z)}2\ne0." /></p>
<p>如有需要同时反射 <code>(u,w)\mapsto(-u,-w)</code>，即可令 <code>b_2\gt 0</code>，且仍有 <code>\dot u=w</code>。在曲线 <code>w=c u^{3/2}</code>、<code>u\gt 0</code> 上，计算</p>
<p><img src="equations/math-b77fd85e42cb.svg" alt="\frac{d}{dt}\left(w-c u^{3/2}\right) =\left(b_2-\frac32c^2\right)u^2+o(u^2)." /></p>
<p>选取</p>
<p><img src="equations/math-84bf06e94429.svg" alt="0&lt;c_-&lt;\sqrt{2b_2/3}&lt;c_+." /></p>
<p>在下边界 <code>w=c_-u^{3/2}</code>，向量场指向其上方；在上边界 <code>w=c_+u^{3/2}</code>，指向其下方。因此两条曲线夹出的窄楔形在局部把轨迹向右导出。楔内有 <code>\dot u\ge c_-u^{3/2}\gt 0</code>，任意靠近原点的这类初值都会离开一个固定的小邻域。</p>
<p>这证明双零二重平衡点也不稳定。结合 8.1，便覆盖“每个二重共存平衡点都不稳定”的全部情况。</p>
<h6>B. 三重根：先写出真正需要的非线性项</h6>
<p>令</p>
<p><img src="equations/math-23aa02ea0754.svg" alt="\zeta=\frac{s}{z},\qquad 0&lt;\zeta&lt;\frac13." /></p>
<p>这只是证明中使用的参数比值，不替换原变量或时间。由 <code>P(x)=a_f(x-z)^3</code> 与 <code>T=0</code> 对比系数可得</p>
<p><img src="equations/math-db8a0c40c50c.svg" alt="\begin{aligned} a_f&amp;=\frac{m\zeta}{z^2},\qquad r=m(1-3\zeta),\\ \frac\beta e&amp;=z(1-\zeta),\qquad d=\frac{m\zeta}{" /></p>
<p><img src="equations/math-f67aa58b02ad.svg" alt="f(z+u)=m(1-\zeta)+\frac{m\zeta}{z}u-\frac{m\zeta}{z^2}u^2." /></p>
<p>例如，<code>r\gt 0</code> 正是 <code>\zeta\lt 1/3</code> 的来源。</p>
<p>为完整复现展开，令 <code>x=z+u</code>、<code>H=f(x)-w/x</code>。由 <code>w=F(x,y)</code> 可解出 <code>y=\beta H/(m-H)</code>，从而</p>
<p><img src="equations/math-5c95af263b10.svg" alt="\Phi(u,w)=\left(xf'(x)+\frac wx\right)w -\frac{xH(m-H)}m\left(\frac{ex(m-H)}\beta-d\right)." /></p>
<p>给 <code>u,w</code> 分别赋予权重 <code>1,2</code>，记 <code>O_{\mathrm w}(n)</code> 为加权次数至少 <code>n</code> 的项。于是</p>
<p><img src="equations/math-1c007bc3b980.svg" alt="\dot w=-Au^3+Buw+\Phi_4(u,w)+O_{\mathrm w}(5)," /></p>
<p><img src="equations/math-14aa886581d1.svg" alt="A=\frac{m^2\zeta^2}{z^2}, \qquad B=-\frac{m\zeta}{z(1-\zeta)}," /></p>
<p>![\Phi_4=\frac{\zeta}{z^3(1-\zeta)} \left\[-m^2\zeta^2u^4+mz(3\zeta-2)u^2w+z^2w^2\right\].](equations/math-1664d52e2e5b.svg)</p>
<p>加权次数只是组织 Taylor 项的方法；没有作时间无量纲化。</p>
<h6>C. 一个可检验的辅助恒等式</h6>
<p>因为 <code>B^2/A=1/(1-\zeta)^2\lt 9/4\lt 8</code>，下面的四次加权形式严格正定：</p>
<p><img src="equations/math-baf28ad0fb39.svg" alt="\begin{aligned} Q&amp;=w^2-\frac B2u^2w+\frac A2u^4\\ &amp;=\left(w-\frac B4u^2\right)^2 +\frac{8A-B^2}{16}u^4. \end{ali" /></p>
<p>取 <code>V=Q+\eta_5u^5+\eta_{31}u^3w</code>。为了列全计算，设 <code>L=25\zeta^2-50\zeta+22</code>，则可选择</p>
<p><img src="equations/math-a71e5bba2312.svg" alt="\eta_5=\frac{m^2\zeta^2(30\zeta^3-57\zeta^2+21\zeta+2)} {2z^3(1-\zeta)L}," /></p>
<p><img src="equations/math-302cb01d1736.svg" alt="\eta_{31}=\frac{m\zeta(60\zeta^4-213\zeta^3+280\zeta^2-164\zeta+36)} {2z^2(1-\zeta)^2L}." /></p>
<p>令 <code>\mathcal X=(w,\Phi)</code>，<code>\mathcal XV</code> 表示沿该向量场求导。将上面多项式代入并配对次数，得到</p>
<p><img src="equations/math-0a4dfb07f865.svg" alt="\mathcal XV-(\operatorname{div}\mathcal X)V =\Lambda u^2Q+O_{\mathrm w}(7)," /></p>
<p><img src="equations/math-af23433d286c.svg" alt="\boxed{\Lambda=\frac{m\zeta(15\zeta^2-27\zeta+10)}{z^2L}&gt;0.}" /></p>
<p>在 <code>0\lt \zeta\lt 1/3</code> 上，两个相关二次多项式都递减，到 <code>1/3</code> 时仍分别为 <code>8/3</code> 和 <code>73/9</code>，所以这里的分子、分母均为正。<a href="verify_nonlinear_terms.py">复算脚本</a> 精确检查五次项全部抵消、六次项恰为 <code>\Lambda u^2Q</code>。</p>
<p><strong>这里没有声称 <code>\dot V\lt 0</code>。</strong> 使用的是带散度的恒等式，它用来判断一整圈后的回归量。</p>
<h6>D. 从恒等式到回归收缩</h6>
<p>写</p>
<p><img src="equations/math-108c60b6e6ff.svg" alt="u=R\cos\varphi,\qquad w=\sqrt A\,R^2\sin\varphi." /></p>
<p>令 <code>C=\cos\varphi,S=\sin\varphi</code>，对上式求导并代入主导场，可得</p>
<p><img src="equations/math-0d51425551d6.svg" alt="\frac{\dot\varphi}{R} =\frac{-\sqrt A(C^4+2S^2)+BC^2S}{C^2+2S^2}+O(R)." /></p>
<p>分母为正；分子的负号对应二次型 <code>\sqrt A(a^2+2b^2)-Bab</code>，其中 <code>a=C^2,b=S</code>。由 <code>B^2\lt 8A</code>，这个二次型正定，因此角速度在足够小邻域内严格为负，轨迹持续绕转。同时 <code>\dot R=O(R^2)</code>，故一圈内 <code>R</code> 保持与初值同阶。</p>
<p>主导场在 <code>(u,w,t)\mapsto(-u,w,-t)</code> 下可逆；其一圈回归没有首阶径向漂移。于是对正 <code>w</code> 轴上的回归映射 <code>\Pi(w)</code>，有 <code>\Pi(w)/w\to1</code>。</p>
<p>一圈中 <code>R</code> 与初始 <code>R_0</code> 同阶，时间长度为 <code>O(1/R_0)</code>，因此</p>
<p><img src="equations/math-c9db1c49b222.svg" alt="I=\int\left(\frac{\mathcal XV}{V}-\operatorname{div}\mathcal X\right)dt =\int\Lambda u^2\,dt+O(R_0^2)&gt;0" /></p>
<p>对足够小的非零 <code>R_0</code> 成立：首项为正且为 <code>R_0</code> 阶。另一方面，<code>V(0,w)=w^2</code>，所以</p>
<p><img src="equations/math-6edd87cd2ccf.svg" alt="\int\frac{\mathcal XV}{V}\,dt =2\log\frac{\Pi(w)}w." /></p>
<p>平面回归映射的导数满足</p>
<p><img src="equations/math-6d28302dd857.svg" alt="\Pi'(w)=\frac{w}{\Pi(w)} \exp\left(\int\operatorname{div}\mathcal X\,dt\right) =\frac{\Pi(w)}w e^{-I}." /></p>
<p>因此</p>
<p><img src="equations/math-3cbdb3e257c6.svg" alt="\frac{d}{dw}\log\frac{\Pi(w)}w =\frac{e^{-I}-1}{w}&lt;0." /></p>
<p>结合 <code>w\downarrow0</code> 时对数趋零，得到 <code>0\lt \Pi(w)\lt w</code>：每一圈都更靠近平衡点。小圈之间的轨迹同样保持局部有界且趋近，故三重双零平衡点是<strong>局部渐近稳定的幂零焦点</strong>。</p>
<p>这补上 <code>z=s+\beta/e</code> 的等号情形，只证明固定参数下的局部稳定性；报告并未据此完成该三重双零点的参数展开分类。</p>
<p>来源：报告 v9，Theorem 3.3(ii) 的证明，pp. 13–14。这里补列了展开式与辅助系数，便于逐项复算。</p>
<h5>参考文献与报告对应位置</h5>
<p>1. <strong>Kuznetsov, Y. A. (1998).</strong> <em>Elements of Applied Bifurcation Theory</em>, 2nd ed., Springer. <a href="https://doi.org/10.1007/b98848">官方书目与 DOI</a> · <a href="https://doi.org/10.1007/978-0-387-22710-8_3">第 3 章</a> · <a href="https://doi.org/10.1007/978-0-387-22710-8_5">第 5 章</a>。本页对照 §§3.4–3.5、5.1.1、5.4 和式 (5.62)。</p>
<p>2. <strong>Group 2, Report_Group2_v9.</strong> §3.2.3，Theorem 3.3(i)、(ii)、(v)；式 (3.13)、(3.14)、(3.28)、(3.32)、(3.33)；具体 Hopf 算例见 Theorem 3.5(i)。版本号很重要：旧版报告的定理编号不同。</p>
<p>3. <strong>MATH3082_Group_Presentation_v4, Slide 08.</strong> 本页正文对应该页的重根与纯虚特征值两部分；推导补充自报告 v9，并由本目录的 Python 脚本复算关键代数。</p>
<p><a href="../Detailed%20Explanation%20for%20Slide%2007/">回到 Slide 07</a> · <a href="../Detailed%20Explanation%20for%20Slide%2009/">继续到 Slide 09</a></p>
<p><strong>公式源码：</strong> <a href="equations/source.json">完整 LaTeX</a> · <a href="../scripts/render_equations.mjs">SVG 生成脚本</a>。展开笔记中的大公式使用矢量图显示。</p>
<p><strong>报告源码：</strong> <a href="../references/report-v9/Report_Group2_v9.tex">Report_Group2_v9.tex</a> · <a href="../references/README.md">材料来源与复算说明</a></p>
</details></td></tr>
</tbody></table>

