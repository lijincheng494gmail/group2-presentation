[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 06](../Detailed%20Explanation%20for%20Slide%2006/README.md) · [下一页：Slide 08](../Detailed%20Explanation%20for%20Slide%2008/README.md)

# Slide 07 — 从线性化判断局部稳定性

> Local Stability from the Linearisation

本页研究固定参数下、某个平衡点附近的轨迹。局部稳定性回答附近扰动的去向。

## 01 — Mathematical Questions（数学问题）

- 已知平衡点后，怎样判断一个小扰动最终衰减还是增大？
- 为什么只算 Jacobian 的迹和行列式，就能完成双曲情形的分类？
- 三次方程根处的斜率能告诉我们什么，又有哪些结论必须另查？

## 02 — Main Results（核心结果）

### 先把平衡点附近的运动写出来

令 $`E^{(j)}=(X_j,Y_j)`$，用 $`u=x-X_j`$、$`v=y-Y_j`$ 表示小扰动。Jacobian（雅可比矩阵）给出扰动的一阶变化：

![\begin{pmatrix}\dot u\\\dot v\end{pmatrix} =J_j\begin{pmatrix}u\\v\end{pmatrix} +O\!\left(\lVert(u,v)\rVert^2\right).](equations/math-37a0c7c95d5a.svg)

特征值的实部表示小扰动在相应方向上的增长或衰减。两个实部都不为零时，平衡点是 **Hyperbolic（双曲）** 的，线性化可以判断局部稳定性。

### 用两个数概括特征值

定义 Trace（迹）和 Determinant（行列式）：

![T_j=\operatorname{tr}J_j,\qquad D_j=\det J_j.](equations/math-83b4909a88a1.svg)

特征值满足

![\lambda^2-T_j\lambda+D_j=0.](equations/math-9a11a5e24a97.svg)

| 条件 | 局部类型 | 小扰动的含义 |
|:---|:---|:---|
| $`D_j\lt 0`$ | Saddle（鞍点） | 一个方向吸引，一个方向排斥 |
| $`D_j\gt 0,\ T_j\lt 0`$ | Sink（吸引型） | 足够小的扰动最终衰减 |
| $`D_j\gt 0,\ T_j\gt 0`$ | Source（排斥型） | 附近非平衡轨迹向外离开 |

这里的吸引是**局部**结论，不代表所有初始状态都趋向这个点；也不等同于 P3 的 Permanence（持续生存）。

### 三次方程已经告诉了我们一半答案

沿用 P5 的平衡多项式 $`P(X)=m(X-s)-Xf(X)`$，其中 $`s=d\beta/(em)`$。本模型有一个关键联系：

![\boxed{D_j=d\left(1-\frac{s}{X_j}\right)P'(X_j).}](equations/math-d5bf61d10889.svg)

共存平衡点满足 $`X_j\gt s`$，所以前面的因子为正：**根处斜率的正负，就是行列式的正负。** 三个不同根从左到右的斜率依次为正、负、正。

![真实参数例子中，三个根的斜率与行列式符号](figures/root-slopes-zh.svg)

**因此，中间的共存平衡点必然是鞍点。两个外侧点的行列式为正，还要检查迹，才能判断它们吸引还是排斥。** 图中是多项式的函数曲线，不是时间轨迹，也不是参数分岔图；参数与数值见 7.4。

若出现 $`D_j=0`$，或 $`D_j\gt 0`$ 且 $`T_j=0`$，就进入 [P8 的非线性分析](../Detailed%20Explanation%20for%20Slide%2008/README.md)。

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

**按每一行从左到右读：**左栏是调研论文或数学专著里具体的分析顺序与判据，右栏紧跟着展示本模型的等式、计算和结论。长证明就在相应的**右栏**展开，不再把引用列表与计算摘要硬拼在一起。

### 7.1 · 把线性化写到本模型上

<table>
<thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：我们的对应数学计算</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 判据</strong><p><a href="https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/resources/lec8_6243_2003/">Megretski (2003), MIT 6.243J Lecture 8: Local Behavior at Equilibria</a></p><p>Megretski（MIT Lecture 8，2003）的 Theorem 8.1 使用平衡点处 Jacobian 的 Hurwitz 谱条件判断局部指数稳定，要求向量场在邻域满足一阶近似条件。</p></td><td><strong>1. 我们的代入 / 证明</strong><p>我们的 F(x,y)=xf(x)−mxy/(β+y)、G(x,y)=y(emx/(β+y)−d) 光滑；在共存平衡点 E_j 计算四个偏导得到 J_j。</p></td></tr>
<tr><td><strong>2. 文献步骤 / 判据</strong><p>线性化应利用平衡条件简化，否则复杂的分式容易遮蔽稳定性。</p></td><td><strong>2. 我们的代入 / 证明</strong><p>由 emX/(β+Y)=d 与 f(X)=mY/(β+Y)，得到 J_j 的化简形式，再计算 T_j、D_j。</p><details><summary><strong>具体数学说明：7.1 本模型完整推导</strong></summary>
<h6>从原始系统开始</h6>
<p>本页保持原始状态变量和时间，不作无量纲化。记</p>
<p><img src="equations/math-f3b2c181cd88.svg" alt="\begin{aligned} F(x,y)&amp;=xf(x)-\frac{mxy}{\beta+y},\\ G(x,y)&amp;=y\left(\frac{emx}{\beta+y}-d\right),\\ f(x)&amp;=r(1-x/k)(1+\alpha x). \end{aligned}" /></p>
<p>所有参数均为正，沿用报告的弱阿利条件 <code>\alpha k\gt 1</code>。Jacobian 是对右端函数求偏导，而不是对平衡点坐标求导：</p>
<p><img src="equations/math-92f5e4cd6623.svg" alt="J(x,y)= \begin{pmatrix} F_x&amp;F_y\\G_x&amp;G_y \end{pmatrix}." /></p>
<p>乘积法则与商法则分别给出</p>
<p><img src="equations/math-64e6633cd165.svg" alt="\begin{aligned} F_x&amp;=f(x)+xf'(x)-\frac{my}{\beta+y},\\ F_y&amp;=-\frac{m\beta x}{(\beta+y)^2},\\ G_x&amp;=\frac{em y}{\beta+y},\\ G_y&amp;=\frac{em\beta x}{(\beta+y)^2}-d. \end" /></p>
<p>例如，<code>\partial_y[y/(\beta+y)]=\beta/(\beta+y)^2</code>，因此 <code>F_y</code> 中必须保留因子 <code>\beta</code>。</p>
<h6>在共存平衡点代入两条平衡条件</h6>
<p>在 <code>E^{(j)}=(X_j,Y_j)</code>，<code>X_j,Y_j\gt 0</code>，所以</p>
<p><img src="equations/math-b0a4a963d4ed.svg" alt="\frac{emX_j}{\beta+Y_j}=d, \qquad f(X_j)=\frac{mY_j}{\beta+Y_j}." /></p>
<p>令 <code>s=d\beta/(em)</code>，则</p>
<p><img src="equations/math-a5bfb2718496.svg" alt="\frac{\beta}{\beta+Y_j}=\frac{s}{X_j}, \qquad \frac{Y_j}{\beta+Y_j}=1-\frac{s}{X_j}." /></p>
<p>逐项简化：</p>
<p>• <code>F_x</code> 中 <code>f(X_j)</code> 与捕食损失项抵消，留下 <code>X_jf'(X_j)</code>。</p>
<p>• <code>F_y=-m\beta X_j/(emX_j/d)^2=-ds/(eX_j)</code>。</p>
<p>• <code>G_x=em(1-s/X_j)</code>。</p>
<p>• <code>G_y=d\beta/(\beta+Y_j)-d=-d(1-s/X_j)</code>。</p>
<p>因此</p>
<p>![\boxed{ J_j= \begin{pmatrix} X_jf'(X_j)&amp;-\dfrac{ds}{eX_j}\\\[6pt\] em\left(1-\dfrac{s}{X_j}\right)&amp;-d\left(1-\dfrac{s}{X_j}\right) \end{pmatrix}.}](equations/math-43d7ab3d2d20.svg)</p>
<p>矩阵的左上项描述猎物方向的局部反馈，右下项为负，两个非对角项分别为负、正，反映捕食者增加对猎物的负影响，以及猎物增加对捕食者的正影响。最终稳定性由整个矩阵决定，不能只看某一个元素。</p>
<h6>迹的显式表达式</h6>
<p>直接相加对角项：</p>
<p><img src="equations/math-16a276a87c9c.svg" alt="T_j=X_jf'(X_j)-d\left(1-\frac{s}{X_j}\right)." /></p>
<p>由于</p>
<p><img src="equations/math-d5a4f1f9dab0.svg" alt="f'(x)=r\left(\alpha-\frac1k-\frac{2\alpha x}{k}\right)," /></p>
<p>也可以写成</p>
<p><img src="equations/math-33b03970d95d.svg" alt="\begin{aligned} T_j={}&amp;rX_j\left(\alpha-\frac1k-\frac{2\alpha X_j}{k}\right)\\ &amp;-d\left(1-\frac{d\beta}{emX_j}\right). \end{aligned}" /></p>
</details></td></tr>
</tbody>
</table>

### 7.2 · 连接平衡多项式与行列式

<table>
<thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：我们的对应数学计算</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 判据</strong><p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">Mainul Haque (2011), Detailed Study of the Beddington–DeAngelis Predator–Prey Model</a></p><p>稳态多项式 P(X)=0 可以通过隐函数消元得到，其导数 P'(X) 反映沿零增长曲线的横向变化；还需与 Jacobian 行列式精确联系。</p></td><td><strong>1. 我们的代入 / 证明</strong><p>我们将 J_j 行列式逐项展开，并以 P'=m−f(X)−Xf'(X) 代换，得到 D_j=d(1−s/X_j)P'(X_j)。</p></td></tr>
<tr><td><strong>2. 文献步骤 / 判据</strong><p>在生态可行区间前因子严格为正，因此行列式符号等于多项式根处斜率符号；三个简单根斜率按 +,−,+ 排列。</p></td><td><strong>2. 我们的代入 / 证明</strong><p>因此 D₂&lt;0，中间平衡点必然为 Saddle；两个外侧 D&gt;0，但是否 Sink 仍需检查 T。</p><details><summary><strong>具体数学说明：7.2 本模型完整推导</strong></summary>
<h6>第一步：展开行列式</h6>
<p>为方便阅读，暂记 <code>\theta_j=1-s/X_j\gt 0</code>。由 7.1 的矩阵，</p>
<p><img src="equations/math-a0fa7fca9800.svg" alt="\begin{aligned} D_j &amp;=(X_jf'(X_j))(-d\theta_j) -\left(-\frac{ds}{eX_j}\right)(em\theta_j)\\ &amp;=-d\theta_jX_jf'(X_j)+\frac{dms}{X_j}\theta_j\\ &amp;=d\theta_j\left(\frac{ms}{" /></p>
<h6>第二步：对平衡多项式求导</h6>
<p>求关于 <code>X</code> 的导数时，模型参数固定，所以 <code>s</code> 是常数：</p>
<p><img src="equations/math-213b104ce019.svg" alt="P(X)=m(X-s)-Xf(X), \qquad P'(X)=m-f(X)-Xf'(X)." /></p>
<p>在根 <code>X_j</code> 上，<code>P(X_j)=0</code> 给出</p>
<p><img src="equations/math-18ed0e67eb80.svg" alt="f(X_j)=m\left(1-\frac{s}{X_j}\right)." /></p>
<p>代回后得到</p>
<p><img src="equations/math-c08d08b0ca57.svg" alt="P'(X_j)=\frac{ms}{X_j}-X_jf'(X_j)." /></p>
<p>这正是行列式中的括号，因此</p>
<p><img src="equations/math-d5bf61d10889.svg" alt="\boxed{D_j=d\left(1-\frac{s}{X_j}\right)P'(X_j).}" /></p>
<p>这里 <code>D_j</code> 是 Jacobian 的行列式；它不是 P5 写三次多项式 <code>AX^3+BX^2+CX+D</code> 时使用的常数项 <code>D</code>。</p>
<h6>第三步：三个不同根为什么必有“正、负、正”斜率？</h6>
<p>设 <code>X_1\lt X_2\lt X_3</code>，首项系数 <code>A=r\alpha/k\gt 0</code>。因式分解为</p>
<p><img src="equations/math-c1af49cb3e32.svg" alt="P(X)=A(X-X_1)(X-X_2)(X-X_3)." /></p>
<p>在一个根处求导，只有对相应因子求导的那一项不为零：</p>
<p><img src="equations/math-5264cd32cf81.svg" alt="\begin{aligned} P'(X_1)&amp;=A(X_1-X_2)(X_1-X_3)&gt;0,\\ P'(X_2)&amp;=A(X_2-X_1)(X_2-X_3)&lt;0,\\ P'(X_3)&amp;=A(X_3-X_1)(X_3-X_2)&gt;0. \end{aligned}" /></p>
<p>所以 <code>D_2\lt 0</code>，中间点的两个特征值为异号实数，它必然是鞍点。<code>D_1,D_3\gt 0</code> 只排除了鞍点；它们还可能是吸引型、排斥型，或处于零迹的临界情况。</p>
<h6>其他根结构也可以一起判断</h6>
<p><strong>仅有一个简单可行根。</strong> 由 P5 的 <code>P(s)\lt 0\lt P(k)</code>，且区间内只有这个根，曲线必由负穿到正。简单根的导数不为零，因此 <code>P'(X_j)\gt 0</code>、<code>D_j\gt 0</code>。</p>
<p><strong>一个二重根和一个简单根。</strong> 若</p>
<p><img src="equations/math-e558eb150238.svg" alt="P(X)=A(X-z)^2(X-w),\qquad z\ne w," /></p>
<p>则在简单根处</p>
<p><img src="equations/math-e2f6766bf5ac.svg" alt="P'(w)=A(w-z)^2&gt;0," /></p>
<p>所以简单平衡点仍有正行列式；在二重根处 <code>P'(z)=0</code>，行列式为零。</p>
<p><strong>一个三重根。</strong> <code>P(X)=A(X-z)^3</code> 同样给出 <code>P'(z)=0</code>。重数只能告诉我们需要进入 P8，不能仅凭 <code>D=0</code> 判定吸引或排斥。</p>
</details></td></tr>
</tbody>
</table>

### 7.3 · 由迹与行列式完成双曲分类

<table>
<thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：我们的对应数学计算</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 判据</strong><p><a href="https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/resources/lec8_6243_2003/">Megretski (2003), MIT 6.243J Lecture 8: Local Behavior at Equilibria</a></p><p>对二维 Jacobian 求特征多项式 λ²−Tλ+D=0，其中 T=tr J=λ₁+λ₂、D=det J=λ₁λ₂。</p></td><td><strong>1. 我们的代入 / 证明</strong><p>对每个本模型共存根计算 T_j、D_j；D&lt;0 为 Saddle，D&gt;0,T&lt;0 为 Sink，D&gt;0,T&gt;0 为 Source。</p></td></tr>
<tr><td><strong>2. 文献步骤 / 判据</strong><p>若要区分 Node 与 Focus，还需判断二次判别量 T²−4D 的符号；若零实部则无法只靠双曲线性化。</p></td><td><strong>2. 我们的代入 / 证明</strong><p>我们的 T²−4D≥0 时特征值为实数，否则为复共轭；在 D=0 或 T=0,D&gt;0 时交由 Slide 08 处理。</p><details><summary><strong>具体数学说明：7.3 本模型完整推导</strong></summary>
<h6>为什么只有迹和行列式就够用？</h6>
<p>写</p>
<p><img src="equations/math-7da419c0b720.svg" alt="Jacobian 的四个矩阵元素" /></p>
<p>这里 <code>d_0</code> 是矩阵元素，不是模型死亡率。于是</p>
<p><img src="equations/math-f9eca28365b9.svg" alt="\begin{aligned} \det(\lambda I-J_j) &amp;=(\lambda-a)(\lambda-d_0)-bc\\ &amp;=\lambda^2-(a+d_0)\lambda+(ad_0-bc)\\ &amp;=\lambda^2-T_j\lambda+D_j. \end{aligned}" /></p>
<p>因此</p>
<p><img src="equations/math-3a2b02a235a6.svg" alt="\lambda_j^{\pm} =\frac{T_j\pm\sqrt{T_j^2-4D_j}}{2}, \qquad \lambda_j^++\lambda_j^-=T_j, \qquad \lambda_j^+\lambda_j^-=D_j." /></p>
<p>• <strong><code>D_j\lt 0</code>：</strong> 两根为异号实数。也可直接看 <code>T_j^2-4D_j\gt T_j^2</code>，所以一个根为正、一个为负。平衡点是鞍点。</p>
<p>• <strong><code>D_j\gt 0</code>、<code>T_j\lt 0</code>：</strong> 若特征值为实数，则同号且和为负，因此都为负；若为共轭复数，则共同实部为 <code>T_j/2\lt 0</code>。平衡点局部渐近稳定，是 sink。</p>
<p>• <strong><code>D_j\gt 0</code>、<code>T_j\gt 0</code>：</strong> 同理，两特征值的实部都为正。平衡点是 source。</p>
<h6>节点还是焦点？</h6>
<p>先确认 <code>D_j\gt 0</code> 且 <code>T_j\ne0</code>，再定义线性化判别量</p>
<p><img src="equations/math-9f2c12eba1ba.svg" alt="Q_j=T_j^2-4D_j." /></p>
<p>这里 <code>Q_j</code> 与 P5 的三次多项式判别式 <code>\Delta_P</code> 是不同对象。</p>
<table><tbody><tr><td><code>Q_j</code></td><td>特征值</td><td>局部类型</td></tr><tr><td><code>Q_j\gt 0</code></td><td>两个不同的同号实特征值</td><td>Node（结点）</td></tr><tr><td><code>Q_j\lt 0</code></td><td>一对实部非零的共轭复特征值</td><td>Focus（焦点）</td></tr><tr><td><code>Q_j=0</code></td><td>重复的实特征值 <code>T_j/2\ne0</code></td><td>重复特征值结点</td></tr></tbody></table>
<p>在本模型，<code>J_{12}=-ds/(eX_j)\ne0</code>。因此 <code>Q_j=0</code> 时 <code>J_j</code> 不可能是纯数量矩阵 <code>(T_j/2)I</code>，只有一个独立特征方向；线性系统包含形如 <code>t e^{(T_j/2)t}</code> 的项，但指数的符号仍决定衰减或增长。</p>
<p><strong>重复特征值不等于非双曲。</strong> 只要其共同实部不为零，线性化仍然可以判断稳定性；真正需要转到 P8 的，是零实部方向。</p>
<h6>线性化究竟保证了什么？</h6>
<p>令 <code>\xi=(u,v)^{\mathsf T}</code>。原系统在平衡点附近有</p>
<p><img src="equations/math-eef99437deba.svg" alt="\dot\xi=J_j\xi+R(\xi),\qquad R(\xi)=O(\lVert\xi\rVert^2)." /></p>
<p>当所有特征值实部为负时，足够小的非线性项不改变局部渐近稳定性；存在正实部特征值时，平衡点不稳定。对于本页的双曲情况，线性化由此给出 sink、source、saddle 的分类。</p>
<p>这不把“局部”变成“全局”。例如鞍点有趋向它的稳定方向，但任意小邻域也包含离开它的轨迹，因此它仍然不稳定。</p>
</details></td></tr>
</tbody>
</table>

### 7.4 · 用一个原参数算例核对分类

<table>
<thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：我们的对应数学计算</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 判据</strong><p><a href="https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/resources/lec8_6243_2003/">Megretski (2003), MIT 6.243J Lecture 8: Local Behavior at Equilibria</a></p><p>论文式数值验证应该把符号推理落到同一组可复算参数：先求所有可行根，再逐个列出 Jacobian 的 T、D 与特征值判别量。</p></td><td><strong>1. 我们的代入 / 证明</strong><p>选 m=73/6，直接得到三个可行共存根，并逐个代入 T_j、D_j；中间是鞍点、低密度为排斥型、高密度为吸引型。</p></td></tr>
<tr><td><strong>2. 文献步骤 / 判据</strong><p>这样的算例用于核查解析判据，而不是用有限数值轨迹冒充对所有参数成立的证明。</p></td><td><strong>2. 我们的代入 / 证明</strong><p>本页保留三根坐标、迹、行列式、特征值及作图源文件，显示外侧 D&gt;0 本身不能保证 Sink。</p><details><summary><strong>具体数学说明：7.4 本模型完整推导</strong></summary>
<p>采用 P6 的同一参数族，在两个折点之间取 <code>m=73/6</code>：</p>
<p><img src="equations/math-682c4eca17af.svg" alt="(r,k,\alpha,\beta,e,d) =\left(\frac{17}{3},\frac{17}{3},1,\frac83,1,1\right), \qquad m=\frac{73}{6}." /></p>
<p>于是</p>
<p><img src="equations/math-d3c7bbd8af37.svg" alt="s=\frac{16}{73},\qquad P(X)=X^3-\frac{14}{3}X^2+\frac{13}{2}X-\frac83," /></p>
<p><img src="equations/math-a220df09de00.svg" alt="Y=\frac{73}{6}X-\frac83, \qquad f'(X)=\frac{14}{3}-2X." /></p>
<p>先求多项式的三个实根，再代入 <code>Y</code>、<code>T</code>、<code>D</code>，最后计算特征值。以下数值为四舍五入结果；程序用未舍入的根进行计算。</p>
<table><tbody><tr><td>平衡点</td><td><code>X_j</code></td><td><code>Y_j</code></td><td><code>P'(X_j)</code></td></tr><tr><td><code>E^{(1)}</code></td><td>0.745653</td><td>6.405440</td><td>1.208569</td></tr><tr><td><code>E^{(2)}</code></td><td>1.443494</td><td>14.895848</td><td>−0.721586</td></tr><tr><td><code>E^{(3)}</code></td><td>2.477520</td><td>27.476490</td><td>1.790795</td></tr></tbody></table>
<p>这里用 <code>E^{(j)}</code> 按共存根的大小编号，与 P3 的边界平衡点名称区分。</p>
<table><tbody><tr><td>平衡点</td><td><code>T_j</code></td><td><code>D_j</code></td><td>分类</td></tr><tr><td><code>E^{(1)}</code></td><td>1.661658</td><td>0.853321</td><td>排斥焦点</td></tr><tr><td><code>E^{(2)}</code></td><td>1.720794</td><td>−0.612022</td><td>鞍点</td></tr><tr><td><code>E^{(3)}</code></td><td>−1.625983</td><td>1.632369</td><td>吸引焦点</td></tr></tbody></table>
<p>三个点的特征值分别为</p>
<p><img src="equations/math-8b7ea7a9911e.svg" alt="\begin{aligned} E^{(1)}:&amp;\quad 0.830829\pm0.403787\,i,\\ E^{(2)}:&amp;\quad 2.023283,\;-0.302489,\\ E^{(3)}:&amp;\quad -0.812991\pm0.985603\,i. \end{aligned}" /></p>
<p>这个例子清楚地说明：最低和最高两个根的斜率都为正，但低密度点排斥、高密度点吸引；两者由迹的符号区分。这里也没有两个稳定平衡点，所以“存在三个平衡点”本身并不保证双稳态。</p>
<p><strong>复现图与数值。</strong> 本页提供两个同名复现脚本：<a href="figures/root-slopes.py">root-slopes.py</a>、<a href="figures/root-slopes-zh.py">root-slopes-zh.py</a>。任选一个即可独立运行。安装 Python 包 <code>numpy</code>、<code>matplotlib</code>，并安装中文字体（例如 Noto Sans CJK），运行：</p>
<pre><code>
python root-slopes.py
</code></pre>
<p>程序会输出上表的未舍入计算结果，并生成 <code>root-slopes.svg</code>、<code>root-slopes-zh.svg</code>。运行中文同名脚本也会生成同样的两幅图。图中曲线由上述多项式直接计算，短斜线由真实导数给出；程序同时核对直接矩阵行列式与根斜率公式一致。</p>
</details></td></tr>
</tbody>
</table>

### 7.5 · 明确判别范围

<table>
<thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：我们的对应数学计算</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 判据</strong><p><a href="https://radon.mat.univie.ac.at/~gerald/ftp/book-ode/">Teschl (2012), Ordinary Differential Equations and Dynamical Systems</a></p><p>双曲稳定性判据只描述临界平衡点附近：零实部谱时需要更高阶分析，而全局收敛又需要单独的全局论证。</p></td><td><strong>1. 我们的代入 / 证明</strong><p>对本模型利用 f'(X) 和平衡条件给出 T 的充分负性范围；对 D&gt;0 的根再判定 Sink/Source。</p></td></tr>
<tr><td><strong>2. 文献步骤 / 判据</strong><p>分析工作按适用范围分层：根数 → 局部稳定 → 非双曲临界 → 全局吸引；不能跨越未证明的层次。</p></td><td><strong>2. 我们的代入 / 证明</strong><p>P7 已证明中间 Saddle；P8 处理 D=0 与 T=0,D&gt;0；P12 才在额外条件下证明唯一共存点的全局收敛。</p><details><summary><strong>具体数学说明：7.5 本模型完整推导</strong></summary>
<h6>正行列式时，什么时候不用再算就知道迹为负？</h6>
<p>先限定 <code>D_j\gt 0</code>。迹为</p>
<p><img src="equations/math-2398b19d605c.svg" alt="T_j=X_jf'(X_j)-d\frac{X_j-s}{X_j}." /></p>
<p>第二项严格为负。猎物人均增长率 <code>f</code> 的峰值位置为</p>
<p><img src="equations/math-5dc680d328e1.svg" alt="x_p=\frac{k-1/\alpha}{2}." /></p>
<p>若 <code>X_j\ge x_p</code>，则 <code>f'(X_j)\le0</code>，所以 <code>T_j\lt 0</code>，该点必为双曲 sink。若 <code>s\lt X_j\lt x_p</code>，则正的猎物反馈与负的捕食者对角项竞争：</p>
<p><img src="equations/math-adfd1c5716a7.svg" alt="\begin{aligned} T_j&lt;0 &amp;\iff d&gt;\frac{X_j^2f'(X_j)}{X_j-s},\\ T_j&gt;0 &amp;\iff d&lt;\frac{X_j^2f'(X_j)}{X_j-s}. \end{aligned}" /></p>
<p>等号对应零迹。这是<strong>固定参数、指定平衡点的逐点判断</strong>。改变死亡率 <code>d</code> 时，<code>X_j</code> 和 <code>s</code> 通常也跟着改变，不能把右端误认为一个与 <code>d</code> 无关的阈值。</p>
<h6>哪些情况交给 P8？</h6>
<p><strong>重根对应零行列式。</strong> 若 <code>P'(z)=0</code>，则</p>
<p><img src="equations/math-3751ebc64b9b.svg" alt="D=0,\qquad \lambda_1=0,\quad\lambda_2=T." /></p>
<p>零特征值方向的一阶项没有给出吸引或排斥。若 <code>T\gt 0</code>，正特征值已经足以证明不稳定，但临界方向的具体行为仍需要非线性项；若 <code>T\le0</code>，也不能仅凭这两个特征值完成稳定性分类。</p>
<p><strong>正行列式和零迹对应纯虚特征值。</strong> 若 <code>D\gt 0,T=0</code>，则</p>
<p><img src="equations/math-c6b3c7c5aa6f.svg" alt="\lambda_{1,2}=\pm i\sqrt D." /></p>
<p>线性系统表现为临界振荡，原非线性系统却可能吸引或排斥附近轨迹。P8 会分析振幅方程的首个非零非线性系数。单独出现纯虚特征值，也不等于已经证明 Hopf 分岔；参数穿越条件属于后续分岔分析。</p>
<h6>QA 中值得说清楚的四句话</h6>
<p>• <strong>平衡点的存在与稳定性是两个问题。</strong> P5 求根，P7 检查根附近的扰动。</p>
<p>• <strong>三次多项式的正斜率只保证正行列式。</strong> 它不能代替迹的判断。</p>
<p>• <strong>Sink 是局部吸引，Permanence 是长期远离灭绝边界。</strong> 持续生存不要求收敛到某一个平衡点。</p>
<p>• <strong>重复的非零实特征值仍可能是双曲点。</strong> 非双曲看的是实部是否为零，不是两个特征值是否相等。</p>
<h5>来源与前后页的连接</h5>
<p>本页对应 <code>MATH3082_Group_Presentation_v4.pdf</code> 的 Slide 07，以及 <a href="../references/report-v9/Report_Group2_v9.pdf">Report_Group2_v9.pdf</a> 的 <strong>Theorem 3.3(i)</strong>、式 <strong>(3.13)</strong>（迹、行列式与特征值）、<strong>(3.26)</strong>（共存 Jacobian）和 <strong>(3.27)</strong>（原参数中的迹）。这里的编号按 v9 核对；旧报告版本的编号可能不同。图采用报告 §4.2.1 的参数族，并在本页附上独立复现代码。</p>
<p><a href="../Detailed%20Explanation%20for%20Slide%2006/README.md">P6：平衡点怎样通过折叠产生或消失</a> · <a href="../Detailed%20Explanation%20for%20Slide%2008/README.md">P8：零实部方向需要怎样的非线性分析</a> · <a href="../README.md">返回目录</a></p>
<p><strong>公式源码：</strong> <a href="equations/source.json">完整 LaTeX</a> · <a href="../scripts/render_equations.mjs">SVG 生成脚本</a>。展开笔记中的大公式使用矢量图显示。</p>
<p><strong>报告源码：</strong> <a href="../references/report-v9/Report_Group2_v9.tex">Report_Group2_v9.tex</a> · <a href="../references/README.md">材料来源与复算说明</a></p>
</details></td></tr>
</tbody>
</table>

