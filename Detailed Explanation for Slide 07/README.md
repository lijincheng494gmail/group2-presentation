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

## 03 — Literature & Mathematical Analysis（文献与数学分析）

每一步把调研文献与本模型的操作放在同一行。下方的具体数学说明保留中间推导与适用条件；文献提供方法，本模型的结论由对应计算和所链接的小组报告支撑。

### 7.1 · 把线性化写到本模型上

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [A. Megretski (2003), *Local Behavior at Equilibria*, MIT Lecture 8](https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/resources/lec8_6243_2003/)<br><br>Lecture 8，Theorem 8.1：在光滑平衡点附近，用 Jacobian 控制一阶扰动；非线性余项相对线性变量更高阶。 | 对 F、G 求四个偏导数，再代入两条共存平衡条件，得到本模型的 J、T、D。 |

<details>
<summary><strong>具体数学说明：7.1 · Jacobian 的四个偏导数，以及平衡条件怎样简化矩阵</strong></summary>

#### 从原始系统开始

本页保持原始状态变量和时间，不作无量纲化。记

![\begin{aligned} F(x,y)&=xf(x)-\frac{mxy}{\beta+y},\\ G(x,y)&=y\left(\frac{emx}{\beta+y}-d\right),\\ f(x)&=r(1-x/k)(1+\alpha x). \end{aligned}](equations/math-f3b2c181cd88.svg)

所有参数均为正，沿用报告的弱阿利条件 $`\alpha k\gt 1`$。Jacobian 是对右端函数求偏导，而不是对平衡点坐标求导：

![J(x,y)= \begin{pmatrix} F_x&F_y\\G_x&G_y \end{pmatrix}.](equations/math-92f5e4cd6623.svg)

乘积法则与商法则分别给出

![\begin{aligned} F_x&=f(x)+xf'(x)-\frac{my}{\beta+y},\\ F_y&=-\frac{m\beta x}{(\beta+y)^2},\\ G_x&=\frac{em y}{\beta+y},\\ G_y&=\frac{em\beta x}{(\beta+y)^2}-d. \end{aligned}](equations/math-64e6633cd165.svg)

例如，$`\partial_y[y/(\beta+y)]=\beta/(\beta+y)^2`$，因此 $`F_y`$ 中必须保留因子 $`\beta`$。

#### 在共存平衡点代入两条平衡条件

在 $`E^{(j)}=(X_j,Y_j)`$，$`X_j,Y_j\gt 0`$，所以

![\frac{emX_j}{\beta+Y_j}=d, \qquad f(X_j)=\frac{mY_j}{\beta+Y_j}.](equations/math-b0a4a963d4ed.svg)

令 $`s=d\beta/(em)`$，则

![\frac{\beta}{\beta+Y_j}=\frac{s}{X_j}, \qquad \frac{Y_j}{\beta+Y_j}=1-\frac{s}{X_j}.](equations/math-a5bfb2718496.svg)

逐项简化：

- $`F_x`$ 中 $`f(X_j)`$ 与捕食损失项抵消，留下 $`X_jf'(X_j)`$。
- $`F_y=-m\beta X_j/(emX_j/d)^2=-ds/(eX_j)`$。
- $`G_x=em(1-s/X_j)`$。
- $`G_y=d\beta/(\beta+Y_j)-d=-d(1-s/X_j)`$。

因此

![\boxed{ J_j= \begin{pmatrix} X_jf'(X_j)&-\dfrac{ds}{eX_j}\\\[6pt\] em\left(1-\dfrac{s}{X_j}\right)&-d\left(1-\dfrac{s}{X_j}\right) \end{pmatrix}.}](equations/math-43d7ab3d2d20.svg)

矩阵的左上项描述猎物方向的局部反馈，右下项为负，两个非对角项分别为负、正，反映捕食者增加对猎物的负影响，以及猎物增加对捕食者的正影响。最终稳定性由整个矩阵决定，不能只看某一个元素。

#### 迹的显式表达式

直接相加对角项：

![T_j=X_jf'(X_j)-d\left(1-\frac{s}{X_j}\right).](equations/math-16a276a87c9c.svg)

由于

![f'(x)=r\left(\alpha-\frac1k-\frac{2\alpha x}{k}\right),](equations/math-d5a4f1f9dab0.svg)

也可以写成

![\begin{aligned} T_j={}&rX_j\left(\alpha-\frac1k-\frac{2\alpha X_j}{k}\right)\\ &-d\left(1-\frac{d\beta}{emX_j}\right). \end{aligned}](equations/math-33b03970d95d.svg)

</details>

### 7.2 · 连接平衡多项式与行列式

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [Group 2, *Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf)<br><br>Theorem 3.3(i) 的关键化简把平衡方程与线性化联系起来。它是本模型的代数恒等式，需直接展开核对。 | 证明 D=d(1−s/X)P′(X)。可行根处前因子为正，因此三根斜率 +,−,+ 给出中间点必为鞍点。 |

<details>
<summary><strong>具体数学说明：7.2 · 行列式与根处斜率的恒等式：从展开到所有根结构</strong></summary>

#### 第一步：展开行列式

为方便阅读，暂记 $`\theta_j=1-s/X_j\gt 0`$。由 7.1 的矩阵，

![\begin{aligned} D_j &=(X_jf'(X_j))(-d\theta_j) -\left(-\frac{ds}{eX_j}\right)(em\theta_j)\\ &=-d\theta_jX_jf'(X_j)+\frac{dms}{X_j}\theta_j\\ &=d\theta_j\left(\frac{ms}{X_j}-X_jf'(X_j)\right). \end{aligned}](equations/math-a0fa7fca9800.svg)

#### 第二步：对平衡多项式求导

求关于 $`X`$ 的导数时，模型参数固定，所以 $`s`$ 是常数：

![P(X)=m(X-s)-Xf(X), \qquad P'(X)=m-f(X)-Xf'(X).](equations/math-213b104ce019.svg)

在根 $`X_j`$ 上，$`P(X_j)=0`$ 给出

![f(X_j)=m\left(1-\frac{s}{X_j}\right).](equations/math-18ed0e67eb80.svg)

代回后得到

![P'(X_j)=\frac{ms}{X_j}-X_jf'(X_j).](equations/math-c08d08b0ca57.svg)

这正是行列式中的括号，因此

![\boxed{D_j=d\left(1-\frac{s}{X_j}\right)P'(X_j).}](equations/math-d5bf61d10889.svg)

这里 $`D_j`$ 是 Jacobian 的行列式；它不是 P5 写三次多项式 $`AX^3+BX^2+CX+D`$ 时使用的常数项 $`D`$。

#### 第三步：三个不同根为什么必有“正、负、正”斜率？

设 $`X_1\lt X_2\lt X_3`$，首项系数 $`A=r\alpha/k\gt 0`$。因式分解为

![P(X)=A(X-X_1)(X-X_2)(X-X_3).](equations/math-c1af49cb3e32.svg)

在一个根处求导，只有对相应因子求导的那一项不为零：

![\begin{aligned} P'(X_1)&=A(X_1-X_2)(X_1-X_3)>0,\\ P'(X_2)&=A(X_2-X_1)(X_2-X_3)<0,\\ P'(X_3)&=A(X_3-X_1)(X_3-X_2)>0. \end{aligned}](equations/math-5264cd32cf81.svg)

所以 $`D_2\lt 0`$，中间点的两个特征值为异号实数，它必然是鞍点。$`D_1,D_3\gt 0`$ 只排除了鞍点；它们还可能是吸引型、排斥型，或处于零迹的临界情况。

#### 其他根结构也可以一起判断

**仅有一个简单可行根。** 由 P5 的 $`P(s)\lt 0\lt P(k)`$，且区间内只有这个根，曲线必由负穿到正。简单根的导数不为零，因此 $`P'(X_j)\gt 0`$、$`D_j\gt 0`$。

**一个二重根和一个简单根。** 若

![P(X)=A(X-z)^2(X-w),\qquad z\ne w,](equations/math-e558eb150238.svg)

则在简单根处

![P'(w)=A(w-z)^2>0,](equations/math-e2f6766bf5ac.svg)

所以简单平衡点仍有正行列式；在二重根处 $`P'(z)=0`$，行列式为零。

**一个三重根。** $`P(X)=A(X-z)^3`$ 同样给出 $`P'(z)=0`$。重数只能告诉我们需要进入 P8，不能仅凭 $`D=0`$ 判定吸引或排斥。

</details>

### 7.3 · 由迹与行列式完成双曲分类

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [G. Teschl (2012), *Ordinary Differential Equations and Dynamical Systems*](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf)<br><br>§§9.1–9.3：线性系统的谱、稳定／不稳定方向及双曲平衡点的局部结构。 | 从特征多项式 λ²−Tλ+D=0 得到 saddle、sink、source；再用 T²−4D 区分节点和焦点。零实部情形转到 P8。 |

<details>
<summary><strong>具体数学说明：7.3 · 迹、行列式、特征值与节点／焦点：完整判别过程</strong></summary>

#### 为什么只有迹和行列式就够用？

写

![Jacobian 的四个矩阵元素](equations/math-7da419c0b720.svg)

这里 $`d_0`$ 是矩阵元素，不是模型死亡率。于是

![\begin{aligned} \det(\lambda I-J_j) &=(\lambda-a)(\lambda-d_0)-bc\\ &=\lambda^2-(a+d_0)\lambda+(ad_0-bc)\\ &=\lambda^2-T_j\lambda+D_j. \end{aligned}](equations/math-f9eca28365b9.svg)

因此

![\lambda_j^{\pm} =\frac{T_j\pm\sqrt{T_j^2-4D_j}}{2}, \qquad \lambda_j^++\lambda_j^-=T_j, \qquad \lambda_j^+\lambda_j^-=D_j.](equations/math-3a2b02a235a6.svg)

- **$`D_j\lt 0`$：** 两根为异号实数。也可直接看 $`T_j^2-4D_j\gt T_j^2`$，所以一个根为正、一个为负。平衡点是鞍点。
- **$`D_j\gt 0`$、$`T_j\lt 0`$：** 若特征值为实数，则同号且和为负，因此都为负；若为共轭复数，则共同实部为 $`T_j/2\lt 0`$。平衡点局部渐近稳定，是 sink。
- **$`D_j\gt 0`$、$`T_j\gt 0`$：** 同理，两特征值的实部都为正。平衡点是 source。

#### 节点还是焦点？

先确认 $`D_j\gt 0`$ 且 $`T_j\ne0`$，再定义线性化判别量

![Q_j=T_j^2-4D_j.](equations/math-9f2c12eba1ba.svg)

这里 $`Q_j`$ 与 P5 的三次多项式判别式 $`\Delta_P`$ 是不同对象。

| $`Q_j`$ | 特征值 | 局部类型 |
|:---|:---|:---|
| $`Q_j\gt 0`$ | 两个不同的同号实特征值 | Node（结点） |
| $`Q_j\lt 0`$ | 一对实部非零的共轭复特征值 | Focus（焦点） |
| $`Q_j=0`$ | 重复的实特征值 $`T_j/2\ne0`$ | 重复特征值结点 |

在本模型，$`J_{12}=-ds/(eX_j)\ne0`$。因此 $`Q_j=0`$ 时 $`J_j`$ 不可能是纯数量矩阵 $`(T_j/2)I`$，只有一个独立特征方向；线性系统包含形如 $`t e^{(T_j/2)t}`$ 的项，但指数的符号仍决定衰减或增长。

**重复特征值不等于非双曲。** 只要其共同实部不为零，线性化仍然可以判断稳定性；真正需要转到 P8 的，是零实部方向。

#### 线性化究竟保证了什么？

令 $`\xi=(u,v)^{\mathsf T}`$。原系统在平衡点附近有

![\dot\xi=J_j\xi+R(\xi),\qquad R(\xi)=O(\lVert\xi\rVert^2).](equations/math-eef99437deba.svg)

当所有特征值实部为负时，足够小的非线性项不改变局部渐近稳定性；存在正实部特征值时，平衡点不稳定。对于本页的双曲情况，线性化由此给出 sink、source、saddle 的分类。

这不把“局部”变成“全局”。例如鞍点有趋向它的稳定方向，但任意小邻域也包含离开它的轨迹，因此它仍然不稳定。

</details>

### 7.4 · 用一个原参数算例核对分类

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [Group 2, *Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf)<br><br>§4.2.1 的参数族让根数分析和稳定性分析共用同一模型。本页取两个折点之间的一个截面。 | 取 m=73/6，算出三个根及各自 T、D。低密度外侧点为排斥型、高密度外侧点为吸引型，直接说明“外侧”不足以判断稳定。 |

<details>
<summary><strong>具体数学说明：7.4 · 一个可以复算的三平衡点例子：外侧点并非都稳定</strong></summary>

采用 P6 的同一参数族，在两个折点之间取 $`m=73/6`$：

![(r,k,\alpha,\beta,e,d) =\left(\frac{17}{3},\frac{17}{3},1,\frac83,1,1\right), \qquad m=\frac{73}{6}.](equations/math-682c4eca17af.svg)

于是

![s=\frac{16}{73},\qquad P(X)=X^3-\frac{14}{3}X^2+\frac{13}{2}X-\frac83,](equations/math-d3c7bbd8af37.svg)

![Y=\frac{73}{6}X-\frac83, \qquad f'(X)=\frac{14}{3}-2X.](equations/math-a220df09de00.svg)

先求多项式的三个实根，再代入 $`Y`$、$`T`$、$`D`$，最后计算特征值。以下数值为四舍五入结果；程序用未舍入的根进行计算。

| 平衡点 | $`X_j`$ | $`Y_j`$ | $`P'(X_j)`$ |
|:---|---:|---:|---:|
| $`E^{(1)}`$ | 0.745653 | 6.405440 | 1.208569 |
| $`E^{(2)}`$ | 1.443494 | 14.895848 | −0.721586 |
| $`E^{(3)}`$ | 2.477520 | 27.476490 | 1.790795 |

这里用 $`E^{(j)}`$ 按共存根的大小编号，与 P3 的边界平衡点名称区分。

| 平衡点 | $`T_j`$ | $`D_j`$ | 分类 |
|:---|---:|---:|:---|
| $`E^{(1)}`$ | 1.661658 | 0.853321 | 排斥焦点 |
| $`E^{(2)}`$ | 1.720794 | −0.612022 | 鞍点 |
| $`E^{(3)}`$ | −1.625983 | 1.632369 | 吸引焦点 |

三个点的特征值分别为

![\begin{aligned} E^{(1)}:&\quad 0.830829\pm0.403787\,i,\\ E^{(2)}:&\quad 2.023283,\;-0.302489,\\ E^{(3)}:&\quad -0.812991\pm0.985603\,i. \end{aligned}](equations/math-8b7ea7a9911e.svg)

这个例子清楚地说明：最低和最高两个根的斜率都为正，但低密度点排斥、高密度点吸引；两者由迹的符号区分。这里也没有两个稳定平衡点，所以“存在三个平衡点”本身并不保证双稳态。

**复现图与数值。** 本页提供两个同名复现脚本：[root-slopes.py](figures/root-slopes.py)、[root-slopes-zh.py](figures/root-slopes-zh.py)。任选一个即可独立运行。安装 Python 包 `numpy`、`matplotlib`，并安装中文字体（例如 Noto Sans CJK），运行：

```bash
python root-slopes.py
```

程序会输出上表的未舍入计算结果，并生成 `root-slopes.svg`、`root-slopes-zh.svg`。运行中文同名脚本也会生成同样的两幅图。图中曲线由上述多项式直接计算，短斜线由真实导数给出；程序同时核对直接矩阵行列式与根斜率公式一致。

</details>

### 7.5 · 明确判别范围

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [A. Megretski (2003), *Local Behavior at Equilibria*, MIT Lecture 8](https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/resources/lec8_6243_2003/)<br><br>Theorem 8.1 同时说明一阶方法的边界：零实部且没有正实部特征值时，需要进一步分析。 | 说明 X≥xp 时迹为何一定为负；把局部吸引、全局收敛与持续生存区分开，并列明进入 P8 的两种临界情况。 |

<details>
<summary><strong>具体数学说明：7.5 · 迹的生态含义、与 P8 的边界，以及答辩中的常见区分</strong></summary>

#### 正行列式时，什么时候不用再算就知道迹为负？

先限定 $`D_j\gt 0`$。迹为

![T_j=X_jf'(X_j)-d\frac{X_j-s}{X_j}.](equations/math-2398b19d605c.svg)

第二项严格为负。猎物人均增长率 $`f`$ 的峰值位置为

![x_p=\frac{k-1/\alpha}{2}.](equations/math-5dc680d328e1.svg)

若 $`X_j\ge x_p`$，则 $`f'(X_j)\le0`$，所以 $`T_j\lt 0`$，该点必为双曲 sink。若 $`s\lt X_j\lt x_p`$，则正的猎物反馈与负的捕食者对角项竞争：

![\begin{aligned} T_j<0 &\iff d>\frac{X_j^2f'(X_j)}{X_j-s},\\ T_j>0 &\iff d<\frac{X_j^2f'(X_j)}{X_j-s}. \end{aligned}](equations/math-adfd1c5716a7.svg)

等号对应零迹。这是**固定参数、指定平衡点的逐点判断**。改变死亡率 $`d`$ 时，$`X_j`$ 和 $`s`$ 通常也跟着改变，不能把右端误认为一个与 $`d`$ 无关的阈值。

#### 哪些情况交给 P8？

**重根对应零行列式。** 若 $`P'(z)=0`$，则

![D=0,\qquad \lambda_1=0,\quad\lambda_2=T.](equations/math-3751ebc64b9b.svg)

零特征值方向的一阶项没有给出吸引或排斥。若 $`T\gt 0`$，正特征值已经足以证明不稳定，但临界方向的具体行为仍需要非线性项；若 $`T\le0`$，也不能仅凭这两个特征值完成稳定性分类。

**正行列式和零迹对应纯虚特征值。** 若 $`D\gt 0,T=0`$，则

![\lambda_{1,2}=\pm i\sqrt D.](equations/math-c6b3c7c5aa6f.svg)

线性系统表现为临界振荡，原非线性系统却可能吸引或排斥附近轨迹。P8 会分析振幅方程的首个非零非线性系数。单独出现纯虚特征值，也不等于已经证明 Hopf 分岔；参数穿越条件属于后续分岔分析。

#### QA 中值得说清楚的四句话

- **平衡点的存在与稳定性是两个问题。** P5 求根，P7 检查根附近的扰动。
- **三次多项式的正斜率只保证正行列式。** 它不能代替迹的判断。
- **Sink 是局部吸引，Permanence 是长期远离灭绝边界。** 持续生存不要求收敛到某一个平衡点。
- **重复的非零实特征值仍可能是双曲点。** 非双曲看的是实部是否为零，不是两个特征值是否相等。

</details>

### 来源与前后页的连接

本页对应 `MATH3082_Group_Presentation_v4.pdf` 的 Slide 07，以及 [Report_Group2_v9.pdf](../references/report-v9/Report_Group2_v9.pdf) 的 **Theorem 3.3(i)**、式 **(3.13)**（迹、行列式与特征值）、**(3.26)**（共存 Jacobian）和 **(3.27)**（原参数中的迹）。这里的编号按 v9 核对；旧报告版本的编号可能不同。图采用报告 §4.2.1 的参数族，并在本页附上独立复现代码。

[P6：平衡点怎样通过折叠产生或消失](../Detailed%20Explanation%20for%20Slide%2006/README.md) · [P8：零实部方向需要怎样的非线性分析](../Detailed%20Explanation%20for%20Slide%2008/README.md) · [返回目录](../README.md)

**公式源码：** [完整 LaTeX](equations/source.json) · [SVG 生成脚本](../scripts/render_equations.mjs)。展开笔记中的大公式使用矢量图显示。

**报告源码：** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [材料来源与复算说明](../references/README.md)
