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

## 03 — Literature & Mathematical Analysis（文献与数学分析）

每一步把调研文献与本模型的操作放在同一行。下方的具体数学说明保留中间推导与适用条件；文献提供方法，本模型的结论由对应计算和所链接的小组报告支撑。

### 6.1 · 在原参数族中求分支

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [M. Haque (2011), *A detailed study of the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2011.07.003)<br><br>§§3.1.1、3.2.3 连接平衡多项式与局部分岔。先求根的接触条件，再做动力学分类。 | 用报告的参数写出 m=μ(X)，并因式分解 μ′(X)。仅 X=1、2 是可行驻点，对应 m=12、37/3。 |

<details>
<summary><strong>具体数学说明：6.1 从原始模型得到精确分支，并证明只有两个可行折点</strong></summary>

#### 从消元公式出发

原始系统为

![\dot x=F(x,y)=xf(x)-\frac{mxy}{\beta+y},](equations/math-33ec4437b724.svg)

![\dot y=G(x,y) =y\left(\frac{emx}{\beta+y}-d\right), \qquad f(x)=r(1-x/k)(1+\alpha x).](equations/math-233545f539b1.svg)

这里保留原始密度、参数和时间。对共存平衡点 $`(X,Y)`$，捕食者零增长条件给出

![Y=\frac{em}{d}X-\beta.](equations/math-93819f06e2d4.svg)

代回猎物方程：

![P(X;m)=mX-\frac{d\beta}{e}-Xf(X)=0.](equations/math-d6955a69177b.svg)

本例的增长函数为

![f(X)=\left(\frac{17}{3}-X\right)(1+X) =\frac{17}{3}+\frac{14}{3}X-X^2.](equations/math-acc82b2ae370.svg)

所以

![P(X;m)=X^3-\frac{14}{3}X^2 +\left(m-\frac{17}{3}\right)X-\frac83, \qquad Y=mX-\frac83.](equations/math-c5df965f13ad.svg)

#### 将分支写成参数关于平衡密度的函数

对 $`X\gt 0`$，将 $`P=0`$ 除以 $`X`$：

![\boxed{m=\mu(X) =\frac{17}{3}+\frac{14}{3}X-X^2+\frac{8}{3X}.}](equations/math-01f0b6e0e6fb.svg)

因此画图时可以取一系列 $`X`$，直接画出 $`(\mu(X),X)`$。这能保留折点处的竖直切线，不需要在附近强行把 $`X`$ 写成单值函数 $`X(m)`$。

沿分支，

![Y=\mu(X)X-\frac83=Xf(X).](equations/math-a16671550070.svg)

于是 $`0\lt X\lt k=17/3`$ 时 $`Y\gt 0`$，这一整段分支生态可行。入侵端点为

![\mu(k)=\frac{8}{3k}=\frac8{17}=m_c.](equations/math-beae9683108c.svg)

#### 解折点条件

对恒等式 $`P(X;\mu(X))=0`$ 求导：

![P_X+P_m\mu'(X)=0.](equations/math-2a7c75b1541f.svg)

由于 $`P_m=X\gt 0`$，所以 $`P_X=0`$ 等价于 $`\mu'(X)=0`$。注意 $`s=8/(3m)`$ 也随 $`m`$ 改变；从 $`P=mX-8/3-Xf(X)`$ 求偏导，可避免误把 $`P_m`$ 写成 $`X-s`$。

现在计算

![\begin{aligned} \mu'(X) &=\frac{14}{3}-2X-\frac{8}{3X^2}\\ &=-\frac{2(X-1)(X-2)(3X+2)}{3X^2}. \end{aligned}](equations/math-c814f7a2f041.svg)

三个代数零点中，$`X=-2/3`$ 不可行，正零点只有

![z_1=1,\qquad z_2=2.](equations/math-9f47b59669ba.svg)

代回分支：

![\mu(1)=12,\qquad \mu(2)=\frac{37}{3}.](equations/math-bb9ebf00c5e3.svg)

而且

![\mu''(X)=-2+\frac{16}{3X^3}, \qquad \mu''(1)=\frac{10}{3}>0, \quad \mu''(2)=-\frac43<0.](equations/math-f656bb1da683.svg)

所以 $`X=1`$ 是 $`\mu`$ 的严格局部最小点，$`X=2`$ 是严格局部最大点。将图的坐标顺序写成 $`(m,X)`$ 后，它们正是图 6.1 的两个转向点。

#### 单调区间直接给出根的数量

- 在 $`0\lt X\lt 1`$，$`\mu'\lt 0`$；$`\mu`$ 从 $`+\infty`$ 降到 $`12`$。
- 在 $`1\lt X\lt 2`$，$`\mu'\gt 0`$；$`\mu`$ 从 $`12`$ 升到 $`37/3`$。
- 在 $`2\lt X\lt 17/3`$，$`\mu'\lt 0`$；$`\mu`$ 从 $`37/3`$ 降到 $`8/17`$。

每个区间内 $`\mu`$ 都严格单调，因此固定一个参数 $`m`$，在各区间至多有一个解。这就严格给出了正文中的五种计数，且没有遗漏其他可行根。在 $`(m,X)`$ 图中，同一个操作就是用竖线数交点。

</details>

### 6.2 · 核对碰撞的是哪两个根

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [NIST DLMF, §1.11: *Zeros of Polynomials*](https://dlmf.nist.gov/1.11)<br><br>§1.11 的因式分解、重数和判别式给出独立代数核查。一个二重根仍只对应一个位置。 | 在两个临界 m 精确分解 P，再计算附近参数的全部可行根，区分碰撞的两支和保持存在的简单支。 |

<details>
<summary><strong>具体数学说明：6.2 两个折点的精确因式分解、重数与数值核对</strong></summary>

#### 第一次折叠：低、中分支相遇

当 $`m=12`$，

![\boxed{P(X;12)=(X-1)^2\left(X-\frac83\right).}](equations/math-9049e45f2263.svg)

两个不同的猎物坐标是 $`X=1`$ 和 $`X=8/3`$，对应

![E_{\mathrm{double}}=\left(1,\frac{28}{3}\right), \qquad E_{\mathrm{simple}}=\left(\frac83,\frac{88}{3}\right).](equations/math-17bbbc5214ae.svg)

$`X=1`$ 是两个分支共享的一个位置；代数重数为二并不意味着这个位置有两个不同平衡点。

#### 第二次折叠：中、高分支相遇

当 $`m=37/3`$，

![\boxed{P\left(X;\frac{37}{3}\right) =(X-2)^2\left(X-\frac23\right).}](equations/math-fed4981fb106.svg)

对应

![E_{\mathrm{double}}=(2,22), \qquad E_{\mathrm{simple}}=\left(\frac23,\frac{50}{9}\right).](equations/math-de85b8e59082.svg)

所有这些点都满足 $`s\lt X\lt k`$ 和 $`Y\gt 0`$。具体而言，第一个折点的 $`s=2/9`$，第二个折点的 $`s=8/37`$。

#### 从 Slide 05 的判别式再核对一次

将本例的三次系数代入判别式，可以因式分解为

![\boxed{\Delta_P =-\frac4{27}(m-12)(3m-37)(9m+17).}](equations/math-827f9daac794.svg)

对 $`m\gt 0`$，最后一个因子始终为正。因此：

- $`m\lt 12`$ 或 $`m\gt 37/3`$ 时，$`\Delta_P\lt 0`$，只有一个简单实根。
- $`12\lt m\lt 37/3`$ 时，$`\Delta_P\gt 0`$，有三个不同实根。
- 两个端点 $`\Delta_P=0`$，上面的精确分解说明它们各为二重根加简单根，均不是三重根。

判断共存还要结合 $`m\gt m_c=8/17`$。在 $`0\lt m\lt m_c`$，即使三次方程存在正实根，该根也不满足共存所需的 $`X\lt k`$。

#### 直接数值求根

下面的数值只是核对；根的数量已由单调性与判别式证明。

| $`m`$ | 不同可行猎物坐标 $`X`$ |
|:---|:---|
| $`11.95`$ | $`2.7128984154`$ |
| $`73/6`$ | $`0.7456525678,\ 1.4434943590,\ 2.4775197399`$ |
| $`12.4`$ | $`0.6433623360`$ |

捕食者坐标统一由 $`Y=mX-8/3`$ 恢复。图 6.1 的三条竖虚线取 $`m=11.92,\ 73/6,\ 12.42`$，目的同样是展示一、三、一个交点。

</details>

### 6.3 · 计算分支分开的方向和速度

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [Kuznetsov (1998), Chapter 3: *One-Parameter Bifurcations of Equilibria*](https://doi.org/10.1007/978-0-387-22710-8_3)<br><br>普通 fold 的局部分析保留参数的一次项与状态的二次项；非零系数给出平方根型分支分离。 | Taylor 展开 P(z+u,mf+ν)，代入两个接触处的 Pm、PXX，得到分支存在的一侧及 X−z 的平方根首项。 |

<details>
<summary><strong>具体数学说明：6.3 为什么根在折点附近按平方根分开？</strong></summary>

在折点 $`(z,m_f)`$ 附近，令

![u=X-z,\qquad \nu=m-m_f.](equations/math-6f853169c424.svg)

这里 $`u`$ 是平衡密度的偏移，$`\nu`$ 是参数偏移。因为 $`P=P_X=0`$，Taylor 展开从以下项开始：

![P(z+u;m_f+\nu) =P_m\nu+\frac12P_{XX}u^2 +O(|u\nu|+|u|^3).](equations/math-bcebc2f218b3.svg)

本例的 $`P`$ 对 $`m`$ 为一次，对 $`X`$ 为三次，上式可精确写为

![\boxed{P(z+u;m_f+\nu) =z\nu+\nu u+\frac12P_{XX}u^2+u^3.}](equations/math-6a04a4fd972e.svg)

在两个新根存在的一侧，$`u`$ 的主阶满足

![u^2\sim-\frac{2P_m\nu}{P_{XX}}.](equations/math-830390c8a33e.svg)

因此

![\boxed{X_\pm =z\pm\sqrt{-\frac{2P_m(m-m_f)}{P_{XX}}} +O(|m-m_f|).}](equations/math-5e69f1e95028.svg)

根能否存在，取决于根号内是否为正。更严格地，在选定的参数一侧令 $`\nu=\pm\varepsilon^2`$、$`u=\varepsilon v`$，将平衡方程除以 $`\varepsilon^2`$。当 $`\varepsilon=0`$ 时，关于 $`v`$ 的二次方程具有两个非零简单根；隐函数定理将它们延续为 $`v(\varepsilon)`$，给出上面的余项阶。

#### 第一次折叠

在 $`(m_f,z)=(12,1)`$，

![P_m=1,\qquad P_{XX}=-\frac{10}{3}.](equations/math-0d21d49d41d2.svg)

所以两个邻近根只在 $`m\gt 12`$ 一侧出现：

![\boxed{X_\pm=1\pm\sqrt{\frac35(m-12)}+O(m-12).}](equations/math-fe6d1e3b65bc.svg)

这就是随着 $`m`$ 增加，低、中两条分支从接触点分开的原因。

#### 第二次折叠

在 $`(m_f,z)=(37/3,2)`$，

![P_m=2,\qquad P_{XX}=\frac83.](equations/math-8fd7258b1462.svg)

两个邻近根只在 $`m\lt 37/3`$ 一侧存在：

![\boxed{X_\pm=2\pm \sqrt{\frac32\left(\frac{37}{3}-m\right)} +O\left(\frac{37}{3}-m\right).}](equations/math-010cf9bc6adb.svg)

随着 $`m`$ 增加，中、高两条分支在折点相撞，越过折点后这一对实根消失。

#### 为什么另外一个简单根仍然存在？

设接触处另外一个根为 $`X_o`$。因式分解给出

![P(X;m_f)=(X-z)^2(X-X_o), \qquad P_X(X_o;m_f)=(X_o-z)^2>0.](equations/math-43ef73dddb7d.svg)

因此隐函数定理保证 $`X_o`$ 附近的根随 $`m`$ 平滑延续，并保持可行。一次普通折叠局部改变的是**两个**不同平衡点的数量。

</details>

### 6.4 · 从代数接触到普通二维 fold

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [Kuznetsov (1998), Chapter 5: *Bifurcations of Equilibria and Periodic Orbits in n-Dimensional Dynamical Systems*](https://doi.org/10.1007/978-0-387-22710-8_5)<br><br>中心流形及正规形用于分离零特征值方向与非零横向方向；必须核对二次项和参数项的非退化性。 | 逐项检查 P=P_X=0、PXX≠0、Pm≠0、T≠0。以 w=F 作局部坐标，推导原时间中心方程；本例两处都是鞍点与排斥结点相遇。 |

<details>
<summary><strong>具体数学说明：6.4 从二重根到普通鞍结分岔：非退化条件与原始时间正规形</strong></summary>

#### 为什么不能只检查二重根？

$`P=P_X=0`$ 确定平衡方程的接触。要把它判为原始二维系统的普通鞍结分岔（ordinary saddle-node / fold），还要检查

![\boxed{P_{XX}\ne0,\qquad P_m\ne0,\qquad T\ne0.}](equations/math-c6a598c9870b.svg)

第一项排除三重根，第二项保证改变 $`m`$ 能真正穿过接触，第三项保证除了零特征值之外，另一个特征值不为零。

在共存平衡点，Slide 07 将推导

![T=Xf'(X)-d(1-s/X), \qquad D=d(1-s/X)P_X.](equations/math-b32577316519.svg)

因此重根处 $`D=0`$，两个特征值为 $`0,T`$。本例的检验为：

| 检验量 | $`(m_f,z)=(12,1)`$ | $`(m_f,z)=(37/3,2)`$ |
|:---|:---:|:---:|
| $`P_m`$ | $`1`$ | $`2`$ |
| $`P_{XX}`$ | $`-10/3`$ | $`8/3`$ |
| $`T`$ | $`17/9`$ | $`49/111`$ |

三个非退化量在两处均非零，所以两处确实是普通 Fold。

#### 将原系统变成方便计算的局部坐标

令 $`u=x-z`$、$`w=F(x,y;m)`$、$`\nu=m-m_f`$。由于

![F_y=-\frac{m\beta x}{(\beta+y)^2}<0](equations/math-08f6dc4b6c90.svg)

在共存点处非零，$`(u,w)`$ 是合法的局部坐标。原始时间下

![\dot u=w,\qquad \dot w=F_xF+F_yG=\Phi(u,w;\nu).](equations/math-f9783f5b4dce.svg)

在 $`w=0`$ 上，$`y=Y_F(x)=\beta f(x)/(m-f(x))`$。代入 $`G`$ 得

![G(x,Y_F)=\frac{eY_F}{\beta}P(x;m).](equations/math-0c95d9582c0d.svg)

所以

![\Phi(u,0;\nu)=-q(x;m)P(x;m), \qquad q(x;m)=\frac{emxY_F(x)}{(\beta+Y_F(x))^2}>0.](equations/math-2aae4e4a59bc.svg)

在接触处，设 $`\theta=1-s/z\gt 0`$，则 $`q(z;m_f)=d\theta`$；坐标变换不改变线性化的迹，因此 $`\Phi_w=T`$。局部展开为

![\dot w=-d\theta\left(P_m\nu+\frac12P_{XX}u^2\right) +Tw+\text{高阶项}.](equations/math-4f23f0fe893d.svg)

#### 中心流形上保留最先起作用的项

添上 $`\dot\nu=0`$，将局部中心流形写成 $`w=h(u,\nu)`$。不变性要求

![h_u h=\Phi(u,h;\nu).](equations/math-fe3e7e6ff7da.svg)

比较单独的 $`\nu`$ 项和 $`u^2`$ 项，左侧在这两种阶数没有贡献，故

![Th=d\theta\left(P_m\nu+\frac12P_{XX}u^2\right) +\text{高阶项}.](equations/math-876764bfa57e.svg)

于是得到报告中的**原始时间**正规形：

![\boxed{\dot u=\frac{d(1-s/z)}{T} \left(P_m\nu+\frac12P_{XX}u^2\right) +O(\nu^2+|u\nu|+|u|^3).}](equations/math-78682e068065.svg)

这里的公式只在 $`T\ne0`$ 时使用；$`T=0`$ 需要单独的退化分析，见 Slide 08。

代入本例得到

![\begin{aligned} (m_f,z)&=(12,1),\\ \dot u&=\frac7{17}\nu-\frac{35}{51}u^2 +O(\nu^2+|u\nu|+|u|^3), \end{aligned}](equations/math-7c006c39d2b6.svg)

![\begin{aligned} (m_f,z)&=\left(\frac{37}{3},2\right),\\ \dot u&=\frac{198}{49}\nu+\frac{132}{49}u^2 +O(\nu^2+|u\nu|+|u|^3). \end{aligned}](equations/math-a5a61feb42b8.svg)

两个式子都有非零的参数项与二次项，准确描述一对平衡点的产生或消失。

#### 本例碰撞的平衡点稳定吗？

两处 $`T\gt 0`$，所以接触点都已经有一个正特征值，因而不稳定。刚分开的那一对平衡点分别是**鞍点与排斥结点**。这里不能把图中的所有外侧分支都画成稳定分支；离开接触点以后，还需逐点检查迹。

一般情况下，若接触处 $`T\lt 0`$，邻近的非鞍平衡点是吸引结点；接触点仍因中心方向的二次项在一侧排斥而不稳定。

</details>

### 6.5 · 图像复现与相邻问题的区别

| Literature We Reviewed · 我们调研的文献 | Application to Our Model · 我们的模型与计算 |
| --- | --- |
| [Group 2, *Report_Group2_v9*](../references/report-v9/Report_Group2_v9.pdf)<br><br>§4.2.1、Figure 5 给出同一参数族的数值展示。模型方程和精确折点承担数学依据，图像展示其几何形状。 | 同名 Python 文件由 m=μ(X) 画出完整折叠分支；颜色区分密度分支，稳定性仍按 T、D 单独判断。 |

<details>
<summary><strong>具体数学说明：6.5 QA：与相邻页面的联系，以及图的复现</strong></summary>

**Slide 05 与 Slide 06 有什么区别？**

Slide 05 固定参数，问“有几个可行根”；Slide 06 让 $`m`$ 连续变化，解释根的数量为何会改变。三次判别式在折点处为零，根的接触与分开把代数分类连成了分支图。

**Fold 和 Slide 04 的 Transcritical 有什么区别？**

本页 Fold 让两个可行平衡点在参数的一侧出现、另一侧消失。Slide 04 中，猎物独存分支一直存在，另一分支穿过它并交换局部稳定性；还要区分正、负捕食者密度的可行性。

**二重根是不是两个平衡点？**

不是。二重根有两次代数重数，但只占据一个根位置。折点处还有另一个简单根，所以本例恰有两个不同共存平衡点。

**只有一条分支时，是否一定趋于该平衡点？**

不能这样推断。“存在且唯一”是代数结论，“吸引”是动力学结论。还需 Slide 07 的局部稳定性判断；全局收敛更需要额外条件。

**如何复现图 6.1？**

图和脚本同名。脚本只依赖 NumPy 与 Matplotlib；中文版本还需 Noto Sans CJK 等中文字体。它直接计算 $`m=\mu(X)`$，并检查曲线满足原始平衡多项式。

- [中文绘图脚本](figures/fold-branches-zh.py)
- [English figure script](figures/fold-branches.py)

在本页目录运行：

```bash
python3 figures/fold-branches-zh.py
python3 figures/fold-branches.py
```

每个脚本在自身目录生成同名 SVG。图中所有中文字形嵌入为路径，避免不同浏览器缺少中文字体时挤压或替换字形。

</details>

### 报告对应位置

本页依据 [**Report_Group2_v9.pdf**](../references/report-v9/Report_Group2_v9.pdf)，并在这里补全代入与中间运算：

- **Theorem 3.3(iv)**：普通鞍结分岔；条件 **(3.15)** 与平方根分支公式 **(3.16)**。
- **Theorem 3.3(iv) 的证明，式 (3.30)**：原始时间下的局部中心流形方程。
- **§4.2.1 “The lower and upper saddle-node folds”，Figure 5**：本页参数族与两个折点。

[← Slide 05：共存平衡点的数量](../Detailed%20Explanation%20for%20Slide%2005/) · [Slide 07：局部稳定性 →](../Detailed%20Explanation%20for%20Slide%2007/)

**公式源码：** [完整 LaTeX](equations/source.json) · [SVG 生成脚本](../scripts/render_equations.mjs)。展开笔记中的大公式使用矢量图显示。

**报告源码：** [Report_Group2_v9.tex](../references/report-v9/Report_Group2_v9.tex) · [材料来源与复算说明](../references/README.md)
