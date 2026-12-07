[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 05](../Detailed%20Explanation%20for%20Slide%2005/README.md) · [下一页：Slide 07](../Detailed%20Explanation%20for%20Slide%2007/README.md)

# Slide 06 — 折叠分岔：平衡点怎样产生与消失？

> 折叠分岔

沿同一个参数族跟踪平衡点，解释两次接触怎样改变共存状态的数量。

## 01 — Mathematical Questions（数学问题）

- 改变捕食强度 m 时，为什么共存平衡点数量会经历 1 → 3 → 1？
- 两个折点怎样由平衡方程求出来，接触的是哪两条分支？
- 还需检查哪些条件，才能把二重根认定为二维系统中的普通鞍结分岔？

## 02 — Main Results（核心结果）

### 先读图：一条竖线代表一组参数

横轴是**参数 $`m`$**，纵轴是**平衡猎物密度 $`X`$**。固定一个 $`m`$，竖线与分支有几个不同交点，就有几个不同共存平衡点；捕食者坐标随后由 $`Y=mX-8/3`$ 确定。

![两个折点及固定参数下的共存平衡点数量](figures/fold-branches-zh.svg)

*图 6.1：使用幻灯片对应的原始参数精确绘制。颜色只区分低、中、高密度分支；稳定性由下一页判断。这是一张平衡点分支图，不能按时间轨迹来读。*

### 为什么恰好在这两个位置折叠？

本例取

![(r,k,\alpha,\beta,e,d) =\left(\frac{17}{3},\frac{17}{3},1,\frac83,1,1\right).](equations/math-8523aad4e193.svg)

代入 Slide 05 的平衡条件，得到

![P(X;m)=X^3-\frac{14}{3}X^2 +\left(m-\frac{17}{3}\right)X-\frac83.](equations/math-24025383fc64.svg)

两个根合并时，曲线在零点处同时具有零斜率，因此解

![\boxed{P(z;m_f)=0,\qquad P_X(z;m_f)=0.}](equations/math-6f4f7a8bb888.svg)

得到两个可行接触点：

![\boxed{(m_1,z_1)=(12,1),\qquad (m_2,z_2)=\left(\frac{37}{3},2\right).}](equations/math-f8f6a082aade.svg)

### 穿过折点以后发生什么？

| 参数范围 | 不同共存平衡点数 | 分支变化 |
|:---|:---:|:---|
| $`8/17\lt m\lt 12`$ | 1 | 只有高密度分支 |
| $`m=12`$ | 2 | 低、中分支在一个二重根处相遇 |
| $`12\lt m\lt 37/3`$ | 3 | 低、中、高三个简单根 |
| $`m=37/3`$ | 2 | 中、高分支在一个二重根处相遇 |
| $`m\gt 37/3`$ | 1 | 只有低密度分支 |

因此，随着 $`m`$ 增大，平衡点数量经历 **$`1\to3\to1`$**。两个折点处各有**一个二重根和一个简单根**，所以各有两个不同平衡点。这里的 $`8/17`$ 是本例的入侵阈值；阈值及以下没有正共存平衡点。

本例还满足普通 Fold 所需的非退化条件，详见 6.4。接下来 [Slide 07](../Detailed%20Explanation%20for%20Slide%2007/) 研究这些平衡点受到小扰动后会吸引还是排斥附近轨迹。

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

两列均保留可展开的完整数学说明：左列按原文的方程和定理位置逐步计算，右列给出本模型的对应推导。原文省略而在这里补出的代数步骤已在相应位置说明。

### 6.1 · 在原参数族中求分支

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998)，§3.2，式 (3.1)。</strong> 完整求出原文抛物线分支、参数投影、驻点与每侧根数。</p>
<p><a href="https://doi.org/10.1007/b98848">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原文实际分析的平衡曲线</h4>
<p><strong>Kuznetsov (1998)，第二版 §3.2，式 (3.1)、Figures 3.2–3.3，印刷页 80–82。</strong> <a href="https://doi.org/10.1007/b98848">专著</a> · <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=101">可读原文</a>。本节复现其标量模型</p>
<p><img src="equations/math-8bcf78a13488.svg" alt="\dot u=\mu+u^2=:F(u,\mu)." /></p>
<p>这里把书中的状态 <img src="equations/inline-2d711642b726.svg" alt="x" align="middle" /> 和参数 <img src="equations/inline-4893e9df8b54.svg" alt="\alpha" align="middle" /> 记为 <img src="equations/inline-53a03cedae9b.svg" alt="u,\mu" align="middle" />，避免与右列猎物密度及弱阿利参数混淆；只改记号。</p>
<h4>第一步：求出整条平衡流形</h4>
<p>平衡要求 <img src="equations/inline-5e0edc1378d1.svg" alt="F=0" align="middle" />，所以</p>
<p><img src="equations/math-3d9c82ca1a23.svg" alt="\mu+u^2=0\iff\mu=-u^2." /></p>
<p>当用状态作为参数时，全部平衡点构成光滑抛物线 <img src="equations/inline-848b7e0769f4.svg" alt="(\mu(u),u)=(-u^2,u)" align="middle" />。把参数作为横轴、平衡状态作为纵轴，就是书中 Figure 3.3 的分支图。</p>
<h4>第二步：定位投影的折点</h4>
<p><img src="equations/math-25991ff2f346.svg" alt="\mu&#x27;(u)=-2u,\qquad \mu&#x27;&#x27;(u)=-2." /></p>
<p>驻点只有 <img src="equations/inline-953a947a0a53.svg" alt="u=0" align="middle" />，相应参数 <img src="equations/inline-dfbb7bf5e62b.svg" alt="\mu=0" align="middle" />。二阶导数非零，说明曲线在这里确实折返。参数投影的导数为零，但平衡曲线本身的切向量</p>
<p><img src="equations/math-8ac8da8c0635.svg" alt="\frac d{du}(\mu(u),u)=(-2u,1)" /></p>
<p>从不为零，所以曲线本身没有断裂或尖角。</p>
<h4>第三步：用单调区间数交点</h4>
<p>在 <img src="equations/inline-58ff1ed479e3.svg" alt="u&lt;0" align="middle" /> 上 <img src="equations/inline-f7243b8da2d4.svg" alt="\mu&#x27;(u)&gt;0" align="middle" />；在 <img src="equations/inline-db7dd4e33fa2.svg" alt="u&gt;0" align="middle" /> 上 <img src="equations/inline-65bf0d8b859c.svg" alt="\mu&#x27;(u)&lt;0" align="middle" />。因此：</p>
<p><img src="equations/math-9e19f8bf0f15.svg" alt="\begin{array}{c|c}
\mu&lt;0&amp;u_\pm=\pm\sqrt{-\mu}\quad\text{两个不同平衡点}\\
\mu=0&amp;u=0\quad\text{一个二重平衡根}\\
\mu&gt;0&amp;\text{无平衡点}
\end{array}" /></p>
<p>这里是一个局部 fold，所以一次只产生或消失一对点。右列的完整三次分支有两个不同的 fold，因而组合成 <img src="equations/inline-ec1aba1366ed.svg" alt="1\to3\to1" align="middle" /> 的根数变化。</p>
<h4>第四步：核对隐式求导公式</h4>
<p>对 <img src="equations/inline-3d3afcb3b995.svg" alt="F(u(\mu),\mu)=0" align="middle" /> 求导：</p>
<p><img src="equations/math-548c99f110ef.svg" alt="F_u\frac{du}{d\mu}+F_\mu=0,
\qquad \frac{du}{d\mu}=-\frac1{2u}." /></p>
<p>在折点 <img src="equations/inline-aafbadce0a1f.svg" alt="F_u=0" align="middle" />，不能再把状态写成参数的单值光滑函数；反向表示 <img src="equations/inline-f90e19091824.svg" alt="\mu=-u^2" align="middle" /> 却一直有效。右列采用 <img src="equations/inline-60876ed14289.svg" alt="m=\mu(X)" align="middle" /> 也是这个原因，并将实际分支的驻点具体解成 <img src="equations/inline-9f2b92b43318.svg" alt="X=1,2" align="middle" />。</p>

</details>
</td>
<td width="50%" valign="top">
<p>对本模型解 m=μ(X)，再对 X 求导并因式分解 μ'(X)。在生态可行区间恰有 X=1、2 两个驻点。 得到 m₁=12、m₂=37/3。对应区间的竖直参数切片分别有 1、3、1 个不同的共存平衡点。</p>
<details><summary><strong>具体数学说明：6.1 本模型完整推导</strong></summary>
<h6>从消元公式出发</h6>
<p>原始系统为</p>
<p><img src="equations/math-33ec4437b724.svg" alt="\dot x=F(x,y)=xf(x)-\frac{mxy}{\beta+y},"></p>
<p><img src="equations/math-233545f539b1.svg" alt="\dot y=G(x,y) =y\left(\frac{emx}{\beta+y}-d\right), \qquad f(x)=r(1-x/k)(1+\alpha x)."></p>
<p>这里保留原始密度、参数和时间。对共存平衡点 <code>(X,Y)</code>，捕食者零增长条件给出</p>
<p><img src="equations/math-93819f06e2d4.svg" alt="Y=\frac{em}{d}X-\beta."></p>
<p>代回猎物方程：</p>
<p><img src="equations/math-d6955a69177b.svg" alt="P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0."></p>
<p>本例的增长函数为</p>
<p><img src="equations/math-acc82b2ae370.svg" alt="f(X)=\left(\frac{17}{3}-X\right)(1+X) =\frac{17}{3}+\frac{14}{3}X-X^2."></p>
<p>所以</p>
<p><img src="equations/math-c5df965f13ad.svg" alt="P(X;m)=X^3-\frac{14}{3}X^2 +\left(m-\frac{17}{3}\right)X-\frac83, \qquad Y=mX-\frac83."></p>
<h6>将分支写成参数关于平衡密度的函数</h6>
<p>对 <img src="equations/inline-f0688a8d659a.svg" alt="X\gt 0" align="middle" />，将 <img src="equations/inline-0cc9dc181c0b.svg" alt="P=0" align="middle" /> 除以 <img src="equations/inline-4b68ab3847fe.svg" alt="X" align="middle" />：</p>
<p><img src="equations/math-01f0b6e0e6fb.svg" alt="\boxed{m=\mu(X) =\frac{17}{3}+\frac{14}{3}X-X^2+\frac{8}{3X}.}"></p>
<p>因此画图时可以取一系列 <img src="equations/inline-4b68ab3847fe.svg" alt="X" align="middle" />，直接画出 <img src="equations/inline-8086f0d7b6db.svg" alt="(\mu(X),X)" align="middle" />。这能保留折点处的竖直切线，不需要在附近强行把 <img src="equations/inline-4b68ab3847fe.svg" alt="X" align="middle" /> 写成单值函数 <img src="equations/inline-bbf8699630ce.svg" alt="X(m)" align="middle" />。</p>
<p>沿分支，</p>
<p><img src="equations/math-a16671550070.svg" alt="Y=\mu(X)X-\frac83=Xf(X)."></p>
<p>于是 <img src="equations/inline-a8f3a0cec371.svg" alt="0\lt X\lt k=17/3" align="middle" /> 时 <img src="equations/inline-101e2f8f84da.svg" alt="Y\gt 0" align="middle" />，这一整段分支生态可行。入侵端点为</p>
<p><img src="equations/math-beae9683108c.svg" alt="\mu(k)=\frac{8}{3k}=\frac8{17}=m_c."></p>
<h6>解折点条件</h6>
<p>对恒等式 <img src="equations/inline-0c87f4bb1d33.svg" alt="P(X;\mu(X))=0" align="middle" /> 求导：</p>
<p><img src="equations/math-2a7c75b1541f.svg" alt="P_X+P_m\mu'(X)=0."></p>
<p>由于 <img src="equations/inline-44f78f3c003f.svg" alt="P_m=X\gt 0" align="middle" />，所以 <img src="equations/inline-2b97b14307f6.svg" alt="P_X=0" align="middle" /> 等价于 <img src="equations/inline-324cad1df59a.svg" alt="\mu&#x27;(X)=0" align="middle" />。注意 <img src="equations/inline-1f3b787137f1.svg" alt="s=8/(3m)" align="middle" /> 也随 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 改变；从 <img src="equations/inline-3225c47a30be.svg" alt="P=mX-8/3-Xf(X)" align="middle" /> 求偏导，可避免误把 <img src="equations/inline-49f3b852810c.svg" alt="P_m" align="middle" /> 写成 <code>X-s</code>。</p>
<p>现在计算</p>
<p><img src="equations/math-c814f7a2f041.svg" alt="\begin{aligned} \mu'(X) &amp;=\frac{14}{3}-2X-\frac{8}{3X^2}\\ &amp;=-\frac{2(X-1)(X-2)(3X+2)}{3X^2}. \end{aligned}"></p>
<p>三个代数零点中，<img src="equations/inline-5d87158f9c93.svg" alt="X=-2/3" align="middle" /> 不可行，正零点只有</p>
<p><img src="equations/math-9f47b59669ba.svg" alt="z_1=1,\qquad z_2=2."></p>
<p>代回分支：</p>
<p><img src="equations/math-bb9ebf00c5e3.svg" alt="\mu(1)=12,\qquad \mu(2)=\frac{37}{3}."></p>
<p>而且</p>
<p><img src="equations/math-f656bb1da683.svg" alt="\mu''(X)=-2+\frac{16}{3X^3}, \qquad \mu''(1)=\frac{10}{3}&gt;0, \quad \mu''(2)=-\frac43&lt;0."></p>
<p>所以 <img src="equations/inline-23a40b81cf3e.svg" alt="X=1" align="middle" /> 是 <img src="equations/inline-492247e1bab1.svg" alt="\mu" align="middle" /> 的严格局部最小点，<img src="equations/inline-f0f6101fa1a7.svg" alt="X=2" align="middle" /> 是严格局部最大点。将图的坐标顺序写成 <code>(m,X)</code> 后，它们正是图 6.1 的两个转向点。</p>
<h6>单调区间直接给出根的数量</h6>
<p>• 在 <img src="equations/inline-67f0627035a2.svg" alt="0\lt X\lt 1" align="middle" />，<img src="equations/inline-7b343a3033ea.svg" alt="\mu&#x27;\lt 0" align="middle" />；<img src="equations/inline-492247e1bab1.svg" alt="\mu" align="middle" /> 从 <img src="equations/inline-f6883de58558.svg" alt="+\infty" align="middle" /> 降到 <code>12</code>。</p>
<p>• 在 <img src="equations/inline-6599529a09f9.svg" alt="1\lt X\lt 2" align="middle" />，<img src="equations/inline-847b946676b7.svg" alt="\mu&#x27;\gt 0" align="middle" />；<img src="equations/inline-492247e1bab1.svg" alt="\mu" align="middle" /> 从 <code>12</code> 升到 <code>37/3</code>。</p>
<p>• 在 <img src="equations/inline-53c9fb5c014d.svg" alt="2\lt X\lt 17/3" align="middle" />，<img src="equations/inline-7b343a3033ea.svg" alt="\mu&#x27;\lt 0" align="middle" />；<img src="equations/inline-492247e1bab1.svg" alt="\mu" align="middle" /> 从 <code>37/3</code> 降到 <code>8/17</code>。</p>
<p>每个区间内 <img src="equations/inline-492247e1bab1.svg" alt="\mu" align="middle" /> 都严格单调，因此固定一个参数 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" />，在各区间至多有一个解。这就严格给出了正文中的五种计数，且没有遗漏其他可行根。在 <code>(m,X)</code> 图中，同一个操作就是用竖线数交点。</p>
</details>
</td>
</tr></tbody>
</table>

### 6.2 · 核对碰撞的是哪两个根

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998)，Lemma 3.1。</strong> 从根的因式分解、斜率，到高阶扰动后的隐函数与轨道对应映射。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=101">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原文怎样说明“二重根是两个点的碰撞”？</h4>
<p><strong>Kuznetsov (1998)，§3.2，式 (3.1) 与 Lemma 3.1，印刷页 80–83。</strong> <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf#page=101">原文</a>。先计算其精确正规形，再计算书中加入高阶项后的模型。</p>
<h4>第一步：在碰撞前把两个根因式分解</h4>
<p>当 <img src="equations/inline-df3363db68aa.svg" alt="\mu&lt;0" align="middle" />，令 <img src="equations/inline-7f08488cc73b.svg" alt="a=\sqrt{-\mu}&gt;0" align="middle" />，有</p>
<p><img src="equations/math-8a56b8de1117.svg" alt="F(u,\mu)=u^2-a^2=(u+a)(u-a)." /></p>
<p>因此 <img src="equations/inline-baac7c703e2c.svg" alt="u_-=-a,u_+=a" align="middle" />。其间距为 <img src="equations/inline-5ddecac7f316.svg" alt="2a=2\sqrt{-\mu}" align="middle" />；当 <img src="equations/inline-f727f2d1ea89.svg" alt="\mu\uparrow0" align="middle" />，两点同时靠近零，距离趋零。在 <img src="equations/inline-dfbb7bf5e62b.svg" alt="\mu=0" align="middle" />，<img src="equations/inline-780a94683d53.svg" alt="F=u^2" align="middle" /> 只有一个不同零点，但代数重数为二。</p>
<h4>第二步：同时核对根处斜率</h4>
<p><img src="equations/math-783cc49a6e5d.svg" alt="F_u(u_-)=2u_-=-2a&lt;0,\qquad F_u(u_+)=2a&gt;0." /></p>
<p>在一维系统中，负斜率使左右两侧箭头朝向平衡点，正斜率使箭头离开它。因此碰撞前是一个吸引点与一个排斥点。二维中还要看横向特征值，详见 6.4。</p>
<h4>第三步：跟着 Lemma 3.1 加入实际高阶扰动</h4>
<p>原文写</p>
<p><img src="equations/math-66cd9cf09e15.svg" alt="\dot v=G(v,\mu)=\mu+v^2+\psi(v,\mu),\qquad\psi=O(v^3)." /></p>
<p>因为 <img src="equations/inline-6573e07b2b80.svg" alt="G_\mu(0,0)=1" align="middle" />，隐函数定理给出平衡曲线 <img src="equations/inline-dea3cb913011.svg" alt="\mu=g(v)" align="middle" />。由</p>
<p><img src="equations/math-6926a4eccc69.svg" alt="g(v)+v^2+\psi(v,g(v))=0" /></p>
<p>得到 <img src="equations/inline-3e0f26af2d0c.svg" alt="g(0)=0,g&#x27;(0)=0,g&#x27;&#x27;(0)=-2" align="middle" />，故</p>
<p><img src="equations/math-ff641152c878.svg" alt="g(v)=-v^2+O(v^3)." /></p>
<p>局部曲线仍向同一侧折返：小负参数有两根，零参数有碰撞根，小正参数无根。原文这一步把“去掉高阶项”变成了有条件的数学结论。</p>
<h4>第四步：把原文的轨道对应映射算明确</h4>
<p>设扰动系统的两根为 <img src="equations/inline-4282e8ff2b0c.svg" alt="v_-(\mu)&lt;v_+(\mu)" align="middle" />。对 <img src="equations/inline-df3363db68aa.svg" alt="\mu&lt;0" align="middle" /> 取仿射映射</p>
<p><img src="equations/math-db9d70aebef7.svg" alt="H_\mu(u)=A(\mu)+B(\mu)u," /></p>
<p><img src="equations/math-cc7680c00e3e.svg" alt="A=\frac{v_++v_-}{2},\qquad B=\frac{v_+-v_-}{2\sqrt{-\mu}}&gt;0." /></p>
<p>直接代入可验证 <img src="equations/inline-45afd8d6f17d.svg" alt="H_\mu(u_-)=v_-" align="middle" />、<img src="equations/inline-e19d7e193f06.svg" alt="H_\mu(u_+)=v_+" align="middle" />。<img src="equations/inline-a567729466bc.svg" alt="B&gt;0" align="middle" /> 保证方向不反转；两个零点之间及两侧的向量场符号一致，因此该映射也对应连接轨道。对 <img src="equations/inline-8444cf39a2a9.svg" alt="\mu\ge0" align="middle" /> 书中取恒等映射。由 <img src="equations/inline-333703020435.svg" alt="v_\pm=\pm\sqrt{-\mu}+O(|\mu|)" align="middle" />，有 <img src="equations/inline-fdfd521834b7.svg" alt="A\to0,B\to1" align="middle" />。</p>
<p>右列则在两个具体临界参数处把三次式精确因式分解，从而识别究竟是低—中两根还是中—高两根碰撞，并保留第三个单根。</p>

</details>
</td>
<td width="50%" valign="top">
<p>我们在 m=12 和 m=37/3 各自精确因式分解 P，得到一个二重根与一个单根；通过 X 排序辨认低–中支和中–高支的碰撞。 两折点本身各有两个不同平衡点；中间区间三个，外部区间一个。数值根与解析重数对应核查。</p>
<details><summary><strong>具体数学说明：6.2 本模型完整推导</strong></summary>
<h6>第一次折叠：低、中分支相遇</h6>
<p>当 <img src="equations/inline-41cf579471bc.svg" alt="m=12" align="middle" />，</p>
<p><img src="equations/math-9049e45f2263.svg" alt="\boxed{P(X;12)=(X-1)^2\left(X-\frac83\right).}"></p>
<p>两个不同的猎物坐标是 <img src="equations/inline-23a40b81cf3e.svg" alt="X=1" align="middle" /> 和 <img src="equations/inline-4a9c555cab95.svg" alt="X=8/3" align="middle" />，对应</p>
<p><img src="equations/math-17bbbc5214ae.svg" alt="E_{\mathrm{double}}=\left(1,\frac{28}{3}\right), \qquad E_{\mathrm{simple}}=\left(\frac83,\frac{88}{3}\right)."></p>
<p><img src="equations/inline-23a40b81cf3e.svg" alt="X=1" align="middle" /> 是两个分支共享的一个位置；代数重数为二并不意味着这个位置有两个不同平衡点。</p>
<h6>第二次折叠：中、高分支相遇</h6>
<p>当 <img src="equations/inline-cc3c3bc74159.svg" alt="m=37/3" align="middle" />，</p>
<p><img src="equations/math-fed4981fb106.svg" alt="\boxed{P\left(X;\frac{37}{3}\right) =(X-2)^2\left(X-\frac23\right).}"></p>
<p>对应</p>
<p><img src="equations/math-de85b8e59082.svg" alt="E_{\mathrm{double}}=(2,22), \qquad E_{\mathrm{simple}}=\left(\frac23,\frac{50}{9}\right)."></p>
<p>所有这些点都满足 <img src="equations/inline-627e9d24fcd0.svg" alt="s\lt X\lt k" align="middle" /> 和 <img src="equations/inline-101e2f8f84da.svg" alt="Y\gt 0" align="middle" />。具体而言，第一个折点的 <img src="equations/inline-e58ef11a56e7.svg" alt="s=2/9" align="middle" />，第二个折点的 <img src="equations/inline-3dbff413b0ef.svg" alt="s=8/37" align="middle" />。</p>
<h6>从 Slide 05 的判别式再核对一次</h6>
<p>将本例的三次系数代入判别式，可以因式分解为</p>
<p><img src="equations/math-827f9daac794.svg" alt="\boxed{\Delta_P =-\frac4{27}(m-12)(3m-37)(9m+17).}"></p>
<p>对 <img src="equations/inline-79a8d9ae8061.svg" alt="m\gt 0" align="middle" />，最后一个因子始终为正。因此：</p>
<p>• <img src="equations/inline-929bdc671af8.svg" alt="m\lt 12" align="middle" /> 或 <img src="equations/inline-da237533ed20.svg" alt="m\gt 37/3" align="middle" /> 时，<img src="equations/inline-b3faa042ede8.svg" alt="\Delta_P\lt 0" align="middle" />，只有一个简单实根。</p>
<p>• <img src="equations/inline-dd29a7364bb7.svg" alt="12\lt m\lt 37/3" align="middle" /> 时，<img src="equations/inline-64646c213cd1.svg" alt="\Delta_P\gt 0" align="middle" />，有三个不同实根。</p>
<p>• 两个端点 <img src="equations/inline-211da77cc12e.svg" alt="\Delta_P=0" align="middle" />，上面的精确分解说明它们各为二重根加简单根，均不是三重根。</p>
<p>判断共存还要结合 <img src="equations/inline-f2feb8d88088.svg" alt="m\gt m_c=8/17" align="middle" />。在 <img src="equations/inline-182f3f24988e.svg" alt="0\lt m\lt m_c" align="middle" />，即使三次方程存在正实根，该根也不满足共存所需的 <img src="equations/inline-820101fd1003.svg" alt="X\lt k" align="middle" />。</p>
<h6>直接数值求根</h6>
<p>下面的数值只是核对；根的数量已由单调性与判别式证明。</p>
<table><tbody><tr><td><img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /></td><td>不同可行猎物坐标 <img src="equations/inline-4b68ab3847fe.svg" alt="X" align="middle" /></td></tr><tr><td><code>11.95</code></td><td><code>2.7128984154</code></td></tr><tr><td><code>73/6</code></td><td><code>0.7456525678,\ 1.4434943590,\ 2.4775197399</code></td></tr><tr><td><code>12.4</code></td><td><code>0.6433623360</code></td></tr></tbody></table>
<p>捕食者坐标统一由 <img src="equations/inline-a8e6dc99a765.svg" alt="Y=mX-8/3" align="middle" /> 恢复。图 6.1 的三条竖虚线取 <img src="equations/inline-ce2a4d8bbd36.svg" alt="m=11.92,\ 73/6,\ 12.42" align="middle" />，目的同样是展示一、三、一个交点。</p>
</details>
</td>
</tr></tbody>
</table>

### 6.3 · 计算分支分开的方向和速度

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998)，§§3.2–3.3。</strong> 从原文正规形完整推到平方根分支、发散斜率与高阶余项。</p>
<p><a href="https://doi.org/10.1007/b98848">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原文的平方根分支如何得到，为什么斜率发散？</h4>
<p><strong>Kuznetsov (1998)，§3.2 与 §3.3，印刷页 80–86。</strong> <a href="https://doi.org/10.1007/b98848">专著</a>。原文从 <img src="equations/inline-41e27882d7e9.svg" alt="\dot u=\mu+u^2" align="middle" /> 出发，并证明在非退化条件下高阶项保持局部 fold 结构。下面把其分支渐近步骤展开。</p>
<h4>第一步：正规形的根和速度是精确的</h4>
<p><img src="equations/math-e2213c456455.svg" alt="u_\pm(\mu)=\pm\sqrt{-\mu}\quad(\mu&lt;0)," /></p>
<p><img src="equations/math-db16a19fa112.svg" alt="\frac{du_+}{d\mu}=-\frac1{2\sqrt{-\mu}},\qquad
\frac{du_-}{d\mu}=\frac1{2\sqrt{-\mu}}." /></p>
<p>两个导数在 <img src="equations/inline-f727f2d1ea89.svg" alt="\mu\uparrow0" align="middle" /> 时绝对值趋于无穷。这是平衡状态对参数的变化速度，不能当作实际轨迹速度 <img src="equations/inline-51f3bbd15032.svg" alt="\dot u" align="middle" />；平衡点上的 <img src="equations/inline-51f3bbd15032.svg" alt="\dot u" align="middle" /> 始终为零。</p>
<h4>第二步：把一般接触点的 Taylor 系数保留下来</h4>
<p>对 <img src="equations/inline-8e8cbffbeac0.svg" alt="F(u,\mu)=0" align="middle" />，假设在原点</p>
<p><img src="equations/math-31d3c35901a2.svg" alt="F=F_u=0,\qquad a:=F_\mu\ne0,\qquad b:=\tfrac12F_{uu}\ne0." /></p>
<p>展开为</p>
<p><img src="equations/math-8d7d19e7d5a2.svg" alt="F(u,\mu)=a\mu+bu^2+O(\mu^2+|u\mu|+|u|^3)." /></p>
<p>主要平衡要求 <img src="equations/inline-2936aa45875f.svg" alt="u^2\sim-a\mu/b" align="middle" />，所以两根存在的一侧由 <img src="equations/inline-ab5912f005e9.svg" alt="-a\mu/b&gt;0" align="middle" /> 决定。原文正规形恰是 <img src="equations/inline-543252d4f3c3.svg" alt="a=b=1" align="middle" />，因此根在负参数侧。</p>
<h4>第三步：补出平方根余项的严格来源</h4>
<p>在存在根的一侧，写 <img src="equations/inline-f05b2ca0eda8.svg" alt="\mu=\sigma\varepsilon^2" align="middle" />，其中 <img src="equations/inline-499e9874fa32.svg" alt="\sigma=\pm1" align="middle" /> 固定，并令 <img src="equations/inline-256201c99411.svg" alt="u=\varepsilon v" align="middle" />。将上式除以 <img src="equations/inline-96c7394b81ea.svg" alt="\varepsilon^2" align="middle" />，得到</p>
<p><img src="equations/math-89f7db9098e7.svg" alt="0=a\sigma+bv^2+O(\varepsilon)." /></p>
<p>当 <img src="equations/inline-811586be156f.svg" alt="\varepsilon=0" align="middle" />，两根为 <img src="equations/inline-0e7c52c07c43.svg" alt="v_0^\pm=\pm\sqrt{-a\sigma/b}" align="middle" />；它们非零，所以关于 <img src="equations/inline-4c94485e0c21.svg" alt="v" align="middle" /> 的导数 <img src="equations/inline-3f4b68320c75.svg" alt="2bv_0^\pm" align="middle" /> 也非零。隐函数定理分别给出</p>
<p><img src="equations/math-e6384acfbe44.svg" alt="v^\pm(\varepsilon)=v_0^\pm+O(\varepsilon)." /></p>
<p>乘回 <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" />：</p>
<p><img src="equations/math-ecc27f5883eb.svg" alt="u_\pm(\mu)=\pm\sqrt{-a\mu/b}+O(|\mu|)." /></p>
<p>这是本页从原文非退化条件补出的详细渐近论证。代数变量 <img src="equations/inline-daec86669d42.svg" alt="\varepsilon" align="middle" /> 只用于证明根的阶数，不改变任何人口模型的时间尺度。</p>
<h4>第四步：检查碰撞之外的简单根</h4>
<p>原文 Lemma 3.1 的局部论证只关心靠近折点的一对根。若一个更大的方程还有根 <img src="equations/inline-88f0900b3225.svg" alt="u_o" align="middle" />，且 <img src="equations/inline-53674b9d0f50.svg" alt="F_u(u_o,\mu_0)\ne0" align="middle" />，普通隐函数定理会把它继续成光滑分支。因此一次局部 fold 不会自动消灭远处第三根。右列用实际 <img src="equations/inline-ac957fab481a.svg" alt="P_m,P_{XX}" align="middle" /> 给出两处不同的平方根系数，并独立确认第三根仍存在。</p>

</details>
</td>
<td width="50%" valign="top">
<p>我们分别计算两折点的 P_m=z&gt;0 和 P_XX，得到 u≈±√[−2P_m ν/P_XX]，确定根在哪一侧存在以及如何分开。 对原方程隐式求导 dX/dm=−P_m/P_X，折点 P_X=0 使分母消失；这反映分支几何折返，不是代数计算失败。</p>
<details><summary><strong>具体数学说明：6.3 本模型完整推导</strong></summary>
<p>在折点 <img src="equations/inline-dcb6b92c4765.svg" alt="(z,m_f)" align="middle" /> 附近，令</p>
<p><img src="equations/math-6f853169c424.svg" alt="u=X-z,\qquad \nu=m-m_f."></p>
<p>这里 <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" /> 是平衡密度的偏移，<img src="equations/inline-84eb2b123d11.svg" alt="\nu" align="middle" /> 是参数偏移。因为 <img src="equations/inline-2a8559a39981.svg" alt="P=P_X=0" align="middle" />，Taylor 展开从以下项开始：</p>
<p><img src="equations/math-bcebc2f218b3.svg" alt="P(z+u;m_f+\nu) =P_m\nu+\frac12P_{XX}u^2 +O(|u\nu|+|u|^3)."></p>
<p>本例的 <img src="equations/inline-5c62e091b8c0.svg" alt="P" align="middle" /> 对 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 为一次，对 <img src="equations/inline-4b68ab3847fe.svg" alt="X" align="middle" /> 为三次，上式可精确写为</p>
<p><img src="equations/math-6a04a4fd972e.svg" alt="\boxed{P(z+u;m_f+\nu) =z\nu+\nu u+\frac12P_{XX}u^2+u^3.}"></p>
<p>在两个新根存在的一侧，<img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" /> 的主阶满足</p>
<p><img src="equations/math-830390c8a33e.svg" alt="u^2\sim-\frac{2P_m\nu}{P_{XX}}."></p>
<p>因此</p>
<p><img src="equations/math-5e69f1e95028.svg" alt="\boxed{X_\pm =z\pm\sqrt{-\frac{2P_m(m-m_f)}{P_{XX}}} +O(|m-m_f|).}"></p>
<p>根能否存在，取决于根号内是否为正。更严格地，在选定的参数一侧令 <img src="equations/inline-d1f2d1f45ddd.svg" alt="\nu=\pm\varepsilon^2" align="middle" />、<img src="equations/inline-256201c99411.svg" alt="u=\varepsilon v" align="middle" />，将平衡方程除以 <img src="equations/inline-96c7394b81ea.svg" alt="\varepsilon^2" align="middle" />。当 <img src="equations/inline-811586be156f.svg" alt="\varepsilon=0" align="middle" /> 时，关于 <img src="equations/inline-4c94485e0c21.svg" alt="v" align="middle" /> 的二次方程具有两个非零简单根；隐函数定理将它们延续为 <img src="equations/inline-dc0acbed7ce4.svg" alt="v(\varepsilon)" align="middle" />，给出上面的余项阶。</p>
<h6>第一次折叠</h6>
<p>在 <img src="equations/inline-cce22bf18ddb.svg" alt="(m_f,z)=(12,1)" align="middle" />，</p>
<p><img src="equations/math-0d21d49d41d2.svg" alt="P_m=1,\qquad P_{XX}=-\frac{10}{3}."></p>
<p>所以两个邻近根只在 <img src="equations/inline-da8d392a9c91.svg" alt="m\gt 12" align="middle" /> 一侧出现：</p>
<p><img src="equations/math-fe6d1e3b65bc.svg" alt="\boxed{X_\pm=1\pm\sqrt{\frac35(m-12)}+O(m-12).}"></p>
<p>这就是随着 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 增加，低、中两条分支从接触点分开的原因。</p>
<h6>第二次折叠</h6>
<p>在 <img src="equations/inline-9a4a42a88676.svg" alt="(m_f,z)=(37/3,2)" align="middle" />，</p>
<p><img src="equations/math-8fd7258b1462.svg" alt="P_m=2,\qquad P_{XX}=\frac83."></p>
<p>两个邻近根只在 <img src="equations/inline-608b384b18c6.svg" alt="m\lt 37/3" align="middle" /> 一侧存在：</p>
<p><img src="equations/math-010cf9bc6adb.svg" alt="\boxed{X_\pm=2\pm \sqrt{\frac32\left(\frac{37}{3}-m\right)} +O\left(\frac{37}{3}-m\right).}"></p>
<p>随着 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 增加，中、高两条分支在折点相撞，越过折点后这一对实根消失。</p>
<h6>为什么另外一个简单根仍然存在？</h6>
<p>设接触处另外一个根为 <img src="equations/inline-9883bc44c473.svg" alt="X_o" align="middle" />。因式分解给出</p>
<p><img src="equations/math-43ef73dddb7d.svg" alt="P(X;m_f)=(X-z)^2(X-X_o), \qquad P_X(X_o;m_f)=(X_o-z)^2&gt;0."></p>
<p>因此隐函数定理保证 <img src="equations/inline-9883bc44c473.svg" alt="X_o" align="middle" /> 附近的根随 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 平滑延续，并保持可行。一次普通折叠局部改变的是<strong>两个</strong>不同平衡点的数量。</p>
</details>
</td>
</tr></tbody>
</table>

### 6.4 · 从代数接触到普通二维 fold

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998)，§3.3、Example 5.1、§5.4.2。</strong> 原文的平移、参数变换、中心投影与二次系数均逐步展开。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原文怎样把一般系统化到 fold 正规形？</h4>
<p><strong>Kuznetsov (1998)，§3.3，Theorems 3.1–3.2（印刷页 83–86）；§5.2 Example 5.1（页 159–160）；§5.4.2，式 (5.41)–(5.48)（页 172–174）。</strong> <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf">原文</a>。这里展开其实际变换与投影计算。</p>
<h4>第一步：原文从一般标量方程开始</h4>
<p><img src="equations/math-2da9e57fb93a.svg" alt="\dot x=f(x,\alpha)=f_0(\alpha)+f_1(\alpha)x+f_2(\alpha)x^2+O(x^3)," /></p>
<p>其中 <img src="equations/inline-cd5ec44e1872.svg" alt="f_0(0)=f_1(0)=0" align="middle" />。原文的两个关键假设是</p>
<p><img src="equations/math-c89510bb9ac1.svg" alt="f_2(0)=\tfrac12f_{xx}(0,0)\ne0,\qquad f_0&#x27;(0)=f_\alpha(0,0)\ne0." /></p>
<p>第一个保证二次项真正存在；第二个保证参数能推动平衡条件离开零。</p>
<h4>第二步：按原文消去线性状态项</h4>
<p>令 <img src="equations/inline-ac8d870d7717.svg" alt="\xi=x+\delta(\alpha)" align="middle" />。参数固定时 <img src="equations/inline-7bd5baab3013.svg" alt="\dot\xi=\dot x" align="middle" />，代入 <img src="equations/inline-360968d327cd.svg" alt="x=\xi-\delta" align="middle" />：</p>
<p><img src="equations/math-5b9c5886a7d5.svg" alt="\begin{aligned}
\dot\xi={}&amp;[f_0-f_1\delta+f_2\delta^2+O(\delta^3)]\\
&amp;+[f_1-2f_2\delta+O(\delta^2)]\xi
+[f_2+O(\delta)]\xi^2+O(\xi^3).
\end{aligned}" /></p>
<p>令线性项系数为零，关于 <img src="equations/inline-d203ba01eef4.svg" alt="\delta" align="middle" /> 的导数在原点为 <img src="equations/inline-9306ccc6559b.svg" alt="-2f_2(0)\ne0" align="middle" />，因此隐函数定理确定唯一的小平移，且</p>
<p><img src="equations/math-02b242a35aca.svg" alt="\delta(\alpha)=\frac{f_1&#x27;(0)}{2f_2(0)}\alpha+O(\alpha^2)." /></p>
<h4>第三步：把常数项作为新参数</h4>
<p>平移后常数项为 <img src="equations/inline-bed8302cf826.svg" alt="\mu=f_0&#x27;(0)\alpha+O(\alpha^2)" align="middle" />。因 <img src="equations/inline-0905fcd154af.svg" alt="d\mu/d\alpha\ne0" align="middle" />，它是合法的局部参数坐标，方程变为</p>
<p><img src="equations/math-05a28e5f0e8f.svg" alt="\dot\xi=\mu+a(\mu)\xi^2+O(\xi^3),\qquad a(0)=f_2(0)\ne0." /></p>
<p>原文再令 <img src="equations/inline-9ab2b1a0c499.svg" alt="\eta=|a(\mu)|\xi,\ \beta=|a(\mu)|\mu" align="middle" />，得到</p>
<p><img src="equations/math-119dcce994f4.svg" alt="\dot\eta=\beta+\operatorname{sgn}(a(0))\eta^2+O(\eta^3)." /></p>
<p>这一步是书中证明通用正规形的坐标归一化。右列保留实际原参数和原时间的系数，不把这项理论变换直接施加为我们模型的无量纲化。</p>
<h4>第四步：二维系统为什么可以用这个标量结果？</h4>
<p>Example 5.1 假设一个零特征值和一个非零特征值。以横向特征值为负为例，中心流形上的方程与上述标量方程等价；原文给出的局部模型为</p>
<p><img src="equations/math-807d6d70e387.svg" alt="\dot u=\alpha+\sigma u^2,\qquad\dot v=-v,\qquad \sigma=\pm1." /></p>
<p>在 <img src="equations/inline-8d9d5dc45cd3.svg" alt="\sigma=1,\alpha&lt;0" align="middle" /> 时，两点的矩阵为</p>
<p><img src="equations/math-c7a0e16fd8e9.svg" alt="J_\pm=\operatorname{diag}(\pm2\sqrt{-\alpha},-1)." /></p>
<p>负号分支是吸引结点，正号分支是鞍点。若横向方程改为 <img src="equations/inline-f9faba6a0034.svg" alt="\dot v=+v" align="middle" />，则负号分支为鞍点、正号分支为排斥结点。故“碰撞的一对是否包含稳定点”必须检查横向特征值。</p>
<h4>第五步：原文如何真正计算中心方向的二次系数？</h4>
<p>§5.4.2 假设 <img src="equations/inline-559aead08264.svg" alt="A" align="middle" /> 只有一个简单零特征值，其余特征值的实部非零；取 <img src="equations/inline-aec9752fe44a.svg" alt="Aq=0,A^Tp=0,p^Tq=1" align="middle" />，将状态分解为 <img src="equations/inline-be55674673bd.svg" alt="x=uq+y" align="middle" />，其中 <img src="equations/inline-14703f162af9.svg" alt="p^Ty=0" align="middle" />。若非线性部分为</p>
<p><img src="equations/math-acdd4d2fa162.svg" alt="N(x)=\tfrac12B(x,x)+\tfrac16C(x,x,x)+O(\|x\|^4)," /></p>
<p>投影 <img src="equations/inline-dadcaacd6058.svg" alt="p^T" align="middle" /> 得</p>
<p><img src="equations/math-c8ed0a69dcac.svg" alt="\dot u=\tfrac12\sigma u^2+u b^Ty+\tfrac16\delta u^3+\cdots,
\quad\sigma=p^TB(q,q),\quad\delta=p^TC(q,q,q)." /></p>
<p>这里 <img src="equations/inline-5be2f1abbd8e.svg" alt="b^Ty=p^TB(q,y)" align="middle" />；本步的 <img src="equations/inline-9c3245dfb4ac.svg" alt="\sigma" align="middle" /> 是尚未归一化的二次投影系数，与上一步正规形中取 <img src="equations/inline-ffb2fb9e9cda.svg" alt="\pm1" align="middle" /> 的符号分开使用。</p>
<p>横向方程为 <img src="equations/inline-e7d51a1f7df8.svg" alt="\dot y=Ay+\tfrac12a u^2+\cdots" align="middle" />，其中 <img src="equations/inline-28b5d1bb3f3c.svg" alt="a=B(q,q)-\sigma q" align="middle" />。写中心流形 <img src="equations/inline-a24884af3c6e.svg" alt="y=\tfrac12w_2u^2+O(u^3)" align="middle" />，比较二阶项：</p>
<p><img src="equations/math-cf921c9efcdb.svg" alt="Aw_2+a=0,\qquad p^Tw_2=0." /></p>
<p>虽然 <img src="equations/inline-559aead08264.svg" alt="A" align="middle" /> 在全空间不可逆，在 <img src="equations/inline-14703f162af9.svg" alt="p^Ty=0" align="middle" /> 的横向子空间上可逆。因此该式能解出 <img src="equations/inline-3106fac3e3c8.svg" alt="w_2" align="middle" />；二次系数只需 <img src="equations/inline-7445a20c0de4.svg" alt="\sigma/2" align="middle" />，无须算完全部高阶项。原文指出 <img src="equations/inline-ff9b26976c26.svg" alt="\sigma\ne0" align="middle" /> 是 fold 的非退化条件，若 <img src="equations/inline-387b5b6861ac.svg" alt="\sigma=0" align="middle" /> 则需继续算三次项。</p>
<p>右列把同样的中心流形不变性思想落实为 <img src="equations/inline-28c8edcc2add.svg" alt="w=F(x,y)" align="middle" /> 的原始坐标计算，得到具体非零参数系数与二次系数，并核对两处横向迹都为正。</p>

</details>
</td>
<td width="50%" valign="top">
<p>我们检查 P_XX≠0、P_m=X&gt;0、T≠0；再以 w=F(x,y) 为局部坐标，在原始时间求中心方向的二次系数。 本报告的这两个 Fold 中，中心流形与横向谱共同给出 saddle 与排斥结点的碰撞；不能自动把每个 Fold 都称作 Sink–Saddle。</p>
<details><summary><strong>具体数学说明：6.4 本模型完整推导</strong></summary>
<h6>为什么不能只检查二重根？</h6>
<p><img src="equations/inline-2a8559a39981.svg" alt="P=P_X=0" align="middle" /> 确定平衡方程的接触。要把它判为原始二维系统的普通鞍结分岔（ordinary saddle-node / fold），还要检查</p>
<p><img src="equations/math-c6a598c9870b.svg" alt="\boxed{P_{XX}\ne0,\qquad P_m\ne0,\qquad T\ne0.}"></p>
<p>第一项排除三重根，第二项保证改变 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 能真正穿过接触，第三项保证除了零特征值之外，另一个特征值不为零。</p>
<p>在共存平衡点，Slide 07 将推导</p>
<p><img src="equations/math-b32577316519.svg" alt="T=Xf'(X)-d(1-s/X), \qquad D=d(1-s/X)P_X."></p>
<p>因此重根处 <img src="equations/inline-e7e45e952d4a.svg" alt="D=0" align="middle" />，两个特征值为 <code>0,T</code>。本例的检验为：</p>
<table><tbody><tr><td>检验量</td><td><img src="equations/inline-cce22bf18ddb.svg" alt="(m_f,z)=(12,1)" align="middle" /></td><td><img src="equations/inline-9a4a42a88676.svg" alt="(m_f,z)=(37/3,2)" align="middle" /></td></tr><tr><td><img src="equations/inline-49f3b852810c.svg" alt="P_m" align="middle" /></td><td><code>1</code></td><td><code>2</code></td></tr><tr><td><img src="equations/inline-b0b430f3e543.svg" alt="P_{XX}" align="middle" /></td><td><code>-10/3</code></td><td><code>8/3</code></td></tr><tr><td><img src="equations/inline-e632b7095b0b.svg" alt="T" align="middle" /></td><td><code>17/9</code></td><td><code>49/111</code></td></tr></tbody></table>
<p>三个非退化量在两处均非零，所以两处确实是普通 Fold。</p>
<h6>将原系统变成方便计算的局部坐标</h6>
<p>令 <img src="equations/inline-b33d88647dad.svg" alt="u=x-z" align="middle" />、<img src="equations/inline-62ad3a80aff4.svg" alt="w=F(x,y;m)" align="middle" />、<img src="equations/inline-87f4f977b81f.svg" alt="\nu=m-m_f" align="middle" />。由于</p>
<p><img src="equations/math-08f6dc4b6c90.svg" alt="F_y=-\frac{m\beta x}{(\beta+y)^2}&lt;0"></p>
<p>在共存点处非零，<code>(u,w)</code> 是合法的局部坐标。原始时间下</p>
<p><img src="equations/math-f9783f5b4dce.svg" alt="\dot u=w,\qquad \dot w=F_xF+F_yG=\Phi(u,w;\nu)."></p>
<p>在 <img src="equations/inline-adfbe2a303f9.svg" alt="w=0" align="middle" /> 上，<img src="equations/inline-88cdc318ca26.svg" alt="y=Y_F(x)=\beta f(x)/(m-f(x))" align="middle" />。代入 <img src="equations/inline-333e0a1e2781.svg" alt="G" align="middle" /> 得</p>
<p><img src="equations/math-0c95d9582c0d.svg" alt="G(x,Y_F)=\frac{eY_F}{\beta}P(x;m)."></p>
<p>所以</p>
<p><img src="equations/math-2aae4e4a59bc.svg" alt="\Phi(u,0;\nu)=-q(x;m)P(x;m), \qquad q(x;m)=\frac{emxY_F(x)}{(\beta+Y_F(x))^2}&gt;0."></p>
<p>在接触处，设 <img src="equations/inline-8c38c32110e3.svg" alt="\theta=1-s/z\gt 0" align="middle" />，则 <img src="equations/inline-d86ddfa9b202.svg" alt="q(z;m_f)=d\theta" align="middle" />；坐标变换不改变线性化的迹，因此 <img src="equations/inline-7bb9f33ec873.svg" alt="\Phi_w=T" align="middle" />。局部展开为</p>
<p><img src="equations/math-4f23f0fe893d.svg" alt="\dot w=-d\theta\left(P_m\nu+\frac12P_{XX}u^2\right) +Tw+\text{高阶项}."></p>
<h6>中心流形上保留最先起作用的项</h6>
<p>添上 <img src="equations/inline-c896cf9ba396.svg" alt="\dot\nu=0" align="middle" />，将局部中心流形写成 <img src="equations/inline-9a80eaa2f881.svg" alt="w=h(u,\nu)" align="middle" />。不变性要求</p>
<p><img src="equations/math-fe3e7e6ff7da.svg" alt="h_u h=\Phi(u,h;\nu)."></p>
<p>比较单独的 <img src="equations/inline-84eb2b123d11.svg" alt="\nu" align="middle" /> 项和 <img src="equations/inline-c3517972a563.svg" alt="u^2" align="middle" /> 项，左侧在这两种阶数没有贡献，故</p>
<p><img src="equations/math-876764bfa57e.svg" alt="Th=d\theta\left(P_m\nu+\frac12P_{XX}u^2\right) +\text{高阶项}."></p>
<p>于是得到报告中的<strong>原始时间</strong>正规形：</p>
<p><img src="equations/math-78682e068065.svg" alt="\boxed{\dot u=\frac{d(1-s/z)}{T} \left(P_m\nu+\frac12P_{XX}u^2\right) +O(\nu^2+|u\nu|+|u|^3).}"></p>
<p>这里的公式只在 <img src="equations/inline-35722fd8ef50.svg" alt="T\ne0" align="middle" /> 时使用；<img src="equations/inline-e30c674dbe7d.svg" alt="T=0" align="middle" /> 需要单独的退化分析，见 Slide 08。</p>
<p>代入本例得到</p>
<p><img src="equations/math-7c006c39d2b6.svg" alt="\begin{aligned} (m_f,z)&amp;=(12,1),\\ \dot u&amp;=\frac7{17}\nu-\frac{35}{51}u^2 +O(\nu^2+|u\nu|+|u|^3), \end{aligned}"></p>
<p><img src="equations/math-a5a61feb42b8.svg" alt="\begin{aligned} (m_f,z)&amp;=\left(\frac{37}{3},2\right),\\ \dot u&amp;=\frac{198}{49}\nu+\frac{132}{49}u^2 +O(\nu^2+|u\nu|+|u|^3). \end{aligned}"></p>
<p>两个式子都有非零的参数项与二次项，准确描述一对平衡点的产生或消失。</p>
<h6>本例碰撞的平衡点稳定吗？</h6>
<p>两处 <img src="equations/inline-19730db3e4cb.svg" alt="T\gt 0" align="middle" />，所以接触点都已经有一个正特征值，因而不稳定。刚分开的那一对平衡点分别是<strong>鞍点与排斥结点</strong>。这里不能把图中的所有外侧分支都画成稳定分支；离开接触点以后，还需逐点检查迹。</p>
<p>一般情况下，若接触处 <img src="equations/inline-48e595890bca.svg" alt="T\lt 0" align="middle" />，邻近的非鞍平衡点是吸引结点；接触点仍因中心方向的二次项在一侧排斥而不稳定。</p>
</details>
</td>
</tr></tbody>
</table>

### 6.5 · 图像复现与相邻问题的区别

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Kuznetsov (1998)，Figures 3.2–3.3、5.8–5.9。</strong> 用原文方程实际重建函数图、分支图和二维谱，解释它们各自显示什么。</p>
<p><a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原文图中每条线由哪条计算产生？</h4>
<p><strong>Kuznetsov (1998)，Figures 3.2–3.3 与 5.8–5.9。</strong> <a href="https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf">原文</a>。这些图分别表示标量向量场、参数—状态平衡分支及二维局部相图，不能当成同一种图读取。</p>
<h4>第一步：画固定参数的向量场曲线</h4>
<p>取书中 <img src="equations/inline-99c4feec4a21.svg" alt="F(u,\mu)=\mu+u^2" align="middle" />。例如</p>
<p><img src="equations/math-ae19c484e46b.svg" alt="\mu=-1:\ F=u^2-1;\qquad\mu=0:\ F=u^2;\qquad\mu=1:\ F=u^2+1." /></p>
<p>横轴为状态 <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" />，纵轴为变化率 <img src="equations/inline-f67ab10ad4e4.svg" alt="F" align="middle" />；与横轴的交点才是平衡点。<img src="equations/inline-e380572303dc.svg" alt="\mu=-1" align="middle" /> 时根为 <img src="equations/inline-8a918b5bada6.svg" alt="-1,1" align="middle" />，斜率为 <img src="equations/inline-a37aacb6740f.svg" alt="-2,2" align="middle" />。</p>
<h4>第二步：画参数—平衡状态曲线</h4>
<p>取一组状态值 <img src="equations/inline-0bfe935e70c3.svg" alt="u" align="middle" />，计算参数 <img src="equations/inline-f90e19091824.svg" alt="\mu=-u^2" align="middle" />，画点 <img src="equations/inline-65d438e47e37.svg" alt="(\mu,u)" align="middle" />。标记稳定性用的是根处导数 <img src="equations/inline-8c702347646d.svg" alt="2u" align="middle" />：</p>
<p><img src="equations/math-95406c4a45c8.svg" alt="u&lt;0\Rightarrow F_u&lt;0\quad\text{吸引分支},\qquad
u&gt;0\Rightarrow F_u&gt;0\quad\text{排斥分支}." /></p>
<p>这时纵轴不再是 <img src="equations/inline-f67ab10ad4e4.svg" alt="F" align="middle" />，也不是 <img src="equations/inline-88481a8e8604.svg" alt="u(t)" align="middle" />，而是平衡状态坐标。固定参数的竖线与分支交点数就是该参数下的平衡点数。</p>
<h4>第三步：加入横向方程后才画二维相图</h4>
<p>对书中 <img src="equations/inline-882b77d3a881.svg" alt="\dot v=-v" align="middle" />，解析解为 <img src="equations/inline-50b0df7e37d8.svg" alt="v(t)=v_0e^{-t}" align="middle" />；轨迹被拉向中心方向。对 <img src="equations/inline-e380572303dc.svg" alt="\mu=-1" align="middle" />，两点 <img src="equations/inline-30d8d0bd4713.svg" alt="(-1,0),(1,0)" align="middle" /> 的谱分别为 <img src="equations/inline-ac7dc49cad28.svg" alt="(-2,-1)" align="middle" /> 与 <img src="equations/inline-6d4cdd1bf35e.svg" alt="(2,-1)" align="middle" />，从而前者是吸引结点、后者是鞍点。</p>
<p>若横向方程为 <img src="equations/inline-f9faba6a0034.svg" alt="\dot v=+v" align="middle" />，其谱分别为 <img src="equations/inline-b385a33e6841.svg" alt="(-2,1)" align="middle" /> 与 <img src="equations/inline-46f4187705d9.svg" alt="(2,1)" align="middle" />，就变成鞍点与排斥结点。右列真实两折点属于后一种横向符号，因此图的稳定线型要依据实际 <img src="equations/inline-f894108826c6.svg" alt="T,D" align="middle" />，不能照搬书中某一幅图的线型。</p>
<h4>第四步：从本页定位下一项数学问题</h4>
<p>原文 fold 计算决定一对平衡点的局部产生或消失。对于远离折点的分支，仍需重新求局部特征值；全局轨迹最后落在哪个吸引子又需要相平面和吸引域分析。右列给出实际多项式、参数与绘图脚本，使这三类图的输入和结论都可核对。</p>

</details>
</td>
<td width="50%" valign="top">
<p>我们用 m=μ(X) 的相同解析表达式画完整曲线，图中竖线代表固定 m，交点数就是可行平衡点数量；源码和参数随页面提供。 P6 只从根数得到 1→3→1，稳定性分类由 P7 的 T、D 独立提供。</p>
<details><summary><strong>具体数学说明：6.5 本模型完整推导</strong></summary>
<p><strong>Slide 05 与 Slide 06 有什么区别？</strong></p>
<p>Slide 05 固定参数，问“有几个可行根”；Slide 06 让 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 连续变化，解释根的数量为何会改变。三次判别式在折点处为零，根的接触与分开把代数分类连成了分支图。</p>
<p><strong>Fold 和 Slide 04 的 Transcritical 有什么区别？</strong></p>
<p>本页 Fold 让两个可行平衡点在参数的一侧出现、另一侧消失。Slide 04 中，猎物独存分支一直存在，另一分支穿过它并交换局部稳定性；还要区分正、负捕食者密度的可行性。</p>
<p><strong>二重根是不是两个平衡点？</strong></p>
<p>不是。二重根有两次代数重数，但只占据一个根位置。折点处还有另一个简单根，所以本例恰有两个不同共存平衡点。</p>
<p><strong>只有一条分支时，是否一定趋于该平衡点？</strong></p>
<p>不能这样推断。“存在且唯一”是代数结论，“吸引”是动力学结论。还需 Slide 07 的局部稳定性判断；全局收敛更需要额外条件。</p>
<p><strong>如何复现图 6.1？</strong></p>
<p>图和脚本同名。脚本只依赖 NumPy 与 Matplotlib；中文版本还需 Noto Sans CJK 等中文字体。它直接计算 <img src="equations/inline-60876ed14289.svg" alt="m=\mu(X)" align="middle" />，并检查曲线满足原始平衡多项式。</p>
<p>• <a href="figures/fold-branches-zh.py">中文绘图脚本</a></p>
<p>• <a href="figures/fold-branches.py">英文绘图脚本</a></p>
<p>在本页目录运行：</p>
<pre><code>
python3 figures/fold-branches-zh.py
python3 figures/fold-branches.py
</code></pre>
<p>每个脚本在自身目录生成同名 SVG。图中所有中文字形嵌入为路径，避免不同浏览器缺少中文字体时挤压或替换字形。</p>
<h5>报告对应位置</h5>
<p>本页依据 <a href="../references/report-v9/Report_Group2_v9.pdf">**Report_Group2_v9.pdf**</a>，并在这里补全代入与中间运算：</p>
<p>• <strong>Theorem 3.3(iv)</strong>：普通鞍结分岔；条件 <strong>(3.15)</strong> 与平方根分支公式 <strong>(3.16)</strong>。</p>
<p>• <strong>Theorem 3.3(iv) 的证明，式 (3.30)</strong>：原始时间下的局部中心流形方程。</p>
<p>• <strong>§4.2.1 “The lower and upper saddle-node folds”，Figure 5</strong>：本页参数族与两个折点。</p>
<p><a href="../Detailed%20Explanation%20for%20Slide%2005/">← Slide 05：共存平衡点的数量</a> · <a href="../Detailed%20Explanation%20for%20Slide%2007/">Slide 07：局部稳定性 →</a></p>
<p><strong>公式源码：</strong> <a href="equations/source.json">完整 LaTeX</a> · <a href="../scripts/render_equations.mjs">SVG 生成脚本</a>。展开笔记中的大公式使用矢量图显示。</p>
<p><strong>报告源码：</strong> <a href="../references/report-v9/Report_Group2_v9.tex">Report_Group2_v9.tex</a> · <a href="../references/README.md">材料来源与复算说明</a></p>
</details>
</td>
</tr></tbody>
</table>



---

[返回目录](../README.md) · [报告原文与源码](../references/report-v9/README.md) · [公式 LaTeX](equations/source.json) · [两列内容源码](literature.json)
