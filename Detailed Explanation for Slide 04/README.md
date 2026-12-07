[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 03](../Detailed%20Explanation%20for%20Slide%2003/README.md) · [下一页：Slide 05](../Detailed%20Explanation%20for%20Slide%2005/README.md)

# Slide 04 — 入侵阈值处的跨临界分岔

> 入侵阈值处的跨临界分岔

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

两列均保留可展开的完整数学说明：左列按原文的方程和定理位置逐步计算，右列给出本模型的对应推导。原文省略而在这里补出的代数步骤已在相应位置说明。

### 4.1 · 定位临界参数

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，Lemma 3.2.2(i)–(ii)。</strong> 逐项求出原文的临界矩阵、单零特征值和参数穿越速度。</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原论文与本节的计算对象</h4>
<p><strong>Haque (2011)，Lemma 3.2.2(i)–(ii)，印刷页 3–4</strong>，<a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文</a>。论文固定其余参数，改变捕食强度 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" />。其方程是</p>
<p><img src="equations/math-40b7931ef585.svg" alt="\dot x=rx(1-x/k)-\frac{mxy}{ax+by+c},\qquad
\dot y=\frac{emxy}{ax+by+c}-dy-hy^2." /></p>
<p>以下逐步展开该引理的边界计算；为避免左右列符号混淆，记论文的边界分母 <img src="equations/inline-63067773b0e6.svg" alt="q_0=ak+c" align="middle" />。</p>
<h4>第一步：确认待跟踪的平衡分支始终存在</h4>
<p>把 <img src="equations/inline-80d9d485c912.svg" alt="(x,y)=(k,0)" align="middle" /> 代入：两个右端都为零，而且这个结论与 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 的数值无关。因此</p>
<p><img src="equations/math-9e3067cab542.svg" alt="E_1(m)=(k,0)" /></p>
<p>是一条对所有 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 存在的平衡分支。分岔发生时这条分支不会消失；需要检查其稳定性与另一分支怎样相交。</p>
<h4>第二步：把原论文的 Jacobian 真正代入</h4>
<p>猎物的增长导数在 <img src="equations/inline-8254c329a928.svg" alt="k" align="middle" /> 为 <img src="equations/inline-1e1caaf8cf28.svg" alt="-r" align="middle" />，<img src="equations/inline-f50e205d49ef.svg" alt="\partial_y(mxy/Q)" align="middle" /> 在 <img src="equations/inline-d200f798e496.svg" alt="(k,0)" align="middle" /> 为 <img src="equations/inline-6aae325bae52.svg" alt="mk/q_0" align="middle" />。捕食者方程包含因子 <img src="equations/inline-a1fce4363854.svg" alt="y" align="middle" />，所以左下项为零；右下项为稀少捕食者的净增长率：</p>
<p><img src="equations/math-4e6bbb6809a6.svg" alt="J(E_1;m)=\begin{pmatrix}-r&amp;-mk/q_0\\0&amp;emk/q_0-d\end{pmatrix}." /></p>
<p>故</p>
<p><img src="equations/math-83b146352d2a.svg" alt="\det(\lambda I-J)=(\lambda+r)(\lambda-emk/q_0+d)." /></p>
<h4>第三步：解零特征值条件</h4>
<p>第一特征值 <img src="equations/inline-1e1caaf8cf28.svg" alt="-r" align="middle" /> 始终为负。令第二个为零：</p>
<p><img src="equations/math-d9c07ce59c65.svg" alt="\frac{emk}{q_0}-d=0\iff m=m_0:=\frac{dq_0}{ek}." /></p>
<p>这就是论文的 <img src="equations/inline-c534a2350bc1.svg" alt="m^{[tc]}" align="middle" />。代回矩阵，</p>
<p><img src="equations/math-5a166f0ba39b.svg" alt="J_0=\begin{pmatrix}-r&amp;-d/e\\0&amp;0\end{pmatrix},\qquad
\operatorname{tr}J_0=-r\ne0,\quad\det J_0=0." /></p>
<p>仅有一个零特征值，另一个方向仍指数衰减，因此需要研究的是一个中心方向，而不是两个同时临界的方向。</p>
<h4>第四步：验证参数真正穿过临界状态</h4>
<p>写 <img src="equations/inline-48b2bed882b9.svg" alt="\mu=m-m_0" align="middle" />，则</p>
<p><img src="equations/math-9ccd33617faf.svg" alt="\lambda_{\rm inv}(m)=\frac{ek}{q_0}\mu,\qquad
\frac{d\lambda_{\rm inv}}{dm}=\frac{ek}{q_0}&gt;0." /></p>
<p>所以 <img src="equations/inline-df3363db68aa.svg" alt="\mu&lt;0" align="middle" /> 时两特征值都负，<img src="equations/inline-342ea2f0e679.svg" alt="\mu&gt;0" align="middle" /> 时异号。这个计算给出边界分支从 sink 到 saddle 的变化。原文随后进一步检查参数导数和二阶方向导数，才把变化认定为跨临界分岔；完整检查见 4.4 左列。</p>

</details>
</td>
<td width="50%" valign="top">
<p>对 E₁=(k,0)，λ₁=−r(1+αk)&lt;0，λ₂=emk/β−d。令 λ₂=0 得 m_c=dβ/(ek)=2，且 λ₂'(m_c)=ek/β&gt;0。 我们把这一结论交给后续 4.2、4.3 的隐函数求导与迹–行列式检验，而不是只凭 λ₂=0 宣称分岔类型。</p>
<details><summary><strong>具体数学说明：4.1 本模型完整推导</strong></summary>
<p>考虑原始模型</p>
<p><img src="equations/math-902ebebfc2ad.svg" alt="\dot x=xf(x)-\frac{mxy}{\beta+y}, \qquad \dot y=y\left(\frac{emx}{\beta+y}-d\right), \qquad f(x)=r(1-x/k)(1+\alpha x)."></p>
<p>取 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 为 Bifurcation Parameter（分岔参数）时，<img src="equations/inline-5820d77a0bb1.svg" alt="r,k,\alpha,\beta,e,d" align="middle" /> 固定。<img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 改变捕食通量 <img src="equations/inline-70ae43217db2.svg" alt="P_{\mathrm{pred}}=mxy/(\beta+y)" align="middle" />；固定 <img src="equations/inline-e897f540c699.svg" alt="x,y\gt 0" align="middle" />，</p>
<p><img src="equations/math-1aa1d18d946a.svg" alt="\frac{\partial P_{\mathrm{pred}}}{\partial m}=\frac{xy}{\beta+y}&gt;0."></p>
<p>原始 Jacobian 为</p>
<p><img src="equations/math-9ce18d60565b.svg" alt="Mathematical formula" /></p>
<p>代入 <img src="equations/inline-b26291347a4f.svg" alt="E_1=(k,0)" align="middle" />，并利用 <img src="equations/inline-d0b78ba8a207.svg" alt="f(k)=0" align="middle" />、<img src="equations/inline-f87de6be9b24.svg" alt="f&#x27;(k)=-r(1+\alpha k)/k" align="middle" />：</p>
<p><img src="equations/math-7a828ba78fbb.svg" alt="J(E_1)=\begin{pmatrix} -r(1+\alpha k)&amp;-mk/\beta\\ 0&amp;emk/\beta-d \end{pmatrix}."></p>
<p>该矩阵是上三角矩阵，其特征值为对角线元素：</p>
<p><img src="equations/math-5609cef339e3.svg" alt="\lambda_1=-r(1+\alpha k)&lt;0, \qquad \lambda_2=\frac{ek}{\beta}(m-m_c)."></p>
<p>临界点 <img src="equations/inline-8489e6713560.svg" alt="\lambda_2(m_c)=0" align="middle" />，且</p>
<p><img src="equations/math-20af43676464.svg" alt="\boxed{\frac{d\lambda_2}{dm}\bigg|_{m=m_c}=\frac{ek}{\beta}&gt;0.}"></p>
<p>所以特征值以非零斜率穿过零点（Transversality）。但单凭零特征值及横截性仍不足以判定跨临界分岔，还需结合另一条分支及非线性项。</p>
</details>
</td>
</tr></tbody>
</table>

### 4.2 · 求相交的第二条分支

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，式 (2.1) 与 Lemma 3.2.2(ii)。</strong> 从原文平衡方程补算相交分支，明确求出两坐标的导数和可行侧。</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原文给出的方程，如何产生第二条分支？</h4>
<p><strong>Haque (2011)，式 (2.1)、§3.1.1、Lemma 3.2.2(ii)。</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文</a>。论文以 Sotomayor 条件认定跨临界分岔。为与右列的分支斜率逐步对应，这里从同一原文方程补全隐式求导。</p>
<p>设非零捕食者平衡分支为 <img src="equations/inline-f2b2191ce3f9.svg" alt="(X(m),Y(m))" align="middle" />。将两个平衡方程分别除以 <img src="equations/inline-4b68ab3847fe.svg" alt="X" align="middle" />、<img src="equations/inline-18f5384d58bc.svg" alt="Y" align="middle" />：</p>
<p><img src="equations/math-fae0697aa1f1.svg" alt="H_1=r(1-X/k)-\frac{mY}{aX+bY+c}=0," /></p>
<p><img src="equations/math-2f6eca2354c2.svg" alt="H_2=\frac{emX}{aX+bY+c}-d-hY=0." /></p>
<p>这两式在 <img src="equations/inline-89233535dc2a.svg" alt="(X,Y,m)=(k,0,m_0)" align="middle" /> 仍光滑；将它们延拓到 <img src="equations/inline-3d523b0d5155.svg" alt="Y=0" align="middle" /> 只用于研究相交分支。</p>
<h4>第一步：在交点计算隐式方程的全部一阶导数</h4>
<p>令 <img src="equations/inline-1a5a9dbc9140.svg" alt="q_0=ak+c,m_0=dq_0/(ek)" align="middle" />。在交点：</p>
<p><img src="equations/math-adc882db9a50.svg" alt="\begin{array}{lll}
H_{1X}=-r/k,&amp;H_{1Y}=-m_0/q_0,&amp;H_{1m}=0,\\
H_{2X}=d c/(kq_0),&amp;H_{2Y}=-db/q_0-h,&amp;H_{2m}=ek/q_0.
\end{array}" /></p>
<p>例如 <img src="equations/inline-efe0feaa5b9a.svg" alt="H_{2X}=em_0(Q-aX)/Q^2=em_0c/q_0^2=d c/(kq_0)" align="middle" />。这里没有把平衡坐标错误地当作常数：这些先是偏导，下一步才应用链式法则。</p>
<h4>第二步：检查隐函数定理的可逆性条件</h4>
<p>定义</p>
<p><img src="equations/math-af3c0c146e1d.svg" alt="B=\frac{ek}{q_0}&gt;0,\qquad C=h+\frac{db}{q_0}+\frac{d^2c}{er kq_0}&gt;0." /></p>
<p>上面 <img src="equations/inline-565a97af54e3.svg" alt="2\times2" align="middle" /> 的偏导矩阵行列式为</p>
<p><img src="equations/math-64046f1abf41.svg" alt="\det\frac{\partial(H_1,H_2)}{\partial(X,Y)}
=\frac r k\left(h+\frac{db}{q_0}\right)+\frac{m_0dc}{kq_0^2}
=\frac r k C&gt;0." /></p>
<p>因此存在唯一光滑的非零捕食者代数分支经过该交点。</p>
<h4>第三步：求出两个坐标的真实分支斜率</h4>
<p>对 <img src="equations/inline-aca260225c34.svg" alt="H_i(X(m),Y(m),m)=0" align="middle" /> 求导，在 <img src="equations/inline-335b5e6f91a8.svg" alt="m_0" align="middle" /> 得</p>
<p><img src="equations/math-d10b58e76d85.svg" alt="-\frac r kX&#x27;-\frac{m_0}{q_0}Y&#x27;=0,
\qquad \frac{dc}{kq_0}X&#x27;-\left(\frac{db}{q_0}+h\right)Y&#x27;+B=0." /></p>
<p>第一式先给出</p>
<p><img src="equations/math-aec85cfec5a4.svg" alt="X&#x27;=-\frac{m_0k}{rq_0}Y&#x27;=-\frac d{er}Y&#x27;." /></p>
<p>代入第二式：<img src="equations/inline-2eeca5995700.svg" alt="-CY&#x27;+B=0" align="middle" />。于是</p>
<p><img src="equations/math-5d52b5c6de6e.svg" alt="Y&#x27;(m_0)=\frac BC&gt;0,\qquad X&#x27;(m_0)=-\frac d{er}\frac BC&lt;0." /></p>
<h4>第四步：由斜率确定可行侧</h4>
<p><img src="equations/math-57f50332f578.svg" alt="Y(m)=\frac BC(m-m_0)+O((m-m_0)^2)," /></p>
<p><img src="equations/math-a40e72f83f81.svg" alt="X(m)=k-\frac d{er}\frac BC(m-m_0)+O((m-m_0)^2)." /></p>
<p>所以接近阈值时，<img src="equations/inline-fd974e664268.svg" alt="m&gt;m_0" align="middle" /> 一侧满足 <img src="equations/inline-1d3d20f849d2.svg" alt="Y&gt;0,X&lt;k" align="middle" />；<img src="equations/inline-756e620bc94a.svg" alt="m&lt;m_0" align="middle" /> 的延拓具有 <img src="equations/inline-57826b549c32.svg" alt="Y&lt;0" align="middle" />。平衡曲线在数学上可以延拓到负密度，但生态上只保留非负部分。右列按我们自己的分母与增长函数做同样的链式法则计算。</p>

</details>
</td>
<td width="50%" valign="top">
<p>消去 Y 得 P(X;m)=mX−dβ/e−Xf(X)=0。在 (X,m)=(k,m_c)，P=0，P_X=m_c+r(1+αk)&gt;0。 X'(m_c)=−k/[m_c+r(1+αk)]&lt;0；由 Y=emX/d−β 得 Y'(m_c)=ekr(1+αk)/{d[m_c+r(1+αk)]}&gt;0。故 m&gt;m_c 一侧 Y&gt;0。</p>
<details><summary><strong>具体数学说明：4.2 本模型完整推导</strong></summary>
<p>使用 <code>(X,Y)</code> 表示平衡点，以区别时间轨迹 <code>(x(t),y(t))</code>。由 <img src="equations/inline-9ffdceff0469.svg" alt="\dot y=0" align="middle" /> 且考虑 <img src="equations/inline-ea60849b85dd.svg" alt="Y\ne0" align="middle" /> 的代数分支，</p>
<p><img src="equations/math-1925c8248c2e.svg" alt="\frac{emX}{\beta+Y}=d \quad\Longrightarrow\quad Y=\frac{emX}{d}-\beta."></p>
<p>由此 <img src="equations/inline-50f047e8152f.svg" alt="\beta+Y=emX/d" align="middle" />，故捕食损失项简化为</p>
<p><img src="equations/math-2c9d34186c98.svg" alt="\frac{mXY}{\beta+Y}=\frac{dY}{e}."></p>
<p>代回 <img src="equations/inline-76a1a8765f27.svg" alt="\dot x=0" align="middle" />：</p>
<p><img src="equations/math-d14676ab1917.svg" alt="Xf(X)-\frac{dY}{e}=0 \quad\Longleftrightarrow\quad P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0."></p>
<p>将 <img src="equations/inline-d1c64b27ac19.svg" alt="f(X)" align="middle" /> 展开后，<img src="equations/inline-5c62e091b8c0.svg" alt="P" align="middle" /> 是三次多项式：</p>
<p><img src="equations/math-d21802b6de80.svg" alt="P(X;m)=\frac{r\alpha}{k}X^3 -r\left(\alpha-\frac1k\right)X^2 +(m-r)X-\frac{d\beta}{e}."></p>
<p>这是 Slide 05 的三次平衡方程的来源；此处只研究接近 <code>(k,0)</code> 的局部分支。</p>
<p>在交点，<img src="equations/inline-131e4ec571e1.svg" alt="P(k;m_c)=0" align="middle" />，而</p>
<p><img src="equations/math-cfec16af325c.svg" alt="P_X=m-f(X)-Xf'(X),"></p>
<p><img src="equations/math-6e86975ae190.svg" alt="\boxed{P_X(k;m_c)=m_c+r(1+\alpha k)&gt;0.}"></p>
<p>因此 Implicit Function Theorem（隐函数定理）保证存在唯一局部光滑分支 <img src="equations/inline-568d3f706f7f.svg" alt="X=X(m)" align="middle" />。对 <img src="equations/inline-6de4e2017558.svg" alt="P(X(m);m)=0" align="middle" /> 应用链式法则：</p>
<p><img src="equations/math-98a31b78b581.svg" alt="P_X X'(m)+P_m=0,\qquad P_m=X,"></p>
<p><img src="equations/math-4a56616b1455.svg" alt="\boxed{X'(m_c)=-\frac{k}{m_c+r(1+\alpha k)}&lt;0.}"></p>
<p>再对 <img src="equations/inline-0d7cdc03800e.svg" alt="Y(m)=emX(m)/d-\beta" align="middle" /> 求导：</p>
<p><img src="equations/math-22a49f7ea4e2.svg" alt="Mathematical formula" /></p>
<p><img src="equations/math-3097681837f9.svg" alt="Mathematical formula" /></p>
<p>Taylor 展开给出 <img src="equations/inline-1de0404038dd.svg" alt="Y(m)=Y&#x27;(m_c)(m-m_c)+O((m-m_c)^2)" align="middle" />。因此，在足够接近 <img src="equations/inline-8eb29501a011.svg" alt="m_c" align="middle" /> 时，另一分支于 <img src="equations/inline-aa72765eca1c.svg" alt="m\lt m_c" align="middle" /> 一侧具有 <img src="equations/inline-8d2629477a3b.svg" alt="Y\lt 0" align="middle" />、于 <img src="equations/inline-560926235dfa.svg" alt="m\gt m_c" align="middle" /> 一侧具有 <img src="equations/inline-101e2f8f84da.svg" alt="Y\gt 0" align="middle" />。</p>
<p>负密度一侧是平衡方程在数学空间中的局部延拓，不代表实际负种群。由于交点处 <img src="equations/inline-be254928b2fd.svg" alt="\beta+Y=\beta\gt 0" align="middle" />，其足够小的邻域中不会遇到分母奇异性。</p>
</details>
</td>
</tr></tbody>
</table>

### 4.3 · 核对稳定性交换

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，Lemma 3.2.2。</strong> 利用原文矩阵和中心系数，逐支算出相反的临界特征值符号。</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原文中的稳定性交换怎样算出来？</h4>
<p><strong>Haque (2011)，Lemma 3.2.2 与 §3.2.3 的 Jacobian 分析</strong>，<a href="https://doi.org/10.1016/j.mbs.2011.07.003">论文</a>。以下用其实际方程补全相交两支的特征值计算。沿用 <img src="equations/inline-97dbd4f266f6.svg" alt="q_0,B,C,m_0" align="middle" /> 的定义。</p>
<h4>第一步：边界分支的特征值已经是精确表达式</h4>
<p><img src="equations/math-dbc200446ddf.svg" alt="E_1(m)=(k,0),\qquad \lambda_{s}=-r,
\quad\lambda_{c}=B\mu,\quad\mu=m-m_0." /></p>
<p>因此其稳定性随 <img src="equations/inline-492247e1bab1.svg" alt="\mu" align="middle" /> 从负到正由 sink 变为 saddle。</p>
<h4>第二步：先写出共存点处的原论文矩阵</h4>
<p>在共存点令 <img src="equations/inline-009991db8c0d.svg" alt="Q_*=aX+bY+c" align="middle" />。平衡关系为</p>
<p><img src="equations/math-41719ccb05f6.svg" alt="r(1-X/k)=\frac{mY}{Q_*},\qquad \frac{emX}{Q_*}=d+hY." /></p>
<p>把这两式用于一般 Jacobian，分别消去增长项和净增长项：</p>
<p><img src="equations/math-474b8e0fdad5.svg" alt="J_*=\begin{pmatrix}
-rX/k+amXY/Q_*^2&amp;-mX(aX+c)/Q_*^2\\
emY(bY+c)/Q_*^2&amp;-bemXY/Q_*^2-hY
\end{pmatrix}." /></p>
<p>迹因此为</p>
<p><img src="equations/math-07828837b900.svg" alt="T_*=-\frac{rX}{k}+\frac{mXY(a-eb)}{Q_*^2}-hY." /></p>
<p>由于 <img src="equations/inline-014e52b24688.svg" alt="X\to k,Y\to0" align="middle" />，<img src="equations/inline-c3ceb58238f1.svg" alt="T_*\to-r&lt;0" align="middle" />，故阈值附近横向衰减方向不会突然变成排斥方向。</p>
<h4>第三步：算出临界方向的一阶变化</h4>
<p>4.4 的非线性计算给出原始时间中的中心方程</p>
<p><img src="equations/math-0d240416f73b.svg" alt="\dot v=v(B\mu-Cv)+O(\mu^2v+|\mu|v^2+|v|^3)." /></p>
<p>非零分支为 <img src="equations/inline-0a6ebb0ef516.svg" alt="v_*(\mu)=B\mu/C+O(\mu^2)" align="middle" />。沿它求导：</p>
<p><img src="equations/math-074f4b0f1718.svg" alt="\partial_v\dot v\big|_{v_*}
=B\mu-2C\left(\frac BC\mu\right)+O(\mu^2)
=-B\mu+O(\mu^2)." /></p>
<p>另一特征值为 <img src="equations/inline-496e74de615e.svg" alt="-r+O(\mu)" align="middle" />。所以对足够小的非零 <img src="equations/inline-492247e1bab1.svg" alt="\mu" align="middle" />，</p>
<p><img src="equations/math-bf0c4f03785c.svg" alt="T_*=-r+O(\mu)&lt;0,\qquad D_*=rB\mu+O(\mu^2)." /></p>
<h4>第四步：两支并排核对</h4>
<table>
<thead>
<tr>
<th>参数侧</th>
<th>边界分支</th>
<th>非零捕食者代数分支</th>
</tr>
</thead>
<tbody>
<tr>
<td><img src="equations/inline-df3363db68aa.svg" alt="\mu&lt;0" align="middle" /></td>
<td><img src="equations/inline-a468b7912e80.svg" alt="-r,B\mu&lt;0" align="middle" />：sink</td>
<td>一个负、一个正：saddle；<img src="equations/inline-57826b549c32.svg" alt="Y&lt;0" align="middle" /></td>
</tr>
<tr>
<td><img src="equations/inline-342ea2f0e679.svg" alt="\mu&gt;0" align="middle" /></td>
<td>一个负、一个正：saddle</td>
<td>两个负：sink；<img src="equations/inline-4f47dc42aadc.svg" alt="Y&gt;0" align="middle" /></td>
</tr>
</tbody>
</table>
<p>这就是稳定性交换：在交点两支共有一个零特征值；穿过交点后，临界方向的符号分别近似为 <img src="equations/inline-537ea07bece4.svg" alt="B\mu" align="middle" /> 与 <img src="equations/inline-6c9dbf9c8a31.svg" alt="-B\mu" align="middle" />。右列用 <img src="equations/inline-f894108826c6.svg" alt="T,D" align="middle" /> 的精确恒等式完成我们模型中的对应判断。</p>

</details>
</td>
<td width="50%" valign="top">
<p>猎物独存分支上 λ₂=(ek/β)(m−m_c)，所以 E₁ 从 Sink 变 Saddle。 另一分支上 T=Xf'(X)−dY/(β+Y)，D=dY P_X/(β+Y)。交点附近 T&lt;0、P_X&gt;0、β+Y&gt;0，所以 Y 的符号控制 D，稳定性恰与 E₁ 相反。</p>
<details><summary><strong>具体数学说明：4.3 本模型完整推导</strong></summary>
<p>在非零捕食者平衡分支 <code>(X,Y)</code> 上，有</p>
<p><img src="equations/math-70ec9444ded0.svg" alt="\frac{emX}{\beta+Y}=d, \qquad f(X)=\frac{mY}{\beta+Y}."></p>
<p>将两式代入一般 Jacobian，可化简为：</p>
<p><img src="equations/math-efed82ecfa60.svg" alt="Mathematical formula" /></p>
<p>其迹为：</p>
<p><img src="equations/math-f85f2d6b71bc.svg" alt="T=\operatorname{tr}J=Xf'(X)-\frac{dY}{\beta+Y}."></p>
<p>当 <img src="equations/inline-55a17cdb1f0d.svg" alt="(X,Y)\to(k,0)" align="middle" />：</p>
<p><img src="equations/math-8e796df70286.svg" alt="T\to kf'(k)=-r(1+\alpha k)&lt;0."></p>
<p>因此在临界点附近，迹仍为负。行列式为：</p>
<p><img src="equations/math-27b46dc0e576.svg" alt="Mathematical formula" /></p>
<p>而由 <img src="equations/inline-a45341ae579e.svg" alt="f(X)=m-d\beta/(eX)" align="middle" />：</p>
<p><img src="equations/math-7e889a7f2f4b.svg" alt="P_X=m-f(X)-Xf'(X) =\frac{d\beta}{eX}-Xf'(X)."></p>
<p>因此：</p>
<p><img src="equations/math-9a08b772a85b.svg" alt="\boxed{D=\frac{dY}{\beta+Y}P_X(X;m).}"></p>
<p>临界点附近 <img src="equations/inline-39a62b85a29f.svg" alt="P_X\gt 0" align="middle" />、<img src="equations/inline-b086cfef9566.svg" alt="\beta+Y\gt 0" align="middle" />，所以 <img src="equations/inline-f485a84f1746.svg" alt="\mathrm{sgn}D=\mathrm{sgn}Y" align="middle" />。对于二维 Jacobian，特征方程为</p>
<p><img src="equations/math-4b9d91a4ff7d.svg" alt="\lambda^2-T\lambda+D=0."></p>
<p>• 若 <img src="equations/inline-a4db25841358.svg" alt="D\lt 0" align="middle" />，两个实特征值异号，平衡点为 Saddle。</p>
<p>• 若 <img src="equations/inline-8d52543eed30.svg" alt="T\lt 0,D\gt 0" align="middle" />，两个特征值实部均为负，平衡点为 Sink。</p>
<p>因此另一分支在临界点左侧为 Saddle，右侧为 Sink。猎物独存分支则因第二个特征值穿过零点而从 Sink 变为 Saddle。</p>
</details>
</td>
</tr></tbody>
</table>

### 4.4 · 用中心流形核查非线性项

<table>
<thead><tr><th width="50%">我们调研的论文与专著 · 原文的具体数学步骤</th><th width="50%">我们的模型 · 对应的具体数学步骤</th></tr></thead>
<tbody><tr>
<td width="50%" valign="top">
<p><strong>Haque (2011)，Lemma 3.2.2(ii)、Appendix A.1。</strong> 写出左右特征向量及三个投影量，把“非零”算成明确系数，并补出中心方程。</p>
<p><a href="https://doi.org/10.1016/j.mbs.2011.07.003">原文与定位</a></p>
<details><summary><strong>具体数学说明：文献中的方程、计算与结论</strong></summary>
<h4>原论文到底核查了哪三个量？</h4>
<p><strong>Haque (2011)，Lemma 3.2.2(ii)，印刷页 4；二阶导数定义见 Appendix A.1。</strong> <a href="https://doi.org/10.1016/j.mbs.2011.07.003">论文</a>。原文调用 Sotomayor 的跨临界判据，检查左零特征向量投影下的参数导数、混合导数、二阶方向导数。以下把原文的“非零”展开成具体系数。</p>
<h4>第一步：解左右零特征向量并规范化</h4>
<p>在 <img src="equations/inline-b37a9869e150.svg" alt="m_0=d(ak+c)/(ek)" align="middle" />，</p>
<p><img src="equations/math-1f8ae4ae95ee.svg" alt="J_0=\begin{pmatrix}-r&amp;-d/e\\0&amp;0\end{pmatrix}." /></p>
<p>解 <img src="equations/inline-40143fe61bec.svg" alt="J_0q=0,J_0^Tp=0" align="middle" />，取</p>
<p><img src="equations/math-ae353d48a0e8.svg" alt="q=\begin{pmatrix}-d/(er)\\1\end{pmatrix},\qquad
p=\begin{pmatrix}0\\1\end{pmatrix},\qquad p^Tq=1." /></p>
<p>即捕食者增加一个单位时，中心切向中的猎物变化为 <img src="equations/inline-5bc608c0b891.svg" alt="-d/(er)" align="middle" /> 个单位。左向量 <img src="equations/inline-148de9c5a7a4.svg" alt="p" align="middle" /> 提取第二个方程的临界分量。</p>
<h4>第二步：计算参数导数，检查它为何为零</h4>
<p>令 <img src="equations/inline-2c64c33826fb.svg" alt="F=(F_1,F_2)^T" align="middle" />。原方程对 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 求偏导：</p>
<p><img src="equations/math-6612fad4331a.svg" alt="F_m(x,y)=\begin{pmatrix}-xy/Q\\exy/Q\end{pmatrix},\qquad Q=ax+by+c." /></p>
<p>在 <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" /> 因 <img src="equations/inline-c49641d768f5.svg" alt="y=0" align="middle" />，得到 <img src="equations/inline-5c3d0c4e7ee5.svg" alt="F_m(E_1)=0" align="middle" />，所以</p>
<p><img src="equations/math-4582823e2819.svg" alt="p^TF_m(E_1,m_0)=0." /></p>
<p>这解释为什么改变参数不产生普通 fold 的常数推动项：原有边界平衡分支一直存在。</p>
<h4>第三步：实际算出混合导数</h4>
<p>对 <img src="equations/inline-8e49021145d6.svg" alt="F_m" align="middle" /> 再对状态求导，在 <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" /> 有</p>
<p><img src="equations/math-f805d5fd5b02.svg" alt="D F_m(E_1)=\begin{pmatrix}0&amp;-k/q_0\\0&amp;ek/q_0\end{pmatrix},\qquad q_0=ak+c." /></p>
<p>因此</p>
<p><img src="equations/math-27bff17ba5e3.svg" alt="p^T D F_m(E_1)q=\frac{ek}{q_0}=:B&gt;0." /></p>
<p>Lemma 3.2.2(ii) 的印刷投影式漏写了因子 <img src="equations/inline-3f79bb7b435b.svg" alt="e" align="middle" />；上面直接对式 (2.1) 求导的结果保留该捕食转化效率。因为 <img src="equations/inline-b7204bbd1f41.svg" alt="e&gt;0" align="middle" />，这个更正不改变原文的非零符号结论。它与 4.1 中 <img src="equations/inline-cc5c31823d0a.svg" alt="d\lambda_{\rm inv}/dm" align="middle" /> 完全一致。</p>
<h4>第四步：把原文的二阶方向导数算成明确负数</h4>
<p>写 <img src="equations/inline-7b7d8f61b5a6.svg" alt="x=k+u,y=v,m=m_0+\mu" align="middle" />，仅作平移。捕食者的人均增长率为</p>
<p><img src="equations/math-a56a2c3b28b7.svg" alt="g(u,v,\mu)=\frac{e(m_0+\mu)(k+u)}{q_0+au+bv}-d-hv." /></p>
<p>在原点的三个一阶偏导为</p>
<p><img src="equations/math-afc777b6ea4a.svg" alt="g_\mu=B,\qquad g_u=\frac{dc}{kq_0},\qquad
g_v=-\frac{db}{q_0}-h." /></p>
<p>因为 <img src="equations/inline-5a27ef2872d0.svg" alt="F_2=vg" align="middle" />，其二阶项为 <img src="equations/inline-26bfc34ab8c0.svg" alt="B\mu v+g_uuv+g_vv^2" align="middle" />。沿 <img src="equations/inline-8e35c2cd3bf6.svg" alt="q" align="middle" /> 方向取 <img src="equations/inline-3689cb6c7e57.svg" alt="(u,v)=t(-d/(er),1)" align="middle" />：</p>
<p><img src="equations/math-d4ea7cab217e.svg" alt="F_2=t^2\left[-\frac{d^2c}{er kq_0}-\frac{db}{q_0}-h\right]+O(t^3)." /></p>
<p>所以</p>
<p><img src="equations/math-1c4e28663eae.svg" alt="p^TD^2F(E_1,m_0)[q,q]=-2C&lt;0,\qquad
C=h+\frac{db}{q_0}+\frac{d^2c}{er kq_0}." /></p>
<p>三个检查量现在完整写成 <img src="equations/inline-09a6e93611e3.svg" alt="0,B,-2C" align="middle" />，且 <img src="equations/inline-ad92a33d7e60.svg" alt="B,C&gt;0" align="middle" />，正是跨临界判据所需的结构。</p>
<h4>第五步：把判据再解释成实际的中心方程</h4>
<p>添上 <img src="equations/inline-fa81d8a618bf.svg" alt="\dot\mu=0" align="middle" />，选择包含所有小 <img src="equations/inline-492247e1bab1.svg" alt="\mu" align="middle" /> 下持续边界平衡点 <img src="equations/inline-37c815850f6c.svg" alt="u=v=0" align="middle" /> 的中心流形。其图函数在 <img src="equations/inline-6b8a9dc1308e.svg" alt="v=0" align="middle" /> 时为零，再利用与零特征方向相切，得到</p>
<p><img src="equations/math-a7b4fe2aa38d.svg" alt="u=-\frac d{er}v+O(v^2+|\mu v|)." /></p>
<p>代回刚才的二阶捕食者展开：</p>
<p><img src="equations/math-f29ffddba6e0.svg" alt="\dot v=B\mu v-Cv^2+O(\mu^2v+|\mu|v^2+|v|^3)." /></p>
<p>无量纲化没有发生，时间仍是原论文的时间。主导方程的两条分支为 <img src="equations/inline-6b8a9dc1308e.svg" alt="v=0" align="middle" /> 与 <img src="equations/inline-e9d11fc58c0d.svg" alt="v=(B/C)\mu" align="middle" />，导数分别是 <img src="equations/inline-537ea07bece4.svg" alt="B\mu" align="middle" /> 与 <img src="equations/inline-6c9dbf9c8a31.svg" alt="-B\mu" align="middle" />。而 <img src="equations/inline-f2c85e60706b.svg" alt="B/C=Y&#x27;(m_0)" align="middle" /> 与 4.2 的独立隐式求导一致。</p>
<p><strong>出处层级。</strong> 原文采用的是上述 Sotomayor 投影检查，并将二阶项写为非零；这里给出的 <img src="equations/inline-d8568ab81c0e.svg" alt="B,C" align="middle" />、中心方程和分支斜率是从原文式 (2.1) 补出的中间计算。右列对我们自己的模型独立做相应计算。</p>

</details>
</td>
<td width="50%" valign="top">
<p>仅平移 u=x−k、v=y、μ=m−m_c（不无量纲化），得到 v̇=bμv−cv²+高阶项，b=ek/β&gt;0，c=(d/β)(1+m_c/[r(1+αk)])&gt;0。 我们的 b/c 与 4.2 独立求得的 Y'(m_c) 相等，从而用两种计算核查相同的跨临界分岔。</p>
<details><summary><strong>具体数学说明：4.4 本模型完整推导</strong></summary>
<p><strong>如何读图。</strong> 横轴 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 是分岔参数，纵轴 <img src="equations/inline-18f5384d58bc.svg" alt="Y" align="middle" /> 为平衡点的捕食者密度，<strong>不是</strong> <img src="equations/inline-81e049099ddd.svg" alt="y(t)" align="middle" />。水平分支 <img src="equations/inline-3d523b0d5155.svg" alt="Y=0" align="middle" /> 对应 <img src="equations/inline-a6ee72f7ee07.svg" alt="E_1" align="middle" />；另一条分支在交点附近的斜率 <img src="equations/inline-301d8552eb9f.svg" alt="Y&#x27;(m_c)\gt 0" align="middle" />。实线为局部 Sink，虚线为 Saddle，阴影表示生态上不可行的 <img src="equations/inline-8d2629477a3b.svg" alt="Y\lt 0" align="middle" />。原图的 <img src="equations/inline-4fcccb2d4b55.svg" alt="m=1.9" align="middle" /> 和 <img src="equations/inline-9187771d089a.svg" alt="m=2.1" align="middle" /> 分别处于临界值两侧；本图的固定参数列在下方，曲线由原始平衡方程实际求根得到。</p>
<p><strong>图 4.1 的精确参数。</strong> 报告固定</p>
<p><img src="equations/math-f89b92eba821.svg" alt="(r,k,\alpha,\beta,e,d) =\left(2,3,\frac23,5,\frac53,2\right)."></p>
<p>因此 <img src="equations/inline-f82c93b0593d.svg" alt="m_c=2" align="middle" />、<img src="equations/inline-333c786ba5dc.svg" alt="a=r(1+\alpha k)=6" align="middle" />，平衡多项式为</p>
<p><img src="equations/math-de5c765319b1.svg" alt="P(X;m)=\frac49X^3-\frac23X^2+(m-2)X-6."></p>
<p>在每个接近 <code>2</code> 的 <img src="equations/inline-62c66a7a5dd7.svg" alt="m" align="middle" /> 处，选取靠近 <img src="equations/inline-23e37c14aebf.svg" alt="X=3" align="middle" /> 的根，再计算 <img src="equations/inline-0c4f642eaa80.svg" alt="Y=5mX/6-5" align="middle" />。数值曲线的斜率与 <img src="equations/inline-576548b03423.svg" alt="X&#x27;(2)=-3/8" align="middle" />、<img src="equations/inline-aa5886d9562a.svg" alt="Y&#x27;(2)=15/8" align="middle" /> 一致。</p>
<p><strong>为什么需要非线性分析。</strong> 在 <img src="equations/inline-03acf2cd830c.svg" alt="m=m_c" align="middle" />，<img src="equations/inline-63ac81dc5337.svg" alt="J(E_1)" align="middle" /> 的两个特征值为 <code>-a</code> 与 <code>0</code>，其中</p>
<p><img src="equations/math-b6ef6648d53d.svg" alt="a=r(1+\alpha k)&gt;0."></p>
<p>零特征值使线性稳定性判定不充分。只作局部坐标平移：</p>
<p><img src="equations/math-5974f8df1208.svg" alt="u=x-k,\qquad v=y,\qquad \mu=m-m_c."></p>
<p>这是局部坐标变换，<strong>不是无量纲化</strong>，不改变时间或状态变量的尺度。</p>
<p>在 <img src="equations/inline-dfbb7bf5e62b.svg" alt="\mu=0" align="middle" /> 的中心方向，Jacobian 的零特征向量满足</p>
<p><img src="equations/math-1fb9e273d6c5.svg" alt="-au-\frac{m_ck}{\beta}v=0, \qquad u=-\frac{m_ck}{a\beta}v."></p>
<p>中心流形在临界点附近的主导关系为上式加高阶项。将其代入捕食者方程的 Taylor 展开：</p>
<p><img src="equations/math-4a24a079c984.svg" alt="\begin{aligned} \dot v &amp;=\frac{ek}{\beta}\mu v +\frac{em_c}{\beta}uv -\frac d\beta v^2 +\text{higher-order terms}\\ &amp;=b\mu v-cv^2+\text{higher-order terms}, \end{aligned}"></p>
<p>其中</p>
<p><img src="equations/math-4397f1136118.svg" alt="\boxed{ b=\frac{ek}{\beta}&gt;0, \qquad c=\frac d\beta\left(1+\frac{m_c}{a}\right)&gt;0. }"></p>
<p>主导方程 <img src="equations/inline-545fc95c9f51.svg" alt="\dot v=v(b\mu-cv)" align="middle" /> 具有两个分支：</p>
<p><img src="equations/math-a6d20b864f73.svg" alt="v_1=0, \qquad v_2=\frac bc\mu."></p>
<p>对右端关于 <img src="equations/inline-4c94485e0c21.svg" alt="v" align="middle" /> 求导，两个分支上的一维稳定性指标分别为 <img src="equations/inline-3e99baad7537.svg" alt="b\mu" align="middle" /> 和 <img src="equations/inline-1ced7f36433d.svg" alt="-b\mu" align="middle" />，因此随 <img src="equations/inline-492247e1bab1.svg" alt="\mu" align="middle" /> 过零而交换符号。横向特征值保持为负，这与二维 Sink/Saddle 结论一致。</p>
<p>进一步，</p>
<p><img src="equations/math-a8c5a3ae8538.svg" alt="Mathematical formula" /></p>
<p>与 4.2 隐式求导得到的真实局部分支斜率一致。</p>
<p>当 <img src="equations/inline-dfbb7bf5e62b.svg" alt="\mu=0" align="middle" /> 且 <img src="equations/inline-6e5493f18b4f.svg" alt="v\gt 0" align="middle" /> 足够小时，主导非线性项为 <img src="equations/inline-e1ced5c98298.svg" alt="-cv^2\lt 0" align="middle" />。因此临界点处 <img src="equations/inline-c89eedf67af3.svg" alt="\lambda_2=0" align="middle" /> <strong>不表示捕食者密度恒定</strong>；这也与 Slide 03 在等号情况下的灭绝结论相容。</p>
<hr>
<p><strong>来源对应：</strong> <a href="../references/report-v9/Report_Group2_v9.pdf">*Report_Group2_v9*</a>，Theorem 3.2(iii) 及其中心流形证明、Section 4.1.1（Figure 1）。图形使用原始模型参数。<a href="figures/transcritical-branches-zh.py">复现图 4.1</a>：运行同名 Python 文件，依赖 NumPy 和 Matplotlib，会在脚本旁生成 SVG。</p>
</details>
</td>
</tr></tbody>
</table>



---

[返回目录](../README.md) · [报告原文与源码](../references/report-v9/README.md) · [公式 LaTeX](equations/source.json) · [两列内容源码](literature.json)
