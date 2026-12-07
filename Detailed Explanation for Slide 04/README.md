[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 03](../Detailed%20Explanation%20for%20Slide%2003/README.md) · [下一页：Slide 05](../Detailed%20Explanation%20for%20Slide%2005/README.md)

# Slide 04 — 入侵阈值处的跨临界分岔

> A transcritical bifurcation at the invasion threshold

固定其他六个原始参数，只改变捕食强度 m，研究猎物独存分支和另一平衡点分支在入侵阈值附近的相交。

## 01 — Mathematical Questions（数学问题）

- 把捕食强度 m 当作参数改变时，入侵阈值在哪里？
- 两条平衡点分支怎样相交，哪一侧具有正捕食者密度？
- 为什么这次相交伴随稳定性交换，构成跨临界分岔？

## 02 — Main Results（核心结果）

![跨临界分岔图：猎物独存和共存分支交换稳定性](figures/transcritical-branches-zh.svg)

*图 4.1：使用报告 v9 第 4.1.1 节的原始参数计算得到。横轴是参数 $`m`$，纵轴是平衡捕食者密度 $`Y`$，不是时间。实线表示局部吸引的 Sink，虚线表示 Saddle；阴影中的 $`Y\lt 0`$ 只是生态上不可行的数学延拓。*

### Invasion Threshold（入侵临界值）

猎物独存平衡点为 $`E_1=(k,0)`$。由捕食者方程，在该点附近的入侵增长率为

![\lambda_{\mathrm{inv}}(m)=\frac{emk}{\beta}-d.](equations/math-2f06b2064c60.svg)

令 $`\lambda_{\mathrm{inv}}(m_c)=0`$，得到

![\boxed{m_c=\frac{d\beta}{ek}=2.}](equations/math-e792e2a943f1.svg)

将其代回原式：

![\lambda_{\mathrm{inv}}(m)=\frac{ek}{\beta}(m-m_c).](equations/math-5b35347d9498.svg)

由于 $`ek/\beta\gt 0`$，$`m\lt m_c`$ 时入侵增长率为负，$`m\gt m_c`$ 时为正。这正是猎物独存平衡点的一个特征值穿越零点并改变稳定性的原因。

### Equilibrium Branches（平衡点分支）

**猎物独存分支：** $`E_1=(k,0)`$，对于所有 $`m\gt 0`$ 均存在，其捕食者坐标恒为 $`Y=0`$。

**另一平衡点分支：** 联立 $`\dot x=\dot y=0`$，由非零捕食者的平衡条件得到

![\frac{emX}{\beta+Y}=d \quad\Longrightarrow\quad Y=\frac{emX}{d}-\beta.](equations/math-1925c8248c2e.svg)

将其代入猎物平衡方程：

![\boxed{ P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0, \qquad Y=\frac{emX}{d}-\beta. }](equations/math-2e5af849ec2e.svg)

由于 $`f(k)=0`$，在 $`m=m_c`$ 处

![P(k;m_c)=m_ck-\frac{d\beta}{e}=0, \qquad Y(m_c)=0.](equations/math-31d2444ae6d6.svg)

因此两条分支相交于 $`(X,Y)=(k,0)`$。进一步由隐式求导得 $`X'(m_c)\lt 0`$、$`Y'(m_c)\gt 0`$，说明另一分支在临界值附近由 $`Y\lt 0`$ 穿过 $`Y=0`$，进入生态可行的正密度区域。

### Exchange of Stability（稳定性交换）

在猎物独存分支上，Jacobian 的特征值为

![\lambda_1=-r(1+\alpha k)<0, \qquad \lambda_2=\frac{ek}{\beta}(m-m_c).](equations/math-b1ca07cfc3c9.svg)

对另一分支，利用平衡条件化简 Jacobian 的迹（Trace）和行列式（Determinant）：

![\boxed{ T=Xf'(X)-\frac{dY}{\beta+Y}, \qquad D=\frac{dY}{\beta+Y}P_X(X;m). }](equations/math-97df748e11ee.svg)

在临界点附近，$`T\lt 0`$、$`P_X\gt 0`$ 且 $`\beta+Y\gt 0`$，因此 $`D`$ 的符号等于 $`Y`$ 的符号。由二维系统的 Trace–Determinant 判别：

| 平衡点分支 | $`m\lt m_c`$ | $`m\gt m_c`$ |
|:---|:---:|:---:|
| Prey-only（猎物独存） | **Sink** | Saddle |
| Other branch（另一分支） | Saddle（$`Y\lt 0`$） | **Sink**（$`Y\gt 0`$） |

**结论：** 两条局部平衡点分支在 $`m=m_c`$ 相交并交换稳定性，形成 **Transcritical Bifurcation（跨临界分岔）**。这里的 Sink/Saddle 分类适用于临界值附近；临界点本身是非双曲平衡点。

## 03 — Literature & Mathematical Analysis（文献与模型逐步对照）

**按每一行从左到右读：**左栏是调研论文或数学专著里具体的分析顺序与判据，右栏紧跟着展示本模型的等式、计算和结论。长证明就在相应的**右栏**展开，不再把引用列表与计算摘要硬拼在一起。

### 4.1 · 定位临界参数

<table>
<thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：我们的对应数学计算</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 判据</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>Kuznetsov（1998）的一参数分岔方法先找到 Jacobian 的单个穿零特征值，并检查横截性 dλ/dm≠0；还要继续检查分支与非线性结构。</p></td><td><strong>1. 我们的代入 / 证明</strong><p>对 E₁=(k,0)，λ₁=−r(1+αk)&lt;0，λ₂=emk/β−d。令 λ₂=0 得 m_c=dβ/(ek)=2，且 λ₂'(m_c)=ek/β&gt;0。</p></td></tr>
<tr><td><strong>2. 文献步骤 / 判据</strong><p>理论上零特征值只是临界候选条件；要称为 Transcritical 还须证明两条平衡分支确实相交并交换稳定性。</p></td><td><strong>2. 我们的代入 / 证明</strong><p>我们把这一结论交给后续 4.2、4.3 的隐函数求导与迹–行列式检验，而不是只凭 λ₂=0 宣称分岔类型。</p><details><summary><strong>具体数学说明：4.1 本模型完整推导</strong></summary>
<p>考虑原始模型</p>
<p><img src="equations/math-902ebebfc2ad.svg" alt="\dot x=xf(x)-\frac{mxy}{\beta+y}, \qquad \dot y=y\left(\frac{emx}{\beta+y}-d\right), \qquad f(x)=r(1-x/k)(1+\alpha x)." /></p>
<p>取 <code>m</code> 为 Bifurcation Parameter（分岔参数）时，<code>r,k,\alpha,\beta,e,d</code> 固定。<code>m</code> 改变捕食通量 <code>P_{\mathrm{pred}}=mxy/(\beta+y)</code>；固定 <code>x,y\gt 0</code>，</p>
<p><img src="equations/math-1aa1d18d946a.svg" alt="\frac{\partial P_{\mathrm{pred}}}{\partial m}=\frac{xy}{\beta+y}&gt;0." /></p>
<p>原始 Jacobian 为</p>
<p>![J(x,y)=\begin{pmatrix} f(x)+xf'(x)-\dfrac{my}{\beta+y}&amp;-\dfrac{m\beta x}{(\beta+y)^2}\\\[7pt\] \dfrac{emy}{\beta+y}&amp;\dfrac{em\beta x}{(\beta+y)^2}-d \end{pmatrix}.](equations/math-9ce18d60565b.svg)</p>
<p>代入 <code>E_1=(k,0)</code>，并利用 <code>f(k)=0</code>、<code>f'(k)=-r(1+\alpha k)/k</code>：</p>
<p><img src="equations/math-7a828ba78fbb.svg" alt="J(E_1)=\begin{pmatrix} -r(1+\alpha k)&amp;-mk/\beta\\ 0&amp;emk/\beta-d \end{pmatrix}." /></p>
<p>该矩阵是上三角矩阵，其特征值为对角线元素：</p>
<p><img src="equations/math-5609cef339e3.svg" alt="\lambda_1=-r(1+\alpha k)&lt;0, \qquad \lambda_2=\frac{ek}{\beta}(m-m_c)." /></p>
<p>临界点 <code>\lambda_2(m_c)=0</code>，且</p>
<p><img src="equations/math-20af43676464.svg" alt="\boxed{\frac{d\lambda_2}{dm}\bigg|_{m=m_c}=\frac{ek}{\beta}&gt;0.}" /></p>
<p>所以特征值以非零斜率穿过零点（Transversality）。但单凭零特征值及横截性仍不足以判定跨临界分岔，还需结合另一条分支及非线性项。</p>
</details></td></tr>
</tbody>
</table>

### 4.2 · 求相交的第二条分支

<table>
<thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：我们的对应数学计算</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 判据</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>Kuznetsov（1998）的局部分支分析先写出平衡条件 H(X,m)=0，然后检查 H_X≠0，以隐函数定理继续一条光滑分支。</p></td><td><strong>1. 我们的代入 / 证明</strong><p>消去 Y 得 P(X;m)=mX−dβ/e−Xf(X)=0。在 (X,m)=(k,m_c)，P=0，P_X=m_c+r(1+αk)&gt;0。</p></td></tr>
<tr><td><strong>2. 文献步骤 / 判据</strong><p>对平衡方程求参数导数，确定另一条分支究竟在哪一侧进入生态可行区域。</p></td><td><strong>2. 我们的代入 / 证明</strong><p>X'(m_c)=−k/[m_c+r(1+αk)]&lt;0；由 Y=emX/d−β 得 Y'(m_c)=ekr(1+αk)/{d[m_c+r(1+αk)]}&gt;0。故 m&gt;m_c 一侧 Y&gt;0。</p><details><summary><strong>具体数学说明：4.2 本模型完整推导</strong></summary>
<p>使用 <code>(X,Y)</code> 表示平衡点，以区别时间轨迹 <code>(x(t),y(t))</code>。由 <code>\dot y=0</code> 且考虑 <code>Y\ne0</code> 的代数分支，</p>
<p><img src="equations/math-1925c8248c2e.svg" alt="\frac{emX}{\beta+Y}=d \quad\Longrightarrow\quad Y=\frac{emX}{d}-\beta." /></p>
<p>由此 <code>\beta+Y=emX/d</code>，故捕食损失项简化为</p>
<p><img src="equations/math-2c9d34186c98.svg" alt="\frac{mXY}{\beta+Y}=\frac{dY}{e}." /></p>
<p>代回 <code>\dot x=0</code>：</p>
<p><img src="equations/math-d14676ab1917.svg" alt="Xf(X)-\frac{dY}{e}=0 \quad\Longleftrightarrow\quad P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0." /></p>
<p>将 <code>f(X)</code> 展开后，<code>P</code> 是三次多项式：</p>
<p><img src="equations/math-d21802b6de80.svg" alt="P(X;m)=\frac{r\alpha}{k}X^3 -r\left(\alpha-\frac1k\right)X^2 +(m-r)X-\frac{d\beta}{e}." /></p>
<p>这是 Slide 05 的三次平衡方程的来源；此处只研究接近 <code>(k,0)</code> 的局部分支。</p>
<p>在交点，<code>P(k;m_c)=0</code>，而</p>
<p><img src="equations/math-cfec16af325c.svg" alt="P_X=m-f(X)-Xf'(X)," /></p>
<p><img src="equations/math-6e86975ae190.svg" alt="\boxed{P_X(k;m_c)=m_c+r(1+\alpha k)&gt;0.}" /></p>
<p>因此 Implicit Function Theorem（隐函数定理）保证存在唯一局部光滑分支 <code>X=X(m)</code>。对 <code>P(X(m);m)=0</code> 应用链式法则：</p>
<p><img src="equations/math-98a31b78b581.svg" alt="P_X X'(m)+P_m=0,\qquad P_m=X," /></p>
<p><img src="equations/math-4a56616b1455.svg" alt="\boxed{X'(m_c)=-\frac{k}{m_c+r(1+\alpha k)}&lt;0.}" /></p>
<p>再对 <code>Y(m)=emX(m)/d-\beta</code> 求导：</p>
<p>![Y'(m)=\frac ed\left\[X(m)+mX'(m)\right\],](equations/math-22a49f7ea4e2.svg)</p>
<p>![\boxed{ Y'(m_c)=\frac{ekr(1+\alpha k)} {d\[m_c+r(1+\alpha k)\]}&gt;0. }](equations/math-3097681837f9.svg)</p>
<p>Taylor 展开给出 <code>Y(m)=Y'(m_c)(m-m_c)+O((m-m_c)^2)</code>。因此，在足够接近 <code>m_c</code> 时，另一分支于 <code>m\lt m_c</code> 一侧具有 <code>Y\lt 0</code>、于 <code>m\gt m_c</code> 一侧具有 <code>Y\gt 0</code>。</p>
<p>负密度一侧是平衡方程在数学空间中的局部延拓，不代表实际负种群。由于交点处 <code>\beta+Y=\beta\gt 0</code>，其足够小的邻域中不会遇到分母奇异性。</p>
</details></td></tr>
</tbody>
</table>

### 4.3 · 核对稳定性交换

<table>
<thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：我们的对应数学计算</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 判据</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>分岔分类还必须逐支计算 Jacobian 的特征值，不能只根据分岔图上两条线相交便猜测稳定性交换。</p></td><td><strong>1. 我们的代入 / 证明</strong><p>猎物独存分支上 λ₂=(ek/β)(m−m_c)，所以 E₁ 从 Sink 变 Saddle。</p></td></tr>
<tr><td><strong>2. 文献步骤 / 判据</strong><p>二维体系可使用 T=tr(J)、D=det(J)：T&lt;0,D&gt;0 为 Sink；D&lt;0 为 Saddle。</p></td><td><strong>2. 我们的代入 / 证明</strong><p>另一分支上 T=Xf'(X)−dY/(β+Y)，D=dY P_X/(β+Y)。交点附近 T&lt;0、P_X&gt;0、β+Y&gt;0，所以 Y 的符号控制 D，稳定性恰与 E₁ 相反。</p><details><summary><strong>具体数学说明：4.3 本模型完整推导</strong></summary>
<p>在非零捕食者平衡分支 <code>(X,Y)</code> 上，有</p>
<p><img src="equations/math-70ec9444ded0.svg" alt="\frac{emX}{\beta+Y}=d, \qquad f(X)=\frac{mY}{\beta+Y}." /></p>
<p>将两式代入一般 Jacobian，可化简为：</p>
<p>![\boxed{ J(E_c)=\begin{pmatrix} Xf'(X)&amp;-\dfrac{d\beta}{e(\beta+Y)}\\\[8pt\] \dfrac{dY}{X}&amp;-\dfrac{dY}{\beta+Y} \end{pmatrix}. }](equations/math-efed82ecfa60.svg)</p>
<p>其迹为：</p>
<p><img src="equations/math-f85f2d6b71bc.svg" alt="T=\operatorname{tr}J=Xf'(X)-\frac{dY}{\beta+Y}." /></p>
<p>当 <code>(X,Y)\to(k,0)</code>：</p>
<p><img src="equations/math-8e796df70286.svg" alt="T\to kf'(k)=-r(1+\alpha k)&lt;0." /></p>
<p>因此在临界点附近，迹仍为负。行列式为：</p>
<p>![\begin{aligned} D&amp;=\det J\\ &amp;=-\frac{dXYf'(X)}{\beta+Y} +\frac{d^2\beta Y}{eX(\beta+Y)}\\ &amp;=\frac{dY}{\beta+Y}\left\[\frac{d\beta}{eX}-Xf'(X)\right\]. \end{aligned}](equations/math-27b46dc0e576.svg)</p>
<p>而由 <code>f(X)=m-d\beta/(eX)</code>：</p>
<p><img src="equations/math-7e889a7f2f4b.svg" alt="P_X=m-f(X)-Xf'(X) =\frac{d\beta}{eX}-Xf'(X)." /></p>
<p>因此：</p>
<p><img src="equations/math-9a08b772a85b.svg" alt="\boxed{D=\frac{dY}{\beta+Y}P_X(X;m).}" /></p>
<p>临界点附近 <code>P_X\gt 0</code>、<code>\beta+Y\gt 0</code>，所以 <code>\mathrm{sgn}D=\mathrm{sgn}Y</code>。对于二维 Jacobian，特征方程为</p>
<p><img src="equations/math-4b9d91a4ff7d.svg" alt="\lambda^2-T\lambda+D=0." /></p>
<p>• 若 <code>D\lt 0</code>，两个实特征值异号，平衡点为 Saddle。</p>
<p>• 若 <code>T\lt 0,D\gt 0</code>，两个特征值实部均为负，平衡点为 Sink。</p>
<p>因此另一分支在临界点左侧为 Saddle，右侧为 Sink。猎物独存分支则因第二个特征值穿过零点而从 Sink 变为 Saddle。</p>
</details></td></tr>
</tbody>
</table>

### 4.4 · 用中心流形核查非线性项

<table>
<thead><tr><th width="50%">左列：文献的数学分析流程</th><th width="50%">右列：我们的对应数学计算</th></tr></thead>
<tbody>
<tr><td><strong>1. 文献步骤 / 判据</strong><p><a href="https://doi.org/10.1007/b98848">Kuznetsov (1998), Elements of Applied Bifurcation Theory, 2nd ed.</a></p><p>Kuznetsov 的零特征值正规形通过平移至临界点、解中心流形不变性方程，再抽取最低阶非零项，辨认局部跨临界结构。</p></td><td><strong>1. 我们的代入 / 证明</strong><p>仅平移 u=x−k、v=y、μ=m−m_c（不无量纲化），得到 v̇=bμv−cv²+高阶项，b=ek/β&gt;0，c=(d/β)(1+m_c/[r(1+αk)])&gt;0。</p></td></tr>
<tr><td><strong>2. 文献步骤 / 判据</strong><p>正规形有两条局部分支 v=0 和 v≈(b/c)μ；它们在 μ=0 相交，穿过时交换临界方向稳定性。</p></td><td><strong>2. 我们的代入 / 证明</strong><p>我们的 b/c 与 4.2 独立求得的 Y'(m_c) 相等，从而用两种计算核查相同的跨临界分岔。</p><details><summary><strong>具体数学说明：4.4 本模型完整推导</strong></summary>
<p><strong>如何读图。</strong> 横轴 <code>m</code> 是分岔参数，纵轴 <code>Y</code> 为平衡点的捕食者密度，<strong>不是</strong> <code>y(t)</code>。水平分支 <code>Y=0</code> 对应 <code>E_1</code>；另一条分支在交点附近的斜率 <code>Y'(m_c)\gt 0</code>。实线为局部 Sink，虚线为 Saddle，阴影表示生态上不可行的 <code>Y\lt 0</code>。原图的 <code>m=1.9</code> 和 <code>m=2.1</code> 分别处于临界值两侧；本图的固定参数列在下方，曲线由原始平衡方程实际求根得到。</p>
<p><strong>图 4.1 的精确参数。</strong> 报告固定</p>
<p><img src="equations/math-f89b92eba821.svg" alt="(r,k,\alpha,\beta,e,d) =\left(2,3,\frac23,5,\frac53,2\right)." /></p>
<p>因此 <code>m_c=2</code>、<code>a=r(1+\alpha k)=6</code>，平衡多项式为</p>
<p><img src="equations/math-de5c765319b1.svg" alt="P(X;m)=\frac49X^3-\frac23X^2+(m-2)X-6." /></p>
<p>在每个接近 <code>2</code> 的 <code>m</code> 处，选取靠近 <code>X=3</code> 的根，再计算 <code>Y=5mX/6-5</code>。数值曲线的斜率与 <code>X'(2)=-3/8</code>、<code>Y'(2)=15/8</code> 一致。</p>
<p><strong>为什么需要非线性分析。</strong> 在 <code>m=m_c</code>，<code>J(E_1)</code> 的两个特征值为 <code>-a</code> 与 <code>0</code>，其中</p>
<p><img src="equations/math-b6ef6648d53d.svg" alt="a=r(1+\alpha k)&gt;0." /></p>
<p>零特征值使线性稳定性判定不充分。只作局部坐标平移：</p>
<p><img src="equations/math-5974f8df1208.svg" alt="u=x-k,\qquad v=y,\qquad \mu=m-m_c." /></p>
<p>这是局部坐标变换，<strong>不是无量纲化</strong>，不改变时间或状态变量的尺度。</p>
<p>在 <code>\mu=0</code> 的中心方向，Jacobian 的零特征向量满足</p>
<p><img src="equations/math-1fb9e273d6c5.svg" alt="-au-\frac{m_ck}{\beta}v=0, \qquad u=-\frac{m_ck}{a\beta}v." /></p>
<p>中心流形在临界点附近的主导关系为上式加高阶项。将其代入捕食者方程的 Taylor 展开：</p>
<p><img src="equations/math-4a24a079c984.svg" alt="\begin{aligned} \dot v &amp;=\frac{ek}{\beta}\mu v +\frac{em_c}{\beta}uv -\frac d\beta v^2 +\text{higher-order terms}\\ &amp;=b\mu v-cv^2+\text{higher-order terms}, \end{aligned}" /></p>
<p>其中</p>
<p><img src="equations/math-4397f1136118.svg" alt="\boxed{ b=\frac{ek}{\beta}&gt;0, \qquad c=\frac d\beta\left(1+\frac{m_c}{a}\right)&gt;0. }" /></p>
<p>主导方程 <code>\dot v=v(b\mu-cv)</code> 具有两个分支：</p>
<p><img src="equations/math-a6d20b864f73.svg" alt="v_1=0, \qquad v_2=\frac bc\mu." /></p>
<p>对右端关于 <code>v</code> 求导，两个分支上的一维稳定性指标分别为 <code>b\mu</code> 和 <code>-b\mu</code>，因此随 <code>\mu</code> 过零而交换符号。横向特征值保持为负，这与二维 Sink/Saddle 结论一致。</p>
<p>进一步，</p>
<p>![\frac bc =\frac{ekr(1+\alpha k)}{d\[m_c+r(1+\alpha k)\]} =Y'(m_c),](equations/math-a8c5a3ae8538.svg)</p>
<p>与 4.2 隐式求导得到的真实局部分支斜率一致。</p>
<p>当 <code>\mu=0</code> 且 <code>v\gt 0</code> 足够小时，主导非线性项为 <code>-cv^2\lt 0</code>。因此临界点处 <code>\lambda_2=0</code> <strong>不表示捕食者密度恒定</strong>；这也与 Slide 03 在等号情况下的灭绝结论相容。</p>
<hr/>
<p><strong>来源对应：</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">*Report_Group2_v9*</a>，Theorem 3.2(iii) 及其中心流形证明、Section 4.1.1（Figure 1）。图形使用原始模型参数。<a href="figures/transcritical-branches-zh.py">复现图 4.1</a>：运行同名 Python 文件，依赖 NumPy 和 Matplotlib，会在脚本旁生成 SVG。</p>
</details></td></tr>
</tbody>
</table>


---

[上一页：Slide 03](../Detailed%20Explanation%20for%20Slide%2003/README.md) · [下一页：Slide 05](../Detailed%20Explanation%20for%20Slide%2005/README.md)

**公式源码：** [完整 LaTeX](equations/source.json) · [SVG 生成脚本](../scripts/render_equations.mjs)。展开笔记中的大公式使用矢量图显示。

**报告源码：** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [材料来源与复算说明](../references/README.md)
