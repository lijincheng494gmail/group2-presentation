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

两列都提供可独立阅读的完整计算。左列注明原文位置，展开来源中的方程、证明与必要的中间代数；右列保留我们原模型的全部对应推导。点击两边的“具体数学说明”即可并排阅读。

### 14.1 先证明整个区间内三个平衡点都没有消失或失稳

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Teschl，§9.2，式 (9.28)–(9.29)、Theorem 9.6，p. 260</strong>：<a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=271">作者原文</a>。原文从隐函数定理、光滑谱投影和参数化积分方程建立平衡点及流形的参数依赖；左列把这些步骤的公式补齐，右列验证我们整段参数区间的条件。</p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>1. 原文的起点与非退化条件。</strong> 考虑 <img src="equations/inline-487a342b2a88.svg" alt="\dot z=F(z,\mu)" align="middle" />，并假设 <img src="equations/inline-0a329f963426.svg" alt="F(z_0,0)=0" align="middle" />。原文要求
<img src="equations/math-78d1cee198b4.svg" alt="A_0=D_zF(z_0,0)\quad\text{没有实部为零的特征值}." />
特别地，<img src="equations/inline-5feceb66ffc8.svg" alt="0" align="middle" /> 不是特征值，所以 <img src="equations/inline-993220b6cfa7.svg" alt="A_0" align="middle" /> 可逆。这里不仅仅需要“能画出一条平衡分支”。</p>
<p><strong>2. 隐函数定理具体解哪个方程？</strong> 解的是
<img src="equations/math-a45ec2c5f82d.svg" alt="F(z_*(\mu),\mu)=0,\qquad z_*(0)=z_0." />
因为对 <img src="equations/inline-594e519ae499.svg" alt="z" align="middle" /> 的导数可逆，附近存在唯一光滑平衡分支。对这个恒等式求导，得到
<img src="equations/math-7bbbc1acc029.svg" alt="A(\mu)z_*&#x27;(\mu)+F_\mu(z_*(\mu),\mu)=0," />
<img src="equations/math-680106f0885b.svg" alt="z_*&#x27;(\mu)=-A(\mu)^{-1}F_\mu(z_*(\mu),\mu)." />
原文以隐函数定理概括此步；这里把其导数计算展开。分支导数的公式也显示：若 <img src="equations/inline-559aead08264.svg" alt="A" align="middle" /> 奇异，不能继续用这一步保证分支。</p>
<p><strong>3. 原文式 (9.28) 怎样得到？</strong> 将每个参数的平衡点作为展开中心：
<img src="equations/math-7517a037a25a.svg" alt="\dot\xi=A(\mu)\xi+g(\xi,\mu),\qquad g(0,\mu)=0,\quad D_\xi g(0,\mu)=0." />
特征值连续，所以在足够小的参数邻域内仍能保持与虚轴的正距离。稳定和不稳定方向的维数因而保持。</p>
<p><strong>4. 光滑谱投影在二维鞍点上可以怎样实际计算？</strong> 对有实特征值 <img src="equations/inline-0833f76e071d.svg" alt="\lambda_s&lt;0&lt;\lambda_u" align="middle" /> 的矩阵，
<img src="equations/math-c67db1552f02.svg" alt="\lambda_{s,u}=\frac{T\mp\sqrt{T^2-4D}}2," />
<img src="equations/math-8b274c6bee90.svg" alt="P_s=\frac{A-\lambda_u I}{\lambda_s-\lambda_u},\qquad P_u=\frac{A-\lambda_s I}{\lambda_u-\lambda_s}." />
直接作用于两条特征方向可检查：<img src="equations/inline-78aa8f72acca.svg" alt="P_s" align="middle" /> 在稳定方向为恒等，在不稳定方向为零；<img src="equations/inline-7cd951ba120b.svg" alt="P_u" align="middle" /> 相反。分母非零且各量随参数光滑，所以投影随参数光滑。这是原文使用谱投影光滑性的二维显式展开。</p>
<p><strong>5. 流形的参数依赖从哪一个方程来？</strong> 把 13.3 的积分方程中的 <img src="equations/inline-c62d1e7621e9.svg" alt="A,P_s,P_u,g" align="middle" /> 全部换成相应参数值：
<img src="equations/math-2b4d90a059b3.svg" alt="K_{a,\mu}[\xi](t)=e^{A(\mu)t}P_s(\mu)a+\int_0^t e^{A(\mu)(t-r)}P_s(\mu)g(\xi(r),\mu)\,dr" />
<img src="equations/math-7992898487ce.svg" alt="\hspace{10mm}-\int_t^\infty e^{A(\mu)(t-r)}P_u(\mu)g(\xi(r),\mu)\,dr." />
在一个足够小的共同邻域，谱间隙和 <img src="equations/inline-a7297249394a.svg" alt="D_\xi g" align="middle" /> 的估计可统一选择，使压缩常数始终小于一。原文据此应用带参数的压缩映射结果，得到光滑的解及图函数 <img src="equations/inline-bdee9e932b74.svg" alt="h_s(a,\mu)" align="middle" />。Theorem 9.6 将局部稳定流形写为
<img src="equations/math-580de6505142.svg" alt="W^s_{\rm loc}(z_*(\mu))=\{z_*(\mu)+P_s(\mu)a+h_s(a,\mu)\}." />
因此平衡点、切线和非线性修正都可随参数变化。</p>
<p><strong>6. 原文结论的范围与右列额外工作。</strong> 这是一个局部参数结论。右列为了覆盖完整 <img src="equations/inline-00bed47d8621.svg" alt="k\in[1,5/4]" align="middle" />，实际证明三次式的三个根始终分离，并证明 <img src="equations/inline-deb2aa357890.svg" alt="T&lt;0" align="middle" /> 及 <img src="equations/inline-3f39d5c348e5.svg" alt="D" align="middle" /> 的符号在整段成立。这些计算提供逐点应用上述结论所需的双曲性，并防止分支在区间中途碰撞。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们的实际操作</strong>
<p>对每个 k∈[1,5/4]，用本模型 P_k(X) 的三个不相交变号区间证明各有一个简单可行根，因此整个区间没有 Fold 碰撞。</p>
<strong>2. 我们的实际操作</strong>
<p>利用 P_k(X)=0 化简迹，证明全部三个根上 T&lt;0；三次根斜率使 D 为 +,−,+，所以两个外侧点始终是 Sink，中间点始终是 Saddle。</p>
<details><summary><strong>具体数学说明：14.1 的详细证明与数值证据</strong></summary>
<p>在这条参数路径上，<img src="equations/inline-5617229ccff1.svg" alt="s=11/980" align="middle" /> 不随 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" /> 改变。平衡条件为</p>
<p><img src="equations/math-fbf105fbaf3f.svg" alt="数学公式"></p>
<p>为简化根的符号计算，把多项式乘以正数 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />：</p>
<p><img src="equations/math-4759d5363c25.svg" alt="数学公式"></p>
<p>这不改变根，也没有改变原微分方程的变量或时间。</p>
<p><strong>三个分开的变号区间。</strong> 对所有 <img src="equations/inline-daba9c77d539.svg" alt="1\le k\le5/4" align="middle" />，有</p>
<p><img src="equations/math-321f77dc9785.svg" alt="数学公式"></p>
<p>因此三个互不重叠的区间</p>
<p><img src="equations/math-adaf9611f7d0.svg" alt="数学公式"></p>
<p>各自至少有一个根。三次多项式最多有三个根，所以每段恰有一个，且全部简单。它们都满足 <img src="equations/inline-df9422f42501.svg" alt="s&lt;X&lt;k" align="middle" />，对应正的捕食者密度。于是整个区间都存在 <img src="equations/inline-afdf12b3b479.svg" alt="E_L(k),E_S(k),E_H(k)" align="middle" />，没有 fold 碰撞。</p>
<p><strong>稳定性也可一次证明。</strong> 在任意根上，</p>
<p><img src="equations/math-530a91dab3b9.svg" alt="数学公式"></p>
<p>使用 <img src="equations/inline-fe3fe9e1d7c4.svg" alt="P_k(X)=0" align="middle" /> 消去三次项，可得到精确恒等式</p>
<p><img src="equations/math-16b59f1332d8.svg" alt="数学公式"></p>
<p>因为 <img src="equations/inline-0180d4d07bf2.svg" alt="k\ge1" align="middle" />、<img src="equations/inline-e48e46c22575.svg" alt="X&gt;0" align="middle" />，右端严格为负，所以所有三个平衡点的迹都为负。又由</p>
<p><img src="equations/math-d1d50ca3f9ad.svg" alt="数学公式"></p>
<p>以及三个根处斜率依次为正、负、正，得到</p>
<p><img src="equations/math-bda7e3d86c5a.svg" alt="数学公式"></p>
<p>两外分支在整个区间都是双曲 sink，中间始终是双曲鞍点。它们的节点／焦点外形可以变化，但不会失去吸引性；本次切换也没有经历 Hopf 失稳。</p>
<p><strong>两吸引域的全局结构同样保留。</strong> 因为 <img src="equations/inline-c23fdb82fe0f.svg" alt="4\le\alpha k\le5" align="middle" />，</p>
<p><img src="equations/math-27a99fe15d51.svg" alt="数学公式"></p>
<p>P13 的负加权散度仍严格成立，<img src="equations/inline-e7710039d743.svg" alt="s&lt;k" align="middle" /> 保证持续生存。将 P13 的极限集与边界论证逐个用于每个固定 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />，仍得到两个吸引域及其共同的鞍点稳定流形边界。</p>
</details>
</td>
</tr></tbody>
</table>

### 14.2 把“边界越过初值”转成一个交点问题

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Teschl，§6.4，Lemma 6.9，p. 197；§9.2，Theorem 9.6</strong>：<a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=208">横截面引理原文</a>。左侧写出原文的截面方程及隐函数证明，再展开带参数时的交点导数；右侧把截面取为 <img src="equations/inline-06edc5335a98.svg" alt="y=4" align="middle" />。</p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>1. 原文如何定义横截面？</strong> 用一个光滑函数 <img src="equations/inline-bffcd9000114.svg" alt="S(z)" align="middle" /> 定义
<img src="equations/math-93929f32703b.svg" alt="\Sigma=\{z:S(z)=0\}." />
若轨道在 <img src="equations/inline-c4793e73b1ff.svg" alt="q=\Phi(T,z_0)" align="middle" /> 穿过截面，横截条件是
<img src="equations/math-b061faf1fa4b.svg" alt="DS(q)F(q)\ne0." />
这个标量是沿轨道穿过截面的速度。如果它为零，轨道可能与截面相切，交点对参数未必光滑。</p>
<p><strong>2. 原文实际用于隐函数定理的方程。</strong> Lemma 6.9 考虑
<img src="equations/math-6d9ec30ff324.svg" alt="H(t,z)=S(\Phi(t,z))=0." />
在已知交点 <img src="equations/inline-a75e70b27fa3.svg" alt="(T,z_0)" align="middle" />，链式法则给出
<img src="equations/math-c99ace189440.svg" alt="\partial_tH(T,z_0)=DS(q)F(q)\ne0." />
所以附近初值都有唯一的局部到达时间 <img src="equations/inline-590f054846e3.svg" alt="t=\tau(z)" align="middle" />，满足
<img src="equations/math-9c6fa1fb08be.svg" alt="S\bigl(\Phi(\tau(z),z)\bigr)=0." />
原文随后把 <img src="equations/inline-78f0e53828ad.svg" alt="\Phi(\tau(z),z)" align="middle" /> 写成截面映射。这里用到的是同一个局部交点，不是同时追踪所有可能的交点。</p>
<p><strong>3. 将这个实际证明用于参数化稳定流形。</strong> Theorem 9.6 给出光滑的局部流形点 <img src="equations/inline-dddb1a0f586a.svg" alt="q_s(\mu)" align="middle" />。从该点沿对应参数的原方程流动，记
<img src="equations/math-db0d7edc830b.svg" alt="Z(t,\mu)=\Phi_t^\mu(q_s(\mu))." />
截面交点满足 <img src="equations/inline-d853d8d86d95.svg" alt="S(Z(\tau(\mu),\mu))=0" align="middle" />。对参数求导，得到
<img src="equations/math-bfd8aebc7462.svg" alt="DS(Z)\,[Z_\mu+F(Z,\mu)\tau&#x27;(\mu)]=0," />
从而
<img src="equations/math-a1cf846f78b0.svg" alt="\tau&#x27;(\mu)=-\frac{DS(Z)Z_\mu}{DS(Z)F(Z,\mu)}." />
这是将原文隐函数证明的链式法则明确写到参数情形；分母非零仍是关键条件。</p>
<p><strong>4. 水平截面为何给出一个标量函数？</strong> 令 <img src="equations/inline-bd9715b22f46.svg" alt="Z=(U,V)" align="middle" />，<img src="equations/inline-e2684cbca4a6.svg" alt="S(U,V)=V-\bar v" align="middle" />。横截条件就是 <img src="equations/inline-ad078258e8fa.svg" alt="F_2\ne0" align="middle" />。交点第一坐标 <img src="equations/inline-6fa5f7be7204.svg" alt="\chi(\mu)=U(\tau(\mu),\mu)" align="middle" /> 的导数为
<img src="equations/math-f9d57a89db36.svg" alt="\chi&#x27;(\mu)=U_\mu+F_1\tau&#x27;(\mu)=U_\mu-\frac{F_1}{F_2}V_\mu." />
这条公式也说明：交点光滑不等于交点随参数单调。单调性还需要验证右端的符号。</p>
<p><strong>5. 参数导数也可以由方程计算。</strong> 对 <img src="equations/inline-d33b73a9a8a8.svg" alt="Z_t=F(Z,\mu)" align="middle" /> 求参数导数，得到变分方程
<img src="equations/math-2e70e6e56378.svg" alt="\frac{dZ_\mu}{dt}=D_zF(Z,\mu)Z_\mu+F_\mu(Z,\mu),\qquad Z_\mu(0,\mu)=q_s&#x27;(\mu)." />
这个初值还包含平衡点、特征方向和非线性流形图函数的参数变化。只对几个数值交点作差，并不自动验证整条路径上的导数符号。</p>
<p><strong>6. 与固定初值相交的条件。</strong> 固定截面上的目标点 <img src="equations/inline-bd1407a8c7ac.svg" alt="(u_0,\bar v)" align="middle" /> 后，边界穿越条件变为
<img src="equations/math-f41866490210.svg" alt="g(\mu)=\chi(\mu)-u_0=0." />
若 <img src="equations/inline-221b40c78269.svg" alt="g&#x27;(\mu_*)\ne0" align="middle" />，该次局部穿越是简单的；如果能在整段证明 <img src="equations/inline-02b0b5ff2a25.svg" alt="g&#x27;" align="middle" /> 严格同号，再配合端点异号，才能得到整段恰好一个根。右列目前以数值方式定位我们的根，并保留这一严格唯一性条件与实际证据的区别。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们的实际操作</strong>
<p>固定 y=4，只追踪靠近初值 z₀=(3/25,4) 的那支 W^s(E_S(k))，记交点横坐标为 χ(4,k)，阈值条件是 χ(4,k)=3/25。</p>
<strong>2. 我们的实际操作</strong>
<p>计算 χ(4,1.08)≈0.120664406652、χ(4,1.09)≈0.119343157133，估计阈值 k*≈1.084976819222；六位小数取值不能当成精确稳定流形条件。</p>
<details><summary><strong>具体数学说明：14.2 的详细证明与数值证据</strong></summary>
<p>对于每个固定 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" />，记解为 <img src="equations/inline-988797c81f02.svg" alt="\phi_t^{(k)}(z_0)" align="middle" />，稳定流形为</p>
<p><img src="equations/math-39abb5cb0204.svg" alt="数学公式"></p>
<p>取同一条水平截面</p>
<p><img src="equations/math-8728338bb651.svg" alt="数学公式"></p>
<p>本页追踪的是与 <code>(0.12,4)</code> 邻近的那一支交点，记为</p>
<p><img src="equations/math-2653d6dc814c.svg" alt="数学公式"></p>
<p>这只是选定分支的记号；不声称整条稳定流形在每个截面上只有一个交点。只要所追踪的交点横截且该分支持续存在，稳定流形和解的参数依赖就使该交点随 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" /> 连续变化。</p>
<p>固定初值 <img src="equations/inline-a4473c4aa36c.svg" alt="z_0=(3/25,4)" align="middle" /> 保持不动，因此边界通过它的条件为</p>
<p><img src="equations/math-71fd4310e7f0.svg" alt="数学公式"></p>
<p>数值结果为</p>
<table><tbody><tr><td><img src="equations/inline-8254c329a928.svg" alt="k" align="middle" /></td><td><img src="equations/inline-268c17fd3c31.svg" alt="\chi(4,k)" align="middle" /> 的数值</td><td>与固定 <img src="equations/inline-e166a17646f4.svg" alt="x_0=0.12" align="middle" /> 的关系</td></tr><tr><td><code>1.08</code></td><td><code>0.120664406652</code></td><td>相关交点在初值右侧</td></tr><tr><td><img src="equations/inline-64db0fedbdbd.svg" alt="1.084976819222\ldots" align="middle" /></td><td><code>0.12</code></td><td>边界穿过初值</td></tr><tr><td><code>1.09</code></td><td><code>0.119343157133</code></td><td>相关交点在初值左侧</td></tr></tbody></table>
<p>结合 P13 的两个吸引域，初值相对于这条局部分界的位置改变，对应从低密度结果切换到高密度结果。这里比较的是<strong>初始位置相对边界的变化</strong>，不是把初值当作平衡点来计算特征值。</p>
<p>若一个精确参数 <code>k_*</code> 使 <img src="equations/inline-b3acc8472266.svg" alt="z_0\in W^s(E_S(k_*))" align="middle" />，按稳定流形的定义，它的轨迹就趋向鞍点。十进制近似 <img src="equations/inline-a2cd81cd0c74.svg" alt="k=1.084977" align="middle" /> 一般不使初值精确落在流形上；轨迹可能在鞍点附近停留很久，最后仍沿不稳定方向走向某个 sink。因此不能用四舍五入后的参数和长时间停留现象代替“精确趋向鞍点”的数学条件。</p>
</details>
</td>
</tr></tbody>
</table>

### 14.3 从稳定特征方向出发，数值定位阈值

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Brent (1973), Chapters 3–4；SciPy 官方算法与实现</strong>：<a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.brentq.html">Brent 方法及文献条目</a>、<a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html">事件积分文档</a>、<a href="https://github.com/scipy/scipy/blob/v1.16.3/scipy/optimize/Zeros/brentq.c">固定版本的 brentq.c</a>。左侧展开真实算法的事件方程、插值步、二分保护与终止条件；右侧给出本模型的输入、阈值及精度检查。</p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>1. 来源与这里要复现的操作。</strong> SciPy 文档把 Brent (1973) 第 3–4 章列为求根算法来源，并说明其实现的外插公式有所变化。下面对照固定版本 <code>brentq.c</code> 的实际公式，不把这些数值步骤说成生态学论文的定理。</p>
<p><strong>2. 事件定位先在时间方向求一个根。</strong> 对数值轨道 <img src="equations/inline-f7eacb47ec21.svg" alt="z(t)" align="middle" /> 和截面函数 <img src="equations/inline-bffcd9000114.svg" alt="S(z)" align="middle" />，事件是
<img src="equations/math-de5a6bf276a2.svg" alt="h(t)=S(z(t))=0." />
求解器在一步的两端检查事件值的符号变化，再利用该步的连续插值近似 <img src="equations/inline-c6267d697df5.svg" alt="\widehat z(t)" align="middle" /> 解
<img src="equations/math-6ec282858a54.svg" alt="S(\widehat z(t_*))=0,\qquad t_*\in[\min(t_n,t_{n+1}),\max(t_n,t_{n+1})]." />
因此事件点不是把最近的一个输出网格点当成交点。对于 DOP853，官方文档给出的连续输出是七阶插值多项式；积分方向也可以是较大的时间到较小的时间。</p>
<p><strong>3. 文档中的具体事件例子。</strong> <code>solve_ivp</code> 官方示例取向上抛射
<img src="equations/math-167ae11f1a9f.svg" alt="\dot q=v,\quad\dot v=-\tfrac12,\quad q(0)=0,\quad v(0)=10." />
解为 <img src="equations/inline-6329c9fbb67a.svg" alt="v(t)=10-t/2" align="middle" />、<img src="equations/inline-cf88e3b72aff.svg" alt="q(t)=10t-t^2/4" align="middle" />。落地事件 <img src="equations/inline-bb0990d08d50.svg" alt="S(q,v)=q" align="middle" /> 取向下穿越，得到 <img src="equations/inline-c9860d436afd.svg" alt="t=40" align="middle" />；顶点事件 <img src="equations/inline-be8eccc12dfd.svg" alt="S(q,v)=v" align="middle" /> 得到 <img src="equations/inline-f94bc257eba2.svg" alt="t=20" align="middle" />、<img src="equations/inline-4d88b6a45dd2.svg" alt="q=100" align="middle" />。同一个事件机制在右列改为 <img src="equations/inline-40445da942a1.svg" alt="S(x,y)=y-4" align="middle" />；方程和截面都换成我们自己的。</p>
<p><strong>4. 外层参数求根需要什么输入？</strong> 对连续残差 <img src="equations/inline-cc5f2c2fc115.svg" alt="g(\mu)" align="middle" />，先选 <img src="equations/inline-1eb7c54d5283.svg" alt="a,b" align="middle" /> 使
<img src="equations/math-7d4bfcca4df7.svg" alt="g(a)g(b)&lt;0." />
这是一个括区间。算法每步保留异号端点，而不是只把一次插值的结果当成答案。右列的残差是 <img src="equations/inline-a7dd0c5f507f.svg" alt="g(k)=\chi(4,k)-0.12" align="middle" />。</p>
<p><strong>5. 写出实际插值公式。</strong> 为方便阅读，将源代码的 <code>xpre,xcur,xblk</code> 记为 <img src="equations/inline-205830ca5b23.svg" alt="a,b,c" align="middle" />，相应函数值记为 <img src="equations/inline-a517fda4e8df.svg" alt="g_a,g_b,g_c" align="middle" />。<img src="equations/inline-3e23e8160039.svg" alt="b" align="middle" /> 是当前估计，<img src="equations/inline-2e7d2c03a950.svg" alt="c" align="middle" /> 是与它异号的括区间端点。记
<img src="equations/math-b68d68f7b782.svg" alt="\delta_{\rm tol}=\frac{\mathrm{xtol}+\mathrm{rtol}|b|}{2},\qquad s_{\rm bis}=\frac{c-b}{2}." />
当此前步长足够大且当前残差比前一个更小，算法尝试快步。若 <img src="equations/inline-5d428c324800.svg" alt="a=c" align="middle" />，源代码用割线步
<img src="equations/math-f82d9f4621b7.svg" alt="s_{\rm try}=-g_b\frac{b-a}{g_b-g_a}." />
若三点不同，则定义
<img src="equations/math-d4200de7ad16.svg" alt="d_a=\frac{g_a-g_b}{a-b},\qquad d_c=\frac{g_c-g_b}{c-b}," />
再使用源代码中的外插式
<img src="equations/math-eb03f68172f7.svg" alt="s_{\rm try}=-g_b\frac{g_cd_c-g_ad_a}{d_cd_a(g_c-g_a)}." />
这就是该实现的逆二次插值形式。</p>
<p><strong>6. 何时接受，何时回到二分？</strong> 令 <img src="equations/inline-1898a06f40f1.svg" alt="s_{\rm prev}" align="middle" /> 表示源代码保存的前一步尺度。只有
<img src="equations/math-942d35325399.svg" alt="2|s_{\rm try}|&lt;\min\bigl(|s_{\rm prev}|,\ 3|s_{\rm bis}|-\delta_{\rm tol}\bigr)" />
时接受插值步；否则使用 <img src="equations/inline-ae5aabba4b36.svg" alt="s_{\rm bis}" align="middle" />。如果不满足尝试插值的前提，也直接二分。更新 <img src="equations/inline-3e23e8160039.svg" alt="b" align="middle" /> 时，步长过小则至少沿括区间方向移动 <img src="equations/inline-2425aa43e327.svg" alt="\delta_{\rm tol}" align="middle" />，再重新计算 <img src="equations/inline-d230c9e7fd4e.svg" alt="g_b" align="middle" /> 并维护异号括区间。</p>
<p><strong>7. 终止条件与两层误差。</strong> 源代码在 <img src="equations/inline-2c7288c58205.svg" alt="g_b=0" align="middle" /> 或 <img src="equations/inline-d794ea670b67.svg" alt="|s_{\rm bis}|&lt;\delta_{\rm tol}" align="middle" /> 时返回。这个容差控制的是交给算法的残差函数的求根。在右列，残差本身来自切线种子、ODE 积分和事件定位，因此还要改变种子尺度、积分容差与积分方法。若真实 <img src="equations/inline-90c49e428495.svg" alt="g&#x27;(k_*)\ne0" align="middle" />，对小的残差误差 <img src="equations/inline-59a94416a2a3.svg" alt="\eta" align="middle" />，一阶关系为
<img src="equations/math-9bb03407f2d5.svg" alt="\Delta k\approx-\frac{\eta}{g&#x27;(k_*)}." />
这解释了为何外层求根容差很小并不自动消除内层流形计算误差。右列 DOP853/Radau 的结果比较正是对这两层计算的一致性检查。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们的实际操作</strong>
<p>对每个 k 先求 E_S(k) 与稳定特征向量 v_s，从 E_S±εv_s 反向积分到 y=4，再用 Brent 法求 χ(4,k)−0.12=0。</p>
<strong>2. 我们的实际操作</strong>
<p>DOP853、Radau 和两组 ε 得到近似相同的 k*≈1.084976819222。37 个 k 点的扫描支持一次穿越，但不足以严格证明整个 [1,1.25] 只穿越一次；页面明确标为数值证据。</p>
<details><summary><strong>具体数学说明：14.3 的详细证明与数值证据</strong></summary>
<p><strong>步骤一：对给定 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" /> 求鞍点。</strong> 求出 <img src="equations/inline-d4737801d499.svg" alt="P_k" align="middle" /> 的三个可行根，取中间根 <img src="equations/inline-32fa5179c2d2.svg" alt="X_S(k)" align="middle" />，由 <img src="equations/inline-88b72e5b860d.svg" alt="Y_S=980X_S/11-1" align="middle" /> 恢复捕食者坐标。计算原向量场的 Jacobian，取其负特征值对应向量 <img src="equations/inline-c07310b5bed0.svg" alt="v_s" align="middle" />。</p>
<p><strong>步骤二：从稳定切线近似出发反向积分。</strong> 采用一个按捕食者坐标控制的种子位移：</p>
<p><img src="equations/math-4a3244fe5faf.svg" alt="数学公式"></p>
<p>沿原方程向更小的时间积分，直到第一次到达所选截面 <img src="equations/inline-06edc5335a98.svg" alt="y=4" align="middle" />，以事件定位得到猎物坐标 <img src="equations/inline-268c17fd3c31.svg" alt="\chi(4,k)" align="middle" />。种子位于流形的切线上，因而带有截断误差；使用不同 <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" /> 进行检查。</p>
<p><strong>步骤三：对交点残差求根。</strong> 使用</p>
<p><img src="equations/math-2c48d92122e5.svg" alt="数学公式"></p>
<p>作为标量残差，在已观察到异号的区间上使用 Brent 法。原报告用两个紧邻参数形成括区间；本页在 <code>[1.0849,1.0851]</code> 上重算。</p>
<table><tbody><tr><td>检查组</td><td>积分器</td><td>稳定切线种子位移</td><td>相对／绝对容差</td><td>最大时间步长</td></tr><tr><td>主计算</td><td>DOP853</td><td><img src="equations/inline-5d943cc54cfb.svg" alt="10^{-5}" align="middle" /></td><td><img src="equations/inline-b6e32a066db0.svg" alt="10^{-10}/10^{-13}" align="middle" /></td><td><code>0.1</code></td></tr><tr><td>加密检查</td><td>Radau</td><td><img src="equations/inline-01c970e4aa1a.svg" alt="10^{-6}" align="middle" /></td><td><img src="equations/inline-0828afa57732.svg" alt="10^{-11}/10^{-14}" align="middle" /></td><td><code>0.05</code></td></tr></tbody></table>
<p>本页重算得到</p>
<p><img src="equations/math-ada32052c771.svg" alt="数学公式"></p>
<p>两值相差约 <img src="equations/inline-5d6560a3e10d.svg" alt="3.5\times10^{-13}" align="middle" />，并与报告保存的估计一致。这是数值一致性检查，不是严格区间误差界。<img src="equations/inline-af7af9f7a879.svg" alt="k=1.08" align="middle" /> 和 <code>1.09</code> 的正向轨迹积分到 <img src="equations/inline-7409530c24ec.svg" alt="t=160" align="middle" />，分别接近</p>
<p><img src="equations/math-77363236f17c.svg" alt="数学公式"></p>
<p><strong>如何理解 slide 的“整个区间恰好穿越一次”？</strong> 原重算脚本在 <code>[1,1.25]</code> 上保存了 37 个截面采样点；它检查这些点的 <img src="equations/inline-8d50b5beb7fe.svg" alt="\chi" align="middle" /> 依次下降，并检查两种求解器的交点差异小于 <img src="equations/inline-95f0d33190cd.svg" alt="10^{-8}" align="middle" />。这些结果支持图示中的单次切换。有限采样上的下降不能证明采样点之间处处单调，也不能单独证明整个连续区间没有其他零点。当前报告 §4.6、所附数据与脚本没有提供进一步的解析单调性或严格区间验证，因此这里把该部分标为<strong>数值证据</strong>。</p>
<p>已经解析证明的是 14.1 的“整个区间保持三点、两个 sink 稳定、无周期轨道及鞍点环”；已经数值复算的是相关稳定流形的交点、显示出的阈值和两个初值结果。两种结论各有明确的支撑步骤。</p>
<p><a href="figures/basin-switching.py">本页绘图与核验程序</a> · <a href="figures/basin-switching-checks.json">本页重算结果</a> · <a href="../references/report-v9/Figure_Data/Figure_17_Numerical_Switching_Threshold.json">报告原始阈值记录</a> · <a href="../references/report-v9/Figure_Data/Figure_17_Basin_Boundary_Section_Crossings.csv">报告原始截面数据</a> · <a href="../references/report-v9/Report_Group2_v9.pdf">报告 §4.6 / Figure 17</a></p>
</details>
</td>
</tr></tbody>
</table>

