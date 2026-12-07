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

两列都提供可独立阅读的完整计算。左列注明原文位置，展开来源中的方程、证明与必要的中间代数；右列保留我们原模型的全部对应推导。点击两边的“具体数学说明”即可并排阅读。

### 12.1 从“不会灭绝”走到“只剩一种长期结果”

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Teschl，§7.3，Lemma 7.13 与 Theorem 7.16</strong>：<a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=233">作者原文，印刷页 222–224</a>。原文从横截面的交点次序证明平面极限集的分类；这里展开其证明，再对应右侧的全局收敛论证。</p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>1. 原文研究的对象。</strong> 设平面自治方程 <img src="equations/inline-f7be6acf3ecb.svg" alt="\dot z=F(z)" align="middle" />，<img src="equations/inline-ebd9f51a97e7.svg" alt="F\in C^1(M,\mathbb R^2)" align="middle" />，<img src="equations/inline-08f271887ce9.svg" alt="M" align="middle" /> 为开集。对正向轨道定义
<img src="equations/math-7765604db0d3.svg" alt="\omega(z_0)=\{q:\ \exists\,t_n\to\infty,\ \Phi(t_n,z_0)\to q\}." />
Lemma 7.13 的条件是：这个集合非空、紧致，而且不含平衡点。这里“没有平衡点”是该引理的输入，不能只从“轨道有界”省略得到。</p>
<p><strong>2. 为什么要放一条横截面？</strong> 在一个非平衡点 <img src="equations/inline-8e35c2cd3bf6.svg" alt="q" align="middle" />，取短曲线 <img src="equations/inline-d65d75b1e656.svg" alt="\Sigma" align="middle" /> 与 <img src="equations/inline-0c96e5b6819d.svg" alt="F(q)" align="middle" /> 不平行。流盒定理保证附近轨道能穿过这条曲线。Teschl 的 Lemma 7.9 先用平面轨迹不能相交和 Jordan 曲线的分隔性质，证明同一轨道依次穿过 <img src="equations/inline-d65d75b1e656.svg" alt="\Sigma" align="middle" /> 的交点沿截面有序。若交点次序来回跳跃，它就必须穿过自己或穿过已经封闭的区域边界，违背解的唯一性。</p>
<p><strong>3. 从有序交点得到唯一极限交点。</strong> 若 <img src="equations/inline-a58e2498a519.svg" alt="\Sigma\cap\omega(z_0)" align="middle" /> 有两个不同点 <img src="equations/inline-b03064009217.svg" alt="q_1,q_2" align="middle" />，则同一列有序交点将有两个不同的极限。一个位于紧截面上的单调序列不能如此，故原文 Corollary 7.10 给出
<img src="equations/math-87e1f8d242ea.svg" alt="\#\bigl(\Sigma\cap\omega(z_0)\bigr)\le1." />
这里的横截面只取足够短的一段，不是声称一条任意长直线与整个极限集至多相交一次。</p>
<p><strong>4. 真正构成周期轨道的那一步。</strong> 取 <img src="equations/inline-1625070d4922.svg" alt="p\in\omega(z_0)" align="middle" />，再取 <img src="equations/inline-e0855a02ac2f.svg" alt="q\in\omega(p)" align="middle" />。紧致性使后者非空，不变性给出
<img src="equations/math-e6e5f81c3403.svg" alt="\omega(p)\subseteq\omega(z_0)." />
因为没有平衡点，<img src="equations/inline-8e35c2cd3bf6.svg" alt="q" align="middle" /> 是常规点。选过 <img src="equations/inline-8e35c2cd3bf6.svg" alt="q" align="middle" /> 的短横截面，并沿 <img src="equations/inline-148de9c5a7a4.svg" alt="p" align="middle" /> 的轨道取交点 <img src="equations/inline-8e52554ad9d5.svg" alt="p_n\to q" align="middle" />。这些点同时属于 <img src="equations/inline-d65d75b1e656.svg" alt="\Sigma" align="middle" /> 与 <img src="equations/inline-9f627cb66739.svg" alt="\omega(z_0)" align="middle" />，所以上一步迫使
<img src="equations/math-e32104e1cdea.svg" alt="p_n=q." />
同一轨道在不同时刻返回同一点，由唯一性得到一个正周期。原文 Lemma 7.14 再利用极限集的连通性和横截面的唯一交点，排除在这条周期轨道外还附加别的点。于是
<img src="equations/math-038100a2c043.svg" alt="\omega(z_0)=\gamma,\qquad\gamma\text{ 为常规周期轨道}." />
这就是 Lemma 7.13 的实际证明链。</p>
<p><strong>5. 有平衡点时，原文如何继续？</strong> Theorem 7.16 假定极限集只含有限多个平衡点，把结果分为：一个平衡点；一条周期轨道；若干平衡点及连接它们的非闭轨道。第三种情况需要保留，不能笼统说“所有有界轨道只会到平衡点或周期”。</p>
<p><strong>6. 怎样把这个原文结论用于右列？</strong> 右列已经有紧致的内部极限集、唯一平衡点 <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" />，并证明 <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" /> 局部吸引。如果极限集包含 <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" />，某个时刻就进入它的吸引邻域，后续收敛到 <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" />。如果不包含 <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" />，Lemma 7.13 强制它是周期轨道，而 U1 已将周期轨道排除。这两个分支合在一起，才得到所有正初值收敛。此段是对右列的应用说明；前五步对应原文的定理及证明。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们的数学操作</strong>
<p>对原模型先引用 P3 的有界性和一致持续生存结果，使严格正初值的极限集紧致、留在正象限内部。</p>
<strong>2. 我们的数学操作</strong>
<p>在 P(X)=0、s&lt;X&lt;k 中确认唯一简单可行根，再使用 U1 或 U2 的判据，推出每个 x₀,y₀&gt;0 都趋向 E₂。</p>
<details><summary><strong>具体数学说明：12.1 的完整计算</strong></summary>
<p>原始系统为</p>
<p><img src="equations/math-22cf12f0d3ca.svg" alt="数学公式"></p>
<p>正初值的解保持为正、全局存在并最终有界。条件 <img src="equations/inline-e7710039d743.svg" alt="s&lt;k" align="middle" /> 等价于 <img src="equations/inline-5c73496cdbde.svg" alt="emk&gt;d\beta" align="middle" />，因此 <a href="../Detailed%20Explanation%20for%20Slide%2003/README.md">P3 的持续生存证明</a> 还给出统一正下界。于是每条正轨迹的 <img src="equations/inline-11baa595827a.svg" alt="\omega" align="middle" /> 极限集非空、紧致，而且完全位于正象限内部。<img src="equations/inline-11baa595827a.svg" alt="\omega" align="middle" /> 极限集指轨迹在无限长时间后反复接近的所有状态。</p>
<p>假设已经证明共存平衡点 <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" /> 唯一、局部渐近稳定，且不存在正周期轨道。任取一个正初值：</p>
<p>1. 若其极限集包含 <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" />，轨迹会进入 <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" /> 的吸引邻域，从此收敛到它。</p>
<p>2. 若其极限集不含 <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" />，由于正象限内没有别的平衡点，这个紧致极限集没有平衡点。Poincaré–Bendixson 定理要求它是周期轨道，与已经证明的排除结果矛盾。</p>
<p>因此每个正初值都收敛到 <img src="equations/inline-98af5c47feb2.svg" alt="E_2" align="middle" />。再结合其局部稳定性，就得到正象限内的全局渐近稳定性。</p>
<p>这条论证使用了“唯一平衡点”和“没有周期轨道”两个不同事实。仅有“唯一且局部稳定”不能自动排除远处的周期轨道；仅有“没有周期轨道”也不能自动排除多个稳定平衡点。</p>
</details>
</td>
</tr></tbody>
</table>

### 12.2 U1：用加权散度排除持续振荡

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，§3.2.3，Lemma 3.2.3(ii)，p. 4</strong>：<a href="https://doi.org/10.1016/j.mbs.2011.07.003">论文 DOI</a>。原文实际取乘子 <img src="equations/inline-5b280ff3049b.svg" alt="1/(xy)" align="middle" /> 并计算 Beddington–DeAngelis 方程的加权散度；左列把两次偏导、参数条件与最后的全局推论逐步写全。</p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>1. 先把论文真正分析的方程列出来。</strong> Haque 的式 (2.1) 是
<img src="equations/math-c175b2208632.svg" alt="\dot u=F_1=ru(1-u/k)-\frac{muv}{Q},\qquad\dot v=F_2=\frac{emuv}{Q}-dv-hv^2," />
<img src="equations/math-b83a906966c8.svg" alt="Q=au+bv+c,\qquad r,k,m,a,b,c,e,d,h&gt;0." />
这里仅将论文的 <img src="equations/inline-968e772cf168.svg" alt="x,y" align="middle" /> 记作 <img src="equations/inline-ce838ba421b3.svg" alt="u,v" align="middle" />，以便与右列区分；没有对我们模型做变量缩放。论文具有猎物饱和项 <img src="equations/inline-632cd2fea71d.svg" alt="au" align="middle" /> 和捕食者竞争项 <img src="equations/inline-5e49d1db3a54.svg" alt="hv^2" align="middle" />，所以其计算不能直接当成我们的计算。</p>
<p><strong>2. 论文实际选的 Dulac 乘子。</strong> Lemma 3.2.3(ii) 取
<img src="equations/math-93c3809cea56.svg" alt="B_H(u,v)=\frac1{uv},\qquad u,v&gt;0." />
将乘子分别乘到原方程，先整理再求导：
<img src="equations/math-c200559f7cc4.svg" alt="B_HF_1=\frac{r(1-u/k)}v-\frac mQ," />
<img src="equations/math-26f2267dfd9d.svg" alt="B_HF_2=\frac{em}{Q}-\frac du-\frac{hv}u." />
这个乘子恰好去掉种群相遇项 <img src="equations/inline-e6184ce10e26.svg" alt="uv" align="middle" />；保留下来的分母只有 <img src="equations/inline-3864bdb8a461.svg" alt="u,v,Q" align="middle" />。</p>
<p><strong>3. 两个偏导逐项计算。</strong> 对第一项关于 <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" /> 求导：
<img src="equations/math-08f84433c6ae.svg" alt="\partial_u\left[\frac{r(1-u/k)}v\right]=-\frac r{kv},\qquad\partial_u\left[-\frac mQ\right]=\frac{ma}{Q^2}." />
对第二项关于 <img src="equations/inline-4c94485e0c21.svg" alt="v" align="middle" /> 求导：
<img src="equations/math-b9ac10c0d651.svg" alt="\partial_v\left[\frac{em}Q\right]=-\frac{emb}{Q^2},\quad\partial_v\left[-\frac du\right]=0,\quad\partial_v\left[-\frac{hv}u\right]=-\frac hu." />
于是精确相加得到
<img src="equations/math-9feb08c514ea.svg" alt="\mathcal D_H=-\frac r{kv}+\frac{m(a-eb)}{Q^2}-\frac hu." /></p>
<p><strong>4. 参数条件在哪一项进入？</strong> 如果
<img src="equations/math-ad40edb4a68f.svg" alt="a\le eb," />
中间项非正，第一项严格负，最后一项也负，因此正象限内处处有 <img src="equations/inline-6fb15a10fde5.svg" alt="\mathcal D_H&lt;0" align="middle" />。原文即使用这一条件排除正周期轨道。这里的参数 <img src="equations/inline-ca978112ca1b.svg" alt="a" align="middle" /> 是论文的猎物饱和常数，不是我们弱阿利系数 <img src="equations/inline-4893e9df8b54.svg" alt="\alpha" align="middle" />。</p>
<p><strong>5. 散度为何能排除一条闭轨道？</strong> 假设正周期轨道 <img src="equations/inline-57885e4c7596.svg" alt="\Gamma" align="middle" /> 围成 <img src="equations/inline-559aead08264.svg" alt="A" align="middle" />。正象限单连通且 <img src="equations/inline-29921e72f475.svg" alt="B_H" align="middle" /> 在其上光滑。沿轨道 <img src="equations/inline-7c8f2632f6d6.svg" alt="du=F_1dt,dv=F_2dt" align="middle" />，故
<img src="equations/math-72f366640632.svg" alt="\oint_\Gamma(B_HF_1\,dv-B_HF_2\,du)=\int_0^T B_H(F_1F_2-F_2F_1)\,dt=0." />
但 Green 公式给出
<img src="equations/math-3b36539dd4ff.svg" alt="\oint_\Gamma(B_HF_1\,dv-B_HF_2\,du)=\iint_A\mathcal D_H\,du\,dv&lt;0." />
矛盾。这个证明步骤在 <a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=238">Teschl，Problem 7.12，p. 227</a> 的 Dulac 判据中展开。</p>
<p><strong>6. 论文的局部稳定条件怎样参与全局证明？</strong> 原文 Lemma 3.2.3(ii) 使用
<img src="equations/math-2d30fdd70461.svg" alt="m^{[tc]}=\frac{d(ak+c)}{ek}&lt;m\le m^{[g]}=\frac{rbc}{ak},\qquad a\le eb." />
在任一正平衡点，式 (2.1) 的平衡关系把 Jacobian 化为
<img src="equations/math-65fdec4ef3ff.svg" alt="J_H=\begin{pmatrix}
u[-r/k+mav/Q^2]&amp;-mu(au+c)/Q^2\\
emv(bv+c)/Q^2&amp;-embuv/Q^2-hv
\end{pmatrix}." />
因为 <img src="equations/inline-1a3a14eaa44d.svg" alt="Q^2&gt;bcv" align="middle" />，有
<img src="equations/math-132282f96ddd.svg" alt="\frac{mav}{Q^2}&lt;\frac{ma}{bc}\le\frac rk." />
故 <img src="equations/inline-b9f67e156648.svg" alt="J_{11}&lt;0,J_{22}&lt;0,J_{12}&lt;0,J_{21}&gt;0" align="middle" />，从而
<img src="equations/math-4ec3cb70455a.svg" alt="T_H=J_{11}+J_{22}&lt;0,\qquad D_H=J_{11}J_{22}-J_{12}J_{21}&gt;0." />
这展开了原文 Lemma 3.2.3(i) 的符号估计；即使 <img src="equations/inline-599b1edd8f8c.svg" alt="m=m^{[g]}" align="middle" />，上述第一个不等式仍严格，每个正平衡点都是双曲 sink。</p>
<p><strong>7. 补出来源模型的唯一性，闭合原文的全局推论。</strong> 以下零流线代数是根据式 (2.1) 补充的证明。由捕食者平衡关系定义
<img src="equations/math-3411686a0ceb.svg" alt="M(v)=em-a(d+hv),\quad N(v)=(d+hv)(bv+c),\quad U(v)=\frac{N(v)}{M(v)}." />
可行参数区间为 <img src="equations/inline-7a000424d718.svg" alt="0&lt;v&lt;\bar v=(em-ad)/(ah)" align="middle" />。在该区间
<img src="equations/math-0216e1fe98a1.svg" alt="N&#x27;(v)=h(bv+c)+b(d+hv)&gt;0,\qquad
U&#x27;(v)=\frac{N&#x27;(v)M(v)+ahN(v)}{M(v)^2}&gt;0." />
条件 <img src="equations/inline-0ce6c0f71367.svg" alt="m&gt;m^{[tc]}" align="middle" /> 给出 <img src="equations/inline-2420a458a47f.svg" alt="U(0)=dc/(em-ad)&lt;k" align="middle" />，且 <img src="equations/inline-8945d76dfe3e.svg" alt="U(v)\to\infty" align="middle" /> 当 <img src="equations/inline-3f2eaa4fffe8.svg" alt="v\to\bar v^-" align="middle" />。因此恰有一个 <img src="equations/inline-4f81e5ad5b13.svg" alt="v_k\in(0,\bar v)" align="middle" /> 使 <img src="equations/inline-9f54fab532bb.svg" alt="U(v_k)=k" align="middle" />。沿这条零流线置
<img src="equations/math-9a6a54055fed.svg" alt="H(v)=\frac{F_1(U(v),v)}{U(v)},\qquad 0\le v\le v_k." />
有 <img src="equations/inline-ce10bd7b0501.svg" alt="H(0)=r(1-U(0)/k)&gt;0" align="middle" />，而 <img src="equations/inline-289645ee040f.svg" alt="H(v_k)=-mv_k/(ak+bv_k+c)&lt;0" align="middle" />，故至少有一个零点。每个零点恰是一个正平衡点；在零点处，
<img src="equations/math-89baec485366.svg" alt="H&#x27;(v)=\frac{J_{11}U&#x27;(v)+J_{12}}{U(v)}&lt;0." />
因此所有零点均为从正到负的简单穿越。两个这样的零点之间必需另一次反向穿越或非简单零点，与上式矛盾，所以正平衡点唯一。</p>
<p>最后，源模型的 <img src="equations/inline-a57fea18212b.svg" alt="W=eu+v" align="middle" /> 满足
<img src="equations/math-c9328550c7a5.svg" alt="\dot W+dW=eu[r(1-u/k)+d]-hv^2\le\frac{ek(r+d)^2}{4r}," />
给出最终有界性。原文 Lemma 3.1 在 <img src="equations/inline-0ce6c0f71367.svg" alt="m&gt;m^{[tc]}" align="middle" /> 下给出一致持续生存，故正轨迹的极限集紧致且留在内部。现已证明来源模型只有一个 sink，步骤 2–5 又排除了正周期轨道；按 12.1 的两种极限集情形，所有正初值均收敛到这个 sink。这是来源自身的全局证明闭合，不借用右列模型的唯一性。</p>
<p><strong>原文公式核对。</strong> 论文 p. 4 的 <img src="equations/inline-0c06bd5499e4.svg" alt="G_1" align="middle" /> 显示式在第一项和最后一项写成了 <img src="equations/inline-b0f78ff528f4.svg" alt="-ru/(kv)" align="middle" /> 与 <img src="equations/inline-458dbd8949cc.svg" alt="-hv" align="middle" />。按它明确给出的 <img src="equations/inline-ae8ed8b421ff.svg" alt="B_H=1/(uv)" align="middle" /> 对式 (2.1) 逐项求导，得到的是上面的 <img src="equations/inline-20bc39d3098b.svg" alt="-r/(kv)" align="middle" /> 与 <img src="equations/inline-fcd55b8b3b3a.svg" alt="-h/u" align="middle" />。本栏保留可复算的导数；在 <img src="equations/inline-0ed0ccd6a9db.svg" alt="a\le eb" align="middle" /> 下，严格负号的结论保持成立。</p>
<p><strong>与右列的对应。</strong> 两边都按“列原方程 → 乘子乘进去 → 两个偏导 → 参数控制符号 → Green 公式”的顺序计算。右列的增长项有弱阿利因子，需要重新选幂函数乘子并优化 <img src="equations/inline-055de4ec3d8e.svg" alt="\kappa" align="middle" />，这些增加的步骤完整保留。</p>
<p><a href="verify_source_global.py">来源模型代数核验</a> 逐式检查这里的 Jacobian、零流线导数与有界性恒等式。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们的数学操作</strong>
<p>对原始 F、G 选 B=x⁻¹(y/β)^(κ−1)，κ=2(rα/k)s²/d，逐项计算加权散度。</p>
<strong>2. 我们的数学操作</strong>
<p>记 L=k−1/α，散度上界含 (rα/k)(L−2s)；U1 条件 s≥L/2 保证负号，再与 12.1 的条件合用。</p>
<details><summary><strong>具体数学说明：12.2 的完整计算</strong></summary>
<p><strong>第一步：先证明共存点唯一，而且是 sink。</strong></p>
<p>共存点满足</p>
<p><img src="equations/math-cc283f909763.svg" alt="数学公式"></p>
<p>在 <code>(s,k)</code> 上定义</p>
<p><img src="equations/math-832bcce80288.svg" alt="数学公式"></p>
<p>U1 给出 <img src="equations/inline-d40c00f841ee.svg" alt="s\ge x_p" align="middle" />，因此这一整段上 <img src="equations/inline-f2f17783e11b.svg" alt="f&#x27;(x)\le0" align="middle" />。于是</p>
<p><img src="equations/math-033e6a281769.svg" alt="数学公式"></p>
<p>连续且严格递减的函数恰有一个零点 <img src="equations/inline-4b68ab3847fe.svg" alt="X" align="middle" />。由于 <img src="equations/inline-b51db467d0c6.svg" alt="P(x)=-xh(x)" align="middle" />，在这个根上</p>
<p><img src="equations/math-18d6dc8faddb.svg" alt="数学公式"></p>
<p>所以这个唯一平衡点是双曲 sink。</p>
<p><strong>第二步：计算加权散度。</strong></p>
<p>设</p>
<p><img src="equations/math-e111eb58036c.svg" alt="数学公式"></p>
<p>这些只是辅助记号和乘子，没有改变模型的变量或时间。对任意 <img src="equations/inline-a43b4d231941.svg" alt="\kappa&gt;0" align="middle" />，<img src="equations/inline-df7e70e50215.svg" alt="B" align="middle" /> 在正象限内正且光滑。逐项求导：</p>
<p><img src="equations/math-1fcf4c31cc8f.svg" alt="数学公式"></p>
<p>因为 <img src="equations/inline-0dcb2824833a.svg" alt="y&gt;0" align="middle" />，捕食者相关的两项满足严格上界</p>
<p><img src="equations/math-bbeb1e5d3996.svg" alt="数学公式"></p>
<p>另外，对任意 <img src="equations/inline-17be29a8a74e.svg" alt="x&gt;0" align="middle" />，算术—几何平均不等式给出</p>
<p><img src="equations/math-1224f44f6221.svg" alt="数学公式"></p>
<p>所以归一到正因子 <img src="equations/inline-8e35c2cd3bf6.svg" alt="q" align="middle" /> 后的散度严格小于</p>
<p><img src="equations/math-c1ba7e4eefe9.svg" alt="数学公式"></p>
<p>这里除以正因子只用于判断符号，不是重新定义时间。用 <img src="equations/inline-9f720dd59019.svg" alt="em/\beta=d/s" align="middle" />，选择使该上界最小的</p>
<p><img src="equations/math-2b395c03b1b2.svg" alt="数学公式"></p>
<p>代回得到</p>
<p><img src="equations/math-fe9a70883518.svg" alt="数学公式"></p>
<p>因此实际加权散度处处严格为负。<strong>即使 U1 取等号，严格负性仍然成立</strong>，因为前面关于 <img src="equations/inline-0dcb2824833a.svg" alt="y&gt;0" align="middle" /> 的估计是严格的。</p>
<p><strong>第三步：为什么负散度禁止闭合轨道？</strong></p>
<p>假设存在正周期轨道，记它围成的内部区域为 <img src="equations/inline-559aead08264.svg" alt="A" align="middle" />。正象限是凸的，这个闭合轨道的内部仍处于正象限；<img src="equations/inline-df7e70e50215.svg" alt="B" align="middle" /> 在其上无奇点。向量场沿轨道切向运动，所以穿过轨道的法向通量为零；乘正函数 <img src="equations/inline-df7e70e50215.svg" alt="B" align="middle" /> 后仍然切向。Green 公式却给出</p>
<p><img src="equations/math-4b144a32ce02.svg" alt="数学公式"></p>
<p>矛盾。故没有正周期轨道。结合第一步的唯一 sink 与 12.1 的紧致极限集论证，所有正初值均收敛到它。</p>
</details>
</td>
</tr></tbody>
</table>

### 12.3 U2：选择权重，让混合项抵消

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Cantrell–Cosner (2001)，Lemma 3.3，式 (3.8)–(3.10)，pp. 212–214</strong>：<a href="https://doi.org/10.1006/jmaa.2000.7343">论文 DOI</a>。左列完整展开该论文自己的增长方程、两个对数函数、权重选择与负号估计；右列对我们的弱阿利模型完成相同层次的计算。</p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>1. 论文实际研究的系统与平衡关系。</strong> Cantrell–Cosner 的式 (3.1) 为
<img src="equations/math-b430bcc86852.svg" alt="\dot u=u\left(1-u-\frac{Av}{Q}\right),\qquad\dot v=v\left(-D+\frac{Eu}{Q}\right),\qquad Q=1+Bu+Cv," />
其中 <img src="equations/inline-9cd072b093e7.svg" alt="A,B,C,D,E&gt;0" align="middle" />。当 <img src="equations/inline-9d985fe75a12.svg" alt="E&gt;(B+1)D" align="middle" /> 时有唯一正平衡点，记为 <img src="equations/inline-934afc8ce42b.svg" alt="(U,V)" align="middle" />。置 <img src="equations/inline-fb71cc7e70d6.svg" alt="Q_*=1+BU+CV" align="middle" />，其平衡条件是
<img src="equations/math-108314ab31c5.svg" alt="1-U=\frac{AV}{Q_*},\qquad D=\frac{EU}{Q_*}." />
<img src="equations/inline-ce838ba421b3.svg" alt="u,v" align="middle" /> 是论文中的符号；右列仍使用我们模型的原始 <img src="equations/inline-968e772cf168.svg" alt="x,y" align="middle" /> 和参数。</p>
<p><strong>2. 原文选取哪两个函数？</strong> 论文定义
<img src="equations/math-492970831347.svg" alt="V_1=u-U-U\ln\frac uU,\qquad V_2=v-V-V\ln\frac vV." />
求导得到
<img src="equations/math-6f0636ebc83c.svg" alt="\partial_uV_1=1-\frac Uu,\quad\partial_{uu}V_1=\frac U{u^2}&gt;0," />
第二个函数同理。因此两者在各自的平衡坐标处取得唯一最小值零，并在变量趋零或趋无穷时发散。正权重相加后的子水平集将有界且远离坐标轴。</p>
<p><strong>3. 逐项算 <img src="equations/inline-4e609b824e3f.svg" alt="\dot V_1" align="middle" />，对应原文 (3.8)。</strong> 记 <img src="equations/inline-f6a6501ad854.svg" alt="a=u-U" align="middle" />、<img src="equations/inline-305c552241d1.svg" alt="b=v-V" align="middle" />。先代入方程和第一条平衡关系：
<img src="equations/math-41e1f2deacc8.svg" alt="\dot V_1=a\left[-a+\frac{AV}{Q_*}-\frac{Av}{Q}\right]." />
通分的关键分子是
<img src="equations/math-24a8b64e033c.svg" alt="VQ-vQ_*=BV(u-U)-(1+BU)(v-V)=BVa-(1+BU)b." />
于是
<img src="equations/math-e874545793a2.svg" alt="\dot V_1=-a^2+\frac{ABV}{QQ_*}a^2-\frac{A(1+BU)}{QQ_*}ab." />
这一步把猎物自身的负平方项和捕食产生的混合项明确分开。</p>
<p><strong>4. 逐项算 <img src="equations/inline-1c9833540831.svg" alt="\dot V_2" align="middle" />，对应原文 (3.9)。</strong> 用第二条平衡关系，
<img src="equations/math-3983a357a469.svg" alt="\dot V_2=Eb\left(\frac uQ-\frac U{Q_*}\right)." />
通分时
<img src="equations/math-015c6fd5132a.svg" alt="uQ_*-UQ=(1+CV)(u-U)-CU(v-V)=(1+CV)a-CUb," />
因此
<img src="equations/math-070aa426b6ee.svg" alt="\dot V_2=\frac{E(1+CV)}{QQ_*}ab-\frac{ECU}{QQ_*}b^2." /></p>
<p><strong>5. 原文的权重怎样解出来？</strong> 令 <img src="equations/inline-a9b0ee310862.svg" alt="V_L=V_1+\theta V_2" align="middle" />。混合项系数为
<img src="equations/math-2ec9d537a3d5.svg" alt="\frac{-A(1+BU)+\theta E(1+CV)}{QQ_*}." />
令分子为零，唯一正选择为
<img src="equations/math-e4b213df3a27.svg" alt="\theta=\frac{A(1+BU)}{E(1+CV)}." />
于是得到原文式 (3.10)：
<img src="equations/math-a254ba4b8777.svg" alt="\dot V_L=\left[-1+\frac{ABV}{QQ_*}\right]a^2-\frac{ACU(1+BU)}{(1+CV)QQ_*}b^2." />
权重来自消去混合项的方程，不能只凭“加权对数函数”这个名称省略。</p>
<p><strong>6. 参数条件在哪一步使用？</strong> 因为 <img src="equations/inline-ddf5d989d624.svg" alt="Q\ge1" align="middle" /> 且 <img src="equations/inline-b3136ecd0f9d.svg" alt="AV/Q_*=1-U" align="middle" />，
<img src="equations/math-b25ec2f53331.svg" alt="-1+\frac{ABV}{QQ_*}\le-1+\frac{ABV}{Q_*}=-1+B(1-U)." />
Lemma 3.3 要求
<img src="equations/math-61f06a5348cf.svg" alt="B(1-U)&lt;1." />
它使 <img src="equations/inline-f8ccb1fd0b12.svg" alt="a^2" align="middle" /> 的系数严格为负；<img src="equations/inline-28bca16a818c.svg" alt="b^2" align="middle" /> 的系数因所有参数与 <img src="equations/inline-a25513c7e0f6.svg" alt="U" align="middle" /> 为正，也严格为负。故除 <img src="equations/inline-934afc8ce42b.svg" alt="(U,V)" align="middle" /> 外，<img src="equations/inline-33a1df90ff09.svg" alt="\dot V_L&lt;0" align="middle" />。</p>
<p><strong>7. 从导数到全局结论。</strong> <img src="equations/inline-6e16235fa581.svg" alt="V_L\ge0" align="middle" /> 且只有平衡点为零，子水平集紧致并留在正象限。沿轨道 <img src="equations/inline-339f3ef94154.svg" alt="V_L" align="middle" /> 下降，故轨道留在自己的子水平集内。唯一可能的零导数极限状态为 <img src="equations/inline-934afc8ce42b.svg" alt="(U,V)" align="middle" />；严格 Lyapunov 原理给出它的全局渐近稳定性。这正是 Lemma 3.3 的结论。</p>
<p><strong>与右列的对应。</strong> 两个模型都有捕食交叉项，但分母和猎物增长函数不同。论文的 <img src="equations/inline-2b4af44cb173.svg" alt="\theta" align="middle" /> 乘在捕食者函数前；右列采用 <img src="equations/inline-be8d487ffac5.svg" alt="V=cH(x,X)+H(y,Y)" align="middle" />，其 <img src="equations/inline-ddebaf79f5b1.svg" alt="c=e(\beta+Y)/\beta" align="middle" /> 乘在猎物函数前。各自的权重都由各自的混合项系数等于零得到。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们的数学操作</strong>
<p>对 <img src="equations/inline-eff29e574196.svg" alt="E_2=(X,Y)" align="middle" />，取 <img src="equations/inline-8d6d65be0776.svg" alt="H(v,v_*)=v-v_*-v_*\ln(v/v_*)" align="middle" />，并使用 <img src="equations/inline-be8d487ffac5.svg" alt="V=cH(x,X)+H(y,Y)" align="middle" />、<img src="equations/inline-ddebaf79f5b1.svg" alt="c=e(\beta+Y)/\beta" align="middle" />。权重乘在猎物项前；下面逐项求导并消去混合项。</p>

<strong>2. 我们的数学操作</strong>
<p>代入 f(x)=r(1−x/k)(1+αx)，U2：s≥(k−1/α)(1−r/m) 保证 V̇ 的符号，得到正象限内向 E₂ 的全局收敛。</p>
<details><summary><strong>具体数学说明：12.3 的完整计算</strong></summary>
<p><strong>第一步：U2 保证存在一个 <img src="equations/inline-553e78873b57.svg" alt="X\ge L" align="middle" /> 的共存点。</strong></p>
<p>首先，<img src="equations/inline-d8422f41151f.svg" alt="0&lt;s&lt;k" align="middle" /> 给出 <img src="equations/inline-08135b6e1a4d.svg" alt="P(s)=-sf(s)&lt;0&lt;P(k)=m(k-s)" align="middle" />，因此至少存在一个可行根。</p>
<p>若 <img src="equations/inline-9bc2e1a3bcc0.svg" alt="s\ge L" align="middle" />，任意可行根都满足 <img src="equations/inline-4789942c149a.svg" alt="X&gt;s\ge L" align="middle" />。若 <img src="equations/inline-d83d25112340.svg" alt="s&lt;L" align="middle" />，由于 <img src="equations/inline-00a082e78640.svg" alt="f(L)=r" align="middle" />，</p>
<p><img src="equations/math-4dc2f0cfc288.svg" alt="数学公式"></p>
<p>介值定理给出 <img src="equations/inline-ab59d5a30894.svg" alt="X\in[L,k)" align="middle" />；且 <img src="equations/inline-71c222a1b90b.svg" alt="L&gt;s" align="middle" />，所以它可行。取对应的 <img src="equations/inline-56fa7a1dd84b.svg" alt="Y=emX/d-\beta&gt;0" align="middle" />。这一阶段不需要预先假设唯一性。</p>
<p><strong>第二步：构造一个以该平衡点为唯一最低点的函数。</strong></p>
<p>定义</p>
<p><img src="equations/math-ee098b2c4829.svg" alt="数学公式"></p>
<p>因为 <img src="equations/inline-7dd79d86fd4e.svg" alt="H_v=1-v_*/v" align="middle" />、<img src="equations/inline-d1d742251767.svg" alt="H_{vv}=v_*/v^2&gt;0" align="middle" />，<img src="equations/inline-44bd7ae60f47.svg" alt="H" align="middle" /> 在 <img src="equations/inline-e21c87f05043.svg" alt="v=v_*" align="middle" /> 取得唯一最小值零。并且 <img src="equations/inline-9e2117a79468.svg" alt="v\to0^+" align="middle" /> 或 <img src="equations/inline-5ed4f98fae98.svg" alt="v\to\infty" align="middle" /> 时 <img src="equations/inline-b81dcfd1b0e5.svg" alt="H\to\infty" align="middle" />。</p>
<p>选取正权重</p>
<p><img src="equations/math-5ae040e4d086.svg" alt="数学公式"></p>
<p>于是 <img src="equations/inline-784ff44656ea.svg" alt="V\ge0" align="middle" />，且只有在 <code>(X,Y)</code> 等于零。有限的子水平集 <img src="equations/inline-48e23744e118.svg" alt="\{V\le V_0\}" align="middle" /> 有界，并与两条坐标轴保持正距离。</p>
<p><strong>第三步：为什么正好选这个权重？</strong></p>
<p>利用平衡条件写成差值形式：</p>
<p><img src="equations/math-8a300cf5bf16.svg" alt="数学公式"></p>
<p>沿轨迹求导，</p>
<p><img src="equations/math-40efa3cc159f.svg" alt="数学公式"></p>
<p>含有 <code>(x-X)(y-Y)</code> 的两项之和为</p>
<p><img src="equations/math-6d2869bdf553.svg" alt="数学公式"></p>
<p>等号正是由 <img src="equations/inline-ddebaf79f5b1.svg" alt="c=e(\beta+Y)/\beta" align="middle" /> 保证的。因此</p>
<p><img src="equations/math-14e8f67369a7.svg" alt="数学公式"></p>
<p><strong>第四步：弱阿利项为何需要 <img src="equations/inline-553e78873b57.svg" alt="X\ge L" align="middle" />？</strong></p>
<p>由 <img src="equations/inline-1ce010911107.svg" alt="f(x)=r+bx-ax^2" align="middle" />、<img src="equations/inline-31e1222f5f50.svg" alt="b=aL" align="middle" />，有</p>
<p><img src="equations/math-83d435307baf.svg" alt="数学公式"></p>
<p>所以完整导数是</p>
<p><img src="equations/math-1028d5ff1156.svg" alt="数学公式"></p>
<p>在正象限内，<img src="equations/inline-553e78873b57.svg" alt="X\ge L" align="middle" /> 保证 <img src="equations/inline-7948fac5bd80.svg" alt="x+X-L\ge x&gt;0" align="middle" />。其余系数也严格为正，故</p>
<p><img src="equations/math-d28489fc6311.svg" alt="数学公式"></p>
<p><strong>U2 取等号也没有问题。</strong> 即使得到 <img src="equations/inline-c758a2b07548.svg" alt="X=L" align="middle" />，上述因子仍是 <img src="equations/inline-17be29a8a74e.svg" alt="x&gt;0" align="middle" />。</p>
<p><strong>第五步：唯一性与全局渐近稳定性。</strong></p>
<p>若还有另一个正平衡点，它作为常值解应满足 <img src="equations/inline-8e156fd87001.svg" alt="\dot V=0" align="middle" />，与上面的唯一零点矛盾，故共存点唯一。任意正初值所在的 <img src="equations/inline-de5a6f78116e.svg" alt="V" align="middle" /> 子水平集紧致且正向不变；严格 Lyapunov 判据或 LaSalle 不变性原理使轨迹收敛到唯一的零导数点。<img src="equations/inline-de5a6f78116e.svg" alt="V" align="middle" /> 在它附近正定也给出稳定性，因此得到全局渐近稳定性。</p>
<p>文献提供的是加权消项的方法。本模型的增长函数、权重、参数条件与上述导数都已在这里重新代入并验证。</p>
</details>
</td>
</tr></tbody>
</table>

### 12.4 如何读懂“两个充分条件”与“九个检验”

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Cantrell–Cosner (2001)，Lemma 3.3 后的参数讨论，式 (3.5)–(3.7)，p. 212</strong>：<a href="https://doi.org/10.1006/jmaa.2000.7343">论文 DOI</a>。原文把涉及未知平衡点的稳定条件化为显式参数不等式；左侧把省略的代数补齐，右侧比较我们 U1、U2 的参数覆盖范围。</p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<p><strong>1. 原文先给出哪个判据？</strong> 延续 12.3，论文的充分条件为
<img src="equations/math-61f06a5348cf.svg" alt="B(1-U)&lt;1." />
如果 <img src="equations/inline-a7df9d3aa024.svg" alt="B\le1" align="middle" />，由于 <img src="equations/inline-a0ba4f2e162f.svg" alt="0&lt;U&lt;1" align="middle" />，就有 <img src="equations/inline-e44f077441f4.svg" alt="B(1-U)&lt;1" align="middle" />，条件自动成立。真正需要比较参数的是 <img src="equations/inline-70fd8f69666a.svg" alt="B&gt;1" align="middle" />，此时条件等价于
<img src="equations/math-a3801894f3a8.svg" alt="U&gt;u_c:=1-\frac1B=\frac{B-1}{B}." /></p>
<p><strong>2. 消去捕食者，得到平衡点方程。</strong> 平衡关系给出
<img src="equations/math-696cc96125c8.svg" alt="V=\frac{(E-BD)U-D}{CD},\qquad AV=\frac ED\,U(1-U)." />
消去 <img src="equations/inline-de5a6f78116e.svg" alt="V" align="middle" /> 后，
<img src="equations/math-0d2316fc971a.svg" alt="R(U):=CEU^2+[A(E-BD)-CE]U-AD=0." />
这是论文式 (3.4) 中正根公式所对应的二次式。因为首项系数为正、常数项为负，两个根异号；因此在 <img src="equations/inline-db7dd4e33fa2.svg" alt="u&gt;0" align="middle" /> 上，<img src="equations/inline-0bcf5291c27c.svg" alt="R(u)&lt;0" align="middle" /> 正好表示 <img src="equations/inline-b7e3aa842d03.svg" alt="u&lt;U" align="middle" />。</p>
<p><strong>3. 用阈值代替未知根。</strong> 所以 <img src="equations/inline-2a5105b29532.svg" alt="U&gt;u_c" align="middle" /> 等价于 <img src="equations/inline-497068b2405d.svg" alt="R(u_c)&lt;0" align="middle" />。直接代入：
<img src="equations/math-cdc9cb8fb12d.svg" alt="R\!\left(\frac{B-1}{B}\right)=\frac{-CE(B-1)+AB[(B-1)E-B^2D]}{B^2}." />
<img src="equations/inline-a96fce3d605a.svg" alt="B^2&gt;0" align="middle" />、<img src="equations/inline-71aa6ef89735.svg" alt="E(B-1)&gt;0" align="middle" />，于是
<img src="equations/math-22e20d7c0857.svg" alt="C&gt;\frac{AB[(B-1)E-B^2D]}{E(B-1)}." />
这就是原文式 (3.6)，现在可见每一个因子从哪里来。</p>
<p><strong>4. 原文如何划分覆盖范围？</strong> 若
<img src="equations/math-f194ddfc5f6d.svg" alt="(B-1)E-B^2D&lt;0," />
则上式右端为负，而模型已有 <img src="equations/inline-13d9e355cf84.svg" alt="C&gt;0" align="middle" />，所以条件自动成立；这对应原文式 (3.7)。右端等于零时也自动成立。若右端为正，则足够大的干扰参数 <img src="equations/inline-6b23c0d5f35d.svg" alt="C" align="middle" /> 保证这个 Lyapunov 条件。原文进一步指出，不满足该充分判据时，系统需要其他稳定性分析，不能把“判据失败”直接改写为“平衡点不稳定”。</p>
<p><strong>5. 与右列比较条件的对应。</strong> 这里左列比较的是同一个来源判据在 <img src="equations/inline-a7df9d3aa024.svg" alt="B\le1" align="middle" />、<img src="equations/inline-70fd8f69666a.svg" alt="B&gt;1" align="middle" /> 以及分子正负下的参数范围。右列比较的是我们两个独立充分条件的阈值 <img src="equations/inline-c7104a438ffe.svg" alt="L/2" align="middle" /> 与 <img src="equations/inline-1b7fa53307a5.svg" alt="L(1-r/m)" align="middle" />。共同的数学动作是：先保留所有前提，把条件化成同一个待比较参数的下界，再按差的符号分区。左列的 <img src="equations/inline-ff247f13f3b0.svg" alt="A,B,C,D,E" align="middle" /> 不直接替换成右列参数。</p>

</details>
</td>
<td width="50%" valign="top">
<strong>1. 我们的数学操作</strong>
<p>小组报告列出 U1–U9 九项检验：U1–U4、U7 同时保证唯一性；U5、U6、U8、U9 还需独立核查唯一简单可行根。</p>
<strong>2. 我们的数学操作</strong>
<p>U1：s≥L/2；U2：s≥L(1−r/m)。m&lt;2r 时 U2 更宽松，m&gt;2r 时 U1 更宽松；展开处保留完整比较与符号核验。</p>
<details><summary><strong>具体数学说明：12.4 的完整计算</strong></summary>
<p>因为 <img src="equations/inline-4a8978f0e6a4.svg" alt="L&gt;0" align="middle" />，U1 的下界是 <code>L/2</code>，U2 的下界是 <img src="equations/inline-1b7fa53307a5.svg" alt="L(1-r/m)" align="middle" />。</p>
<p>- 若 <img src="equations/inline-9972b1fb36fa.svg" alt="m&lt;2r" align="middle" />，U2 的下界更低，覆盖更多 <img src="equations/inline-043a718774c5.svg" alt="s" align="middle" />。</p>
<p>- 若 <img src="equations/inline-b1e2be734ef8.svg" alt="m&gt;2r" align="middle" />，U1 的下界更低。</p>
<p>- 若 <img src="equations/inline-0a22281cc0f0.svg" alt="m=2r" align="middle" />，两者相同。</p>
<p>- 若 <img src="equations/inline-c37023835b34.svg" alt="m\le r" align="middle" />，U2 的下界非正，所以只要 <img src="equations/inline-d8422f41151f.svg" alt="0&lt;s&lt;k" align="middle" />，U2 自动满足。</p>
<p>两种检验都失败，仅表示这两条证明不能判定；不能据此断言一定振荡或不稳定。报告九个检验中，U1–U4、U7 自带唯一性结论；U5、U6、U8、U9 还需检查唯一简单可行根等各行条件。P13 会在多个平衡点的情形单独使用 U9 的“排除周期轨道”部分，不把它误写成唯一平衡点的全局稳定性。</p>
<p><a href="verify_global_tests.py">符号核验脚本</a> 精确检查 U1 散度、U2 混合项抵消及完整导数、U9 散度恒等式；<a href="figures/global-convergence.py">双语绘图代码</a> 使用原始时间求解模型，并检查三条轨迹的终点误差和 <img src="equations/inline-de5a6f78116e.svg" alt="V" align="middle" /> 的下降。<a href="figures/global-convergence-values.json">示例参数与平衡点数据</a> 可直接复算。</p>
</details>
</td>
</tr></tbody>
</table>


**报告对应位置：** [Group 2 Report v9](../references/report-v9/Report_Group2_v9.pdf)，Theorem 3.3 及其九项充分检验（U1–U9）。本页右列展开其中 U1、U2 的完整计算并比较适用条件；左列给出所调查来源的实际数学过程。
