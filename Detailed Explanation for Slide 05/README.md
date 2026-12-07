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

## 03 — Literature & Mathematical Analysis（文献与数学分析）

每一步把调研文献与本模型的操作放在同一行。下方的具体数学说明保留中间推导与适用条件；文献提供方法，本模型的结论由对应计算和所链接的小组报告支撑。

### 5.1 · 消元并确定生态可行区间

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [M. Haque (2011), *A detailed study of the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2011.07.003)<br><br>§3.1.1 从两条平衡条件消元，再把代数根与种群坐标对应。本页只采用这个分析顺序。 | 由捕食者平衡条件得到 Y=emX/d−β；由猎物方程得到 P(X)=0，并证明正根恰落在 s<X<k。 |

<details>
<summary><strong>具体数学说明：5.1 零增长线（Nullclines）、消元及可行区间的严格证明</strong></summary>

#### 两条零增长线

令 $`\dot y=0`$。如果 $`Y=0`$，得到猎物独存边界；若 $`Y\gt 0`$，则

![\frac{emX}{\beta+Y}=d \ \Longleftrightarrow\quad Y_G(X)=\frac{emX}{d}-\beta.](equations/math-7f0e222e9bf3.svg)

这是捕食者零增长线（Predator Nullcline）在 $`(X,Y)`$ 平面的非零分支。

另一边，由 $`\dot x=0`$ 且 $`X\gt 0`$，

![f(X)=\frac{mY}{\beta+Y} \ \Longleftrightarrow\quad \beta f(X)=\[m-f(X)\]Y.](equations/math-b2490f979584.svg)

在可行共存点 $`m\gt f(X)\gt 0`$，故猎物零增长线（Prey Nullcline）可写为

![\boxed{Y_F(X)=\frac{\beta f(X)}{m-f(X)}}.](equations/math-8309cd68243b.svg)

两条零增长线的交点 $`Y_G(X)=Y_F(X)\gt 0`$ 就是可行共存平衡点。消去 $`Y`$：

![\beta+Y=\frac{emX}{d},\qquad \frac{mXY}{\beta+Y}=\frac{dY}{e}.](equations/math-ed4b9eec69e8.svg)

所以 $`\dot x=0`$ 给出

![Xf(X)=\frac{dY}{e}=mX-\frac{d\beta}{e},](equations/math-f13275dd0df1.svg)

![\boxed{P(X)=mX-\frac{d\beta}{e}-Xf(X)=m(X-s)-Xf(X)=0}.](equations/math-c5f33665a081.svg)

#### 为什么根必须在 $`(s,k)`$？

首先

![Y=\frac{emX}{d}-\beta>0 \ \Longleftrightarrow\quad X>\frac{d\beta}{em}=s.](equations/math-2eff56c71b10.svg)

而在根上

![f(X)=m\left(1-\frac{s}{X}\right)>0.](equations/math-0358da69f7da.svg)

对于 $`X\gt 0`$，函数 $`f(X)=r(1-X/k)(1+\alpha X)`$ 的符号由 $`(1-X/k)`$ 决定，因此 $`f(X)\gt 0`$ 意味着 $`X\lt k`$。

于是可行根满足 $`s\lt X\lt k`$。这样的区间存在必须有 $`s\lt k`$，等价于 $`emk\gt d\beta`$。

反过来，若 $`s\lt k`$，由于 $`f(s)\gt 0`$，

![P(s)=m(s-s)-sf(s)=-sf(s)<0,](equations/math-35ff430722c0.svg)

![P(k)=m(k-s)-kf(k)=m(k-s)>0.](equations/math-6b42e5651cdb.svg)

由 Intermediate Value Theorem（介值定理），$`(s,k)`$ 至少存在一根。

还需排除该区间之外的其他正根：

- 对 $`0\lt X\le s`$，因为 $`X\le s\lt k`$，有 $`m(X-s)\le0`$ 且 $`Xf(X)\gt 0`$，故 $`P(X)\lt 0`$。
- 对 $`X\ge k`$，有 $`m(X-s)\gt 0`$ 且 $`f(X)\le0`$，故 $`P(X)\gt 0`$。

因此所有正根必然位于 $`(s,k)`$，反之每个这样的根都确定一个 $`X,Y\gt 0`$ 的共存平衡点。若 $`s\ge k`$，任何可行根都不可能存在。

**关键区别：** $`X`$ 是平衡点的猎物坐标，不是某条时间轨迹的 $`x(t)`$；$`s`$ 是判定捕食者低密度净增长正负的临界猎物密度，不是额外平衡点。

</details>

### 5.2 · 先用系数符号约束正根

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [NIST DLMF, §1.11: *Zeros of Polynomials*](https://dlmf.nist.gov/1.11)<br><br>§1.11(ii)，Descartes 符号法则：正根数按重数计，受非零系数的变号次数及奇偶性约束。 | 展开系数；m≤r 时恰有一个正根。m>r 时检验 P(−u)<0，排除负根，为后面的实根计数补上可行性。 |

<details>
<summary><strong>具体数学说明：5.2 三次方程的完整展开与 Descartes 符号法则（Rule of Signs）</strong></summary>

原来的弱阿利增长函数为

![f(X)=r\left(1-\frac Xk\right)(1+\alpha X) =r\left\[1+\left(\alpha-\frac1k\right)X-\frac{\alpha}{k}X^2\right\].](equations/math-2bb000e84952.svg)

乘以 $`X`$：

![Xf(X)=rX+r\left(\alpha-\frac1k\right)X^2-\frac{r\alpha}{k}X^3.](equations/math-f5660e4ae156.svg)

代入 $`P(X)=mX-d\beta/e-Xf(X)`$，整理得到

![\boxed{ P(X)=\frac{r\alpha}{k}X^3 -r\left(\alpha-\frac1k\right)X^2 +(m-r)X-\frac{d\beta}{e}. }](equations/math-2cc5c32422b8.svg)

在 $`\alpha k\gt 1`$ 下，系数依次为

![\underbrace{+}_{X^3},\quad \underbrace{-}_{X^2},\quad \underbrace{\operatorname{sgn}(m-r)}_X,\quad \underbrace{-}_{1}.](equations/math-6184d07db235.svg)

**情况一：$`m\le r`$。** 当 $`m\lt r`$ 时，符号序列为 $`(+,-,-,-)`$；当 $`m=r`$ 时，去掉零系数后为 $`(+,-,-)`$。两者都只有一次符号变化。Descartes' Rule of Signs（笛卡尔符号法则）说明正根数**按重数计**恰为 1；结合 5.1 已证明至少存在一个正根，因此它必定是一个简单正根。

**情况二：$`m\gt r`$。** 符号序列为 $`(+,-,+,-)`$，有三次符号变化。因此正根数按重数计只能是 3 或 1。

还要检查是否可能出现负实根。令 $`u\ge0`$，因为 $`A\gt 0,B\lt 0,C\gt 0,D\lt 0`$，

![P(-u)=-Au^3+Bu^2-Cu+D<0.](equations/math-2391fd7fdc78.svg)

所以 $`m\gt r`$ 时不存在非正实根。换句话说，**只要三次方程有三个不同实根，它们全是正的**；而 5.1 又证明所有正根均位于 $`(s,k)`$，所以三根全部生态可行。

这说明分类表中的 **$`m\gt r`$ 条件不能遗漏**。当 $`m\le r`$ 时，即使判别式指示有多个实根，其中也只有一个正根，不能把所有实根都当作共存平衡点。

</details>

### 5.3 · 用判别式区分实根结构

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [NIST DLMF, §1.11: *Zeros of Polynomials*](https://dlmf.nist.gov/1.11)<br><br>§1.11(ii) 的根差乘积定义与 §1.11(iii) 的三次判别式，连接系数、根的碰撞和实根数量。 | 计算本模型的 ΔP，说明正、负、零各自对应什么根结构，再与 m−r 的符号及 (s,k) 约束合并。 |

<details>
<summary><strong>具体数学说明：5.3 三次判别式的推导、计算与几何含义（Cubic Discriminant）</strong></summary>

对于一般三次式

![P(X)=AX^3+BX^2+CX+D,\qquad A\ne0,](equations/math-d4e8d3ca606c.svg)

其判别式定义为

![\boxed{ \Delta_P=B^2C^2-4AC^3-4B^3D-27A^2D^2+18ABCD. }](equations/math-d1ea9bb09357.svg)

为了理解这条公式从何而来，将三次方程**仅作代数平移**：

![X=u-\frac{B}{3A}.](equations/math-58e8d59e1920.svg)

将其代入 $`P(X)=0`$ 后，二次项消失：

![u^3+pu+q=0,](equations/math-60043d8baade.svg)

其中

![\boxed{ p=\frac{3AC-B^2}{3A^2},\qquad q=\frac{2B^3-9ABC+27A^2D}{27A^3}. }](equations/math-ed0232267851.svg)

定义 Cardano 辅助量

![H=\left(\frac q2\right)^2+\left(\frac p3\right)^3.](equations/math-0e03eb345c50.svg)

展开和整理可核实

![\boxed{\Delta_P=A^4(-4p^3-27q^2)=-108A^4H}.](equations/math-48ff21eccc52.svg)

由于 $`A^4\gt 0`$，有 $`\mathrm{sgn}\Delta_P=-\mathrm{sgn}H`$。因此：

- $`H\gt 0`$（$`\Delta_P\lt 0`$）：一个简单实根及两个共轭复根。
- $`H\lt 0`$（$`\Delta_P\gt 0`$）：三个互异实根。
- $`H=0`$（$`\Delta_P=0`$）：有重根。

判别式也可写为根的差的平方乘积：

![\Delta_P=A^4(X_1-X_2)^2(X_1-X_3)^2(X_2-X_3)^2.](equations/math-ca1f98c45379.svg)

这里的 $`X_1,X_2,X_3`$ 是**复数域中按重数计的三个根**。当任意两根重合时，乘积为零。因此判别式等于零正好检测根的碰撞。

**几何理解。** 三次曲线的导数为

![P'(X)=3AX^2+2BX+C.](equations/math-54ccdb7ab9a5.svg)

若导数有两个不同实根，曲线有局部极大值和局部极小值。三条实根需要曲线的局部极大值在横轴上方、局部极小值在横轴下方；二重根处，曲线在局部极值点接触横轴；三重根处，曲线以水平切线穿过横轴，是驻点拐点。只有一个实根时，曲线在实轴上仅有一个交点。

**与报告记号对应。** 报告写作

![P(X)=\vartheta_1X^3+3\vartheta_2X^2+3\vartheta_3X+\vartheta_4,](equations/math-7deef1586852.svg)

![\vartheta_1=\frac{r\alpha}{k},\quad \vartheta_2=-\frac r3\left(\alpha-\frac1k\right),\quad \vartheta_3=\frac{m-r}{3},\quad \vartheta_4=-\frac{d\beta}{e}.](equations/math-716649b919cf.svg)

代入 $`A=\vartheta_1,B=3\vartheta_2,C=3\vartheta_3,D=\vartheta_4`$，可得报告的公式 (3.3)：

![\boxed{ \Delta_P=27\left( 3\vartheta_2^2\vartheta_3^2 -4\vartheta_1\vartheta_3^3 -4\vartheta_2^3\vartheta_4 -\vartheta_1^2\vartheta_4^2 +6\vartheta_1\vartheta_2\vartheta_3\vartheta_4 \right). }](equations/math-becedb8afc02.svg)

上面的多项式平移仅用于求解代数方程，不是对原始 ODE 进行无量纲化；时间和种群密度的原始尺度均未改变。

</details>

### 5.4 · 区分二重根和三重根

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [NIST DLMF, §1.11: *Zeros of Polynomials*](https://dlmf.nist.gov/1.11)<br><br>§1.11(i)–(iii)：多项式因子、重数、导数与三次求根。代数平移用于求根，不改变原模型的量纲。 | 在 P=P′=0 后继续检查 P′′；算出三重根位置 (k−1/α)/3，并列出 Cardano／三角函数求根的具体用法。 |

<details>
<summary><strong>具体数学说明：5.4 重根的判定、二重／三重根与实际求根公式</strong></summary>

#### 为什么 $`P(z)=P'(z)=0`$ 表示重根？

若 $`z`$ 是一个二重根、$`w`$ 是另一简单根，则

![P(X)=A(X-z)^2(X-w),\qquad z\ne w.](equations/math-fffc1c187ff8.svg)

于是 $`P(z)=0`$，对 $`X`$ 求导也有 $`P'(z)=0`$，但

![P''(z)=2A(z-w)\ne0.](equations/math-1c382849ab33.svg)

相反，若三根完全重合，

![P(X)=A(X-z)^3,](equations/math-c29c2d446c90.svg)

则

![P(z)=P'(z)=P''(z)=0,\qquad P'''(z)=6A\ne0.](equations/math-8b74f0fb4003.svg)

因此当 $`\Delta_P=0`$ 且 $`z`$ 是重根时：

![\boxed{ \begin{cases} P''(z)\ne0 &\Rightarrow\ \text{二重根 }z\text{ 加另一简单根},\\ P''(z)=0 &\Rightarrow\ \text{一个三重根 }z. \end{cases}}](equations/math-1719235df2cf.svg)

若有一个二重根和一个简单根，它们对应**两个不同平衡点**；三重根只对应**一个平衡点**。代数重数不等于不同平衡点数量，也不能直接当作动力学稳定性分类。

#### 三重根的位置

由 $`P''(X)=6AX+2B`$，三重根必须满足

![z=-\frac B{3A} =\frac{k-1/\alpha}{3}.](equations/math-dd663dd43350.svg)

要真正形成三重根，还必须同时满足 $`P(z)=P'(z)=0`$。在报告的 $`\vartheta_i`$ 记号下，给定 $`\Delta_P=0`$ 时，等价的额外判据是

![\boxed{\vartheta_2^2=\vartheta_1\vartheta_3.}](equations/math-6804c44e96d3.svg)

#### 实际求根：Cardano 与三角函数公式

使用上一节的 $`u^3+pu+q=0`$ 与 $`H=(q/2)^2+(p/3)^3`$。

**一个简单实根（$`H\gt 0`$）：**

![\boxed{ X=-\frac B{3A} +\sqrt\[3\]{-\frac q2+\sqrt H} +\sqrt\[3\]{-\frac q2-\sqrt H}. }](equations/math-5925a1df606d.svg)

这里的立方根取实立方根。

**三个不同实根（$`H\lt 0`$）：** 此时 $`p\lt 0`$。设

![\theta=\frac13\arccos\left(\frac{3q}{2p}\sqrt{-\frac3p}\right).](equations/math-0e651f9007ee.svg)

则

![\boxed{ X_j=-\frac B{3A} +2\sqrt{-\frac p3} \cos\left(\theta-\frac{2\pi j}{3}\right), \qquad j=0,1,2. }](equations/math-82036323f63b.svg)

**二重根与简单根（$`H=0,\ p\ne0`$）：**

![\boxed{ X_{\mathrm{double}}=-\frac B{3A}-\frac{3q}{2p}, \qquad X_{\mathrm{simple}}=-\frac B{3A}+\frac{3q}{p}. }](equations/math-e7a2544cbd23.svg)

**三重根（$`H=0,\ p=q=0`$）：**

![\boxed{X_{\mathrm{triple}}=-\frac B{3A}.}](equations/math-2442f47d5f3d.svg)

这些公式计算的是三次多项式的**代数根**。若 $`m\le r`$ 且有三个不同实根，仍必须选出唯一处于 $`(s,k)`$ 的正根；不能因为公式给出三个实数就报告三个共存点。对每个可行根再代入 $`Y=emX/d-\beta`$。

</details>

### 5.5 · 代入原参数检验全部根型

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [Group 2, *Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf)<br><br>§4.2.1 与 §4.2.4 提供可复算的原参数族。示例应同时核对根的重数、正性及回代后的捕食者密度。 | 分别展示一个、二重加简单、三个简单以及三重根的精确或数值结果，并用同一份公式重画图。 |

<details>
<summary><strong>具体数学说明：5.5 原始模型的实际算例：1、2、3 个以及三重根</strong></summary>

以下均使用**原始时间、原始密度及原始参数**。前三类例子采用报告 Section 4.2.1 中的固定参数族：

![(r,k,\alpha,\beta,e,d)= \left(\frac{17}{3},\frac{17}{3},1,\frac83,1,1\right),](equations/math-741af38bdd8f.svg)

仅改变捕食强度 $`m`$。此时

![f(X)=\frac{17}{3}\left(1-\frac{3X}{17}\right)(1+X),](equations/math-ed47708c7b48.svg)

![\boxed{ P_m(X)=X^3-\frac{14}{3}X^2 +\left(m-\frac{17}{3}\right)X-\frac83 }](equations/math-7f209f6e0a55.svg)

并且

![s=\frac{8}{3m},\qquad Y=mX-\frac83.](equations/math-8a61b4a7c512.svg)

对这个三次式直接代入判别式公式，得到

![\boxed{ \Delta_P(m)=-\frac4{27}(m-12)(3m-37)(9m+17). }](equations/math-81afbe54bdf0.svg)

由于 $`m\gt 0`$，因子 $`9m+17`$ 始终为正。故此参数族在 $`m=12`$、$`m=37/3`$ 分别出现两次重根碰撞，中间为三个简单根。

| $`m`$ | 不同的可行 $`X`$ 根（数值或精确值） | 数量 |
|:---:|:---|:---:|
| $`11.95`$ | $`X\approx2.712898`$ | **1** |
| $`12`$ | $`X=1`$（二重），$`X=8/3`$（简单） | **2** |
| $`73/6`$ | $`X\approx0.745653,\ 1.443494,\ 2.477520`$ | **3** |
| $`37/3`$ | $`X=2/3`$（简单），$`X=2`$（二重） | **2** |
| $`12.4`$ | $`X\approx0.643362`$ | **1** |

**逐步验证第一个二重根：** 取 $`m=12`$，

![\begin{aligned} P_{12}(X) &=X^3-\frac{14}{3}X^2+\frac{19}{3}X-\frac83\\ &=\boxed{(X-1)^2\left(X-\frac83\right)}. \end{aligned}](equations/math-ae03b39f401d.svg)

所以 $`X=1`$ 是二重根，$`X=8/3`$ 是简单根。计算捕食者密度：

![Y(1)=12-\frac83=\frac{28}{3}>0,](equations/math-53c8e12d45cf.svg)

![Y(8/3)=12\cdot\frac83-\frac83=\frac{88}{3}>0.](equations/math-2d783cc509da.svg)

两者都位于可行区间 $`8/36=2/9\lt X\lt 17/3`$，因此是**两个不同共存平衡点**。

**逐步验证第二个二重根：** 取 $`m=37/3`$，

![\boxed{ P_{37/3}(X)=(X-2)^2\left(X-\frac23\right). }](equations/math-c5d02cb0c9f6.svg)

因此 $`X=2`$ 是二重根，$`X=2/3`$ 是简单根，仍然是两个不同共存点。

**三重根的精确示例：** 在报告 Section 4.2.4 的参数族中取 $`d=1`$，得到：

![(r,k,\alpha,m,\beta,e,d) =\left(1,1,4,\frac74,\frac1{16},1,1\right).](equations/math-be422c7b9247.svg)

此时

![\boxed{ P(X)=4X^3-3X^2+\frac34X-\frac1{16} =4\left(X-\frac14\right)^3. }](equations/math-9a31b83ada7a.svg)

于是唯一不同的根为 $`X=1/4`$，重数为 3；对应

![s=\frac1{28}<\frac14<1=k, \qquad Y=\frac74\cdot\frac14-\frac1{16}=\frac38>0.](equations/math-d74513084e94.svg)

因此只有**一个**可行共存平衡点 $`E=(1/4,3/8)`$，而不是三个。

所有示例均是具体原始模型的平衡方程计算；图像示意与根数结论不等于 Jacobian 稳定性结论。稳定性分类属于 Slide 07–08。

</details>

### 5.6 · 把根数结论与动力学问题接起来

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [G. Teschl (2012), *Ordinary Differential Equations and Dynamical Systems*](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf)<br><br>§6.5 区分平衡点的存在与附近轨迹的稳定性。求出静止位置以后，仍须检查其邻域内的向量场。 | 把存在性、可行性、重数和稳定性分开；P6 跟踪重根碰撞，P7 计算 Jacobian，避免把三个实根说成三个吸引态。 |

<details>
<summary><strong>具体数学说明：5.6 QA 常见概念混淆：根数、重数、可行性和稳定性</strong></summary>

| 概念 | 正确问题 | 对本页的作用 |
|:---|:---|:---|
| Algebraic root（代数根） | $`P(X)=0`$ 有哪些复数或实数解？ | 解三次方程 |
| Real root（实根） | 根是否为实数？ | 判别式 $`\Delta_P`$ 的主要作用 |
| Positive / feasible root（正根／可行根） | 是否有 $`s\lt X\lt k`$、$`Y\gt 0`$？ | 决定能否解释为共存平衡点 |
| Multiplicity（重数） | 一根重复了几次？ | 二重＋简单是两个点；三重是一个点 |
| Stability（稳定性） | 轨迹是否靠近平衡点？ | 必须进一步计算 Jacobian，不由重数直接决定 |

**为什么不能仅凭 $`\Delta_P\gt 0`$ 宣称三个共存点？** $`\Delta_P\gt 0`$ 只数三个互异实根；当 $`m\le r`$，由符号法则只有一个正根。需结合 $`m\gt r`$ 排除负根。

**为什么在 $`\Delta_P=0`$ 还要看 $`P''(z)`$？** 因为零判别式只说明存在重根；曲线可能与横轴相切（二重）或以水平切线穿过横轴（三重）。

**为什么三次方程最多三个共存平衡点？** 一个三次多项式最多有三个不同实根，每个可行 $`X`$ 唯一确定 $`Y=emX/d-\beta`$；所以最多三个不同共存点。

**三个平衡点是否都稳定？** 不会：中间点必然是鞍点。根数属于存在性分析，稳定性属于局部动力学分析；在三个简单可行根情况下，报告后续证明中间平衡点是鞍点。

**与下一页的联系。** Slide 06 随 $`m`$ 变化研究重根碰撞（Fold / Saddle-node）。这里 $`P(z)=P'(z)=0`$ 是碰撞条件；Slide 07 使用 $`P'(X)`$ 继续研究 Jacobian 行列式及稳定性。

</details>

---

**来源对应：** 小组报告 [*Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf)，Section 3.1，Eqs. (3.1)–(3.4) 及 Table 2；原始参数数值例子见 Section 4.2.1（双 Fold）和 Section 4.2.4（三重根）。本页的展开式计算、判别式符号证明、显式 Cardano 公式及视觉示例是对该报告及 Slide 05 的数学补充；没有对 ODE 作无量纲化。


[复现图 5.1](figures/cubic-root-cases-zh.py)：运行同名 Python 文件，依赖 NumPy 和 Matplotlib。脚本使用第 5.5 节的精确参数，并在旁边生成 SVG。

---

[上一页：Slide 04](../Detailed%20Explanation%20for%20Slide%2004/README.md) · [下一页：Slide 06](../Detailed%20Explanation%20for%20Slide%2006/README.md)

**公式源码：** [完整 LaTeX](equations/source.json) · [SVG 生成脚本](../scripts/render_equations.mjs)。展开笔记中的大公式使用矢量图显示。

**报告源码：** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [材料来源与复算说明](../references/README.md)
