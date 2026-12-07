[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 07](../Detailed%20Explanation%20for%20Slide%2007/README.md) · [下一页：Slide 09](../Detailed%20Explanation%20for%20Slide%2009/README.md)

# Slide 08 — 线性化不足时，继续看非线性项

> Nonhyperbolic Equilibria and the Nonlinear Terms

本页固定临界参数，补上零实部方向的非线性判断；小周期轨道随参数产生的过程见 P9。

## 01 — Mathematical Questions（数学问题）

- 出现零实部特征值后，线性化还留下了什么没有回答？
- 二重根、三重根和纯虚特征值分别需要检查哪一种非线性项？
- 文献中的中心流形和正规形，怎样变成本模型可复算的系数及稳定性判断？

## 02 — Main Results（核心结果）

### 为什么需要这一步？

零实部特征值使线性项无法判定相应临界方向的吸引或排斥。需要补充的情形是：

| 临界情形 | 线性化给出的信息 | 接下来做什么 |
| --- | --- | --- |
| 重根：$`D=0`$ | 特征值为 $`0,T`$ | 分析零特征值方向的非线性项 |
| 单根：$`T=0,\ D\gt 0`$ | 特征值为 $`\pm i\sqrt D`$ | 分析振幅增长还是衰减 |

如果另一个特征值已经为正，**不稳定性本身已可由线性化判断**；非线性分析进一步说明临界方向的行为。

### 本模型得到什么结论？

**重根（Repeated root）。** 设共存猎物坐标为 $`z`$，且 $`s=d\beta/(em)`$。

- 二重平衡点不稳定。
- 三重平衡点在 $`z\ge s+\beta/e`$ 时局部渐近稳定，在 $`z\lt s+\beta/e`$ 时排斥。
- 等号对应双零特征值，使用单独的非线性论证。

**纯虚特征值（Purely imaginary eigenvalues）。** 正规形给出原时间下的振幅方程：

![\dot\rho=c_H\rho^3+o(\rho^3).](equations/math-4a259899bb3c.svg)

$`c_H\lt 0`$：小振幅衰减；$`c_H\gt 0`$：小振幅增长；$`c_H=0`$：继续检查更高阶项。这里 $`\rho`$ 是局部振荡幅度，不是种群密度。

## 03 — Literature & Mathematical Analysis（文献与数学分析）

每一步把调研文献与本模型的操作放在同一行。下方的具体数学说明保留中间推导与适用条件；文献提供方法，本模型的结论由对应计算和所链接的小组报告支撑。

### 8.1 · 重根处的中心流形

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [Kuznetsov (1998), Chapter 5: *Bifurcations of Equilibria and Periodic Orbits in n-Dimensional Dynamical Systems*](https://doi.org/10.1007/978-0-387-22710-8_5)<br><br>§§5.1、5.4：确定中心方向，展开不变性方程，并计算首个有效非线性系数。 | 当 T≠0，用 u=x−z、w=F(x,y) 得到中心方程 u̇=[dθpℓ/T]uℓ+高阶项。二次项单侧排斥；三次项由 T 的符号决定。 |

<details>
<summary><strong>具体数学说明：8.1 从 P7 的公式到重根处的中心流形方程</strong></summary>

#### 先明确原模型与符号

![\begin{aligned} \dot x&=F(x,y)=xf(x)-\frac{mxy}{\beta+y},\\ \dot y&=G(x,y)=y\left(\frac{emx}{\beta+y}-d\right),\\ f(x)&=r(1-x/k)(1+\alpha x). \end{aligned}](equations/math-22cf12f0d3ca.svg)

所有参数为正。由 P5，共存点满足

![P(X)=mX-\frac{d\beta}{e}-Xf(X)=0, \qquad Y=\frac{emX}{d}-\beta, \qquad s<X<k.](equations/math-10bc3ddf8ba3.svg)

在本节的重根处记 $`X=z`$，并设 $`\theta=1-s/z\gt 0`$。P7 的结果是

![T=zf'(z)-d\theta, \qquad D=d\theta P'(z).](equations/math-af6384277b12.svg)

重根条件 $`P(z)=P'(z)=0`$ 给出

![m-f(z)=\frac{d\beta}{ez}, \qquad P'(z)=m-f(z)-zf'(z)=0.](equations/math-6616bd208503.svg)

因此

![z^2f'(z)=\frac{d\beta}{e}, \qquad \boxed{T=\frac d z\left(s+\frac\beta e-z\right),\quad D=0.}](equations/math-f323bf894b8d.svg)

特征方程成为 $`\lambda(\lambda-T)=0`$。**以下一维约化要求 $`T\ne0`$**：一个方向有零特征值，另一个方向仍然由非零特征值控制。对应 Kuznetsov 第 5 章的中心流形框架。

#### 为什么选取新的局部坐标？

定义

![u=x-z,\qquad w=F(x,y).](equations/math-34492cfb75ee.svg)

因为

![F_y=-\frac{m\beta x}{(\beta+y)^2}<0,](equations/math-ff485e8250a8.svg)

这个变换在共存点附近可逆，而且第一条方程直接变成 $`\dot u=w`$。这只是局部坐标变换，没有改变时间。

设 $`\dot w=\Phi(u,w)`$。在 $`w=0`$ 上，猎物零增长曲线为

![Y_F(x)=\frac{\beta f(x)}{m-f(x)}.](equations/math-306967d93590.svg)

链式法则给出 $`\dot w=F_xF+F_yG`$，于是

![\Phi(u,0)=-q_{\mathrm{loc}}(z+u)P(z+u),](equations/math-3061791796d1.svg)

![q_{\mathrm{loc}}(x)=\frac{emxY_F(x)}{(\beta+Y_F(x))^2}, \qquad q_{\mathrm{loc}}(z)=d\theta>0.](equations/math-99f2196ba133.svg)

坐标变换后的线性矩阵为

![\begin{pmatrix}0&1\\0&T\end{pmatrix},](equations/math-fc33a77f03f2.svg)

所以 $`\Phi_w(0,0)=T`$。

#### 在中心流形上配对系数

若重数为 $`\ell=2`$ 或 $`3`$，写成

![P(z+u)=p_\ell u^\ell+O(u^{\ell+1}), \qquad p_\ell\ne0.](equations/math-51ed406a62bd.svg)

取中心流形 $`w=h(u)`$，其中 $`h(0)=h'(0)=0`$。不变性要求

![h'(u)h(u)=\Phi(u,h(u)).](equations/math-c5bd5a243178.svg)

当 $`\ell=3`$ 时，二次项的系数方程先给出 $`T h_2=0`$，因此 $`h_2=0`$。两种重数都可继续写成 $`h(u)=a_\ell u^\ell+O(u^{\ell+1})`$。左侧起始阶数是 $`2\ell-1\gt \ell`$，右侧的 $`u^\ell`$ 系数为

![T a_\ell-d\theta p_\ell.](equations/math-4740384482df.svg)

令它为零，就得到报告 v9 的式 (3.28)：

![\boxed{\dot u=\frac{d\theta p_\ell}{T}u^\ell+O(u^{\ell+1}).}](equations/math-15dee30ffe95.svg)

#### 首项怎样决定稳定性？

**二重根：** $`p_2=P''(z)/2\ne0`$。约化式首项是 $`a_2u^2`$。当 $`a_2\gt 0`$，足够小的非零 $`u`$ 都向增大的方向移动，一侧靠近零，另一侧离开零；$`a_2\lt 0`$ 时左右相反。只要有一侧离开，就不是 Lyapunov 稳定平衡点。

**三重根：** 首项系数为

![p_3=\frac{r\alpha}{k}>0.](equations/math-02deb6e465c1.svg)

当 $`T\lt 0`$，约化式形如 $`\dot u=-c u^3+\cdots`$，两侧都指向零；横向特征值也为负，所以局部渐近稳定。当 $`T\gt 0`$，约化式形如 $`\dot u=c u^3+\cdots`$，两侧离开零，横向方向也排斥。

由前面的迹公式，这恰好对应 $`z\gt s+\beta/e`$ 与 $`z\lt s+\beta/e`$。**等号不能代入含 $`1/T`$ 的公式**；8.5 单独处理。

来源：报告 v9，Theorem 3.3(ii)，式 (3.14)、(3.28) 及其证明。

</details>

### 8.2 · 纯虚特征值下的振幅

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [Kuznetsov (1998), Chapter 3: *One-Parameter Bifurcations of Equilibria*](https://doi.org/10.1007/978-0-387-22710-8_3)<br><br>§§3.4–3.5：Hopf 正规形把绕转与振幅变化分开；临界点的非线性稳定性和穿越参数的分岔条件需要分别检查。 | 固定临界参数研究 ρ̇=cHρ³+更高阶项；再加入移动平衡分支的总迹导数，说明非退化 Hopf 所需的额外条件。 |

<details>
<summary><strong>具体数学说明：8.2 纯虚特征值为什么还不能说明“稳定振荡”？</strong></summary>

当 $`T=0,D\gt 0`$，特征值为 $`\pm i\omega`$，其中 $`\omega=\sqrt D\gt 0`$。线性系统中的小扰动绕平衡点转动，没有线性增长或衰减。

但原系统还含二次、三次及更高阶项。经过局部正规形变换，令复振荡坐标为 $`w_H`$，并写 $`\rho=|w_H|`$，则在临界参数下

![\dot\rho=c_H\rho^3+O(\rho^5), \qquad \dot\varphi=\omega+O(\rho^2).](equations/math-f279bfe93be0.svg)

原模型在正平衡点附近是解析的，因此可以作这里所用的有限阶正规形变换。正文中较弱的写法 $`\dot\rho=c_H\rho^3+o(\rho^3)`$ 已足够判断非零 $`c_H`$ 的情况。

这两个方程分别回答两个问题：$`\varphi`$ 描述绕转，$`\rho`$ 描述靠近还是离开平衡点。**绕转并不等于振幅保持不变。**

只看三次截断 $`\dot\rho=c_H\rho^3`$，分离变量得

![\frac{1}{\rho(t)^2}=\frac{1}{\rho_0^2}-2c_H t.](equations/math-ffe43ca975c2.svg)

- $`c_H\lt 0`$ 时振幅缓慢趋零，临界平衡点是吸引弱焦点。
- $`c_H\gt 0`$ 时小振幅增大，平衡点是排斥弱焦点。上式只作局部说明，不能据此断言原种群会有限时间爆炸。
- $`c_H=0`$ 时三次项没有结论。可能需要五次或更高阶项；这也不能直接说明它是中心。

这个模型是二维系统。出现一对纯虚特征值时，中心空间已经是整个二维平面；这里使用**二维正规形**，并非将状态空间降成一维。振幅方程只提取径向变化。

#### 怎样接到 P9？

P8 先固定临界参数。若进一步改变参数 $`\lambda`$，需要沿移动平衡点计算

![\sigma_\lambda=\frac12\widehat T'(\lambda_H), \qquad \Delta\lambda=\lambda-\lambda_H.](equations/math-61c4593d2617.svg)

原时间下的振幅方程成为

![\dot\rho=\rho\left\[\sigma_\lambda\Delta\lambda+c_H\rho^2 +O\!\left((\Delta\lambda)^2+|\Delta\lambda|\rho^2+\rho^4\right)\right\].](equations/math-bf2736bcb9f1.svg)

在可行平衡点、$`D\gt 0`$ 的前提下，还要有 $`\sigma_\lambda\ne0`$ 和 $`c_H\ne0`$，才能使用非退化 Hopf 分岔结论。小周期轨道所在的一侧满足

![\rho^2=-\frac{\sigma_\lambda\Delta\lambda}{c_H}+o(|\Delta\lambda|)>0.](equations/math-64ca98cf5467.svg)

因此“纯虚特征值”“临界点是吸引弱焦点”“沿某参数发生 Hopf 分岔”是三个有关联、但需分别检查的陈述。

来源：报告 v9，Theorem 3.3(i)、(v)，式 (3.31)–(3.33)；Kuznetsov (1998)，§§3.4–3.5。

</details>

### 8.3 · 把文献公式映射为可计算步骤

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [Kuznetsov (1998), Chapter 5: *Bifurcations of Equilibria and Periodic Orbits in n-Dimensional Dynamical Systems*](https://doi.org/10.1007/978-0-387-22710-8_5)<br><br>§5.4.2 的多线性形式公式由一、二、三阶导数及特征向量构成。使用前必须统一内积、特征向量及振幅约定。 | 定义 A、B、C，解 q、p、h11、h20，再求 G21。保持原始时间，使用报告的 cH=Re(G21)/2，并解释它与第一 Lyapunov 系数的关系。 |

<details>
<summary><strong>具体数学说明：8.3 对照 Kuznetsov：从原方程到非线性系数</strong></summary>

#### 文献与本模型的对应

我们引用的是 **Y. A. Kuznetsov, *Elements of Applied Bifurcation Theory*, 2nd edition, Springer, 1998**。书中的符号是一般系统的符号，不会直接出现本模型的 $`r,k,\alpha,m,\beta,e,d`$。

| 阅读位置 | 本页怎样使用 |
| --- | --- |
| §5.1.1，p. 152 起 | 确认临界空间及中心流形；对应 8.1 的一个零特征值且 $`T\ne0`$ |
| §5.4，p. 165 起 | 展开不变性方程；对应 $`h'h=\Phi(u,h)`$ 的系数计算 |
| §§3.4–3.5，pp. 86–103 | 从局部正规形解释振幅与临界稳定性 |
| §5.4.2，式 (5.62)，p. 178 | 用原向量场的二、三阶导数计算 Hopf 系数 |

章节与页码按 **1998 年第二版**；[Springer 的官方目录](https://link.springer.com/content/pdf/bfm:978-0-387-22710-8/1) 可用于核对。双零三重根的具体回归映射计算见报告自己的证明与 8.5，不能只凭引用中心流形定理就跳过。

#### 步骤一：平移到临界平衡点

设 $`E=(X,Y)`$ 为满足 $`T=0,D\gt 0`$ 的共存点，$`\xi=(x-X,y-Y)^{\mathsf T}`$。将原向量场记为 $`\mathcal F=(F,G)^{\mathsf T}`$，并在 $`E`$ 展开：

![\dot\xi=A\xi+\frac12\mathcal B(\xi,\xi) +\frac16\mathcal C(\xi,\xi,\xi)+O(\|\xi\|^4), \qquad A=J(E).](equations/math-6bab50b49eea.svg)

这里 $`\mathcal B,\mathcal C`$ 直接由原方程的导数组成：

![\mathcal B_i(a,b)=\sum_{j,k=1}^{2} \frac{\partial^2\mathcal F_i}{\partial\xi_j\partial\xi_k}(E)a_jb_k,](equations/math-df3de2df28fc.svg)

![\mathcal C_i(a,b,c)=\sum_{j,k,l=1}^{2} \frac{\partial^3\mathcal F_i}{\partial\xi_j\partial\xi_k\partial\xi_l}(E)a_jb_kc_l.](equations/math-aae4a63e9659.svg)

注意：因子 $`1/2`$ 和 $`1/6`$ 已经写在 Taylor 展开外面，不要再次放进导数张量。

#### 步骤二：固定特征向量的归一化

取 $`\omega=\sqrt D`$，解

![Aq=i\omega q,\qquad A^{\mathsf T}p=-i\omega p, \qquad \bar p^{\mathsf T}q=1.](equations/math-d74006602dc2.svg)

报告还固定 $`q_1=1`$。由于本模型共存点处 $`A_{12}\ne0`$，临界特征向量的第一分量不会为零，可以这样选择。复内积约定为 $`\langle p,v\rangle=\bar p^{\mathsf T}v`$。

#### 步骤三：计算二阶修正，再计算三阶系数

定义

![h_{11}=-A^{-1}\mathcal B(q,\bar q), \qquad h_{20}=(2i\omega I-A)^{-1}\mathcal B(q,q).](equations/math-588fba8e3bc4.svg)

这两个逆矩阵存在，因为 $`A`$ 的特征值是 $`\pm i\omega`$，$`\omega\gt 0`$。然后

![\begin{aligned} G_{21}=\big\langle p,\;&\mathcal C(q,q,\bar q) +2\mathcal B(q,h_{11})\\ &+\mathcal B(\bar q,h_{20})\big\rangle. \end{aligned}](equations/math-d7c04abbe729.svg)

这把书中式 (5.62) 的三个张量项分开，便于检查每一步。

#### 步骤四：保持原时间与同一振幅约定

本页使用

![\boxed{c_H=\frac12\operatorname{Re}G_{21},\qquad \rho=|w_H|.}](equations/math-d66c2e6f8c2b.svg)

Kuznetsov 式 (5.62) 中的第一 Lyapunov 系数满足

![\ell_1=\frac{1}{2\omega}\operatorname{Re}G_{21} =\frac{c_H}{\omega}.](equations/math-92463e5df041.svg)

若改用实振幅 $`R=2\rho`$，则其三次系数为 $`c_R=c_H/4`$。这些系数**数值可能不同，但符号相同**。这里保留原时间，以报告的 $`c_H`$ 为准；比较其他文献或软件时必须同时核对特征向量、振幅和时间约定。

8.4 将这些步骤实际代入一个精确参数例子，而不是只列公式。

</details>

### 8.4 · 完整代入一个临界算例

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [Group 2, *Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf)<br><br>Theorem 3.5(i) 给出 P9 同一个 Hopf 点。将一般公式代入原参数，才能得到本模型的具体数值系数。 | 在 (X,Y)=(1/5,6/25) 列出特征向量、二三阶导数及中间向量，精确算出 cH=−1525/168；附 SymPy 复算。 |

<details>
<summary><strong>具体数学说明：8.4 完整算例：如何算出负的振幅系数</strong></summary>

取报告 v9 的 Theorem 3.5(i) 参数：

![(r,k,\alpha,m,\beta,e,d) =\left(1,1,10,\frac{24}{5},\frac6{25},1,2\right).](equations/math-687e72a851d7.svg)

共存点为 $`E=(1/5,6/25)`$。代入原方程可得 $`F(E)=G(E)=0`$，且

![A=\begin{pmatrix}1&-1\\12/5&-1\end{pmatrix}, \qquad T=0, \qquad D=\frac75, \qquad \omega=\frac{\sqrt{35}}5.](equations/math-28c392ccb5dc.svg)

#### 1. 特征向量

满足 8.3 约定的一个选择是

![q=\begin{pmatrix}1\\1-i\omega\end{pmatrix}, \qquad p=\begin{pmatrix}\frac12+\frac{i}{2\omega}\\-\frac{i}{2\omega}\end{pmatrix}.](equations/math-ec8266acd727.svg)

可以直接验证 $`Aq=i\omega q`$、$`A^{\mathsf T}p=-i\omega p`$ 和 $`\bar p^{\mathsf T}q=1`$。

#### 2. 二、三阶导数

以下导数均在 $`E`$ 计算。分成两个小表，避免把七个导数挤在同一行。

| 分量 | 二阶导数：$`xx`$ | $`xy`$ | $`yy`$ |
| --- | ---: | ---: | ---: |
| $`F`$ | $`6`$ | $`-5`$ | $`25/6`$ |
| $`G`$ | $`0`$ | $`5`$ | $`-25/6`$ |

| 分量 | 三阶导数：$`xxx`$ | $`xxy`$ | $`xyy`$ | $`yyy`$ |
| --- | ---: | ---: | ---: | ---: |
| $`F`$ | $`-60`$ | $`0`$ | $`125/6`$ | $`-625/24`$ |
| $`G`$ | $`0`$ | $`0`$ | $`-125/6`$ | $`625/24`$ |

混合偏导对调次序后相等。例如

![\mathcal B_F(a,b) =6a_1b_1-5(a_1b_2+a_2b_1)+\frac{25}{6}a_2b_2.](equations/math-8223924e5945.svg)

张量的其他分量用同样方法从表中组装。

#### 3. 二阶修正

代入矩阵与张量，得到

![h_{11}=\begin{pmatrix}30/7\\72/7\end{pmatrix},](equations/math-94d6bfdda806.svg)

![h_{20}=\frac1{21} \begin{pmatrix}110+8i\sqrt{35}\\103-29i\sqrt{35}\end{pmatrix}.](equations/math-821f7a8f166b.svg)

#### 4. 三阶系数与结论

将上面两向量放入 8.3 的三个张量项：

![G_{21}=-\frac{1525}{84}-i\frac{1513\sqrt{35}}{588}.](equations/math-684f84c870fd.svg)

因此

![\boxed{c_H=-\frac{1525}{168}<0.}](equations/math-2b9fd6802788.svg)

虽然线性特征值为纯虚数，非线性振幅仍然衰减。因此**固定在这一临界参数时，平衡点是局部渐近稳定的弱焦点**。关于穿过临界参数后的周期轨道，另外需要 P9 的横截性检查。

#### 复算

[verify_nonlinear_terms.py](verify_nonlinear_terms.py) 从原始 $`F,G`$ 自动求导，使用精确有理数与根式，验证特征向量、$`h_{11}`$、$`h_{20}`$、$`G_{21}`$ 和 $`c_H`$。装有 SymPy 的 Python 环境中，在本目录运行：

```bash
python verify_nonlinear_terms.py
```

同一脚本还验证 8.5 的加权展开恒等式。代数检查对应上述计算；局部动力学结论的理由仍是正文中的不变流形、正规形与回归映射论证。

</details>

### 8.5 · 单独处理两个特征值都为零

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [Group 2, *Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf)<br><br>Theorem 3.3(ii) 的证明给出本模型的向外扇区和幂零焦点回归论证。这一步需使用实际高阶展开，不能由中心流形名称直接推出。 | 二重根构造向外楔形证明不稳定；三重根验证带散度恒等式，再证明每一圈回归收缩，补上 z=s+β/e 的等号情形。 |

<details>
<summary><strong>具体数学说明：8.5 两个特征值都为零时，怎样补全证明</strong></summary>

本节处理 $`D=T=0`$。因为 $`F_y(E)\ne0`$，Jacobian 是非零的幂零矩阵；两个特征值都为零并不意味着整个 Jacobian 是零矩阵。8.1 中除以 $`T`$ 的公式在这里不能使用。

#### A. 二重根：构造向外的扇区

继续使用 $`u=x-z,w=F(x,y)`$，有

![\dot u=w, \qquad \dot w=b_2u^2+O(|u|^3+|uw|+w^2),](equations/math-a6fb862301d1.svg)

![b_2=-\frac{d\theta P''(z)}2\ne0.](equations/math-9b4067d4d08f.svg)

如有需要同时反射 $`(u,w)\mapsto(-u,-w)`$，即可令 $`b_2\gt 0`$，且仍有 $`\dot u=w`$。在曲线 $`w=c u^{3/2}`$、$`u\gt 0`$ 上，计算

![\frac{d}{dt}\left(w-c u^{3/2}\right) =\left(b_2-\frac32c^2\right)u^2+o(u^2).](equations/math-b77fd85e42cb.svg)

选取

![0<c_-<\sqrt{2b_2/3}<c_+.](equations/math-84bf06e94429.svg)

在下边界 $`w=c_-u^{3/2}`$，向量场指向其上方；在上边界 $`w=c_+u^{3/2}`$，指向其下方。因此两条曲线夹出的窄楔形在局部把轨迹向右导出。楔内有 $`\dot u\ge c_-u^{3/2}\gt 0`$，任意靠近原点的这类初值都会离开一个固定的小邻域。

这证明双零二重平衡点也不稳定。结合 8.1，便覆盖“每个二重共存平衡点都不稳定”的全部情况。

#### B. 三重根：先写出真正需要的非线性项

令

![\zeta=\frac{s}{z},\qquad 0<\zeta<\frac13.](equations/math-23aa02ea0754.svg)

这只是证明中使用的参数比值，不替换原变量或时间。由 $`P(x)=a_f(x-z)^3`$ 与 $`T=0`$ 对比系数可得

![\begin{aligned} a_f&=\frac{m\zeta}{z^2},\qquad r=m(1-3\zeta),\\ \frac\beta e&=z(1-\zeta),\qquad d=\frac{m\zeta}{1-\zeta}. \end{aligned}](equations/math-db8a0c40c50c.svg)

![f(z+u)=m(1-\zeta)+\frac{m\zeta}{z}u-\frac{m\zeta}{z^2}u^2.](equations/math-f67aa58b02ad.svg)

例如，$`r\gt 0`$ 正是 $`\zeta\lt 1/3`$ 的来源。

为完整复现展开，令 $`x=z+u`$、$`H=f(x)-w/x`$。由 $`w=F(x,y)`$ 可解出 $`y=\beta H/(m-H)`$，从而

![\Phi(u,w)=\left(xf'(x)+\frac wx\right)w -\frac{xH(m-H)}m\left(\frac{ex(m-H)}\beta-d\right).](equations/math-5c95af263b10.svg)

给 $`u,w`$ 分别赋予权重 $`1,2`$，记 $`O_{\mathrm w}(n)`$ 为加权次数至少 $`n`$ 的项。于是

![\dot w=-Au^3+Buw+\Phi_4(u,w)+O_{\mathrm w}(5),](equations/math-1c007bc3b980.svg)

![A=\frac{m^2\zeta^2}{z^2}, \qquad B=-\frac{m\zeta}{z(1-\zeta)},](equations/math-14aa886581d1.svg)

![\Phi_4=\frac{\zeta}{z^3(1-\zeta)} \left\[-m^2\zeta^2u^4+mz(3\zeta-2)u^2w+z^2w^2\right\].](equations/math-1664d52e2e5b.svg)

加权次数只是组织 Taylor 项的方法；没有作时间无量纲化。

#### C. 一个可检验的辅助恒等式

因为 $`B^2/A=1/(1-\zeta)^2\lt 9/4\lt 8`$，下面的四次加权形式严格正定：

![\begin{aligned} Q&=w^2-\frac B2u^2w+\frac A2u^4\\ &=\left(w-\frac B4u^2\right)^2 +\frac{8A-B^2}{16}u^4. \end{aligned}](equations/math-baf28ad0fb39.svg)

取 $`V=Q+\eta_5u^5+\eta_{31}u^3w`$。为了列全计算，设 $`L=25\zeta^2-50\zeta+22`$，则可选择

![\eta_5=\frac{m^2\zeta^2(30\zeta^3-57\zeta^2+21\zeta+2)} {2z^3(1-\zeta)L},](equations/math-a71e5bba2312.svg)

![\eta_{31}=\frac{m\zeta(60\zeta^4-213\zeta^3+280\zeta^2-164\zeta+36)} {2z^2(1-\zeta)^2L}.](equations/math-302cb01d1736.svg)

令 $`\mathcal X=(w,\Phi)`$，$`\mathcal XV`$ 表示沿该向量场求导。将上面多项式代入并配对次数，得到

![\mathcal XV-(\operatorname{div}\mathcal X)V =\Lambda u^2Q+O_{\mathrm w}(7),](equations/math-0a4dfb07f865.svg)

![\boxed{\Lambda=\frac{m\zeta(15\zeta^2-27\zeta+10)}{z^2L}>0.}](equations/math-af23433d286c.svg)

在 $`0\lt \zeta\lt 1/3`$ 上，两个相关二次多项式都递减，到 $`1/3`$ 时仍分别为 $`8/3`$ 和 $`73/9`$，所以这里的分子、分母均为正。[复算脚本](verify_nonlinear_terms.py) 精确检查五次项全部抵消、六次项恰为 $`\Lambda u^2Q`$。

**这里没有声称 $`\dot V\lt 0`$。** 使用的是带散度的恒等式，它用来判断一整圈后的回归量。

#### D. 从恒等式到回归收缩

写

![u=R\cos\varphi,\qquad w=\sqrt A\,R^2\sin\varphi.](equations/math-108c60b6e6ff.svg)

令 $`C=\cos\varphi,S=\sin\varphi`$，对上式求导并代入主导场，可得

![\frac{\dot\varphi}{R} =\frac{-\sqrt A(C^4+2S^2)+BC^2S}{C^2+2S^2}+O(R).](equations/math-0d51425551d6.svg)

分母为正；分子的负号对应二次型 $`\sqrt A(a^2+2b^2)-Bab`$，其中 $`a=C^2,b=S`$。由 $`B^2\lt 8A`$，这个二次型正定，因此角速度在足够小邻域内严格为负，轨迹持续绕转。同时 $`\dot R=O(R^2)`$，故一圈内 $`R`$ 保持与初值同阶。

主导场在 $`(u,w,t)\mapsto(-u,w,-t)`$ 下可逆；其一圈回归没有首阶径向漂移。于是对正 $`w`$ 轴上的回归映射 $`\Pi(w)`$，有 $`\Pi(w)/w\to1`$。

一圈中 $`R`$ 与初始 $`R_0`$ 同阶，时间长度为 $`O(1/R_0)`$，因此

![I=\int\left(\frac{\mathcal XV}{V}-\operatorname{div}\mathcal X\right)dt =\int\Lambda u^2\,dt+O(R_0^2)>0](equations/math-c9db1c49b222.svg)

对足够小的非零 $`R_0`$ 成立：首项为正且为 $`R_0`$ 阶。另一方面，$`V(0,w)=w^2`$，所以

![\int\frac{\mathcal XV}{V}\,dt =2\log\frac{\Pi(w)}w.](equations/math-6edd87cd2ccf.svg)

平面回归映射的导数满足

![\Pi'(w)=\frac{w}{\Pi(w)} \exp\left(\int\operatorname{div}\mathcal X\,dt\right) =\frac{\Pi(w)}w e^{-I}.](equations/math-6d28302dd857.svg)

因此

![\frac{d}{dw}\log\frac{\Pi(w)}w =\frac{e^{-I}-1}{w}<0.](equations/math-3cbdb3e257c6.svg)

结合 $`w\downarrow0`$ 时对数趋零，得到 $`0\lt \Pi(w)\lt w`$：每一圈都更靠近平衡点。小圈之间的轨迹同样保持局部有界且趋近，故三重双零平衡点是**局部渐近稳定的幂零焦点**。

这补上 $`z=s+\beta/e`$ 的等号情形，只证明固定参数下的局部稳定性；报告并未据此完成该三重双零点的参数展开分类。

来源：报告 v9，Theorem 3.3(ii) 的证明，pp. 13–14。这里补列了展开式与辅助系数，便于逐项复算。

</details>

### 参考文献与报告对应位置

1. **Kuznetsov, Y. A. (1998).** *Elements of Applied Bifurcation Theory*, 2nd ed., Springer. [官方书目与 DOI](https://doi.org/10.1007/b98848) · [第 3 章](https://doi.org/10.1007/978-0-387-22710-8_3) · [第 5 章](https://doi.org/10.1007/978-0-387-22710-8_5)。本页对照 §§3.4–3.5、5.1.1、5.4 和式 (5.62)。
2. **Group 2, Report_Group2_v9.** §3.2.3，Theorem 3.3(i)、(ii)、(v)；式 (3.13)、(3.14)、(3.28)、(3.32)、(3.33)；具体 Hopf 算例见 Theorem 3.5(i)。版本号很重要：旧版报告的定理编号不同。
3. **MATH3082_Group_Presentation_v4, Slide 08.** 本页正文对应该页的重根与纯虚特征值两部分；推导补充自报告 v9，并由本目录的 Python 脚本复算关键代数。

[回到 Slide 07](../Detailed%20Explanation%20for%20Slide%2007/) · [继续到 Slide 09](../Detailed%20Explanation%20for%20Slide%2009/)

**公式源码：** [完整 LaTeX](equations/source.json) · [SVG 生成脚本](../scripts/render_equations.mjs)。展开笔记中的大公式使用矢量图显示。

**报告源码：** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [材料来源与复算说明](../references/README.md)
