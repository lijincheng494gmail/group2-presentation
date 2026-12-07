[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 05](../Detailed%20Explanation%20for%20Slide%2005/README.md) · [下一页：Slide 07](../Detailed%20Explanation%20for%20Slide%2007/README.md)

# Slide 06 — 折叠分岔：平衡点怎样产生与消失？

> Fold Bifurcations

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

**按每一行从左到右读：**左栏是调研论文或数学专著里具体的分析顺序与判据，右栏紧跟着展示本模型的等式、计算和结论。长证明就在相应的**右栏**展开，不再把引用列表与计算摘要硬拼在一起。

### 6.1 · 在原参数族中求分支

<table>
<thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：我们的对应数学计算</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 判据</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>Kuznetsov 的 Fold 分析首先延拓平衡方程 P(X;m)=0 的所有分支；若把 m 看作 X 的函数，则 Fold 是曲线的驻点。</p></td><td><strong>1. 我们的代入 / 证明</strong><p>对本模型解 m=μ(X)，再对 X 求导并因式分解 μ'(X)。在生态可行区间恰有 X=1、2 两个驻点。</p></td></tr>
<tr><td><strong>2. 文献步骤 / 判据</strong><p>把驻点代回分支参数函数，得到真实参数临界值，再通过单调区间统计根数。</p></td><td><strong>2. 我们的代入 / 证明</strong><p>得到 m₁=12、m₂=37/3。对应区间的竖直参数切片分别有 1、3、1 个不同的共存平衡点。</p><details><summary><strong>具体数学说明：6.1 本模型完整推导</strong></summary>
<h6>从消元公式出发</h6>
<p>原始系统为</p>
<p><img src="equations/math-33ec4437b724.svg" alt="\dot x=F(x,y)=xf(x)-\frac{mxy}{\beta+y}," /></p>
<p><img src="equations/math-233545f539b1.svg" alt="\dot y=G(x,y) =y\left(\frac{emx}{\beta+y}-d\right), \qquad f(x)=r(1-x/k)(1+\alpha x)." /></p>
<p>这里保留原始密度、参数和时间。对共存平衡点 <code>(X,Y)</code>，捕食者零增长条件给出</p>
<p><img src="equations/math-93819f06e2d4.svg" alt="Y=\frac{em}{d}X-\beta." /></p>
<p>代回猎物方程：</p>
<p><img src="equations/math-d6955a69177b.svg" alt="P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0." /></p>
<p>本例的增长函数为</p>
<p><img src="equations/math-acc82b2ae370.svg" alt="f(X)=\left(\frac{17}{3}-X\right)(1+X) =\frac{17}{3}+\frac{14}{3}X-X^2." /></p>
<p>所以</p>
<p><img src="equations/math-c5df965f13ad.svg" alt="P(X;m)=X^3-\frac{14}{3}X^2 +\left(m-\frac{17}{3}\right)X-\frac83, \qquad Y=mX-\frac83." /></p>
<h6>将分支写成参数关于平衡密度的函数</h6>
<p>对 <code>X\gt 0</code>，将 <code>P=0</code> 除以 <code>X</code>：</p>
<p><img src="equations/math-01f0b6e0e6fb.svg" alt="\boxed{m=\mu(X) =\frac{17}{3}+\frac{14}{3}X-X^2+\frac{8}{3X}.}" /></p>
<p>因此画图时可以取一系列 <code>X</code>，直接画出 <code>(\mu(X),X)</code>。这能保留折点处的竖直切线，不需要在附近强行把 <code>X</code> 写成单值函数 <code>X(m)</code>。</p>
<p>沿分支，</p>
<p><img src="equations/math-a16671550070.svg" alt="Y=\mu(X)X-\frac83=Xf(X)." /></p>
<p>于是 <code>0\lt X\lt k=17/3</code> 时 <code>Y\gt 0</code>，这一整段分支生态可行。入侵端点为</p>
<p><img src="equations/math-beae9683108c.svg" alt="\mu(k)=\frac{8}{3k}=\frac8{17}=m_c." /></p>
<h6>解折点条件</h6>
<p>对恒等式 <code>P(X;\mu(X))=0</code> 求导：</p>
<p><img src="equations/math-2a7c75b1541f.svg" alt="P_X+P_m\mu'(X)=0." /></p>
<p>由于 <code>P_m=X\gt 0</code>，所以 <code>P_X=0</code> 等价于 <code>\mu'(X)=0</code>。注意 <code>s=8/(3m)</code> 也随 <code>m</code> 改变；从 <code>P=mX-8/3-Xf(X)</code> 求偏导，可避免误把 <code>P_m</code> 写成 <code>X-s</code>。</p>
<p>现在计算</p>
<p><img src="equations/math-c814f7a2f041.svg" alt="\begin{aligned} \mu'(X) &amp;=\frac{14}{3}-2X-\frac{8}{3X^2}\\ &amp;=-\frac{2(X-1)(X-2)(3X+2)}{3X^2}. \end{aligned}" /></p>
<p>三个代数零点中，<code>X=-2/3</code> 不可行，正零点只有</p>
<p><img src="equations/math-9f47b59669ba.svg" alt="z_1=1,\qquad z_2=2." /></p>
<p>代回分支：</p>
<p><img src="equations/math-bb9ebf00c5e3.svg" alt="\mu(1)=12,\qquad \mu(2)=\frac{37}{3}." /></p>
<p>而且</p>
<p><img src="equations/math-f656bb1da683.svg" alt="\mu''(X)=-2+\frac{16}{3X^3}, \qquad \mu''(1)=\frac{10}{3}&gt;0, \quad \mu''(2)=-\frac43&lt;0." /></p>
<p>所以 <code>X=1</code> 是 <code>\mu</code> 的严格局部最小点，<code>X=2</code> 是严格局部最大点。将图的坐标顺序写成 <code>(m,X)</code> 后，它们正是图 6.1 的两个转向点。</p>
<h6>单调区间直接给出根的数量</h6>
<p>• 在 <code>0\lt X\lt 1</code>，<code>\mu'\lt 0</code>；<code>\mu</code> 从 <code>+\infty</code> 降到 <code>12</code>。</p>
<p>• 在 <code>1\lt X\lt 2</code>，<code>\mu'\gt 0</code>；<code>\mu</code> 从 <code>12</code> 升到 <code>37/3</code>。</p>
<p>• 在 <code>2\lt X\lt 17/3</code>，<code>\mu'\lt 0</code>；<code>\mu</code> 从 <code>37/3</code> 降到 <code>8/17</code>。</p>
<p>每个区间内 <code>\mu</code> 都严格单调，因此固定一个参数 <code>m</code>，在各区间至多有一个解。这就严格给出了正文中的五种计数，且没有遗漏其他可行根。在 <code>(m,X)</code> 图中，同一个操作就是用竖线数交点。</p>
</details></td></tr>
</tbody>
</table>

### 6.2 · 核对碰撞的是哪两个根

<table>
<thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：我们的对应数学计算</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 判据</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>Fold 处发生两个简单根的合并；理论上要在临界参数做因式分解或重复根检验，同时辨认仍存在的第三支。</p></td><td><strong>1. 我们的代入 / 证明</strong><p>我们在 m=12 和 m=37/3 各自精确因式分解 P，得到一个二重根与一个单根；通过 X 排序辨认低–中支和中–高支的碰撞。</p></td></tr>
<tr><td><strong>2. 文献步骤 / 判据</strong><p>离开临界参数以后，应重新求全部可行根并数交点，而不把二重根误算成两个不同平衡点。</p></td><td><strong>2. 我们的代入 / 证明</strong><p>两折点本身各有两个不同平衡点；中间区间三个，外部区间一个。数值根与解析重数对应核查。</p><details><summary><strong>具体数学说明：6.2 本模型完整推导</strong></summary>
<h6>第一次折叠：低、中分支相遇</h6>
<p>当 <code>m=12</code>，</p>
<p><img src="equations/math-9049e45f2263.svg" alt="\boxed{P(X;12)=(X-1)^2\left(X-\frac83\right).}" /></p>
<p>两个不同的猎物坐标是 <code>X=1</code> 和 <code>X=8/3</code>，对应</p>
<p><img src="equations/math-17bbbc5214ae.svg" alt="E_{\mathrm{double}}=\left(1,\frac{28}{3}\right), \qquad E_{\mathrm{simple}}=\left(\frac83,\frac{88}{3}\right)." /></p>
<p><code>X=1</code> 是两个分支共享的一个位置；代数重数为二并不意味着这个位置有两个不同平衡点。</p>
<h6>第二次折叠：中、高分支相遇</h6>
<p>当 <code>m=37/3</code>，</p>
<p><img src="equations/math-fed4981fb106.svg" alt="\boxed{P\left(X;\frac{37}{3}\right) =(X-2)^2\left(X-\frac23\right).}" /></p>
<p>对应</p>
<p><img src="equations/math-de85b8e59082.svg" alt="E_{\mathrm{double}}=(2,22), \qquad E_{\mathrm{simple}}=\left(\frac23,\frac{50}{9}\right)." /></p>
<p>所有这些点都满足 <code>s\lt X\lt k</code> 和 <code>Y\gt 0</code>。具体而言，第一个折点的 <code>s=2/9</code>，第二个折点的 <code>s=8/37</code>。</p>
<h6>从 Slide 05 的判别式再核对一次</h6>
<p>将本例的三次系数代入判别式，可以因式分解为</p>
<p><img src="equations/math-827f9daac794.svg" alt="\boxed{\Delta_P =-\frac4{27}(m-12)(3m-37)(9m+17).}" /></p>
<p>对 <code>m\gt 0</code>，最后一个因子始终为正。因此：</p>
<p>• <code>m\lt 12</code> 或 <code>m\gt 37/3</code> 时，<code>\Delta_P\lt 0</code>，只有一个简单实根。</p>
<p>• <code>12\lt m\lt 37/3</code> 时，<code>\Delta_P\gt 0</code>，有三个不同实根。</p>
<p>• 两个端点 <code>\Delta_P=0</code>，上面的精确分解说明它们各为二重根加简单根，均不是三重根。</p>
<p>判断共存还要结合 <code>m\gt m_c=8/17</code>。在 <code>0\lt m\lt m_c</code>，即使三次方程存在正实根，该根也不满足共存所需的 <code>X\lt k</code>。</p>
<h6>直接数值求根</h6>
<p>下面的数值只是核对；根的数量已由单调性与判别式证明。</p>
<table><tbody><tr><td><code>m</code></td><td>不同可行猎物坐标 <code>X</code></td></tr><tr><td><code>11.95</code></td><td><code>2.7128984154</code></td></tr><tr><td><code>73/6</code></td><td><code>0.7456525678,\ 1.4434943590,\ 2.4775197399</code></td></tr><tr><td><code>12.4</code></td><td><code>0.6433623360</code></td></tr></tbody></table>
<p>捕食者坐标统一由 <code>Y=mX-8/3</code> 恢复。图 6.1 的三条竖虚线取 <code>m=11.92,\ 73/6,\ 12.42</code>，目的同样是展示一、三、一个交点。</p>
</details></td></tr>
</tbody>
</table>

### 6.3 · 计算分支分开的方向和速度

<table>
<thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：我们的对应数学计算</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 判据</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>Fold 的局部平方根法从 P(z+u,m_f+ν) 的 Taylor 展开开始：因 P=P_X=0，最低阶是 P_m ν+(P_XX/2)u²。</p></td><td><strong>1. 我们的代入 / 证明</strong><p>我们分别计算两折点的 P_m=z&gt;0 和 P_XX，得到 u≈±√[−2P_m ν/P_XX]，确定根在哪一侧存在以及如何分开。</p></td></tr>
<tr><td><strong>2. 文献步骤 / 判据</strong><p>这种平方根规律也解释了 X 作为 m 的函数在 Fold 处无法保持有限斜率。</p></td><td><strong>2. 我们的代入 / 证明</strong><p>对原方程隐式求导 dX/dm=−P_m/P_X，折点 P_X=0 使分母消失；这反映分支几何折返，不是代数计算失败。</p><details><summary><strong>具体数学说明：6.3 本模型完整推导</strong></summary>
<p>在折点 <code>(z,m_f)</code> 附近，令</p>
<p><img src="equations/math-6f853169c424.svg" alt="u=X-z,\qquad \nu=m-m_f." /></p>
<p>这里 <code>u</code> 是平衡密度的偏移，<code>\nu</code> 是参数偏移。因为 <code>P=P_X=0</code>，Taylor 展开从以下项开始：</p>
<p><img src="equations/math-bcebc2f218b3.svg" alt="P(z+u;m_f+\nu) =P_m\nu+\frac12P_{XX}u^2 +O(|u\nu|+|u|^3)." /></p>
<p>本例的 <code>P</code> 对 <code>m</code> 为一次，对 <code>X</code> 为三次，上式可精确写为</p>
<p><img src="equations/math-6a04a4fd972e.svg" alt="\boxed{P(z+u;m_f+\nu) =z\nu+\nu u+\frac12P_{XX}u^2+u^3.}" /></p>
<p>在两个新根存在的一侧，<code>u</code> 的主阶满足</p>
<p><img src="equations/math-830390c8a33e.svg" alt="u^2\sim-\frac{2P_m\nu}{P_{XX}}." /></p>
<p>因此</p>
<p><img src="equations/math-5e69f1e95028.svg" alt="\boxed{X_\pm =z\pm\sqrt{-\frac{2P_m(m-m_f)}{P_{XX}}} +O(|m-m_f|).}" /></p>
<p>根能否存在，取决于根号内是否为正。更严格地，在选定的参数一侧令 <code>\nu=\pm\varepsilon^2</code>、<code>u=\varepsilon v</code>，将平衡方程除以 <code>\varepsilon^2</code>。当 <code>\varepsilon=0</code> 时，关于 <code>v</code> 的二次方程具有两个非零简单根；隐函数定理将它们延续为 <code>v(\varepsilon)</code>，给出上面的余项阶。</p>
<h6>第一次折叠</h6>
<p>在 <code>(m_f,z)=(12,1)</code>，</p>
<p><img src="equations/math-0d21d49d41d2.svg" alt="P_m=1,\qquad P_{XX}=-\frac{10}{3}." /></p>
<p>所以两个邻近根只在 <code>m\gt 12</code> 一侧出现：</p>
<p><img src="equations/math-fe6d1e3b65bc.svg" alt="\boxed{X_\pm=1\pm\sqrt{\frac35(m-12)}+O(m-12).}" /></p>
<p>这就是随着 <code>m</code> 增加，低、中两条分支从接触点分开的原因。</p>
<h6>第二次折叠</h6>
<p>在 <code>(m_f,z)=(37/3,2)</code>，</p>
<p><img src="equations/math-8fd7258b1462.svg" alt="P_m=2,\qquad P_{XX}=\frac83." /></p>
<p>两个邻近根只在 <code>m\lt 37/3</code> 一侧存在：</p>
<p><img src="equations/math-010cf9bc6adb.svg" alt="\boxed{X_\pm=2\pm \sqrt{\frac32\left(\frac{37}{3}-m\right)} +O\left(\frac{37}{3}-m\right).}" /></p>
<p>随着 <code>m</code> 增加，中、高两条分支在折点相撞，越过折点后这一对实根消失。</p>
<h6>为什么另外一个简单根仍然存在？</h6>
<p>设接触处另外一个根为 <code>X_o</code>。因式分解给出</p>
<p><img src="equations/math-43ef73dddb7d.svg" alt="P(X;m_f)=(X-z)^2(X-X_o), \qquad P_X(X_o;m_f)=(X_o-z)^2&gt;0." /></p>
<p>因此隐函数定理保证 <code>X_o</code> 附近的根随 <code>m</code> 平滑延续，并保持可行。一次普通折叠局部改变的是<strong>两个</strong>不同平衡点的数量。</p>
</details></td></tr>
</tbody>
</table>

### 6.4 · 从代数接触到普通二维 fold

<table>
<thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：我们的对应数学计算</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 判据</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>Kuznetsov 的普通 Saddle-node/Fold 判据除 P=P_X=0 外，还要求 P_XX≠0、参数横截性及非零横向特征值。</p></td><td><strong>1. 我们的代入 / 证明</strong><p>我们检查 P_XX≠0、P_m=X&gt;0、T≠0；再以 w=F(x,y) 为局部坐标，在原始时间求中心方向的二次系数。</p></td></tr>
<tr><td><strong>2. 文献步骤 / 判据</strong><p>根碰撞的代数特征与二维动力学类型要分别计算：非零特征值的符号决定横向吸引或排斥。</p></td><td><strong>2. 我们的代入 / 证明</strong><p>本报告的这两个 Fold 中，中心流形与横向谱共同给出 saddle 与排斥结点的碰撞；不能自动把每个 Fold 都称作 Sink–Saddle。</p><details><summary><strong>具体数学说明：6.4 本模型完整推导</strong></summary>
<h6>为什么不能只检查二重根？</h6>
<p><code>P=P_X=0</code> 确定平衡方程的接触。要把它判为原始二维系统的普通鞍结分岔（ordinary saddle-node / fold），还要检查</p>
<p><img src="equations/math-c6a598c9870b.svg" alt="\boxed{P_{XX}\ne0,\qquad P_m\ne0,\qquad T\ne0.}" /></p>
<p>第一项排除三重根，第二项保证改变 <code>m</code> 能真正穿过接触，第三项保证除了零特征值之外，另一个特征值不为零。</p>
<p>在共存平衡点，Slide 07 将推导</p>
<p><img src="equations/math-b32577316519.svg" alt="T=Xf'(X)-d(1-s/X), \qquad D=d(1-s/X)P_X." /></p>
<p>因此重根处 <code>D=0</code>，两个特征值为 <code>0,T</code>。本例的检验为：</p>
<table><tbody><tr><td>检验量</td><td><code>(m_f,z)=(12,1)</code></td><td><code>(m_f,z)=(37/3,2)</code></td></tr><tr><td><code>P_m</code></td><td><code>1</code></td><td><code>2</code></td></tr><tr><td><code>P_{XX}</code></td><td><code>-10/3</code></td><td><code>8/3</code></td></tr><tr><td><code>T</code></td><td><code>17/9</code></td><td><code>49/111</code></td></tr></tbody></table>
<p>三个非退化量在两处均非零，所以两处确实是普通 Fold。</p>
<h6>将原系统变成方便计算的局部坐标</h6>
<p>令 <code>u=x-z</code>、<code>w=F(x,y;m)</code>、<code>\nu=m-m_f</code>。由于</p>
<p><img src="equations/math-08f6dc4b6c90.svg" alt="F_y=-\frac{m\beta x}{(\beta+y)^2}&lt;0" /></p>
<p>在共存点处非零，<code>(u,w)</code> 是合法的局部坐标。原始时间下</p>
<p><img src="equations/math-f9783f5b4dce.svg" alt="\dot u=w,\qquad \dot w=F_xF+F_yG=\Phi(u,w;\nu)." /></p>
<p>在 <code>w=0</code> 上，<code>y=Y_F(x)=\beta f(x)/(m-f(x))</code>。代入 <code>G</code> 得</p>
<p><img src="equations/math-0c95d9582c0d.svg" alt="G(x,Y_F)=\frac{eY_F}{\beta}P(x;m)." /></p>
<p>所以</p>
<p><img src="equations/math-2aae4e4a59bc.svg" alt="\Phi(u,0;\nu)=-q(x;m)P(x;m), \qquad q(x;m)=\frac{emxY_F(x)}{(\beta+Y_F(x))^2}&gt;0." /></p>
<p>在接触处，设 <code>\theta=1-s/z\gt 0</code>，则 <code>q(z;m_f)=d\theta</code>；坐标变换不改变线性化的迹，因此 <code>\Phi_w=T</code>。局部展开为</p>
<p><img src="equations/math-4f23f0fe893d.svg" alt="\dot w=-d\theta\left(P_m\nu+\frac12P_{XX}u^2\right) +Tw+\text{高阶项}." /></p>
<h6>中心流形上保留最先起作用的项</h6>
<p>添上 <code>\dot\nu=0</code>，将局部中心流形写成 <code>w=h(u,\nu)</code>。不变性要求</p>
<p><img src="equations/math-fe3e7e6ff7da.svg" alt="h_u h=\Phi(u,h;\nu)." /></p>
<p>比较单独的 <code>\nu</code> 项和 <code>u^2</code> 项，左侧在这两种阶数没有贡献，故</p>
<p><img src="equations/math-876764bfa57e.svg" alt="Th=d\theta\left(P_m\nu+\frac12P_{XX}u^2\right) +\text{高阶项}." /></p>
<p>于是得到报告中的<strong>原始时间</strong>正规形：</p>
<p><img src="equations/math-78682e068065.svg" alt="\boxed{\dot u=\frac{d(1-s/z)}{T} \left(P_m\nu+\frac12P_{XX}u^2\right) +O(\nu^2+|u\nu|+|u|^3).}" /></p>
<p>这里的公式只在 <code>T\ne0</code> 时使用；<code>T=0</code> 需要单独的退化分析，见 Slide 08。</p>
<p>代入本例得到</p>
<p><img src="equations/math-7c006c39d2b6.svg" alt="\begin{aligned} (m_f,z)&amp;=(12,1),\\ \dot u&amp;=\frac7{17}\nu-\frac{35}{51}u^2 +O(\nu^2+|u\nu|+|u|^3), \end{aligned}" /></p>
<p><img src="equations/math-a5a61feb42b8.svg" alt="\begin{aligned} (m_f,z)&amp;=\left(\frac{37}{3},2\right),\\ \dot u&amp;=\frac{198}{49}\nu+\frac{132}{49}u^2 +O(\nu^2+|u\nu|+|u|^3). \end{aligned}" /></p>
<p>两个式子都有非零的参数项与二次项，准确描述一对平衡点的产生或消失。</p>
<h6>本例碰撞的平衡点稳定吗？</h6>
<p>两处 <code>T\gt 0</code>，所以接触点都已经有一个正特征值，因而不稳定。刚分开的那一对平衡点分别是<strong>鞍点与排斥结点</strong>。这里不能把图中的所有外侧分支都画成稳定分支；离开接触点以后，还需逐点检查迹。</p>
<p>一般情况下，若接触处 <code>T\lt 0</code>，邻近的非鞍平衡点是吸引结点；接触点仍因中心方向的二次项在一侧排斥而不稳定。</p>
</details></td></tr>
</tbody>
</table>

### 6.5 · 图像复现与相邻问题的区别

<table>
<thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：我们的对应数学计算</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 判据</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>分岔图的标准复算流程：固定其余参数、连续采样平衡分支、标出转折点，并在图例明确横纵轴对应的数学对象。</p></td><td><strong>1. 我们的代入 / 证明</strong><p>我们用 m=μ(X) 的相同解析表达式画完整曲线，图中竖线代表固定 m，交点数就是可行平衡点数量；源码和参数随页面提供。</p></td></tr>
<tr><td><strong>2. 文献步骤 / 判据</strong><p>理论图像中的实根计数与 Jacobian 稳定性是不同的数据层，若用线型编码稳定性需另做谱检验。</p></td><td><strong>2. 我们的代入 / 证明</strong><p>P6 只从根数得到 1→3→1，稳定性分类由 P7 的 T、D 独立提供。</p><details><summary><strong>具体数学说明：6.5 本模型完整推导</strong></summary>
<p><strong>Slide 05 与 Slide 06 有什么区别？</strong></p>
<p>Slide 05 固定参数，问“有几个可行根”；Slide 06 让 <code>m</code> 连续变化，解释根的数量为何会改变。三次判别式在折点处为零，根的接触与分开把代数分类连成了分支图。</p>
<p><strong>Fold 和 Slide 04 的 Transcritical 有什么区别？</strong></p>
<p>本页 Fold 让两个可行平衡点在参数的一侧出现、另一侧消失。Slide 04 中，猎物独存分支一直存在，另一分支穿过它并交换局部稳定性；还要区分正、负捕食者密度的可行性。</p>
<p><strong>二重根是不是两个平衡点？</strong></p>
<p>不是。二重根有两次代数重数，但只占据一个根位置。折点处还有另一个简单根，所以本例恰有两个不同共存平衡点。</p>
<p><strong>只有一条分支时，是否一定趋于该平衡点？</strong></p>
<p>不能这样推断。“存在且唯一”是代数结论，“吸引”是动力学结论。还需 Slide 07 的局部稳定性判断；全局收敛更需要额外条件。</p>
<p><strong>如何复现图 6.1？</strong></p>
<p>图和脚本同名。脚本只依赖 NumPy 与 Matplotlib；中文版本还需 Noto Sans CJK 等中文字体。它直接计算 <code>m=\mu(X)</code>，并检查曲线满足原始平衡多项式。</p>
<p>• <a href="figures/fold-branches-zh.py">中文绘图脚本</a></p>
<p>• <a href="figures/fold-branches.py">English figure script</a></p>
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
</details></td></tr>
</tbody>
</table>

