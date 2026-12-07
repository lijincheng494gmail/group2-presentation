[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 03](../Detailed%20Explanation%20for%20Slide%2003/README.md) · [下一页：Slide 05](../Detailed%20Explanation%20for%20Slide%2005/README.md)

# Slide 04 — 入侵阈值处的跨临界分岔

> A transcritical bifurcation at the invasion threshold

本页仅改变捕食强度 $`m`$，其余原模型参数保持固定。在图示参数族中，当 $`m`$ 穿过 $`m_c=2`$ 时，两条平衡点分支在 $`(k,0)`$ 相交，并在临界点附近交换稳定性。

![跨临界分岔图：猎物独存和共存分支交换稳定性](figures/transcritical-branches-zh.svg)

*图 4.1：使用报告 v9 第 4.1.1 节的原始参数计算得到。横轴是参数 $`m`$，纵轴是平衡捕食者密度 $`Y`$，不是时间。实线表示局部吸引的 Sink，虚线表示 Saddle；阴影中的 $`Y\lt 0`$ 只是生态上不可行的数学延拓。*

---

### 01 · Invasion Threshold（入侵临界值）

猎物独存平衡点为 $`E_1=(k,0)`$。由捕食者方程，在该点附近的入侵增长率为

![\lambda_{\mathrm{inv}}(m)=\frac{emk}{\beta}-d.](equations/math-2f06b2064c60.svg)

令 $`\lambda_{\mathrm{inv}}(m_c)=0`$，得到

![\boxed{m_c=\frac{d\beta}{ek}=2.}](equations/math-e792e2a943f1.svg)

将其代回原式：

![\lambda_{\mathrm{inv}}(m)=\frac{ek}{\beta}(m-m_c).](equations/math-5b35347d9498.svg)

由于 $`ek/\beta\gt 0`$，$`m\lt m_c`$ 时入侵增长率为负，$`m\gt m_c`$ 时为正。这正是猎物独存平衡点的一个特征值穿越零点并改变稳定性的原因。

### 02 · Equilibrium Branches（平衡点分支）

**猎物独存分支：** $`E_1=(k,0)`$，对于所有 $`m\gt 0`$ 均存在，其捕食者坐标恒为 $`Y=0`$。

**另一平衡点分支：** 联立 $`\dot x=\dot y=0`$，由非零捕食者的平衡条件得到

![\frac{emX}{\beta+Y}=d \quad\Longrightarrow\quad Y=\frac{emX}{d}-\beta.](equations/math-1925c8248c2e.svg)

将其代入猎物平衡方程：

![\boxed{ P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0, \qquad Y=\frac{emX}{d}-\beta. }](equations/math-2e5af849ec2e.svg)

由于 $`f(k)=0`$，在 $`m=m_c`$ 处

![P(k;m_c)=m_ck-\frac{d\beta}{e}=0, \qquad Y(m_c)=0.](equations/math-31d2444ae6d6.svg)

因此两条分支相交于 $`(X,Y)=(k,0)`$。进一步由隐式求导得 $`X'(m_c)\lt 0`$、$`Y'(m_c)\gt 0`$，说明另一分支在临界值附近由 $`Y\lt 0`$ 穿过 $`Y=0`$，进入生态可行的正密度区域。

### 03 · Exchange of Stability（稳定性交换）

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

**接到 Slide 05：** 这里证明的是入侵阈值附近的局部分支交叉。要数清全部可行共存平衡点，还需要研究整个三次方程。

---

## Detailed Mathematical Explanations（具体数学说明）

<details>
<summary><strong>4.1 入侵临界值、Jacobian 与横截性（Transversality）</strong></summary>

考虑原始模型

![\dot x=xf(x)-\frac{mxy}{\beta+y}, \qquad \dot y=y\left(\frac{emx}{\beta+y}-d\right), \qquad f(x)=r(1-x/k)(1+\alpha x).](equations/math-902ebebfc2ad.svg)

取 $`m`$ 为 Bifurcation Parameter（分岔参数）时，$`r,k,\alpha,\beta,e,d`$ 固定。$`m`$ 改变捕食通量 $`P_{\mathrm{pred}}=mxy/(\beta+y)`$；固定 $`x,y\gt 0`$，

![\frac{\partial P_{\mathrm{pred}}}{\partial m}=\frac{xy}{\beta+y}>0.](equations/math-1aa1d18d946a.svg)

原始 Jacobian 为

![J(x,y)=\begin{pmatrix} f(x)+xf'(x)-\dfrac{my}{\beta+y}&-\dfrac{m\beta x}{(\beta+y)^2}\\\[7pt\] \dfrac{emy}{\beta+y}&\dfrac{em\beta x}{(\beta+y)^2}-d \end{pmatrix}.](equations/math-9ce18d60565b.svg)

代入 $`E_1=(k,0)`$，并利用 $`f(k)=0`$、$`f'(k)=-r(1+\alpha k)/k`$：

![J(E_1)=\begin{pmatrix} -r(1+\alpha k)&-mk/\beta\\ 0&emk/\beta-d \end{pmatrix}.](equations/math-7a828ba78fbb.svg)

该矩阵是上三角矩阵，其特征值为对角线元素：

![\lambda_1=-r(1+\alpha k)<0, \qquad \lambda_2=\frac{ek}{\beta}(m-m_c).](equations/math-5609cef339e3.svg)

临界点 $`\lambda_2(m_c)=0`$，且

![\boxed{\frac{d\lambda_2}{dm}\bigg|_{m=m_c}=\frac{ek}{\beta}>0.}](equations/math-20af43676464.svg)

所以特征值以非零斜率穿过零点（Transversality）。但单凭零特征值及横截性仍不足以判定跨临界分岔，还需结合另一条分支及非线性项。

</details>

<details>
<summary><strong>4.2 平衡点消元、隐函数定理与分支方向</strong></summary>

使用 $`(X,Y)`$ 表示平衡点，以区别时间轨迹 $`(x(t),y(t))`$。由 $`\dot y=0`$ 且考虑 $`Y\ne0`$ 的代数分支，

![\frac{emX}{\beta+Y}=d \quad\Longrightarrow\quad Y=\frac{emX}{d}-\beta.](equations/math-1925c8248c2e.svg)

由此 $`\beta+Y=emX/d`$，故捕食损失项简化为

![\frac{mXY}{\beta+Y}=\frac{dY}{e}.](equations/math-2c9d34186c98.svg)

代回 $`\dot x=0`$：

![Xf(X)-\frac{dY}{e}=0 \quad\Longleftrightarrow\quad P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0.](equations/math-d14676ab1917.svg)

将 $`f(X)`$ 展开后，$`P`$ 是三次多项式：

![P(X;m)=\frac{r\alpha}{k}X^3 -r\left(\alpha-\frac1k\right)X^2 +(m-r)X-\frac{d\beta}{e}.](equations/math-d21802b6de80.svg)

这是 Slide 05 的三次平衡方程的来源；此处只研究接近 $`(k,0)`$ 的局部分支。

在交点，$`P(k;m_c)=0`$，而

![P_X=m-f(X)-Xf'(X),](equations/math-cfec16af325c.svg)

![\boxed{P_X(k;m_c)=m_c+r(1+\alpha k)>0.}](equations/math-6e86975ae190.svg)

因此 Implicit Function Theorem（隐函数定理）保证存在唯一局部光滑分支 $`X=X(m)`$。对 $`P(X(m);m)=0`$ 应用链式法则：

![P_X X'(m)+P_m=0,\qquad P_m=X,](equations/math-98a31b78b581.svg)

![\boxed{X'(m_c)=-\frac{k}{m_c+r(1+\alpha k)}<0.}](equations/math-4a56616b1455.svg)

再对 $`Y(m)=emX(m)/d-\beta`$ 求导：

![Y'(m)=\frac ed\left\[X(m)+mX'(m)\right\],](equations/math-22a49f7ea4e2.svg)

![\boxed{ Y'(m_c)=\frac{ekr(1+\alpha k)} {d\[m_c+r(1+\alpha k)\]}>0. }](equations/math-3097681837f9.svg)

Taylor 展开给出 $`Y(m)=Y'(m_c)(m-m_c)+O((m-m_c)^2)`$。因此，在足够接近 $`m_c`$ 时，另一分支于 $`m\lt m_c`$ 一侧具有 $`Y\lt 0`$、于 $`m\gt m_c`$ 一侧具有 $`Y\gt 0`$。

负密度一侧是平衡方程在数学空间中的局部延拓，不代表实际负种群。由于交点处 $`\beta+Y=\beta\gt 0`$，其足够小的邻域中不会遇到分母奇异性。

</details>

<details>
<summary><strong>4.3 共存分支 Jacobian、Trace–Determinant 与稳定性交换</strong></summary>

在非零捕食者平衡分支 $`(X,Y)`$ 上，有

![\frac{emX}{\beta+Y}=d, \qquad f(X)=\frac{mY}{\beta+Y}.](equations/math-70ec9444ded0.svg)

将两式代入一般 Jacobian，可化简为：

![\boxed{ J(E_c)=\begin{pmatrix} Xf'(X)&-\dfrac{d\beta}{e(\beta+Y)}\\\[8pt\] \dfrac{dY}{X}&-\dfrac{dY}{\beta+Y} \end{pmatrix}. }](equations/math-efed82ecfa60.svg)

其迹为：

![T=\operatorname{tr}J=Xf'(X)-\frac{dY}{\beta+Y}.](equations/math-f85f2d6b71bc.svg)

当 $`(X,Y)\to(k,0)`$：

![T\to kf'(k)=-r(1+\alpha k)<0.](equations/math-8e796df70286.svg)

因此在临界点附近，迹仍为负。行列式为：

![\begin{aligned} D&=\det J\\ &=-\frac{dXYf'(X)}{\beta+Y} +\frac{d^2\beta Y}{eX(\beta+Y)}\\ &=\frac{dY}{\beta+Y}\left\[\frac{d\beta}{eX}-Xf'(X)\right\]. \end{aligned}](equations/math-27b46dc0e576.svg)

而由 $`f(X)=m-d\beta/(eX)`$：

![P_X=m-f(X)-Xf'(X) =\frac{d\beta}{eX}-Xf'(X).](equations/math-7e889a7f2f4b.svg)

因此：

![\boxed{D=\frac{dY}{\beta+Y}P_X(X;m).}](equations/math-9a08b772a85b.svg)

临界点附近 $`P_X\gt 0`$、$`\beta+Y\gt 0`$，所以 $`\mathrm{sgn}D=\mathrm{sgn}Y`$。对于二维 Jacobian，特征方程为

![\lambda^2-T\lambda+D=0.](equations/math-4b9d91a4ff7d.svg)

- 若 $`D\lt 0`$，两个实特征值异号，平衡点为 Saddle。
- 若 $`T\lt 0,D\gt 0`$，两个特征值实部均为负，平衡点为 Sink。

因此另一分支在临界点左侧为 Saddle，右侧为 Sink。猎物独存分支则因第二个特征值穿过零点而从 Sink 变为 Saddle。

</details>

<details>
<summary><strong>4.4 分岔图解释与中心流形（Center Manifold / Normal Form）</strong></summary>

**如何读图。** 横轴 $`m`$ 是分岔参数，纵轴 $`Y`$ 为平衡点的捕食者密度，**不是** $`y(t)`$。水平分支 $`Y=0`$ 对应 $`E_1`$；另一条分支在交点附近的斜率 $`Y'(m_c)\gt 0`$。实线为局部 Sink，虚线为 Saddle，阴影表示生态上不可行的 $`Y\lt 0`$。原图的 $`m=1.9`$ 和 $`m=2.1`$ 分别处于临界值两侧；本图的固定参数列在下方，曲线由原始平衡方程实际求根得到。

**图 4.1 的精确参数。** 报告固定

![(r,k,\alpha,\beta,e,d) =\left(2,3,\frac23,5,\frac53,2\right).](equations/math-f89b92eba821.svg)

因此 $`m_c=2`$、$`a=r(1+\alpha k)=6`$，平衡多项式为

![P(X;m)=\frac49X^3-\frac23X^2+(m-2)X-6.](equations/math-de5c765319b1.svg)

在每个接近 $`2`$ 的 $`m`$ 处，选取靠近 $`X=3`$ 的根，再计算 $`Y=5mX/6-5`$。数值曲线的斜率与 $`X'(2)=-3/8`$、$`Y'(2)=15/8`$ 一致。

**为什么需要非线性分析。** 在 $`m=m_c`$，$`J(E_1)`$ 的两个特征值为 $`-a`$ 与 $`0`$，其中

![a=r(1+\alpha k)>0.](equations/math-b6ef6648d53d.svg)

零特征值使线性稳定性判定不充分。只作局部坐标平移：

![u=x-k,\qquad v=y,\qquad \mu=m-m_c.](equations/math-5974f8df1208.svg)

这是局部坐标变换，**不是无量纲化**，不改变时间或状态变量的尺度。

在 $`\mu=0`$ 的中心方向，Jacobian 的零特征向量满足

![-au-\frac{m_ck}{\beta}v=0, \qquad u=-\frac{m_ck}{a\beta}v.](equations/math-1fb9e273d6c5.svg)

中心流形在临界点附近的主导关系为上式加高阶项。将其代入捕食者方程的 Taylor 展开：

![\begin{aligned} \dot v &=\frac{ek}{\beta}\mu v +\frac{em_c}{\beta}uv -\frac d\beta v^2 +\text{higher-order terms}\\ &=b\mu v-cv^2+\text{higher-order terms}, \end{aligned}](equations/math-4a24a079c984.svg)

其中

![\boxed{ b=\frac{ek}{\beta}>0, \qquad c=\frac d\beta\left(1+\frac{m_c}{a}\right)>0. }](equations/math-4397f1136118.svg)

主导方程 $`\dot v=v(b\mu-cv)`$ 具有两个分支：

![v_1=0, \qquad v_2=\frac bc\mu.](equations/math-a6d20b864f73.svg)

对右端关于 $`v`$ 求导，两个分支上的一维稳定性指标分别为 $`b\mu`$ 和 $`-b\mu`$，因此随 $`\mu`$ 过零而交换符号。横向特征值保持为负，这与二维 Sink/Saddle 结论一致。

进一步，

![\frac bc =\frac{ekr(1+\alpha k)}{d\[m_c+r(1+\alpha k)\]} =Y'(m_c),](equations/math-a8c5a3ae8538.svg)

与 4.2 隐式求导得到的真实局部分支斜率一致。

当 $`\mu=0`$ 且 $`v\gt 0`$ 足够小时，主导非线性项为 $`-cv^2\lt 0`$。因此临界点处 $`\lambda_2=0`$ **不表示捕食者密度恒定**；这也与 Slide 03 在等号情况下的灭绝结论相容。

</details>

---

**来源对应：** *Report_Group2_v9*，Theorem 3.2(iii) 及其中心流形证明、Section 4.1.1（Figure 1）。图形使用原始模型参数。[复现图 4.1](figures/transcritical-branches-zh.py)：运行同名 Python 文件，依赖 NumPy 和 Matplotlib，会在脚本旁生成 SVG。

---

[上一页：Slide 03](../Detailed%20Explanation%20for%20Slide%2003/README.md) · [下一页：Slide 05](../Detailed%20Explanation%20for%20Slide%2005/README.md)

**公式源码：** [完整 LaTeX](equations/source.json) · [SVG 生成脚本](../scripts/render_equations.mjs)。展开笔记中的大公式使用矢量图显示。
