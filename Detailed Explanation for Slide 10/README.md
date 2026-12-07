[返回目录](../README.md) · **中文** · [English](README_EN.md)

[上一页：Slide 09](../Detailed%20Explanation%20for%20Slide%2009/README.md) · [下一页：Slide 11](../Detailed%20Explanation%20for%20Slide%2011/README.md)

# Slide 10 — 两条折叠曲线怎样汇合成尖点

> Two Fold Curves Meet at a Cusp

## 01 — Mathematical Questions（数学问题）

- P6 中改变一个参数会经过两个折点；同时改变两个参数时，这些折点怎样排列？
- 为什么尖点区域里面有三个共存平衡点，外面只有一个？
- 尖点处的三重根只是代数现象，还是能判断种群是否向它靠近？

**先辨认图的空间。** 左图横轴 m 和纵轴 β 都是模型参数；一个点表示一套模型。曲线表示“这套参数下有两个平衡点正在碰撞”。它们汇合的 cusp（尖点）表示三个平衡点同时碰到一起。平衡点本身的种群坐标另写为 (X,Y)。

## 02 — Main Results（核心结果）

本页固定 $`(r,k,\alpha,e,d)=(1,1,10,1,2)`$，让原始参数 m、β 独立变化。尖点的位置及其种群状态是

![数学公式](equations/math-763dbc6e710c.svg)

本页下标 c 表示 cusp，与 P4 的入侵阈值符号属于不同情境。

![原始参数平面中的尖点与固定捕食强度截面](figures/cusp-curves-zh.svg)

| 尖点附近的参数位置 | 不同共存平衡点的数量 |
| --- | --- |
| 两条曲线夹成的区域内部 | 3 个简单平衡点 |
| 区域外部 | 1 个简单平衡点 |
| 曲线上，尚未到尖点 | 2 个不同平衡点：一个二重根和一个简单根 |
| 尖点本身 | 1 个位置，重数为 3 |

**读图：** 左图绿色区域有三个平衡点。右图沿左图的竖虚线固定 m = 3.4，只改变 β；一条竖线与平衡分支的交点数给出该参数下的平衡点数。曲线颜色用来区分碰撞分支，不单独表示稳定性。

尖点处满足 $`P=P_X=P_{XX}=0`$。进一步计算得到一个负的横向特征值与一个向内的中心三次项，所以**这个三重平衡点局部渐近稳定**。这并不声称所有正初始状态都趋向它。

## 03 — Literature & Mathematical Analysis（文献与数学分析）

### 10.1 从平衡多项式定位三重根

| Literature We Reviewed（我们调研的文献） | Application to Our Model（我们的模型与计算） |
| --- | --- |
| **Y. A. Kuznetsov (1998), [Elements of Applied Bifurcation Theory, 2nd ed.](https://doi.org/10.1007/b98848)**，第 8 章的二参数平衡点分岔及 cusp 分析。一维中心方向的二次项消失后，要检查非零三次项与两个独立展开方向。 | 本模型的平衡方程是三次式。先联立 $`P=P_X=P_{XX}=0`$ 精确求出临界参数，再核对可行性、三次项、参数独立性及横向特征值。 |

<details>
<summary><strong>具体数学说明：3.7、0.135 与 (0.30, 0.42) 怎样得到</strong></summary>

共存条件先给出

![数学公式](equations/math-7348daf136ef.svg)

三重根意味着三条等式在同一个位置成立：

![数学公式](equations/math-2b22fd291675.svg)

从最后一条开始逐步代入：

![数学公式](equations/math-4b3860e1437d.svg)

![数学公式](equations/math-388af34ece72.svg)

这不是不可行的代数根。此时

![数学公式](equations/math-f309cc70c630.svg)

而且

![数学公式](equations/math-cfe7fea08920.svg)

因此它恰好是三重根，不是更高阶退化。下面还要核对：两个参数是否真正提供两个独立变化方向，以及二维动力学是否具有一维中心方向。

</details>

### 10.2 两个参数怎样展开这个三重根？

| Literature We Reviewed（我们调研的文献） | Application to Our Model（我们的模型与计算） |
| --- | --- |
| [Kuznetsov (1998)](https://doi.org/10.1007/b98848) 的 cusp 展开要求两个参数能独立改变中心方程的常数项与一次项。参数个数为二本身并不保证这一点。 | 只作局部平移，平衡方程精确变成 $`10u^3+vu+(3v/10-2b)=0`$。一次项、常数项对参数的 Jacobian 行列式是 −2，所以两个方向独立。 |

<details>
<summary><strong>具体数学说明：平移后的三次式、展开秩与根数判别</strong></summary>

取局部位移

![数学公式](equations/math-7c6e1e55d788.svg)

这只是记录“离临界值多远”，没有对原始状态、参数或时间做无量纲化。直接展开得到精确恒等式

![数学公式](equations/math-0bea5e5a9865.svg)

令一次项系数为 $`a_1=v`$，常数项系数为 $`a_0=3v/10-2b`$。它们对原始参数位移的导数是

![数学公式](equations/math-650ce19fba8a.svg)

因此改变 m、β 确实能够独立改变这两个系数。它们不是两个看似不同、实际上只沿同一方向变化的控制量。

三次式 $`10u^3+vu+a_0`$ 的判别式为

![数学公式](equations/math-94373ca3c810.svg)

于是 $`\Delta>0`$ 给出三个不同实根，$`\Delta<0`$ 给出一个实根。在临界参数附近，这些根都接近 $`X_c=3/10`$；由于临界点严格满足 $`s<X<k,Y>0`$，足够小邻域中的实根也都保持可行。因此这里的实根数量就是共存平衡点数量。

边界上 $`\Delta=0`$。除原点外是一个二重根加一个简单根；$`v=a_0=0`$ 处三者合并为三重根。几何上的尖区域由

![数学公式](equations/math-02de7241895d.svg)

描述，因此它只能出现在 $`v<0`$，即 $`m<3.7`$ 一侧。上面的参数坐标换算会倾斜这个区域，形成左图所见的尖点。

</details>

### 10.3 两条折叠曲线及一条可复算的截面

| Literature We Reviewed（我们调研的文献） | Application to Our Model（我们的模型与计算） |
| --- | --- |
| cusp 分析把附近的二重根集合组织成两条相切的 saddle-node 曲线，见 [Kuznetsov (1998), Chapter 8](https://doi.org/10.1007/b98848)。普通折叠处还需要非零横向特征值。 | 用碰撞猎物密度 z 参数化 $`P=P_X=0`$，得到可直接绘图的 m(z)、β(z)。在 z = 0.3 两支相接，$`P_{XX}`$ 同时变为零。 |

<details>
<summary><strong>具体数学说明：折叠曲线公式与固定 m = 3.4 的 1→3→1 截面</strong></summary>

设 z 是二重根。由 $`P_X(z)=0`$ 解得

![数学公式](equations/math-47106af6ffc7.svg)

代回 $`P(z)=0`$，得到

![数学公式](equations/math-989e4927ec26.svg)

左图用这两条精确代数公式绘制，未凭视觉手画曲线。z 小于 0.3 的一侧对应低密度两根碰撞；z 大于 0.3 的一侧对应高密度两根碰撞。因为

![数学公式](equations/math-6748d6a4a375.svg)

两者在 z = 0.3 同时为零。局部平移形式进一步给出

![数学公式](equations/math-e50f3a6b3abd.svg)

这就是尖点的二次／三次参数关系。附近非尖点处 $`P_{XX}\ne0`$，迹由连续性保持负值，因此相应碰撞确实是普通 saddle-node。

在图中的截面 m = 3.4 上，两个碰撞分别是

![数学公式](equations/math-4e94892ac469.svg)

因此 β 从 0.07 增到 0.11 时，不同共存平衡点的数量依次为

| β | 0.07 | 0.08 | 0.09 | 0.10 | 0.11 |
| --- | --- | --- | --- | --- | --- |
| 不同平衡点数 | 1 | 2 | 3 | 2 | 1 |

例如 β = 0.09 时，三个猎物坐标为 $`(3-\sqrt3)/10`$、$`3/10`$、$`(3+\sqrt3)/10`$。每个坐标再通过 $`Y=1.7X-\beta`$ 恢复相应捕食者密度。

</details>

### 10.4 为什么三重平衡点局部吸引？

| Literature We Reviewed（我们调研的文献） | Application to Our Model（我们的模型与计算） |
| --- | --- |
| [Kuznetsov (1998)](https://doi.org/10.1007/b98848) 的中心流形方法把零特征值方向交给非线性项判断，同时保留另一个横向方向的稳定性。 | 横向特征值为 $`-227/370`$；原始时间的中心方程是 $`\dot u=-(5600/227)u^3+O(u^4)`$。两个方向都吸引，所以尖点平衡状态局部渐近稳定。 |

<details>
<summary><strong>具体数学说明：负横向特征值和向内三次项怎样共同给出局部吸引</strong></summary>

在临界平衡点，Jacobian 为

![数学公式](equations/math-330259c63927.svg)

其行列式为零，迹为

![数学公式](equations/math-45dac6970647.svg)

两个特征值是 $`0,-227/370`$。非零特征值方向已经收缩；零特征值方向需要三次项。

记原始猎物方程为 $`\dot x=F(x,y)`$。由于 $`F_y(E_c)\ne0`$，$`u=x-X_c,w=F(x,y)`$ 是有效局部坐标，且 $`\dot u=w`$。在 $`w=0`$ 上，第二个方程具有

![数学公式](equations/math-87dc6ab51d41.svg)

在原点附近，$`\dot w`$ 的线性 w 项为 $`T_cw`$。把中心流形写成 $`w=h(u)=a_3u^3+O(u^4)`$，代入不变性条件 $`h'(u)h(u)=\dot w`$。三次项必须满足

![数学公式](equations/math-81e129cbdafd.svg)

于是中心方向的原始时间动力学为

![数学公式](equations/math-473461c1c351.svg)

u 为正时主项使它减小，为负时使它增大，双方均朝原点运动。加上横向方向的收缩，就得到局部渐近稳定性。

附近三简单根区域内，迹继续为负；根处斜率依次为正、负、正，故两个外侧点局部吸引，中间点为鞍点。这是临界点附近的进一步结论。尖点本身的吸引并不等于全局吸引，也不适用于 P8 中“横向特征值也为零”的另一类三重根。

</details>

**报告对应与复算：** [报告 PDF](../references/report-v9/Report_Group2_v9.pdf) 的 Theorem 3.4(iii)，[TeX 原稿](../references/report-v9/Report_Group2_v9.tex) 中 `prop:cusp-example` 与 `eq:local-centre`。运行 [verify_cusp.py](verify_cusp.py) 可精确核验三重根、展开秩、横向特征值和中心三次系数；[绘图脚本](figures/cusp-curves.py) 直接从上述多项式生成两种语言的图。
