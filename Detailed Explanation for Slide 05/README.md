[返回目录](../README.md) · **中文** · [English](README_EN.md)

# Slide 05 — 共存平衡点的数量

> How many coexistence equilibria are there?

本页的关键问题不是直接求某一个平衡点，而是确定原始捕食者–猎物模型在给定参数下**究竟有几个不同的、生态可行的共存平衡点**。在正入侵条件 $emk>d\beta$ 下，消去捕食者平衡密度 $Y$，把问题化为一个三次多项式的实根分类。

**阅读顺序：** 平衡条件与可行区间 → 三次方程及判别式 → 一、二、三个平衡点。完整的符号法则、判别式推导、Cardano 解法、重根判定及数值验算放在下面的可展开内容中。

---

### 01 · Nullcline Elimination and Feasibility（零增长线消元与生态可行性）

原始系统为

$$
\dot x=xf(x)-\frac{mxy}{\beta+y},\qquad
\dot y=y\left(\frac{emx}{\beta+y}-d\right),
\qquad
f(x)=r(1-x/k)(1+\alpha x).
$$

用 $(X,Y)$ 表示平衡点，考虑共存状态 $X,Y>0$。由 $\dot y=0$，

$$
\frac{emX}{\beta+Y}=d
\quad\Longrightarrow\quad
\boxed{Y=\frac{em}{d}X-\beta}.
$$

将它代入 $\dot x=0$，并定义 $s=d\beta/(em)$，得到

$$
\boxed{
P(X)=m(X-s)-Xf(X)=0,\qquad
s=\frac{d\beta}{em}.
}
$$

**可行根必须满足**

$$
\boxed{s<X<k.}
$$

原因是 $Y>0$ 等价于 $X>s$；而在共存平衡点，$f(X)=m(1-s/X)>0$，由原始弱阿利增长函数可知 $X<k$。

当 $emk>d\beta$，即 $s<k$ 时，

$$
P(s)=-sf(s)<0,\qquad P(k)=m(k-s)>0.
$$

因此至少存在一个根位于 $(s,k)$。更进一步，在 $0<X\le s$ 时 $P(X)<0$，在 $X\ge k$ 时 $P(X)>0$，所以**所有正根都落在 $(s,k)$**。每个不同正根对应恰好一个可行的共存平衡点

$$
\boxed{
E^{(j)}=(X_j,Y_j),\qquad
Y_j=\frac{emX_j}{d}-\beta>0.
}
$$

若 $emk\le d\beta$，则 $s\ge k$，可行区间为空，因此没有正共存平衡点。

### 02 · Cubic Polynomial and Discriminant（三次多项式与判别式）

展开 $f(X)$，平衡条件成为

$$
\boxed{
P(X)=AX^3+BX^2+CX+D=0
}
$$

其中

$$
A=\frac{r\alpha}{k}>0,\quad
B=-r\left(\alpha-\frac1k\right)<0,\quad
C=m-r,\quad D=-\frac{d\beta}{e}<0.
$$

由于 PPT 假设的弱阿利条件为 $\alpha k>1$，二次项系数 $B$ 确实为负。

该三次方程的 **Cubic Discriminant（三次判别式）** 为

$$
\boxed{
\Delta_P=B^2C^2-4AC^3-4B^3D-27A^2D^2+18ABCD.
}
$$

其符号描述**实根的重数结构**：

| $\Delta_P$ | 三次方程的实根结构 |
|:---:|:---|
| $<0$ | 一个简单实根，另两个根为共轭复数 |
| $>0$ | 三个互不相同的实根 |
| $=0$ | 至少存在一个重根（需继续判断二重或三重） |

但三次方程有三个实根，**不自动等于三个可行共存平衡点**。还要排除负根，并检查 $s<X<k$。这一步由下方的 Descartes 符号法则与 $P(-X)$ 分析完成。

### 03 · Number and Multiplicity of Feasible Roots（可行根数量与重数）

在本页假设 $emk>d\beta$、$\alpha k>1$ 且其他模型参数均为正时，得到 PPT 的完整分类：

| 不同共存平衡点数量 | 可行根结构 | 参数／判别条件 |
|:---:|:---|:---|
| **1** | 一个简单根 | $m\le r$，或 $\Delta_P<0$ |
| **3** | 三个简单根 | $m>r,\ \Delta_P>0$ |
| **2** | 一个二重根 + 一个简单根 | $m>r,\ \Delta_P=0,\ P''(z)\ne0$ |
| **1** | 一个三重根 | $m>r,\ \Delta_P=0,\ P''(z)=0$ |

在判别式为零的两行中，$z$ 是满足

$$
\boxed{P(z)=P'(z)=0}
$$

的重根。若 $P''(z)\ne0$，它是**二重根**，与另一简单根代表两个不同平衡点；若 $P''(z)=0$，三次多项式在此具有**三重根**，只对应一个平衡点。

![一简单根、三简单根、二重根与三重根的三次函数示意](figures/cubic-root-cases-zh.svg)

*图 5.1：四种根结构的原始参数数值例子。前三种采用同一组参数，仅改变 $m$；三重根采用报告中的另一组参数。图上的点代表**不同的根位置**，并不表示其动力学稳定性。完整数值及检验见下方第 5.5 节。*

---

## Detailed Mathematical Explanations（具体数学说明）

<details>
<summary><strong>5.1 零增长线（Nullclines）、消元及 $s&lt;X&lt;k$ 的严格证明</strong></summary>

### 两条零增长线

令 $\dot y=0$。如果 $Y=0$，得到猎物独存边界；若 $Y>0$，则

$$
\frac{emX}{\beta+Y}=d
\ \Longleftrightarrow\
Y_G(X)=\frac{emX}{d}-\beta.
$$

这是捕食者零增长线（Predator Nullcline）在 $(X,Y)$ 平面的非零分支。

另一边，由 $\dot x=0$ 且 $X>0$，

$$
f(X)=\frac{mY}{\beta+Y}
\ \Longleftrightarrow\
\beta f(X)=[m-f(X)]Y.
$$

在可行共存点 $m>f(X)>0$，故猎物零增长线（Prey Nullcline）可写为

$$
\boxed{Y_F(X)=\frac{\beta f(X)}{m-f(X)}}.
$$

两条零增长线的交点 $Y_G(X)=Y_F(X)>0$ 就是可行共存平衡点。消去 $Y$：

$$
\beta+Y=\frac{emX}{d},\qquad
\frac{mXY}{\beta+Y}=\frac{dY}{e}.
$$

所以 $\dot x=0$ 给出

$$
Xf(X)=\frac{dY}{e}=mX-\frac{d\beta}{e},
$$

$$
\boxed{P(X)=mX-\frac{d\beta}{e}-Xf(X)=m(X-s)-Xf(X)=0}.
$$

### 为什么根必须在 $(s,k)$？

首先

$$
Y=\frac{emX}{d}-\beta>0
\ \Longleftrightarrow\
X>\frac{d\beta}{em}=s.
$$

而在根上

$$
f(X)=m\left(1-\frac{s}{X}\right)>0.
$$

对于 $X>0$，函数 $f(X)=r(1-X/k)(1+\alpha X)$ 的符号由 $(1-X/k)$ 决定，因此 $f(X)>0$ 意味着 $X<k$。

于是可行根满足 $s<X<k$。这样的区间存在必须有 $s<k$，等价于 $emk>d\beta$。

反过来，若 $s<k$，由于 $f(s)>0$，

$$
P(s)=m(s-s)-sf(s)=-sf(s)<0,
$$

$$
P(k)=m(k-s)-kf(k)=m(k-s)>0.
$$

由 Intermediate Value Theorem（介值定理），$(s,k)$ 至少存在一根。

还需排除该区间之外的其他正根：

- 对 $0<X\le s$，因为 $X\le s<k$，有 $m(X-s)\le0$ 且 $Xf(X)>0$，故 $P(X)<0$。
- 对 $X\ge k$，有 $m(X-s)>0$ 且 $f(X)\le0$，故 $P(X)>0$。

因此所有正根必然位于 $(s,k)$，反之每个这样的根都确定一个 $X,Y>0$ 的共存平衡点。若 $s\ge k$，任何可行根都不可能存在。

**关键区别：** $X$ 是平衡点的猎物坐标，不是某条时间轨迹的 $x(t)$；$s$ 是判定捕食者低密度净增长正负的临界猎物密度，不是额外平衡点。

</details>

<details>
<summary><strong>5.2 三次方程的完整展开与 Descartes 符号法则（Rule of Signs）</strong></summary>

原来的弱阿利增长函数为

$$
f(X)=r\left(1-\frac Xk\right)(1+\alpha X)
=r\left[1+\left(\alpha-\frac1k\right)X-\frac{\alpha}{k}X^2\right].
$$

乘以 $X$：

$$
Xf(X)=rX+r\left(\alpha-\frac1k\right)X^2-\frac{r\alpha}{k}X^3.
$$

代入 $P(X)=mX-d\beta/e-Xf(X)$，整理得到

$$
\boxed{
P(X)=\frac{r\alpha}{k}X^3
-r\left(\alpha-\frac1k\right)X^2
+(m-r)X-\frac{d\beta}{e}.
}
$$

在 $\alpha k>1$ 下，系数依次为

$$
\underbrace{+}_{X^3},\
\underbrace{-}_{X^2},\
\underbrace{\operatorname{sgn}(m-r)}_X,\
\underbrace{-}_{1}.
$$

**情况一：$m\le r$。** 去掉可能为零的 $X$ 项系数后，符号序列为 $(+,-,-,-)$，只有一次符号变化。Descartes' Rule of Signs（笛卡尔符号法则）说明正根数**按重数计**恰为 1；结合 5.1 已证明至少存在一个正根，因此它必定是一个简单正根。

**情况二：$m>r$。** 符号序列为 $(+,-,+,-)$，有三次符号变化。因此正根数按重数计只能是 3 或 1。

还要检查是否可能出现负实根。令 $u\ge0$，因为 $A>0,B<0,C>0,D<0$，

$$
P(-u)=-Au^3+Bu^2-Cu+D<0.
$$

所以 $m>r$ 时不存在非正实根。换句话说，**只要三次方程有三个不同实根，它们全是正的**；而 5.1 又证明所有正根均位于 $(s,k)$，所以三根全部生态可行。

这说明分类表中的 **$m>r$ 条件不能遗漏**。当 $m\le r$ 时，即使判别式指示有多个实根，其中也只有一个正根，不能把所有实根都当作共存平衡点。

</details>

<details>
<summary><strong>5.3 三次判别式的推导、计算与几何含义（Cubic Discriminant）</strong></summary>

对于一般三次式

$$
P(X)=AX^3+BX^2+CX+D,\qquad A\ne0,
$$

其判别式定义为

$$
\boxed{
\Delta_P=B^2C^2-4AC^3-4B^3D-27A^2D^2+18ABCD.
}
$$

为了理解这条公式从何而来，将三次方程**仅作代数平移**：

$$
X=u-\frac{B}{3A}.
$$

将其代入 $P(X)=0$ 后，二次项消失：

$$
u^3+pu+q=0,
$$

其中

$$
\boxed{
p=\frac{3AC-B^2}{3A^2},\qquad
q=\frac{2B^3-9ABC+27A^2D}{27A^3}.
}
$$

定义 Cardano 辅助量

$$
H=\left(\frac q2\right)^2+\left(\frac p3\right)^3.
$$

展开和整理可核实

$$
\boxed{\Delta_P=A^4(-4p^3-27q^2)=-108A^4H}.
$$

由于 $A^4>0$，有 $\operatorname{sgn}\Delta_P=-\operatorname{sgn}H$。因此：

- $H>0$（$\Delta_P<0$）：一个简单实根及两个共轭复根。
- $H<0$（$\Delta_P>0$）：三个互异实根。
- $H=0$（$\Delta_P=0$）：有重根。

判别式也可写为根的差的平方乘积：

$$
\Delta_P=A^4(X_1-X_2)^2(X_1-X_3)^2(X_2-X_3)^2.
$$

这里的 $X_1,X_2,X_3$ 是**复数域中按重数计的三个根**。当任意两根重合时，乘积为零。因此判别式等于零正好检测根的碰撞。

**几何理解。** 三次曲线的导数为

$$
P'(X)=3AX^2+2BX+C.
$$

若导数有两个不同实根，曲线有局部极大值和局部极小值。三条实根需要曲线的局部极大值在横轴上方、局部极小值在横轴下方；重根出现时曲线在某个极值处恰好接触横轴。只有一个实根时，曲线在实轴上仅有一个交点。

**与报告记号对应。** 报告写作

$$
P(X)=\vartheta_1X^3+3\vartheta_2X^2+3\vartheta_3X+\vartheta_4,
$$

$$
\vartheta_1=\frac{r\alpha}{k},\
\vartheta_2=-\frac r3\left(\alpha-\frac1k\right),\
\vartheta_3=\frac{m-r}{3},\
\vartheta_4=-\frac{d\beta}{e}.
$$

代入 $A=\vartheta_1,B=3\vartheta_2,C=3\vartheta_3,D=\vartheta_4$，可得报告的公式 (3.3)：

$$
\boxed{
\Delta_P=27\left(
3\vartheta_2^2\vartheta_3^2
-4\vartheta_1\vartheta_3^3
-4\vartheta_2^3\vartheta_4
-\vartheta_1^2\vartheta_4^2
+6\vartheta_1\vartheta_2\vartheta_3\vartheta_4
\right).
}
$$

上面的多项式平移仅用于求解代数方程，不是对原始 ODE 进行无量纲化；时间和种群密度的原始尺度均未改变。

</details>

<details>
<summary><strong>5.4 重根的判定、二重／三重根与实际求根公式</strong></summary>

### 为什么 $P(z)=P'(z)=0$ 表示重根？

若 $z$ 是一个二重根、$w$ 是另一简单根，则

$$
P(X)=A(X-z)^2(X-w),\qquad z\ne w.
$$

于是 $P(z)=0$，对 $X$ 求导也有 $P'(z)=0$，但

$$
P''(z)=2A(z-w)\ne0.
$$

相反，若三根完全重合，

$$
P(X)=A(X-z)^3,
$$

则

$$
P(z)=P'(z)=P''(z)=0,\qquad P'''(z)=6A\ne0.
$$

因此当 $\Delta_P=0$ 且 $z$ 是重根时：

$$
\boxed{
\begin{cases}
P''(z)\ne0 &\Rightarrow\ \text{二重根 $z$ 加另一简单根},\\
P''(z)=0 &\Rightarrow\ \text{一个三重根 $z$}.
\end{cases}}
$$

若有一个二重根和一个简单根，它们对应**两个不同平衡点**；三重根只对应**一个平衡点**。代数重数不等于不同平衡点数量，也不能直接当作动力学稳定性分类。

### 三重根的位置

由 $P''(X)=6AX+2B$，三重根必须满足

$$
z=-\frac B{3A}
=\frac{k-1/\alpha}{3}.
$$

要真正形成三重根，还必须同时满足 $P(z)=P'(z)=0$。在报告的 $\vartheta_i$ 记号下，给定 $\Delta_P=0$ 时，等价的额外判据是

$$
\boxed{\vartheta_2^2=\vartheta_1\vartheta_3.}
$$

### 实际求根：Cardano 与三角函数公式

使用上一节的 $u^3+pu+q=0$ 与 $H=(q/2)^2+(p/3)^3$。

**一个简单实根（$H>0$）：**

$$
\boxed{
X=-\frac B{3A}
+\sqrt[3]{-\frac q2+\sqrt H}
+\sqrt[3]{-\frac q2-\sqrt H}.
}
$$

这里的立方根取实立方根。

**三个不同实根（$H<0$）：** 此时 $p<0$。设

$$
\theta=\frac13\arccos\left(\frac{3q}{2p}\sqrt{-\frac3p}\right).
$$

则

$$
\boxed{
X_j=-\frac B{3A}
+2\sqrt{-\frac p3}
\cos\left(\theta-\frac{2\pi j}{3}\right),
\qquad j=0,1,2.
}
$$

**二重根与简单根（$H=0,\ p\ne0$）：**

$$
\boxed{
X_{\mathrm{double}}=-\frac B{3A}-\frac{3q}{2p},
\qquad
X_{\mathrm{simple}}=-\frac B{3A}+\frac{3q}{p}.
}
$$

**三重根（$H=0,\ p=q=0$）：**

$$
\boxed{X_{\mathrm{triple}}=-\frac B{3A}.}
$$

这些公式计算的是三次多项式的**代数根**。若 $m\le r$ 且有三个不同实根，仍必须选出唯一处于 $(s,k)$ 的正根；不能因为公式给出三个实数就报告三个共存点。对每个可行根再代入 $Y=emX/d-\beta$。

</details>

<details>
<summary><strong>5.5 原始模型的实际算例：1、2、3 个以及三重根</strong></summary>

以下均使用**原始时间、原始密度及原始参数**。前三类例子采用报告 Section 4.3.1 中的固定参数族：

$$
(r,k,\alpha,\beta,e,d)=
\left(\frac{17}{3},\frac{17}{3},1,\frac83,1,1\right),
$$

仅改变捕食强度 $m$。此时

$$
f(X)=\frac{17}{3}\left(1-\frac{3X}{17}\right)(1+X),
$$

$$
\boxed{
P_m(X)=X^3-\frac{14}{3}X^2
+\left(m-\frac{17}{3}\right)X-\frac83
}
$$

并且

$$
s=\frac{8}{3m},\qquad Y=mX-\frac83.
$$

对这个三次式直接代入判别式公式，得到

$$
\boxed{
\Delta_P(m)=-\frac4{27}(m-12)(3m-37)(9m+17).
}
$$

由于 $m>0$，因子 $9m+17$ 始终为正。故此参数族在 $m=12$、$m=37/3$ 分别出现两次重根碰撞，中间为三个简单根。

| $m$ | 不同的可行 $X$ 根（数值或精确值） | 数量 |
|:---:|:---|:---:|
| $11.95$ | $X\approx2.712898$ | **1** |
| $12$ | $X=1$（二重），$X=8/3$（简单） | **2** |
| $73/6$ | $X\approx0.745653,\ 1.443494,\ 2.477520$ | **3** |
| $37/3$ | $X=2/3$（简单），$X=2$（二重） | **2** |
| $12.4$ | $X\approx0.643362$ | **1** |

**逐步验证第一个二重根：** 取 $m=12$，

$$
\begin{aligned}
P_{12}(X)
&=X^3-\frac{14}{3}X^2+\frac{19}{3}X-\frac83\\
&=\boxed{(X-1)^2\left(X-\frac83\right)}.
\end{aligned}
$$

所以 $X=1$ 是二重根，$X=8/3$ 是简单根。计算捕食者密度：

$$
Y(1)=12-\frac83=\frac{28}{3}>0,
$$

$$
Y(8/3)=12\cdot\frac83-\frac83=\frac{88}{3}>0.
$$

两者都位于可行区间 $8/36=2/9<X<17/3$，因此是**两个不同共存平衡点**。

**逐步验证第二个二重根：** 取 $m=37/3$，

$$
\boxed{
P_{37/3}(X)=(X-2)^2\left(X-\frac23\right).
}
$$

因此 $X=2$ 是二重根，$X=2/3$ 是简单根，仍然是两个不同共存点。

**三重根的精确示例：** 报告 Section 4.3.4 给出另一组参数：

$$
(r,k,\alpha,m,\beta,e,d)
=\left(1,1,4,\frac74,\frac1{16},1,1\right).
$$

此时

$$
\boxed{
P(X)=4X^3-3X^2+\frac34X-\frac1{16}
=4\left(X-\frac14\right)^3.
}
$$

于是唯一不同的根为 $X=1/4$，重数为 3；对应

$$
s=\frac1{28}<\frac14<1=k,
\qquad
Y=\frac74\cdot\frac14-\frac1{16}=\frac38>0.
$$

因此只有**一个**可行共存平衡点 $E=(1/4,3/8)$，而不是三个。

所有示例均是具体原始模型的平衡方程计算；图像示意与根数结论不等于 Jacobian 稳定性结论。稳定性分类属于 Slide 07–08。

</details>

<details>
<summary><strong>5.6 QA 常见概念混淆：根数、重数、可行性和稳定性</strong></summary>

| 概念 | 正确问题 | 对本页的作用 |
|:---|:---|:---|
| Algebraic root（代数根） | $P(X)=0$ 有哪些复数或实数解？ | 解三次方程 |
| Real root（实根） | 根是否为实数？ | 判别式 $\Delta_P$ 的主要作用 |
| Positive / feasible root（正根／可行根） | 是否有 $s<X<k$、$Y>0$？ | 决定能否解释为共存平衡点 |
| Multiplicity（重数） | 一根重复了几次？ | 二重＋简单是两个点；三重是一个点 |
| Stability（稳定性） | 轨迹是否靠近平衡点？ | 必须进一步计算 Jacobian，不由重数直接决定 |

**为什么不能仅凭 $\Delta_P>0$ 宣称三个共存点？** $\Delta_P>0$ 只数三个互异实根；当 $m\le r$，由符号法则只有一个正根。需结合 $m>r$ 排除负根。

**为什么在 $\Delta_P=0$ 还要看 $P''(z)$？** 因为零判别式只说明存在重根；曲线可能与横轴相切（二重）或以水平切线穿过横轴（三重）。

**为什么三次方程最多三个共存平衡点？** 一个三次多项式最多有三个不同实根，每个可行 $X$ 唯一确定 $Y=emX/d-\beta$；所以最多三个不同共存点。

**三个平衡点是否都稳定？** 不一定。根数属于存在性分析，稳定性属于局部动力学分析；在三个简单可行根情况下，报告后续证明中间平衡点是鞍点。

**与下一页的联系。** Slide 06 随 $m$ 变化研究重根碰撞（Fold / Saddle-node）。这里 $P(z)=P'(z)=0$ 是碰撞条件；Slide 07 使用 $P'(X)$ 继续研究 Jacobian 行列式及稳定性。

</details>

---

**来源对应：** 小组报告 *Report_EN_v6.1_SourceGuide*，Section 3.1，Eqs. (3.1)–(3.4) 及 Table 2；原始参数数值例子见 Section 4.3.1（双 Fold）和 Section 4.3.4（三重根）。本页的展开式计算、判别式符号证明、显式 Cardano 公式及视觉示例是对该报告及 Slide 05 的数学补充；没有对 ODE 作无量纲化。
