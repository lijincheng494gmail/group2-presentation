[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 04](../Detailed%20Explanation%20for%20Slide%2004/README.md) · [下一页：Slide 06](../Detailed%20Explanation%20for%20Slide%2006/README.md)

# Slide 05 — 共存平衡点的数量

> How many coexistence equilibria are there?

固定一组模型参数，先数清生态可行的共存状态。本页中的根数，指不同平衡点的数量。

## 01 — Mathematical Questions（数学问题）

- 怎样把两个平衡方程化成一个三次方程？
- 哪些代数根对应真正的正种群密度？
- 什么时候有一个、两个或三个不同的共存平衡点，重根又该怎样计数？

## 02 — Main Results（核心结果）

### Nullcline Elimination and Feasibility（零增长线消元与生态可行性）

原始系统为

![\dot x=xf(x)-\frac{mxy}{\beta+y},\qquad \dot y=y\left(\frac{emx}{\beta+y}-d\right), \qquad f(x)=r(1-x/k)(1+\alpha x).](equations/math-a89eb8d411ba.svg)

用 $`(X,Y)`$ 表示平衡点，考虑共存状态 $`X,Y\gt 0`$。由 $`\dot y=0`$，

![\frac{emX}{\beta+Y}=d \quad\Longrightarrow\quad \boxed{Y=\frac{em}{d}X-\beta}.](equations/math-9648d637afb1.svg)

将它代入 $`\dot x=0`$，并定义 $`s=d\beta/(em)`$，得到

![\boxed{ P(X)=m(X-s)-Xf(X)=0,\qquad s=\frac{d\beta}{em}. }](equations/math-d64439ff7dec.svg)

**可行根必须满足**

![\boxed{s<X<k.}](equations/math-79e00f067308.svg)

原因是 $`Y\gt 0`$ 等价于 $`X\gt s`$；而在共存平衡点，$`f(X)=m(1-s/X)\gt 0`$，由原始弱阿利增长函数可知 $`X\lt k`$。

当 $`emk\gt d\beta`$，即 $`s\lt k`$ 时，

![P(s)=-sf(s)<0,\qquad P(k)=m(k-s)>0.](equations/math-261e6cc2730b.svg)

因此至少存在一个根位于 $`(s,k)`$。更进一步，在 $`0\lt X\le s`$ 时 $`P(X)\lt 0`$，在 $`X\ge k`$ 时 $`P(X)\gt 0`$，所以**所有正根都落在 $`(s,k)`$**。每个不同正根对应恰好一个可行的共存平衡点

![\boxed{ E^{(j)}=(X_j,Y_j),\qquad Y_j=\frac{emX_j}{d}-\beta>0. }](equations/math-a53669545544.svg)

若 $`emk\le d\beta`$，则 $`s\ge k`$，可行区间为空，因此没有正共存平衡点。

### Cubic Polynomial and Discriminant（三次多项式与判别式）

展开 $`f(X)`$，平衡条件成为

![\boxed{ P(X)=AX^3+BX^2+CX+D=0 }](equations/math-ef16cd7381ed.svg)

其中

![A=\frac{r\alpha}{k}>0,\quad B=-r\left(\alpha-\frac1k\right)<0,\quad C=m-r,\quad D=-\frac{d\beta}{e}<0.](equations/math-68720640621d.svg)

这里的 $`D`$ 是三次式的常数项；Slide 07 的 $`D_j`$ 表示 Jacobian 行列式，两者是不同的量。

由于 PPT 假设的弱阿利条件为 $`\alpha k\gt 1`$，二次项系数 $`B`$ 确实为负。

该三次方程的 **Cubic Discriminant（三次判别式）** 为

![\boxed{ \Delta_P=B^2C^2-4AC^3-4B^3D-27A^2D^2+18ABCD. }](equations/math-d1ea9bb09357.svg)

其符号描述**实根的重数结构**：

| $`\Delta_P`$ | 三次方程的实根结构 |
|:---:|:---|
| $`\lt 0`$ | 一个简单实根，另两个根为共轭复数 |
| $`\gt 0`$ | 三个互不相同的实根 |
| $`=0`$ | 至少存在一个重根（需继续判断二重或三重） |

但三次方程有三个实根，**不自动等于三个可行共存平衡点**。还要排除负根，并检查 $`s\lt X\lt k`$。这一步由下方的 Descartes 符号法则与 $`P(-X)`$ 分析完成。

### Number and Multiplicity of Feasible Roots（可行根数量与重数）

在本页假设 $`emk\gt d\beta`$、$`\alpha k\gt 1`$ 且其他模型参数均为正时，得到 PPT 的完整分类：

| 不同共存平衡点数量 | 可行根结构 | 参数／判别条件 |
|:---:|:---|:---|
| **1** | 一个简单根 | $`m\le r`$，或 $`\Delta_P\lt 0`$ |
| **3** | 三个简单根 | $`m\gt r,\ \Delta_P\gt 0`$ |
| **2** | 一个二重根 + 一个简单根 | $`m\gt r,\ \Delta_P=0,\ P''(z)\ne0`$ |
| **1** | 一个三重根 | $`m\gt r,\ \Delta_P=0,\ P''(z)=0`$ |

在判别式为零的两行中，$`z`$ 是满足

![\boxed{P(z)=P'(z)=0}](equations/math-fe599f13fdd1.svg)

的重根。若 $`P''(z)\ne0`$，它是**二重根**，与另一简单根代表两个不同平衡点；若 $`P''(z)=0`$，三次多项式在此具有**三重根**，只对应一个平衡点。

![一简单根、三简单根、二重根与三重根的三次函数示意](figures/cubic-root-cases-zh.svg)

*图 5.1：四种根结构的原始参数数值例子。前三种采用同一组参数，仅改变 $`m`$；三重根采用报告中的另一组参数。图上的点代表**不同的根位置**，并不表示其动力学稳定性。完整数值及检验见下方第 5.5 节。*

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

**请逐行从左往右读。** 左边是调研文献中的实际分析路径或明确标出的标准数学判据；右边在同一步对我们的原始有量纲模型进行代入、求导、证明和核验。完整推导**直接在对应右栏展开**，不再把文献与计算拆成两份独立摘要。

### 5.1 · 消元并确定生态可行区间

<table>
<thead><tr><th width="50%">文献的分析流程 · Literature Workflow</th><th width="50%">我们的对应分析 · Model Calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 数学判据</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Haque (2011) · Mathematical Biosciences, steady-state analysis</a></p><p>原论文先从捕食者–猎物二维稳态方程出发：同时令 F₁(X,Y)=0、F₂(X,Y)=0，再区分捕食者缺席与共存情况。||The cited predator–prey study starts from simultaneous steady-state equations F₁(X,Y)=F₂(X,Y)=0 and separates boundary states from coexistence.</p></td><td><strong>1. 我们的代入 / 推导</strong><p>undefined</p></td></tr>
<tr><td><strong>2. 文献步骤 / 数学判据</strong><p>文献式的消元顺序：先用一条 nullcline 表示一个未知量，再代入另一方程，所得根才是稳态候选者。||Elimination workflow: solve one nullcline for one variable, substitute it into the other, and treat resulting roots as candidate steady states.</p></td><td><strong>2. 我们的代入 / 推导</strong><p>undefined</p></td></tr>
<tr><td><strong>3. 文献步骤 / 数学判据</strong><p>稳态存在性与种群可行性是两个检验：代数方程的实根还必须回代检查 X&gt;0、Y&gt;0。||Existence of a real algebraic root and ecological feasibility are separate tests: substitute each root back and require X&gt;0,Y&gt;0.</p></td><td><strong>3. 我们的代入 / 推导</strong><p>undefined</p><details><summary><strong>具体数学说明：5.1 对应步骤的完整计算</strong></summary>
<h6>两条零增长线</h6>
<p>令 <code>\dot y=0</code>。如果 <code>Y=0</code>，得到猎物独存边界；若 <code>Y\gt 0</code>，则</p>
<p><img src="equations/math-7f0e222e9bf3.svg" alt="\frac{emX}{\beta+Y}=d \ \Longleftrightarrow\quad Y_G(X)=\frac{emX}{d}-\beta." /></p>
<p>这是捕食者零增长线（Predator Nullcline）在 <code>(X,Y)</code> 平面的非零分支。</p>
<p>另一边，由 <code>\dot x=0</code> 且 <code>X\gt 0</code>，</p>
<p>![f(X)=\frac{mY}{\beta+Y} \ \Longleftrightarrow\quad \beta f(X)=\[m-f(X)\]Y.](equations/math-b2490f979584.svg)</p>
<p>在可行共存点 <code>m\gt f(X)\gt 0</code>，故猎物零增长线（Prey Nullcline）可写为</p>
<p><img src="equations/math-8309cd68243b.svg" alt="\boxed{Y_F(X)=\frac{\beta f(X)}{m-f(X)}}." /></p>
<p>两条零增长线的交点 <code>Y_G(X)=Y_F(X)\gt 0</code> 就是可行共存平衡点。消去 <code>Y</code>：</p>
<p><img src="equations/math-ed4b9eec69e8.svg" alt="\beta+Y=\frac{emX}{d},\qquad \frac{mXY}{\beta+Y}=\frac{dY}{e}." /></p>
<p>所以 <code>\dot x=0</code> 给出</p>
<p><img src="equations/math-f13275dd0df1.svg" alt="Xf(X)=\frac{dY}{e}=mX-\frac{d\beta}{e}," /></p>
<p><img src="equations/math-c5f33665a081.svg" alt="\boxed{P(X)=mX-\frac{d\beta}{e}-Xf(X)=m(X-s)-Xf(X)=0}." /></p>
<h6>为什么根必须在 <code>(s,k)</code>？</h6>
<p>首先</p>
<p><img src="equations/math-2eff56c71b10.svg" alt="Y=\frac{emX}{d}-\beta&gt;0 \ \Longleftrightarrow\quad X&gt;\frac{d\beta}{em}=s." /></p>
<p>而在根上</p>
<p><img src="equations/math-0358da69f7da.svg" alt="f(X)=m\left(1-\frac{s}{X}\right)&gt;0." /></p>
<p>对于 <code>X\gt 0</code>，函数 <code>f(X)=r(1-X/k)(1+\alpha X)</code> 的符号由 <code>(1-X/k)</code> 决定，因此 <code>f(X)\gt 0</code> 意味着 <code>X\lt k</code>。</p>
<p>于是可行根满足 <code>s\lt X\lt k</code>。这样的区间存在必须有 <code>s\lt k</code>，等价于 <code>emk\gt d\beta</code>。</p>
<p>反过来，若 <code>s\lt k</code>，由于 <code>f(s)\gt 0</code>，</p>
<p><img src="equations/math-35ff430722c0.svg" alt="P(s)=m(s-s)-sf(s)=-sf(s)&lt;0," /></p>
<p><img src="equations/math-6b42e5651cdb.svg" alt="P(k)=m(k-s)-kf(k)=m(k-s)&gt;0." /></p>
<p>由 Intermediate Value Theorem（介值定理），<code>(s,k)</code> 至少存在一根。</p>
<p>还需排除该区间之外的其他正根：</p>
<p>• 对 <code>0\lt X\le s</code>，因为 <code>X\le s\lt k</code>，有 <code>m(X-s)\le0</code> 且 <code>Xf(X)\gt 0</code>，故 <code>P(X)\lt 0</code>。</p>
<p>• 对 <code>X\ge k</code>，有 <code>m(X-s)\gt 0</code> 且 <code>f(X)\le0</code>，故 <code>P(X)\gt 0</code>。</p>
<p>因此所有正根必然位于 <code>(s,k)</code>，反之每个这样的根都确定一个 <code>X,Y\gt 0</code> 的共存平衡点。若 <code>s\ge k</code>，任何可行根都不可能存在。</p>
<p><strong>关键区别：</strong> <code>X</code> 是平衡点的猎物坐标，不是某条时间轨迹的 <code>x(t)</code>；<code>s</code> 是判定捕食者低密度净增长正负的临界猎物密度，不是额外平衡点。</p>
</details></td></tr>
</tbody>
</table>

### 5.2 · 先用系数符号约束正根

<table>
<thead><tr><th width="50%">文献的分析流程 · Literature Workflow</th><th width="50%">我们的对应分析 · Model Calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 数学判据</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Standard polynomial root tests · Descartes' sign rule (used alongside Haque 2011)</a></p><p>实多项式的正根计数先使用 Descartes' Rule of Signs：观察按降幂排列的非零系数出现几次符号变化。此判据属于标准代数工具，不是从相关生态论文中直接照搬的特殊定理。||Apply the standard Descartes' rule of signs: count sign changes in nonzero coefficients in descending order. This is ordinary algebra, not a model-specific theorem copied from the ecological article.</p></td><td><strong>1. 我们的代入 / 推导</strong><p>undefined</p></td></tr>
<tr><td><strong>2. 文献步骤 / 数学判据</strong><p>正根计数之后还需要用负半轴检验与可行区间端点检验排除错误的根数解释。||Root counting must be supplemented by checks on the negative axis and the endpoints of the feasible interval.</p></td><td><strong>2. 我们的代入 / 推导</strong><p>undefined</p></td></tr>
<tr><td><strong>3. 文献步骤 / 数学判据</strong><p>若 m&gt;r，系数符号变为 +,−,+,−，笛卡尔法则只允许一个或三个正根；究竟是哪一种，要进入判别式步骤。||If m&gt;r, the sign sequence +,−,+,− permits one or three positive roots; the cubic discriminant resolves which possibility occurs.</p></td><td><strong>3. 我们的代入 / 推导</strong><p>undefined</p><details><summary><strong>具体数学说明：5.2 对应步骤的完整计算</strong></summary>
<p>原来的弱阿利增长函数为</p>
<p>![f(X)=r\left(1-\frac Xk\right)(1+\alpha X) =r\left\[1+\left(\alpha-\frac1k\right)X-\frac{\alpha}{k}X^2\right\].](equations/math-2bb000e84952.svg)</p>
<p>乘以 <code>X</code>：</p>
<p><img src="equations/math-f5660e4ae156.svg" alt="Xf(X)=rX+r\left(\alpha-\frac1k\right)X^2-\frac{r\alpha}{k}X^3." /></p>
<p>代入 <code>P(X)=mX-d\beta/e-Xf(X)</code>，整理得到</p>
<p><img src="equations/math-2cc5c32422b8.svg" alt="\boxed{ P(X)=\frac{r\alpha}{k}X^3 -r\left(\alpha-\frac1k\right)X^2 +(m-r)X-\frac{d\beta}{e}. }" /></p>
<p>在 <code>\alpha k\gt 1</code> 下，系数依次为</p>
<p><img src="equations/math-6184d07db235.svg" alt="\underbrace{+}_{X^3},\quad \underbrace{-}_{X^2},\quad \underbrace{\operatorname{sgn}(m-r)}_X,\quad \underbrace{-}_{1}." /></p>
<p><strong>情况一：<code>m\le r</code>。</strong> 当 <code>m\lt r</code> 时，符号序列为 <code>(+,-,-,-)</code>；当 <code>m=r</code> 时，去掉零系数后为 <code>(+,-,-)</code>。两者都只有一次符号变化。Descartes' Rule of Signs（笛卡尔符号法则）说明正根数<strong>按重数计</strong>恰为 1；结合 5.1 已证明至少存在一个正根，因此它必定是一个简单正根。</p>
<p><strong>情况二：<code>m\gt r</code>。</strong> 符号序列为 <code>(+,-,+,-)</code>，有三次符号变化。因此正根数按重数计只能是 3 或 1。</p>
<p>还要检查是否可能出现负实根。令 <code>u\ge0</code>，因为 <code>A\gt 0,B\lt 0,C\gt 0,D\lt 0</code>，</p>
<p><img src="equations/math-2391fd7fdc78.svg" alt="P(-u)=-Au^3+Bu^2-Cu+D&lt;0." /></p>
<p>所以 <code>m\gt r</code> 时不存在非正实根。换句话说，<strong>只要三次方程有三个不同实根，它们全是正的</strong>；而 5.1 又证明所有正根均位于 <code>(s,k)</code>，所以三根全部生态可行。</p>
<p>这说明分类表中的 <strong><code>m\gt r</code> 条件不能遗漏</strong>。当 <code>m\le r</code> 时，即使判别式指示有多个实根，其中也只有一个正根，不能把所有实根都当作共存平衡点。</p>
</details></td></tr>
</tbody>
</table>

### 5.3 · 用判别式区分实根结构

<table>
<thead><tr><th width="50%">文献的分析流程 · Literature Workflow</th><th width="50%">我们的对应分析 · Model Calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 数学判据</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Standard cubic discriminant and model-specific root counting (Haque 2011 for ecological context)</a></p><p>三次判别法针对 aX³+bX²+cX+d₀，计算 Δ=b²c²−4ac³−4b³d₀−27a²d₀²+18abcd₀。它区分三个不同实根、一个实根与重根。||The standard cubic discriminant Δ=b²c²−4ac³−4b³d₀−27a²d₀²+18abcd₀ separates three distinct real roots, one real root, and repeated-root cases.</p></td><td><strong>1. 我们的代入 / 推导</strong><p>undefined</p></td></tr>
<tr><td><strong>2. 文献步骤 / 数学判据</strong><p>判别式的判定顺序：Δ&gt;0 三个不同实根；Δ&lt;0 一个实根；Δ=0 至少一个重根。还需独立验证每个根的生态可行性。||Decision sequence: Δ&gt;0 gives three distinct real roots; Δ&lt;0 one real root; Δ=0 repeated roots. Ecological feasibility remains a separate check.</p></td><td><strong>2. 我们的代入 / 推导</strong><p>undefined</p><details><summary><strong>具体数学说明：5.3 对应步骤的完整计算</strong></summary>
<p>对于一般三次式</p>
<p><img src="equations/math-d4e8d3ca606c.svg" alt="P(X)=AX^3+BX^2+CX+D,\qquad A\ne0," /></p>
<p>其判别式定义为</p>
<p><img src="equations/math-d1ea9bb09357.svg" alt="\boxed{ \Delta_P=B^2C^2-4AC^3-4B^3D-27A^2D^2+18ABCD. }" /></p>
<p>为了理解这条公式从何而来，将三次方程<strong>仅作代数平移</strong>：</p>
<p><img src="equations/math-58e8d59e1920.svg" alt="X=u-\frac{B}{3A}." /></p>
<p>将其代入 <code>P(X)=0</code> 后，二次项消失：</p>
<p><img src="equations/math-60043d8baade.svg" alt="u^3+pu+q=0," /></p>
<p>其中</p>
<p><img src="equations/math-ed0232267851.svg" alt="\boxed{ p=\frac{3AC-B^2}{3A^2},\qquad q=\frac{2B^3-9ABC+27A^2D}{27A^3}. }" /></p>
<p>定义 Cardano 辅助量</p>
<p><img src="equations/math-0e03eb345c50.svg" alt="H=\left(\frac q2\right)^2+\left(\frac p3\right)^3." /></p>
<p>展开和整理可核实</p>
<p><img src="equations/math-48ff21eccc52.svg" alt="\boxed{\Delta_P=A^4(-4p^3-27q^2)=-108A^4H}." /></p>
<p>由于 <code>A^4\gt 0</code>，有 <code>\mathrm{sgn}\Delta_P=-\mathrm{sgn}H</code>。因此：</p>
<p>• <code>H\gt 0</code>（<code>\Delta_P\lt 0</code>）：一个简单实根及两个共轭复根。</p>
<p>• <code>H\lt 0</code>（<code>\Delta_P\gt 0</code>）：三个互异实根。</p>
<p>• <code>H=0</code>（<code>\Delta_P=0</code>）：有重根。</p>
<p>判别式也可写为根的差的平方乘积：</p>
<p><img src="equations/math-ca1f98c45379.svg" alt="\Delta_P=A^4(X_1-X_2)^2(X_1-X_3)^2(X_2-X_3)^2." /></p>
<p>这里的 <code>X_1,X_2,X_3</code> 是<strong>复数域中按重数计的三个根</strong>。当任意两根重合时，乘积为零。因此判别式等于零正好检测根的碰撞。</p>
<p><strong>几何理解。</strong> 三次曲线的导数为</p>
<p><img src="equations/math-54ccdb7ab9a5.svg" alt="P'(X)=3AX^2+2BX+C." /></p>
<p>若导数有两个不同实根，曲线有局部极大值和局部极小值。三条实根需要曲线的局部极大值在横轴上方、局部极小值在横轴下方；二重根处，曲线在局部极值点接触横轴；三重根处，曲线以水平切线穿过横轴，是驻点拐点。只有一个实根时，曲线在实轴上仅有一个交点。</p>
<p><strong>与报告记号对应。</strong> 报告写作</p>
<p><img src="equations/math-7deef1586852.svg" alt="P(X)=\vartheta_1X^3+3\vartheta_2X^2+3\vartheta_3X+\vartheta_4," /></p>
<p><img src="equations/math-716649b919cf.svg" alt="\vartheta_1=\frac{r\alpha}{k},\quad \vartheta_2=-\frac r3\left(\alpha-\frac1k\right),\quad \vartheta_3=\frac{m-r}{3},\quad \vartheta_4=-\frac{d\beta}{e}." /></p>
<p>代入 <code>A=\vartheta_1,B=3\vartheta_2,C=3\vartheta_3,D=\vartheta_4</code>，可得报告的公式 (3.3)：</p>
<p><img src="equations/math-becedb8afc02.svg" alt="\boxed{ \Delta_P=27\left( 3\vartheta_2^2\vartheta_3^2 -4\vartheta_1\vartheta_3^3 -4\vartheta_2^3\vartheta_4 -\vartheta_1^2\vartheta_4^2 +6\vartheta_1\vartheta_2\vartheta_3\vartheta_4 \right)" /></p>
<p>上面的多项式平移仅用于求解代数方程，不是对原始 ODE 进行无量纲化；时间和种群密度的原始尺度均未改变。</p>
</details></td></tr>
</tbody>
</table>

### 5.4 · 区分二重根和三重根

<table>
<thead><tr><th width="50%">文献的分析流程 · Literature Workflow</th><th width="50%">我们的对应分析 · Model Calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 数学判据</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Polynomial multiplicity test · model-specific derivation</a></p><p>重根判定使用 P(z)=P'(z)=0；若 P''(z)≠0 为二重根，若 P''(z)=0、P'''(z)≠0 则是三重根。这个判据只数代数重数，不直接分类稳定性。||A repeated root satisfies P(z)=P'(z)=0; P''(z)≠0 identifies a double root, while P''(z)=0 and P'''(z)≠0 identifies a triple root. Multiplicity alone does not classify stability.</p></td><td><strong>1. 我们的代入 / 推导</strong><p>undefined</p></td></tr>
<tr><td><strong>2. 文献步骤 / 数学判据</strong><p>在求根的文献式流程中必须区分不同根数和按重数计数：二重根加一单根只提供两个不同平衡点。||Always distinguish the number of distinct roots from algebraic multiplicity: one double root plus one simple root yields only two distinct equilibria.</p></td><td><strong>2. 我们的代入 / 推导</strong><p>undefined</p><details><summary><strong>具体数学说明：5.4 对应步骤的完整计算</strong></summary>
<h6>为什么 <code>P(z)=P'(z)=0</code> 表示重根？</h6>
<p>若 <code>z</code> 是一个二重根、<code>w</code> 是另一简单根，则</p>
<p><img src="equations/math-fffc1c187ff8.svg" alt="P(X)=A(X-z)^2(X-w),\qquad z\ne w." /></p>
<p>于是 <code>P(z)=0</code>，对 <code>X</code> 求导也有 <code>P'(z)=0</code>，但</p>
<p><img src="equations/math-1c382849ab33.svg" alt="P''(z)=2A(z-w)\ne0." /></p>
<p>相反，若三根完全重合，</p>
<p><img src="equations/math-c29c2d446c90.svg" alt="P(X)=A(X-z)^3," /></p>
<p>则</p>
<p><img src="equations/math-8b74f0fb4003.svg" alt="P(z)=P'(z)=P''(z)=0,\qquad P'''(z)=6A\ne0." /></p>
<p>因此当 <code>\Delta_P=0</code> 且 <code>z</code> 是重根时：</p>
<p><img src="equations/math-1719235df2cf.svg" alt="\boxed{ \begin{cases} P''(z)\ne0 &amp;\Rightarrow\ \text{二重根 }z\text{ 加另一简单根},\\ P''(z)=0 &amp;\Rightarrow\ \text{一个三重根 }z. \end{cases}}" /></p>
<p>若有一个二重根和一个简单根，它们对应<strong>两个不同平衡点</strong>；三重根只对应<strong>一个平衡点</strong>。代数重数不等于不同平衡点数量，也不能直接当作动力学稳定性分类。</p>
<h6>三重根的位置</h6>
<p>由 <code>P''(X)=6AX+2B</code>，三重根必须满足</p>
<p><img src="equations/math-dd663dd43350.svg" alt="z=-\frac B{3A} =\frac{k-1/\alpha}{3}." /></p>
<p>要真正形成三重根，还必须同时满足 <code>P(z)=P'(z)=0</code>。在报告的 <code>\vartheta_i</code> 记号下，给定 <code>\Delta_P=0</code> 时，等价的额外判据是</p>
<p><img src="equations/math-6804c44e96d3.svg" alt="\boxed{\vartheta_2^2=\vartheta_1\vartheta_3.}" /></p>
<h6>实际求根：Cardano 与三角函数公式</h6>
<p>使用上一节的 <code>u^3+pu+q=0</code> 与 <code>H=(q/2)^2+(p/3)^3</code>。</p>
<p><strong>一个简单实根（<code>H\gt 0</code>）：</strong></p>
<p>![\boxed{ X=-\frac B{3A} +\sqrt\[3\]{-\frac q2+\sqrt H} +\sqrt\[3\]{-\frac q2-\sqrt H}. }](equations/math-5925a1df606d.svg)</p>
<p>这里的立方根取实立方根。</p>
<p><strong>三个不同实根（<code>H\lt 0</code>）：</strong> 此时 <code>p\lt 0</code>。设</p>
<p><img src="equations/math-0e651f9007ee.svg" alt="\theta=\frac13\arccos\left(\frac{3q}{2p}\sqrt{-\frac3p}\right)." /></p>
<p>则</p>
<p><img src="equations/math-82036323f63b.svg" alt="\boxed{ X_j=-\frac B{3A} +2\sqrt{-\frac p3} \cos\left(\theta-\frac{2\pi j}{3}\right), \qquad j=0,1,2. }" /></p>
<p><strong>二重根与简单根（<code>H=0,\ p\ne0</code>）：</strong></p>
<p><img src="equations/math-e7a2544cbd23.svg" alt="\boxed{ X_{\mathrm{double}}=-\frac B{3A}-\frac{3q}{2p}, \qquad X_{\mathrm{simple}}=-\frac B{3A}+\frac{3q}{p}. }" /></p>
<p><strong>三重根（<code>H=0,\ p=q=0</code>）：</strong></p>
<p><img src="equations/math-2442f47d5f3d.svg" alt="\boxed{X_{\mathrm{triple}}=-\frac B{3A}.}" /></p>
<p>这些公式计算的是三次多项式的<strong>代数根</strong>。若 <code>m\le r</code> 且有三个不同实根，仍必须选出唯一处于 <code>(s,k)</code> 的正根；不能因为公式给出三个实数就报告三个共存点。对每个可行根再代入 <code>Y=emX/d-\beta</code>。</p>
</details></td></tr>
</tbody>
</table>

### 5.5 · 代入原参数检验全部根型

<table>
<thead><tr><th width="50%">文献的分析流程 · Literature Workflow</th><th width="50%">我们的对应分析 · Model Calculation</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 数学判据</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Haque (2011) · analytic results checked with numerical examples</a></p><p>理论判别给出根数以后，数值/解析案例应完成四步：固定参数→解 P→筛选可行根→回代 Y。只报告判别式符号而不检查根坐标是不完整的。||After classifying root counts, a complete worked case fixes parameters, solves P, filters feasible roots, and reconstructs Y. A discriminant sign alone is not a checked equilibrium.</p></td><td><strong>1. 我们的代入 / 推导</strong><p>undefined</p></td></tr>
<tr><td><strong>2. 文献步骤 / 数学判据</strong><p>研究报告的分析过程必须把“存在多个稳态”和“这些稳态吸引轨迹”严格分开，稳定性需要另外求 Jacobian。||The workflow separates the existence of several equilibria from their attractiveness; stability requires an independent Jacobian calculation.</p></td><td><strong>2. 我们的代入 / 推导</strong><p>undefined</p><details><summary><strong>具体数学说明：5.5 对应步骤的完整计算</strong></summary>
<p>以下均使用<strong>原始时间、原始密度及原始参数</strong>。前三类例子采用报告 Section 4.2.1 中的固定参数族：</p>
<p><img src="equations/math-741af38bdd8f.svg" alt="(r,k,\alpha,\beta,e,d)= \left(\frac{17}{3},\frac{17}{3},1,\frac83,1,1\right)," /></p>
<p>仅改变捕食强度 <code>m</code>。此时</p>
<p><img src="equations/math-ed47708c7b48.svg" alt="f(X)=\frac{17}{3}\left(1-\frac{3X}{17}\right)(1+X)," /></p>
<p><img src="equations/math-7f209f6e0a55.svg" alt="\boxed{ P_m(X)=X^3-\frac{14}{3}X^2 +\left(m-\frac{17}{3}\right)X-\frac83 }" /></p>
<p>并且</p>
<p><img src="equations/math-8a61b4a7c512.svg" alt="s=\frac{8}{3m},\qquad Y=mX-\frac83." /></p>
<p>对这个三次式直接代入判别式公式，得到</p>
<p><img src="equations/math-81afbe54bdf0.svg" alt="\boxed{ \Delta_P(m)=-\frac4{27}(m-12)(3m-37)(9m+17). }" /></p>
<p>由于 <code>m\gt 0</code>，因子 <code>9m+17</code> 始终为正。故此参数族在 <code>m=12</code>、<code>m=37/3</code> 分别出现两次重根碰撞，中间为三个简单根。</p>
<table><tbody><tr><td><code>m</code></td><td>不同的可行 <code>X</code> 根（数值或精确值）</td><td>数量</td></tr><tr><td><code>11.95</code></td><td><code>X\approx2.712898</code></td><td><strong>1</strong></td></tr><tr><td><code>12</code></td><td><code>X=1</code>（二重），<code>X=8/3</code>（简单）</td><td><strong>2</strong></td></tr><tr><td><code>73/6</code></td><td><code>X\approx0.745653,\ 1.443494,\ 2.477520</code></td><td><strong>3</strong></td></tr><tr><td><code>37/3</code></td><td><code>X=2/3</code>（简单），<code>X=2</code>（二重）</td><td><strong>2</strong></td></tr><tr><td><code>12.4</code></td><td><code>X\approx0.643362</code></td><td><strong>1</strong></td></tr></tbody></table>
<p><strong>逐步验证第一个二重根：</strong> 取 <code>m=12</code>，</p>
<p><img src="equations/math-ae03b39f401d.svg" alt="\begin{aligned} P_{12}(X) &amp;=X^3-\frac{14}{3}X^2+\frac{19}{3}X-\frac83\\ &amp;=\boxed{(X-1)^2\left(X-\frac83\right)}. \end{aligned}" /></p>
<p>所以 <code>X=1</code> 是二重根，<code>X=8/3</code> 是简单根。计算捕食者密度：</p>
<p><img src="equations/math-53c8e12d45cf.svg" alt="Y(1)=12-\frac83=\frac{28}{3}&gt;0," /></p>
<p><img src="equations/math-2d783cc509da.svg" alt="Y(8/3)=12\cdot\frac83-\frac83=\frac{88}{3}&gt;0." /></p>
<p>两者都位于可行区间 <code>8/36=2/9\lt X\lt 17/3</code>，因此是<strong>两个不同共存平衡点</strong>。</p>
<p><strong>逐步验证第二个二重根：</strong> 取 <code>m=37/3</code>，</p>
<p><img src="equations/math-c5d02cb0c9f6.svg" alt="\boxed{ P_{37/3}(X)=(X-2)^2\left(X-\frac23\right). }" /></p>
<p>因此 <code>X=2</code> 是二重根，<code>X=2/3</code> 是简单根，仍然是两个不同共存点。</p>
<p><strong>三重根的精确示例：</strong> 在报告 Section 4.2.4 的参数族中取 <code>d=1</code>，得到：</p>
<p><img src="equations/math-be422c7b9247.svg" alt="(r,k,\alpha,m,\beta,e,d) =\left(1,1,4,\frac74,\frac1{16},1,1\right)." /></p>
<p>此时</p>
<p><img src="equations/math-9a31b83ada7a.svg" alt="\boxed{ P(X)=4X^3-3X^2+\frac34X-\frac1{16} =4\left(X-\frac14\right)^3. }" /></p>
<p>于是唯一不同的根为 <code>X=1/4</code>，重数为 3；对应</p>
<p><img src="equations/math-d74513084e94.svg" alt="s=\frac1{28}&lt;\frac14&lt;1=k, \qquad Y=\frac74\cdot\frac14-\frac1{16}=\frac38&gt;0." /></p>
<p>因此只有<strong>一个</strong>可行共存平衡点 <code>E=(1/4,3/8)</code>，而不是三个。</p>
<p>所有示例均是具体原始模型的平衡方程计算；图像示意与根数结论不等于 Jacobian 稳定性结论。稳定性分类属于 Slide 07–08。</p>
<h6>5.6 根数、重数和稳定性的术语区别</h6>
<table><tbody><tr><td>概念</td><td>正确问题</td><td>对本页的作用</td></tr><tr><td>Algebraic root（代数根）</td><td><code>P(X)=0</code> 有哪些复数或实数解？</td><td>解三次方程</td></tr><tr><td>Real root（实根）</td><td>根是否为实数？</td><td>判别式 <code>\Delta_P</code> 的主要作用</td></tr><tr><td>Positive / feasible root（正根／可行根）</td><td>是否有 <code>s\lt X\lt k</code>、<code>Y\gt 0</code>？</td><td>决定能否解释为共存平衡点</td></tr><tr><td>Multiplicity（重数）</td><td>一根重复了几次？</td><td>二重＋简单是两个点；三重是一个点</td></tr><tr><td>Stability（稳定性）</td><td>轨迹是否靠近平衡点？</td><td>必须进一步计算 Jacobian，不由重数直接决定</td></tr></tbody></table>
<p><strong>为什么不能仅凭 <code>\Delta_P\gt 0</code> 宣称三个共存点？</strong> <code>\Delta_P\gt 0</code> 只数三个互异实根；当 <code>m\le r</code>，由符号法则只有一个正根。需结合 <code>m\gt r</code> 排除负根。</p>
<p><strong>为什么在 <code>\Delta_P=0</code> 还要看 <code>P''(z)</code>？</strong> 因为零判别式只说明存在重根；曲线可能与横轴相切（二重）或以水平切线穿过横轴（三重）。</p>
<p><strong>为什么三次方程最多三个共存平衡点？</strong> 一个三次多项式最多有三个不同实根，每个可行 <code>X</code> 唯一确定 <code>Y=emX/d-\beta</code>；所以最多三个不同共存点。</p>
<p><strong>三个平衡点是否都稳定？</strong> 不会：中间点必然是鞍点。根数属于存在性分析，稳定性属于局部动力学分析；在三个简单可行根情况下，报告后续证明中间平衡点是鞍点。</p>
<p><strong>与下一页的联系。</strong> Slide 06 随 <code>m</code> 变化研究重根碰撞（Fold / Saddle-node）。这里 <code>P(z)=P'(z)=0</code> 是碰撞条件；Slide 07 使用 <code>P'(X)</code> 继续研究 Jacobian 行列式及稳定性。</p>
<hr/>
<p><strong>来源对应：</strong> 小组报告 <a href="../references/report-v9/Report_Group2_v9.pdf">*Report_Group2_v9*</a>，Section 3.1，Eqs. (3.1)–(3.4) 及 Table 2；原始参数数值例子见 Section 4.2.1（双 Fold）和 Section 4.2.4（三重根）。本页的展开式计算、判别式符号证明、显式 Cardano 公式及视觉示例是对该报告及 Slide 05 的数学补充；没有对 ODE 作无量纲化。</p>
<p><a href="figures/cubic-root-cases-zh.py">复现图 5.1</a>：运行同名 Python 文件，依赖 NumPy 和 Matplotlib。脚本使用第 5.5 节的精确参数，并在旁边生成 SVG。</p>
</details></td></tr>
</tbody>
</table>


---

[上一页：Slide 04](../Detailed%20Explanation%20for%20Slide%2004/README.md) · [下一页：Slide 06](../Detailed%20Explanation%20for%20Slide%2006/README.md)

**公式源码：** [完整 LaTeX](equations/source.json) · [SVG 生成脚本](../scripts/render_equations.mjs)。展开笔记中的大公式使用矢量图显示。

**报告源码：** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [材料来源与复算说明](../references/README.md)
